#!/usr/bin/env python3
"""Validate local birth time and invoke the pinned TypeScript engine."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

SHA = "e2d5f5eca7eab97f690326f4892a5836112ff187"


def prepare(args):
    local = datetime.strptime(f"{args.date}T{args.time}", "%Y-%m-%dT%H:%M")
    if local.strftime("%Y-%m-%dT%H:%M") != f"{args.date}T{args.time}":
        raise ValueError("Use YYYY-MM-DD and HH:MM")
    if not 1900 <= local.year <= 2026:
        raise ValueError("Supported birth years: 1900–2026 (upstream correction range)")
    zone = ZoneInfo(args.timezone)
    candidates = {}
    for fold in (0, 1):
        aware = local.replace(tzinfo=zone, fold=fold)
        instant = aware.astimezone(timezone.utc)
        if instant.astimezone(zone).replace(tzinfo=None) == local:
            candidates[fold] = aware
    if not candidates:
        raise ValueError("Nonexistent local time (timezone transition)")
    ambiguous = len({v.utcoffset() for v in candidates.values()}) > 1
    if ambiguous and args.fold is None:
        raise ValueError("Ambiguous local time; supply --fold 0 or 1")
    if args.fold is not None and not ambiguous:
        raise ValueError("--fold is only valid for ambiguous local times")
    aware = candidates[args.fold if ambiguous else 0]
    dst = aware.dst()
    if dst is None or aware.utcoffset() is None:
        raise ValueError("Timezone offset unavailable")
    standard = local - dst
    offset = aware.utcoffset() - dst
    if any(x.total_seconds() % 60 for x in (offset, dst)):
        raise ValueError("Sub-minute historical offsets are unsupported")
    if not 1900 <= standard.year <= 2026:
        raise ValueError("Standard time outside supported range")
    if args.longitude is not None and not -180 <= args.longitude <= 180:
        raise ValueError("Longitude must be between -180 and 180")
    return {
        "date": args.date, "time": args.time, "timezone": args.timezone,
        "gender": args.gender, "longitude": args.longitude,
        "fold": aware.fold, "utcOffsetMinutes": int(aware.utcoffset().total_seconds()/60),
        "standardOffsetMinutes": int(offset.total_seconds()/60),
        "dstMinutes": int(dst.total_seconds()/60),
        "standardLocalTime": standard.isoformat(timespec="minutes"),
        "lateZishi": args.late_zishi,
        "clock": {"year": standard.year, "month": standard.month, "day": standard.day,
                  "clockHour": standard.hour, "clockMinute": standard.minute,
                  "utcOffsetMinutes": int(offset.total_seconds()/60)}
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True)
    parser.add_argument("--time", required=True)
    parser.add_argument("--gender", choices=["male", "female"], required=True)
    parser.add_argument("--timezone", required=True)
    parser.add_argument("--longitude", type=float)
    parser.add_argument("--fold", type=int, choices=[0, 1])
    parser.add_argument("--late-zishi", choices=["next-day", "current-day"], default="next-day")
    args = parser.parse_args()
    try:
        data = prepare(args)
        engine = Path(os.environ.get("ZIWEI_CACHE_DIR", str(Path.home()/".cache/ziwei-doushu"))).resolve()/SHA
        if not (engine/"node_modules/.bin/tsx").is_file():
            raise ValueError("Engine not installed; run scripts/setup.sh")
        actual = subprocess.check_output(["git", "-C", str(engine), "rev-parse", "HEAD"], text=True).strip()
        if actual != SHA:
            raise ValueError("Upstream commit mismatch")
        subprocess.run([str(engine/"node_modules/.bin/tsx"),
                        str(Path(__file__).with_name("engine.mjs")), str(engine), SHA],
                       input=json.dumps(data), text=True, check=True, cwd=engine)
    except (ValueError, ZoneInfoNotFoundError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"ziwei-doushu: {exc}\n")


if __name__ == "__main__":
    main()
