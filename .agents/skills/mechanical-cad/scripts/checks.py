"""Small B-Rep checks. Lengths in mm, volumes in mm³."""

from hashlib import sha256
from pathlib import Path
from math import isfinite
import json
import build123d as b


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def inspect(shape):
    box = shape.bounding_box()
    return dict(
        name=shape.label,
        low=list(box.min),
        high=list(box.max),
        solids=len(shape.solids()),
        faces=len(shape.faces()),
        volume=shape.volume,
        children=[inspect(c) for c in shape.children],
    )


def valid(shape):
    return bool(
        shape
        and shape.is_valid
        and shape.solids()
        and all(s.is_valid and s.volume > 0 for s in shape.solids())
    )


def volume(shape):
    if shape is None:
        return 0.0
    if isinstance(shape, b.ShapeList):
        return sum(volume(piece) for piece in shape)
    if not shape.is_valid:
        raise ValueError("invalid boolean result")
    return sum(s.volume for s in shape.solids())


def delta(a, b):
    """Bidirectional difference in the original datum frame."""
    return volume(a - b) + volume(b - a)


def pair(a, b):
    return volume(a & b), a.distance_to(b)


def roundtrip(shape, path, limit):
    if not valid(shape) or not b.export_step(shape, str(path)):
        raise ValueError("STEP export failed")
    copy = b.import_step(str(path))

    def compare(a, c):
        if a.label != c.label or not valid(c) or len(a.children) != len(c.children):
            return False
        if a.children:
            return all(compare(x, y) for x, y in zip(a.children, c.children))
        return (
            bool(a.label)
            and a.label == c.label
            and len(a.solids()) == len(c.solids())
            and delta(a, c) <= limit
        )

    return copy, compare(shape, copy)


class Evidence:
    def __init__(self, required):
        self.required = list(required)
        if not self.required or len(set(self.required)) != len(self.required):
            raise ValueError("empty or duplicate contract")
        self.rows = {}

    def record(self, key, ok, measured=None):
        if key not in self.required or key in self.rows:
            raise ValueError(key)
        status = "PASS" if ok is True else "FAIL" if ok is False else "NOT CHECKED"
        self.rows[key] = dict(status=status, value=measured)

    def within(self, key, actual, nominal, tolerance):
        self.record(
            key,
            bool(isfinite(actual) and abs(actual - nominal) <= tolerance),
            [actual, nominal, tolerance],
        )

    def report(self, paths):
        rows = {k: self.rows.get(k, dict(status="NOT CHECKED")) for k in self.required}
        states = {v["status"] for v in rows.values()}
        files = {Path(p).name: digest(p) for p in paths}
        status = (
            "FAIL"
            if "FAIL" in states
            else "PASS"
            if states == {"PASS"} and files
            else "NOT CHECKED"
        )
        return dict(status=status, checks=rows, sha256=files)


if __name__ == "__main__":
    import sys

    for path in sys.argv[1:]:
        print(json.dumps(dict(sha256=digest(path), mm=inspect(b.import_step(path)))))


def verify(directory, required, artifacts):
    """Check against an independently supplied contract, not just report keys."""
    directory = Path(directory)
    data = json.loads((directory / "validation.json").read_text())
    rows, hashes = data["checks"], data["sha256"]
    return bool(
        required
        and artifacts
        and data["status"] == "PASS"
        and set(required) == set(rows)
        and set(artifacts) == set(hashes)
        and all(row["status"] == "PASS" for row in rows.values())
        and all(
            Path(name).name == name
            and (directory / name).is_file()
            and digest(directory / name) == hashes[name]
            for name in artifacts
        )
    )
