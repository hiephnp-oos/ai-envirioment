"""Rewrite docs/validation/Help-*.md from the tool catalog."""
from catalog import catalog
from check_xlam import ROOT

if __name__ == '__main__':
    tools = catalog().values()
    for i, locale in enumerate(('en', 'vi', 'zh-Hans')):
        body = ''.join('## ' + t['Help'][i].rstrip('\n') + '\n\n' for t in tools)
        (ROOT / f'docs/validation/Help-{locale}.md').write_bytes(('# EngTools 1.0\n\n' + body).encode())
