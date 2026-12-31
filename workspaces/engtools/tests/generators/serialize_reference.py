"""Canonicalize reference JSON after computing in full precision.

Different SIMD/BLAS paths change the final few floating point bits. Twelve
significant digits retain three guard digits over the tightest check (1e-9).
"""
import json

def reference_json(values):
    def canonical(v):
        if isinstance(v, dict):
            return {k:canonical(x) for k,x in v.items()}
        if isinstance(v, (list,tuple)):
            return [canonical(x) for x in v]
        if isinstance(v, float):
            return float(format(v, '.12g'))
        return v
    return json.dumps(canonical(values), indent=2, allow_nan=False)
