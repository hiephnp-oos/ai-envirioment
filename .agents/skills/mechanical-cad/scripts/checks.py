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


def accepts(actual, nominal, tolerance):
    if (
        not all(
            type(x) in (int, float) and isfinite(x)
            for x in (actual, nominal, tolerance)
        )
        or tolerance < 0
    ):
        raise ValueError("expected finite measurements and nonnegative tolerance")
    return abs(actual - nominal) <= tolerance


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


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
        json.dumps(measured, allow_nan=False)
        self.rows[key] = dict(
            status=status, value=measured, passed=ok, kind="predicate"
        )

    def within(self, key, actual, nominal, tolerance):
        self.record(
            key,
            accepts(actual, nominal, tolerance),
            [actual, nominal, tolerance],
        )

        self.rows[key]["kind"] = "numeric"

    def report(self, paths):
        rows = {k: self.rows.get(k, dict(status="NOT CHECKED")) for k in self.required}
        states = {v["status"] for v in rows.values()}
        files = unique((Path(p).name, digest(p)) for p in paths)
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


def verify(directory, contract, artifacts):
    """Map each required ID to (nominal, tolerance) or None for predicates."""
    directory = Path(directory)
    try:
        data = json.loads(
            (directory / "validation.json").read_text(), object_pairs_hook=unique
        )
        json.dumps(data, allow_nan=False)
        rows, hashes = data["checks"], data["sha256"]
        if not (
            contract
            and artifacts
            and data["status"] == "PASS"
            and all(ok is True for ok in data.get("negative", {}).values())
            and isinstance(rows, dict)
            and isinstance(hashes, dict)
            and set(contract) == set(rows)
            and len(artifacts) == len(hashes)
            and set(artifacts) == set(hashes)
        ):
            return False
        for key, limit in contract.items():
            row = rows[key]
            if row["status"] != "PASS" or row["passed"] is not True:
                return False
            if limit is None:
                if row["kind"] != "predicate":
                    return False
                continue
            nominal, tol = limit
            actual, n, t = row["value"]
            if (
                row["kind"] != "numeric"
                or (n, t) != (nominal, tol)
                or not accepts(actual, n, t)
                or not accepts(actual, nominal, tol)
            ):
                return False
        return all(
            Path(name).name == name
            and (directory / name).is_file()
            and digest(directory / name) == hashes[name]
            for name in artifacts
        )
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError, OSError):
        return False
