#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import sys
import unittest

CLI = Path(__file__).resolve().parents[1]/"scripts/chart.py"


def run(date="1990-06-15", time="12:00", zone="Asia/Ho_Chi_Minh", *extra):
    return subprocess.run([sys.executable, str(CLI), "--date", date, "--time", time,
                           "--gender", "male", "--timezone", zone, *extra],
                          capture_output=True, text=True)


class ChartTests(unittest.TestCase):
    def chart(self, *args):
        proc = run(*args)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_ziwei(self):
        result = self.chart()
        palaces = result["ziwei"]["palaces"]
        self.assertEqual(len(palaces), 12)
        self.assertEqual({p["branch"] for p in palaces}, set(range(12)))
        self.assertEqual(sum(len([s for s in p["stars"] if s["type"] == "major"]) for p in palaces), 14)
        self.assertEqual(result["input"]["standardOffsetMinutes"], 420)

    def test_bazi_golden(self):
        result = self.chart()
        self.assertEqual(result["bazi"]["solarTerm"], ["庚午", "壬午", "辛亥", "甲午"])
        self.assertEqual(len(result["bazi"]["lunarCalendar"]), 4)
        self.assertEqual(result["bazi"]["solarTerm"], result["ziwei"]["lunarInfo"]["fourPillars"])

    def test_dst_and_longitude(self):
        result = self.chart("2000-07-01", "01:30", "America/New_York", "--longitude", "-74")
        self.assertEqual(result["input"]["utcOffsetMinutes"], -240)
        self.assertEqual(result["input"]["standardOffsetMinutes"], -300)
        self.assertEqual(result["input"]["standardLocalTime"], "2000-07-01T00:30")
        self.assertEqual(len(result["ziwei"]["palaces"]), 12)
        self.assertEqual(len(result["bazi"]["solarTerm"]), 4)

    def test_bad_inputs(self):
        for args in [("2020-02-30",), ("2020-01-01", "25:00"),
                     ("2020-01-01", "12:00", "Bad/Zone"),
                     ("2020-03-08", "02:30", "America/New_York"),
                     ("2020-11-01", "01:30", "America/New_York")]:
            self.assertNotEqual(run(*args).returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
