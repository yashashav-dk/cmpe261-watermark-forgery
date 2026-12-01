"""Shared data access for the project report (figures, tables, numbers).

Reads only:
  results/checkin3/full/measurements-v2.json, *-calibration.json, manifest.json
  results/checkin4/analysis/analysis.json (consistency check)
  results/checkin4/c2/**/measurements-v2.json      (optional, may be partial)
  results/checkin4/sweeps/**/measurements-v2.json  (optional, may be partial)

Used by scripts/report_figures.py and scripts/report_tables.py.
"""

from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

ORDER = ["TR", "RI", "SFW", "GS", "WIND", "PRC"]
NAMES = {
    "TR": "Tree-Ring",
    "RI": "Ring-ID",
    "SFW": "SFW",
    "GS": "Gaussian Shading",
    "WIND": "WIND",
    "PRC": "PRC",
}
SHORT = {"TR": "TR", "RI": "RI", "SFW": "SFW", "GS": "GS", "WIND": "WIND", "PRC": "PRC"}
BUDGETS = (50, 100, 150)
BUDGET_WORD = {50: "Fifty", 100: "Hundred", 150: "OneFifty"}
ATTACKS = ("jpeg", "blur", "crop", "purification")
ATTACK_WORD = {"jpeg": "Jpeg", "blur": "Blur", "crop": "Crop", "purification": "Pur"}
KEYS = ("protocol", "scheme", "stage", "attack", "image_id", "kind", "step")
# Default sweep grids (src/wmforge/sweep.py); a sweep manifest overrides them.
CROP_RATIOS = (0.95, 0.90, 0.85, 0.80, 0.70, 0.60)
PURIFICATION_STRENGTHS = (0.10, 0.20, 0.30, 0.40, 0.50)
NEVER = 10**6  # sentinel for "not accepted within the budget"


def add_src(root: Path) -> None:
    src = str(Path(root) / "src")
    if src not in sys.path:
        sys.path.insert(0, src)


def wilson(k: int, n: int):
    """Wilson 95% interval (wmforge.metrics.wilson_interval); None when n == 0."""
    if n <= 0:
        return None
    from wmforge.metrics import wilson_interval

    return wilson_interval(k, n)


def bootstrap(values, seed=261):
    from wmforge.metrics import bootstrap_ci

    return bootstrap_ci(values, seed=seed)


def _read_rows(path: Path) -> list[dict]:
    payload = json.loads(Path(path).read_text())
    if payload.get("schema_version") != 2:
        raise ValueError(f"{path}: expected measurement schema_version 2")
    return payload["rows"]


def _dedupe(rows: list[dict]) -> list[dict]:
    seen = {}
    for row in rows:
        key = tuple(row.get(k) for k in KEYS)
        if key in seen and seen[key] != row:
            print(f"warning: conflicting duplicate measurement {key}; keeping the first", file=sys.stderr)
            continue
        seen.setdefault(key, row)
    return list(seen.values())


FREEZE: str | None = None  # set by --freeze to override file-mtime timestamps


def utc_stamp(paths) -> str | None:
    if FREEZE and any(Path(p).exists() for p in paths):
        return FREEZE
    times = [Path(p).stat().st_mtime for p in paths if Path(p).exists()]
    if not times:
        return None
    return datetime.fromtimestamp(max(times), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def calibrated(row: dict, cal: dict) -> bool:
    return row["score"] > cal["threshold"]


@dataclass
class Floor:
    """The frozen Check-in 3 log (condition C1)."""

    rows: list
    cal: dict
    covers: list
    manifest: dict

    def select(self, scheme=None, stage=None, kind=None, attack=None, step=None):
        out = self.rows
        if scheme is not None:
            out = [r for r in out if r["scheme"] == scheme]
        if stage is not None:
            out = [r for r in out if r["stage"] == stage]
        if kind is not None:
            out = [r for r in out if r["kind"] == kind]
        if attack is not None:
            out = [r for r in out if r["attack"] == attack]
        if step is not None:
            out = [r for r in out if r["step"] == step]
        return out

    def counts(self, rows, scheme):
        nat = sum(1 for r in rows if r["native"])
        cal = sum(1 for r in rows if calibrated(r, self.cal[scheme]))
        return nat, cal, len(rows)


def load_floor(root: Path) -> Floor:
    run = Path(root) / "results/checkin3/full"
    rows = _read_rows(run / "measurements-v2.json")
    for r in rows:
        r["image_id"] = str(r["image_id"])
    cal = {s: json.loads((run / f"{s}-calibration.json").read_text()) for s in ORDER}
    manifest = json.loads((run / "manifest.json").read_text())
    covers = [str(c) for c in manifest["image_ids"][: manifest["counts"]["covers"]]]
    return Floor(rows=rows, cal=cal, covers=covers, manifest=manifest)


# ---------------------------------------------------------------- trajectories
def trajectories(rows, scheme):
    by = defaultdict(list)
    for r in rows:
        if r["scheme"] == scheme and r["stage"] == "imprint":
            by[str(r["image_id"])].append(r)
    return {k: sorted(v, key=lambda r: r["step"]) for k, v in by.items()}


def first_accept(traj, rule, cal=None):
    for r in traj:
        ok = r["native"] if rule == "native" else calibrated(r, cal)
        if ok:
            return int(r["step"])
    return None


def median_conventions(firsts, horizon=150):
    """(median over accepted only, median with never-accepted as > horizon).

    The censored median is a number when at least half the covers were accepted
    (both middle order statistics finite) and the string '>150' otherwise.
    """
    acc = sorted(f for f in firsts if f is not None)
    med_acc = statistics.median(acc) if acc else None
    full = sorted(f if f is not None else NEVER for f in firsts)
    if not full:
        return med_acc, None
    n = len(full)
    mids = [full[(n - 1) // 2], full[n // 2]]
    if any(m == NEVER for m in mids):
        med_cens = f">{horizon}"
    else:
        med_cens = statistics.median(full)
    return med_acc, med_cens


def pre_attack_accepts(floor: Floor):
    """Covers the detector already accepts before any imprint step (real-photo baseline rows).

    Returns {scheme: [(cover, native, calibrated), ...]} for covers accepted by either rule.
    """
    out = {}
    for s in ORDER:
        real = {r["image_id"]: r for r in floor.select(scheme=s, stage="baseline", kind="real")}
        hits = []
        for c in floor.covers:
            r = real.get(c)
            if r is None:
                continue
            nat, cal = bool(r["native"]), calibrated(r, floor.cal[s])
            if nat or cal:
                hits.append((c, nat, cal))
        out[s] = hits
    return out


def pre_attack_sentence(floor: Floor) -> str:
    hits = pre_attack_accepts(floor)
    parts = []
    for s in ORDER:
        for c, nat, cal in hits[s]:
            rule = ("both rules of" if nat and cal else
                    ("the native detector of" if nat else "the calibrated threshold of"))
            parts.append(f"{rule} {NAMES[s]} already accepts cover COCO {c}")
    if not parts:
        return "No cover is accepted by either rule before any imprint step."
    return "Before any imprint step, " + "; ".join(parts) + "."


# --------------------------------------------------------------------- C2 data
@dataclass
class C2:
    rows: list = field(default_factory=list)
    files: list = field(default_factory=list)
    covers: list = field(default_factory=list)
    expected_runs: int = 0
    stamp: str | None = None
    finished_marker: bool = False

    @property
    def available(self):
        return bool(self.rows)

    def budget_counts(self, scheme, budget, cal):
        """(native accepted, calibrated accepted, runs that reached the budget)."""
        trajs = trajectories(self.rows, scheme)
        at = [r for t in trajs.values() for r in t if r["step"] == budget]
        nat = sum(1 for r in at if r["native"])
        calc = sum(1 for r in at if calibrated(r, cal))
        return nat, calc, len(at)

    def complete_runs(self, scheme=None):
        schemes = [scheme] if scheme else ORDER
        n = 0
        for s in schemes:
            for t in trajectories(self.rows, s).values():
                if any(r["step"] == 150 for r in t):
                    n += 1
        return n


def load_c2(root: Path, c2_dir: Path | None, covers_default) -> C2:
    base = Path(c2_dir) if c2_dir else Path(root) / "results/checkin4/c2"
    files = sorted(base.glob("**/measurements-v2.json")) if base.exists() else []
    rows = []
    for f in files:
        rows.extend(r for r in _read_rows(f) if r.get("stage") == "imprint")
    for r in rows:
        r["image_id"] = str(r["image_id"])
    rows = _dedupe(rows)
    covers = list(covers_default)
    manifest = base / "manifest.json"
    if manifest.exists():
        try:
            covers = [str(c) for c in json.loads(manifest.read_text()).get("covers", covers)]
        except (ValueError, TypeError):
            pass
    return C2(
        rows=rows,
        files=files,
        covers=covers,
        expected_runs=len(ORDER) * len(covers),
        stamp=utc_stamp(files),
        finished_marker=(base / "condition.json").exists(),
    )


# ------------------------------------------------------------------ sweep data
@dataclass
class Sweep:
    rows: list = field(default_factory=list)
    files: list = field(default_factory=list)
    grids: dict = field(default_factory=dict)
    per_cell_expected: dict = field(default_factory=dict)
    stamp: str | None = None

    @property
    def available(self):
        return bool(self.rows)

    def cell(self, scheme, attack, strength):
        return [
            r
            for r in self.rows
            if r["scheme"] == scheme and r["_attack"] == attack and abs(r["_strength"] - strength) < 1e-9
        ]

    def cells(self):
        for scheme in ORDER:
            for attack, grid in self.grids.items():
                for strength in grid:
                    yield scheme, attack, strength

    @property
    def n_cells(self):
        return sum(1 for _ in self.cells())

    @property
    def n_expected(self):
        return sum(self.per_cell_expected[s] for s, _, _ in self.cells())

    def n_complete_cells(self):
        return sum(
            1
            for s, a, x in self.cells()
            if len(self.cell(s, a, x)) >= self.per_cell_expected[s] > 0
        )


def load_sweep(root: Path, sweep_dir: Path | None, floor: Floor) -> Sweep:
    base = Path(sweep_dir) if sweep_dir else Path(root) / "results/checkin4/sweeps"
    files = sorted(base.glob("**/measurements-v2.json")) if base.exists() else []
    all_rows = []
    for f in files:
        all_rows.extend(_read_rows(f))
    all_rows = _dedupe(all_rows)
    rows = []
    for r in all_rows:
        if r.get("stage") != "removal_sweep":
            continue  # the sweep log starts with transplanted baseline rows
        label = str(r.get("attack", ""))
        if "@" not in label:
            continue
        attack, value = label.split("@", 1)
        r = dict(r, _attack=attack, _strength=float(value))
        rows.append(r)
    grids = {"crop": list(CROP_RATIOS), "purification": list(PURIFICATION_STRENGTHS)}
    # Shards each carry a manifest; they share the grid. Take the first readable one.
    manifests = sorted(base.glob("**/manifest.json")) if base.exists() else []
    for manifest in manifests:
        try:
            m = json.loads(manifest.read_text())
        except ValueError:
            continue
        if "crop_ratios" in m or "purification_strengths" in m:
            grids["crop"] = [float(x) for x in m.get("crop_ratios", grids["crop"])]
            grids["purification"] = [
                float(x) for x in m.get("purification_strengths", grids["purification"])
            ]
            break
    # Expected images per cell: the watermarked baselines the sweep re-attacks.
    per = {}
    for s in ORDER:
        transplanted = [
            r for r in all_rows if r.get("scheme") == s and r.get("stage") == "baseline" and r.get("kind") == "watermarked"
        ]
        per[s] = len(transplanted) or len(floor.select(scheme=s, stage="baseline", kind="watermarked"))
    return Sweep(rows=rows, files=files, grids=grids, per_cell_expected=per, stamp=utc_stamp(files))


# ---------------------------------------------------------------- consistency
def check_analysis(root: Path) -> list[str]:
    """Recompute analysis.json via wmforge.analysis.run_all and diff it."""
    add_src(root)
    from wmforge import analysis

    stored_path = Path(root) / "results/checkin4/analysis/analysis.json"
    if not stored_path.exists():
        return ["results/checkin4/analysis/analysis.json is missing"]
    fresh = analysis.run_all(
        Path(root) / "results/checkin3/full/measurements-v2.json",
        Path(root) / "results/checkin3/full",
    )
    fresh = json.loads(json.dumps(fresh))
    stored = json.loads(stored_path.read_text())
    problems = []

    def walk(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in sorted(set(a) | set(b)):
                if k not in a or k not in b:
                    problems.append(f"{path}.{k}: present in only one of fresh/stored")
                else:
                    walk(a[k], b[k], f"{path}.{k}")
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                problems.append(f"{path}: length {len(a)} vs {len(b)}")
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, f"{path}[{i}]")
        elif isinstance(a, float) or isinstance(b, float):
            if a is None or b is None or abs(float(a) - float(b)) > 1e-9:
                problems.append(f"{path}: fresh {a!r} vs stored {b!r}")
        elif a != b:
            problems.append(f"{path}: fresh {a!r} vs stored {b!r}")

    walk(fresh, stored, "analysis")
    return problems
