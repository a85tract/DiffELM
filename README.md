# elm-jax

The E3SM Land Model's `Photosynthesis` (`components/elm/src/biogeophys/PhotosynthesisMod.F90`,
E3SM `e508436e45`) translated to NumPy and ported to JAX by
[RecastEngine](https://github.com/a85tract/RecastEngine) under the
`recast-elm` domain extension, with the generated code gated against
recordings of the model's own run. Nothing here is written by hand: the
Python is generated, and the evidence says where it agrees with the Fortran.

| What | Where |
|---|---|
| The Fortran being translated | [E3SM-Project/E3SM](https://github.com/E3SM-Project/E3SM) at `e508436e45`, cloned at `~/agent/e3sm/E3SM`. Never modified, not redistributed here (no `.F90`, no staged copies). |
| The extension, the case and the scripts that made this | `../../recast-elm` (private): `case/stage.py`, `case/record.py`, `case/gradients.py`, the `brazil_sp` single-point case under `case/brazil_sp/` |
| The single-point case | `~/agent/e3sm/cases/brazil_sp`: 1x1_brazil ELM satellite phenology, spun up a year, July of year 2 as the window |
| **The generated NumPy** | `output/translate-elm/fortran_photosynthesismod/candidate/*_numpy.py` |
| **The generated JAX** | `output/port-elm/fortran_photosynthesismod/candidate/*_jax.py`; the routines as kernels are `photosynthesis_flat` and `photosynthesishydraulicstress_flat` in `photosynthesismod_jax.py` |
| The plan | `output/fortran_photosynthesismod.plans.json` |
| The recordings | `output/recorded/` (segment's first step, model 0002-07-01 00:30), `output/recorded.noon/` (step 17553, local noon), `output/recorded.day15/` (step 18193, 0002-07-15 00:30), `output/recorded.noon.total/` (step 17553 again, `PhotosynthesisTotal` probed beside `Photosynthesis`), `output/recorded.phs.noon/` and `output/recorded.phs.day15/` (the sibling case `brazil_sp_phs` under `use_hydrstress = .true.`, steps 17553 and 18193, `PhotosynthesisHydraulicStress` probed), `output/recorded.bgc.noon/` (the sibling case `brazil_bgc` under CN/ECA, `nu_com_leaf_physiology` true, step 175233 of a cold-start column held in accelerated decomposition; `Photosynthesis` probed); 96 calls per probe, `RECORDING.md` in each names the case, compiler and window |
| The evidence | `output/evidence/fortran_photosynthesismod/*.json`, one file per gate verdict |
| The gate logs | `output/gate_*.log`, `output/record*.log`, `output/gradients*.log` |

## Verdicts (2026-09-05)

`PhotosynthesisTotal` is the canopy sum `fpsn = psnsun*laisun + psnsha*laisha`
(GPP) with its Rubisco-, RuBP- and product-limited twins, called once per
model step; the C13/C14 fields are untouched under `use_cn = .false.`.

| gate | day 1 | noon | day 15 | noon + `PhotosynthesisTotal` | `brazil_sp_phs` noon (`PhotosynthesisHydraulicStress`) | `brazil_sp_phs` day 15 | `brazil_bgc` noon (CN/ECA `Photosynthesis`) |
|---|---|---|---|---|---|---|---|
| `static.rwset` | 93 blocks match | 93 | 93 | 93 | 93 | 93 | 93 |
| `differential.bitexact` (NumPy, 42 outputs x 96 calls x 32 patches; the canopy sums add 11 x 96 x 32; the hydraulic-stress routine has 50 outputs x 96 x 32 plus its per-layer arrays) | 129,024 points, 0 ULP | 129,024, 0 ULP | 129,024, 0 ULP | 162,816, 0 ULP, both routines | 267,264, 0 ULP | 267,264, 0 ULP | 129,024, 0 ULP |
| `differential.tolerance` (JAX kernel, gate 32 ULP) | every point within 10 ULP | 101,616 dominant points within 21 ULP; tail at values of zero | every point within 9 ULP | 131,608 dominant within 21 ULP; the same tail | every point within 23 ULP | 236,000 dominant within 8 ULP; tail a signed zero | 98,736 dominant within 31 ULP; tail at values of zero |
| `jax.grad` against `jax.jvp` (noon, `case/gradients.py`) | | exact (0.0) over 88 inputs; forward mode vs finite differences 2.1e-7 | | | exact over 125 inputs; finite differences disagree as the anchor's solver noise (step sweep in `output/gradients_phs_step*.log`) | | exact over 94 inputs; forward mode vs finite differences 1.7e-6; d(psn)/d(leafn, leafp) per patch |

The account of the unit, the engine rules it forced and the derivatives is
`recast-elm/docs/photosynthesis.md`.

## Regenerate

```bash
cd ../../RecastEngine && source .venv/bin/activate && cd ../recast-elm
python case/stage.py
PYTHONPATH=../RecastEngine-elm/src python case/record.py --from-step 18193 --out output/recorded.day15
PYTHONPATH=../RecastEngine-elm/src python case/record.py --subprograms photosynthesis photosynthesistotal --from-step 17553 --out output/recorded.noon.total
PYTHONPATH=../RecastEngine-elm/src recast run translate-elm output/staged \
    --config output/recorded.day15/fortran_photosynthesismod.json --unit fortran:photosynthesismod
PYTHONPATH=../RecastEngine-elm/src recast run port-elm output/staged \
    --config output/recorded.day15/fortran_photosynthesismod.json --unit fortran:photosynthesismod
rsync -a --exclude __pycache__ --exclude staged --exclude '*.f90' --exclude '*.F90' \
    output/translate-elm output/port-elm output/evidence output/recorded* \
    output/fortran_photosynthesismod.plans.json output/*.log ../e3sm/elm-jax/output/
```

`PYTHONPATH` names the RecastEngine worktree whose branch
(`module-allocatable-bounds`, PR #34) carries the thirty-five rules the three
units forced, until they are merged. The hydraulic-stress recording is made
with `python case/record.py --case brazil_sp_phs --subprograms
photosynthesishydraulicstress --from-step 17553 --out output/recorded.phs.noon`
and gated with the same two `recast run` lines on its config.
