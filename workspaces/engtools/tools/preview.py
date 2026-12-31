"""Generate a local, non-executing Ribbon preview from the actual package resources."""
import base64,json,sys
from pathlib import Path
from zipfile import ZipFile
from check_xlam import check,xml,RIBBON,ROOT
check(sys.argv[1])
labels=json.loads((ROOT/'src/i18n/strings.json').read_text('utf8'))
with ZipFile(sys.argv[1]) as archive:
    tree=xml(archive,RIBBON)
    relationships={node.get('Id'):node.get('Target') for node in xml(archive,'customUI/_rels/customUI14.xml.rels')}
    def item(el):
        key=el.attrib['id']
        return dict(id=key,label=labels[key]['en'],png=base64.b64encode(archive.read('customUI/'+relationships[el.get('image')])).decode())
    data=[dict(**item(menu),children=[item(q) for q in menu]) for menu in tree.findall('.//{*}menu')]
template=(ROOT/'src/ribbon/preview.html').read_text('utf8')
Path(sys.argv[2]).write_text(template.replace('/*MENU_DATA*/',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')
