"""Exercise the standalone Python runtime and its module search path without starting Excel."""
import importlib.util
import sys
from pathlib import Path

import win32process
import build
from progress import status
from check_xlam import ROOT, need, ribbon, source, ET

runtime = ROOT / 'runtime'
need(sys.flags.isolated and sys.maxsize > 2**32, 'An isolated 64-bit runtime is required')
need(Path(sys.executable).resolve().parent == runtime, 'Unexpected Python interpreter')
for name in ['win32process','win32api','pywintypes','pythoncom','win32com','_win32sysloader']:
    need(Path(importlib.util.find_spec(name).origin).resolve().is_relative_to(runtime), name)
for path in ('win32com/client/__init__.py','pythoncom313.dll','pywintypes313.dll','LICENSE.txt',
             'win32/license.txt','win32com/License.txt'):
    need((runtime / path).is_file(), path)
need(len(list(build.payloads())) == 21, 'Missing add-in assets')
ribbon(ET.parse(ROOT / 'src/ribbon/customUI14.xml').getroot(), source())
status('Offline x64 Python, pywin32 module paths and builder assets OK. Excel not started.')
