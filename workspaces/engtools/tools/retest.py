"""Build if needed, then rerun only the failed cases of both suites."""
import csv, hashlib, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script, *args):
    return subprocess.call([sys.executable, '-B', '-X', 'utf8', '-u', str(ROOT / 'tools' / script), *args])


def built():
    try:
        made = json.loads((ROOT / 'dist/BUILD.json').read_text('utf8'))
        source = json.loads((ROOT / 'BUILD.json').read_text('utf8'))['source']
        return made['source'] == source and made['xlam_sha256'] == hashlib.sha256((ROOT / 'dist/EngTools.xlam').read_bytes()).hexdigest()
    except (OSError, ValueError, KeyError):
        return False


def latest_failures(pattern, column, fallback):
    """Failures of the newest local result; the shipped list when nothing ran here yet."""
    results = sorted(ROOT.glob(pattern), key=lambda p: p.stat().st_mtime)
    if not results:
        return fallback
    with results[-1].open(encoding='utf-8-sig', newline='') as stream:
        return [row[column] for row in csv.DictReader(stream) if row.get('Status', row.get('status')) == 'FAIL']


def main():
    if not built():
        print('Building EngTools first...')
        (ROOT / 'dist').mkdir(exist_ok=True)
        if run('runtime_check.py') or run('build.py') or not built():
            print('Build failed. Nothing was tested.')
            return 1
    known = json.loads((ROOT / 'tests/retest.json').read_text('utf8'))
    volume = latest_failures('test-results/Volume-*/VolumeResults.csv', 'Case', known['volume'])
    old = latest_failures('dist/Validation/*/TestResults.csv', 'case', known['regression'])
    code = 0
    if volume:
        print('Large datasets to retest:', ' '.join(volume))
        code |= run('volume_runner.py', *volume)
    if old:
        print('Regression cases to retest:', ' '.join(old))
        print('I11 / I17 ask you to confirm Undo: click the confirmation when it appears.')
        code |= run('excel_runner.py', 'group', 'I', '--cases', ','.join(old), '--timeout', '600')
    if not volume and not old:
        print('No failed case in the latest results.')
    return code


if __name__ == '__main__':
    sys.exit(main())
