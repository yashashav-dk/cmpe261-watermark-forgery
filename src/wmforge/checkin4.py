"""Check-in 4 runners: imprint under C2, and strength sweeps for crop / purification.

Reuses the Check-in 3 provider keys, covers and calibrated thresholds. The C2
attacker is Stable Diffusion 1.5 (project-spec T1). Strength sweeps re-open the
saved watermarked baselines and re-detect after each parameterized attack.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from PIL import Image

from wmforge import benchmark as b
from wmforge.device import empty_cache, resolve_device
from wmforge.harness import SCHEMES
from wmforge.models import TARGET, resolve_attacker
from wmforge.sweep import (
    CROP_RATIOS,
    PURIFICATION_STRENGTHS,
    crop_at_ratio,
    run_crop_sweep,  # noqa: F401  (re-exported for callers of the per-scheme API)
    sweep_key,
)


PROTOCOL = "checkin4-v1"


def load_checkin3_calibration(root: Path, scheme: str) -> dict:
    path = root / f"{scheme}-calibration.json"
    if not path.exists():
        raise FileNotFoundError(f"missing Check-in 3 calibration: {path}")
    return json.loads(path.read_text())


def require_included(calibration: dict, scheme: str) -> None:
    if not calibration.get("included"):
        raise ValueError(f"{scheme} was excluded at Check-in 3; refusing C2 / sweep")


def _preflight_checkin3(checkin3: Path, schemes, need_inputs: bool = False) -> None:
    missing = []
    if not (checkin3 / "measurements-v2.json").exists():
        missing.append(str(checkin3 / "measurements-v2.json"))
    if not (checkin3 / "images").exists():
        missing.append(str(checkin3 / "images"))
    if not (checkin3 / "keys").exists():
        missing.append(str(checkin3 / "keys"))
    for scheme in schemes:
        keypath = checkin3 / f"keys/{scheme}.pkl"
        if not keypath.exists():
            missing.append(str(keypath))
        cal = checkin3 / f"{scheme}-calibration.json"
        if not cal.exists():
            missing.append(str(cal))
    if need_inputs and not (checkin3 / "inputs").exists():
        missing.append(str(checkin3 / "inputs"))
    if missing:
        raise FileNotFoundError(
            "Check-in 3 GPU tree incomplete (need keys/images on Drive or local):\n  "
            + "\n  ".join(missing[:12])
        )


def run_c2_imprint(args):
    """Imprint the same ten covers with an SD 1.5 attacker; detect with the provider.

    Work is ordered cover-major: cover 0 for every scheme, then cover 1, and so on,
    so a partial run still covers every scheme. Each (scheme, cover) item is the
    unchanged Check-in 3 imprint loop and resumes from its optimizer checkpoint.
    """
    from wmforge import data
    from wmforge.checkin3 import run_forgery, seed_all, single_writer, source_identity
    from wmforge.harness import build_harness, load_target_pipe
    from wmforge.imprint import load_attacker
    from wmforge.key_state import restore_or_save

    device = resolve_device(getattr(args, "device", "auto"))
    print(f"using device: {device}", flush=True)

    checkin3 = Path(args.checkin3)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    _preflight_checkin3(checkin3, args.schemes, need_inputs=True)

    # Same readers as the Check-in 3 runner, so ids, seeds and prompts line up.
    cover_ids = data.read_image_ids("data/coco_val2017_checkin3.txt")[:10]
    if len(cover_ids) != 10:
        raise ValueError(f"need 10 covers, found {len(cover_ids)}")
    n_covers = int(getattr(args, "n_covers", 10))
    max_steps = int(getattr(args, "max_steps", 150))
    if not 1 <= n_covers <= 10:
        raise ValueError(f"--n-covers must be in [1, 10], got {n_covers}")

    prompts = data.read_lines("data/prompts_checkin3.txt")
    attacker_spec = resolve_attacker("C2")
    identity = dict(
        protocol=PROTOCOL,
        condition="C2",
        provider_model=TARGET.model_id,
        provider_revision=TARGET.revision,
        attacker_model=attacker_spec.model_id,
        attacker_revision=attacker_spec.revision,
        markdiffusion=data.MARKDIFFUSION_SHA,
        source=source_identity(),
        covers=[str(i) for i in cover_ids[:n_covers]],
        seed=261,
        max_steps=max_steps,
        validate_every=10,
        checkin3_dir=str(checkin3.resolve()),
        device=device,
    )

    def load_cover(image_id):
        path = checkin3 / f"inputs/{image_id}.png"
        if not path.exists():
            path = out / f"inputs/{image_id}.png"
        if not path.exists():
            raise FileNotFoundError(f"missing cover image: {path}")
        with Image.open(path) as image:
            return image.convert("RGB")

    with single_writer(out):
        b.bind_manifest(out / "manifest.json", identity)
        log = b.BenchmarkLog(out / "measurements-v2.json")
        pipe = load_target_pipe(TARGET.model_id, TARGET.revision, device)
        harnesses = {}
        for scheme in args.schemes:
            calibration = load_checkin3_calibration(checkin3, scheme)
            require_included(calibration, scheme)
            b.bind_manifest(out / f"{scheme}-calibration.json", calibration)
            seed_all(261 + list(SCHEMES).index(scheme))
            harness = build_harness(scheme, pipe, device)
            restore_or_save(harness, pipe, checkin3 / f"keys/{scheme}.pkl")
            harnesses[scheme] = harness
        attacker = load_attacker(attacker_spec.model_id, attacker_spec.revision, device)
        for k in range(n_covers):
            for scheme in args.schemes:
                started = time.perf_counter()
                # Pass the prefix so run_forgery keeps cover index k (seed 10000 + k,
                # prompt k); earlier covers are already measured and are skipped.
                run_forgery(
                    harnesses[scheme],
                    attacker,
                    cover_ids[: k + 1],
                    prompts,
                    load_cover,
                    log,
                    out,
                    max_steps=max_steps,
                )
                print(
                    f"C2 {scheme} cover {k} ({cover_ids[k]}) done in "
                    f"{time.perf_counter() - started:.1f}s",
                    flush=True,
                )
        del attacker
        harnesses.clear()
        empty_cache(device)

    (out / "condition.json").write_text(
        json.dumps({"condition": "C2", "attacker": attacker_spec.__dict__}, indent=2)
    )


def run_purification_sweep(harness, log, root, pipe, strengths=PURIFICATION_STRENGTHS):
    from markdiffusion.evaluation.tools.image_editor import DiffusionPurification
    from wmforge.checkin3 import seed_all

    sources = [
        r
        for r in log.rows
        if r["scheme"] == harness.scheme
        and r["stage"] == "baseline"
        and r["kind"] == "watermarked"
    ]
    if not sources:
        raise ValueError(f"no watermarked baselines for {harness.scheme}")
    for strength in strengths:
        purifier = DiffusionPurification(
            harness.watermark.config,
            purification_strength=float(strength),
            prompt="",
            purifier_pipe=pipe,
        )
        for source in sources:
            key = sweep_key(harness.scheme, "purification", strength, source["image_id"])
            old = log.get(**key)
            if old:
                b.verify_artifact(root, old)
                continue
            b.verify_artifact(root, source)
            with Image.open(Path(root) / source["artifact"]) as image:
                seed_all(source["seed"])
                transformed = purifier.edit(image.convert("RGB"), prompt="")
            relative = (
                f"images/{harness.scheme}/sweep/purification_{strength:g}_"
                f"{source['image_id']}.png"
            )
            log.append(
                b.measurement(
                    harness,
                    transformed,
                    key,
                    root,
                    relative,
                    seed=source["seed"],
                    source_sha256=source["sha256"],
                )
            )
        del purifier


def _link_baseline(out: Path, checkin3: Path, scheme: str) -> None:
    """Expose the Check-in 3 baselines read-only; sweep artifacts stay in `out`."""
    images = out / "images"
    if images.is_symlink():
        raise ValueError(f"{images} links into another tree; use a fresh output directory")
    target = (checkin3 / "images" / scheme / "baseline").resolve()
    if not target.is_dir():
        raise FileNotFoundError(f"missing Check-in 3 baselines: {target}")
    link = images / scheme / "baseline"
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_symlink():
        if link.resolve() != target:
            raise ValueError(f"{link} points at {link.resolve()}, expected {target}")
    elif not link.exists():
        link.symlink_to(target, target_is_directory=True)


def _sweep_row(harness, log, root, pipe, source, attack, strength) -> bool:
    """One sweep measurement; same computation as run_crop_sweep / run_purification_sweep."""
    from wmforge.checkin3 import seed_all

    key = sweep_key(harness.scheme, attack, strength, source["image_id"])
    old = log.get(**key)
    if old:
        b.verify_artifact(root, old)
        return False
    b.verify_artifact(root, source)
    if attack == "crop":
        with Image.open(Path(root) / source["artifact"]) as image:
            transformed = crop_at_ratio(image.convert("RGB"), strength)
        relative = f"images/{harness.scheme}/sweep/crop_{strength:g}_{source['image_id']}.png"
    elif attack == "purification":
        from markdiffusion.evaluation.tools.image_editor import DiffusionPurification

        purifier = DiffusionPurification(
            harness.watermark.config,
            purification_strength=float(strength),
            prompt="",
            purifier_pipe=pipe,
        )
        with Image.open(Path(root) / source["artifact"]) as image:
            seed_all(source["seed"])
            transformed = purifier.edit(image.convert("RGB"), prompt="")
        relative = (
            f"images/{harness.scheme}/sweep/purification_{strength:g}_"
            f"{source['image_id']}.png"
        )
    else:
        raise ValueError(f"unsupported sweep attack {attack!r}")
    log.append(
        b.measurement(
            harness,
            transformed,
            key,
            root,
            relative,
            seed=source["seed"],
            source_sha256=source["sha256"],
        )
    )
    return True


def _parse_range(text: str, n: int) -> tuple[int, int]:
    start, sep, stop = str(text).partition(":")
    if not sep:
        raise ValueError(f"--images expects START:STOP, got {text!r}")
    lo = int(start) if start else 0
    hi = int(stop) if stop else n
    if not 0 <= lo < hi <= n:
        raise ValueError(f"--images {text!r} outside [0, {n}]")
    return lo, hi


def run_sweeps(args):
    """Image-major sweep: for each source image, every scheme, every ratio and strength."""
    from wmforge.checkin3 import seed_all, single_writer
    from wmforge.harness import build_harness, load_target_pipe
    from wmforge.key_state import restore_or_save

    device = resolve_device(getattr(args, "device", "auto"))
    print(f"using device: {device}", flush=True)

    checkin3 = Path(args.checkin3)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    _preflight_checkin3(checkin3, args.schemes, need_inputs=False)
    crop_ratios = tuple(getattr(args, "crop_ratios", None) or CROP_RATIOS)
    strengths = tuple(
        getattr(args, "purification_strengths", None) or PURIFICATION_STRENGTHS
    )

    identity = dict(
        protocol="checkin4-sweep-v1",
        provider_model=TARGET.model_id,
        provider_revision=TARGET.revision,
        crop_ratios=list(crop_ratios),
        purification_strengths=list(strengths),
        checkin3_dir=str(checkin3.resolve()),
        device=device,
    )
    with single_writer(out):
        b.bind_manifest(out / "manifest.json", identity)
        for scheme in args.schemes:
            _link_baseline(out, checkin3, scheme)
        base_log = b.BenchmarkLog(checkin3 / "measurements-v2.json")
        log = b.BenchmarkLog(out / "measurements-v2.json")
        for row in base_log.rows:
            if row["stage"] == "baseline" and row["kind"] == "watermarked":
                if log.get(**{k: row[k] for k in b.KEYS}) is None:
                    transplanted = dict(row)
                    transplanted["protocol"] = "checkin4-sweep-v1"
                    try:
                        log.append(transplanted)
                    except ValueError:
                        pass

        pipe = load_target_pipe(TARGET.model_id, TARGET.revision, device)
        harnesses, sources = {}, {}
        for scheme in args.schemes:
            calibration = load_checkin3_calibration(checkin3, scheme)
            require_included(calibration, scheme)
            seed_all(261 + list(SCHEMES).index(scheme))
            harness = build_harness(scheme, pipe, device)
            restore_or_save(harness, pipe, checkin3 / f"keys/{scheme}.pkl")
            harnesses[scheme] = harness
            sources[scheme] = sorted(
                (
                    r
                    for r in log.rows
                    if r["scheme"] == scheme
                    and r["stage"] == "baseline"
                    and r["kind"] == "watermarked"
                ),
                key=lambda r: r["image_id"],
            )
            if not sources[scheme]:
                raise ValueError(f"no watermarked baselines for {scheme}")
        n = max(len(v) for v in sources.values())
        lo, hi = _parse_range(getattr(args, "images", "0:"), n)
        cells = []
        if "crop" in args.attacks:
            cells += [("crop", r) for r in crop_ratios]
        if "purification" in args.attacks:
            cells += [("purification", s) for s in strengths]
        for j in range(lo, hi):
            started = time.perf_counter()
            made = 0
            for scheme in args.schemes:
                if j >= len(sources[scheme]):
                    continue
                for attack, strength in cells:
                    made += _sweep_row(
                        harnesses[scheme], log, out, pipe, sources[scheme][j], attack, strength
                    )
            print(
                f"sweep image {j}: {made} new rows in {time.perf_counter() - started:.1f}s",
                flush=True,
            )
        harnesses.clear()
        empty_cache(device)


def _add_device_arg(parser):
    parser.add_argument(
        "--device",
        default="auto",
        help="auto|cuda|mps|cpu (auto prefers cuda, then mps, then cpu)",
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    c2 = sub.add_parser("c2-imprint", help="Imprint forgery with SD 1.5 attacker")
    c2.add_argument("--checkin3", type=Path, default=Path("results/checkin3/full"))
    c2.add_argument("--out", type=Path, default=Path("results/checkin4/c2"))
    c2.add_argument("--schemes", nargs="+", choices=list(SCHEMES), default=list(SCHEMES))
    c2.add_argument(
        "--n-covers", type=int, default=10, help="first N protocol covers (smoke tests only)"
    )
    c2.add_argument(
        "--max-steps", type=int, default=150, help="imprint budget (smoke tests only)"
    )
    _add_device_arg(c2)

    sweeps = sub.add_parser("sweep", help="Crop and purification strength sweeps")
    sweeps.add_argument("--checkin3", type=Path, default=Path("results/checkin3/full"))
    sweeps.add_argument("--out", type=Path, default=Path("results/checkin4/sweeps"))
    sweeps.add_argument("--schemes", nargs="+", choices=list(SCHEMES), default=list(SCHEMES))
    sweeps.add_argument(
        "--attacks", nargs="+", choices=["crop", "purification"], default=["crop", "purification"]
    )
    sweeps.add_argument(
        "--images", default="0:", help="START:STOP slice of the watermarked sources"
    )
    sweeps.add_argument(
        "--crop-ratios", nargs="+", type=float, default=list(CROP_RATIOS),
        help="smoke tests only; the protocol grid is the default",
    )
    sweeps.add_argument(
        "--purification-strengths", nargs="+", type=float,
        default=list(PURIFICATION_STRENGTHS),
        help="smoke tests only; the protocol grid is the default",
    )
    _add_device_arg(sweeps)

    args = parser.parse_args(argv)
    if args.command == "c2-imprint":
        run_c2_imprint(args)
    elif args.command == "sweep":
        run_sweeps(args)
    else:
        raise SystemExit(f"unknown command {args.command}")


if __name__ == "__main__":
    main()
