#!/usr/bin/env bash
# Pull the Check-in 4 cluster results (C2 imprint and strength sweeps) into
# results/checkin4/ and print how much of the protocol has finished.
#
# Read-only on the cluster: it only runs rsync from the cluster to this machine.
#
#   scripts/fetch_checkin4_results.sh            # JSON rows, manifests, logs
#   scripts/fetch_checkin4_results.sh --images   # also the PNG artifacts
#
# Environment overrides: HPC_HOST (default hpc), CHECKIN4_RUN (cluster run dir).
set -euo pipefail

HOST="${HPC_HOST:-hpc}"
RUN="${CHECKIN4_RUN:-/scratch/cmpe295-bertin/runs/cmpe261-checkin4-20261117T233359Z}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$REPO/results/checkin4"

with_images=0
for arg in "$@"; do
  case "$arg" in
    --images) with_images=1 ;;
    -h|--help) sed -n 2,11p "$0"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

filters=(
  --exclude 'writer.lock' --exclude '*.part' --exclude 'checkpoints/'
  --exclude 'images/*/baseline'
)
if [[ $with_images -eq 0 ]]; then
  filters+=(--include '*/' --include '*.json' --include '*.log' --exclude '*')
fi

mkdir -p "$DEST"
for part in c2 sweeps; do
  if ssh "$HOST" test -d "$RUN/results/checkin4/$part"; then
    rsync -rt --no-links --prune-empty-dirs "${filters[@]}" \
      "$HOST:$RUN/results/checkin4/$part/" "$DEST/$part/"
  else
    echo "no $part results on the cluster yet ($RUN/results/checkin4/$part)"
  fi
done
mkdir -p "$DEST/logs"
rsync -rt --include 'c2-*.log' --include 'sweep-*.log' --exclude '*' \
  "$HOST:$RUN/logs/" "$DEST/logs/" || true

python3 - "$DEST" <<'PY'
import json
import sys
from collections import defaultdict
from pathlib import Path

dest = Path(sys.argv[1])
SCHEMES = ["TR", "RI", "SFW", "GS", "WIND", "PRC"]


def rows(path):
    try:
        return json.loads(path.read_text())["rows"]
    except FileNotFoundError:
        return []


c2 = rows(dest / "c2" / "measurements-v2.json")
print("C2 imprint (SD 1.5 attacker): covers with a row at each budget, max 10")
print(f"  {'scheme':6} {'@50':>4} {'@100':>5} {'@150':>5}  {'rows':>5}  in-progress")
for scheme in SCHEMES:
    mine = [r for r in c2 if r["scheme"] == scheme and r["stage"] == "imprint"]
    at = {s: {r["image_id"] for r in mine if r["step"] == s} for s in (50, 100, 150)}
    last = defaultdict(int)
    for r in mine:
        last[r["image_id"]] = max(last[r["image_id"]], r["step"])
    partial = {i: s for i, s in last.items() if s < 150}
    note = ", ".join(f"{i}@{s}" for i, s in sorted(partial.items())) or "-"
    print(f"  {scheme:6} {len(at[50]):>4} {len(at[100]):>5} {len(at[150]):>5}  {len(mine):>5}  {note}")

sweep_logs = sorted((dest / "sweeps").glob("**/measurements-v2.json"))
seen = {}
for path in sweep_logs:
    for r in rows(path):
        if r["stage"] == "removal_sweep":
            seen[(r["scheme"], r["attack"], r["image_id"])] = r
cells = sorted(
    {a for _, a, _ in seen},
    key=lambda a: (a.split("@")[0], (-1 if a.startswith("crop") else 1) * float(a.split("@")[1])),
)
print()
print(f"Strength sweeps: images done per scheme and cell, max 100 ({len(sweep_logs)} log file(s))")
if not cells:
    print("  no sweep rows yet")
else:
    print("  " + f"{'scheme':6} " + " ".join(f"{c:>16}" for c in cells))
    for scheme in SCHEMES:
        counts = [sum(1 for (s, a, _) in seen if s == scheme and a == c) for c in cells]
        print("  " + f"{scheme:6} " + " ".join(f"{n:>16}" for n in counts))
print(f"  total sweep rows: {len(seen)} of 6600")
PY
