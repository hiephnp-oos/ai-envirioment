"""Read-only kit, saved-project and owned-process checks for the RC."""
import hashlib,json,os,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def digest(data):
    return hashlib.sha256(data).hexdigest()

def form_context(app):
    """Attach the verified kit identity and the owned Excel window's DPI to smoke failures."""
    import ctypes
    source=json.loads((ROOT/'BUILD.json').read_text('utf8'))['source']
    try:
        dpi=ctypes.windll.user32.GetDpiForWindow(ctypes.c_void_p(app.Hwnd)) or 'unknown'
    except (AttributeError,OSError):
        dpi='unknown'
    return f'FormSmoke source={source} Excel={app.Version} build={app.Build} DPI={dpi}'

def verify_kit():
    seen=set()
    for entry in (ROOT/'SHA256SUMS.txt').read_text('utf8').splitlines():
        want,name=entry.split('  ',1)
        path=ROOT/name
        if name in seen or path.is_symlink() or not path.resolve().is_relative_to(ROOT) or digest(path.read_bytes())!=want:
            raise ValueError('Missing or modified kit file '+name)
        seen.add(name)
    for group in ('runtime','tools','src','vendor','tests','templates'):
        for path in (ROOT/group).rglob('*'):
            if path.is_file() and '__pycache__' not in path.parts and path.relative_to(ROOT).as_posix() not in seen:
                raise ValueError('Unlisted build input '+path.name)
    return len(seen)

def normalized(code):
    # VBE changes identifier case. Preserve literal spelling, including escaped quotes.
    rows=[]
    for line in code.splitlines():
        if not line.strip() or line.lower().startswith('attribute '):continue
        parts=line.strip().split('"')
        rows.append('"'.join(part if i%2 else part.lower() for i,part in enumerate(parts)))
    return '\n'.join(rows).encode()

def verify_saved(book,payloads):
    expected={p.stem:p for pat in ('src/vba/*.bas','src/forms/*.vba','vendor/VBA-JSON/*.bas') for p in ROOT.glob(pat)}
    hashes={}
    for component in book.VBProject.VBComponents:
        mod=component.CodeModule
        code=mod.Lines(1,mod.CountOfLines) if mod.CountOfLines else ''
        if component.Type==100 and not code.strip():continue
        p=expected.pop(component.Name,None)
        if not p or normalized(code)!=normalized(p.read_text('latin1')):
            raise ValueError('Saved module mismatch '+component.Name)
        hashes[component.Name]=digest(normalized(code))
        if p.suffix=='.vba':
            controls=component.Designer.Controls
            names=[row[1] for row in json.loads(p.with_suffix('.json').read_text())['controls']]
            if controls.Count!=len(names) or any(controls.Item(k).Name!=k for k in names):
                raise ValueError('Saved controls mismatch '+p.stem)
    if expected:raise ValueError('Missing saved components '+str(list(expected)))
    asset=book.Worksheets('_Assets')
    actual={}
    for key,chunk in asset.Range('A1:B'+str(int(asset.Range('F1').Value2))).Value2:
        actual[key]=actual.get(key,'')+chunk
    if actual!=dict(payloads):raise ValueError('Saved add-in payload mismatch')
    from catalog import catalog
    strings=json.loads((ROOT/'src/i18n/strings.json').read_text('utf8'))
    strings.update(json.loads((ROOT/'src/ribbon/v2/labels.json').read_text('utf8')))
    for tool in catalog():strings.setdefault(tool,strings['go'+tool])
    sheet=book.Worksheets('_Strings')
    rows=sheet.Range('A1:D'+str(int(sheet.Range('F1').Value2))).Value2
    expected=[(key,*(item[k] for k in ('en','vi','zh-Hans'))) for key,item in strings.items()]
    if [tuple(x or '' for x in row) for row in rows]!=expected:raise ValueError('Saved strings mismatch')
    return dict(modules=hashes,strings=digest(json.dumps(expected).encode()),assets={k:digest(v.encode()) for k,v in actual.items()})

def chakra_identity(pid):
    """Read the owned process first, independently of PowerShell execution policy."""
    import win32api,win32process,winreg
    data=dict(status='UNVERIFIED',pid=int(pid))
    stage='process open'
    try:
        handle=win32api.OpenProcess(0x410,False,int(pid)) # QUERY_INFORMATION | VM_READ
        try:
            stage='module enumeration'
            paths=[Path(win32process.GetModuleFileNameEx(handle,m)) for m in win32process.EnumProcessModules(handle)]
            observed=[p for p in paths if p.name.casefold()=='chakra.dll']
            if len(observed)!=1:return dict(data,stage=stage,count=len(observed))
            path=observed[0]
        finally:handle.Close()
        stage='module location'
        system=Path(win32api.GetSystemDirectory())
        if path.resolve()!=(system/'chakra.dll').resolve():
            return dict(data,status='HOLD',stage=stage,location='outside System32')
        data['path']=str(path)
        stage='module hash'
        data['sha256']=digest(path.read_bytes())
        stage='file version'
        info=win32api.GetFileVersionInfo(str(path),'\\')
        data['version']='.'.join(str(v) for key in ('FileVersionMS','FileVersionLS') for v in (info[key]>>16,info[key]&65535))
        stage='OS patch inventory'
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,r'SOFTWARE\Microsoft\Windows NT\CurrentVersion') as key:
            for name in ('CurrentBuild','UBR'):data[name]=winreg.QueryValueEx(key,name)[0]
        stage='signature process launch'
        exe=system/'WindowsPowerShell/v1.0/powershell.exe'
        script="""$ErrorActionPreference='Stop'
        $s=Get-AuthenticodeSignature -LiteralPath (Join-Path ([Environment]::SystemDirectory) 'chakra.dll')
        @{publisher=$s.SignerCertificate.Subject;signature=[string]$s.Status} | ConvertTo-Json -Compress"""
        proc=subprocess.run([str(exe),'-NoProfile','-NonInteractive','-Command',script],timeout=25,
                            stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd=system,
                            env=dict(os.environ,PSModulePath=str(exe.parent/"Modules")))
        stage='signature check'
        if proc.returncode:return dict(data,stage=stage,exit=proc.returncode)
        result=json.loads(proc.stdout)
        data.update(signature=result['signature'],publisher=result['publisher'])
        valid=result['signature']=='Valid' and re.search(r'(?:^|,\s*)O=Microsoft Corporation(?:,|$)',result['publisher'] or '')
        data['status']='OBSERVED' if valid and data['sha256']==digest(path.read_bytes()) else 'HOLD'
    except Exception as exc:
        data.update(stage=stage,error=type(exc).__name__,winerror=getattr(exc,'winerror',None),errno=getattr(exc,'errno',None))
    return data
