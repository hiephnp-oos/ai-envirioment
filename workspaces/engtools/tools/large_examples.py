"""Large teaching datasets: Load example reuses the data proven by the volume tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# A27 has no input data. E08 and H10 keep their two-phase / approved-plan lessons.
KEEP = {'A27', 'E08', 'H10'}
NEEDS_ENVIRONMENT = ('setup', 'files', 'select', 'headers', 'blocks', 'tool')


def large_cases():
    cases = json.loads((ROOT / 'tests/volume_cases.json').read_text('utf8'))['cases']
    return {k: c for k, c in cases.items() if k not in KEEP and not any(c.get(x) for x in NEEDS_ENVIRONMENT)}


def enlarge(key, sample, cases):
    case = cases.get(key)
    if not case:
        return sample
    formulas, hidden = case.get('formulas') or {}, case.get('hide_rows') or []
    return dict(sample, rows=case['data'], other=case.get('other') or [], params=case.get('params') or '',
                options={}, data_rows=len(case['data']) - 1, volume=True, formulas=formulas, hidden_rows=hidden,
                native_setup=dict(formulas=formulas, hidden_rows=hidden))
