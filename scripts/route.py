"""Classify a public example or a draft supplied on stdin. Never execute it."""
import argparse
import json
import re
import sys

MODES = {"": "answer", "only": "rewrite", "critique": "critique", "pick": "pick"}
PREFIX = re.compile(r"[Pp]m(?: ([^:\n]+))?:")


def route(message):
    paths = ["AGENTS.md"]
    draft = message.lstrip()
    match = PREFIX.match(draft)
    mode = "direct"
    if match:
        mode = MODES.get(match[1] or "", "clarify")
        draft = draft[match.end():].lstrip(" \t")
        if not draft.strip():
            mode = "clarify"
        if mode != "clarify":
            paths.append("skills/prompt-master/SKILL.md")
    elif not draft:
        mode = "clarify"
    return {"mode": mode, "instructions": paths, "draft": draft}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", nargs="?", help="omit to read stdin")
    args = parser.parse_args()
    message = args.message if args.message is not None else sys.stdin.read()
    print(json.dumps(route(message), ensure_ascii=False, indent=2))
