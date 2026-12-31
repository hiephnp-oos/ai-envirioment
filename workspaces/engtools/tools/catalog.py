"""Build the offline search index and the same Help shown in the workbook."""
import csv
from help_sections import HEADINGS, extra_examples, sections
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def catalog():
    data={}
    spec=json.loads((ROOT/'src/OutputUX.json').read_text('utf8'))
    presentation={t['id']:t for t in spec['tools']}
    assert len(presentation)==len(spec['tools'])==163
    from help_preview import SOURCE
    delta={v['id']:v for v in json.loads(SOURCE.read_text('utf8'))['tools']}
    approved={v['id']:v for v in json.loads((ROOT/'src/ribbon/v2/HelpCatalog.json').read_text('utf8'))}
    with (ROOT/'src/i18n/steps.csv').open(encoding='utf8') as f:
        steps = {row['ID']: [row[k] for k in ('en','vi','zh-Hans')] for row in csv.DictReader(f)}
    assert len(steps) == 163
    examples=json.loads((ROOT/'src/examples.json').read_text('utf8'))
    examples.update(extra_examples())
    with (ROOT/'src/features.csv').open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            key=row['ID']
            titles=[row[k] for k in ('Feature','VI','ZH')]
            route=row['Route']
            case=examples.get(key)
            sample='table' if case else {'spc':'imr','dashboard':'imr','gage':'gage','capability':'capability','pareto':'pareto'}.get(route,'')
            if key=='E03':sample='xr'
            if key=='E09':sample=''
            if key=='F01':sample='gage'
            options=case.get('params','') if case else row['Parameters']
            guide=steps[key]
            example=[]
            if case:
                def fields(values):
                    return '  ·  '.join('—' if v is None else str(v) for v in values)
                example.append(fields(case['rows'][0]))
                if case['other']:example.append('+ '+fields(case['other'][0]))
                if options:example.append(str(options))
                if not case.get('result'):example.append(fields(case['rows'][1]))
                if case.get('result'):example.append('→ '+fields(case['result']))
            if key=='A13':example=['AB12  /  AB13  →  0.75']
            if key=='E13':example=['Measurement  ·  LSL  ·  USL  ·  Target','100.699  ·  96  ·  104  ·  100']
            if key=='E03':example=['X1  ·  X2  ·  X3  ·  X4  ·  X5']
            blocks=sections(key,route,titles,guide,case,example,sample)
            preview=approved[key]
            assert preview['name']==titles[0]
            for t,field in enumerate(('purpose','input','quickUse','output')):
                blocks[t]=[delta[key][field][lang] for lang in ('en','vi','zh-Hans')]
            assert blocks[2]==guide
            help_text=[]
            for i,title in enumerate(titles):
                name='**'+titles[0]+'**'
                if i and title!=titles[0]:name+=' / '+title
                parts=[name]
                for headings,values in zip(HEADINGS,blocks):
                    parts.append('**'+headings[0]+'**'+(' / '+headings[i] if i else ''))
                    parts.append('**'+values[0]+'**')
                    if i and values[i]!=values[0]:parts.append(values[i])
                help_text.append('\n\n'.join(parts))
            assert key not in data and route
            assert presentation[key]['route']==route
            data[key]=dict(OutputKind=presentation[key]['primary_output_type'],Title=titles,Sections=blocks,Guide=guide,SampleLines=example,Search=' '.join([key,*titles,preview['label'],preview['vi'],preview['zh'],row['Aliases'],row['UserFlow'],delta[key]['aliases'],*delta[key]['title'].values(),*guide]),Help=help_text,Route=route,Parameters=options,Example=sample)
    assert len(data)==163
    return data
