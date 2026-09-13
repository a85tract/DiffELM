#!/usr/bin/env python3
"""Run the generated NumPy and JAX photosynthesis or canopy fluxes on one
recorded call and say how far each is from the Fortran.

    python tools/run_call.py examples/brazil_sp_noon_photosynthesis_flat_0033.txt
    python tools/run_call.py examples/brazil_sp_phs_noon_photosynthesishydraulicstress_flat_0033.txt --numpy-only
    python tools/run_call.py examples/brazil_sp_noon_canopyfluxes_flat_0001.txt

The dump is one call of the routine as ELM made it (inputs before the
call, outputs after it, one value per line in Fortran order). The kernel
is the one the dump's name carries (``photosynthesis_flat``,
``photosynthesishydraulicstress_flat``, ``photosynthesistotal_flat``,
``canopyfluxes_flat``), and the module is the kernel's.
Needs numpy and scipy; jax for the kernel. Nothing from the translation
engine.
"""
from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORTED = HERE.parent / "output" / "port-elm"

import numpy as np  # noqa: E402

# kernel -> the module that defines it; its candidate directory is
# output/port-elm/fortran_<module>/candidate.
KERNELS = {
    "photosynthesishydraulicstress_flat": "photosynthesismod",
    "photosynthesistotal_flat": "photosynthesismod",
    "photosynthesis_flat": "photosynthesismod",
    "canopyfluxes_flat": "canopyfluxesmod",
}


def parse_dump(text: str) -> tuple[dict, dict]:
    """The recorder's format: ``# name = value`` scalars in the header, then
    ``# INPUT: name(d1,d2,...)`` / ``# OUTPUT: name(d1,...)`` blocks with one
    value per line in Fortran (column-major) order."""
    inputs: dict = {}
    outputs: dict = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("# INPUT: ") or line.startswith("# OUTPUT: "):
            table = inputs if line.startswith("# INPUT") else outputs
            spec = line.split(": ", 1)[1].strip()
            name, _, dims = spec.partition("(")
            shape = tuple(int(d) for d in dims.rstrip(")").split(",") if d.strip()) if dims else ()
            count = int(np.prod(shape)) if shape else 1
            raw = lines[i + 1 : i + 1 + count]
            if raw and raw[0].strip() in ("T", "F"):
                values = np.array([v.strip() == "T" for v in raw])
            else:
                values = np.array([float(v) for v in raw], dtype=np.float64)
            table[name.strip().lower()] = values.reshape(shape, order="F") if shape else values
            i += 1 + count
            continue
        if line.startswith("# ") and " = " in line and not line.startswith("# PROBE"):
            name, _, value = line[2:].partition(" = ")
            value = value.strip()
            inputs[name.strip().lower()] = {"T": True, "F": False}.get(value, value)
        i += 1
    return inputs, outputs


def arguments(signature: dict, inputs: dict) -> list:
    """The kernel's positional arguments from the recorded inputs, typed by
    the emitted signature: integers, logicals and the ``phase`` string as
    Python scalars (static under jit), reals as float64, arrays column-major
    in the signature's dtype."""
    args = []
    for a in signature["args"]:
        key = a["name"].lower()
        if key not in inputs:
            raise KeyError(f"the recording carries no input {a['name']}")
        v = inputs[key]
        if a.get("dims"):
            dtype = {"int32": np.int32, "bool": np.bool_}.get(a["dtype"], np.float64)
            args.append(np.array(v, dtype=dtype, order="F"))
            continue
        v = v[0] if isinstance(v, np.ndarray) else v
        if a["dtype"] == "int32":
            args.append(int(float(v)))
        elif a["dtype"] == "bool":
            args.append(bool(v) if isinstance(v, (bool, np.bool_)) else bool(int(float(v))))
        elif a["dtype"] == "str":
            args.append(str(v).strip())
        else:
            args.append(np.float64(v))
    return args


def ulp_distance(x, y) -> int:
    x = np.asarray(x, dtype=np.float64).ravel()
    y = np.asarray(y, dtype=np.float64).ravel()
    if x.size != y.size or x.size == 0:
        return 0
    return int(np.max(np.abs(x.view(np.int64) - y.view(np.int64))))


def report(label: str, got, names: list[str], outputs: dict, seconds: float) -> None:
    got = got if isinstance(got, tuple) else (got,)
    rows = []
    for name, value in zip(names, got):
        ref = outputs.get(name.lower())
        if ref is None or value is None:
            continue
        value = np.asarray(value, dtype=np.float64)
        ref = np.asarray(ref, dtype=np.float64)
        if value.shape != ref.shape:
            ref = ref.reshape(value.shape, order="F")
        finite = np.isfinite(ref) & (np.abs(ref) < 1e30)      # ELM's spval marks an inactive patch
        if not finite.any():
            continue
        rel = np.max(np.abs(value[finite] - ref[finite]) / np.maximum(np.abs(ref[finite]), 1e-300))
        # The gate's two measures: the ULP distance over the *dominant*
        # elements only (within 1e-3 of the array's largest magnitude), and
        # the difference relative to the array's scale rather than to each
        # element's own. A residual of near-equal quantities (CanopyFluxes'
        # h2ocan, 1e-18 left of 1e-2) is astronomically far in plain ULP and
        # element-relative terms, and within 1e-11 of the array in the gate's.
        scale = float(np.abs(ref[finite]).max()) or 1e-300
        dominant = finite & (np.abs(ref) >= 1e-3 * scale)
        rows.append((name, ulp_distance(value[finite], ref[finite]), float(rel), int(value[finite].size),
                     ulp_distance(value[dominant], ref[dominant]),
                     float(np.abs(value[finite] - ref[finite]).max() / scale)))
    exact = sum(1 for r in rows if r[1] == 0)
    points = sum(r[3] for r in rows)
    print(f"{label}: {len(rows)} outputs, {points} values, {seconds:.1f} s")
    print(f"  bit-exact outputs: {exact}/{len(rows)}; max ULP distance {max(r[1] for r in rows)}, "
          f"max relative difference {max(r[2] for r in rows):.2e}")
    print(f"  the gate's measures: dominant ULP {max(r[4] for r in rows)}, "
          f"max difference relative to each array's scale {max(r[5] for r in rows):.2e}")
    worst = sorted(rows, key=lambda r: -r[1])[:3]
    if worst and worst[0][1] > 0:
        print("  furthest outputs:")
        for name, ulp, rel, _, dom, arel in worst:
            print(f"    {name:40s} {ulp:6d} ULP   {rel:.2e} rel   (dominant {dom} ULP, {arel:.2e} of the array's scale)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("dump", type=Path)
    parser.add_argument("--kernel", default=None, help="default: the one the dump's name carries")
    parser.add_argument("--numpy-only", action="store_true", help="skip the JAX kernel")
    args = parser.parse_args()
    kernel = args.kernel or next((k for k in KERNELS if k in args.dump.name), None)
    if kernel is None:
        raise SystemExit(f"cannot tell the kernel from {args.dump.name}; give --kernel")
    module = KERNELS.get(kernel, "photosynthesismod")
    sys.path.insert(0, str(PORTED / f"fortran_{module}" / "candidate"))
    inputs, outputs = parse_dump(args.dump.read_text())
    import importlib

    anchor = importlib.import_module(f"{module}_numpy")

    signature = anchor._SIGNATURES[kernel]
    names = [a["name"] for a in signature["args"] if a["intent"] != "IN"]
    values = arguments(signature, inputs)
    head = " ".join(f"{k}={inputs[k]}" for k in ("fn", "num_nolakeurbanp", "phase", "np_") if k in inputs)
    print(f"{args.dump.name}: {kernel} {head} -- {len(values)} arguments, {len(names)} outputs")

    t = time.perf_counter()
    got = getattr(anchor, kernel)(*[np.array(v, order="F") if isinstance(v, np.ndarray) else v for v in values])
    report("NumPy (the anchor)", got, names, outputs, time.perf_counter() - t)
    if args.numpy_only:
        return 0

    import jax
    import jax.numpy as jnp
    ported = importlib.import_module(f"{module}_jax")

    jargs = [jnp.asarray(v) if isinstance(v, np.ndarray) else v for v in values]
    t = time.perf_counter()
    got = getattr(ported, kernel)(*jargs)  # first call compiles
    jax.block_until_ready(got)
    report("JAX (jitted)", got, names, outputs, time.perf_counter() - t)
    t = time.perf_counter()
    got = getattr(ported, kernel)(*jargs)
    jax.block_until_ready(got)
    print(f"  second call (compiled): {time.perf_counter() - t:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
