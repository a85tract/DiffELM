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
| **The generated JAX** | `output/port-elm/fortran_photosynthesismod/candidate/*_jax.py`; the routine as one kernel is `photosynthesis_flat` in `photosynthesismod_jax.py` |
| The plan | `output/fortran_photosynthesismod.plans.json` |
| The recordings | `output/recorded/` (segment's first step, model 0002-07-01 00:30), `output/recorded.noon/` (step 17553, local noon), `output/recorded.day15/` (step 18193, 0002-07-15 00:30), `output/recorded.noon.total/` (step 17553 again, `PhotosynthesisTotal` probed beside `Photosynthesis`); 96 calls per probe, `RECORDING.md` in each names the case, compiler and window |
| The evidence | `output/evidence/fortran_photosynthesismod/*.json`, one file per gate verdict |
| The gate logs | `output/gate_*.log`, `output/record*.log`, `output/gradients*.log` |

## Verdicts (2026-09-05)

`PhotosynthesisTotal` is the canopy sum `fpsn = psnsun*laisun + psnsha*laisha`
(GPP) with its Rubisco-, RuBP- and product-limited twins, called once per
model step; the C13/C14 fields are untouched under `use_cn = .false.`.

| gate | day 1 | noon | day 15 | noon + `PhotosynthesisTotal` |
|---|---|---|---|---|
| `static.rwset` | 93 blocks match | 93 | 93 | 93 |
| `differential.bitexact` (NumPy, 42 outputs x 96 calls x 32 patches; the canopy sums add 11 x 96 x 32) | 129,024 points, 0 ULP | 129,024, 0 ULP | 129,024, 0 ULP | 162,816, 0 ULP, both routines |
| `differential.tolerance` (JAX kernel, gate 32 ULP) | every point within 10 ULP | 101,616 dominant points within 21 ULP; tail at values of zero | every point within 9 ULP | 131,608 dominant within 21 ULP; the same tail |
| `jax.grad` against `jax.jvp` (noon, `case/gradients.py`) | | 8e-15 over 88 inputs | | |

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
(`module-allocatable-bounds`, PR #34) carries the sixteen rules this unit
forced, until they are merged.
