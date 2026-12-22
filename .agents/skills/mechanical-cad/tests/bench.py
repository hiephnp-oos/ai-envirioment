"""Synthetic qualification. Run in a fresh external output directory."""

import sys
from pathlib import Path
from math import pi, sin, acos, radians, sqrt
from shutil import copyfile
import json


def offline(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto"}:
        raise PermissionError(event)


sys.addaudithook(offline)
here = Path(__file__).resolve().parent
root = here if (here / "checks.py").exists() else here.parent
sys.path.insert(0, str(root / "scripts"))
from checks import b, valid, volume, delta, pair, digest, verify, Evidence, roundtrip
from views import packet, review_views

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
if any(out.iterdir()):
    raise ValueError("use a new directory")
eps = 1e-5  # mm³ numerical budget for these fixtures only
names = ["Shaft", "Housing", "Adapter", "Plate", "Valve"]
required = [n + "." + k for n in names for k in ("solid", "step")]
contract = dict.fromkeys(
    required + "groove bore seal original hole states colors views".split()
)
contract.update(
    length=(35, 0.001),
    shoulder=(12, 0.001),
    chamfer=(pi * 5.5**2, 0.001),
    mate=(0.1, 0.001),
    envelope=(20.955, 0.001),
    thread_land=(196 / 25.4, 0.001),
    immutable=(0, eps),
)
artifacts = [n + ".step" for n in names] + [
    "Original.step",
    "review.png",
    "bench.py",
    "requirements.txt",
    "checks.py",
    "views.py",
]
e = Evidence(contract)
images = []
files = []


def cylinder(r, z0, z1, x=0):
    return b.Pos(x, 0, (z1 + z0) / 2) * b.Cylinder(r, z1 - z0)


def model(name, shape):
    s = shape.solids()[0] if not shape.children and len(shape.solids()) == 1 else shape
    s.label = name
    e.record(name + ".solid", valid(s))
    path = out / (name + ".step")
    c, ok = roundtrip(s, path, eps)
    files.append(path)
    e.record(name + ".step", ok)
    parts = list(s.children) or [s]
    views = review_views(
        parts,
        transverse={"Valve": 3, "Adapter": 5}.get(name, s.bounding_box().center().Z),
        explode=6 if s.children else None,
    )
    images.append((name, views))
    return c


def clear(part, gauge):
    return volume(part & gauge) <= eps


# T01 lathe profile, Z origin on the large end
large, small, shoulder, length, bevel = 10, 6, 12, 35, 0.5
profile = b.Plane.XZ * b.Polygon(
    (0, 0),
    (large, 0),
    (large, shoulder),
    (small, shoulder),
    (small, length - bevel),
    (small - bevel, length),
    (0, length),
    align=None,
)
shaft = model("Shaft", b.revolve(profile, axis=b.Axis.Z))
e.within("length", shaft.bounding_box().size.Z, 35, 0.001)
e.within(
    "shoulder",
    shaft.faces().filter_by(b.Axis.Z).sort_by(b.Axis.Z)[1].center().Z,
    12,
    0.001,
)
e.within("chamfer", shaft.faces().sort_by(b.Axis.Z)[-1].area, pi * 5.5**2, 0.001)

# T02 internal gland, nominal radial clearance to a radius 8 stem
inner, outer, depth, width = 8.1, 14, 1.5, 2.4
housing = model(
    "Housing",
    cylinder(outer, 0, 10)
    - cylinder(inner, -1, 11)
    - cylinder(inner + depth, 5 - width / 2, 5 + width / 2),
)
gland = cylinder(9.6, 3.8, 6.2) - cylinder(8.1, 3, 7)
e.record(
    "groove",
    clear(housing, gland)
    and abs(housing.volume - (pi * (196 - 8.1**2) * 10 - gland.volume)) < eps,
)
overlap, gap = pair(housing, cylinder(8, -1, 11))
e.within("mate", gap if overlap <= eps else -1, 0.1, 0.001)

# T03 simplified external G1/2 envelope, 14 TPI. No helical thread.
major, thread_length, bore = 20.955, 14, 5
adapter = model(
    "Adapter",
    (cylinder(major / 2, 0, thread_length) + cylinder(15, -4, 0))
    - cylinder(bore, -5, 15),
)
end = adapter.faces().sort_by(b.Axis.Z)[-1]
e.within("envelope", end.bounding_box().size.X, 20.955, 0.001)
pitch = 25.4 / 14
land = adapter & cylinder(16, 0, 14)
e.within("thread_land", land.bounding_box().size.Z / pitch, 14 * 14 / 25.4, 0.001)
e.record(
    "bore",
    clear(adapter, cylinder(5, -5, 15))
    and abs(end.area - pi * (10.4775**2 - 25)) < eps,
)
e.record(
    "seal",
    any(
        abs(f.center().Z) < 0.001 and abs(f.area - pi * (225 - 10.4775**2)) < 0.001
        for f in adapter.faces()
    ),
)

# T04 asymmetric datum, fixed left half
src = out / "Original.step"
b.export_step(b.Box(40, 20, 6) - cylinder(2, -4, 4, -10), str(src))
files.append(src)
before = digest(src)
base = b.import_step(str(src))
tool = cylinder(3, -4, 4, 10)
plate = model("Plate", base - tool)
fixed = b.Pos(-10, 0, 0) * b.Box(20, 22, 8)
e.record("original", before == digest(src))
e.within("immutable", delta(base & fixed, plate & fixed), 0, eps)
e.record("hole", clear(plate, tool) and abs(base.volume - plate.volume - 54 * pi) < eps)

# T05 two touching disks. Measure the common through window using the
# complementary material of each actual disk in a shared 2 mm slab.
radius, offset, port = 15, 8, 2
blank = cylinder(radius, 0, 2)
disk = (blank - cylinder(port, -1, 3, offset)).solids()[0]
disk.label, disk.color = "Seat", b.Color("blue")
rotor = b.Pos(0, 0, 2) * (blank - cylinder(port, -1, 3, offset)).solids()[0]
rotor.label, rotor.color = "Rotor", b.Color("orange")
valve = model("Valve", b.Compound(children=[disk, rotor]))
seat, moving = valve.children
e.record(
    "colors",
    all(
        tuple(x.color) == tuple(y.color) for x, y in zip([disk, rotor], valve.children)
    ),
)
states = []
for angle in (0, 5, 10, 15, 20, 25, 30, 45, 60, 90):
    part = b.Rot(0, 0, angle) * moving
    common, distance = pair(seat, part)
    area = volume((blank - seat) - (b.Pos(0, 0, -2) * part)) / 2
    d = 16 * sin(radians(angle / 2))
    target = 8 * acos(d / 4) - d * sqrt(16 - d * d) / 2 if d < 4 else 0
    states.append([angle, area, common, distance, abs(area - target)])
e.record(
    "states",
    all(v <= eps and g < 0.001 and err < 0.001 for _, a, v, g, err in states),
    states,
)

bad = Evidence(["measurement"])
bad.within(
    "measurement", (shaft + cylinder(5, 34, 36)).bounding_box().size.Z, 35, 0.001
)
controls = dict(
    dimension=bad.report([src])["status"] == "FAIL",
    misplaced=not clear(base - cylinder(3, -4, 4, 11), tool),
    clash=pair(seat, b.Pos(0, 0, -0.2) * moving)[0] > eps,
    blocked=not clear(adapter + cylinder(6, 5, 6), cylinder(5, -5, 15)),
    immutable=delta(base & fixed, (b.Box(40, 20, 6) - cylinder(2, -4, 4, -9)) & fixed)
    > eps,
    invalid=not valid(b.Solid()),
    incomplete=Evidence(["missing"]).report([src])["status"] == "NOT CHECKED",
)
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temp:
    folder = Path(temp)
    artifact = folder / "test.txt"
    artifact.write_text("original")
    probe = Evidence(["control"])
    probe.record("control", True)
    (folder / "validation.json").write_text(json.dumps(probe.report([artifact])))
    artifact.write_text("changed")
    controls["tampered"] = not verify(folder, {"control": None}, [artifact.name])
packet(images, out / "review.png")
files.append(out / "review.png")
e.record("views", files[-1].stat().st_size > 0)
for p in [
    Path(__file__),
    root / "requirements.txt",
    *[
        (root if root == here else root / "scripts") / n
        for n in ("checks.py", "views.py")
    ],
]:
    files.append(Path(copyfile(p, out / p.name)))
report = e.report(files)
report.update(negative=controls, physical="NOT CHECKED", thread_profile="NOT CHECKED")
if not all(controls.values()):
    report["status"] = "FAIL"
(out / "validation.json").write_text(json.dumps(report, indent=2, allow_nan=False))
if report["status"] == "PASS" and not verify(out, contract, artifacts):
    raise RuntimeError("artifact verification failed")
print(
    report["status"],
    controls,
    {k: v for k, v in report["checks"].items() if v["status"] != "PASS"},
)
sys.exit(report["status"] != "PASS")
