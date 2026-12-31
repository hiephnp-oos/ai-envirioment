"""Read-only OPC inspection. No Office or macro execution."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re,posixpath,sys
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
UI='http://schemas.microsoft.com/office/2007/relationships/ui/extensibility'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
MAIN='application/vnd.ms-excel.addin.macroEnabled.main+xml'
def need(ok,reason):
    if not ok:raise ValueError(reason)
def xml(z,p):
    try:return ET.fromstring(z.read(p))
    except Exception as ex:raise ValueError(p+': '+str(ex)) from ex
def icon(node):
    base=ROOT/'src/ribbon'
    key=node.get('id')
    tag=node.get('tag','')
    if re.fullmatch('[A-I][0-9]{2}',tag):
        size='PNG32' if node.get('size')=='large' else 'PNG16'
        return base/'v2'/size/(tag+'.png')
    return base/'icons'/({'workspaceMenu':'settings','center':'help'}.get(key,key)+'.png')

def ribbon(tree,source):
    need(tree.get("onLoad")=="Loaded" and "Public Sub Loaded(ByVal ui As Office.IRibbonUI)" in source,"onLoad")
    need(tree.tag=='{http://schemas.microsoft.com/office/2009/07/customui}customUI','customUI14 root')
    seen=set()
    checked=set()
    for el in tree.iter():
        if 'id' in el.attrib:
            key=el.attrib['id'];need(key not in seen,'duplicate '+key);seen.add(key)
        for k,v in el.attrib.items():
            if k=="onLoad":continue
            if not k.startswith(('on','get','loadImage')):continue
            tail={'onAction':'','getLabel':r'\s*,\s*ByRef \w+ As Variant','getEnabled':r'\s*,\s*ByRef \w+ As Variant'}
            tail['getTitle']=tail['getLabel']
            tail['getScreentip']=tail['getSupertip']=tail['getVisible']=tail['getPressed']=tail['getLabel']
            if el.tag.endswith('}checkBox'):tail['onAction']=r'\s*,\s*ByVal \w+ As Boolean'
            signature=(k,v,tail.get(k))
            if signature in checked:continue
            checked.add(signature)
            need(k in tail and re.fullmatch(r'\w+',v) and len(re.findall(r'^Public Sub '+v+r'\((?:ByVal )?\w+ As (?:Office\.)?IRibbonControl'+tail[k]+r'\)',source,re.I|re.M))==1,'callback '+k+' '+v)
    need(seen,'empty Ribbon')
def source():
    return '\n'.join(p.read_text('ascii') for p in (ROOT/'src/vba').glob('*.bas'))
def check(path):
    with ZipFile(path) as z:
        names=z.namelist()
        need(len({unquote(p).casefold() for p in names})==len(names),'duplicate ZIP path')
        bad=z.testzip();need(not bad,'CRC '+str(bad))
        for p in names:
            need(posixpath.normpath(p)==p.rstrip('/') and not p.startswith('/') and '\\' not in p and '..' not in p.split('/'),p)
            if p.endswith(('.xml','.rels')):xml(z,p)
        def target(owner,suffix,rid=None):
            folder,file=posixpath.split(owner)
            part=posixpath.join(folder,'_rels',file+'.rels')
            rels=xml(z,part)
            need(rels.tag=='{'+REL+'}Relationships',part)
            need(len(set(a.get('Id') for a in rels))==len(rels),part+' duplicate relationship')
            office='http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
            expected={'vbaProject':'http://schemas.microsoft.com/office/2006/relationships/vbaProject','ui/extensibility':UI}.get(suffix,office+suffix)
            items=[a for a in rels if a.get('Type')==expected and (not rid or a.get('Id')==rid)]
            need(len(items)==1 and items[0].get('TargetMode')!='External',part+' '+suffix)
            p=posixpath.normpath(posixpath.join(folder,unquote(items[0].attrib['Target']))).lstrip('/')
            need(p in names and z.getinfo(p).file_size,p)
            return p
        book=target('','officeDocument')
        need(xml(z,book).tag.split('}')[-1]=='workbook',book)
        types=xml(z,'[Content_Types].xml')
        need([a.get('ContentType') for a in types if a.get('PartName')=='/'+book]==[MAIN],book+' content type')
        target(book,'vbaProject')
        ui=target('','ui/extensibility')
        tree=xml(z,ui);ribbon(tree,source())
        for el in tree.iter():
            if el.get('image'):
                part=target(ui,'image',el.get('image'))
                need(any(t.get('Extension')=='png' and t.get('ContentType')=='image/png' for t in types),part+' content type')
                pixels=32 if el.get('size')=='large' else 16
                png=z.read(part)
                need(png[:8]==bytes.fromhex('89504e470d0a1a0a') and png[16:24]==pixels.to_bytes(4,'big')*2 and png[25]==6,part+' expected RGBA PNG')
                need(png==icon(el).read_bytes(),part+' unexpected icon')

CONTENT='http://schemas.openxmlformats.org/package/2006/content-types'
RIBBON='customUI/customUI14.xml'
IMAGES='http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
def serialize(element,ns):
    ET.register_namespace('',ns)
    return ET.tostring(element,encoding='utf-8',xml_declaration=True)

def embed(src,dst):
    # Accept an Excel-created raw workbook or an existing EngTools build.
    # No component of the VBA project or any worksheet is rewritten.
    ui=(ROOT/'src/ribbon/customUI14.xml').read_bytes()
    tree=ET.fromstring(ui)
    ribbon(tree,source())
    rels=ET.Element('{'+REL+'}Relationships')
    assets={}
    for node in tree.iter():
        if not node.get('image'):continue
        name=node.attrib['id']
        need(re.fullmatch(r'[A-Za-z0-9_]+',name) and node.get('image')=='ico_'+name,name+' missing image')
        relative='images/'+name+'.png'
        ET.SubElement(rels,'{'+REL+'}Relationship',Id='ico_'+name,Type=IMAGES,Target=relative)
        assets['customUI/'+relative]=icon(node).read_bytes()
    with ZipFile(src) as a:
        need(not any('signature' in n.lower() for n in a.namelist()),'Signed package: use an unsigned build')
        root=xml(a,'_rels/.rels')
        old=[r for r in root if r.get('Type')==UI]
        if old:
            need(len(old)==1 and old[0].get('Target')==RIBBON and old[0].get('Id')=='engRibbon','Unexpected existing UI')
            prior=xml(a,RIBBON)
            def structure(t):
                return [(n.tag,{k:v for k,v in n.attrib.items() if k!='image'}) for n in t.iter()]
            need(structure(prior)==structure(tree),'Existing commands differ from EngTools')
        else:
            ET.SubElement(root,'{'+REL+'}Relationship',Id='engRibbon',Type=UI,Target=RIBBON)
            assets['_rels/.rels']=serialize(root,REL)
        types=xml(a,'[Content_Types].xml')
        png=[e for e in types if e.get('Extension','').lower()=='png']
        if not png:
            types.insert(0,ET.Element('{'+CONTENT+'}Default',Extension='png',ContentType='image/png'))
            assets['[Content_Types].xml']=serialize(types,CONTENT)
        assets[RIBBON]=ui
        assets['customUI/_rels/customUI14.xml.rels']=serialize(rels,REL)
        with ZipFile(dst,'x',8) as b:
            for part in a.infolist():
                if part.filename not in assets:b.writestr(part,a.read(part))
            for name,data in sorted(assets.items()):
                b.writestr(name,data)
    check(dst)
    with ZipFile(src) as a,ZipFile(dst) as b:
        for name in a.namelist():
            if name.startswith('xl/'):need(a.read(name)==b.read(name),'Unexpected change to '+name)

if __name__=='__main__':check(sys.argv[1]);print('OPC and source callbacks OK')
