# Report build contract

This file lists everything the build generates, so prose in `sections/*.tex` can
reference it. The generators own `generated/` and `figures/`; nothing in them is
edited by hand.

## Build

```
docs/report/build.sh            # regenerate figures, tables and numbers, then build both PDFs
docs/report/build.sh --no-gen   # build only (use this while editing prose)
docs/report/build.sh --checkin4-results DIR   # read C2/sweep data from DIR/c2 and DIR/sweeps
```

C2/sweep data source (also `CHECKIN4_RESULTS=DIR`): by default `results/checkin4`
in this worktree if it has `c2/` or `sweeps/`, otherwise the sibling GPU
worktree `../cmpe261-wf-gpu/results/checkin4` when it exists. The build prints
the directory it used. Nothing is copied into this worktree.

| Output | Variant |
|---|---|
| `docs/report/Group6_CMPE261_Report_draft.pdf` | report (`main.tex`) |
| `docs/Group6_CMPE261_CheckIn_4.pdf` | report + `sections/checkin4_supplement.tex` after the references (`main_checkin.tex`) |

The build prints, for each PDF, the page count, undefined references/citations,
overfull boxes, any `??` in the text, and the page number of the Disclosures page;
it exits non-zero if Disclosures is not the last page.
Intermediate files go to `docs/report/build/` (ignored by `docs/report/.gitignore`).

Generators: `scripts/report_figures.py` (figures + `generated/fig_*.tex`) and
`scripts/report_tables.py` (`generated/tab_*.tex`, `generated/numbers.tex`,
`generated/numbers_index.md`), sharing the loaders in `scripts/report_data.py`. Both read only the data files listed below.
Both accept `--root`, `--c2-dir`, `--sweep-dir` and `--out` (for testing on
fixtures outside the repository); `report_figures.py --only <names>` redraws a
subset; `report_tables.py --skip-check` skips the analysis.json recomputation;
`--freeze TEXT` (or `FREEZE=TEXT` for build.sh) fixes the timestamp used in the
C2/sweep status text instead of the newest data file's modification time.
Both run with `python3 -I` (they add `scripts/` and `src/` to `sys.path`
themselves) and need only numpy, matplotlib and Pillow (no torch).

Every single-column table is designed to fit `\columnwidth`; each tabular is
also wrapped in a `\resizebox` that only ever shrinks, as a guard.

Partial-data handling (tested on synthetic fixtures outside the repo with no
data, partial data and complete data):
- C2: rows are read from every `results/checkin4/c2/**/measurements-v2.json`
  (deduplicated on the 7 key fields), `stage == "imprint"` only. A run (scheme x
  cover) is complete when its step-150 row exists. Counts at each budget use the
  runs that reached that budget, never an assumed 10.
- Sweeps: only `stage == "removal_sweep"` rows count (the sweep log starts with
  transplanted baseline rows). The attack label `crop@0.9` is split on `@`. The
  grid comes from the sweep `manifest.json` when present, else the defaults in
  `src/wmforge/sweep.py` (6 crop ratios, 5 strengths; 6 schemes x 11 = 66 cells
  of 100 images = 6,600 detections). A cell is complete when it holds as many
  rows as the scheme has watermarked baselines.
- Freeze timestamps are the UTC modification time of the newest data file read.
- Sweep figures draw a cell once it holds at least 10 images; until any cell
  does, the figure is the "pending" placeholder with the detection count.

## main.tex

- Class `IEEEtran` (conference). Packages: `fontenc` (T1), `amsmath`, `amssymb`,
  `graphicx`, `array`, `booktabs`, `cite`, `xcolor` (with `table`), `url` + `xurl`, `hyperref`.
- `\graphicspath{{figures/}}`; `\input{generated/numbers}` in the preamble.
- No title footnote. The author block holds only names, department/university
  and emails. All disclosures live in the unnumbered "Disclosures" section,
  `sections/ai_disclosure.tex` (`\section*{Disclosures}`).
- Order, each via `\IfFileExists`: `abstract`, `introduction`, `related_work`,
  `threat_model`, `method`, `experimental_setup`, `results`, `discussion`,
  `conclusion`; then `\bibliography{refs}` (style `IEEEtran`); then, in the
  Check-in 4 variant only, `\clearpage` + `sections/checkin4_supplement.tex`
  (no disclosure text there); then `sections/ai_disclosure.tex`, which is the
  last thing in both variants, on its own page (`\clearpage\onecolumn`):
  - report: body -> References -> Disclosures
  - check-in: body -> References -> Check-in 4 supplement -> Disclosures
- `sections/abstract.tex` holds the whole `abstract` environment (and
  `IEEEkeywords` if wanted); it is input right after `\maketitle`.
- `\ifcheckin` is true only in the Check-in 4 variant (`main_checkin.tex`
  defines `\checkinvariant` and inputs `main.tex`). Prose may use
  `\ifcheckin ... \fi` itself.

### Link macros (defined in main.tex)

The branch is named once, in `\repobranch` (`checkin4-results`). Do not
hard-code repository URLs in prose.

| Macro | Produces |
|---|---|
| `\repobranch` | `checkin4-results` |
| `\reporoot` | `https://github.com/yashashav-dk/cmpe261-watermark-forgery` (text, no link) |
| `\repohome` | printed, linked URL of `.../tree/checkin4-results` |
| `\repourl{path}` | `path` in typewriter, linked to `.../blob/checkin4-results/path` (files) |
| `\repotree{path}` | `path` in typewriter, linked to `.../tree/checkin4-results/path` (directories) |
| `\colaburl` | printed, linked Colab URL of `notebooks/04_checkin4_colab.ipynb` on the branch |
| `\driveurl` | printed, linked shared Drive folder URL |

Paths in `\repourl{}`/`\repotree{}` may contain `_` unescaped.

## Data sources (the only sources of numbers)

- `results/checkin3/full/measurements-v2.json` (5,700 rows), `*-calibration.json`, `manifest.json`
- `results/checkin4/analysis/analysis.json` (checked against a fresh recomputation on every build)
- `<checkin4-results>/c2/**/measurements-v2.json` (C2 imprint, may be partial or absent; identified by directory, since rows keep protocol `checkin3-v2`)
- `<checkin4-results>/sweeps/**/measurements-v2.json` (crop/purification sweeps, sharded as `shard-a/`, `shard-b/`; merged; may be partial or absent)
- `results/checkin3/full/figures/fig4_examples.png` (tiles for the examples figure only)

## Figures

Each `generated/fig_<name>.tex` holds a complete float (`figure` or `figure*`),
`\includegraphics{figures/fig_<name>.pdf}`, a factual caption and
`\label{fig:<name>}`. Use `\input{generated/fig_<name>}` where the float should
go. Every file always exists; when data is missing the figure is a labelled
placeholder, so `\ref` never breaks.

| File | Label | Float | Content |
|---|---|---|---|
| `fig_pipeline.tex` | `fig:pipeline` | `figure*` | Method overview: provider generates watermarked reference, attacker imprints its pattern onto a real cover, provider detector decides |
| `fig_baselines.tex` | `fig:baselines` | `figure*` | Clean detection: watermarked (TPR), generated unwatermarked and real photos (FPR), native and calibrated, per scheme |
| `fig_trajectories.tex` | `fig:trajectories` | `figure*` | Detector score vs. imprint step for the 10 covers, per scheme, both thresholds |
| `fig_forgeability_order.tex` | `fig:forgeability_order` | `figure` | Median first native acceptance step, both conventions (accepted covers only; never-accepted counted as >150) |
| `fig_budget_acceptance.tex` | `fig:budget_acceptance` | `figure*` | Accepted covers of 10 at steps 50/100/150, native vs calibrated, Wilson 95% CIs |
| `fig_threshold_disagreement.tex` | `fig:threshold_disagreement` | `figure` | Native-only vs calibrated-only accepts on forgeries at budgets 50/100/150 (n = 30 per scheme) |
| `fig_removal.tex` | `fig:removal` | `figure` | Watermark still detected (of 100) after JPEG/blur/crop/purification, native and calibrated |
| `fig_purification_gap.tex` | `fig:purification_gap` | `figure` | Purification survival, native vs calibrated (of 100) |
| `fig_cover_psnr.tex` | `fig:cover_psnr` | `figure` | Mean PSNR per cover at step 150 (six schemes pooled, min-max across schemes) |
| `fig_examples.tex` | `fig:examples` | `figure*` | Cover / watermarked reference / forged at 50, 100, 150 for COCO 32887 against Gaussian Shading and Tree-Ring. The per-image files are not in the repository, so the tiles are cut (detected programmatically) from the Check-in 3 composite `results/checkin3/full/figures/fig4_examples.png`; its baked-in title and labels are dropped and the verdict/PSNR/SSIM labels are recomputed from the log (they match the composite). Provenance is stated in the caption |
| `fig_c2_vs_c1.tex` | `fig:c2_vs_c1` | `figure` | C1 vs C2 accepted (%) per scheme at steps 50/100/150, native and calibrated panels, C2 with Wilson CIs and a "k of 60 C2 runs complete" note. With no C2 data: a small dashed "C2 results pending" placeholder (3.5 x 0.95 in) |
| `fig_sweep_crop.tex` | `fig:sweep_crop` | `figure` | Six small multiples, detected (%) vs fraction of side kept (1.0 = unattacked), native and calibrated, crosses = single-setting run; hollow = cell in progress; "k of 36 cells complete". With no data: dashed "Crop sweep results pending" placeholder |
| `fig_sweep_purification.tex` | `fig:sweep_purification` | `figure` | Same for purification strength (0 = unattacked), "k of 30 cells complete", or a "Purification sweep results pending" placeholder |
| `fig_sweeps.tex` | `fig:sweeps` | `figure*` | Both sweeps in one full-width figure (row 1 crop, row 2 purification, one column per scheme), same conventions; a full-width "Strength sweep results pending" placeholder when no cell has 10 images. Use this instead of the two separate sweep figures to save space: with complete fixture data the body plus references fits 8 pages only with `fig_sweeps` and without `fig_c2_vs_c1` (which repeats `tab_c2`) |

## Tables

Each `generated/tab_<name>.tex` is a complete `table`/`table*` with booktabs,
a factual caption and `\label{tab:<name>}`. Every file always exists.

| File | Label | Float | Content |
|---|---|---|---|
| `tab_baselines.tex` | `tab:baselines` | `table` | Detected of 100 watermarked / 200 generated unwatermarked / 100 real, native and calibrated |
| `tab_forgery_c1.tex` | `tab:forgery_c1` | `table*` | Accepted of 10 at steps 50/100/150, native and calibrated, Wilson 95% CI. A dagger marks a scheme whose detector accepts an untouched cover; the caption names it (currently Gaussian Shading, calibrated, COCO 32887) |
| `tab_medians.tex` | `tab:medians` | `table` | First-acceptance step: accepted-by-150 count, median over accepted covers, median with never-accepted as >150, range; same dagger note |
| `tab_removal.tex` | `tab:removal` | `table` | Still detected of 100 after JPEG/blur/crop/purification, native / calibrated |
| `tab_quality.tex` | `tab:quality` | `table` | By budget: mean PSNR with 95% bootstrap CI over the 10 covers, range of the six per-scheme mean PSNRs, mean SSIM, mean LPIPS |
| `tab_c2.tex` | `tab:c2` | `table*` | One row per scheme; native and calibrated blocks; C1 and C2 accepted/runs-reached at steps 50/100/150 (C2 cells `--` until data lands) |
| `tab_sweep.tex` | `tab:sweep` | `table*` | Crop and purification sweep, one row per scheme, one column per setting: native/calibrated detections; a cell in progress shows its image count in parentheses; `--` = no data |

## Macros (`generated/numbers.tex`)

All values are plain text (use them in text mode). Counts are integers; the
denominator is stated in the comment next to each family. `--` means the value
is not available yet (C2/sweep only). The full list with current values is
written to `generated/numbers_index.md` on every build.

Placeholders below: `<S>` is a scheme code, one of `TR` (Tree-Ring), `RI`
(Ring-ID), `SFW`, `WIND`, `PRC`, `GS` (Gaussian Shading). `<B>` is a budget, one
of `Fifty`, `Hundred`, `OneFifty`. `<R>` is a rule, `Nat` (native detector) or
`Cal` (calibrated score threshold; for PRC this is the score-only test).

### Totals and design
| Macro | Meaning |
|---|---|
| `\NRows` | rows in the Check-in 3 log (5{,}700) |
| `\NBaselineRows`, `\NImprintRows`, `\NRemovalRows` | rows per stage |
| `\NSchemes` | 6 |
| `\NCovers` | real COCO covers used for forgery (10) |
| `\NWatermarked`, `\NUnwatermarked`, `\NReal` | baseline images per scheme (100 / 200 / 100) |
| `\NRemovalPerAttack` | watermarked images per removal attack per scheme (100) |
| `\NForgeryTrials` | scheme x cover forgery runs (60) |
| `\MaxSteps`, `\ValidateEvery` | 150, 10 |
| `\CalNegatives`, `\CalResolution` | calibration negatives (200), resolution in percentage points (0.5) |
| `\JpegQuality`, `\BlurRadius`, `\CropRatio`, `\PurStrength` | removal attack settings (95, 2, 0.8, 0.3) |

### Baselines (counts)
| Macro | Meaning |
|---|---|
| `\TPR<R><S>` | watermarked images detected, of `\NWatermarked` |
| `\FPRGen<R><S>` | generated unwatermarked images flagged, of `\NUnwatermarked` |
| `\FPRReal<R><S>` | real photos flagged, of `\NReal` |

### C1 forgery (counts of `\NCovers`)
| Macro | Meaning |
|---|---|
| `\Acc<R><S><B>` | covers accepted at the budget, e.g. `\AccNatTROneFifty` |
| `\Acc<R>Lo<S><B>`, `\Acc<R>Hi<S><B>` | Wilson 95% bounds in percent, one decimal, e.g. `\AccNatLoTROneFifty` |
| `\Forged<R><S>` | alias of `\Acc<R><S>OneFifty` |
| `\Forged<R>Total` | sum over schemes at step 150, of `\NForgeryTrials` |

### First-acceptance medians (steps)
| Macro | Meaning |
|---|---|
| `\EverAcc<S>` | covers the native detector accepted at any step <= 150 |
| `\MedAcc<S>` | median first native acceptance over accepted covers only |
| `\MedCens<S>` | median with never-accepted covers counted as >150 (prints `$>$150` if undefined) |
| `\FirstMin<S>`, `\FirstMax<S>` | earliest / latest first native acceptance |
| `\MedAccCal<S>`, `\MedCensCal<S>`, `\EverAccCal<S>` | the same under the calibrated rule |

### Pre-attack acceptance (untouched covers, from the real-photo baseline rows)
| Macro | Meaning |
|---|---|
| `\PreAccNatCount`, `\PreAccCalCount` | scheme x cover pairs (of 60) accepted before any imprint step, native / calibrated |
| `\PreAccNote` | one sentence naming them (currently: the calibrated threshold of Gaussian Shading already accepts COCO 32887) |

### Threshold disagreement (counts)
| Macro | Meaning |
|---|---|
| `\CalOnlyImp<S>`, `\NatOnlyImp<S>` | forgery rows at budgets 50/100/150 accepted by only one rule, of `\NImpDisagree` (30) |
| `\CalOnlyRem<S>`, `\NatOnlyRem<S>` | removal rows, of 400 |
| `\CalOnlyBase<S>`, `\NatOnlyBase<S>` | baseline rows, of 400 |

### Removal (counts of `\NRemovalPerAttack`)
| Macro | Meaning |
|---|---|
| `\Rem<A><R><S>` | still detected after attack `<A>` in `Jpeg`, `Blur`, `Crop`, `Pur`; e.g. `\RemPurNatRI` -> `\RemPurCalRI` is the purification native-to-calibrated change |
| `\RemPurGap<S>` | `\RemPurCal<S>` minus `\RemPurNat<S>` (signed) |

### Image quality (pooled over 6 schemes x 10 covers)
| Macro | Meaning |
|---|---|
| `\PSNR<B>`, `\SSIM<B>`, `\LPIPS<B>` | means (dB 2 dp; SSIM/LPIPS 3 dp) |
| `\PSNRLo<B>`, `\PSNRHi<B>` | 95% bootstrap CI over covers (10,000 resamples, seed 261) |
| `\PSNRSchemeMin<B>`, `\PSNRSchemeMax<B>` | range of the six per-scheme means |
| `\PSNRHighN`, `\PSNRHighMin`, `\PSNRHighMax`, `\PSNRHighCovers` | step-150 per-cover split: covers above the largest gap, their PSNR range (dB, 1 dp) and COCO ids |
| `\PSNRLowN`, `\PSNRLowMin`, `\PSNRLowMax` | the remaining covers |

### Imprint cost (from the `seconds` field, grouped by hardware tier)
| Macro | Meaning |
|---|---|
| `\StepSecRTX`, `\StepSecLFour`, `\StepSecAHundred` | mean seconds per imprint step (1 dp) on the three tiers |
| `\CoverSecRTX`, `\CoverSecLFour`, `\CoverSecAHundred` | mean seconds per 150-step cover run fully on that tier |
| `\NTrajRTX`, `\NTrajLFour`, `\NTrajAHundred` | full trajectories per tier (mixed-tier runs excluded) |

GPU names (RTX PRO 6000, L4, A100 40 GB) come from `docs/checkin-3.md` §3.6 and
`results/checkin3/full/hpc/hardware.json`; the log itself has no GPU field, only
three clearly separated per-step times.

### C2 and sweeps (`--` until data lands)
| Macro | Meaning |
|---|---|
| `\CtwoStatus` | one sentence: "As of <UTC time>, k of 60 C2 imprint runs ... are complete." or "not yet available" |
| `\CtwoNComplete`, `\CtwoNExpected`, `\CtwoNRows` | completed scheme x cover runs (step-150 row present), expected runs, rows present |
| `\CtwoAcc<R><S><B>`, `\CtwoN<S><B>` | C2 accepted covers and the number of runs that reached the budget |
| `\CtwoForged<R>Total`, `\CtwoNTotal` | sums at step 150 over schemes |
| `\SweepStatus` | one sentence with cells complete and detections recorded, or "not yet available" |
| `\SweepNRows`, `\SweepNExpected`, `\SweepNCells`, `\SweepNCellsComplete` | detections recorded/expected; scheme x attack x strength cells total/complete |
| `\CtwoFreeze`, `\SweepFreeze` | UTC timestamp of the newest data file read (`--` if none) |

### Text helpers
| Macro | Meaning |
|---|---|
| `\SchemeName<S>` | display name, e.g. `\SchemeNameGS` -> Gaussian Shading |
