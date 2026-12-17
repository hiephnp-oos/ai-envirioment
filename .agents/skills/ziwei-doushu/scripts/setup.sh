#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
sha=e2d5f5eca7eab97f690326f4892a5836112ff187
engine="${ZIWEI_CACHE_DIR:-$HOME/.cache/ziwei-doushu}/$sha"
command -v git >/dev/null
command -v npm >/dev/null
node -e 'if (+process.versions.node.split(".")[0] < 22) throw Error("Node.js 22+ required")'
python3 -c 'from zoneinfo import ZoneInfo; ZoneInfo("Asia/Ho_Chi_Minh")'
mkdir -p "$engine"
if [[ ! -d "$engine/.git" ]]; then
  git -C "$engine" init -q
  git -C "$engine" remote add origin https://github.com/Renhuai123/ziwei-doushu.git
fi
if [[ "$(git -C "$engine" remote get-url origin)" != "https://github.com/Renhuai123/ziwei-doushu.git" ]]; then
  echo "Unexpected upstream remote" >&2; exit 1
fi
if [[ "$(git -C "$engine" rev-parse HEAD 2>/dev/null || true)" != "$sha" ]]; then
  git -C "$engine" sparse-checkout set lib
  git -C "$engine" fetch --depth=1 --filter=blob:none origin "$sha"
  git -C "$engine" checkout --detach "$sha"
fi
test "$(git -C "$engine" rev-parse HEAD)" = "$sha"
(cd "$engine" && npm ci --ignore-scripts --no-audit --no-fund)
python3 "$root/tests/test_chart.py"
