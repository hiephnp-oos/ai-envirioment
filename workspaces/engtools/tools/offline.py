"""Assemble the separate Windows build kit. Never add native files to the source repo."""
import hashlib
import io
import tempfile
import subprocess
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile, ZipInfo

from check_xlam import ROOT, need
from package import assemble, digest

PYTHON = ('https://www.python.org/ftp/python/3.13.17/python-3.13.17-embed-amd64.zip',
          '9e35319bffedab8b36ad44d8f377cb4f1733bcec257a0b6d04d94f01486ddb38')
WIN32 = ('https://files.pythonhosted.org/packages/e3/28/e0a1909523c6890208295a29e05c2adb2126364e289826c0a8bc7297bd5c/pywin32-311-cp313-cp313-win_amd64.whl',
         '718a38f7e5b058e76aee1c56ddd06908116d35147e133427e59a3983f703a20d')


def verified(spec):
    url, expected = spec
    with urlopen(url, timeout=90) as response:
        payload = response.read()
    need(digest(payload) == expected, 'Unexpected SHA-256 from ' + url)
    return ZipFile(io.BytesIO(payload))


def offline():
    assemble()
    dist = ROOT / 'dist'
    final = dist / 'Engtools-v1.0.zip'
    with tempfile.TemporaryDirectory(dir=dist) as temp:
        staged = Path(temp) / final.name
        populate(staged,dist)
        staged.replace(final)
    print(final, digest(final.read_bytes()))


def populate(dest,dist):
    manifest = {}

    with ZipFile(dist / 'EngTools-v1.0-source.zip') as source, verified(PYTHON) as py, verified(WIN32) as wheel, ZipFile(dest, 'w') as archive:
        def add(name, body):
            need(name not in manifest and '..' not in name.split('/') and not name.startswith('/'), name)
            archive.writestr(ZipInfo(name, (2026, 12, 16, 0, 0, 0)), body, 8)
            manifest[name] = digest(body)

        for name in source.namelist():
            if name != 'SHA256SUMS.txt':
                add(name, source.read(name))
        for name in py.namelist():
            if name != 'python313._pth':
                add('runtime/' + name, py.read(name))
        add('runtime/python313._pth', b'python313.zip\r\n.\r\nwin32\r\nwin32/lib\r\n../tools\r\n')
        for name in wheel.namelist():
            if name.startswith('pywin32_system32/'):
                add('runtime/' + Path(name).name, wheel.read(name))
            elif (name == 'pythoncom.py' or name.lower() in ('win32/license.txt','win32com/license.txt')
                  or name.startswith(('win32com/', 'win32/lib/')) and name.endswith('.py') and '/test/' not in name and '/demos/' not in name
                  or name.startswith('win32/') and name.endswith('.pyd')):
                add('runtime/' + name, wheel.read(name))
        add('runtime/PROVENANCE.txt', ('CPython embeddable 3.13.17 and selected pywin32 311 modules. Original license files alongside modules.\n' +
            ''.join(url+'\nSHA256 '+sha+'\n' for url,sha in (PYTHON, WIN32))).encode())
        try:
            revision = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip()
        except (OSError, subprocess.CalledProcessError):
            revision = 'local source'
        add('BUILD.json', json.dumps(dict(product='EngTools',version='1.0',source=revision,
            baseline='a426d5609082',qa_full_baseline='a426d5609082',prior_source_sha256='22b7a6aa89719e924024cf56b0fd99691ce0e1d3fbf00820b8f9d4fadfa0f88f',
            help_delta_sha256='4eb1a94bdbf948fed7d9c8b5765664ec14b176fc3d4593ab2712eed4b36a8bb4',
            ribbon='Modular V2',qa_delta_sha256='aacfaf19557e76e7ea223dae9a14d562a926dede0351f6034aa16d8238756bce',
            coverage='docs/validation/RunnerCoverage.csv',excel='PENDING',status='Excel validation candidate',seed_count=438,tool_count=146,xlam_sha256=None,regression='NOT RUN',payloads=len(manifest)),indent=2).encode())
        add('SHA256SUMS.txt', ''.join(f'{h}  {n}\n' for n,h in manifest.items()).encode())

    with ZipFile(dest) as z:
        need(z.testzip() is None, 'ZIP integrity')
        for name,h in manifest.items():
            need(digest(z.read(name)) == h, name)
if __name__ == '__main__':
    offline()
