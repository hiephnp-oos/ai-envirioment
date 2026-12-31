"""Reproduce this exact offline candidate from a verified extraction."""
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from pathlib import Path
from rc_verify import ROOT,verify_kit,digest

def repack(dest):
    verify_kit()
    manifest=(ROOT/'SHA256SUMS.txt').read_text('utf8').splitlines()
    names=[entry.split('  ',1)[1] for entry in manifest]+['SHA256SUMS.txt']
    dest.parent.mkdir(exist_ok=True,parents=True)
    with ZipFile(dest,'x') as z:
        for name in names:
            info=ZipInfo(name,(2026,12,19,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,(ROOT/name).read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=6)
    with ZipFile(dest) as z:
        if z.namelist()!=names or z.testzip() is not None:raise ValueError('Invalid archive')
        for line in manifest:
            sha,name=line.split('  ',1)
            if digest(z.read(name))!=sha:raise ValueError(name)
    print(len(names),'files. CRC and SHA-256 verified.',digest(dest.read_bytes()))

if __name__=='__main__':repack(ROOT/'dist/Engtools-v1.0.zip')
