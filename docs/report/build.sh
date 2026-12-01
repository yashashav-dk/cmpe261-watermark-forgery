#!/usr/bin/env bash
# Build the Group 6 report and the Check-in 4 variant.
#
#   docs/report/build.sh            # figures + tables + both PDFs
#   docs/report/build.sh --no-gen   # skip the Python generators
#   docs/report/build.sh --checkin4-results DIR   # C2/sweep data (DIR/c2, DIR/sweeps)
#
# Environment:
#   PYTHON   interpreter with matplotlib + numpy (default: python3)
#   TECTONIC tectonic binary (default: tectonic on PATH)
#   FREEZE   fixed timestamp text for the C2/sweep status macros (default:
#            UTC mtime of the newest data file read)
#   CHECKIN4_RESULTS  same as --checkin4-results. Default: results/checkin4 in
#            this worktree if it has c2/ or sweeps/, else ../cmpe261-wf-gpu/results/checkin4
#            when that sibling worktree exists.
#
# Outputs:
#   docs/report/Group6_CMPE261_Report_draft.pdf   (report)
#   docs/Group6_CMPE261_CheckIn_4.pdf             (report + Check-in 4 supplement)
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
PYTHON="${PYTHON:-python3}"
TECTONIC="${TECTONIC:-tectonic}"
BUILD="$HERE/build"

GEN=1
C4="${CHECKIN4_RESULTS:-}"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-gen) GEN=0; shift ;;
    --checkin4-results) C4="$2"; shift 2 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

cd "$ROOT"
# C2 / sweep data: --checkin4-results or $CHECKIN4_RESULTS, else results/checkin4
# in this worktree if it has c2/ or sweeps/, else the sibling GPU worktree.
if [[ -z "$C4" ]]; then
  if [[ -d "$ROOT/results/checkin4/c2" || -d "$ROOT/results/checkin4/sweeps" ]]; then
    C4="$ROOT/results/checkin4"
  elif [[ -d "$ROOT/../cmpe261-wf-gpu/results/checkin4" ]]; then
    C4="$(cd "$ROOT/../cmpe261-wf-gpu/results/checkin4" && pwd)"
  else
    C4="$ROOT/results/checkin4"
  fi
fi
if [[ "$GEN" == 1 ]]; then
  echo "== C2/sweep data from: $C4"
  for script in scripts/report_figures.py scripts/report_tables.py; do
    if [[ -f "$script" ]]; then
      echo "== $script"
      "$PYTHON" -I "$script" --root "$ROOT" --checkin4-results "$C4" ${FREEZE:+--freeze "$FREEZE"}
    else
      echo "== $script missing, skipped"
    fi
  done
fi

mkdir -p "$BUILD"
cd "$HERE"

compile() {
  local src="$1"
  # Two passes: tectonic reruns BibTeX itself, the second pass settles
  # cross-references that move after figures and tables float.
  "$TECTONIC" --keep-logs --outdir "$BUILD" "$src" >"$BUILD/${src%.tex}.stdout" 2>&1 \
    || { tail -40 "$BUILD/${src%.tex}.stdout"; exit 1; }
  "$TECTONIC" --keep-logs --outdir "$BUILD" "$src" >>"$BUILD/${src%.tex}.stdout" 2>&1 \
    || { tail -40 "$BUILD/${src%.tex}.stdout"; exit 1; }
}

report_checks() {
  local log="$1" pdf="$2"
  local undef overfull qq
  undef=$(grep -cE "LaTeX Warning: (Reference|Citation) .* undefined" "$log" || true)
  overfull=$(grep -c "^Overfull" "$log" || true)
  qq=$(pdftotext "$pdf" - 2>/dev/null | grep -c "??" || true)
  echo "   undefined refs/cites: $undef, overfull boxes: $overfull, '??' in text: $qq"
  if [[ "$overfull" != 0 ]]; then grep -A1 "^Overfull" "$log" | head -20 | sed 's/^/     /'; fi
}

echo "== tectonic main.tex (report)"
compile main.tex
cp "$BUILD/main.pdf" "$HERE/Group6_CMPE261_Report_draft.pdf"

echo "== tectonic main_checkin.tex (Check-in 4 variant)"
compile main_checkin.tex
cp "$BUILD/main_checkin.pdf" "$ROOT/docs/Group6_CMPE261_CheckIn_4.pdf"

pages() { pdfinfo "$1" 2>/dev/null | awk '/^Pages:/ {print $2}'; }
disclosure_page() {
  local pdf="$1" n p
  n=$(pages "$pdf")
  for ((p = 1; p <= n; p++)); do
    if pdftotext -f "$p" -l "$p" "$pdf" - 2>/dev/null | head -1 | grep -qiE "^D ?ISCLOSURES"; then
      echo "$p"; return
    fi
  done
  echo "none"
}
echo
echo "Report:     docs/report/Group6_CMPE261_Report_draft.pdf  pages=$(pages "$HERE/Group6_CMPE261_Report_draft.pdf")"
report_checks "$BUILD/main.log" "$HERE/Group6_CMPE261_Report_draft.pdf"
echo "   Disclosures page: $(disclosure_page "$HERE/Group6_CMPE261_Report_draft.pdf")"
echo "Check-in 4: docs/Group6_CMPE261_CheckIn_4.pdf             pages=$(pages "$ROOT/docs/Group6_CMPE261_CheckIn_4.pdf")"
report_checks "$BUILD/main_checkin.log" "$ROOT/docs/Group6_CMPE261_CheckIn_4.pdf"
echo "   Disclosures page: $(disclosure_page "$ROOT/docs/Group6_CMPE261_CheckIn_4.pdf")"

status=0
for pdf in "$HERE/Group6_CMPE261_Report_draft.pdf" "$ROOT/docs/Group6_CMPE261_CheckIn_4.pdf"; do
  if [[ "$(disclosure_page "$pdf")" != "$(pages "$pdf")" ]]; then
    echo "ERROR: Disclosures is not the last page of $pdf" >&2
    status=1
  fi
done
exit $status
