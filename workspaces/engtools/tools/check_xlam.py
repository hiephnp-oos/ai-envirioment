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
def ribbon(tree,source):
    need(tree.get("onLoad")=="Loaded" and "Public Sub Loaded(ByVal ui As Office.IRibbonUI)" in source,"onLoad")
    need(tree.tag=='{http://schemas.microsoft.com/office/2009/07/customui}customUI','customUI14 root')
    seen=set()
    for el in tree.iter():
        if 'id' in el.attrib:
            key=el.attrib['id'];need(key not in seen,'duplicate '+key);seen.add(key)
        for k,v in el.attrib.items():
            if k=="onLoad":continue
            if not k.startswith(('on','get','loadImage')):continue
            tail={'onAction':'','getLabel':r'\s*,\s*ByRef \w+ As Variant','getEnabled':r'\s*,\s*ByRef \w+ As Variant'}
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
            if el.get('image'):target(ui,'image',el.get('image'))
def embed(src,dst):
    ET.register_namespace('',REL)
    with ZipFile(src) as a,ZipFile(dst,'x',8) as b:
        rel='_rels/.rels';root=xml(a,rel)
        ET.SubElement(root,'{'+REL+'}Relationship',Id='engRibbon',Type=UI,Target='customUI/customUI14.xml')
        for entry in a.infolist():
            b.writestr(entry,ET.tostring(root,encoding='utf-8',xml_declaration=True) if entry.filename==rel else a.read(entry))
        b.write(ROOT/'src/ribbon/customUI14.xml','customUI/customUI14.xml')
    check(dst)
if __name__=='__main__':check(sys.argv[1]);print('OPC and source callbacks OK')
