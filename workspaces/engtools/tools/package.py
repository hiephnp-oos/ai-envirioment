"""Create reproducible source archives or wrap a separately approved XLAM."""
from pathlib import Path
import argparse,hashlib,zipfile
from check_xlam import ROOT,check,need
def digest(data):return hashlib.sha256(data).hexdigest()
def assemble(release=None):
    dist=ROOT/'dist';dist.mkdir(exist_ok=True)
    paths=['README.md','NOTICE.md','docs/GUIDE.md','docs/RELEASE.md','docs/EXCEL.md','vendor/VBA-JSON/LICENSE']
    if release:
        binary=dist/'EngTools.xlam'
        need(digest(binary.read_bytes())==release.lower(),'Digest mismatch')
        check(binary);paths.append('dist/EngTools.xlam')
        output=dist/'EngTools-v1.0-tested.zip'
        need(not output.exists(),'Archive prior release first')
    else:
        paths.extend(['BUILD.json','Build-EngTools.cmd','Run-EngTools-Tests.cmd','AGENTS.md','SPEC.md','DECISIONS.md'])
        for folder in ('docs','src','tools','tests','templates','vendor'):
            for p in (ROOT/folder).rglob('*'):
                if p.is_file() and not p.is_symlink() and '__pycache__' not in p.parts and p.suffix not in ['.pyc','.xlam','.bin','.frx']:
                    paths.append(p.relative_to(ROOT).as_posix())
        output=dist/'EngTools-v1.0-source.zip'
    manifest={}
    with zipfile.ZipFile(output,'x' if release else 'w') as z:
        for name in sorted(set(paths)):
            content=(ROOT/name).read_bytes();manifest[name]=digest(content)
            z.writestr(zipfile.ZipInfo(name,(2026,12,16,0,0,0)),content,8)
        z.writestr(zipfile.ZipInfo('SHA256SUMS.txt',(2026,12,16,0,0,0)),''.join(f'{h}  {p}\n' for p,h in manifest.items()),8)
    with zipfile.ZipFile(output) as z:
        need(z.testzip() is None,'CRC check failed')
        for name,h in manifest.items():need(digest(z.read(name))==h,name)
        if release:need(digest(z.read('dist/EngTools.xlam'))==release.lower(),'Binary changed')
    checksum=digest(output.read_bytes());output.with_suffix('.zip.sha256').write_bytes((checksum+'  '+output.name+'\n').encode())
    print(output,len(manifest),'files plus manifest',checksum)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--release');assemble(p.parse_args().release)
