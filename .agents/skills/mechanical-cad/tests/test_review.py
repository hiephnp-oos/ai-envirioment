import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from checks import Evidence, verify, b


class Review(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.path = self.folder / "part"
        self.path.write_text("fixture")
        self.contract = {"length": (10, 0.1)}
        self.ev = Evidence(self.contract)

    def check(self, data):
        (self.folder / "validation.json").write_text(json.dumps(data))
        return verify(self.folder, self.contract, ["part"])

    def test_contract(self):
        self.ev.within("length", 10.05, 10, 0.1)
        data = self.ev.report([self.path])
        self.assertTrue(self.check(data))
        for value in (
            [11, 10, 0.1],
            [11, 11, 0.1],
            [11, 10, 2],
            [10, 10, -1],
            [float("nan"), 10, 0.1],
            [10, 10, float("inf")],
            None,
        ):
            data["checks"]["length"]["value"] = value
            self.assertFalse(self.check(data), value)

    def test_inconsistent_controls(self):
        self.ev.within("length", 10, 10, 0.1)
        data = self.ev.report([self.path])
        self.assertFalse(self.check(dict(data, negative={"tampered": False})))
        self.assertTrue(self.check(data))
        self.assertFalse(verify(self.folder, self.contract, ["part", "part"]))
        self.assertFalse(verify(self.folder, {"length": (10, 0.2)}, ["part"]))

    def test_status(self):
        self.ev.record("length", False)
        data = self.ev.report([self.path])
        data["status"] = "PASS"
        self.assertFalse(self.check(data))
        data["checks"]["length"]["status"] = "PASS"
        self.assertFalse(self.check(data))

    def test_invalid(self):
        for args in [
            (10, 10, -1),
            (10, 10, float("inf")),
            (float("nan"), 10, 0.1),
            (10, True, 0.1),
        ]:
            with self.assertRaises(ValueError):
                self.ev.within("length", *args)
        with self.assertRaises(ValueError):
            self.ev.report([self.path, self.path])

    def test_cameras(self):
        from views import review_views, packet

        a = b.Box(4, 6, 8)
        a.color = b.Color("red")
        c = b.Pos(0, 0, 6) * b.Box(4, 6, 4)
        c.color = b.Color("blue")
        views = review_views(
            [a, c],
            cameras=("front", "top", "side", "isometric"),
            transverse=0,
            explode=3,
        )
        self.assertEqual(
            [v[1] for v in views],
            ["front", "top", "side", "isometric", "front", "top", "isometric"],
        )
        self.assertAlmostEqual(views[4][2][0][0].bounding_box().min.Y, 0)
        self.assertAlmostEqual(views[5][2][0][0].bounding_box().max.Z, 0)
        self.assertEqual(views[4][2][1][1], views[-1][2][1][1])
        packet([("Fixture", views)], self.folder / "views.png")
