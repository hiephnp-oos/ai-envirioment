"""Prepare offline teaching illustrations for native MSForms controls."""
import json
from math import ceil
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]/'src/ribbon/v2/HelpContentDelta.json'
LANG = ('en', 'vi', 'zh-Hans')


def plot(block):
    # Coordinates are in points in a 216 x 72 panel. Keep missing slots empty.
    kind = block['kind']
    bars = kind in ('bar', 'pareto')
    points = block['series'][0].get('points') or list(enumerate(block['series'][0]['values']))
    xs = [x for x, _ in points]
    ys = [y for _, y in points if y is not None]
    if 'reference' in block:
        ys.append(block['reference'])
    low, high = (0 if bars else min(ys)), max(ys)
    if high == low:
        low -= 1
        high += 1
    slot = 204 / len(points)
    def xpos(i):
        return 6 + (i+.5)*slot if bars else 6 + 204*(xs[i]-min(xs))/(max(xs)-min(xs) or 1)
    marked = kind == 'bar' and len(points) <= 4
    def ypos(y):
        return 65 - (50 if marked else 58)*(y-low)/(high-low)
    shapes = [[5, 66, 206, 1, 'axis']]
    if 'reference' in block:
        shapes.extend([x, ypos(block['reference']), 4, 1, 'axis'] for x in range(6, 210, 8))
    captions = []
    for index, series in enumerate(block['series']):
        prev = None
        color = 'accent' if index else 'ink'
        values = series.get('values', [y for _, y in points])
        labels = block['labels'] or xs
        assert len(labels) == len(values) == len(points)
        captions.append(series['name']+'  '+ ' · '.join(
            f"{key} → {v:.5g}" if v is not None else f"{key} → —" for key,v in zip(labels,values)))
        for i,v in enumerate(values):
            if v is None:
                prev = None
                continue
            x,y = xpos(i), (65-.58*v if index else ypos(v))
            if bars and not index:
                if v:
                    shapes.append([x-slot*.35, y, slot*.7, 65-y, color])
                continue
            if prev and (kind != 'scatter' or block.get('connect')):
                a,b = prev
                n = ceil(max(abs(x-a),abs(y-b))/3)
                for j in range(n):
                    shapes.append([a+(x-a)*j/n-1.5,b+(y-b)*j/n-1.5,3,3,color])
            shapes.append([x-3,y-3,6,6,color])
            prev = x,y
    if 'reference' in block:
        captions.append(f"{block['referenceLabel']} {block['reference']}")
    return [[round(x,2),round(y,2),round(w,2),round(h,2),c] for x,y,w,h,c in shapes], '   '.join(captions)


def bar_marks(block):
    """Name and value above each bar, for charts with at most four bars."""
    values = block['series'][0].get('values')
    if block['kind'] != 'bar' or not values or len(values) > 4:
        return []
    high = max(values) or 1
    slot = 204/len(values)
    return [[round(6+i*slot, 2), round(max(0, 65-50*v/high-11), 2), round(slot, 2), f'{label} {v:.3g}']
            for i, (label, v) in enumerate(zip(block['labels'], values))]


def previews():
    data = json.loads(SOURCE.read_text('utf8'))
    for tool in data['tools']:
        example = tool['example']
        for block in example['before'] + example['after']:
            if block['type'] == 'chart':
                block['shapes'],block['description'] = plot(block)
                marks = bar_marks(block)
                if marks:
                    block['marks'] = marks
            elif block['type'] in ('table','heatmap'):
                marks = block.get('highlights', [[1,1],[2,2]] if block['type']=='heatmap' else [])
                merged = block.get('merge', {})
                grid = []
                for i,row in enumerate(block['rows']):
                    cells = []
                    for j,value in enumerate(row):
                        span = 1
                        if j == merged.get('c'):
                            if merged['r'] < i < merged['r']+merged['rowspan']:
                                continue
                            if i == merged['r']:
                                span = merged['rowspan']
                        cells.append([j, str(value), [i,j] in marks, span])
                    grid.append([len(row),cells])
                block['grid'] = grid
                block['warning'] = bool(block.get('warning'))
            else:
                assert block['type']=='fishbone'
        preview = {k:tool[k] for k in ('purpose','input','quickUse','output','example')}
        yield 'Help'+tool['id'], json.dumps(preview,ensure_ascii=False,separators=(',',':'))
