"""Materialize native controls from the approved V2 catalog. Never draw icons."""
import csv,json,hashlib,re
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
UI=ROOT/'src/ribbon/v2'
layout=json.loads((UI/'Layout.json').read_text('utf8'))
mapping={r['id']:r for r in csv.DictReader((UI/'RibbonMapping.csv').open(encoding='utf-8-sig'))}
def generate():
    labels={}
    html=(UI/'Approved_Modular_Ribbon.html').read_bytes()
    assert hashlib.sha256(html).hexdigest()==layout['prototype_sha256']
    def localized(name):
        line=next(v for v in html.decode().splitlines() if v.startswith('const '+name+'='))
        return {k:(en,vi,zh) for k,en,vi,zh in re.findall(r"(\w+):tr\('([^']*)','([^']*)','([^']*)'\)",line)}
    groups=localized('groups')
    main={**groups,**localized('mainNames')}
    tabs=[(name,)*3 for name,_,_ in localized('tabNames').values()]  # tab names never translate
    root=ET.Element('customUI',xmlns='http://schemas.microsoft.com/office/2009/07/customui',onLoad='Loaded')
    bar=ET.SubElement(ET.SubElement(root,'ribbon'),'tabs')
    def item(parent,kind,key,translations,**attrs):
        labels[key]=dict(zip(['en','vi','zh-Hans'],translations,strict=True))
        return ET.SubElement(parent,kind,id=key,getLabel='ButtonLabel',**attrs)
    footers=json.loads((UI/'GroupLabels.json').read_text('utf8'))
    def separator(parent,key,translations):
        labels[key]=dict(zip(['en','vi','zh-Hans'],translations,strict=True))
        ET.SubElement(parent,'menuSeparator',id=key,getTitle='ButtonLabel')
    def group(parent,key):
        return item(parent,'group',key,[footers[key][lang] for lang in ('en','vi','zh-Hans')])
    def tool(parent,prefix,k):
        r=mapping[k]
        attrs={'tag':k,'image':'ico_'+prefix+k,'onAction':'Click','getEnabled':'Enabled'}
        if prefix=='direct' and r['optional_size']=='large':attrs['size']='large'
        item(parent,'button',prefix+k,[r['ribbon_'+lang] for lang in ('en','vi','zh')],**attrs)
    home=item(bar,'tab','engTab',['EngTools']*3)
    for c,shortcuts in layout['main_shortcuts'].items():
        g=group(home,'band'+c)
        menu=item(g,'menu','group'+c,main[c],size='large',image='ico_group'+c)
        for n,section in enumerate(layout['sections'][c]):
            separator(menu,f'sep_{c}{n}',section['name'])
            for k in section['ids']:tool(menu,'go',k)
        for k in shortcuts:tool(g,'quick',k)
    support=group(home,'supportGroup')
    item(support,'button','findTools',['Explorer','Khám phá','工具浏览'],image='ico_findTools',size='large',onAction='Click',getEnabled='Enabled')
    settings=item(support,'menu','workspaceMenu',['Settings','Cài đặt','设置'],image='ico_workspaceMenu')
    item(support,'button','center',['Help','Trợ giúp','帮助'],image='ico_center',onAction='Click',getEnabled='Enabled')
    for i,(title,codes) in enumerate(layout['optional_tabs'].items()):
        assert title==tabs[i][0]
        key='workspace'+str(i)
        if i==0:separator(settings,'sep_tabs',['Workspace tabs','Tab làm việc','工作区选项卡'])
        item(settings,'checkBox','show'+str(i),tabs[i],getPressed='WorkspaceState',onAction='ToggleWorkspace')
        tab=item(bar,'tab',key,tabs[i],getVisible='WorkspaceState')
        for j,(_,large,small) in enumerate(layout['optional_groups'][title]):
            g=group(tab,f'opt{i}_{j}')
            for k in large:tool(g,'direct',k)
            for n,k in enumerate(small):
                if isinstance(k,str):tool(g,'direct',k);continue
                more=item(g,'menu',f'more_{i}_{j}_{n}',['More','Thêm','更多'],tag=k[0],image=f'ico_more_{i}_{j}_{n}')
                for hidden in k:tool(more,'direct',hidden)
    for i,(name,enabled) in enumerate(layout['presets'].items()):
        if i==0:separator(settings,'sep_views',['Quick views','Chế độ xem nhanh','快速视图'])
        item(settings,'button','presetView'+str(i),[name,['Chỉ tab chính','Năng suất','Chất lượng','Hiện tất cả'][i],['仅主页','效率','质量','全部显示'][i]],onAction='WorkspaceChoice',
             tag=''.join('1' if t in enabled else '0' for t in layout['optional_tabs']))
    for i,lang in enumerate(['English','Tiếng Việt','简体中文']):
        if i==0:separator(settings,'sep_language',['Language','Ngôn ngữ','语言'])
        item(settings,'checkBox','uiLang'+str(i),[lang]*3,getPressed='WorkspaceState',onAction='ToggleWorkspace')
    separator(settings,'sep_analysis',['Analysis','Phân tích','分析'])
    item(settings,'button','settings',['Analysis settings','Cài đặt phân tích','分析设置'],onAction='Click',getEnabled='Enabled',image='ico_settings')
    keys=json.loads((UI/'RibbonTooltips.json').read_text('utf8'))['controlToKey']
    controls={el.get('id'):el for el in root.iter() if el.tag in ('button','menu','checkBox') and not el.get('id').startswith('more_')}
    assert controls.keys()==keys.keys() and len(keys)==377
    for el in controls.values():
        el.attrib.update(getScreentip='HelpScreenTip',getSupertip='HelpSuperTip')
    ET.indent(root)
    return ET.tostring(root,encoding='unicode')+'\n',labels

if __name__=='__main__':
    xml,labels=generate()
    (UI.parent/'customUI14.xml').write_text(xml,encoding='utf8')
    (UI/'labels.json').write_text(json.dumps(labels,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
