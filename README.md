# elm-jax

ELM's photosynthesis, translated to NumPy and ported to JAX by machine,
and held against the Fortran on the model's own run.

The Fortran is `PhotosynthesisMod.F90` of the E3SM Land Model
(`components/elm/src/biogeophys/`, E3SM at `e508436e45`), read and never
modified; it is not redistributed here (no `.F90`, no staged copies). The
translation was produced by RecastEngine, a Fortran-to-Python translation
engine, under an ELM-specific extension (`recast-elm`); no generated file
was written or edited by hand. The module's three photosynthesis paths are
covered, each on a single-point ELM case that exercises it:

| routine | what | case | flags |
|---|---|---|---|
| `Photosynthesis` | Farquhar photosynthesis with the `hybrid`/`brent` root finder for `ci` and Ball-Berry stomata, called for sunlit and shaded leaves in `CanopyFluxes`' leaf-temperature iteration | `brazil_sp` | satellite phenology (`use_cn = .false.`) |
| `Photosynthesis`, nutrient-limited branch (`nu_com_leaf_physiology`) | `vcmax25` from leaf N and P instead of `flnr` | `brazil_bgc` | CN/ECA (`use_cn`, `nu_com = 'ECA'`), the full C-N-P branch |
| `PhotosynthesisHydraulicStress` | the plant-hydraulics variant: a Newton solve for leaf water potential, `hybrid_PHS`/`brent_PHS` for sunlit and shaded `ci` together | `brazil_sp_phs` | `use_hydrstress = .true.` with the PHS parameter file |
| `PhotosynthesisTotal` | the canopy sums, `fpsn = psnsun·laisun + psnsha·laisha` (GPP) | `brazil_sp` | — |

Two versions exist of each:

- **NumPy** (`*_numpy.py`): loop-for-loop Python that reproduces the
  Fortran bit for bit. It is the reference the JAX version is measured
  against.
- **JAX** (`*_jax.py`): the same physics as jit-compilable kernels
  (`photosynthesis_flat`, `photosynthesishydraulicstress_flat`,
  `photosynthesistotal_flat`), differentiable in both modes: the root
  finders are fixed-count loops, so `jax.grad` goes through them.

## 1. What was run, and what came out

### The method

Every routine here takes ELM's derived types -- the grid, the `*DataType`
instances, `veg_vp` -- so there is no standalone Fortran an f2py wrapper
could call on generated inputs. Everything is therefore **recorded**: a copy
of ELM is instrumented so that every call of the routine writes its inputs
and outputs to a file, the real single-point case is run, and the generated
code replays each call and is compared with the recorded outputs. The
recorder's window is the model's step counter, so a recording is one to
three steps of the leaf-temperature iteration (96 calls) or, for the
diurnal recording, a whole day.

The verdict counts every floating-point value of every output. "Bit-exact"
means every value is identical to the Fortran's. For the JAX side, whose
`exp`, `erf` and friends are XLA's own implementations, the gate is: every
*dominant* element (within 1e-3 of the largest in its row) within **32
ULP** of the Fortran, every element within 1e-12 relative.

### The cases

All three are the same point (1x1_brazil, 7°S 55°W: tropical broadleaf
evergreen 74.8 %, deciduous 24.6 %, C4 grass 0.5 %, C3 crop 0.1 %) under
year-2000 Qian forcing, one land task, gfortran with `-ffp-contract=off`
(the engine's reference rounding), built and run on a laptop.

| case | compset | spin-up | recorded windows |
|---|---|---|---|
| `brazil_sp` | `2000_DATM%QIA_ELM%SP_…` | 12 months from 0001-07-01 | step 17521 (0002-07-01 00:30, night), 17553 (16 UTC, local noon), 18193 (0002-07-15 00:30); noon again with `PhotosynthesisTotal` probed; **the whole first day, steps 17521–17568** (`recorded.day1.diurnal`, 800 calls of `Photosynthesis`, 48 of `PhotosynthesisTotal`, every dump stamped with its step) |
| `brazil_sp_phs` | as above, `-hydrstress` | 12 months | steps 17553 and 18193 |
| `brazil_bgc` | `2000_DATM%QIA_ELM%CNPECACTCBC_…` | ten years of accelerated decomposition from a cold start (no initial dataset for this point under BGC, and the surface dataset carries no P pools to leave it) | step 175233 (year 11, 16 UTC) |

The BGC column is what a cold BGC start makes of a tropical point: ELAI
0.31, leaf N 0.5 gN/m², noon GPP 2.7 µmol/m²/s. Its recording is the
model's own run through the nutrient-limited branch, not an equilibrium.

### NumPy results: bit-exact throughout

| recording | routine | points | verdict |
|---|---|---|---|
| `brazil_sp` day 1, noon, day 15 | `Photosynthesis` | 129,024 each (42 outputs × 96 calls × 32 patches) | bit-exact |
| `brazil_sp` noon | `Photosynthesis` + `PhotosynthesisTotal` | 162,816 | bit-exact, both routines |
| `brazil_sp_phs` noon, day 15 | `PhotosynthesisHydraulicStress` | 267,264 each | bit-exact |
| `brazil_bgc` noon | `Photosynthesis` (C-N-P branch) | 129,024 | bit-exact |

`static.rwset` (the read/write-set check between the Fortran and the
translation) matches on 93 blocks on every recording, with 5 waived by name.

On the diurnal recording, the column's GPP rebuilt from the recorded leaf
values -- each patch's converged call: the leaf-temperature iteration drops
a patch from the filter once it converges, so a patch's values are in the
last call whose filter still holds it -- reproduces the model's own
history (`FPSN`) at every one of the 48 steps to the printed digits.

### JAX results

| recording | routine | verdict (gate 32 ULP) |
|---|---|---|
| `brazil_sp` day 1 | `Photosynthesis` | every point within 10 ULP |
| `brazil_sp` noon | `Photosynthesis` | 101,616 dominant points within 21 ULP; the tail is at values of zero |
| `brazil_sp` day 15 | `Photosynthesis` | every point within 9 ULP |
| `brazil_sp` noon | + `PhotosynthesisTotal` | 131,608 dominant within 21 ULP, the same tail: the canopy sums add no residual |
| `brazil_sp_phs` noon | `PhotosynthesisHydraulicStress` | every point within 23 ULP |
| `brazil_sp_phs` day 15 | `PhotosynthesisHydraulicStress` | 236,000 dominant within 8 ULP; the tail a signed zero |
| `brazil_bgc` noon | `Photosynthesis` (C-N-P) | 98,736 dominant within 31 ULP; tail at values of zero |

On the noon recording re-gated on RecastEngine `main` after the engine
rules below were merged (2026-09-06), the same tail reaches 31 ULP at a
relative difference of 2.7e-15.

Re-gated again on 2026-09-08 at engine `fb5c51f` (after a large external
merge had, for a while, refused every one of these units at the
transform), all six gates -- both recipes on the three noon recordings --
give the same numbers as above: 129,024 points bit-exact on `brazil_sp`
and `brazil_bgc`, 267,264 on `brazil_sp_phs`; 31 ULP dominant on the two
JAX kernels, every point in bound on the hydraulic-stress one. The
generated code here is from that engine (the `gate_*.engine-fb5c51f.log`
files are the runs), and `recast-elm/case/translate_diff.py` compares the
engine's current output against it byte for byte.

### Derivatives

Checked with `recast-elm/case/gradients.py`: forward mode (`jax.jvp`)
against a central finite difference of the bit-exact NumPy version on the
same recording, reverse mode (`jax.grad`) against forward mode.

| kernel | `grad` vs `jvp` | `jvp` vs finite differences | derivatives per patch |
|---|---|---|---|
| `Photosynthesis` (noon) | exact over 88 inputs | 2.1e-7 (relative steps) | d(leaf psn)/d(`flnr`, `slatop`, `leafcn`, `btran`, `dayl_factor`, `cair`, `par`, …), the FvCB signs |
| `PhotosynthesisHydraulicStress` (noon) | exact over 125 inputs | the disagreement is the NumPy anchor's own solver noise, shown by a step sweep (`gradients_phs_step*.log`) | |
| `Photosynthesis` C-N-P (`brazil_bgc` noon) | exact over 94 inputs | 1.7e-6 | d(psn)/d(`leafn`), d(psn)/d(`leafp`) per PFT: +0.13/−24.4/+0.06/+10.0 and +39.6/+123.8/+45.2/+26.9 for the evergreen tree, the deciduous tree, the C4 grass and the crop (`gradients_bgc.log`) |

### What the comparison taught us

**ELM reads `fnr` and `act25` for the last patch only.** They are scalar
locals assigned inside the first patch loop (`PhotosynthesisMod.F90:468-472`)
and used in the second (`:558`), so every patch computes with the values of
the last patch in the filter -- the C3 crop when it is active, the C4 grass
when it is not; the same holds for every temperature-response parameter
(`vcmaxha`, `vcmaxhd`, `jmaxha`, `jmaxhd`, `tpuha`, `tpuhd`, `lmrha`,
`lmrhd`, `lmrse`). With the shipped parameter file these are the same for
every PFT, so no default run is affected; a per-PFT perturbation of any of
them moves the wrong PFTs. The derivative found it: the evergreen tree's
photosynthesis has elasticity 0 to its own `act25` and +0.95 to the crop's.

**A patch's converged values are not in the step's last call.** See the
diurnal check above; a reader of the recordings that takes the last call
per step gets stale values for the patches that converged early.

**The kernel's partial derivative is the model's total derivative where
the effect is local, and not where it runs through leaf temperature.** A
sweep of the real model at this point (each parameter ±10 %, 31 days,
121 runs) against the kernel's partials on the recorded day: the
leaf-nitrogen group and the activation energies agree to 2 %; the
high-temperature deactivation parameters (`vcmaxhd`, `jmaxhd`, `tpuhd`)
are amplified 1.5 to 4 times by the loop of stomata, transpiration and leaf
temperature that lives in `CanopyFluxes`, outside this module. The record
is `ilamb_agent`'s `doc/parameter_pipeline.md` and
`diagnostics/gpp/kernel/kernel_vs_model.md`.

### What is not covered

- `nlevcan = 1`: one canopy layer, the default. The multi-layer arms carry
  no code under it.
- Under satellite phenology there are no carbon pools; the BGC column is
  barely vegetated. The C13/C14 fractionation path (`use_c13`) is never
  taken on any case.
- One gridcell, four vegetated patches. `use_fates`, `use_crop`, `use_lch4`
  are all off.
- The stomatal feedback (`CanopyFluxes`) is outside the kernel: leaf
  temperature, humidity and `btran` are inputs.

### Where the evidence is

`output/evidence/fortran_photosynthesismod/*.json`, one file per gate
verdict as the verifier stored it, with the metrics, the oracle's key and
the device for the JAX verdicts. `output/gate_*.log` are the gate runs,
`output/record*.log` the recordings, `output/gradients*.log` the derivative
checks. Each recording directory carries a `RECORDING.md` naming the case,
compiler, window and probes.

## 2. Where the generated code is, and how it maps to upstream

`output/port-elm/fortran_photosynthesismod/candidate/` holds the module
and its use-closure as the port emitted them (28 JAX modules, 42 NumPy);
`output/translate-elm/fortran_photosynthesismod/candidate/` the NumPy
translation alone. Per upstream source file:

| upstream `components/elm/src/**/<Module>.F90` | generated |
|---|---|
| the module | `<module>_numpy.py` (NumPy) and `<module>_jax.py` (JAX) |
| its `parameter` constants | `<module>_constants.py` |
| constants it `use`s from other modules | `<module>_use_constants.py` |
| — | `<module>_jax_runtime.py`: the `_f_*` shims (Fortran intrinsics over `jax.numpy`) |

Module and subroutine names are the Fortran's, lower-cased. Inside a
subroutine:

- Every block of statements carries its origin: a comment like
  `# B004 <- L783-L791` names lines of the staged source, which differs from
  upstream only by preprocessing.
- Array indices are 0-based; a Fortran `x(p,iv)` is `x[p - 1, iv - 1]`.
  Arrays keep the Fortran's dimension order (`order="F"`).
- Derived types: the NumPy version carries them as record objects
  (`veg_vp.flnr`, `photosyns_vars.psnsun_z_patch`). The kernels flatten
  them: `photosynthesis_flat` takes one argument per component the routine
  reads, named `veg_vp__flnr`, `photosyns_vars__psnsun_z_patch`, 120
  arguments in all, and returns the 42 it writes as a tuple; the
  hydraulic-stress kernel takes 159 and returns 50; `PhotosynthesisTotal`
  36 and 11. Module state the routine reads (`elm_varctl`'s flags,
  `allocationmod__nu_com_leaf_physiology`) is passed the same way.
- `_SIGNATURES` at the top of each module lists every routine's arguments
  with intent, dtype and dimensions; it is what the verifier and
  `tools/run_call.py` use to build calls.
- Framework calls are stand-ins: `endrun` raises, history and netCDF calls
  are `pass`, module constants keep their values. A patch outside the
  filter is untouched; ELM's `spval` (1e36) marks it in the recordings.
- `veg_vp` is the parameter-file type: every `veg_vp__*` argument is a
  paramfile variable of the same name (`flnr`, `mbbopt`, `vcmaxhd`, …),
  indexed by PFT.

The files are not meant to be edited: a change goes into the engine or the
extension and the code is regenerated and re-verified.

## 3. How to run the generated code

Requirements: Python 3.11 or newer, `numpy`, `scipy`, and `jax` (tested
with jax 0.10.2 on CPU; the runtime enables 64-bit floats). No part of the
translation engine is needed to run or compare.

```bash
pip install numpy scipy jax
python tools/run_call.py examples/brazil_sp_noon_photosynthesis_flat_0033.txt
```

`examples/` holds one recorded call per case and routine (inputs before the
call, outputs after it, one value per line). The runner parses one, calls
the NumPy and the JAX version on the recorded inputs, and prints how far
each output is from the Fortran's:

```
brazil_sp_noon_photosynthesis_flat_0033.txt: photosynthesis_flat fn=4 phase=sun np_=32 -- 120 arguments, 42 outputs
NumPy (the anchor): 40 outputs, 468 values, 0.0 s
  bit-exact outputs: 40/40; max ULP distance 0, max relative difference 0.00e+00
JAX (jitted): 40 outputs, 468 values, 0.9 s
  bit-exact outputs: 19/40; max ULP distance 90, max relative difference 1.08e-14
  furthest outputs:
    photosyns_vars__ap_patch                     90 ULP   1.08e-14 rel
  second call (compiled): 0.00 s
```

The runner reports the plain maximum ULP over every finite value; the 90
ULP on `ap` (the product-limited rate) is a value near zero at a relative
difference of 1e-14, the tail the gate's dominance rule sets aside. On the
four examples the NumPy version is bit-exact on every output; the JAX
version is within 22 ULP (`brazil_bgc`), 13 ULP (hydraulic stress), and
bit-exact on the canopy sums.

Calling it from your own code:

```python
import sys
sys.path.insert(0, "output/port-elm/fortran_photosynthesismod/candidate")
sys.path.insert(0, "tools")

import jax, jax.numpy as jnp, numpy as np
from run_call import parse_dump, arguments
import photosynthesismod_numpy as anchor
import photosynthesismod_jax as kernel

inputs, recorded = parse_dump(open("examples/brazil_sp_noon_photosynthesis_flat_0033.txt").read())
sig = anchor._SIGNATURES["photosynthesis_flat"]
args = arguments(sig, inputs)                        # positional, in sig["args"] order
outputs = [a["name"] for a in sig["args"] if a["intent"] != "IN"]

out = anchor.photosynthesis_flat(*args)              # NumPy: a tuple, one entry per name in `outputs`
out = kernel.photosynthesis_flat(*[jnp.asarray(v) if isinstance(v, np.ndarray) else v for v in args])
```

Integers, logicals and the `phase` string are static under jit: pass
Python scalars, and each distinct combination compiles once (a second or
so for `Photosynthesis`).

Derivatives, in either mode. The leaf photosynthesis of the active patches
against the parameter-file entries, by reverse mode:

```python
names = [a["name"] for a in sig["args"]]
i_flnr, o_psn = names.index("veg_vp__flnr"), outputs.index("photosyns_vars__psnsun_z_patch")
fn = int(inputs["fn"]); patches = [int(p) - 1 for p in np.asarray(inputs["filterp"])[:fn]]

def psn_of(flnr):
    a = list(args); a[i_flnr] = flnr
    return kernel.photosynthesis_flat(*a)[o_psn][patches, 0].sum()

g = jax.grad(psn_of)(jnp.asarray(args[i_flnr]))     # d(sum psn)/d(flnr[pft]), one entry per PFT
```

`jax.grad` agrees with `jax.jvp` exactly on these kernels (the root finders
are fixed-count loops, not `while_loop`); the derivative record is in
section 1. A calibration built on this -- GPP over the diurnal recording,
bounded least squares on the parameter-file entries, the Jacobian's
singular values for what a day of GPP can and cannot identify -- lives in
`ilamb_agent` (`tools/attributionbasedonsourcecode/hypothesis/kernel_calibrate.py`),
because using a kernel to tune is not the recasting's business.

### Reproducing the verification

`recast-elm/case/stage.py`, `record.py`, the two `recast run` recipes and
`case/gradients.py` are the pipeline that produced everything above; the
commands are in `recast-elm/docs/photosynthesis.md`. The three cases are
built from `recast-elm/case/brazil_sp/create.sh` and its siblings
(`docs/local-case.md` is what it took on a laptop). The engine rules the
three units forced (thirty-five of them) were merged into RecastEngine
`main` as PR #34 on 2026-09-06; the generated code here is from that
branch's worktree, and the noon recording re-gated on `main` is bit-exact
again. To copy a fresh run in:

```bash
rsync -a --exclude __pycache__ --exclude staged --exclude '*.f90' --exclude '*.F90' \
    ../../recast-elm/output/translate-elm ../../recast-elm/output/port-elm \
    ../../recast-elm/output/evidence ../../recast-elm/output/recorded* \
    ../../recast-elm/output/fortran_photosynthesismod.plans.json ../../recast-elm/output/*.log output/
```
