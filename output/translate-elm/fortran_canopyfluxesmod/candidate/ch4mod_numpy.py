"""Machine-translated from CH4Mod.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from ch4mod_constants import *  # noqa: F401,F403
from ch4mod_use_constants import *  # noqa: F401,F403
import ch4varcon_numpy as _ch4varcon
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gri
import pftvarcon_numpy as _pftvarcon
import sharedparamsmod_numpy as _sha
import shr_infnan_mod_numpy as _shr_infnan_mod
import spmdmod_numpy as _spmdmod
import topounit_varcon_numpy as _topo
import topounitdatatype_numpy as _top
import tridiagonalmod_numpy as _tri
import vegetationdatatype_numpy as _vege
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'init': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(CH4_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'cellorg_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}, {'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'initallocate': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(CH4_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'inithistory': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(CH4_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initcold': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(CH4_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'cellorg_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}, {'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(CH4_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'readch4params': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_lakec', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_lakec', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'lakestate_vars', 'dtype': 'UNKNOWN(TYPE(LAKESTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_vars', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilhydrology_vars', 'dtype': 'UNKNOWN(TYPE(SOILHYDROLOGY_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'energyflux_vars', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'lnd2atm_vars', 'dtype': 'UNKNOWN(TYPE(LND2ATM_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'elm_fates', 'dtype': 'UNKNOWN(TYPE(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4_prod': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}]}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'lake', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'dtime', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'elm_fates', 'dtype': 'UNKNOWN(TYPE(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4_oxid': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}]}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'lake', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'dtime', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4_aere': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}]}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'lake', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_vars', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'energyflux_vars', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'dtime', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'elm_fates', 'dtype': 'UNKNOWN(TYPE(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'siteoxaere': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'is_vegetated', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'watsat', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'h2osoi_vol', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 't_soisno', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'conc_ch4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'rootr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'qflx_tran_veg', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'annsum_npp', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'annavg_agnpp', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'annavg_bgnpp', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'elai', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'frootc', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'poros_tiller', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'rootfr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'grnd_ch4_cond', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'conc_o2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'c_atm', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'z', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'dz', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'tranloss', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': None}], 'buffer': True}, {'name': 'aere', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': None}], 'buffer': True}, {'name': 'oxaere', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': None}], 'buffer': True}], 'result': None, 'result_dtype': None}, 'ch4_ebul': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}]}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'lake', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'lakestate_vars', 'dtype': 'UNKNOWN(TYPE(LAKESTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'dtime', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4_tran': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}]}, {'name': 'dtime_ch4', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'sat', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'lake', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'energyflux_vars', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'dtime', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'get_jwt': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'jwt', 'dtype': 'int32', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}], 'buffer': True}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'ch4_annualupdate': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_methp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'dt', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'dayspyr', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}}

_LIBM_STRICT = os.environ.get("PY_LIBM_STRICT", "1") == "1"
"""Strict libm, on by default.

``np.exp``/``log``/``power`` (npy_math, SIMD) differ from glibc libm by one
ULP. This backend serves the bit-exact gates, so agreement wins; setting
``PY_LIBM_STRICT=0`` buys throughput, and the njit and CUDA backends are the
ones to reach for when throughput is the point.
"""


def _f_vexp(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([math.exp(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.exp(x)


def _f_vlog(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([_f_log(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log(x)


def _f_vlog10(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([_f_log10(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log10(x)


def _f_vpow(a: Any, b: Any) -> Any:
    """array ** : CPython scalar pow == gfortran (libm pow / squaring for
    int exponents); np.power is 1 ULP off either."""
    if _LIBM_STRICT:
        bc = np.broadcast(a, b)
        return np.array([x**y for x, y in bc]).reshape(bc.shape)
    return a**b


def _f_powi(x: Any, n: Any) -> Any:
    """``x ** n`` for an integer exponent the compiler could not read off.

    ``(xe(i)-x0)**(j-1)`` inside a loop is one: there is no literal to
    expand, so what the emitter had left was Python's ``**``, which is a
    libm ``pow`` call. gfortran does not call ``pow`` for an integer
    exponent at any point -- libgcc's ``__powidf2`` squares and multiplies,
    LSB first, exactly as ``expand_power`` spells out when the exponent *is*
    a literal -- and the two are one to two ULP apart, which is enough to
    fail a bit-exact gate and not enough to notice by looking.
    """
    count = int(n)
    remaining = -count if count < 0 else count
    result: Any = None
    square = x
    while remaining:
        if remaining & 1:
            result = square if result is None else result * square
        remaining >>= 1
        if remaining:
            square = square * square
    if result is None:
        return x**0
    return 1.0 / result if count < 0 else result


def _f_cfold(fn: Any, *args: Any) -> Any:
    """gfortran evaluates constant-argument intrinsics at COMPILE time
    with MPFR (correctly rounded) — that value matches no runtime libm
    (proven: gamma(1.8) differs from BOTH libgfortran and glibc)."""
    import mpmath as mp

    with mp.workprec(200):
        return float(getattr(mp, fn)(*[mp.mpf(float(a)) for a in args]))


def _f_vachar(x: Any) -> Any:
    """Fortran ACHAR over an array: one character per element.

    ``chr`` elementwise rather than a NumPy ``str_`` view, because the
    result is an item list a WRITE hands to the formatter one value at a
    time, and a fixed-width NumPy string array would pad every one of them.
    """
    return np.array([chr(int(v)) for v in np.ravel(x)], dtype=object).reshape(np.shape(x))


def _f_vceil(x: Any) -> Any:
    """Fortran CEILING returns default INTEGER."""
    return np.ceil(x).astype(np.int32)


def _f_vfloor(x: Any) -> Any:
    """Fortran FLOOR returns default INTEGER; np.floor returns float."""
    return np.floor(x).astype(np.int32)


class _FLoopExit(Exception):
    """``EXIT <name>`` naming a DO that is not the innermost one.

    Python's ``break`` leaves one loop, and Fortran's named EXIT leaves the
    one it names. Emitting ``break`` for both is not a shape difference: it
    leaves the *inner* loop and then runs whatever follows it inside the
    outer one, so the program keeps going down a path the Fortran had
    abandoned. The named loop catches this and checks the name, so an EXIT
    crossing two loops passes through the first.
    """


class _FLoopCycle(Exception):
    """``CYCLE <name>`` naming a DO that is not the innermost one.

    The counterpart of ``_FLoopExit``, and the more dangerous of the two: a
    wrong ``continue`` re-runs an inner loop that was supposed to be
    finished, which usually still terminates and still produces numbers.
    """


class _FBlockExit(Exception):
    """``EXIT <name>`` naming an enclosing BLOCK construct.

    A BLOCK is inlined rather than emitted as a scope of its own, so there
    is no Python construct for a ``break`` to leave -- it would bind to
    whatever loop happens to be outside.
    """


class _FGoto(Exception):
    """forward-goto region jump (structured replacement for `goto L`)."""


def _f_ecall(fn: Any, *args: Any, **kw: Any) -> Any:
    """ELEMENTAL procedure broadcast over array actuals: run the scalar
    translation per element (keeps the strict-libm scalar paths and the
    scalar control flow intact). Keywords (optional/want_ sentinels)
    broadcast alongside."""
    return np.vectorize(fn)(*args, **kw)


def _f_copy_out(dst: Any, src: Any) -> None:
    """Copy a callee's returned OUT array into the caller's buffer.

    ``dst[...] = src`` when the shapes agree; when they do not -- a
    ``pcols``-wide buffer receiving an ``ncol``-wide result, or a rank-1
    buffer receiving a section -- the overlap is copied and the rest left as
    it was, which is what Fortran's by-reference OUT did. ``None`` is an
    unsupplied optional, and nothing is written."""
    if dst is None:
        return
    if not isinstance(src, np.ndarray):
        dst[...] = src
        return
    if src.shape == dst.shape:
        dst[...] = src
        return
    if src.ndim == dst.ndim and src.ndim > 1:
        slices = tuple(slice(0, min(s, d)) for s, d in zip(src.shape, dst.shape, strict=True))
        dst[slices] = src[slices]
    else:
        n = min(src.size, dst.size)
        dst.ravel()[:n] = src.ravel()[:n]


def _f_seq_tail(arr: Any, start: Any, *leading: Any) -> Any:
    """Sequence association of an array element with an assumed-size dummy.

    The caller's storage from 0-based column-major position ``start`` to the
    end of ``arr``, which is what ``x(*)`` spans when ``a(i, j)`` is passed
    for it. A view when ``arr`` is Fortran-contiguous -- every array the gate
    draws and every reshaped window is -- so the callee's in-place writes
    land in the caller's array; otherwise a copy, which ``_f_seq_tail_out``
    writes back.

    ``leading`` are the extents of a rank-2 dummy's leading axes, ``u(iue,
    *)``. The BLAS idiom ``h12(..., a(i, 1), mda, ...)`` -- a row of the
    matrix walked with the matrix's own leading extent -- is the matrix from
    that row and column on, ``a[i-1:, :]``: a view whatever the memory order,
    and its last column is the partial one Fortran's storage has. Any other
    leading extent folds the tail in column-major order onto as many whole
    columns as the storage holds."""
    at = int(start)
    extents = [int(e) for e in leading]
    if len(extents) == 1 and np.ndim(arr) == 2 and extents[0] == np.shape(arr)[0] > 0:
        return arr[at % extents[0] :, at // extents[0] :]
    flat = np.ravel(arr, order="F")[at:]
    if not extents:
        return flat
    block = 1
    for extent in extents:
        block *= extent
    whole = (flat.size // block) * block if block else 0
    return np.reshape(flat[:whole], (*extents, -1), order="F")


def _f_seq_tail_out(dst: Any, start: Any, src: Any) -> None:
    """Copy a callee's returned assumed-size array back onto the storage
    ``_f_seq_tail(dst, start, ...)`` handed it.

    Where the tail was a view the callee wrote the caller's array in place
    and there is nothing to do; where ``dst`` is not Fortran-contiguous the
    tail was a copy, and the callee's writes reach ``dst`` only through
    here, at the same column-major positions."""
    if dst is None or not isinstance(src, np.ndarray):
        return
    if np.may_share_memory(src, dst):
        return
    values = np.ravel(src, order="F")
    flat = np.ravel(dst, order="F")
    at = int(start)
    n = min(values.size, max(flat.size - at, 0))
    if n <= 0:
        return
    flat[at : at + n] = values[:n]
    if not np.may_share_memory(flat, dst):
        dst[...] = np.reshape(flat, np.shape(dst), order="F")


def _f_rstep(lo: Any, hi: Any, st: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive, 1-based) -> python slice; the
    exclusive stop edge underflows at hi==1, which needs None."""
    return slice(lo - 1, hi - 2 if hi >= 2 else None, st)


def _f_rstep_lb(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive) with declared lower bound lb.

    Either edge may be None: Fortran lets a section leave one implied."""
    start = None if lo is None else lo - lb
    stop = None
    if hi is not None:
        index = hi - lb
        stop = index - 1 if index >= 1 else None
    return slice(start, stop, st)


def _f_rstep_any(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st with a step of either sign (a variable the source
    reads at run time), inclusive edges, declared lower bound lb; either
    edge may be implied. Ascending, the stop edge is one past ``hi``;
    descending, ``_f_rstep_lb`` works it out (#75)."""
    if st < 0:
        return _f_rstep_lb(lo, hi, st, lb)
    start = None if lo is None else lo - lb
    stop = None if hi is None else hi - lb + 1
    return slice(start, stop, st)


def _f_vdot(a: Any, b: Any) -> Any:
    """Fortran DOT_PRODUCT accumulates in order; np.dot (BLAS/pairwise)
    rounds differently."""
    if _LIBM_STRICT:
        s = 0.0
        # Unchecked on purpose: this is the emitted runtime, and it has
        # been through bit-exact gates in this form. A length mismatch is
        # invalid Fortran that never reaches here.
        for x, y in zip(np.ravel(a), np.ravel(b)):  # noqa: B905
            s += x * y
        return s
    return np.dot(a, b)


def _f_vsum(a: Any, axis: Any = None) -> Any:
    """Fortran SUM accumulates in element order; np.sum pairs terms and
    rounds differently (CLUBB's vertical_integral: 12 ULP)."""
    if _LIBM_STRICT:
        arr = np.asarray(a)
        if axis is None:
            s = arr.dtype.type(0) if arr.dtype.kind in "fc" else 0
            for x in np.ravel(arr, order="F"):
                s = s + x
            return s
        out = np.zeros(arr.shape[:axis] + arr.shape[axis + 1 :], dtype=arr.dtype)
        for i in range(arr.shape[axis]):
            out = out + np.take(arr, i, axis=axis)
        return out
    return np.sum(a, axis=axis)


def _fstr_eq(a: str, b: str) -> bool:
    """Fortran character equality: pad shorter operand with blanks."""
    return a.rstrip(" ") == b.rstrip(" ")


class _new_derived:  # noqa: N801  (the emitted name; not a class the engine exposes)
    """Fortran derived-type local: attribute container (components are
    attached by translated allocate statements)."""

    pass


def _copy_derived(obj: Any) -> Any:
    """Fortran derived-type assignment is a DEEP copy (incl. array
    components); python name binding is not."""
    import copy

    return copy.deepcopy(obj)


def _f_trim(s: str) -> str:
    """Fortran TRIM: strip trailing blanks only."""
    return s.rstrip(" ")


def _f_len_trim(s: str) -> int:
    return len(s.rstrip(" "))


def _f_adjustl(s: str) -> str:
    """Fortran ADJUSTL keeps length (pads right)."""
    return s.lstrip(" ").ljust(len(s))


def _f_sqrt(x: Any) -> Any:
    """Fortran SQRT of a negative real is a NaN, not an exception.

    ``math.sqrt`` raises ValueError there, which turns a number the Fortran
    would have carried on computing with into a crash -- and a crash the
    differential gate reports as "the candidate raised" rather than as the
    NaN both sides produce. Non-negative arguments go through ``math.sqrt``
    unchanged: the correctly-rounded hardware square root, bit for bit what
    the compiled reference does.
    """
    return math.sqrt(x) if x >= 0.0 else float("nan")


def _f_log(x: Any) -> Any:
    """Fortran LOG outside its domain is an IEEE value, not an exception.

    ``math.log`` raises ValueError at zero and below, where the compiled
    reference carries on with ``-Infinity`` and ``NaN`` -- and where the body
    that reached it usually clamps the result a line later, as
    ``iixexp`` does with an index off an exponential mesh. Raising there
    turns a number both sides agree on into "the candidate raised", which
    the differential gate reports as no comparison at all. Positive
    arguments go through ``math.log`` unchanged, which is the compiled
    reference's own libm call.
    """
    if x > 0.0:
        return math.log(x)
    return float("-inf") if x == 0.0 else float("nan")


def _f_log10(x: Any) -> Any:
    """Fortran LOG10 outside its domain, for the reason ``_f_log`` gives."""
    if x > 0.0:
        return math.log10(x)
    return float("-inf") if x == 0.0 else float("nan")


_INT32_LIMIT = 2147483648.0
"""One past the largest default INTEGER, as a float: the conversion's edge."""


def _f_int(x: Any, kind: Any = None) -> Any:
    """Fortran INT: truncate toward zero, into an integer of the given kind.

    Python's ``int`` raises on a NaN and grows without bound on a value no
    INTEGER can hold; the compiled reference does neither. gfortran emits the
    hardware conversion, which answers every value it cannot represent --
    NaN and overflow alike -- with the most negative integer of the kind, and
    a body that has just taken ``LOG`` of something non-positive is exactly
    where that happens. ``iixexp`` then clamps the index to ``1``, on both
    sides, which is the number the comparison is about.
    """
    dtype = np.int64 if int(kind or 4) == 8 else np.int32
    limit = _INT32_LIMIT * (2**32 if dtype is np.int64 else 1)
    if isinstance(x, (int, np.integer)):
        return dtype(x)
    value = float(x)
    if not -limit <= value < limit:  # NaN compares false and lands here too
        return dtype(-limit)
    return dtype(int(value))


def _f_min(*xs: Any) -> Any:
    """gfortran MIN, as the f2py reference actually computes it (measured
    against the built module, not a standalone toy): a NaN operand is
    absorbed and the other returned wherever it falls -- ``min(NaN, x)`` and
    ``min(x, NaN)`` are both ``x`` -- and the result is NaN only when every
    operand is. This is IEEE ``fmin`` order. gfortran at the golden ``-O1
    -fno-fast-math`` flags emits the comparison with the *computed* operand in
    the position that makes the constant win, so a body reaching ``min(1.0_wp,
    x)`` with ``x`` gone NaN keeps the 1.0 -- a comparison model
    (``(a<b)?a:b``) would let that NaN through and mismatch the reference,
    which is what the earlier "propagate on the right" rule did. Python's
    builtin ``min`` returns its first argument on a NaN, a different trap
    again."""
    r = xs[0]
    for b in xs[1:]:
        if r != r:
            r = b
        elif b == b and b < r:
            r = b
    return r


def _f_max(*xs: Any) -> Any:
    r = xs[0]
    for b in xs[1:]:
        if r != r:
            r = b
        elif b == b and b > r:
            r = b
    return r


def _f_vmin(a: Any, b: Any) -> Any:
    """elementwise gfortran MIN semantics (see _f_min): a NaN in either
    operand is absorbed, so ``fmin`` rather than a comparison that would let
    an operand's NaN through."""
    return np.fmin(a, b)


def _f_vmax(a: Any, b: Any) -> Any:
    return np.fmax(a, b)


def _f_nint(x: Any) -> Any:
    """Fortran NINT: round half away from zero (not banker's rounding).
    Python round() uses banker's rounding: round(0.5)=0, round(2.5)=2.
    Fortran NINT: NINT(0.5)=1, NINT(2.5)=3."""
    if isinstance(x, (float, np.floating)):
        return np.int32(math.floor(x + 0.5)) if x >= 0 else np.int32(math.ceil(x - 0.5))
    return np.int32(x)


def _f_sign(a: Any, b: Any) -> Any:
    """Fortran SIGN(a,b). Real b: IEEE copysign (gfortran distinguishes
    -0.0 -> -|a|). Integer b: value compare, b == 0 -> +|a| (differs from
    copysign there — the classic port trap)."""
    if isinstance(b, (float, np.floating)):
        return math.copysign(abs(a), b)
    return abs(a) if b >= 0 else -abs(a)


def _f_mod(a: Any, p: Any) -> Any:
    """Fortran MOD(a,p) = a - int(a/p)*p (truncated, sign follows a).
    Python % floors (sign follows p) — not equivalent for negatives."""
    return a - int(a / p) * p


def _f_int_div(a: Any, b: Any) -> Any:
    """Fortran integer division truncates toward zero; Python // floors."""
    return int(a / b)


def _f_io_values(items: Any) -> list[Any]:
    """An output item list, one value per element.

    A whole array is as many values as it has elements -- Fortran writes them
    all, and repeats the format over them -- so an item that is an array is
    flattened here rather than handed to a formatter that would ask an array
    for its single float.
    """
    values: list[Any] = []
    for item in items:
        if isinstance(item, np.ndarray) and item.ndim:
            values.extend(np.ravel(item).tolist())
        else:
            values.append(item)
    return values


def _f_list_write(*items: Any) -> Any:
    """gfortran list-directed WRITE: the record it produces, item by item.

    Measured against gfortran, because the point of this function is to
    reproduce another language's output byte for byte. An ``integer`` is a
    12-column right-justified field; a ``real(8)`` is 26 columns (a G25.17E3
    field and the blank that separates it from the next); a ``character`` is a
    blank and then its own characters; a ``logical`` is a blank and ``T`` or
    ``F``. Nothing is prepended to the record: the leading blank a
    list-directed record famously starts with is the first field's own
    padding, and adding one as well put every record a column out.

    Percent formatting throughout, deliberately: ``%`` is the spelling whose
    width, precision and sign rules match the Fortran edit descriptors this
    is emulating, and restating them in ``format`` would be a re-derivation
    of something already validated against real output.
    """
    out = ""
    for it in _f_io_values(items):
        if isinstance(it, str):
            out += " " + it
        elif isinstance(it, (bool, np.bool_)):
            out += " T" if it else " F"
        elif isinstance(it, (int, np.integer)):
            out += "%12d" % int(it)  # noqa: UP031
        else:
            out += _f_list_real(float(it))
    return out


def _f_list_real(v: float) -> str:
    """One ``real(8)`` of a list-directed record.

    The F form is right-justified in 21 columns with five blanks after it;
    the E form is right-justified in 26. How many decimals the F form carries
    is decided by the digits before the point -- seventeen significant
    figures in all -- and zero has one such digit, which is why ``0.0`` comes
    out with sixteen decimals where ``0.5`` has seventeen.
    """
    av = abs(v)
    if v == 0.0 or (0.1 <= av < 1e17):
        int_digits = 1 if v == 0.0 else (0 if av < 1.0 else len(str(int(av))))
        return ("%.*f" % (17 - int_digits, v)).rjust(21) + " " * 5  # noqa: UP031
    mant, ex = ("%.16E" % v).split("E")  # noqa: UP031
    return ("%sE%+04d" % (mant, int(ex))).rjust(26)  # noqa: UP031


_FMT_TOKEN = _re.compile(
    r"\s*(?:(?P<rep>\d+)?\s*(?P<ed>I\d+(?:\.\d+)?|F\d+\.\d+"
    r"|E[SN]?\d+\.\d+(?:E\d+)?|G\d+\.\d+|A(?:\d+)?|L\d+|\d*X|/"
    r"|'[^']*'|\"[^\"]*\"))\s*,?",
    _re.I,
)


def _f_fmt_records(fmt: str, values: list[Any]) -> list[str]:
    """The records one formatted transfer writes, for the edit descriptors
    the corpus uses: ``Iw[.m]``, ``Fw.d``, ``Ew.d`` / ``ESw.d``, ``Gw.d``,
    ``A[w]``, ``Lw``, ``nX``, ``/``, literals, repeat counts. Fortran field
    semantics: right-justified, asterisks on overflow, ``Iw.m`` zero-filled
    to ``m`` digits, ``E`` as ``0.dddE+ee``.

    A *list* because a format shorter than its item list does not truncate:
    Fortran reverts to the start of the format and, in doing so, ends the
    record and begins another. ``write(u, '(3a1)') achar(pixel)`` on a
    four-component pixel writes two records, and a translation that wrote one
    would be a file the source never produced. ``/`` ends a record the same
    way.
    """
    body = fmt.strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1]
    records: list[str] = []
    out: list[str] = []
    pos = 0
    while True:
        if pos >= len(body):
            if not values:
                break
            if not body:
                raise ValueError(f"_f_fmt_write: format {fmt!r} has no edit descriptor")
            records.append("".join(out))  # format reversion ends the record
            out, pos = [], 0
            continue
        m = _FMT_TOKEN.match(body, pos)
        if not m or m.end() == pos:
            raise ValueError(f"_f_fmt_write: cannot parse {fmt!r}")
        pos = m.end()
        rep = int(m.group("rep")) if m.group("rep") else 1
        ed = m.group("ed")
        for _ in range(rep):
            u = ed.upper()
            if u.startswith(("'", '"')):
                out.append(ed[1:-1])
            elif u.endswith("X"):
                out.append(" " * (int(u[:-1]) if u[:-1] else 1))
            elif u == "/":
                records.append("".join(out))
                out = []
            else:
                if not values:
                    # A data edit descriptor with no value left: the transfer
                    # ends here, and whatever the format has after it is not
                    # written.
                    records.append("".join(out))
                    return records
                out.append(_fmt_one(u, values.pop(0)))
    records.append("".join(out))
    return records


def _f_fmt_write(fmt: str, *vals: Any) -> str:
    """Formatted internal WRITE (#16): every record the format produces, the
    record terminators between them spelled ``\n`` the way an internal write
    to a character array would hold them."""
    return "\n".join(_f_fmt_records(fmt, _f_io_values(vals)))


def _fmt_one(u: str, v: Any) -> str:
    def fit(s: str, w: int) -> str:
        # ``w = 0`` asks for the shortest field the value fits in -- what
        # ``(i0)`` and ``(f0.6)`` are written for; the value never overflows
        # a width it chooses itself.
        if w == 0:
            return s
        return s.rjust(w) if len(s) <= w else "*" * w

    if u[0] == "I":
        width, _, minimum = u[1:].partition(".")
        iv = int(v)
        digits = str(abs(iv))
        if minimum:
            digits = digits.rjust(int(minimum), "0")
        return fit(("-" if iv < 0 else "") + digits, int(width))
    if u[0] == "F":
        width, decimals = u[1:].split(".")
        s = f"{float(v):.{int(decimals)}f}"
        if s.startswith("0.") and len(s) > int(width):
            s = s[1:]
        elif s.startswith("-0.") and len(s) > int(width):
            s = "-" + s[2:]
        return fit(s, int(width))
    if u[0] == "E":
        sci = u.startswith("ES")
        spec = u[2:] if u.startswith(("ES", "EN")) else u[1:]
        wd, _, ee = spec.partition("E")
        w, d = (int(x) for x in wd.split("."))
        ew = int(ee) if ee else 2
        x = float(v)
        if x == 0.0:
            mant, exp = 0.0, 0
        else:
            exp = int(np.floor(np.log10(abs(x))))
            if sci:
                mant = round(x / 10.0**exp, d)
                if abs(mant) >= 10.0:
                    mant /= 10.0
                    exp += 1
            else:
                exp += 1
                mant = round(x / 10.0**exp, d)
                if abs(mant) >= 1.0:
                    mant /= 10.0
                    exp += 1
        s = f"{mant:.{d}f}E{'+' if exp >= 0 else '-'}{abs(exp):0{ew}d}"
        return fit(s, w)
    if u[0] == "G":
        width, decimals = u[1:].split(".")
        return fit(f"{float(v):.{int(decimals)}g}", int(width))
    if u[0] == "A":
        s = str(v)
        if len(u) > 1:
            w = int(u[1:])
            return s[:w] if len(s) >= w else s.rjust(w)
        return s
    if u[0] == "L":
        return fit("T" if bool(v) else "F", int(u[1:]))
    raise ValueError(f"_f_fmt_write: descriptor {u}")


def _f_unpack(vector: Any, mask: Any, field: Any) -> Any:
    """Fortran UNPACK: scatter vector elements into field where mask is True."""
    result = field.copy()
    result[mask] = vector[: np.count_nonzero(mask)]
    return result


def _f_eoshift(array: Any, shift: Any, axis: Any = 0) -> Any:
    """Fortran EOSHIFT: shift and fill with zeros (no wrap-around)."""
    result = np.zeros_like(array)
    n = array.shape[axis]
    s = int(shift)
    if s > 0:
        slc_src = [slice(None)] * array.ndim
        slc_dst = [slice(None)] * array.ndim
        slc_src[axis] = slice(s, None)
        slc_dst[axis] = slice(None, n - s)
        result[tuple(slc_dst)] = array[tuple(slc_src)]
    elif s < 0:
        slc_src = [slice(None)] * array.ndim
        slc_dst = [slice(None)] * array.ndim
        slc_src[axis] = slice(None, s)
        slc_dst[axis] = slice(-s, None)
        result[tuple(slc_dst)] = array[tuple(slc_src)]
    else:
        result[...] = array
    return result


def _f_index(string: str, substring: str) -> int:
    """Fortran INDEX: 1-based position, 0 if not found."""
    p = string.find(substring)
    return p + 1 if p >= 0 else 0


def _f_huge(x: Any) -> Any:
    """Fortran HUGE: largest representable value of same type."""
    if isinstance(x, (float, np.floating)):
        return np.finfo(np.float64).max
    return np.iinfo(np.int32).max


def _f_tiny(x: Any) -> Any:
    """Fortran TINY: smallest positive normalized value."""
    return np.finfo(np.float64).tiny


def _f_epsilon(x: Any) -> Any:
    """Fortran EPSILON: smallest difference from 1.0 of same type."""
    return np.finfo(np.float64).eps


def _f_modulo(a: Any, p: Any) -> Any:
    """Fortran MODULO(a,p): result has sign of p (floored). Python % semantics."""
    return a % p


def _int_bits(*vals: Any) -> int | None:
    """The widest integer KIND among the operands, in bits, or ``None`` when
    none carries a dtype -- a bare literal -- in which case the operation
    stays unbounded, as it always was.

    Fortran's bit intrinsics work on the operand's KIND, 32- or 64-bit two's
    complement; a Python int is unbounded and keeps bits Fortran drops, which
    put ``mt19937_64`` wrong past its first tempering step (#15)."""
    width = None
    for v in vals:
        dt = getattr(v, "dtype", None)
        if dt is not None and np.issubdtype(dt, np.integer):
            b = dt.itemsize * 8
            width = b if width is None else max(width, b)
    return width


def _wrap_signed(v: Any, bits: int | None) -> Any:
    if bits is None:
        return int(v)
    v = int(v) & ((1 << bits) - 1)
    if v >= (1 << (bits - 1)):
        v -= 1 << bits
    return v


def _f_iand(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) & (int(b) & m), bits)


def _f_ior(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) | (int(b) & m), bits)


def _f_ieor(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) ^ (int(b) & m), bits)


def _f_ishft(i: Any, shift: Any) -> Any:
    """Fortran ISHFT: a LOGICAL shift (zero-fill), positive = left, negative
    = right, within the operand's bit width (#15)."""
    s = int(shift)
    bits = _int_bits(i)
    v = int(i)
    if bits is not None:
        v &= (1 << bits) - 1  # the unsigned view, for a logical shift
    r = (v << s) if s >= 0 else (v >> (-s))
    return _wrap_signed(r, bits)


def _f_scan(string: str, set_chars: str) -> int:
    """Fortran SCAN: 1-based index of first char in set, 0 if none."""
    for i, c in enumerate(string):
        if c in set_chars:
            return i + 1
    return 0


def _f_kind(x: Any) -> Any:
    if isinstance(x, (float, np.floating)):
        return 8
    if isinstance(x, (int, np.integer)):
        return 4
    return 1


def _f_precision(x: Any) -> Any:
    return 15


def _f_radix(x: Any) -> Any:
    """Fortran RADIX: the base of the model number system, 2 for every
    integer and IEEE real kind numpy has. A Python int, as RADIX is a
    default integer: ``base**l`` then stays exact where an int32 would
    wrap, and it widens to float64 the moment it meets one."""
    return 2


def _f_transfer(source: Any, mold: Any) -> Any:
    """Fortran TRANSFER: reinterpret bit pattern."""
    src = np.array(source)
    viewed = src.view(np.array(mold).dtype)
    if hasattr(mold, "__len__"):
        return viewed.reshape(np.shape(mold))
    return viewed.flat[0]


def _f_is_iostat_end(stat: int) -> bool:
    return stat < 0


def _f_lbound(arr: Any, dim: Any = None) -> Any:
    """Fortran LBOUND is always 1 for standard arrays."""
    if dim is not None:
        return 1
    return np.ones(arr.ndim, dtype=np.int32)


def _f_c_loc(x: Any) -> Any:
    return id(x)


def _f_dim(x: Any, y: Any) -> Any:
    """Fortran DIM(x,y) = max(x-y, 0)."""
    return max(x - y, 0)


def _f_mvbits(from_val: Any, frompos: Any, length: Any, to_val: Any, topos: Any) -> Any:
    """Fortran MVBITS: copy bits. Returns modified to_val."""
    mask = (1 << length) - 1
    bits = (int(from_val) >> int(frompos)) & mask
    to_int = int(to_val)
    to_int &= ~(mask << int(topos))
    to_int |= bits << int(topos)
    return type(to_val)(to_int)


def _f_verf(x: Any) -> Any:
    from scipy.special import erf as _sp_erf

    return _sp_erf(x)


def _f_verfc(x: Any) -> Any:
    from scipy.special import erfc as _sp_erfc

    return _sp_erfc(x)


class _FIntrinsicModule:
    """The public names of one Fortran intrinsic module, as a namespace.

    ``USE ISO_FORTRAN_ENV`` names a module the standard (or the compiler)
    provides rather than one sitting in the tree, so there is no companion to
    translate and nothing to import. Binding such a USE the way an ordinary
    one is bound emits ``import iso_fortran_env_numpy``, a module that can
    never exist, and the translated file fails at import before any number is
    wrong. The emitter binds it to one of the objects below instead, and
    because they are part of this runtime they are already in the generated
    file -- no import line is emitted for them at all.
    """

    def __init__(self, **names: Any) -> None:
        self.__dict__.update(names)


def _f_ieee_value(x: Any, cls: Any) -> Any:
    """``IEEE_VALUE(X, CLASS)``: the class constants are spelled as themselves."""
    return {
        "ieee_positive_inf": np.inf,
        "ieee_negative_inf": -np.inf,
        "ieee_quiet_nan": np.nan,
        "ieee_signaling_nan": np.nan,
        "ieee_positive_zero": 0.0,
        "ieee_negative_zero": -0.0,
    }[cls]


# The named constants of these modules are kind *numbers* -- ``real64`` is 8,
# not a dtype -- because that is what the source reads when it compares one
# (``if (kind(x) /= real64)``). The frontend has a table of its own mapping the
# same names to dtypes for a declaration; the two are different questions.
_iso_fortran_env = _FIntrinsicModule(
    int8=np.int32(1),
    int16=np.int32(2),
    int32=np.int32(4),
    int64=np.int32(8),
    real32=np.int32(4),
    real64=np.int32(8),
    real128=np.int32(16),
    input_unit=np.int32(5),
    output_unit=np.int32(6),
    error_unit=np.int32(0),
    iostat_end=np.int32(-1),
    iostat_eor=np.int32(-2),
    numeric_storage_size=np.int32(32),
    character_storage_size=np.int32(8),
    file_storage_size=np.int32(8),
)

# ``c_null_char`` and ``c_new_line`` are the characters, not the two-character
# escapes that spell them in source: ``C_NULL_CHAR`` is ``ACHAR(0)``, and a
# string terminated with a literal backslash-zero is not terminated at all.
_iso_c_binding = _FIntrinsicModule(
    c_int=np.int32(4),
    c_short=np.int32(2),
    c_long=np.int32(8),
    c_long_long=np.int32(8),
    c_size_t=np.int32(8),
    c_int8_t=np.int32(1),
    c_int16_t=np.int32(2),
    c_int32_t=np.int32(4),
    c_int64_t=np.int32(8),
    c_float=np.int32(4),
    c_double=np.int32(8),
    c_long_double=np.int32(16),
    c_float_complex=np.int32(4),
    c_double_complex=np.int32(8),
    c_bool=np.int32(1),
    c_char=np.int32(1),
    c_null_char=chr(0),
    c_new_line=chr(10),
    c_carriage_return=chr(13),
    c_horizontal_tab=chr(9),
    c_null_ptr=None,
    c_loc=_f_c_loc,
)

_ieee_arithmetic = _FIntrinsicModule(
    ieee_is_nan=np.isnan,
    ieee_is_finite=np.isfinite,
    ieee_is_negative=np.signbit,
    ieee_is_normal=lambda x: np.isfinite(x) & (x != 0.0),
    ieee_value=_f_ieee_value,
    ieee_support_datatype=lambda *_a: True,
    ieee_positive_inf="ieee_positive_inf",
    ieee_negative_inf="ieee_negative_inf",
    ieee_quiet_nan="ieee_quiet_nan",
    ieee_signaling_nan="ieee_signaling_nan",
    ieee_positive_zero="ieee_positive_zero",
    ieee_negative_zero="ieee_negative_zero",
)

_ieee_exceptions = _FIntrinsicModule()
_ieee_features = _FIntrinsicModule()

# The translated module is serial, so the OpenMP enquiries answer as the
# runtime library does outside a parallel region. A translation that reported
# more than one thread would be describing a program that is not running.
_omp_lib = _FIntrinsicModule(
    omp_get_num_threads=lambda: np.int32(1),
    omp_get_max_threads=lambda: np.int32(1),
    omp_get_thread_num=lambda: np.int32(0),
    omp_get_num_procs=lambda: np.int32(1),
    omp_in_parallel=lambda: False,
    omp_get_wtime=lambda: 0.0,
)
_omp_lib_kinds = _FIntrinsicModule()
_openacc = _FIntrinsicModule(acc_get_num_devices=lambda *_a: np.int32(0))


# -- external files ----------------------------------------------------------
#
# The I/O statements that write a variable -- READ, INQUIRE, OPEN's NEWUNIT=
# and IOSTAT= -- are translated rather than stubbed, because a stub drops
# those writes silently and leaves the variable at whatever it held. So is a
# WRITE to a unit the translation itself connected to a file, because for a
# subprogram whose only product is that file the stub leaves nothing at all.
# That needs a unit table, and the table needs a file position Fortran would
# recognise: between records after every advancing statement, inside one
# after a non-advancing transfer.
#
# Formatted sequential and stream access. Direct access, unformatted
# sequential records and namelists are refused by the emitter rather than
# approximated here.

_F_UNITS: dict[int, Any] = {}
"""Connected unit number -> its connection. Module state, as Fortran's is."""

_F_PRECONNECTED = (0, 5, 6)
"""stderr, stdin, stdout: connected before the program starts, so INQUIRE
reports them OPENED without anything having opened them."""


class _FConnection:
    """One connected external file, positioned the way Fortran positions one.

    ``record`` is the record the file is positioned *inside* -- what a
    non-advancing READ leaves behind. ``None`` means positioned between
    records, which is where every advancing statement leaves it. ``starts``
    is where each record read so far began, which is what BACKSPACE needs.
    """

    def __init__(self, unit: int, path: Any, handle: Any, form: str, access: str) -> None:
        self.unit = int(unit)
        self.path = path
        self.handle = handle
        self.form = form
        self.access = access
        self.record: Any = None
        self.column = 0
        self.starts: list[int] = []
        self.partial = False
        """Whether a non-advancing WRITE left the file inside a record.

        Fortran has no incomplete record: CLOSE (and the end of the program)
        terminates the one a ``advance='no'`` transfer left open, so a file
        whose last write was non-advancing still ends with a record
        terminator. ``saveppm``'s last pixel is written that way, and a
        translation that dropped the terminator would be one byte short of
        the file the source writes.
        """


def _f_default_form(access: str) -> str:
    """The FORM a connection has when OPEN did not say: what the standard
    says, which is unformatted for direct and stream access and formatted
    otherwise.

    Stream is the one worth spelling out. ``open(newunit=u, file=f,
    access='stream')`` with no FORM= is how a Fortran program reads a file
    byte by byte -- gfortran reports UNFORMATTED for it -- and reading those
    bytes as text records would take a PPM's pixels for a record.
    """
    return "unformatted" if access in ("direct", "stream") else "formatted"


def _f_newunit() -> int:
    """A unit number NEWUNIT= can hand out: negative, the way gfortran's is,
    so a routine scanning 10..999 with INQUIRE never collides with one."""
    n = -10
    while n in _F_UNITS:
        n -= 1
    return n


def _f_open(
    unit: Any = None,
    file: Any = None,
    status: str = "unknown",
    access: str = "sequential",
    form: Any = None,
    position: str = "asis",
    action: str = "readwrite",
    recl: Any = None,
    strict: bool = True,
) -> tuple[Any, Any]:
    """Fortran OPEN. ``unit=None`` is NEWUNIT=. Returns ``(iostat, unit)``.

    ``strict`` is False only where the source wrote IOSTAT=: a statement
    without it aborts the program in Fortran, so this raises there.
    """
    number = _f_newunit() if unit is None else int(unit)
    st, act, acc = str(status).lower(), str(action).lower(), str(access).lower()
    shape = str(form).lower() if form is not None else _f_default_form(acc)
    path = None if file is None else str(file)
    if path is None:
        return _f_io_error(5000, "OPEN without FILE= (STATUS='SCRATCH' is refused)", strict, number)
    exists = os.path.exists(path)
    if st == "old" and not exists:
        missing = f"OPEN(STATUS='OLD') on {path!r}, which does not exist"
        return _f_io_error(2, missing, strict, number)
    if st == "new" and exists:
        return _f_io_error(17, f"OPEN(STATUS='NEW') on {path!r}, which exists", strict, number)
    if act == "read":
        mode = "r"
    elif st in ("new", "replace") or not exists:
        mode = "w+"
    else:
        mode = "r+"
    try:
        # A formatted connection is text, but Fortran's characters are bytes:
        # a program that reads a PPM header with FORM='FORMATTED' and its
        # pixels through a second connection would hit a decode error on the
        # binary tail of the very first buffered read. latin-1 is the codec
        # that maps every byte to one character, and ``newline=""`` leaves the
        # record terminators as they lie, so POS= counts what the file holds.
        handle = (
            open(path, mode + "b")
            if shape == "unformatted"
            else open(path, mode, encoding="latin-1", newline="")
        )
    except OSError as error:
        return _f_io_error(error.errno or 5000, str(error), strict, number)
    if str(position).lower() == "append":
        handle.seek(0, 2)
    _f_close(number, strict=False)
    _F_UNITS[number] = _FConnection(number, path, handle, shape, acc)
    return np.int32(0), np.int32(number)


def _f_io_error(code: int, message: str, strict: bool, unit: Any = -1) -> tuple[Any, Any]:
    if strict:
        raise OSError(f"Fortran I/O error {code}: {message}")
    return np.int32(code), np.int32(unit)


def _f_close(unit: Any, status: Any = None, strict: bool = True) -> Any:
    """Fortran CLOSE. Closing a unit nothing connected is not an error."""
    conn = _F_UNITS.pop(int(unit), None)
    if conn is None:
        return np.int32(0)
    if conn.partial:
        conn.handle.write("\n")
    conn.handle.close()
    if str(status).lower() == "delete" and conn.path is not None:
        try:
            os.remove(conn.path)
        except OSError as error:
            return _f_io_error(error.errno or 5000, str(error), strict)[0]
    return np.int32(0)


def _f_connection(unit: Any, strict: bool) -> Any:
    conn = _F_UNITS.get(int(unit))
    if conn is None and strict:
        raise OSError(f"Fortran I/O error: unit {int(unit)} is not connected")
    return conn


def _f_rewind(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.seek(0)
    conn.record, conn.column, conn.starts = None, 0, []
    return np.int32(0)


def _f_backspace(unit: Any, strict: bool = True) -> Any:
    """Fortran BACKSPACE: position before the record just read."""
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    if conn.starts:
        conn.handle.seek(conn.starts.pop())
    conn.record, conn.column = None, 0
    return np.int32(0)


def _f_endfile(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.truncate()
    conn.record, conn.column = None, 0
    return np.int32(0)


def _f_flush(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.flush()
    return np.int32(0)


def _f_inquire(unit: Any, file: Any, what: str) -> Any:
    """One INQUIRE output specifier's value.

    One call per specifier, because every specifier is a write and the
    emitter renders each as its own assignment.
    """
    key = str(what).lower()
    conn = None
    path = None if file is None else str(file)
    if path is not None:
        conn = next((c for c in _F_UNITS.values() if c.path == path), None)
    elif unit is not None:
        conn = _F_UNITS.get(int(unit))
    connected = conn is not None or (
        path is None and unit is not None and int(unit) in _F_PRECONNECTED
    )
    if key == "opened":
        return bool(connected)
    if key == "exist":
        return bool(os.path.exists(path)) if path is not None else bool(connected)
    if key == "named":
        return bool(conn is not None and conn.path is not None)
    if key == "name":
        return conn.path if conn is not None and conn.path is not None else ""
    if key == "number":
        return np.int32(conn.unit if conn is not None else -1)
    if key == "size":
        target = path if path is not None else (conn.path if conn is not None else None)
        return np.int32(os.path.getsize(target) if target and os.path.exists(target) else -1)
    if key == "pos":
        return np.int32(conn.handle.tell() + 1 if conn is not None else -1)
    if key == "iostat":
        return np.int32(0)
    if key == "iomsg":
        return ""
    if key in (
        "form",
        "access",
        "action",
        "position",
        "sequential",
        "direct",
        "formatted",
        "unformatted",
        "recl",
        "nextrec",
    ):
        return _f_inquire_connection(conn, key)
    raise ValueError(f"_f_inquire: unsupported specifier {what!r}")


def _f_inquire_connection(conn: Any, key: str) -> Any:
    """The specifiers that describe *how* a unit is connected."""
    if key == "recl":
        return np.int32(-1)
    if key == "nextrec":
        return np.int32(0)
    if conn is None:
        return np.int32(-1) if key in ("recl", "nextrec") else "UNDEFINED"
    if key == "form":
        return conn.form.upper()
    if key == "access":
        return conn.access.upper()
    if key == "action":
        return "READWRITE"
    if key == "position":
        return "ASIS"
    if key == "sequential":
        return "YES" if conn.access == "sequential" else "NO"
    if key == "direct":
        return "YES" if conn.access == "direct" else "NO"
    if key == "formatted":
        return "YES" if conn.form == "formatted" else "NO"
    return "YES" if conn.form == "unformatted" else "NO"


def _f_print(fmt: Any, *items: Any) -> None:
    """PRINT: the record it writes to standard output, formatted the way
    gfortran formats one. Kept rather than stubbed because the item list is
    a read, and a stub told the read/write gate nothing was read."""
    print(_f_list_write(*items) if fmt is None else _f_fmt_write(str(fmt), *items))


def _f_write(unit: Any, fmt: Any = None, items: Any = (), advance: Any = "yes") -> Any:
    """Fortran WRITE to an external unit: the records it puts in the file.

    Translated rather than stubbed for a unit the program itself connected,
    because for a routine whose whole purpose is the file it produces --
    ``saveppm`` writes a PPM and returns nothing else -- a stub is not a
    lossy translation but an empty one, and there is nothing left for a
    differential to compare.

    A unit no OPEN in this translation connected is the log destination it
    always was: the preconnected standard output, or a diagnostic the source
    sends to a unit the caller connected. Those records are written where
    ``PRINT``'s go, so the item list is still read, and no file is invented
    for a connection this translation does not hold.

    ``advance='no'`` leaves the file inside the record, which is what the
    next WRITE then continues; every other transfer ends it.
    """
    values = _f_io_values(items)
    conn = _F_UNITS.get(int(unit))
    if conn is None:
        print(_f_list_write(*values) if fmt is None else _f_fmt_write(str(fmt), *values))
        return np.int32(0)
    if conn.form == "unformatted":
        conn.handle.write(_f_unformatted_bytes(values))
        return np.int32(0)
    records = [_f_list_write(*values)] if fmt is None else _f_fmt_records(str(fmt), values)
    text = "\n".join(records)
    nonadvancing = str(advance).strip().lower() == "no"
    if not nonadvancing:
        text += "\n"
    conn.handle.write(text)
    conn.partial = nonadvancing
    return np.int32(0)


def _f_unformatted_bytes(values: list[Any]) -> bytes:
    """One unformatted transfer's item list, as the bytes gfortran writes for
    a stream connection: a character is its own byte, a number its raw
    little-endian image. A LOGICAL is refused for the reason
    ``_f_read_stream`` refuses to read one -- four bytes to gfortran, one to
    NumPy."""
    out = bytearray()
    for value in values:
        if isinstance(value, str):
            out += value.encode("latin-1")
        elif isinstance(value, (bool, np.bool_)):
            raise OSError("Fortran I/O error: unformatted stream WRITE of bool")
        else:
            out += np.asarray(value).tobytes()
    return bytes(out)


_F_READ_DTYPES = {
    "float64": np.float64,
    "float32": np.float32,
    "int32": np.int32,
    "int64": np.int64,
    "bool": np.bool_,
}
"""Item dtype -> what a parsed field becomes. ``str`` is the field itself."""

_F_REPEAT = _re.compile(r"(\d+)\*(.*)")
"""``3*1.0`` in list-directed input: three values, not one."""


def _f_seek(conn: Any, pos: Any) -> None:
    """POS=: put the connection at the ``pos``th byte of the file, counting
    from one, the way Fortran counts a stream position. Whatever record the
    connection was positioned inside is left behind with it."""
    conn.handle.seek(max(int(pos) - 1, 0))
    conn.record, conn.column = None, 0


def _f_read(
    unit: Any,
    fmt: Any = None,
    items: Any = (),
    advance: str = "yes",
    pos: Any = None,
    strict: bool = True,
) -> tuple[Any, ...]:
    """Fortran READ from a connected unit.

    ``items`` is one ``(dtype, count, width)`` per input item: ``count`` is
    None for a scalar and the element count for an array item, ``width`` the
    declared character length. Returns ``(iostat, value, ...)`` in item
    order, so the emitter unpacks the statement's item list straight out of
    it -- which is the point of translating READ at all.
    """
    blanks = tuple(_f_read_blank(spec) for spec in items)
    conn = _F_UNITS.get(int(unit))
    if conn is None:
        if strict:
            raise OSError(f"Fortran I/O error: READ on unit {int(unit)}, which is not connected")
        return (np.int32(5002), *blanks)
    if pos is not None:
        _f_seek(conn, pos)
    if conn.form != "formatted":
        if conn.access != "stream":
            # Refused rather than approximated: an unformatted *record's*
            # layout -- the length markers around it -- is the compiler's, and
            # guessing at it would put wrong numbers in the right variables.
            # An unformatted stream has no records and nothing to guess: the
            # file is the values, laid end to end, which is why it is read
            # below rather than refused with them.
            raise OSError(f"Fortran I/O error: READ from unformatted unit {int(unit)}")
        values, ios = _f_read_stream(conn, items)
        if ios == 0:
            return (np.int32(0), *values)
        if strict:
            raise EOFError(f"Fortran I/O error {ios} reading unit {int(unit)}")
        return (np.int32(ios), *blanks)
    spelled = "*" if fmt is None else str(fmt).strip()
    if spelled == "*":
        values, ios = _f_read_list(conn, items)
    else:
        values, ios = _f_read_formatted(conn, spelled, items, str(advance).lower() == "no")
    if ios != 0:
        if strict:
            raise EOFError(f"Fortran I/O error {ios} reading unit {int(unit)}")
        return (np.int32(ios), *blanks)
    return (np.int32(0), *values)


def _f_read_blank(spec: Any) -> Any:
    """What an item keeps when the READ that would have written it failed."""
    dtype, count, _width = spec
    if count is not None:
        if dtype == "str":
            return np.array([""] * int(count), dtype=object)
        return np.zeros(int(count), dtype=_F_READ_DTYPES.get(dtype, np.float64))
    if dtype == "str":
        return ""
    return _F_READ_DTYPES.get(dtype, np.float64)(0)


def _f_read_stream(conn: Any, items: Any) -> tuple[Any, int]:
    """An unformatted stream READ: the items, taken from the file as bytes.

    No records and no length markers -- ``access='stream'`` with no FORM= is
    the connection a program reads a PPM's pixels through, one ``character``
    per byte -- so each item takes exactly the storage its type occupies.
    A short read is end of file, and leaves the items alone.
    """
    values: list[Any] = []
    for dtype, count, width in items:
        size = int(count) if count is not None else 1
        if dtype == "str":
            each = int(width) if width else 1
            raw = conn.handle.read(size * each)
            if len(raw) < size * each:
                return (), -1  # IOSTAT_END
            text = raw.decode("latin-1")
            taken: Any = [text[at * each : (at + 1) * each] for at in range(size)]
            if count is None:
                values.append(taken[0])
                continue
            values.append(np.array(taken, dtype=object))
            continue
        if dtype not in _F_READ_DTYPES or dtype == "bool":
            # A LOGICAL is four bytes to gfortran and one to NumPy; reading it
            # here would put the wrong bytes in the right variable.
            raise OSError(f"Fortran I/O error: unformatted stream READ of {dtype}")
        element = np.dtype(_F_READ_DTYPES[dtype])
        raw = conn.handle.read(size * element.itemsize)
        if len(raw) < size * element.itemsize:
            return (), -1
        parsed = np.frombuffer(raw, dtype=element)
        values.append(element.type(parsed[0]) if count is None else parsed.copy())
    return tuple(values), 0


def _f_next_record(conn: Any) -> Any:
    """The next record, or None at end of file."""
    start = conn.handle.tell()
    line = conn.handle.readline()
    if line == "":
        return None
    conn.starts.append(start)
    return line.rstrip("\n").rstrip("\r")


def _f_list_tokens(text: str) -> list[str]:
    """One record's list-directed values. Blanks and commas separate them,
    quotes group them, ``r*v`` repeats one."""
    tokens: list[str] = []
    current, quote = "", ""
    for ch in text:
        if quote:
            if ch == quote:
                tokens.append(current)
                current, quote = "", ""
            else:
                current += ch
        elif ch in "'\"":
            quote = ch
        elif ch in " \t,":
            if current:
                tokens.append(current)
                current = ""
        else:
            current += ch
    if current:
        tokens.append(current)
    expanded: list[str] = []
    for token in tokens:
        repeat = _F_REPEAT.fullmatch(token)
        if repeat and repeat.group(2):
            expanded.extend([repeat.group(2)] * int(repeat.group(1)))
        else:
            expanded.append(token)
    return expanded


def _f_read_list(conn: Any, items: Any) -> tuple[Any, int]:
    """A list-directed READ: values, across as many records as it takes."""
    needed = sum(1 if count is None else int(count) for _d, count, _w in items)
    tokens: list[str] = []
    while len(tokens) < needed:
        if conn.record is None:
            record = _f_next_record(conn)
            if record is None:
                return (), -1  # IOSTAT_END
            conn.record, conn.column = record, 0
        tokens.extend(_f_list_tokens(conn.record[conn.column :]))
        conn.column = len(conn.record)
        if len(tokens) < needed:
            conn.record = None  # the item list is not satisfied: read on
    conn.record, conn.column = None, 0  # a list-directed READ advances
    return _f_group(items, tokens[:needed]), 0


def _f_read_formatted(conn: Any, fmt: str, items: Any, nonadvancing: bool) -> tuple[Any, int]:
    """A formatted READ, over the edit descriptors ``_f_fmt_write`` writes."""
    body = fmt.strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1]
    slots = [
        (dtype, width)
        for dtype, count, width in items
        for _ in range(1 if count is None else int(count))
    ]
    if conn.record is None:
        record = _f_next_record(conn)
        if record is None:
            return (), -1
        conn.record, conn.column = record, 0
    values: list[Any] = []
    pos = 0
    while len(values) < len(slots):
        if pos >= len(body):
            # The format is exhausted before the item list: Fortran starts it
            # again on the next record.
            record = _f_next_record(conn)
            if record is None:
                return (), -1
            conn.record, conn.column, pos = record, 0, 0
            if not body:
                raise ValueError(f"_f_read: format {fmt!r} has no edit descriptor")
        match = _FMT_TOKEN.match(body, pos)
        if not match or match.end() == pos:
            raise ValueError(f"_f_read: cannot parse {fmt!r}")
        pos = match.end()
        repeat = int(match.group("rep")) if match.group("rep") else 1
        edit = match.group("ed")
        upper = edit.upper()
        for _ in range(repeat):
            if upper.startswith(("'", '"')):
                conn.column += len(edit) - 2
            elif upper.endswith("X"):
                conn.column += int(upper[:-1]) if upper[:-1] else 1
            elif upper == "/":
                record = _f_next_record(conn)
                if record is None:
                    return (), -1
                conn.record, conn.column = record, 0
            elif len(values) < len(slots):
                if nonadvancing and conn.column >= len(conn.record):
                    # End of record: the file is positioned after it, and the
                    # loop that reads a record character by character stops
                    # here rather than running into the next one.
                    conn.record, conn.column = None, 0
                    return (), -2  # IOSTAT_EOR
                values.append(_f_take_field(conn, upper, slots[len(values)][1]))
    if not nonadvancing:
        conn.record, conn.column = None, 0
    return _f_group(items, values), 0


def _f_take_field(conn: Any, upper: str, width: Any) -> str:
    """The characters one data edit descriptor consumes, blank-padded (the
    default PAD='YES') when the record ends inside the field."""
    if upper[0] == "A":
        rest = len(conn.record) - conn.column
        size = int(upper[1:]) if len(upper) > 1 else (int(width) if width else rest)
    else:
        spec = upper[2:] if upper.startswith(("ES", "EN")) else upper[1:]
        size = int(spec.split(".")[0].split("E")[0])
    field = str(conn.record[conn.column : conn.column + size])
    conn.column += size
    return field.ljust(size)


def _f_read_value(field: str, dtype: Any) -> Any:
    """One field, as the value its item's declared type gives it."""
    text = field.strip()
    if dtype == "str":
        return field
    if dtype == "bool":
        return np.bool_(text[:1].upper() == "T" or text[:2].upper() == ".T")
    if not text:
        return _F_READ_DTYPES.get(dtype, np.float64)(0)
    if dtype in ("int32", "int64"):
        return _F_READ_DTYPES[dtype](int(float(text.replace("d", "e").replace("D", "e"))))
    return _F_READ_DTYPES.get(dtype, np.float64)(float(text.replace("d", "e").replace("D", "e")))


def _f_group(items: Any, fields: Any) -> tuple[Any, ...]:
    """The fields read, grouped back onto the items that asked for them."""
    grouped: list[Any] = []
    at = 0
    for dtype, count, _width in items:
        if count is None:
            grouped.append(_f_read_value(fields[at], dtype))
            at += 1
        else:
            size = int(count)
            taken = [_f_read_value(f, dtype) for f in fields[at : at + size]]
            at += size
            grouped.append(
                np.array(taken, dtype=object if dtype == "str" else _F_READ_DTYPES[dtype])
            )
    return tuple(grouped)

def _make_paramssharetype():
    """factory for type(paramssharetype) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.q10_mr = 0.0
    o.q10_hr = 0.0
    o.minpsi = 0.0
    o.cwd_fcel = 0.0
    o.cwd_flig = 0.0
    o.froz_q10 = 0.0
    o.decomp_depth_efolding = 0.0
    o.mino2lim = 0.0
    o.organic_max = 0.0
    return o

def _make_atm2lnd_type():
    """factory for type(atm2lnd_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.forc_u_grc = None
    o.forc_v_grc = None
    o.forc_wind_grc = None
    o.forc_hgt_grc = None
    o.forc_hgt_u_grc = None
    o.forc_hgt_t_grc = None
    o.forc_hgt_q_grc = None
    o.forc_vp_grc = None
    o.forc_rh_grc = None
    o.forc_pco2_grc = None
    o.forc_solad_grc = None
    o.forc_solai_grc = None
    o.forc_solar_grc = None
    o.forc_ndep_grc = None
    o.forc_pdep_grc = None
    o.forc_pc13o2_grc = None
    o.forc_po2_grc = None
    o.forc_aer_grc = None
    o.forc_pch4_grc = None
    o.forc_ndep_mgrz_grc = None
    o.forc_ndep_past_grc = None
    o.forc_ndep_urea_grc = None
    o.forc_ndep_nitr_grc = None
    o.forc_soilph_grc = None
    o.forc_t_not_downscaled_grc = None
    o.forc_th_not_downscaled_grc = None
    o.forc_q_not_downscaled_grc = None
    o.forc_pbot_not_downscaled_grc = None
    o.forc_rho_not_downscaled_grc = None
    o.forc_rain_not_downscaled_grc = None
    o.forc_snow_not_downscaled_grc = None
    o.forc_lwrad_not_downscaled_grc = None
    o.forc_t_downscaled_col = None
    o.forc_th_downscaled_col = None
    o.forc_q_downscaled_col = None
    o.forc_pbot_downscaled_col = None
    o.forc_rho_downscaled_col = None
    o.forc_rain_downscaled_col = None
    o.forc_snow_downscaled_col = None
    o.forc_lwrad_downscaled_col = None
    o.forc_flood_grc = None
    o.volr_grc = None
    o.volrmch_grc = None
    o.supply_grc = None
    o.deficit_grc = None
    o.h2orof_grc = None
    o.frac_h2orof_grc = None
    o.af_precip_grc = None
    o.af_uwind_grc = None
    o.af_vwind_grc = None
    o.af_tbot_grc = None
    o.af_pbot_grc = None
    o.af_shum_grc = None
    o.af_swdn_grc = None
    o.af_lwdn_grc = None
    o.bc_precip_grc = None
    o.fsd24_patch = None
    o.fsd240_patch = None
    o.fsi24_patch = None
    o.fsi240_patch = None
    o.prec365_patch = None
    o.prec60_patch = None
    o.prec10_patch = None
    o.prec24_patch = None
    o.rh24_patch = None
    o.wind24_patch = None
    o.t_mo_patch = None
    o.t_mo_min_patch = None
    o.forc_uovern = None
    o.sza = None
    o.saa = None
    o.cosinc = None
    o.f_short_dir = None
    o.f_short_dif = None
    o.f_short_refl = None
    o.f_long_dif = None
    o.f_long_refl = None
    o.forc_solad_pp_grc = None
    o.forc_solai_pp_grc = None
    o.forc_solar_pp_grc = None
    o.forc_lwrad_not_downscaled_pp_grc = None
    return o

def _make_canopystate_type():
    """factory for type(canopystate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.frac_veg_nosno_patch = None
    o.frac_veg_nosno_alb_patch = None
    o.tlai_patch = None
    o.tsai_patch = None
    o.tlai_hist_patch = None
    o.tsai_hist_patch = None
    o.htop_hist_patch = None
    o.elai_patch = None
    o.esai_patch = None
    o.elai240_patch = None
    o.laisun_patch = None
    o.laisha_patch = None
    o.laisun_z_patch = None
    o.laisha_z_patch = None
    o.mlaidiff_patch = None
    o.annlai_patch = None
    o.htop_patch = None
    o.hbot_patch = None
    o.displa_patch = None
    o.fsun_patch = None
    o.fsun24_patch = None
    o.fsun240_patch = None
    o.alt_col = None
    o.alt_indx_col = None
    o.altmax_col = None
    o.altmax_lastyear_col = None
    o.altmax_indx_col = None
    o.altmax_lastyear_indx_col = None
    o.altmax_1989_col = None
    o.altmax_ever_col = None
    o.altmax_1989_indx_col = None
    o.altmax_ever_indx_col = None
    o.dewmx_patch = None
    o.dleaf_patch = None
    o.lbl_rsc_h2o_patch = None
    o.vegwp_patch = None
    return o

def _make_energyflux_type():
    """factory for type(energyflux_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_h2osfc_to_snow_col = None
    o.eflx_sh_grnd_patch = None
    o.eflx_sh_veg_patch = None
    o.eflx_sh_snow_patch = None
    o.eflx_sh_soil_patch = None
    o.eflx_sh_h2osfc_patch = None
    o.eflx_sh_tot_patch = None
    o.eflx_sh_tot_u_patch = None
    o.eflx_sh_tot_r_patch = None
    o.eflx_lh_tot_patch = None
    o.eflx_lh_tot_u_patch = None
    o.eflx_lh_tot_r_patch = None
    o.eflx_lh_vegt_patch = None
    o.eflx_lh_vege_patch = None
    o.eflx_lh_grnd_patch = None
    o.eflx_soil_grnd_patch = None
    o.eflx_soil_grnd_u_patch = None
    o.eflx_soil_grnd_r_patch = None
    o.eflx_lwrad_net_patch = None
    o.eflx_lwrad_net_r_patch = None
    o.eflx_lwrad_net_u_patch = None
    o.eflx_lwrad_out_patch = None
    o.eflx_lwrad_out_r_patch = None
    o.eflx_lwrad_out_u_patch = None
    o.eflx_snomelt_col = None
    o.eflx_snomelt_r_col = None
    o.eflx_snomelt_u_col = None
    o.eflx_gnet_patch = None
    o.eflx_grnd_lake_patch = None
    o.eflx_dynbal_grc = None
    o.eflx_bot_col = None
    o.eflx_fgr12_col = None
    o.eflx_fgr_col = None
    o.eflx_building_heat_col = None
    o.eflx_urban_ac_col = None
    o.eflx_urban_heat_col = None
    o.eflx_anthro_patch = None
    o.eflx_traffic_patch = None
    o.eflx_wasteheat_patch = None
    o.eflx_heat_from_ac_patch = None
    o.eflx_traffic_lun = None
    o.eflx_wasteheat_lun = None
    o.eflx_heat_from_ac_lun = None
    o.eflx_hs_h2osfc_col = None
    o.eflx_hs_top_snow_col = None
    o.eflx_hs_soil_col = None
    o.eflx_sabg_lyr_col = None
    o.dgnetdt_patch = None
    o.netrad_patch = None
    o.cgrnd_patch = None
    o.cgrndl_patch = None
    o.cgrnds_patch = None
    o.eflx_dhsdt_col = None
    o.dlrad_patch = None
    o.ulrad_patch = None
    o.taux_patch = None
    o.tauy_patch = None
    o.canopy_cond_patch = None
    o.btran_patch = None
    o.btran_min_patch = None
    o.btran_min_inst_patch = None
    o.bsun_patch = None
    o.bsha_patch = None
    o.btran2_patch = None
    o.rresis_patch = None
    o.htvp_col = None
    o.eflx_soil_grnd_col = None
    o.eflx_rnet_soil_col = None
    o.eflx_fgr0_soil_col = None
    o.eflx_fgr0_snow_col = None
    o.eflx_fgr0_h2osfc_col = None
    o.errsoi_patch = None
    o.errsoi_col = None
    o.errseb_patch = None
    o.errseb_col = None
    o.errsol_patch = None
    o.errsol_col = None
    o.errlon_patch = None
    o.errlon_col = None
    o.eflx_dynbal_dribbler = None
    return o

def _make_lakestate_type():
    """factory for type(lakestate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.lakefetch_col = None
    o.etal_col = None
    o.lake_raw_col = None
    o.ks_col = None
    o.ws_col = None
    o.ust_lake_col = None
    o.betaprime_col = None
    o.savedtke1_col = None
    o.lake_icefrac_col = None
    o.lake_icethick_col = None
    o.lakeresist_col = None
    o.ram1_lake_patch = None
    return o

def _make_lnd2atm_type():
    """factory for type(lnd2atm_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_rad_grc = None
    o.t_ref2m_grc = None
    o.q_ref2m_grc = None
    o.u_ref10m_grc = None
    o.u_ref10m_with_gusts_grc = None
    o.h2osno_grc = None
    o.h2osoi_vol_grc = None
    o.albd_grc = None
    o.albi_grc = None
    o.apparent_albd_grc = None
    o.apparent_albi_grc = None
    o.taux_grc = None
    o.tauy_grc = None
    o.eflx_lh_tot_grc = None
    o.eflx_sh_tot_grc = None
    o.eflx_lwrad_out_grc = None
    o.qflx_evap_tot_grc = None
    o.fsa_grc = None
    o.fsr_vis_d_grc = None
    o.fsr_vis_i_grc = None
    o.fsr_nir_d_grc = None
    o.fsr_nir_i_grc = None
    o.nee_grc = None
    o.nem_grc = None
    o.ram1_grc = None
    o.fv_grc = None
    o.flxdst_grc = None
    o.ddvel_grc = None
    o.flxvoc_grc = None
    o.flux_ch4_grc = None
    o.flux_nh3_grc = None
    o.qflx_rofliq_grc = None
    o.qflx_rofliq_qsur_grc = None
    o.coszen_str = None
    o.qflx_rofliq_qsurp_grc = None
    o.qflx_rofliq_qsub_grc = None
    o.qflx_rofliq_qsubp_grc = None
    o.qflx_rofliq_qgwl_grc = None
    o.qflx_irr_demand_grc = None
    o.qflx_rofice_grc = None
    o.qflx_rofliq_qsur_doc_grc = None
    o.qflx_rofliq_qsur_dic_grc = None
    o.qflx_rofliq_qsub_doc_grc = None
    o.qflx_rofliq_qsub_dic_grc = None
    o.t_grnd_grc = None
    o.zwt_grc = None
    o.t_soisno_grc = None
    o.tqsur_grc = None
    o.tqsub_grc = None
    o.wslake_grc = None
    o.qflx_rofmud_grc = None
    o.qflx_h2orof_drain_grc = None
    return o

def _make_soilhydrology_type():
    """factory for type(soilhydrology_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.h2osfcflag = 0
    o.origflag = 0
    o.frost_table_col = None
    o.zwt_col = None
    o.zwts_col = None
    o.zwt_perched_col = None
    o.wa_col = None
    o.beg_wa_grc = None
    o.end_wa_grc = None
    o.qflx_bot_col = None
    o.qcharge_col = None
    o.fracice_col = None
    o.icefrac_col = None
    o.fcov_col = None
    o.fsat_col = None
    o.h2osfc_thresh_col = None
    o.hkdepth_col = None
    o.b_infil_col = None
    o.ds_col = None
    o.dsmax_col = None
    o.wsvic_col = None
    o.porosity_col = None
    o.vic_elm_fract_col = None
    o.depth_col = None
    o.c_param_col = None
    o.expt_col = None
    o.ksat_col = None
    o.phi_s_col = None
    o.moist_col = None
    o.moist_vol_col = None
    o.max_moist_col = None
    o.max_infil_col = None
    o.i_0_col = None
    o.ice_col = None
    o.fover = None
    o.pc = None
    o.ar_col = None
    return o

def _make_soilstate_type():
    """factory for type(soilstate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.sandfrac_patch = None
    o.clayfrac_patch = None
    o.grvlfrac_patch = None
    o.mss_frc_cly_vld_col = None
    o.cellorg_col = None
    o.cellsand_col = None
    o.cellclay_col = None
    o.cellgrvl_col = None
    o.bd_col = None
    o.hksat_col = None
    o.hksat_min_col = None
    o.hk_l_col = None
    o.smp_l_col = None
    o.smpmin_col = None
    o.bsw_col = None
    o.watsat_col = None
    o.watdry_col = None
    o.watopt_col = None
    o.watfc_col = None
    o.watmin_col = None
    o.sucsat_col = None
    o.sucmin_col = None
    o.soilbeta_col = None
    o.soilalpha_col = None
    o.soilalpha_u_col = None
    o.soilpsi_col = None
    o.wtfact_col = None
    o.porosity_col = None
    o.eff_porosity_col = None
    o.gwc_thr_col = None
    o.thk_col = None
    o.tkmg_col = None
    o.tkdry_col = None
    o.tksatu_col = None
    o.csol_col = None
    o.rootr_patch = None
    o.rootr_col = None
    o.rootfr_col = None
    o.rootfr_patch = None
    o.rootr_road_perv_col = None
    o.rootfr_road_perv_col = None
    o.root_depth_patch = None
    o.k_soil_root_patch = None
    o.root_conductance_patch = None
    o.soil_conductance_patch = None
    o.tillage_col = None
    o.litho_col = None
    return o

def _make_gridcell_physical_properties_type():
    """factory for type(gridcell_physical_properties_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gindex = None
    o.area = None
    o.lat = None
    o.lon = None
    o.latdeg = None
    o.londeg = None
    o.topi = None
    o.topf = None
    o.ntopounits = None
    o.lndi = None
    o.lndf = None
    o.nlandunits = None
    o.coli = None
    o.colf = None
    o.ncolumns = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.stdev_elev = None
    o.sky_view = None
    o.terrain_config = None
    o.sinsl_cosas = None
    o.sinsl_sinas = None
    o.slope_deg = None
    o.aspect_deg = None
    o.horizon_angle_deg = None
    o.sky_view_factor = None
    o.terrain_config_factor = None
    o.max_dayl = None
    o.dayl = None
    o.prev_dayl = None
    o.elevation = None
    o.froudenum = None
    o.maxelevation = None
    o.landunit_indices = None
    return o

def _make_topounit_atmospheric_state():
    """factory for type(topounit_atmospheric_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.tbot = None
    o.thbot = None
    o.pbot = None
    o.rhobot = None
    o.qbot = None
    o.rhbot = None
    o.ubot = None
    o.vbot = None
    o.wsresp = None
    o.tau_est = None
    o.ugust = None
    o.windbot = None
    o.zbot = None
    o.po2bot = None
    o.pco2bot = None
    o.pc13o2bot = None
    o.pch4bot = None
    o.rh24h = None
    o.wind24h = None
    return o

def _make_topounit_atmospheric_flux():
    """factory for type(topounit_atmospheric_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.rain = None
    o.snow = None
    o.solad = None
    o.solai = None
    o.solar = None
    o.lwrad = None
    o.solad_pp = None
    o.solai_pp = None
    o.solar_pp = None
    o.lwrad_pp = None
    o.prec24h = None
    o.prec10d = None
    o.prec60d = None
    o.fsd24h = None
    o.fsd240h = None
    o.fsi24h = None
    o.fsi240h = None
    return o

def _make_topounit_energy_state():
    """factory for type(topounit_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_rad = None
    o.eflx_lwrad_out_topo = None
    o.t_grnd = None
    return o

def _make_topounit_water_state():
    """factory for type(topounit_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.from_uphill = None
    return o

def _make_landunit_physical_properties():
    """factory for type(landunit_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.topounit = None
    o.wttopounit = None
    o.coli = None
    o.colf = None
    o.ncolumns = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.itype = None
    o.ifspecial = None
    o.lakpoi = None
    o.urbpoi = None
    o.glcmecpoi = None
    o.active = None
    o.ispolygon = None
    o.polygontype = None
    o.canyon_hwr = None
    o.wtroad_perv = None
    o.wtlunit_roof = None
    o.ht_roof = None
    o.z_0_town = None
    o.z_d_town = None
    return o

def _make_column_physical_properties():
    """factory for type(column_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.topounit = None
    o.wttopounit = None
    o.landunit = None
    o.wtlunit = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.itype = None
    o.active = None
    o.glc_topo = None
    o.micro_sigma = None
    o.n_melt = None
    o.topo_slope = None
    o.topo_std = None
    o.hslp_p10 = None
    o.nlevbed = None
    o.zibed = None
    o.meangradz = None
    o.snl = None
    o.dz = None
    o.z = None
    o.zi = None
    o.zii = None
    o.dz_lake = None
    o.z_lake = None
    o.lakedepth = None
    o.hydrologically_active = None
    o.is_fates = None
    o.is_soil = None
    o.is_crop = None
    o.is_lake = None
    return o

def _make_column_energy_state():
    """factory for type(column_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_soisno = None
    o.t_ssbef = None
    o.t_h2osfc = None
    o.t_h2osfc_bef = None
    o.t_soi10cm = None
    o.t_soi17cm = None
    o.t_grnd = None
    o.t_lake = None
    o.t_grnd_r = None
    o.t_grnd_u = None
    o.snot_top = None
    o.dtdz_top = None
    o.thv = None
    o.hc_soi = None
    o.hc_soisno = None
    o.emg = None
    o.fact = None
    o.c_h2osfc = None
    o.t_nearsurf = None
    return o

def _make_column_water_state():
    """factory for type(column_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.h2osoi_liq = None
    o.h2osoi_ice = None
    o.h2osoi_vol = None
    o.h2osfc = None
    o.h2ocan = None
    o.total_plant_stored_h2o = None
    o.wslake_col = None
    o.h2osoi_liqvol = None
    o.h2osoi_icevol = None
    o.h2osoi_liq_old = None
    o.h2osoi_ice_old = None
    o.bw = None
    o.smp_l = None
    o.soilp = None
    o.swe_old = None
    o.snw_rds = None
    o.air_vol = None
    o.qg_snow = None
    o.qg_soil = None
    o.qg_h2osfc = None
    o.qg = None
    o.dqgdt = None
    o.h2osoi_liqice_10cm = None
    o.h2osno = None
    o.h2osno_old = None
    o.h2osno_top = None
    o.sno_liq_top = None
    o.snowice = None
    o.snowliq = None
    o.int_snow = None
    o.snow_depth = None
    o.snowdp = None
    o.snow_persistence = None
    o.snw_rds_top = None
    o.do_capsnow = None
    o.h2osoi_tend_tsl_col = None
    o.frac_sno = None
    o.frac_sno_eff = None
    o.frac_iceold = None
    o.frac_h2osfc = None
    o.frac_h2osfc_act = None
    o.wf = None
    o.wf2 = None
    o.finundated = None
    o.begwb = None
    o.endwb = None
    o.errh2o = None
    o.errh2osno = None
    o.h2osoi_liq_depth_intg = None
    o.h2osoi_ice_depth_intg = None
    o.vsfm_fliq_col_1d = None
    o.vsfm_sat_col_1d = None
    o.vsfm_mass_col_1d = None
    o.vsfm_smpl_col_1d = None
    o.vsfm_soilp_col_1d = None
    o.h2orof = None
    o.frac_h2orof = None
    o.frac_h2oocn = None
    o.iwp_microrel = None
    o.iwp_exclvol = None
    o.iwp_ddep = None
    o.iwp_subsidence = None
    o.excess_ice = None
    o.frac_melted = None
    return o

def _make_column_carbon_state():
    """factory for type(column_carbon_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.species = 0
    o.rootc = None
    o.totvegc = None
    o.leafc = None
    o.deadstemc = None
    o.fuelc = None
    o.fuelc_crop = None
    o.decomp_cpools_vr = None
    o.ctrunc_vr = None
    o.frootc = None
    o.seedc = None
    o.prod1c = None
    o.prod10c = None
    o.prod100c = None
    o.totprodc = None
    o.dyn_cbal_adjustments = None
    o.totpftc = None
    o.decomp_cpools_1m = None
    o.decomp_cpools = None
    o.cwdc = None
    o.ctrunc = None
    o.totlitc = None
    o.totsomc = None
    o.som1c = None
    o.som2c = None
    o.som3c = None
    o.totlitc_1m = None
    o.totsomc_1m = None
    o.totecosysc = None
    o.totcolc = None
    o.totabgc = None
    o.totblgc = None
    o.totvegc_abg = None
    o.begcb = None
    o.endcb = None
    o.errcb = None
    o.totpftc_beg = None
    o.cwdc_beg = None
    o.totlitc_beg = None
    o.totsomc_beg = None
    o.totpftc_end = None
    o.cwdc_end = None
    o.totlitc_end = None
    o.totsomc_end = None
    o.decomp_som2c_vr = None
    o.cropseedc_deficit = None
    return o

def _make_column_nitrogen_state():
    """factory for type(column_nitrogen_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_npools_vr = None
    o.decomp_npools = None
    o.decomp_npools_1m = None
    o.ntrunc_vr = None
    o.sminn_vr = None
    o.smin_no3_vr = None
    o.smin_nh4_vr = None
    o.smin_nh4sorb_vr = None
    o.smin_no3 = None
    o.smin_nh4 = None
    o.smin_nh4sorb = None
    o.sminn = None
    o.ntrunc = None
    o.cwdn = None
    o.totlitn = None
    o.totsomn = None
    o.som1n = None
    o.som2n = None
    o.som3n = None
    o.totlitn_1m = None
    o.totsomn_1m = None
    o.totecosysn = None
    o.totcoln = None
    o.totabgn = None
    o.totblgn = None
    o.totvegn = None
    o.totpftn = None
    o.plant_n_buffer = None
    o.plant_nbuffer = None
    o.seedn = None
    o.cropseedn_deficit = None
    o.prod1n = None
    o.prod10n = None
    o.prod100n = None
    o.totprodn = None
    o.dyn_nbal_adjustments = None
    o.tan_g1 = None
    o.tan_g2 = None
    o.tan_g3 = None
    o.tan_s0 = None
    o.tan_s1 = None
    o.tan_s2 = None
    o.tan_s3 = None
    o.tan_f1 = None
    o.tan_f2 = None
    o.tan_f3 = None
    o.tan_f4 = None
    o.fert_u1 = None
    o.fert_u2 = None
    o.manure_u_grz = None
    o.manure_a_grz = None
    o.manure_r_grz = None
    o.manure_u_app = None
    o.manure_a_app = None
    o.manure_r_app = None
    o.manure_n_stored = None
    o.manure_tan_stored = None
    o.fan_grz_fract = None
    o.fan_totn = None
    o.totpftn_beg = None
    o.totpftn_end = None
    o.cwdn_beg = None
    o.cwdn_end = None
    o.totlitn_beg = None
    o.totlitn_end = None
    o.totsomn_beg = None
    o.totsomn_end = None
    o.sminn_beg = None
    o.sminn_end = None
    o.smin_no3_beg = None
    o.smin_no3_end = None
    o.smin_nh4_beg = None
    o.smin_nh4_end = None
    o.totprodn_beg = None
    o.totprodn_end = None
    o.seedn_beg = None
    o.seedn_end = None
    o.ntrunc_beg = None
    o.ntrunc_end = None
    o.begnb = None
    o.endnb = None
    o.errnb = None
    return o

def _make_column_phosphorus_state():
    """factory for type(column_phosphorus_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_ppools_vr = None
    o.solutionp_vr = None
    o.labilep_vr = None
    o.secondp_vr = None
    o.occlp_vr = None
    o.primp_vr = None
    o.sminp_vr = None
    o.ptrunc_vr = None
    o.seedp = None
    o.prod1p = None
    o.prod10p = None
    o.prod100p = None
    o.totprodp = None
    o.dyn_pbal_adjustments = None
    o.decomp_ppools = None
    o.decomp_ppools_1m = None
    o.sminp = None
    o.solutionp = None
    o.labilep = None
    o.secondp = None
    o.occlp = None
    o.primp = None
    o.ptrunc = None
    o.cwdp = None
    o.totlitp = None
    o.totsomp = None
    o.totlitp_1m = None
    o.totsomp_1m = None
    o.totecosysp = None
    o.totcolp = None
    o.totvegp = None
    o.totpftp = None
    o.begpb = None
    o.endpb = None
    o.errpb = None
    o.solutionp_vr_cur = None
    o.solutionp_vr_prev = None
    o.labilep_vr_cur = None
    o.labilep_vr_prev = None
    o.secondp_vr_cur = None
    o.secondp_vr_prev = None
    o.occlp_vr_cur = None
    o.occlp_vr_prev = None
    o.primp_vr_cur = None
    o.primp_vr_prev = None
    o.totpftp_beg = None
    o.solutionp_beg = None
    o.labilep_beg = None
    o.secondp_beg = None
    o.totlitp_beg = None
    o.cwdp_beg = None
    o.totsomp_beg = None
    o.totlitp_end = None
    o.totpftp_end = None
    o.solutionp_end = None
    o.labilep_end = None
    o.secondp_end = None
    o.cwdp_end = None
    o.totsomp_end = None
    o.cropseedp_deficit = None
    o.som1p = None
    o.som2p = None
    o.som3p = None
    return o

def _make_column_energy_flux():
    """factory for type(column_energy_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_h2osfc_to_snow = None
    o.eflx_snomelt = None
    o.eflx_snomelt_r = None
    o.eflx_snomelt_u = None
    o.eflx_bot = None
    o.eflx_fgr12 = None
    o.eflx_fgr = None
    o.eflx_building_heat = None
    o.eflx_urban_ac = None
    o.eflx_urban_heat = None
    o.eflx_hs_h2osfc = None
    o.eflx_hs_top_snow = None
    o.eflx_hs_soil = None
    o.eflx_sabg_lyr = None
    o.eflx_dhsdt = None
    o.htvp = None
    o.xmf = None
    o.xmf_h2osfc = None
    o.imelt = None
    o.eflx_soil_grnd = None
    o.eflx_rnet_soil = None
    o.eflx_fgr0_soil = None
    o.eflx_fgr0_snow = None
    o.eflx_fgr0_h2osfc = None
    o.errsoi = None
    o.errseb = None
    o.errsol = None
    o.errlon = None
    return o

def _make_column_water_flux():
    """factory for type(column_water_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd = None
    o.qflx_rain_grnd = None
    o.qflx_snow_grnd = None
    o.qflx_sub_snow = None
    o.qflx_sub_snow_vol = None
    o.qflx_evap_soi = None
    o.qflx_evap_veg = None
    o.qflx_evap_can = None
    o.qflx_evap_tot = None
    o.qflx_evap_grnd = None
    o.qflx_snwcp_liq = None
    o.qflx_snwcp_ice = None
    o.qflx_ice_runoff_xs = None
    o.qflx_tran_veg = None
    o.qflx_dew_snow = None
    o.qflx_dew_grnd = None
    o.qflx_prec_intr = None
    o.qflx_dirct_rain = None
    o.qflx_leafdrip = None
    o.qflx_ev_snow = None
    o.qflx_ev_soil = None
    o.qflx_ev_h2osfc = None
    o.qflx_gross_evap_soil = None
    o.qflx_gross_infl_soil = None
    o.qflx_adv = None
    o.qflx_rootsoi = None
    o.dwb = None
    o.qflx_infl = None
    o.qflx_surf = None
    o.qflx_drain = None
    o.qflx_totdrain = None
    o.qflx_top_soil = None
    o.qflx_h2osfc_to_ice = None
    o.qflx_h2osfc_surf = None
    o.qflx_snow_h2osfc = None
    o.qflx_drain_perched = None
    o.qflx_deficit = None
    o.qflx_floodc = None
    o.qflx_sl_top_soil = None
    o.qflx_snomelt = None
    o.qflx_snow_melt = None
    o.qflx_snomelt_lyr = None
    o.qflx_qrgwl = None
    o.qflx_runoff = None
    o.qflx_runoff_r = None
    o.qflx_runoff_u = None
    o.qflx_rsub_sat = None
    o.qflx_snofrz_lyr = None
    o.qflx_snofrz = None
    o.qflx_glcice = None
    o.qflx_glcice_frz = None
    o.qflx_glcice_melt = None
    o.qflx_glcice_diag = None
    o.qflx_glcice_frz_diag = None
    o.qflx_glcice_melt_diag = None
    o.qflx_drain_vr = None
    o.qflx_h2osfc2topsoi = None
    o.qflx_snow2topsoi = None
    o.qflx_lateral = None
    o.qflx_lnd2ocn = None
    o.snow_sources = None
    o.snow_sinks = None
    o.qflx_surf_irrig = None
    o.qflx_grnd_irrig = None
    o.qflx_irrig = None
    o.qflx_irr_demand = None
    o.qflx_over_supply = None
    o.qflx_h2orof_drain = None
    o.qflx_h2oocn_drain = None
    o.qflx_from_uphill = None
    o.qflx_to_downhill = None
    o.mflx_infl_1d = None
    o.mflx_dew_1d = None
    o.mflx_et_1d = None
    o.mflx_drain_1d = None
    o.mflx_drain_perched_1d = None
    o.mflx_snowlyr_1d = None
    o.mflx_sub_snow_1d = None
    o.mflx_neg_snow_1d = None
    o.mflx_snowlyr = None
    o.mflx_infl = None
    o.mflx_dew = None
    o.mflx_snowlyr_disp = None
    o.mflx_sub_snow = None
    o.mflx_et = None
    o.mflx_drain = None
    o.mflx_recharge = None
    return o

def _make_column_carbon_flux():
    """factory for type(column_carbon_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_cpools_sourcesink = None
    o.decomp_cascade_hr_vr = None
    o.decomp_cascade_ctransfer_vr = None
    o.decomp_k = None
    o.decomp_cpools_transport_tendency = None
    o.decomp_cascade_hr = None
    o.decomp_cascade_ctransfer = None
    o.hr_vr = None
    o.o_scalar = None
    o.w_scalar = None
    o.t_scalar = None
    o.decomp_cpools_leached = None
    o.phr_vr = None
    o.fphr = None
    o.som_c_leached = None
    o.som_c_runoff = None
    o.phenology_c_to_litr_met_c = None
    o.phenology_c_to_litr_cel_c = None
    o.phenology_c_to_litr_lig_c = None
    o.gap_mortality_c_to_litr_met_c = None
    o.gap_mortality_c_to_litr_cel_c = None
    o.gap_mortality_c_to_litr_lig_c = None
    o.gap_mortality_c_to_cwdc = None
    o.m_decomp_cpools_to_fire_vr = None
    o.m_decomp_cpools_to_fire = None
    o.m_c_to_litr_met_fire = None
    o.m_c_to_litr_cel_fire = None
    o.m_c_to_litr_lig_fire = None
    o.fire_mortality_c_to_cwdc = None
    o.somc_fire = None
    o.somc_erode = None
    o.somc_deposit = None
    o.somc_yield = None
    o.decomp_cpools_erode = None
    o.decomp_cpools_deposit = None
    o.decomp_cpools_yield = None
    o.decomp_cpools_yield_vr = None
    o.harvest_c_to_litr_met_c = None
    o.harvest_c_to_litr_cel_c = None
    o.harvest_c_to_litr_lig_c = None
    o.harvest_c_to_cwdc = None
    o.hrv_deadstemc_to_prod10c = None
    o.hrv_deadstemc_to_prod100c = None
    o.hrv_cropc_to_prod1c = None
    o.dwt_frootc_to_litr_met_c = None
    o.dwt_frootc_to_litr_cel_c = None
    o.dwt_frootc_to_litr_lig_c = None
    o.dwt_livecrootc_to_cwdc = None
    o.dwt_deadcrootc_to_cwdc = None
    o.dwt_slash_cflux = None
    o.dwt_conv_cflux = None
    o.dwt_prod10c_gain = None
    o.dwt_prod100c_gain = None
    o.dwt_crop_productc_gain = None
    o.dwt_closs = None
    o.landuseflux = None
    o.landuptake = None
    o.prod1c_loss = None
    o.prod10c_loss = None
    o.prod100c_loss = None
    o.product_closs = None
    o.lithr = None
    o.somhr = None
    o.hr = None
    o.sr = None
    o.er = None
    o.litfire = None
    o.somfire = None
    o.totfire = None
    o.nep = None
    o.nbp = None
    o.nee = None
    o.cinputs = None
    o.coutputs = None
    o.bgc_cpool_ext_inputs_vr = None
    o.bgc_cpool_ext_loss_vr = None
    o.cwdc_hr = None
    o.cwdc_loss = None
    o.litterc_loss = None
    o.rr = None
    o.rr_vr = None
    o.ar = None
    o.gpp = None
    o.npp = None
    o.fire_closs_p2c = None
    o.fire_closs = None
    o.fire_decomp_closs = None
    o.litfall = None
    o.vegfire = None
    o.wood_harvestc = None
    o.hrv_xsmrpool_to_atm = None
    o.plant_to_litter_cflux = None
    o.plant_to_cwd_cflux = None
    o.annsum_npp = None
    o.plant_c_to_cwdc = None
    o.plant_p_to_cwdp = None
    o.lag_npp = None
    o.externalc_to_decomp_cpools = None
    o.externalc_to_decomp_delta = None
    o.f_co2_soil_vr = None
    o.f_co2_soil = None
    return o

def _make_column_nitrogen_flux():
    """factory for type(column_nitrogen_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.hrv_deadstemn_to_prod10n = None
    o.hrv_deadstemn_to_prod100n = None
    o.m_n_to_litr_met_fire = None
    o.m_n_to_litr_cel_fire = None
    o.m_n_to_litr_lig_fire = None
    o.harvest_n_to_litr_met_n = None
    o.harvest_n_to_litr_cel_n = None
    o.harvest_n_to_litr_lig_n = None
    o.harvest_n_to_cwdn = None
    o.hrv_cropn_to_prod1n = None
    o.m_decomp_npools_to_fire_vr = None
    o.m_decomp_npools_to_fire = None
    o.fire_nloss = None
    o.fire_decomp_nloss = None
    o.fire_nloss_p2c = None
    o.fire_mortality_n_to_cwdn = None
    o.somn_erode = None
    o.somn_deposit = None
    o.somn_yield = None
    o.decomp_npools_erode = None
    o.decomp_npools_deposit = None
    o.decomp_npools_yield = None
    o.decomp_npools_yield_vr = None
    o.wood_harvestn = None
    o.ndep_to_sminn = None
    o.ndep_to_sminn_nh3 = None
    o.ndep_to_sminn_no3 = None
    o.nfix_to_sminn = None
    o.nfix_to_ecosysn = None
    o.fert_to_sminn = None
    o.soyfixn_to_sminn = None
    o.phenology_n_to_litr_met_n = None
    o.phenology_n_to_litr_cel_n = None
    o.phenology_n_to_litr_lig_n = None
    o.gap_mortality_n_to_litr_met_n = None
    o.gap_mortality_n_to_litr_cel_n = None
    o.gap_mortality_n_to_litr_lig_n = None
    o.gap_mortality_n_to_cwdn = None
    o.decomp_cascade_ntransfer_vr = None
    o.decomp_cascade_ntransfer = None
    o.decomp_cascade_sminn_flux_vr = None
    o.decomp_cascade_sminn_flux = None
    o.potential_immob_vr = None
    o.potential_immob = None
    o.actual_immob_vr = None
    o.actual_immob = None
    o.sminn_to_plant_vr = None
    o.sminn_to_plant = None
    o.supplement_to_sminn_vr = None
    o.supplement_to_sminn = None
    o.gross_nmin_vr = None
    o.gross_nmin = None
    o.net_nmin_vr = None
    o.net_nmin = None
    o.sminn_no3_input_vr = None
    o.sminn_nh4_input_vr = None
    o.sminn_no3_input = None
    o.sminn_nh4_input = None
    o.sminn_input = None
    o.bgc_npool_ext_inputs_vr = None
    o.bgc_npool_ext_loss_vr = None
    o.bgc_npool_inputs = None
    o.f_nit_vr = None
    o.f_denit_vr = None
    o.f_nit = None
    o.f_denit = None
    o.pot_f_nit_vr = None
    o.pot_f_denit_vr = None
    o.pot_f_nit = None
    o.pot_f_denit = None
    o.n2_n2o_ratio_denit_vr = None
    o.f_n2o_denit_vr = None
    o.f_n2o_denit = None
    o.f_n2o_nit_vr = None
    o.f_n2o_nit = None
    o.actual_immob_no3_vr = None
    o.actual_immob_nh4_vr = None
    o.smin_no3_to_plant_vr = None
    o.smin_nh4_to_plant_vr = None
    o.actual_immob_no3 = None
    o.actual_immob_nh4 = None
    o.smin_no3_to_plant = None
    o.smin_nh4_to_plant = None
    o.smin_no3_leached_vr = None
    o.smin_no3_leached = None
    o.smin_nh4_leached = None
    o.smin_no3_runoff_vr = None
    o.smin_no3_runoff = None
    o.smin_nh4_runoff = None
    o.nh3_soi_flx = None
    o.smin_no3_massdens_vr = None
    o.soil_bulkdensity = None
    o.k_nitr_t_vr = None
    o.k_nitr_ph_vr = None
    o.k_nitr_h2o_vr = None
    o.k_nitr_vr = None
    o.wfps_vr = None
    o.fmax_denit_carbonsubstrate_vr = None
    o.fmax_denit_nitrate_vr = None
    o.f_denit_base_vr = None
    o.diffus = None
    o.ratio_k1 = None
    o.ratio_no3_co2 = None
    o.soil_co2_prod = None
    o.fr_wfps = None
    o.r_psi = None
    o.anaerobic_frac = None
    o.sminn_to_denit_decomp_cascade_vr = None
    o.sminn_to_denit_decomp_cascade = None
    o.sminn_to_denit_excess_vr = None
    o.sminn_to_denit_excess = None
    o.sminn_leached_vr = None
    o.sminn_leached = None
    o.dwt_slash_nflux = None
    o.dwt_conv_nflux = None
    o.dwt_prod10n_gain = None
    o.dwt_prod100n_gain = None
    o.dwt_crop_productn_gain = None
    o.dwt_frootn_to_litr_met_n = None
    o.dwt_frootn_to_litr_cel_n = None
    o.dwt_frootn_to_litr_lig_n = None
    o.dwt_livecrootn_to_cwdn = None
    o.dwt_deadcrootn_to_cwdn = None
    o.dwt_nloss = None
    o.prod1n_loss = None
    o.prod10n_loss = None
    o.prod100n_loss = None
    o.product_nloss = None
    o.denit = None
    o.ninputs = None
    o.noutputs = None
    o.som_n_leached = None
    o.som_n_runoff = None
    o.decomp_npools_leached = None
    o.decomp_npools_transport_tendency = None
    o.decomp_npools_sourcesink = None
    o.plant_ndemand = None
    o.plant_ndemand_vr = None
    o.f_ngas_decomp_vr = None
    o.f_ngas_decomp = None
    o.f_ngas_nitri_vr = None
    o.f_ngas_nitri = None
    o.f_ngas_denit_vr = None
    o.f_ngas_denit = None
    o.f_n2o_soil_vr = None
    o.f_n2o_soil = None
    o.f_n2_soil_vr = None
    o.f_n2_soil = None
    o.externaln_to_decomp_npools = None
    o.externaln_to_decomp_delta = None
    o.no3_net_transport_vr = None
    o.nh4_net_transport_vr = None
    o.col_plant_ndemand_vr = None
    o.col_plant_nh4demand_vr = None
    o.col_plant_no3demand_vr = None
    o.pmnf_decomp_cascade = None
    o.plant_n_uptake_flux = None
    o.soil_n_immob_flux = None
    o.soil_n_immob_flux_vr = None
    o.soil_n_grossmin_flux = None
    o.plant_to_litter_nflux = None
    o.plant_to_cwd_nflux = None
    o.plant_n_to_cwdn = None
    o.manure_tan_appl = None
    o.manure_n_appl = None
    o.manure_n_grz = None
    o.manure_n_mix = None
    o.manure_n_barns = None
    o.fert_n_appl = None
    o.otherfert_n_appl = None
    o.manure_n_transf = None
    o.nh3_barns = None
    o.nh3_stores = None
    o.nh3_grz = None
    o.nh3_manure_app = None
    o.nh3_fert = None
    o.nh3_otherfert = None
    o.nh3_total = None
    o.manure_no3_to_soil = None
    o.fert_no3_to_soil = None
    o.manure_nh4_to_soil = None
    o.fert_nh4_to_soil = None
    o.manure_nh4_runoff = None
    o.fert_nh4_runoff = None
    o.fan_totnout = None
    o.fan_totnin = None
    o.manure_n_to_sminn = None
    o.synthfert_n_to_sminn = None
    o.manure_n_total = None
    return o

def _make_column_phosphorus_flux():
    """factory for type(column_phosphorus_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.hrv_deadstemp_to_prod10p = None
    o.hrv_deadstemp_to_prod100p = None
    o.m_p_to_litr_met_fire = None
    o.m_p_to_litr_cel_fire = None
    o.m_p_to_litr_lig_fire = None
    o.harvest_p_to_litr_met_p = None
    o.harvest_p_to_litr_cel_p = None
    o.harvest_p_to_litr_lig_p = None
    o.harvest_p_to_cwdp = None
    o.hrv_cropp_to_prod1p = None
    o.m_decomp_ppools_to_fire_vr = None
    o.m_decomp_ppools_to_fire = None
    o.fire_ploss = None
    o.fire_decomp_ploss = None
    o.fire_ploss_p2c = None
    o.fire_mortality_p_to_cwdp = None
    o.wood_harvestp = None
    o.pdep_to_sminp = None
    o.fert_p_to_sminp = None
    o.phenology_p_to_litr_met_p = None
    o.phenology_p_to_litr_cel_p = None
    o.phenology_p_to_litr_lig_p = None
    o.gap_mortality_p_to_litr_met_p = None
    o.gap_mortality_p_to_litr_cel_p = None
    o.gap_mortality_p_to_litr_lig_p = None
    o.gap_mortality_p_to_cwdp = None
    o.decomp_cascade_ptransfer_vr = None
    o.decomp_cascade_ptransfer = None
    o.decomp_cascade_sminp_flux_vr = None
    o.decomp_cascade_sminp_flux = None
    o.potential_immob_p_vr = None
    o.potential_immob_p = None
    o.actual_immob_p_vr = None
    o.actual_immob_p = None
    o.sminp_to_plant_vr = None
    o.sminp_to_plant = None
    o.net_mineralization_p_vr = None
    o.supplement_to_sminp_vr = None
    o.supplement_to_sminp = None
    o.gross_pmin_vr = None
    o.gross_pmin = None
    o.net_pmin_vr = None
    o.net_pmin = None
    o.biochem_pmin_ppools_vr = None
    o.biochem_pmin_vr = None
    o.biochem_pmin_to_ecosysp_vr = None
    o.biochem_pmin = None
    o.biochem_pmin_to_plant = None
    o.primp_to_labilep_vr = None
    o.primp_to_labilep = None
    o.labilep_to_secondp_vr = None
    o.labilep_to_secondp = None
    o.secondp_to_labilep_vr = None
    o.secondp_to_labilep = None
    o.secondp_to_occlp_vr = None
    o.secondp_to_occlp = None
    o.sminp_leached_vr = None
    o.sminp_leached = None
    o.sminp_runoff = None
    o.som_p_runoff = None
    o.somp_erode = None
    o.somp_deposit = None
    o.somp_yield = None
    o.labilep_erode = None
    o.labilep_deposit = None
    o.labilep_yield = None
    o.secondp_erode = None
    o.secondp_deposit = None
    o.secondp_yield = None
    o.occlp_erode = None
    o.occlp_deposit = None
    o.occlp_yield = None
    o.primp_erode = None
    o.primp_deposit = None
    o.primp_yield = None
    o.decomp_ppools_erode = None
    o.decomp_ppools_deposit = None
    o.decomp_ppools_yield = None
    o.decomp_ppools_yield_vr = None
    o.labilep_yield_vr = None
    o.secondp_yield_vr = None
    o.occlp_yield_vr = None
    o.primp_yield_vr = None
    o.dwt_slash_pflux = None
    o.dwt_conv_pflux = None
    o.dwt_prod10p_gain = None
    o.dwt_prod100p_gain = None
    o.dwt_crop_productp_gain = None
    o.dwt_frootp_to_litr_met_p = None
    o.dwt_frootp_to_litr_cel_p = None
    o.dwt_frootp_to_litr_lig_p = None
    o.dwt_livecrootp_to_cwdp = None
    o.dwt_deadcrootp_to_cwdp = None
    o.dwt_ploss = None
    o.prod1p_loss = None
    o.prod10p_loss = None
    o.prod100p_loss = None
    o.product_ploss = None
    o.pinputs = None
    o.poutputs = None
    o.som_p_leached = None
    o.decomp_ppools_leached = None
    o.decomp_ppools_transport_tendency = None
    o.decomp_ppools_sourcesink = None
    o.plant_pdemand = None
    o.plant_pdemand_vr = None
    o.externalp_to_decomp_ppools = None
    o.externalp_to_decomp_delta = None
    o.sminp_net_transport_vr = None
    o.sminp_net_transport_delta = None
    o.adsorb_to_labilep_vr = None
    o.desorb_to_solutionp_vr = None
    o.adsorb_to_labilep = None
    o.desorb_to_solutionp = None
    o.pmpf_decomp_cascade = None
    o.plant_p_uptake_flux = None
    o.col_plant_pdemand_vr = None
    o.soil_p_immob_flux = None
    o.soil_p_immob_flux_vr = None
    o.soil_p_grossmin_flux = None
    o.smin_p_to_plant = None
    o.plant_to_litter_pflux = None
    o.plant_to_cwd_pflux = None
    return o

def _make_vegetation_physical_properties():
    """factory for type(vegetation_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.wtgcell_iac = None
    o.topounit = None
    o.wttopounit = None
    o.landunit = None
    o.wtlunit = None
    o.column = None
    o.wtcol = None
    o.itype = None
    o.mxy = None
    o.active = None
    o.is_on_soil_col = None
    o.is_on_crop_col = None
    o.is_veg = None
    o.is_bareground = None
    o.wt_ed = None
    o.sp_pftorder_index = None
    o.is_fates = None
    return o

def _make_vegetation_energy_state():
    """factory for type(vegetation_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_veg = None
    o.t_ref2m = None
    o.t_ref2m_r = None
    o.t_ref2m_u = None
    o.t_a10 = None
    o.t_a10min = None
    o.t_a5min = None
    o.t_ref2m_min = None
    o.t_ref2m_min_r = None
    o.t_ref2m_min_u = None
    o.t_ref2m_max = None
    o.t_ref2m_max_r = None
    o.t_ref2m_max_u = None
    o.t_ref2m_min_inst = None
    o.t_ref2m_min_inst_r = None
    o.t_ref2m_min_inst_u = None
    o.t_ref2m_max_inst = None
    o.t_ref2m_max_inst_r = None
    o.t_ref2m_max_inst_u = None
    o.t_veg24 = None
    o.t_veg240 = None
    o.gdd0 = None
    o.gdd8 = None
    o.gdd10 = None
    o.gdd020 = None
    o.gdd820 = None
    o.gdd1020 = None
    o.thm = None
    o.emv = None
    return o

def _make_vegetation_water_state():
    """factory for type(vegetation_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.h2ocan = None
    o.q_ref2m = None
    o.rh_ref2m = None
    o.rh_ref2m_r = None
    o.rh_ref2m_u = None
    o.rh_af = None
    o.fwet = None
    o.fdry = None
    o.begwb = None
    o.endwb = None
    o.errh2o = None
    return o

def _make_vegetation_carbon_state():
    """factory for type(vegetation_carbon_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.species = 0
    o.leafc = None
    o.leafc_storage = None
    o.leafc_xfer = None
    o.frootc = None
    o.frootc_storage = None
    o.frootc_xfer = None
    o.livestemc = None
    o.livestemc_storage = None
    o.livestemc_xfer = None
    o.deadstemc = None
    o.deadstemc_storage = None
    o.deadstemc_xfer = None
    o.livecrootc = None
    o.livecrootc_storage = None
    o.livecrootc_xfer = None
    o.deadcrootc = None
    o.deadcrootc_storage = None
    o.deadcrootc_xfer = None
    o.gresp_storage = None
    o.gresp_xfer = None
    o.cpool = None
    o.xsmrpool = None
    o.grainc = None
    o.grainc_storage = None
    o.grainc_xfer = None
    o.ctrunc = None
    o.woodc = None
    o.leafcmax = None
    o.cropseedc_deficit = None
    o.dispvegc = None
    o.storvegc = None
    o.totvegc = None
    o.totpftc = None
    o.totvegc_abg = None
    o.begcb = None
    o.endcb = None
    o.errcb = None
    return o

def _make_vegetation_nitrogen_state():
    """factory for type(vegetation_nitrogen_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.leafn = None
    o.leafn_storage = None
    o.leafn_xfer = None
    o.frootn = None
    o.frootn_storage = None
    o.frootn_xfer = None
    o.livestemn = None
    o.livestemn_storage = None
    o.livestemn_xfer = None
    o.deadstemn = None
    o.deadstemn_storage = None
    o.deadstemn_xfer = None
    o.livecrootn = None
    o.livecrootn_storage = None
    o.livecrootn_xfer = None
    o.deadcrootn = None
    o.deadcrootn_storage = None
    o.deadcrootn_xfer = None
    o.retransn = None
    o.npool = None
    o.ntrunc = None
    o.plant_n_buffer = None
    o.grainn = None
    o.grainn_storage = None
    o.grainn_xfer = None
    o.cropseedn_deficit = None
    o.dispvegn = None
    o.storvegn = None
    o.totvegn = None
    o.totpftn = None
    o.begnb = None
    o.endnb = None
    o.errnb = None
    o.npimbalance = None
    o.pnup_pfrootc = None
    o.ppup_pfrootc = None
    o.ptlai_pleafc = None
    o.ppsnsun_ptlai = None
    o.ppsnsun_pleafn = None
    o.ppsnsun_pleafp = None
    o.plmrsun_ptlai = None
    o.plmrsun_pleafn = None
    o.plaisun_ptlai = None
    o.ppsnsha_ptlai = None
    o.ppsnsha_pleafn = None
    o.ppsnsha_pleafp = None
    o.plmrsha_ptlai = None
    o.plmrsha_pleafn = None
    o.plaisha_ptlai = None
    o.benefit_pgpp_pleafc = None
    o.benefit_pgpp_pleafn = None
    o.benefit_pgpp_pleafp = None
    o.cost_pgpp_pfrootc = None
    o.cost_plmr_pleafc = None
    o.cost_plmr_pleafn = None
    o.ppsn_ptlai_z = None
    o.ppsn_pleafn_z = None
    o.ppsn_pleafp_z = None
    o.ppsn_ptlai_z_vcmax = None
    o.ppsn_pleafn_z_vcmax = None
    o.ppsn_pleafp_z_vcmax = None
    o.ppsn_ptlai_z_jmax = None
    o.ppsn_pleafn_z_jmax = None
    o.ppsn_pleafp_z_jmax = None
    o.ppsn_ptlai_z_tpu = None
    o.ppsn_pleafn_z_tpu = None
    o.ppsn_pleafp_z_tpu = None
    o.plmr_ptlai_z = None
    o.plmr_pleafn_z = None
    return o

def _make_vegetation_phosphorus_state():
    """factory for type(vegetation_phosphorus_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.grainp = None
    o.grainp_storage = None
    o.grainp_xfer = None
    o.leafp = None
    o.leafp_storage = None
    o.leafp_xfer = None
    o.frootp = None
    o.frootp_storage = None
    o.frootp_xfer = None
    o.livestemp = None
    o.livestemp_storage = None
    o.livestemp_xfer = None
    o.deadstemp = None
    o.deadstemp_storage = None
    o.deadstemp_xfer = None
    o.livecrootp = None
    o.livecrootp_storage = None
    o.livecrootp_xfer = None
    o.deadcrootp = None
    o.deadcrootp_storage = None
    o.deadcrootp_xfer = None
    o.retransp = None
    o.ppool = None
    o.ptrunc = None
    o.plant_p_buffer = None
    o.cropseedp_deficit = None
    o.dispvegp = None
    o.storvegp = None
    o.totvegp = None
    o.totpftp = None
    o.begpb = None
    o.endpb = None
    o.errpb = None
    return o

def _make_vegetation_energy_flux():
    """factory for type(vegetation_energy_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_sh_grnd = None
    o.eflx_sh_veg = None
    o.eflx_sh_snow = None
    o.eflx_sh_soil = None
    o.eflx_sh_h2osfc = None
    o.eflx_sh_tot = None
    o.eflx_sh_tot_u = None
    o.eflx_sh_tot_r = None
    o.eflx_lh_tot = None
    o.eflx_lh_tot_u = None
    o.eflx_lh_tot_r = None
    o.eflx_lh_vegt = None
    o.eflx_lh_vege = None
    o.eflx_lh_grnd = None
    o.eflx_soil_grnd = None
    o.eflx_soil_grnd_u = None
    o.eflx_soil_grnd_r = None
    o.eflx_lwrad_net = None
    o.eflx_lwrad_net_r = None
    o.eflx_lwrad_net_u = None
    o.eflx_lwrad_out = None
    o.eflx_lwrad_out_r = None
    o.eflx_lwrad_out_u = None
    o.eflx_gnet = None
    o.eflx_grnd_lake = None
    o.eflx_anthro = None
    o.eflx_traffic = None
    o.eflx_wasteheat = None
    o.eflx_heat_from_ac = None
    o.dlrad = None
    o.ulrad = None
    o.taux = None
    o.tauy = None
    o.dgnetdt = None
    o.netrad = None
    o.cgrnd = None
    o.cgrndl = None
    o.cgrnds = None
    o.errsoi = None
    o.errseb = None
    o.errsol = None
    o.errlon = None
    return o

def _make_vegetation_water_flux():
    """factory for type(vegetation_water_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd = None
    o.qflx_rain_grnd = None
    o.qflx_snow_grnd = None
    o.qflx_sub_snow = None
    o.qflx_evap_soi = None
    o.qflx_evap_veg = None
    o.qflx_evap_can = None
    o.qflx_evap_tot = None
    o.qflx_evap_grnd = None
    o.qflx_snwcp_liq = None
    o.qflx_snwcp_ice = None
    o.qflx_tran_veg = None
    o.qflx_dew_snow = None
    o.qflx_dew_grnd = None
    o.qflx_prec_intr = None
    o.qflx_dirct_rain = None
    o.qflx_leafdrip = None
    o.qflx_ev_snow = None
    o.qflx_ev_soil = None
    o.qflx_ev_h2osfc = None
    o.qflx_rootsoi_frac = None
    o.irrig_rate = None
    o.qflx_irrig_patch = None
    o.qflx_real_irrig_patch = None
    o.qflx_grnd_irrig_patch = None
    o.qflx_surf_irrig_patch = None
    o.qflx_supply_patch = None
    o.qflx_over_supply_patch = None
    o.n_irrig_steps_left = None
    return o

def _make_vegetation_carbon_flux():
    """factory for type(vegetation_carbon_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafc_to_litter = None
    o.m_leafc_storage_to_litter = None
    o.m_leafc_xfer_to_litter = None
    o.m_frootc_to_litter = None
    o.m_frootc_storage_to_litter = None
    o.m_frootc_xfer_to_litter = None
    o.m_livestemc_to_litter = None
    o.m_livestemc_storage_to_litter = None
    o.m_livestemc_xfer_to_litter = None
    o.m_deadstemc_to_litter = None
    o.m_deadstemc_storage_to_litter = None
    o.m_deadstemc_xfer_to_litter = None
    o.m_livecrootc_to_litter = None
    o.m_livecrootc_storage_to_litter = None
    o.m_livecrootc_xfer_to_litter = None
    o.m_deadcrootc_to_litter = None
    o.m_deadcrootc_storage_to_litter = None
    o.m_deadcrootc_xfer_to_litter = None
    o.m_gresp_storage_to_litter = None
    o.m_gresp_xfer_to_litter = None
    o.m_cpool_to_litter = None
    o.hrv_leafc_to_litter = None
    o.hrv_leafc_storage_to_litter = None
    o.hrv_leafc_xfer_to_litter = None
    o.hrv_frootc_to_litter = None
    o.hrv_frootc_storage_to_litter = None
    o.hrv_frootc_xfer_to_litter = None
    o.hrv_livestemc_to_litter = None
    o.hrv_livestemc_storage_to_litter = None
    o.hrv_livestemc_xfer_to_litter = None
    o.hrv_deadstemc_to_prod10c = None
    o.hrv_deadstemc_to_prod100c = None
    o.hrv_deadstemc_storage_to_litter = None
    o.hrv_deadstemc_xfer_to_litter = None
    o.hrv_livecrootc_to_litter = None
    o.hrv_livecrootc_storage_to_litter = None
    o.hrv_livecrootc_xfer_to_litter = None
    o.hrv_deadcrootc_to_litter = None
    o.hrv_deadcrootc_storage_to_litter = None
    o.hrv_deadcrootc_xfer_to_litter = None
    o.hrv_gresp_storage_to_litter = None
    o.hrv_gresp_xfer_to_litter = None
    o.hrv_xsmrpool_to_atm = None
    o.hrv_cpool_to_litter = None
    o.hrv_leafc_to_prod1c = None
    o.hrv_livestemc_to_prod1c = None
    o.hrv_grainc_to_prod1c = None
    o.hrv_cropc_to_prod1c = None
    o.m_leafc_to_fire = None
    o.m_leafc_storage_to_fire = None
    o.m_leafc_xfer_to_fire = None
    o.m_livestemc_to_fire = None
    o.m_livestemc_storage_to_fire = None
    o.m_livestemc_xfer_to_fire = None
    o.m_deadstemc_to_fire = None
    o.m_deadstemc_storage_to_fire = None
    o.m_deadstemc_xfer_to_fire = None
    o.m_frootc_to_fire = None
    o.m_frootc_storage_to_fire = None
    o.m_frootc_xfer_to_fire = None
    o.m_livecrootc_to_fire = None
    o.m_livecrootc_storage_to_fire = None
    o.m_livecrootc_xfer_to_fire = None
    o.m_deadcrootc_to_fire = None
    o.m_deadcrootc_storage_to_fire = None
    o.m_deadcrootc_xfer_to_fire = None
    o.m_gresp_storage_to_fire = None
    o.m_gresp_xfer_to_fire = None
    o.m_cpool_to_fire = None
    o.m_leafc_to_litter_fire = None
    o.m_leafc_storage_to_litter_fire = None
    o.m_leafc_xfer_to_litter_fire = None
    o.m_livestemc_to_litter_fire = None
    o.m_livestemc_storage_to_litter_fire = None
    o.m_livestemc_xfer_to_litter_fire = None
    o.m_livestemc_to_deadstemc_fire = None
    o.m_deadstemc_to_litter_fire = None
    o.m_deadstemc_storage_to_litter_fire = None
    o.m_deadstemc_xfer_to_litter_fire = None
    o.m_frootc_to_litter_fire = None
    o.m_frootc_storage_to_litter_fire = None
    o.m_frootc_xfer_to_litter_fire = None
    o.m_livecrootc_to_litter_fire = None
    o.m_livecrootc_storage_to_litter_fire = None
    o.m_livecrootc_xfer_to_litter_fire = None
    o.m_livecrootc_to_deadcrootc_fire = None
    o.m_deadcrootc_to_litter_fire = None
    o.m_deadcrootc_storage_to_litter_fire = None
    o.m_deadcrootc_xfer_to_litter_fire = None
    o.m_gresp_storage_to_litter_fire = None
    o.m_gresp_xfer_to_litter_fire = None
    o.m_cpool_to_litter_fire = None
    o.grainc_xfer_to_grainc = None
    o.leafc_xfer_to_leafc = None
    o.frootc_xfer_to_frootc = None
    o.livestemc_xfer_to_livestemc = None
    o.deadstemc_xfer_to_deadstemc = None
    o.livecrootc_xfer_to_livecrootc = None
    o.deadcrootc_xfer_to_deadcrootc = None
    o.leafc_to_litter = None
    o.frootc_to_litter = None
    o.livestemc_to_litter = None
    o.grainc_to_food = None
    o.leaf_mr = None
    o.froot_mr = None
    o.livestem_mr = None
    o.livecroot_mr = None
    o.grain_mr = None
    o.leaf_curmr = None
    o.froot_curmr = None
    o.livestem_curmr = None
    o.livecroot_curmr = None
    o.grain_curmr = None
    o.leaf_xsmr = None
    o.froot_xsmr = None
    o.livestem_xsmr = None
    o.livecroot_xsmr = None
    o.grain_xsmr = None
    o.xr = None
    o.psnsun_to_cpool = None
    o.psnshade_to_cpool = None
    o.cpool_to_xsmrpool = None
    o.cpool_to_grainc = None
    o.cpool_to_grainc_storage = None
    o.cpool_to_leafc = None
    o.cpool_to_leafc_storage = None
    o.cpool_to_frootc = None
    o.cpool_to_frootc_storage = None
    o.cpool_to_livestemc = None
    o.cpool_to_livestemc_storage = None
    o.cpool_to_deadstemc = None
    o.cpool_to_deadstemc_storage = None
    o.cpool_to_livecrootc = None
    o.cpool_to_livecrootc_storage = None
    o.cpool_to_deadcrootc = None
    o.cpool_to_deadcrootc_storage = None
    o.cpool_to_gresp_storage = None
    o.xsmrpool_to_atm = None
    o.cpool_leaf_gr = None
    o.cpool_leaf_storage_gr = None
    o.transfer_leaf_gr = None
    o.cpool_froot_gr = None
    o.cpool_froot_storage_gr = None
    o.transfer_froot_gr = None
    o.cpool_livestem_gr = None
    o.cpool_livestem_storage_gr = None
    o.transfer_livestem_gr = None
    o.cpool_deadstem_gr = None
    o.cpool_deadstem_storage_gr = None
    o.transfer_deadstem_gr = None
    o.cpool_livecroot_gr = None
    o.cpool_livecroot_storage_gr = None
    o.transfer_livecroot_gr = None
    o.cpool_deadcroot_gr = None
    o.cpool_deadcroot_storage_gr = None
    o.transfer_deadcroot_gr = None
    o.cpool_grain_gr = None
    o.cpool_grain_storage_gr = None
    o.transfer_grain_gr = None
    o.grainc_storage_to_xfer = None
    o.leafc_storage_to_xfer = None
    o.frootc_storage_to_xfer = None
    o.livestemc_storage_to_xfer = None
    o.deadstemc_storage_to_xfer = None
    o.livecrootc_storage_to_xfer = None
    o.deadcrootc_storage_to_xfer = None
    o.gresp_storage_to_xfer = None
    o.livestemc_to_deadstemc = None
    o.livecrootc_to_deadcrootc = None
    o.gpp = None
    o.gpp_before_downreg = None
    o.mr = None
    o.current_gr = None
    o.transfer_gr = None
    o.storage_gr = None
    o.gr = None
    o.ar = None
    o.rr = None
    o.npp = None
    o.agnpp = None
    o.bgnpp = None
    o.litfall = None
    o.vegfire = None
    o.wood_harvestc = None
    o.cinputs = None
    o.coutputs = None
    o.plant_calloc = None
    o.excess_cflux = None
    o.prev_leafc_to_litter = None
    o.prev_frootc_to_litter = None
    o.availc = None
    o.xsmrpool_recover = None
    o.xsmrpool_c13ratio = None
    o.xsmrpool_turnover = None
    o.frootc_alloc = None
    o.frootc_loss = None
    o.leafc_alloc = None
    o.leafc_loss = None
    o.woodc_alloc = None
    o.woodc_loss = None
    o.fire_closs = None
    o.crop_seedc_to_leaf = None
    o.dwt_seedc_to_leaf = None
    o.dwt_seedc_to_deadstem = None
    o.dwt_conv_cflux = None
    o.dwt_prod10c_gain = None
    o.dwt_prod100c_gain = None
    o.dwt_crop_productc_gain = None
    o.tempsum_npp = None
    o.annsum_npp = None
    o.annavg_agnpp = None
    o.annavg_bgnpp = None
    o.tempavg_agnpp = None
    o.tempavg_bgnpp = None
    o.allocation_leaf = None
    o.allocation_stem = None
    o.allocation_froot = None
    o.agwdnpp = None
    return o

def _make_vegetation_nitrogen_flux():
    """factory for type(vegetation_nitrogen_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafn_to_litter = None
    o.m_frootn_to_litter = None
    o.m_leafn_storage_to_litter = None
    o.m_frootn_storage_to_litter = None
    o.m_livestemn_storage_to_litter = None
    o.m_deadstemn_storage_to_litter = None
    o.m_livecrootn_storage_to_litter = None
    o.m_deadcrootn_storage_to_litter = None
    o.m_leafn_xfer_to_litter = None
    o.m_frootn_xfer_to_litter = None
    o.m_livestemn_xfer_to_litter = None
    o.m_deadstemn_xfer_to_litter = None
    o.m_livecrootn_xfer_to_litter = None
    o.m_deadcrootn_xfer_to_litter = None
    o.m_livestemn_to_litter = None
    o.m_deadstemn_to_litter = None
    o.m_livecrootn_to_litter = None
    o.m_deadcrootn_to_litter = None
    o.m_retransn_to_litter = None
    o.m_npool_to_litter = None
    o.hrv_leafn_to_litter = None
    o.hrv_frootn_to_litter = None
    o.hrv_leafn_storage_to_litter = None
    o.hrv_frootn_storage_to_litter = None
    o.hrv_livestemn_storage_to_litter = None
    o.hrv_deadstemn_storage_to_litter = None
    o.hrv_livecrootn_storage_to_litter = None
    o.hrv_deadcrootn_storage_to_litter = None
    o.hrv_leafn_xfer_to_litter = None
    o.hrv_frootn_xfer_to_litter = None
    o.hrv_livestemn_xfer_to_litter = None
    o.hrv_deadstemn_xfer_to_litter = None
    o.hrv_livecrootn_xfer_to_litter = None
    o.hrv_deadcrootn_xfer_to_litter = None
    o.hrv_livestemn_to_litter = None
    o.hrv_deadstemn_to_prod10n = None
    o.hrv_deadstemn_to_prod100n = None
    o.hrv_livecrootn_to_litter = None
    o.hrv_deadcrootn_to_litter = None
    o.hrv_retransn_to_litter = None
    o.hrv_npool_to_litter = None
    o.hrv_leafn_to_prod1n = None
    o.hrv_livestemn_to_prod1n = None
    o.hrv_grainn_to_prod1n = None
    o.hrv_cropn_to_prod1n = None
    o.m_leafn_to_fire = None
    o.m_leafn_storage_to_fire = None
    o.m_leafn_xfer_to_fire = None
    o.m_livestemn_to_fire = None
    o.m_livestemn_storage_to_fire = None
    o.m_livestemn_xfer_to_fire = None
    o.m_deadstemn_to_fire = None
    o.m_deadstemn_storage_to_fire = None
    o.m_deadstemn_xfer_to_fire = None
    o.m_frootn_to_fire = None
    o.m_frootn_storage_to_fire = None
    o.m_frootn_xfer_to_fire = None
    o.m_livecrootn_to_fire = None
    o.m_livecrootn_storage_to_fire = None
    o.m_livecrootn_xfer_to_fire = None
    o.m_deadcrootn_to_fire = None
    o.m_deadcrootn_storage_to_fire = None
    o.m_deadcrootn_xfer_to_fire = None
    o.m_retransn_to_fire = None
    o.m_npool_to_fire = None
    o.m_leafn_to_litter_fire = None
    o.m_leafn_storage_to_litter_fire = None
    o.m_leafn_xfer_to_litter_fire = None
    o.m_livestemn_to_litter_fire = None
    o.m_livestemn_storage_to_litter_fire = None
    o.m_livestemn_xfer_to_litter_fire = None
    o.m_livestemn_to_deadstemn_fire = None
    o.m_deadstemn_to_litter_fire = None
    o.m_deadstemn_storage_to_litter_fire = None
    o.m_deadstemn_xfer_to_litter_fire = None
    o.m_frootn_to_litter_fire = None
    o.m_frootn_storage_to_litter_fire = None
    o.m_frootn_xfer_to_litter_fire = None
    o.m_livecrootn_to_litter_fire = None
    o.m_livecrootn_storage_to_litter_fire = None
    o.m_livecrootn_xfer_to_litter_fire = None
    o.m_livecrootn_to_deadcrootn_fire = None
    o.m_deadcrootn_to_litter_fire = None
    o.m_deadcrootn_storage_to_litter_fire = None
    o.m_deadcrootn_xfer_to_litter_fire = None
    o.m_retransn_to_litter_fire = None
    o.m_npool_to_litter_fire = None
    o.fire_nloss = None
    o.grainn_xfer_to_grainn = None
    o.leafn_xfer_to_leafn = None
    o.frootn_xfer_to_frootn = None
    o.livestemn_xfer_to_livestemn = None
    o.deadstemn_xfer_to_deadstemn = None
    o.livecrootn_xfer_to_livecrootn = None
    o.deadcrootn_xfer_to_deadcrootn = None
    o.livestemn_to_litter = None
    o.grainn_to_food = None
    o.leafn_to_litter = None
    o.leafn_to_retransn = None
    o.frootn_to_retransn = None
    o.frootn_to_litter = None
    o.retransn_to_npool = None
    o.sminn_to_npool = None
    o.smin_no3_to_plant_vr = None
    o.smin_nh4_to_plant_vr = None
    o.npool_to_grainn = None
    o.npool_to_grainn_storage = None
    o.npool_to_leafn = None
    o.npool_to_leafn_storage = None
    o.npool_to_frootn = None
    o.npool_to_frootn_storage = None
    o.npool_to_livestemn = None
    o.npool_to_livestemn_storage = None
    o.npool_to_deadstemn = None
    o.npool_to_deadstemn_storage = None
    o.npool_to_livecrootn = None
    o.npool_to_livecrootn_storage = None
    o.npool_to_deadcrootn = None
    o.npool_to_deadcrootn_storage = None
    o.grainn_storage_to_xfer = None
    o.leafn_storage_to_xfer = None
    o.frootn_storage_to_xfer = None
    o.livestemn_storage_to_xfer = None
    o.deadstemn_storage_to_xfer = None
    o.livecrootn_storage_to_xfer = None
    o.deadcrootn_storage_to_xfer = None
    o.synthfert = None
    o.manure = None
    o.nfertilization = None
    o.fert_counter = None
    o.soyfixn = None
    o.livestemn_to_deadstemn = None
    o.livestemn_to_retransn = None
    o.livecrootn_to_deadcrootn = None
    o.livecrootn_to_retransn = None
    o.ndeploy = None
    o.wood_harvestn = None
    o.nfix_to_plantn = None
    o.crop_seedn_to_leaf = None
    o.dwt_seedn_to_leaf = None
    o.dwt_seedn_to_deadstem = None
    o.dwt_conv_nflux = None
    o.dwt_prod10n_gain = None
    o.dwt_prod100n_gain = None
    o.dwt_crop_productn_gain = None
    o.dwt_seedn_to_npool = None
    o.plant_ndemand = None
    o.avail_retransn = None
    o.plant_nalloc = None
    o.smin_no3_to_plant = None
    o.smin_nh4_to_plant = None
    o.sminn_to_plant = None
    o.plant_nh4demand_vr = None
    o.plant_no3demand_vr = None
    o.plant_ndemand_vr = None
    o.prev_leafn_to_litter = None
    o.prev_frootn_to_litter = None
    o.supplement_to_plantn = None
    o.gap_nloss_litter = None
    o.fire_nloss_litter = None
    o.hrv_nloss_litter = None
    o.sen_nloss_litter = None
    return o

def _make_vegetation_phosphorus_flux():
    """factory for type(vegetation_phosphorus_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafp_to_litter = None
    o.m_frootp_to_litter = None
    o.m_leafp_storage_to_litter = None
    o.m_frootp_storage_to_litter = None
    o.m_livestemp_storage_to_litter = None
    o.m_deadstemp_storage_to_litter = None
    o.m_livecrootp_storage_to_litter = None
    o.m_deadcrootp_storage_to_litter = None
    o.m_leafp_xfer_to_litter = None
    o.m_frootp_xfer_to_litter = None
    o.m_livestemp_xfer_to_litter = None
    o.m_deadstemp_xfer_to_litter = None
    o.m_livecrootp_xfer_to_litter = None
    o.m_deadcrootp_xfer_to_litter = None
    o.m_livestemp_to_litter = None
    o.m_deadstemp_to_litter = None
    o.m_livecrootp_to_litter = None
    o.m_deadcrootp_to_litter = None
    o.m_retransp_to_litter = None
    o.m_ppool_to_litter = None
    o.hrv_leafp_to_litter = None
    o.hrv_frootp_to_litter = None
    o.hrv_leafp_storage_to_litter = None
    o.hrv_frootp_storage_to_litter = None
    o.hrv_livestemp_storage_to_litter = None
    o.hrv_deadstemp_storage_to_litter = None
    o.hrv_livecrootp_storage_to_litter = None
    o.hrv_deadcrootp_storage_to_litter = None
    o.hrv_leafp_xfer_to_litter = None
    o.hrv_frootp_xfer_to_litter = None
    o.hrv_livestemp_xfer_to_litter = None
    o.hrv_deadstemp_xfer_to_litter = None
    o.hrv_livecrootp_xfer_to_litter = None
    o.hrv_deadcrootp_xfer_to_litter = None
    o.hrv_livestemp_to_litter = None
    o.hrv_deadstemp_to_prod10p = None
    o.hrv_deadstemp_to_prod100p = None
    o.hrv_livecrootp_to_litter = None
    o.hrv_deadcrootp_to_litter = None
    o.hrv_retransp_to_litter = None
    o.hrv_ppool_to_litter = None
    o.hrv_leafp_to_prod1p = None
    o.hrv_livestemp_to_prod1p = None
    o.hrv_grainp_to_prod1p = None
    o.hrv_cropp_to_prod1p = None
    o.m_leafp_to_fire = None
    o.m_leafp_storage_to_fire = None
    o.m_leafp_xfer_to_fire = None
    o.m_livestemp_to_fire = None
    o.m_livestemp_storage_to_fire = None
    o.m_livestemp_xfer_to_fire = None
    o.m_deadstemp_to_fire = None
    o.m_deadstemp_storage_to_fire = None
    o.m_deadstemp_xfer_to_fire = None
    o.m_frootp_to_fire = None
    o.m_frootp_storage_to_fire = None
    o.m_frootp_xfer_to_fire = None
    o.m_livecrootp_to_fire = None
    o.m_livecrootp_storage_to_fire = None
    o.m_livecrootp_xfer_to_fire = None
    o.m_deadcrootp_to_fire = None
    o.m_deadcrootp_storage_to_fire = None
    o.m_deadcrootp_xfer_to_fire = None
    o.m_retransp_to_fire = None
    o.m_ppool_to_fire = None
    o.m_leafp_to_litter_fire = None
    o.m_leafp_storage_to_litter_fire = None
    o.m_leafp_xfer_to_litter_fire = None
    o.m_livestemp_to_litter_fire = None
    o.m_livestemp_storage_to_litter_fire = None
    o.m_livestemp_xfer_to_litter_fire = None
    o.m_livestemp_to_deadstemp_fire = None
    o.m_deadstemp_to_litter_fire = None
    o.m_deadstemp_storage_to_litter_fire = None
    o.m_deadstemp_xfer_to_litter_fire = None
    o.m_frootp_to_litter_fire = None
    o.m_frootp_storage_to_litter_fire = None
    o.m_frootp_xfer_to_litter_fire = None
    o.m_livecrootp_to_litter_fire = None
    o.m_livecrootp_storage_to_litter_fire = None
    o.m_livecrootp_xfer_to_litter_fire = None
    o.m_livecrootp_to_deadcrootp_fire = None
    o.m_deadcrootp_to_litter_fire = None
    o.m_deadcrootp_storage_to_litter_fire = None
    o.m_deadcrootp_xfer_to_litter_fire = None
    o.m_retransp_to_litter_fire = None
    o.m_ppool_to_litter_fire = None
    o.fire_ploss = None
    o.grainp_xfer_to_grainp = None
    o.leafp_xfer_to_leafp = None
    o.frootp_xfer_to_frootp = None
    o.livestemp_xfer_to_livestemp = None
    o.deadstemp_xfer_to_deadstemp = None
    o.livecrootp_xfer_to_livecrootp = None
    o.deadcrootp_xfer_to_deadcrootp = None
    o.livestemp_to_litter = None
    o.grainp_to_food = None
    o.leafp_to_litter = None
    o.leafp_to_retransp = None
    o.frootp_to_retransp = None
    o.frootp_to_litter = None
    o.retransp_to_ppool = None
    o.sminp_to_ppool = None
    o.ppool_to_grainp = None
    o.ppool_to_grainp_storage = None
    o.ppool_to_leafp = None
    o.ppool_to_leafp_storage = None
    o.ppool_to_frootp = None
    o.ppool_to_frootp_storage = None
    o.ppool_to_livestemp = None
    o.ppool_to_livestemp_storage = None
    o.ppool_to_deadstemp = None
    o.ppool_to_deadstemp_storage = None
    o.ppool_to_livecrootp = None
    o.ppool_to_livecrootp_storage = None
    o.ppool_to_deadcrootp = None
    o.ppool_to_deadcrootp_storage = None
    o.grainp_storage_to_xfer = None
    o.leafp_storage_to_xfer = None
    o.frootp_storage_to_xfer = None
    o.livestemp_storage_to_xfer = None
    o.deadstemp_storage_to_xfer = None
    o.livecrootp_storage_to_xfer = None
    o.deadcrootp_storage_to_xfer = None
    o.fert_p = None
    o.fert_p_counter = None
    o.livestemp_to_deadstemp = None
    o.livestemp_to_retransp = None
    o.livecrootp_to_deadcrootp = None
    o.livecrootp_to_retransp = None
    o.pdeploy = None
    o.wood_harvestp = None
    o.biochem_pmin_to_plant = None
    o.crop_seedp_to_leaf = None
    o.dwt_seedp_to_leaf = None
    o.dwt_seedp_to_deadstem = None
    o.dwt_conv_pflux = None
    o.dwt_prod10p_gain = None
    o.dwt_prod100p_gain = None
    o.dwt_crop_productp_gain = None
    o.dwt_seedp_to_ppool = None
    o.plant_pdemand = None
    o.avail_retransp = None
    o.plant_palloc = None
    o.sminp_to_plant = None
    o.sminp_to_plant_trans = None
    o.plant_pdemand_vr = None
    o.prev_leafp_to_litter = None
    o.prev_frootp_to_litter = None
    o.supplement_to_plantp = None
    o.gap_ploss_litter = None
    o.fire_ploss_litter = None
    o.hrv_ploss_litter = None
    o.sen_ploss_litter = None
    return o

def _make_f2hmap_type():
    """factory for type(f2hmap_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fcolumn = None
    o.hsites = None
    return o

def _make_hlm_fates_interface_type():
    """factory for type(hlm_fates_interface_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fates = None
    o.f2hmap = None
    o.fates_restart = None
    o.fates_fire_data_method = None
    o.fates_seed = None
    return o

def _make_ch4paramstype():
    """factory for type(ch4paramstype) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.q10ch4 = 0.0
    o.q10ch4base = 0.0
    o.f_ch4 = 0.0
    o.rootlitfrac = 0.0
    o.cnscalefactor = 0.0
    o.redoxlag = 0.0
    o.lake_decomp_fact = 0.0
    o.redoxlag_vertical = 0.0
    o.phmax = 0.0
    o.phmin = 0.0
    o.oxinhib = 0.0
    o.vmax_ch4_oxid = 0.0
    o.k_m = 0.0
    o.q10_ch4oxid = 0.0
    o.smp_crit = 0.0
    o.k_m_o2 = 0.0
    o.k_m_unsat = 0.0
    o.vmax_oxid_unsat = 0.0
    o.aereoxid = 0.0
    o.scale_factor_aere = 0.0
    o.nongrassporosratio = 0.0
    o.unsat_aere_ratio = 0.0
    o.porosmin = 0.0
    o.vgc_max = 0.0
    o.satpow = 0.0
    o.scale_factor_gasdiff = 0.0
    o.scale_factor_liqdiff = 0.0
    o.capthick = 0.0
    o.f_sat = 0.0
    o.qflxlagd = 0.0
    o.highlatfact = 0.0
    o.q10lakebase = 0.0
    o.atmch4 = 0.0
    o.rob = 0.0
    return o

def _make_ch4_type():
    """factory for type(ch4_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.ch4_prod_depth_sat_col = None
    o.ch4_prod_depth_unsat_col = None
    o.ch4_prod_depth_lake_col = None
    o.ch4_oxid_depth_sat_col = None
    o.ch4_oxid_depth_unsat_col = None
    o.ch4_oxid_depth_lake_col = None
    o.ch4_aere_depth_sat_col = None
    o.ch4_aere_depth_unsat_col = None
    o.ch4_tran_depth_sat_col = None
    o.ch4_tran_depth_unsat_col = None
    o.ch4_ebul_depth_sat_col = None
    o.ch4_ebul_depth_unsat_col = None
    o.ch4_ebul_total_sat_col = None
    o.ch4_ebul_total_unsat_col = None
    o.ch4_surf_aere_sat_col = None
    o.ch4_surf_aere_unsat_col = None
    o.ch4_surf_ebul_sat_col = None
    o.ch4_surf_ebul_unsat_col = None
    o.ch4_surf_ebul_lake_col = None
    o.o2_oxid_depth_sat_col = None
    o.o2_oxid_depth_unsat_col = None
    o.o2_aere_depth_sat_col = None
    o.o2_aere_depth_unsat_col = None
    o.co2_decomp_depth_sat_col = None
    o.co2_decomp_depth_unsat_col = None
    o.co2_oxid_depth_sat_col = None
    o.co2_oxid_depth_unsat_col = None
    o.conc_o2_lake_col = None
    o.conc_ch4_sat_col = None
    o.conc_ch4_unsat_col = None
    o.conc_ch4_lake_col = None
    o.ch4_surf_diff_sat_col = None
    o.ch4_surf_diff_unsat_col = None
    o.ch4_surf_diff_lake_col = None
    o.ch4_dfsat_flux_col = None
    o.zwt_ch4_unsat_col = None
    o.fsat_bef_col = None
    o.lake_soilc_col = None
    o.totcolch4_col = None
    o.annsum_counter_col = None
    o.tempavg_somhr_col = None
    o.annavg_somhr_col = None
    o.tempavg_finrw_col = None
    o.annavg_finrw_col = None
    o.sif_col = None
    o.ch4stress_unsat_col = None
    o.ch4stress_sat_col = None
    o.qflx_surf_lag_col = None
    o.finundated_lag_col = None
    o.layer_sat_lag_col = None
    o.zwt0_col = None
    o.f0_col = None
    o.p3_col = None
    o.ph_col = None
    o.c_atm_grc = None
    o.ch4co2f_grc = None
    o.ch4prodg_grc = None
    o.finundated_col = None
    o.o2stress_unsat_col = None
    o.o2stress_sat_col = None
    o.conc_o2_sat_col = None
    o.conc_o2_unsat_col = None
    o.o2_decomp_depth_sat_col = None
    o.o2_decomp_depth_unsat_col = None
    o.ch4_surf_flux_tot_col = None
    o.grnd_ch4_cond_patch = None
    o.grnd_ch4_cond_col = None
    return o

rgasm = None  # module state (float64), set by init
ch4paramsinst = _make_ch4paramstype()  # module state (UNKNOWN(TYPE(CH4PARAMSTYPE))), set by init

def init(this, bounds, cellorg_col):
    """L207-L219 subroutine (machine-translated)."""
    # B001 <- L213-L213 AGENT_QUEUE: type-bound call this%initallocate with arguments
    raise NotImplementedError('type-bound call this%initallocate with arguments')  # B001
    # B002 <- L214-L217 AGENT_QUEUE: type-bound call this%inithistory with arguments
    raise NotImplementedError('type-bound call this%inithistory with arguments')  # B002
    return

def initallocate(this, bounds):
    """L222-L316 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    begg = 0
    endg = 0
    # B001 <- L241-L241
    begp = _f_int(bounds.begp)
    # B002 <- L241-L241
    endp = _f_int(bounds.endp)
    # B003 <- L242-L242
    begc = _f_int(bounds.begc)
    # B004 <- L242-L242
    endc = _f_int(bounds.endc)
    # B005 <- L243-L243
    begg = _f_int(bounds.begg)
    # B006 <- L243-L243
    endg = _f_int(bounds.endg)
    # B007 <- L245-L245
    this.ch4_prod_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B008 <- L245-L245
    this.ch4_prod_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B009 <- L246-L246
    this.ch4_prod_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B010 <- L246-L246
    this.ch4_prod_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B011 <- L247-L247
    this.ch4_prod_depth_lake_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B012 <- L247-L247
    this.ch4_prod_depth_lake_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B013 <- L248-L248
    this.ch4_oxid_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B014 <- L248-L248
    this.ch4_oxid_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B015 <- L249-L249
    this.ch4_oxid_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B016 <- L249-L249
    this.ch4_oxid_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B017 <- L250-L250
    this.ch4_oxid_depth_lake_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B018 <- L250-L250
    this.ch4_oxid_depth_lake_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B019 <- L251-L251
    this.o2_oxid_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B020 <- L251-L251
    this.o2_oxid_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B021 <- L252-L252
    this.o2_oxid_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B022 <- L252-L252
    this.o2_oxid_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B023 <- L253-L253
    this.o2_aere_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B024 <- L253-L253
    this.o2_aere_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B025 <- L254-L254
    this.o2_aere_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B026 <- L254-L254
    this.o2_aere_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B027 <- L255-L255
    this.co2_decomp_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B028 <- L255-L255
    this.co2_decomp_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B029 <- L256-L256
    this.co2_decomp_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B030 <- L256-L256
    this.co2_decomp_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B031 <- L257-L257
    this.co2_oxid_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B032 <- L257-L257
    this.co2_oxid_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B033 <- L258-L258
    this.co2_oxid_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B034 <- L258-L258
    this.co2_oxid_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B035 <- L259-L259
    this.ch4_aere_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B036 <- L259-L259
    this.ch4_aere_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B037 <- L260-L260
    this.ch4_aere_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B038 <- L260-L260
    this.ch4_aere_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B039 <- L261-L261
    this.ch4_tran_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B040 <- L261-L261
    this.ch4_tran_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B041 <- L262-L262
    this.ch4_tran_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B042 <- L262-L262
    this.ch4_tran_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B043 <- L263-L263
    this.ch4_surf_aere_sat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L263-L263
    this.ch4_surf_aere_sat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B045 <- L264-L264
    this.ch4_surf_aere_unsat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L264-L264
    this.ch4_surf_aere_unsat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B047 <- L265-L265
    this.ch4_ebul_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B048 <- L265-L265
    this.ch4_ebul_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B049 <- L266-L266
    this.ch4_ebul_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B050 <- L266-L266
    this.ch4_ebul_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B051 <- L267-L267
    this.ch4_ebul_total_sat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L267-L267
    this.ch4_ebul_total_sat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B053 <- L268-L268
    this.ch4_ebul_total_unsat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L268-L268
    this.ch4_ebul_total_unsat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B055 <- L269-L269
    this.ch4_surf_ebul_sat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L269-L269
    this.ch4_surf_ebul_sat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B057 <- L270-L270
    this.ch4_surf_ebul_unsat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L270-L270
    this.ch4_surf_ebul_unsat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B059 <- L271-L271
    this.ch4_surf_ebul_lake_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L271-L271
    this.ch4_surf_ebul_lake_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B061 <- L272-L272
    this.conc_ch4_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B062 <- L272-L272
    this.conc_ch4_sat_col[:, :] = SPVAL
    # B063 <- L273-L273
    this.conc_ch4_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B064 <- L273-L273
    this.conc_ch4_unsat_col[:, :] = SPVAL
    # B065 <- L274-L274
    this.conc_ch4_lake_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B066 <- L274-L274
    this.conc_ch4_lake_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B067 <- L275-L275
    this.ch4_surf_diff_sat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L275-L275
    this.ch4_surf_diff_sat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B069 <- L276-L276
    this.ch4_surf_diff_unsat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L276-L276
    this.ch4_surf_diff_unsat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B071 <- L277-L277
    this.ch4_surf_diff_lake_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L277-L277
    this.ch4_surf_diff_lake_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B073 <- L278-L278
    this.conc_o2_lake_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B074 <- L278-L278
    this.conc_o2_lake_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B075 <- L279-L279
    this.ch4_dfsat_flux_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B076 <- L279-L279
    this.ch4_dfsat_flux_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B077 <- L280-L280
    this.zwt_ch4_unsat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B078 <- L280-L280
    this.zwt_ch4_unsat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B079 <- L281-L281
    this.fsat_bef_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B080 <- L281-L281
    this.fsat_bef_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B081 <- L282-L282
    this.lake_soilc_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B082 <- L282-L282
    this.lake_soilc_col[:, :] = SPVAL
    # B083 <- L283-L283
    this.totcolch4_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L283-L283
    this.totcolch4_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B085 <- L284-L284
    this.annsum_counter_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L284-L284
    this.annsum_counter_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B087 <- L285-L285
    this.tempavg_somhr_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L285-L285
    this.tempavg_somhr_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B089 <- L286-L286
    this.annavg_somhr_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L286-L286
    this.annavg_somhr_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B091 <- L287-L287
    this.tempavg_finrw_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L287-L287
    this.tempavg_finrw_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B093 <- L288-L288
    this.annavg_finrw_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L288-L288
    this.annavg_finrw_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B095 <- L289-L289
    this.sif_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B096 <- L289-L289
    this.sif_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B097 <- L290-L290
    this.ch4stress_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B098 <- L290-L290
    this.ch4stress_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B099 <- L291-L291
    this.ch4stress_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B100 <- L291-L291
    this.ch4stress_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B101 <- L292-L292
    this.qflx_surf_lag_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L292-L292
    this.qflx_surf_lag_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B103 <- L293-L293
    this.finundated_lag_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L293-L293
    this.finundated_lag_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B105 <- L294-L294
    this.layer_sat_lag_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B106 <- L294-L294
    this.layer_sat_lag_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B107 <- L295-L295
    this.zwt0_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L295-L295
    this.zwt0_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B109 <- L296-L296
    this.f0_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L296-L296
    this.f0_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B111 <- L297-L297
    this.p3_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L297-L297
    this.p3_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B113 <- L298-L298
    this.ph_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L298-L298
    this.ph_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B115 <- L299-L299
    this.ch4_surf_flux_tot_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L299-L299
    this.ch4_surf_flux_tot_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B117 <- L301-L301
    this.c_atm_grc = np.zeros(((endg) - (begg) + 1, NGASES), dtype=np.float64)
    # B118 <- L301-L301
    this.c_atm_grc[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B119 <- L302-L302
    this.ch4co2f_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B120 <- L302-L302
    this.ch4co2f_grc[:] = _shr_infnan_mod.shr_infnan_nan
    # B121 <- L303-L303
    this.ch4prodg_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B122 <- L303-L303
    this.ch4prodg_grc[:] = _shr_infnan_mod.shr_infnan_nan
    # B123 <- L305-L305
    this.finundated_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L305-L305
    this.finundated_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B125 <- L306-L306
    this.o2stress_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B126 <- L306-L306
    this.o2stress_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B127 <- L307-L307
    this.o2stress_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B128 <- L307-L307
    this.o2stress_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B129 <- L308-L308
    this.conc_o2_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B130 <- L308-L308
    this.conc_o2_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B131 <- L309-L309
    this.conc_o2_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B132 <- L309-L309
    this.conc_o2_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B133 <- L310-L310
    this.o2_decomp_depth_sat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B134 <- L310-L310
    this.o2_decomp_depth_sat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B135 <- L311-L311
    this.o2_decomp_depth_unsat_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B136 <- L311-L311
    this.o2_decomp_depth_unsat_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B137 <- L313-L313
    this.grnd_ch4_cond_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B138 <- L313-L313
    this.grnd_ch4_cond_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B139 <- L314-L314
    this.grnd_ch4_cond_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B140 <- L314-L314
    this.grnd_ch4_cond_col[:] = _shr_infnan_mod.shr_infnan_nan
    return

def inithistory(this, bounds):
    """L319-L660 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    vr_suffix = ''
    active = ''
    begc = 0
    endc = 0
    begg = 0
    endg = 0
    # B001 <- L338-L338
    begc = _f_int(bounds.begc)
    # B002 <- L338-L338
    endc = _f_int(bounds.endc)
    # B003 <- L339-L339
    begg = _f_int(bounds.begg)
    # B004 <- L339-L339
    endg = _f_int(bounds.endg)
    # B005 <- L341-L345
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B006 <- L347-L351
    if _elm_varctl.hist_wrtch4diag:
        active = 'active'
    else:
        active = 'inactive'
    # B007 <- L353-L353
    this.finundated_col[begc - 1:endc] = SPVAL
    # B008 <- L354-L356
    pass  # hist_addfld1d (infra stub)
    # B009 <- L358-L358
    this.finundated_lag_col[begc - 1:endc] = SPVAL
    # B010 <- L359-L361
    pass  # hist_addfld1d (infra stub)
    # B011 <- L363-L363
    this.ch4_surf_diff_sat_col[begc - 1:endc] = SPVAL
    # B012 <- L364-L366
    pass  # hist_addfld1d (infra stub)
    # B013 <- L368-L368
    this.ch4_surf_diff_unsat_col[begc - 1:endc] = SPVAL
    # B014 <- L369-L371
    pass  # hist_addfld1d (infra stub)
    # B015 <- L373-L373
    this.ch4_ebul_total_sat_col[begc - 1:endc] = SPVAL
    # B016 <- L374-L376
    pass  # hist_addfld1d (infra stub)
    # B017 <- L378-L378
    this.ch4_ebul_total_unsat_col[begc - 1:endc] = SPVAL
    # B018 <- L379-L381
    pass  # hist_addfld1d (infra stub)
    # B019 <- L383-L383
    this.ch4_surf_ebul_sat_col[begc - 1:endc] = SPVAL
    # B020 <- L384-L386
    pass  # hist_addfld1d (infra stub)
    # B021 <- L388-L388
    this.ch4_surf_ebul_unsat_col[begc - 1:endc] = SPVAL
    # B022 <- L389-L391
    pass  # hist_addfld1d (infra stub)
    # B023 <- L393-L393
    this.ch4_surf_aere_sat_col[begc - 1:endc] = SPVAL
    # B024 <- L394-L396
    pass  # hist_addfld1d (infra stub)
    # B025 <- L398-L398
    this.ch4_surf_aere_unsat_col[begc - 1:endc] = SPVAL
    # B026 <- L399-L401
    pass  # hist_addfld1d (infra stub)
    # B027 <- L403-L403
    this.totcolch4_col[begc - 1:endc] = SPVAL
    # B028 <- L404-L406
    pass  # hist_addfld1d (infra stub)
    # B029 <- L408-L408
    this.conc_ch4_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
    # B030 <- L409-L411
    pass  # hist_addfld2d (infra stub)
    # B031 <- L413-L413
    this.conc_ch4_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
    # B032 <- L414-L416
    pass  # hist_addfld2d (infra stub)
    # B033 <- L418-L423
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_prod_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B034 <- L425-L430
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_prod_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B035 <- L432-L437
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_oxid_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B036 <- L439-L444
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_oxid_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B037 <- L446-L452
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_aere_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B038 <- L454-L460
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_aere_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B039 <- L462-L467
    if _elm_varctl.hist_wrtch4diag:
        this.o2_aere_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B040 <- L469-L474
    if _elm_varctl.hist_wrtch4diag:
        this.o2_aere_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B041 <- L476-L480
    if _elm_varctl.hist_wrtch4diag:
        pass  # hist_addfld2d (infra stub)
    # B042 <- L482-L482
    this.o2_decomp_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
    # B043 <- L483-L492
    if _elm_varctl.hist_wrtch4diag:
        this.o2_decomp_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    else:
        pass  # hist_addfld2d (infra stub)
    # B044 <- L494-L499
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_tran_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B045 <- L501-L506
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_tran_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B046 <- L508-L513
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_ebul_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B047 <- L515-L520
    if _elm_varctl.hist_wrtch4diag:
        this.ch4_ebul_depth_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B048 <- L522-L527
    if _elm_varctl.hist_wrtch4diag:
        this.o2stress_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B049 <- L529-L534
    if _elm_varctl.hist_wrtch4diag:
        this.o2stress_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B050 <- L536-L541
    if _elm_varctl.hist_wrtch4diag:
        this.ch4stress_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B051 <- L543-L548
    if _elm_varctl.hist_wrtch4diag:
        this.ch4stress_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B052 <- L550-L555
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.ch4_prod_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B053 <- L557-L562
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.conc_ch4_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B054 <- L564-L569
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.conc_o2_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B055 <- L571-L576
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.ch4_surf_diff_sat_col[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B056 <- L578-L583
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.ch4_surf_ebul_sat_col[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B057 <- L585-L590
    if (_elm_varctl.hist_wrtch4diag and _ch4varcon.allowlakeprod):
        this.ch4_oxid_depth_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B058 <- L592-L597
    if _elm_varctl.hist_wrtch4diag:
        this.layer_sat_lag_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B059 <- L599-L604
    if _elm_varctl.hist_wrtch4diag:
        this.annavg_finrw_col[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B060 <- L606-L611
    if _elm_varctl.hist_wrtch4diag:
        this.sif_col[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B061 <- L613-L613
    this.conc_o2_sat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
    # B062 <- L614-L616
    pass  # hist_addfld2d (infra stub)
    # B063 <- L618-L618
    this.conc_o2_unsat_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
    # B064 <- L619-L621
    pass  # hist_addfld2d (infra stub)
    # B065 <- L623-L623
    this.ch4co2f_grc[begg - 1:endg] = SPVAL
    # B066 <- L624-L626
    pass  # hist_addfld1d (infra stub)
    # B067 <- L628-L628
    this.ch4prodg_grc[begg - 1:endg] = SPVAL
    # B068 <- L629-L631
    pass  # hist_addfld1d (infra stub)
    # B069 <- L633-L633
    this.ch4_dfsat_flux_col[begc - 1:endc] = SPVAL
    # B070 <- L634-L636
    pass  # hist_addfld1d (infra stub)
    # B071 <- L638-L638
    this.zwt_ch4_unsat_col[begc - 1:endc] = SPVAL
    # B072 <- L639-L641
    pass  # hist_addfld1d (infra stub)
    # B073 <- L643-L643
    this.qflx_surf_lag_col[begc - 1:endc] = SPVAL
    # B074 <- L644-L646
    pass  # hist_addfld1d (infra stub)
    # B075 <- L648-L653
    if _ch4varcon.allowlakeprod:
        this.lake_soilc_col[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B076 <- L655-L655
    this.grnd_ch4_cond_col[begc - 1:endc] = SPVAL
    # B077 <- L656-L658
    pass  # hist_addfld1d (infra stub)
    return

def initcold(this, bounds, cellorg_col):
    """L663-L941 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    j = 0
    g = 0
    l = 0
    c = 0
    p = 0
    t = 0
    ti = 0
    topi = 0
    ncid = _new_derived()
    zwt0_in = None
    f0_in = None
    p3_in = None
    ph_in = None
    readvar = False
    locfn = ''
    # B001 <- L707-L707
    zwt0_in = np.zeros(((bounds.endg) - (bounds.begg) + 1, _topo.max_topounits), dtype=np.float64)
    # B002 <- L708-L708
    f0_in = np.zeros(((bounds.endg) - (bounds.begg) + 1, _topo.max_topounits), dtype=np.float64)
    # B003 <- L709-L709
    p3_in = np.zeros(((bounds.endg) - (bounds.begg) + 1, _topo.max_topounits), dtype=np.float64)
    # B004 <- L710-L710
    if _ch4varcon.usephfact:
        ph_in = np.zeros(((bounds.endg) - (bounds.begg) + 1, _topo.max_topounits), dtype=np.float64)
    # B005 <- L714-L732
    if (not _ch4varcon.fin_use_fsat):
        raise NotImplementedError('getfil: procedure of a stubbed module, not ported')
        pass  # ncd_pio_openfile (infra stub)
        pass  # ncd_io (infra stub)
        if (not readvar):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readvar):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readvar):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B006 <- L735-L741
    if _ch4varcon.usephfact:
        pass  # ncd_io (infra stub)
        if (not readvar):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B007 <- L743-L755
    for c in range(bounds.begc, bounds.endc + 1):
        g = _columntype.col_pp.gridcell[c - 1]
        t = _columntype.col_pp.topounit[c - 1]
        topi = _gri.grc_pp.topi[g - 1]
        ti = ((t - topi) + 1)
        if (not _ch4varcon.fin_use_fsat):
            this.zwt0_col[c - 1] = zwt0_in[(g) - (bounds.begg), ti - 1]
            this.f0_col[c - 1] = f0_in[(g) - (bounds.begg), ti - 1]
            this.p3_col[c - 1] = p3_in[(g) - (bounds.begg), ti - 1]
        if _ch4varcon.usephfact:
            this.ph_col[c - 1] = ph_in[(g) - (bounds.begg), ti - 1]
    # B008 <- L757-L757
    zwt0_in = None
    f0_in = None
    p3_in = None
    # B009 <- L758-L758
    if _ch4varcon.usephfact:
        ph_in = None
    # B010 <- L764-L764
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
    # B011 <- L766-L939
    for c in range(bounds.begc, bounds.endc + 1):
        this.fsat_bef_col[c - 1] = SPVAL
        this.annsum_counter_col[c - 1] = SPVAL
        this.totcolch4_col[c - 1] = SPVAL
        this.annavg_somhr_col[c - 1] = SPVAL
        this.annavg_finrw_col[c - 1] = SPVAL
        this.qflx_surf_lag_col[c - 1] = SPVAL
        this.finundated_lag_col[c - 1] = SPVAL
        this.layer_sat_lag_col[c - 1, :] = SPVAL
        this.conc_ch4_sat_col[c - 1, :] = SPVAL
        this.conc_ch4_unsat_col[c - 1, :] = SPVAL
        this.conc_o2_sat_col[c - 1, :] = SPVAL
        this.conc_o2_unsat_col[c - 1, :] = SPVAL
        this.o2stress_sat_col[c - 1, :] = SPVAL
        this.o2stress_unsat_col[c - 1, :] = SPVAL
        this.ch4stress_sat_col[c - 1, :] = SPVAL
        this.ch4stress_unsat_col[c - 1, :] = SPVAL
        this.lake_soilc_col[c - 1, :] = SPVAL
        this.o2_decomp_depth_unsat_col[c - 1, :] = SPVAL
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.conc_ch4_sat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.conc_ch4_unsat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.conc_o2_sat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.conc_o2_unsat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.o2stress_sat_col[c - 1, 0:_elm_varpar.nlevsoi] = 1.0
            this.o2stress_unsat_col[c - 1, 0:_elm_varpar.nlevsoi] = 1.0
            this.layer_sat_lag_col[c - 1, 0:_elm_varpar.nlevsoi] = 1.0
            this.qflx_surf_lag_col[c - 1] = 0.0
            this.finundated_lag_col[c - 1] = 0.0
            this.finundated_col[c - 1] = 0.0
        elif _columntype.col_pp.is_lake[c - 1]:
            this.conc_ch4_sat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.conc_o2_sat_col[c - 1, 0:_elm_varpar.nlevsoi] = 0.0
            this.lake_soilc_col[c - 1, 0:_elm_varpar.nlevsoi] = (F_580P * cellorg_col[(c) - (bounds.begc), 0:_elm_varpar.nlevsoi])
        this.conc_ch4_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.conc_ch4_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.conc_o2_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.conc_o2_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.lake_soilc_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2stress_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 1.0
        this.o2stress_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 1.0
        this.layer_sat_lag_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 1.0
        this.ch4_prod_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_prod_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_prod_depth_lake_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_oxid_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_oxid_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_oxid_depth_lake_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_oxid_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_oxid_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_decomp_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_decomp_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_aere_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.o2_aere_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.co2_decomp_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.co2_decomp_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.co2_oxid_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.co2_oxid_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_aere_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_aere_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_tran_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_tran_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_ebul_depth_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4_ebul_depth_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.conc_ch4_lake_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.conc_o2_lake_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4stress_unsat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        this.ch4stress_sat_col[c - 1, (_elm_varpar.nlevsoi + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.conc_ch4_lake_col[c - 1, :] = SPVAL
            this.conc_o2_lake_col[c - 1, :] = SPVAL
            this.ch4_surf_diff_lake_col[c - 1] = SPVAL
            this.ch4_surf_ebul_lake_col[c - 1] = SPVAL
            this.ch4_prod_depth_lake_col[c - 1, :] = SPVAL
            this.ch4_oxid_depth_lake_col[c - 1, :] = SPVAL
        elif (_columntype.col_pp.is_lake[c - 1] and _ch4varcon.allowlakeprod):
            this.ch4_prod_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.o2_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.o2_decomp_depth_unsat_col[c - 1, :] = SPVAL
            this.o2_aere_depth_unsat_col[c - 1, :] = SPVAL
            this.co2_decomp_depth_unsat_col[c - 1, :] = SPVAL
            this.co2_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_aere_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_tran_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_surf_aere_unsat_col[c - 1] = SPVAL
            this.ch4_ebul_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_ebul_total_unsat_col[c - 1] = SPVAL
            this.ch4_surf_ebul_unsat_col[c - 1] = SPVAL
            this.ch4_surf_diff_unsat_col[c - 1] = SPVAL
            this.ch4_dfsat_flux_col[c - 1] = SPVAL
            this.zwt_ch4_unsat_col[c - 1] = SPVAL
            this.sif_col[c - 1] = SPVAL
            this.o2stress_unsat_col[c - 1, :] = SPVAL
            this.ch4stress_unsat_col[c - 1, :] = SPVAL
            this.finundated_col[c - 1] = SPVAL
        else:
            this.ch4_prod_depth_sat_col[c - 1, :] = SPVAL
            this.ch4_prod_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_prod_depth_lake_col[c - 1, :] = SPVAL
            this.ch4_oxid_depth_sat_col[c - 1, :] = SPVAL
            this.ch4_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_oxid_depth_lake_col[c - 1, :] = SPVAL
            this.o2_oxid_depth_sat_col[c - 1, :] = SPVAL
            this.o2_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.o2_decomp_depth_sat_col[c - 1, :] = SPVAL
            this.o2_decomp_depth_unsat_col[c - 1, :] = SPVAL
            this.o2_aere_depth_sat_col[c - 1, :] = SPVAL
            this.o2_aere_depth_unsat_col[c - 1, :] = SPVAL
            this.co2_decomp_depth_sat_col[c - 1, :] = SPVAL
            this.co2_decomp_depth_unsat_col[c - 1, :] = SPVAL
            this.co2_oxid_depth_sat_col[c - 1, :] = SPVAL
            this.co2_oxid_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_aere_depth_sat_col[c - 1, :] = SPVAL
            this.ch4_aere_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_tran_depth_sat_col[c - 1, :] = SPVAL
            this.ch4_tran_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_surf_aere_sat_col[c - 1] = SPVAL
            this.ch4_surf_aere_unsat_col[c - 1] = SPVAL
            this.ch4_ebul_depth_sat_col[c - 1, :] = SPVAL
            this.ch4_ebul_depth_unsat_col[c - 1, :] = SPVAL
            this.ch4_ebul_total_sat_col[c - 1] = SPVAL
            this.ch4_ebul_total_unsat_col[c - 1] = SPVAL
            this.ch4_surf_ebul_sat_col[c - 1] = SPVAL
            this.ch4_surf_ebul_unsat_col[c - 1] = SPVAL
            this.ch4_surf_ebul_lake_col[c - 1] = SPVAL
            this.ch4_surf_diff_sat_col[c - 1] = SPVAL
            this.ch4_surf_diff_unsat_col[c - 1] = SPVAL
            this.ch4_surf_diff_lake_col[c - 1] = SPVAL
            this.ch4_dfsat_flux_col[c - 1] = SPVAL
            this.zwt_ch4_unsat_col[c - 1] = SPVAL
            this.conc_ch4_lake_col[c - 1, :] = SPVAL
            this.conc_o2_lake_col[c - 1, :] = SPVAL
            this.sif_col[c - 1] = SPVAL
            this.o2stress_unsat_col[c - 1, :] = SPVAL
            this.o2stress_sat_col[c - 1, :] = SPVAL
            this.ch4stress_unsat_col[c - 1, :] = SPVAL
            this.ch4stress_sat_col[c - 1, :] = SPVAL
            this.finundated_col[c - 1] = SPVAL
            this.grnd_ch4_cond_col[c - 1] = SPVAL
            this.totcolch4_col[c - 1] = 0.0
    return

def restart(this, bounds, ncid, flag):
    """L944-L1055 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L965-L968
    pass  # restartvar (infra stub)
    # B002 <- L970-L973
    pass  # restartvar (infra stub)
    # B003 <- L975-L978
    pass  # restartvar (infra stub)
    # B004 <- L980-L983
    pass  # restartvar (infra stub)
    # B005 <- L985-L988
    pass  # restartvar (infra stub)
    # B006 <- L990-L993
    pass  # restartvar (infra stub)
    # B007 <- L995-L998
    pass  # restartvar (infra stub)
    # B008 <- L1000-L1003
    pass  # restartvar (infra stub)
    # B009 <- L1005-L1008
    pass  # restartvar (infra stub)
    # B010 <- L1010-L1013
    pass  # restartvar (infra stub)
    # B011 <- L1015-L1018
    pass  # restartvar (infra stub)
    # B012 <- L1020-L1023
    pass  # restartvar (infra stub)
    # B013 <- L1025-L1028
    pass  # restartvar (infra stub)
    # B014 <- L1030-L1033
    pass  # restartvar (infra stub)
    # B015 <- L1035-L1038
    pass  # restartvar (infra stub)
    # B016 <- L1040-L1043
    pass  # restartvar (infra stub)
    # B017 <- L1045-L1048
    pass  # restartvar (infra stub)
    # B018 <- L1050-L1053
    pass  # restartvar (infra stub)
    return ncid

def readch4params(ncid):
    """L1058-L1301 subroutine (machine-translated)."""
    global ch4paramsinst
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = ''
    errcode = ''
    readv = False
    tempr = 0.0
    tstring = ''
    # B001 <- L1078-L1078
    ch4paramsinst.q10ch4 = _new_derived()
    # B002 <- L1079-L1079
    ch4paramsinst.q10ch4base = _new_derived()
    # B003 <- L1080-L1080
    ch4paramsinst.f_ch4 = _new_derived()
    # B004 <- L1081-L1081
    ch4paramsinst.rootlitfrac = _new_derived()
    # B005 <- L1082-L1082
    ch4paramsinst.cnscalefactor = _new_derived()
    # B006 <- L1083-L1083
    ch4paramsinst.redoxlag = _new_derived()
    # B007 <- L1084-L1084
    ch4paramsinst.lake_decomp_fact = _new_derived()
    # B008 <- L1085-L1085
    ch4paramsinst.redoxlag_vertical = _new_derived()
    # B009 <- L1086-L1086
    ch4paramsinst.phmax = _new_derived()
    # B010 <- L1087-L1087
    ch4paramsinst.phmin = _new_derived()
    # B011 <- L1088-L1088
    ch4paramsinst.oxinhib = _new_derived()
    # B012 <- L1089-L1089
    ch4paramsinst.vmax_ch4_oxid = _new_derived()
    # B013 <- L1090-L1090
    ch4paramsinst.k_m = _new_derived()
    # B014 <- L1091-L1091
    ch4paramsinst.q10_ch4oxid = _new_derived()
    # B015 <- L1092-L1092
    ch4paramsinst.smp_crit = _new_derived()
    # B016 <- L1093-L1093
    ch4paramsinst.k_m_o2 = _new_derived()
    # B017 <- L1094-L1094
    ch4paramsinst.k_m_unsat = _new_derived()
    # B018 <- L1095-L1095
    ch4paramsinst.vmax_oxid_unsat = _new_derived()
    # B019 <- L1096-L1096
    ch4paramsinst.aereoxid = _new_derived()
    # B020 <- L1097-L1097
    ch4paramsinst.scale_factor_aere = _new_derived()
    # B021 <- L1098-L1098
    ch4paramsinst.nongrassporosratio = _new_derived()
    # B022 <- L1099-L1099
    ch4paramsinst.unsat_aere_ratio = _new_derived()
    # B023 <- L1100-L1100
    ch4paramsinst.porosmin = _new_derived()
    # B024 <- L1101-L1101
    ch4paramsinst.vgc_max = _new_derived()
    # B025 <- L1102-L1102
    ch4paramsinst.satpow = _new_derived()
    # B026 <- L1103-L1103
    ch4paramsinst.scale_factor_gasdiff = _new_derived()
    # B027 <- L1104-L1104
    ch4paramsinst.scale_factor_liqdiff = _new_derived()
    # B028 <- L1105-L1105
    ch4paramsinst.capthick = _new_derived()
    # B029 <- L1106-L1106
    ch4paramsinst.f_sat = _new_derived()
    # B030 <- L1107-L1107
    ch4paramsinst.qflxlagd = _new_derived()
    # B031 <- L1108-L1108
    ch4paramsinst.highlatfact = _new_derived()
    # B032 <- L1109-L1109
    ch4paramsinst.q10lakebase = _new_derived()
    # B033 <- L1110-L1110
    ch4paramsinst.atmch4 = _new_derived()
    # B034 <- L1111-L1111
    ch4paramsinst.rob = _new_derived()
    # B035 <- L1114-L1122
    if (not _ch4varcon.use_aereoxid_prog):
        tstring = 'aereoxid'
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        ch4paramsinst.aereoxid = tempr
    else:
        ch4paramsinst.aereoxid = _shr_infnan_mod.shr_infnan_nan
    # B036 <- L1124-L1124
    tstring = 'q10ch4'
    # B037 <- L1125-L1125
    pass  # ncd_io (infra stub)
    # B038 <- L1126-L1126
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B039 <- L1127-L1127
    ch4paramsinst.q10ch4 = tempr
    # B040 <- L1129-L1129
    tstring = 'q10ch4base'
    # B041 <- L1130-L1130
    pass  # ncd_io (infra stub)
    # B042 <- L1131-L1131
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B043 <- L1132-L1132
    ch4paramsinst.q10ch4base = tempr
    # B044 <- L1134-L1134
    tstring = 'f_ch4'
    # B045 <- L1135-L1135
    pass  # ncd_io (infra stub)
    # B046 <- L1136-L1136
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B047 <- L1137-L1137
    ch4paramsinst.f_ch4 = tempr
    # B048 <- L1139-L1139
    tstring = 'rootlitfrac'
    # B049 <- L1140-L1140
    pass  # ncd_io (infra stub)
    # B050 <- L1141-L1141
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B051 <- L1142-L1142
    ch4paramsinst.rootlitfrac = tempr
    # B052 <- L1144-L1144
    tstring = 'cnscalefactor'
    # B053 <- L1145-L1145
    pass  # ncd_io (infra stub)
    # B054 <- L1146-L1146
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B055 <- L1147-L1147
    ch4paramsinst.cnscalefactor = tempr
    # B056 <- L1149-L1149
    tstring = 'redoxlag'
    # B057 <- L1150-L1150
    pass  # ncd_io (infra stub)
    # B058 <- L1151-L1151
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B059 <- L1152-L1152
    ch4paramsinst.redoxlag = tempr
    # B060 <- L1154-L1154
    tstring = 'lake_decomp_fact'
    # B061 <- L1155-L1155
    pass  # ncd_io (infra stub)
    # B062 <- L1156-L1156
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B063 <- L1157-L1157
    ch4paramsinst.lake_decomp_fact = tempr
    # B064 <- L1159-L1159
    tstring = 'redoxlag_vertical'
    # B065 <- L1160-L1160
    pass  # ncd_io (infra stub)
    # B066 <- L1161-L1161
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B067 <- L1162-L1162
    ch4paramsinst.redoxlag_vertical = tempr
    # B068 <- L1164-L1164
    tstring = 'pHmax'
    # B069 <- L1165-L1165
    pass  # ncd_io (infra stub)
    # B070 <- L1166-L1166
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B071 <- L1167-L1167
    ch4paramsinst.phmax = tempr
    # B072 <- L1169-L1169
    tstring = 'pHmin'
    # B073 <- L1170-L1170
    pass  # ncd_io (infra stub)
    # B074 <- L1171-L1171
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B075 <- L1172-L1172
    ch4paramsinst.phmin = tempr
    # B076 <- L1174-L1174
    tstring = 'vmax_ch4_oxid'
    # B077 <- L1175-L1175
    pass  # ncd_io (infra stub)
    # B078 <- L1176-L1176
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B079 <- L1177-L1177
    ch4paramsinst.vmax_ch4_oxid = ((F_45PEM6 * F_1000P) / F_3600P)
    # B080 <- L1181-L1181
    tstring = 'oxinhib'
    # B081 <- L1182-L1182
    pass  # ncd_io (infra stub)
    # B082 <- L1183-L1183
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B083 <- L1184-L1184
    ch4paramsinst.oxinhib = tempr
    # B084 <- L1186-L1186
    tstring = 'k_m'
    # B085 <- L1187-L1187
    pass  # ncd_io (infra stub)
    # B086 <- L1188-L1188
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B087 <- L1189-L1189
    ch4paramsinst.k_m = (F_5PEM6 * F_1000P)
    # B088 <- L1193-L1193
    tstring = 'q10_ch4oxid'
    # B089 <- L1194-L1194
    pass  # ncd_io (infra stub)
    # B090 <- L1195-L1195
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B091 <- L1196-L1196
    ch4paramsinst.q10_ch4oxid = tempr
    # B092 <- L1198-L1198
    tstring = 'smp_crit'
    # B093 <- L1199-L1199
    pass  # ncd_io (infra stub)
    # B094 <- L1200-L1200
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B095 <- L1201-L1201
    ch4paramsinst.smp_crit = tempr
    # B096 <- L1203-L1203
    tstring = 'k_m_o2'
    # B097 <- L1204-L1204
    pass  # ncd_io (infra stub)
    # B098 <- L1205-L1205
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B099 <- L1206-L1206
    ch4paramsinst.k_m_o2 = (F_20PEM6 * F_1000P)
    # B100 <- L1210-L1210
    tstring = 'k_m_unsat'
    # B101 <- L1211-L1211
    pass  # ncd_io (infra stub)
    # B102 <- L1212-L1212
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B103 <- L1213-L1213
    ch4paramsinst.k_m_unsat = ((F_5PEM6 * F_1000P) / F_10P)
    # B104 <- L1217-L1217
    tstring = 'vmax_oxid_unsat'
    # B105 <- L1218-L1218
    pass  # ncd_io (infra stub)
    # B106 <- L1219-L1219
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B107 <- L1220-L1220
    ch4paramsinst.vmax_oxid_unsat = (((F_45PEM6 * F_1000P) / F_3600P) / F_10P)
    # B108 <- L1224-L1224
    tstring = 'scale_factor_aere'
    # B109 <- L1225-L1225
    pass  # ncd_io (infra stub)
    # B110 <- L1226-L1226
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B111 <- L1227-L1227
    ch4paramsinst.scale_factor_aere = tempr
    # B112 <- L1229-L1229
    tstring = 'nongrassporosratio'
    # B113 <- L1230-L1230
    pass  # ncd_io (infra stub)
    # B114 <- L1231-L1231
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B115 <- L1232-L1232
    ch4paramsinst.nongrassporosratio = tempr
    # B116 <- L1234-L1234
    tstring = 'unsat_aere_ratio'
    # B117 <- L1235-L1235
    pass  # ncd_io (infra stub)
    # B118 <- L1236-L1236
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B119 <- L1237-L1237
    ch4paramsinst.unsat_aere_ratio = (F_0P05 / F_0P3)
    # B120 <- L1241-L1241
    tstring = 'porosmin'
    # B121 <- L1242-L1242
    pass  # ncd_io (infra stub)
    # B122 <- L1243-L1243
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B123 <- L1244-L1244
    ch4paramsinst.porosmin = tempr
    # B124 <- L1246-L1246
    tstring = 'vgc_max'
    # B125 <- L1247-L1247
    pass  # ncd_io (infra stub)
    # B126 <- L1248-L1248
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B127 <- L1249-L1249
    ch4paramsinst.vgc_max = tempr
    # B128 <- L1251-L1251
    tstring = 'satpow'
    # B129 <- L1252-L1252
    pass  # ncd_io (infra stub)
    # B130 <- L1253-L1253
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B131 <- L1254-L1254
    ch4paramsinst.satpow = tempr
    # B132 <- L1256-L1256
    tstring = 'scale_factor_gasdiff'
    # B133 <- L1257-L1257
    pass  # ncd_io (infra stub)
    # B134 <- L1258-L1258
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B135 <- L1259-L1259
    ch4paramsinst.scale_factor_gasdiff = tempr
    # B136 <- L1261-L1261
    tstring = 'scale_factor_liqdiff'
    # B137 <- L1262-L1262
    pass  # ncd_io (infra stub)
    # B138 <- L1263-L1263
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B139 <- L1264-L1264
    ch4paramsinst.scale_factor_liqdiff = tempr
    # B140 <- L1266-L1266
    tstring = 'f_sat'
    # B141 <- L1267-L1267
    pass  # ncd_io (infra stub)
    # B142 <- L1268-L1268
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B143 <- L1269-L1269
    ch4paramsinst.f_sat = tempr
    # B144 <- L1271-L1271
    tstring = 'qflxlagd'
    # B145 <- L1272-L1272
    pass  # ncd_io (infra stub)
    # B146 <- L1273-L1273
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B147 <- L1274-L1274
    ch4paramsinst.qflxlagd = tempr
    # B148 <- L1276-L1276
    tstring = 'highlatfact'
    # B149 <- L1277-L1277
    pass  # ncd_io (infra stub)
    # B150 <- L1278-L1278
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B151 <- L1279-L1279
    ch4paramsinst.highlatfact = tempr
    # B152 <- L1281-L1281
    tstring = 'q10lakebase'
    # B153 <- L1282-L1282
    pass  # ncd_io (infra stub)
    # B154 <- L1283-L1283
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B155 <- L1284-L1284
    ch4paramsinst.q10lakebase = tempr
    # B156 <- L1286-L1286
    tstring = 'atmch4'
    # B157 <- L1287-L1287
    pass  # ncd_io (infra stub)
    # B158 <- L1288-L1288
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B159 <- L1289-L1289
    ch4paramsinst.atmch4 = tempr
    # B160 <- L1291-L1291
    tstring = 'rob'
    # B161 <- L1292-L1292
    pass  # ncd_io (infra stub)
    # B162 <- L1293-L1293
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B163 <- L1294-L1294
    ch4paramsinst.rob = tempr
    # B164 <- L1296-L1296
    tstring = 'capthick'
    # B165 <- L1297-L1297
    pass  # ncd_io (infra stub)
    # B166 <- L1298-L1298
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B167 <- L1299-L1299
    ch4paramsinst.capthick = tempr
    return ncid

def ch4(bounds, num_soilc, filter_soilc, num_lakec, filter_lakec, num_soilp, filter_soilp, atm2lnd_vars, lakestate_vars, canopystate_vars, soilstate_vars, soilhydrology_vars, energyflux_vars, ch4_vars, lnd2atm_vars, elm_fates):
    """L1304-L1919 subroutine (machine-translated)."""
    global rgasm
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    dtime = 0.0
    sat = 0
    lake = False
    j = 0
    fc = 0
    c = 0
    g = 0
    fp = 0
    p = 0
    t = 0
    pf = 0
    s = 0
    dtime_ch4 = 0.0
    nstep = 0
    jwt = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.int32)
    ch4_prod_tot = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    ch4_oxid_tot = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    nem_col = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    totalsat = 0.0
    totalunsat = 0.0
    dfsat = 0.0
    rootfraction = np.zeros(((bounds.endp) - (bounds.begp) + 1, _elm_varpar.nlevgrnd,), dtype=np.float64)
    totcolch4_bef = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    errch4 = 0.0
    zwt_actual = 0.0
    qflxlags = 0.0
    redoxlag = 0.0
    redoxlag_vertical = 0.0
    atmch4 = 0.0
    redoxlags = 0.0
    redoxlags_vertical = 0.0
    qflxlagd = 0.0
    highlatfact = 0.0
    dummyfilter = np.zeros((1,), dtype=np.int32)
    nc = 0
    # B001 <- L1373-L1917 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return atm2lnd_vars, soilstate_vars, energyflux_vars, ch4_vars, lnd2atm_vars, elm_fates

def ch4_prod(bounds, num_methc, filter_methc, num_methp, filter_methp, jwt, sat, lake, soilstate_vars, ch4_vars, dtime, elm_fates):
    """L1922-L2266 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    j = 0
    g = 0
    s = 0
    nc = 0
    fc = 0
    fp = 0
    base_decomp = 0.0
    q10lake = 0.0
    q10lakebase = 0.0
    partition_z = 0.0
    mino2lim = 0.0
    q10ch4 = 0.0
    q10ch4base = 0.0
    f_ch4 = 0.0
    rootlitfrac = 0.0
    cnscalefactor = 0.0
    lake_decomp_fact = 0.0
    phmax = 0.0
    phmin = 0.0
    ph_fact_ch4 = 0.0
    f_ch4_adj = 0.0
    t_fact_ch4 = 0.0
    seasonalfin = 0.0
    oxinhib = 0.0
    rr_vr = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi,), dtype=np.float64)
    ch4_prod_depth = None
    o2_decomp_depth = None
    co2_decomp_depth = None
    conc_o2 = None
    # B001 <- L1995-L2264
    wtcol = _veg.veg_pp.wtcol
    dz = _columntype.col_pp.dz
    z = _columntype.col_pp.z
    zi = _columntype.col_pp.zi
    t_soisno = _col.col_es.t_soisno
    h2osoi_vol = _col.col_ws.h2osoi_vol
    rr = _vege.veg_cf.rr
    somhr = _col.col_cf.somhr
    lithr = _col.col_cf.lithr
    hr_vr = _col.col_cf.hr_vr
    o_scalar = _col.col_cf.o_scalar
    col_rr = _col.col_cf.rr
    fphr = _col.col_cf.fphr
    pot_f_nit_vr = _col.col_nf.pot_f_nit_vr
    watsat = soilstate_vars.watsat_col
    rootfr = soilstate_vars.rootfr_patch
    rootfr_col = soilstate_vars.rootfr_col
    finundated = ch4_vars.finundated_col
    ph = ch4_vars.ph_col
    lake_soilc = ch4_vars.lake_soilc_col
    annavg_finrw = ch4_vars.annavg_finrw_col
    finundated_lag = ch4_vars.finundated_lag_col
    layer_sat_lag = ch4_vars.layer_sat_lag_col
    sif = ch4_vars.sif_col
    if (sat == 0):
        conc_o2 = ch4_vars.conc_o2_unsat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_unsat_col  # ptr alias (view)
        o2_decomp_depth = ch4_vars.o2_decomp_depth_unsat_col  # ptr alias (view)
        co2_decomp_depth = ch4_vars.co2_decomp_depth_unsat_col  # ptr alias (view)
    else:
        conc_o2 = ch4_vars.conc_o2_sat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_sat_col  # ptr alias (view)
        o2_decomp_depth = ch4_vars.o2_decomp_depth_sat_col  # ptr alias (view)
        co2_decomp_depth = ch4_vars.co2_decomp_depth_sat_col  # ptr alias (view)
    q10ch4 = ch4paramsinst.q10ch4
    q10ch4base = ch4paramsinst.q10ch4base
    f_ch4 = ch4paramsinst.f_ch4
    rootlitfrac = ch4paramsinst.rootlitfrac
    cnscalefactor = ch4paramsinst.cnscalefactor
    lake_decomp_fact = ch4paramsinst.lake_decomp_fact
    phmax = ch4paramsinst.phmax
    phmin = ch4paramsinst.phmin
    oxinhib = ch4paramsinst.oxinhib
    q10lakebase = ch4paramsinst.q10lakebase
    mino2lim = _sha.paramsshareinst.mino2lim
    q10lake = (q10ch4 * F_1P5)
    if (not lake):
        rr_vr[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :] = SPVAL
        for fp in range(1, num_methc + 1):
            c = filter_methc[fp - 1]
            rr_vr[(c) - (bounds.begc), :] = 0.0
        for fp in range(1, num_methp + 1):
            p = filter_methp[fp - 1]
            c = _veg.veg_pp.column[p - 1]
            if (not _columntype.col_pp.is_fates[c - 1]):
                if ((wtcol[p - 1] > 0.0) and (_veg.veg_pp.itype[p - 1] != _pftvarcon.noveg)):
                    for j in range(1, _elm_varpar.nlevsoi + 1):
                        rr_vr[(c) - (bounds.begc), j - 1] = (rr_vr[(c) - (bounds.begc), j - 1] + ((rr[p - 1] * rootfr[p - 1, j - 1]) * wtcol[p - 1]))
        if _elm_varctl.use_fates:
            nc = _f_int(bounds.clump_index)
            for s in range(1, elm_fates.fates[nc - 1].nsites + 1):
                c = _f_int(elm_fates.f2hmap[nc - 1].fcolumn[s - 1])
                for j in range(1, elm_fates.fates[nc - 1].bc_in[s - 1].nlevsoil + 1):
                    rr_vr[(c) - (bounds.begc), j - 1] = elm_fates.fates[nc - 1].bc_out[s - 1].root_resp[j - 1]
    partition_z = 1.0
    base_decomp = 0.0
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            g = _columntype.col_pp.gridcell[c - 1]
            if (not lake):
                if (_elm_varctl.use_cn or _elm_varctl.use_fates):
                    base_decomp = (((somhr[c - 1] + lithr[c - 1])) / CATOMW)
                    if (sat == 1):
                        sif[c - 1] = 1.0
                        if (not _elm_varctl.anoxia):
                            if (annavg_finrw[c - 1] != SPVAL):
                                seasonalfin = _f_max((finundated[c - 1] - annavg_finrw[c - 1]), 0.0)
                                if (seasonalfin > 0.0):
                                    sif[c - 1] = (((annavg_finrw[c - 1] + (mino2lim * seasonalfin))) / finundated[c - 1])
                                    base_decomp = (base_decomp * sif[c - 1])
                else:
                    raise RuntimeError('endrun')  # endrun (infra stub)
                base_decomp = (base_decomp * cnscalefactor)
            else:
                base_decomp = ((((lake_decomp_fact * lake_soilc[c - 1, j - 1]) * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) * (q10lake ** ((((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - q10lakebase)) / F_10P)))) / CATOMW)
            if ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= TFRZ) and (((_elm_varpar.nlevdecomp == 1) or lake))):
                base_decomp = 0.0
            if (not lake):
                if (_elm_varpar.nlevdecomp == 1):
                    if (j <= _sha.nlev_soildecomp_standard):
                        partition_z = ((rootfr_col[c - 1, j - 1] * rootlitfrac) + ((((1.0 - rootlitfrac)) * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) / zi[c - 1, (_sha.nlev_soildecomp_standard) - (- _elm_varpar.nlevsno + 0)]))
                    else:
                        partition_z = (rootfr_col[c - 1, j - 1] * rootlitfrac)
                else:
                    if (((somhr[c - 1] + lithr[c - 1])) > 0.0):
                        partition_z = ((hr_vr[c - 1, j - 1] * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) / ((somhr[c - 1] + lithr[c - 1])))
                    else:
                        partition_z = 1.0
            else:
                partition_z = 1.0
            f_ch4_adj = 1.0
            if (not lake):
                t_fact_ch4 = (q10ch4 ** ((((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - q10ch4base)) / F_10P)))
                f_ch4_adj = (f_ch4 * t_fact_ch4)
                if _ch4varcon.ch4rmcnlim:
                    if (j > _elm_varpar.nlevdecomp):
                        if (fphr[c - 1, 0] > 0.0):
                            f_ch4_adj = (f_ch4_adj / fphr[c - 1, 0])
                    else:
                        if (fphr[c - 1, j - 1] > 0.0):
                            f_ch4_adj = (f_ch4_adj / fphr[c - 1, j - 1])
            else:
                f_ch4_adj = 0.5
            if (((not lake)) and _ch4varcon.usephfact):
                if (((ph[c - 1] > phmin)) and ((ph[c - 1] < phmax))):
                    ph_fact_ch4 = (F_10P ** ((((-((F_0P2235 * ph[c - 1]) * ph[c - 1])) + (F_2P7727 * ph[c - 1])) - F_8P6)))
                    f_ch4_adj = (f_ch4_adj * ph_fact_ch4)
            else:
                pass
            if ((((not lake)) and (sat == 1)) and (finundated_lag[c - 1] < finundated[c - 1])):
                f_ch4_adj = ((f_ch4_adj * finundated_lag[c - 1]) / finundated[c - 1])
            elif ((sat == 0) and (j > jwt[(c) - (bounds.begc)])):
                f_ch4_adj = (f_ch4_adj * layer_sat_lag[c - 1, j - 1])
            f_ch4_adj = _f_min(f_ch4_adj, 0.5)
            o2_decomp_depth[c - 1, j - 1] = ((base_decomp * partition_z) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
            if _elm_varctl.anoxia:
                if ((not lake) and (j > _elm_varpar.nlevdecomp)):
                    if (o_scalar[c - 1, 0] > 0.0):
                        o2_decomp_depth[c - 1, j - 1] = (o2_decomp_depth[c - 1, j - 1] / o_scalar[c - 1, 0])
                elif (not lake):
                    if (o_scalar[c - 1, j - 1] > 0.0):
                        o2_decomp_depth[c - 1, j - 1] = (o2_decomp_depth[c - 1, j - 1] / o_scalar[c - 1, j - 1])
            if (not lake):
                o2_decomp_depth[c - 1, j - 1] = (o2_decomp_depth[c - 1, j - 1] + ((rr_vr[(c) - (bounds.begc), j - 1] / CATOMW) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]))
            if ((not lake) and (j <= _elm_varpar.nlevdecomp_full)):
                o2_decomp_depth[c - 1, j - 1] = (o2_decomp_depth[c - 1, j - 1] + ((pot_f_nit_vr[c - 1, j - 1] * F_2P0) / F_14P0))
            if (j > jwt[(c) - (bounds.begc)]):
                ch4_prod_depth[c - 1, j - 1] = (((f_ch4_adj * base_decomp) * partition_z) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
            else:
                if _ch4varcon.anoxicmicrosites:
                    ch4_prod_depth[c - 1, j - 1] = ((((f_ch4_adj * base_decomp) * partition_z) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) / ((1.0 + (oxinhib * conc_o2[c - 1, j - 1]))))
                else:
                    ch4_prod_depth[c - 1, j - 1] = 0.0
    return soilstate_vars, ch4_vars, elm_fates

def ch4_oxid(bounds, num_methc, filter_methc, jwt, sat, lake, soilstate_vars, ch4_vars, dtime):
    """L2269-L2412 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    fc = 0
    t0 = 0.0
    porevol = 0.0
    h2osoi_vol_min = 0.0
    conc_ch4_rel = 0.0
    conc_o2_rel = 0.0
    oxid_a = 0.0
    smp_fact = 0.0
    porewatfrac = 0.0
    k_h_cc = 0.0
    k_h_inv = 0.0
    k_m_eff = 0.0
    vmax_eff = 0.0
    vmax_ch4_oxid = 0.0
    k_m = 0.0
    q10_ch4oxid = 0.0
    smp_crit = 0.0
    k_m_o2 = 0.0
    k_m_unsat = 0.0
    vmax_oxid_unsat = 0.0
    ch4_oxid_depth = None
    o2_oxid_depth = None
    co2_oxid_depth = None
    o2_decomp_depth = None
    conc_o2 = None
    conc_ch4 = None
    # B001 <- L2324-L2411
    h2osoi_vol = _col.col_ws.h2osoi_vol
    smp_l = soilstate_vars.smp_l_col
    watsat = soilstate_vars.watsat_col
    t_soisno = _col.col_es.t_soisno
    if (sat == 0):
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_unsat_col  # ptr alias (view)
        o2_oxid_depth = ch4_vars.o2_oxid_depth_unsat_col  # ptr alias (view)
        co2_oxid_depth = ch4_vars.co2_oxid_depth_unsat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_unsat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_unsat_col  # ptr alias (view)
        o2_decomp_depth = ch4_vars.o2_decomp_depth_unsat_col  # ptr alias (view)
    else:
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_sat_col  # ptr alias (view)
        o2_oxid_depth = ch4_vars.o2_oxid_depth_sat_col  # ptr alias (view)
        co2_oxid_depth = ch4_vars.co2_oxid_depth_sat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_sat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_sat_col  # ptr alias (view)
        o2_decomp_depth = ch4_vars.o2_decomp_depth_sat_col  # ptr alias (view)
    vmax_ch4_oxid = ch4paramsinst.vmax_ch4_oxid
    k_m = ch4paramsinst.k_m
    q10_ch4oxid = ch4paramsinst.q10_ch4oxid
    smp_crit = ch4paramsinst.smp_crit
    k_m_o2 = ch4paramsinst.k_m_o2
    k_m_unsat = ch4paramsinst.k_m_unsat
    vmax_oxid_unsat = ch4paramsinst.vmax_oxid_unsat
    t0 = (TFRZ + F_12P)
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            if ((sat == 1) or (j > jwt[(c) - (bounds.begc)])):
                k_m_eff = k_m
                vmax_eff = vmax_ch4_oxid
            else:
                k_m_eff = k_m_unsat
                vmax_eff = vmax_oxid_unsat
            porevol = _f_max((watsat[c - 1, j - 1] - h2osoi_vol[c - 1, j - 1]), 0.0)
            h2osoi_vol_min = _f_min(watsat[c - 1, j - 1], h2osoi_vol[c - 1, j - 1])
            if ((j <= jwt[(c) - (bounds.begc)]) and (smp_l[c - 1, j - 1] < 0.0)):
                smp_fact = math.exp((-(smp_l[c - 1, j - 1] / smp_crit)))
            else:
                smp_fact = 1.0
            if (j <= jwt[(c) - (bounds.begc)]):
                k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(1) * (((1.0 / t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(1))))
                k_h_cc = ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / k_h_inv) * RGASLATM)
                conc_ch4_rel = (conc_ch4[c - 1, j - 1] / ((h2osoi_vol_min + (porevol / k_h_cc))))
                k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(2) * (((1.0 / t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(2))))
                k_h_cc = ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / k_h_inv) * RGASLATM)
                conc_o2_rel = (conc_o2[c - 1, j - 1] / ((h2osoi_vol_min + (porevol / k_h_cc))))
            else:
                conc_ch4_rel = (conc_ch4[c - 1, j - 1] / watsat[c - 1, j - 1])
                conc_o2_rel = (conc_o2[c - 1, j - 1] / watsat[c - 1, j - 1])
            oxid_a = (((((((vmax_eff * h2osoi_vol_min) * conc_ch4_rel) / ((k_m_eff + conc_ch4_rel))) * conc_o2_rel) / ((k_m_o2 + conc_o2_rel))) * (q10_ch4oxid ** ((((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - t0)) / F_10P)))) * smp_fact)
            if (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= TFRZ):
                oxid_a = 0.0
            ch4_oxid_depth[c - 1, j - 1] = oxid_a
            o2_oxid_depth[c - 1, j - 1] = (ch4_oxid_depth[c - 1, j - 1] * F_2P)
    return soilstate_vars

def ch4_aere(bounds, num_methc, filter_methc, num_methp, filter_methp, jwt, sat, lake, canopystate_vars, soilstate_vars, energyflux_vars, ch4_vars, dtime, elm_fates):
    """L2415-L2628 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nc = 0
    p = 0
    c = 0
    g = 0
    j = 0
    s = 0
    fc = 0
    fp = 0
    pf = 0
    nlevsoil_f = 0
    tranloss = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    aere = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    oxaere = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    rootfr_vr = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    aeretran = 0.0
    is_vegetated = False
    aereoxid = 0.0
    scale_factor_aere = 0.0
    nongrassporosratio = 0.0
    unsat_aere_ratio = 0.0
    porosmin = 0.0
    wfrac = 0.0
    poros_tiller = 0.0
    annavg_agnpp_ptr = 0.0
    annavg_bgnpp_ptr = 0.0
    annsum_npp_ptr = 0.0
    frootc_ptr = 0.0
    ch4_aere_depth = None
    ch4_tran_depth = None
    o2_aere_depth = None
    ch4_oxid_depth = None
    ch4_prod_depth = None
    conc_o2 = None
    conc_ch4 = None
    # B001 <- L2493-L2626
    z = _columntype.col_pp.z
    dz = _columntype.col_pp.dz
    wtcol = _veg.veg_pp.wtcol
    elai = canopystate_vars.elai_patch
    annsum_npp = _vege.veg_cf.annsum_npp
    t_soisno = _col.col_es.t_soisno
    watsat = soilstate_vars.watsat_col
    rootr = soilstate_vars.rootr_patch
    rootfr = soilstate_vars.rootfr_patch
    h2osoi_vol = _col.col_ws.h2osoi_vol
    qflx_tran_veg = _vege.veg_wf.qflx_tran_veg
    canopy_cond = energyflux_vars.canopy_cond_patch
    frootc = _vege.veg_cs.frootc
    annavg_agnpp = _vege.veg_cf.annavg_agnpp
    annavg_bgnpp = _vege.veg_cf.annavg_bgnpp
    grnd_ch4_cond = ch4_vars.grnd_ch4_cond_patch
    c_atm = ch4_vars.c_atm_grc
    if (sat == 0):
        ch4_aere_depth = ch4_vars.ch4_aere_depth_unsat_col  # ptr alias (view)
        ch4_tran_depth = ch4_vars.ch4_tran_depth_unsat_col  # ptr alias (view)
        o2_aere_depth = ch4_vars.o2_aere_depth_unsat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_unsat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_unsat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_unsat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_unsat_col  # ptr alias (view)
    else:
        ch4_aere_depth = ch4_vars.ch4_aere_depth_sat_col  # ptr alias (view)
        ch4_tran_depth = ch4_vars.ch4_tran_depth_sat_col  # ptr alias (view)
        o2_aere_depth = ch4_vars.o2_aere_depth_sat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_sat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_sat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_sat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_sat_col  # ptr alias (view)
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            ch4_aere_depth[c - 1, j - 1] = 0.0
            ch4_tran_depth[c - 1, j - 1] = 0.0
            o2_aere_depth[c - 1, j - 1] = 0.0
    nc = _f_int(bounds.clump_index)
    if (not lake):
        for fp in range(1, num_methp + 1):
            p = filter_methp[fp - 1]
            c = _veg.veg_pp.column[p - 1]
            g = _columntype.col_pp.gridcell[c - 1]
            if (not _columntype.col_pp.is_fates[c - 1]):
                if (_veg.veg_pp.itype[p - 1] != _pftvarcon.noveg):
                    is_vegetated = True
                else:
                    is_vegetated = False
                if ((_pftvarcon.graminoid[(_veg.veg_pp.itype[p - 1]) - (0)] == 1) or (_pftvarcon.crop[(_veg.veg_pp.itype[p - 1]) - (0)] == 1)):
                    poros_tiller = F_0P3
                else:
                    poros_tiller = (F_0P3 * ch4paramsinst.nongrassporosratio)
                annsum_npp_ptr = annsum_npp[p - 1]  # ptr alias (view)
                annavg_agnpp_ptr = annavg_agnpp[p - 1]  # ptr alias (view)
                annavg_bgnpp_ptr = annavg_bgnpp[p - 1]  # ptr alias (view)
                frootc_ptr = frootc[p - 1]  # ptr alias (view)
                rootfr_vr[0:_elm_varpar.nlevsoi] = rootfr[p - 1, 0:_elm_varpar.nlevsoi]
            else:
                pf = (p - _columntype.col_pp.pfti[c - 1])
                s = _f_int(elm_fates.f2hmap[nc - 1].hsites[c - 1])
                wfrac = elm_fates.fates[nc - 1].bc_out[s - 1].woody_frac_aere_pa[pf - 1]
                poros_tiller = ((wfrac * F_0P3) + ((((1.0 - wfrac)) * F_0P3) * ch4paramsinst.nongrassporosratio))
                if _veg.veg_pp.is_bareground[p - 1]:
                    is_vegetated = False
                else:
                    is_vegetated = True
                annsum_npp_ptr = elm_fates.fates[nc - 1].bc_out[s - 1].annsum_npp_pa[pf - 1]  # ptr alias (view)
                annavg_agnpp_ptr = elm_fates.fates[nc - 1].bc_out[s - 1].annavg_agnpp_pa[pf - 1]  # ptr alias (view)
                annavg_bgnpp_ptr = elm_fates.fates[nc - 1].bc_out[s - 1].annavg_bgnpp_pa[pf - 1]  # ptr alias (view)
                frootc_ptr = elm_fates.fates[nc - 1].bc_out[s - 1].frootc_pa[pf - 1]  # ptr alias (view)
                nlevsoil_f = _f_int(elm_fates.fates[nc - 1].bc_in[s - 1].nlevsoil)
                rootfr_vr[0:_elm_varpar.nlevsoi] = 0.0
                rootfr_vr[0:nlevsoil_f] = elm_fates.fates[nc - 1].bc_out[s - 1].rootfr_pa[pf - 1, 0:nlevsoil_f]
            poros_tiller, tranloss[0:_elm_varpar.nlevsoi], aere[0:_elm_varpar.nlevsoi], oxaere[0:_elm_varpar.nlevsoi] = siteoxaere(is_vegetated, watsat[c - 1, 0:_elm_varpar.nlevsoi], h2osoi_vol[c - 1, 0:_elm_varpar.nlevsoi], t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1], conc_ch4[c - 1, 0:_elm_varpar.nlevsoi], rootr[p - 1, 0:_elm_varpar.nlevsoi], qflx_tran_veg[p - 1], jwt[(c) - (bounds.begc)], annsum_npp_ptr, annavg_agnpp_ptr, annavg_bgnpp_ptr, elai[p - 1], frootc_ptr, poros_tiller, rootfr_vr[0:_elm_varpar.nlevsoi], grnd_ch4_cond[p - 1], conc_o2[c - 1, 0:_elm_varpar.nlevsoi], c_atm[g - 1, 0:2], z[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1], dz[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1], sat, tranloss[0:_elm_varpar.nlevsoi], aere[0:_elm_varpar.nlevsoi], oxaere[0:_elm_varpar.nlevsoi])
            for j in range(1, _elm_varpar.nlevsoi + 1):
                aeretran = _f_min((aere[j - 1] + tranloss[j - 1]), ((conc_ch4[c - 1, j - 1] / dtime) + ch4_prod_depth[c - 1, j - 1]))
                ch4_aere_depth[c - 1, j - 1] = (ch4_aere_depth[c - 1, j - 1] + (aeretran * wtcol[p - 1]))
                ch4_tran_depth[c - 1, j - 1] = (ch4_tran_depth[c - 1, j - 1] + (_f_min(tranloss[j - 1], aeretran) * wtcol[p - 1]))
                o2_aere_depth[c - 1, j - 1] = (o2_aere_depth[c - 1, j - 1] + (oxaere[j - 1] * wtcol[p - 1]))
    return soilstate_vars, energyflux_vars, ch4_vars, elm_fates

def siteoxaere(is_vegetated, watsat, h2osoi_vol, t_soisno, conc_ch4, rootr, qflx_tran_veg, jwt, annsum_npp, annavg_agnpp, annavg_bgnpp, elai, frootc, poros_tiller, rootfr, grnd_ch4_cond, conc_o2, c_atm, z, dz, sat, tranloss, aere, oxaere):
    """L2632-L2794 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    smallnumber = np.float64('1.E-12')
    j = 0
    pf = 0
    oxdiffus = 0.0
    area_tiller = 0.0
    diffus_aere = 0.0
    m_tiller = 0.0
    n_tiller = 0.0
    h2osoi_vol_min = 0.0
    k_h_cc = 0.0
    k_h_inv = 0.0
    anpp = 0.0
    nppratio = 0.0
    conc_ch4_wat = 0.0
    aerecond = 0.0
    # B001 <- L2703-L2703
    diffus_aere = (_elm_varcon.d_con_g(1, 1) * F_1PEM4)
    # B002 <- L2707-L2791
    for j in range(1, _elm_varpar.nlevsoi + 1):
        if (_ch4varcon.transpirationloss and is_vegetated):
            h2osoi_vol_min = _f_min(watsat[j - 1], h2osoi_vol[j - 1])
            k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(1) * (((1.0 / t_soisno[j - 1]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(1))))
            k_h_cc = ((t_soisno[j - 1] / k_h_inv) * RGASLATM)
            conc_ch4_wat = (conc_ch4[j - 1] / (((((watsat[j - 1] - h2osoi_vol_min)) / k_h_cc) + h2osoi_vol_min)))
            tranloss[j - 1] = ((((conc_ch4_wat * rootr[j - 1]) * qflx_tran_veg) / dz[j - 1]) / F_1000P)
            tranloss[j - 1] = _f_max(tranloss[j - 1], 0.0)
        else:
            tranloss[j - 1] = 0.0
        if (((j > jwt) and (t_soisno[j - 1] > TFRZ)) and is_vegetated):
            anpp = annsum_npp
            anpp = _f_max(anpp, 0.0)
            if ((((annavg_agnpp != SPVAL) and (annavg_bgnpp != SPVAL)) and (annavg_agnpp > 0.0)) and (annavg_bgnpp > 0.0)):
                nppratio = (annavg_bgnpp / ((annavg_agnpp + annavg_bgnpp)))
            else:
                nppratio = 0.5
            if _ch4varcon.usefrootc:
                m_tiller = frootc
            else:
                m_tiller = ((anpp * nppratio) * elai)
            n_tiller = (m_tiller / F_0P22)
            if (sat == 0):
                poros_tiller = (poros_tiller * ch4paramsinst.unsat_aere_ratio)
            poros_tiller = _f_max(poros_tiller, ch4paramsinst.porosmin)
            area_tiller = ((((ch4paramsinst.scale_factor_aere * n_tiller) * poros_tiller) * _elm_varcon.rpi) * (F_2P9EM3 * F_2P9EM3))
            k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(1) * (((1.0 / t_soisno[j - 1]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(1))))
            k_h_cc = ((t_soisno[j - 1] / k_h_inv) * RGASLATM)
            aerecond = (((area_tiller * rootfr[j - 1]) * diffus_aere) / ((z[j - 1] * ch4paramsinst.rob)))
            aerecond = (1.0 / (((1.0 / ((aerecond + smallnumber))) + (1.0 / ((grnd_ch4_cond + smallnumber))))))
            aere[j - 1] = ((aerecond * ((((conc_ch4[j - 1] / watsat[j - 1]) / k_h_cc) - c_atm[0]))) / dz[j - 1])
            aere[j - 1] = _f_max(aere[j - 1], 0.0)
            k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(2) * (((1.0 / t_soisno[j - 1]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(2))))
            k_h_cc = ((t_soisno[j - 1] / k_h_inv) * RGASLATM)
            oxdiffus = ((diffus_aere * _elm_varcon.d_con_g(2, 1)) / _elm_varcon.d_con_g(1, 1))
            aerecond = (((area_tiller * rootfr[j - 1]) * oxdiffus) / ((z[j - 1] * ch4paramsinst.rob)))
            aerecond = (1.0 / (((1.0 / ((aerecond + smallnumber))) + (1.0 / ((grnd_ch4_cond + smallnumber))))))
            oxaere[j - 1] = (-((aerecond * ((((conc_o2[j - 1] / watsat[j - 1]) / k_h_cc) - c_atm[1]))) / dz[j - 1]))
            oxaere[j - 1] = _f_max(oxaere[j - 1], 0.0)
            if (not _ch4varcon.use_aereoxid_prog):
                oxaere[j - 1] = 0.0
        else:
            aere[j - 1] = 0.0
            oxaere[j - 1] = 0.0
    # B003 <- L2793-L2793
    return poros_tiller, tranloss, aere, oxaere

def ch4_ebul(bounds, num_methc, filter_methc, jwt, sat, lake, atm2lnd_vars, lakestate_vars, soilstate_vars, ch4_vars, dtime):
    """L2798-L2929 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    t = 0
    fc = 0
    fp = 0
    vgc = 0.0
    vgc_min = 0.0
    k_h_inv = 0.0
    k_h = 0.0
    k_h_cc = 0.0
    pressure = 0.0
    bubble_f = 0.0
    ebul_timescale = 0.0
    vgc_max = 0.0
    ch4_ebul_depth = None
    ch4_ebul_total = None
    conc_ch4 = None
    ch4_aere_depth = None
    ch4_oxid_depth = None
    # B001 <- L2849-L2927
    z = _columntype.col_pp.z
    dz = _columntype.col_pp.dz
    zi = _columntype.col_pp.zi
    lakedepth = _columntype.col_pp.lakedepth
    forc_pbot = _top.top_as.pbot
    t_soisno = _col.col_es.t_soisno
    lake_icefrac = lakestate_vars.lake_icefrac_col
    watsat = soilstate_vars.watsat_col
    h2osoi_vol = _col.col_ws.h2osoi_vol
    h2osfc = _col.col_ws.h2osfc
    frac_h2osfc = _col.col_ws.frac_h2osfc
    if (sat == 0):
        ch4_ebul_depth = ch4_vars.ch4_ebul_depth_unsat_col  # ptr alias (view)
        ch4_ebul_total = ch4_vars.ch4_ebul_total_unsat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_unsat_col  # ptr alias (view)
        ch4_aere_depth = ch4_vars.ch4_aere_depth_unsat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_unsat_col  # ptr alias (view)
    else:
        ch4_ebul_depth = ch4_vars.ch4_ebul_depth_sat_col  # ptr alias (view)
        ch4_ebul_total = ch4_vars.ch4_ebul_total_sat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_sat_col  # ptr alias (view)
        ch4_aere_depth = ch4_vars.ch4_aere_depth_sat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_sat_col  # ptr alias (view)
    vgc_max = ch4paramsinst.vgc_max
    bubble_f = F_0P57
    vgc_min = vgc_max
    ebul_timescale = dtime
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            t = _columntype.col_pp.topounit[c - 1]
            if ((j > jwt[(c) - (bounds.begc)]) and (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] > TFRZ)):
                k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(1) * (((1.0 / t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(1))))
                k_h = (1.0 / k_h_inv)
                k_h_cc = ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * k_h) * RGASLATM)
                if (not lake):
                    pressure = (forc_pbot[t - 1] + ((_elm_varcon.denh2o * _elm_varcon.grav) * ((z[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - zi[c - 1, (jwt[(c) - (bounds.begc)]) - (- _elm_varpar.nlevsno + 0)]))))
                    if ((sat == 1) and (frac_h2osfc[c - 1] > 0.0)):
                        pressure = (pressure + ((((_elm_varcon.denh2o * _elm_varcon.grav) * h2osfc[c - 1]) / F_1000P) / frac_h2osfc[c - 1]))
                else:
                    pressure = (forc_pbot[t - 1] + ((_elm_varcon.denh2o * _elm_varcon.grav) * ((z[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] + lakedepth[c - 1]))))
                vgc = (((((conc_ch4[c - 1, j - 1] / watsat[c - 1, j - 1]) / k_h_cc) * rgasm) * t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) / pressure)
                if (vgc > (vgc_max * bubble_f)):
                    ch4_ebul_depth[c - 1, j - 1] = ((((vgc - (vgc_min * bubble_f))) * conc_ch4[c - 1, j - 1]) / ebul_timescale)
                else:
                    ch4_ebul_depth[c - 1, j - 1] = 0.0
            else:
                ch4_ebul_depth[c - 1, j - 1] = 0.0
            if (lake and (lake_icefrac[c - 1, 0] > F_0P1)):
                ch4_ebul_depth[c - 1, j - 1] = 0.0
    return ch4_vars

def ch4_tran(bounds, num_methc, filter_methc, jwt, dtime_ch4, sat, lake, soilstate_vars, energyflux_vars, ch4_vars, dtime):
    """L2932-L3718 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    smallnumber = np.float64('1.E-12')
    smallparameter = _f_tiny(1.0)
    c = 0
    j = 0
    g = 0
    p = 0
    s = 0
    i = 0
    ll = 0
    fc = 0
    fp = 0
    jtop = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.int32)
    iter = 0
    at = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    bt = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    ct = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    rt = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    f_a = 0.0
    diffus = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    k_h_inv = 0.0
    k_h_cc = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1, NGASES,), dtype=np.float64)
    dzj = 0.0
    dp1_zp1 = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    dm1_zm1 = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    t_soisno_c = 0.0
    eps = 0.0
    deficit = 0.0
    conc_ch4_bef = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi,), dtype=np.float64)
    errch4 = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    conc_ch4_rel = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    conc_o2_rel = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    conc_ch4_rel_old = np.zeros(((bounds.endc) - (bounds.begc) + 1, (_elm_varpar.nlevsoi) - (0) + 1,), dtype=np.float64)
    h2osoi_vol_min = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi,), dtype=np.float64)
    snowdiff = 0.0
    snowres = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.float64)
    pondres = 0.0
    pondz = 0.0
    ponddiff = 0.0
    spec_grnd_cond = np.zeros(((bounds.endc) - (bounds.begc) + 1, NGASES,), dtype=np.float64)
    airfrac = 0.0
    waterfrac = 0.0
    icefrac = 0.0
    epsilon_t = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi, NGASES,), dtype=np.float64)
    epsilon_t_old = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi, NGASES,), dtype=np.float64)
    source = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi, NGASES,), dtype=np.float64)
    source_old = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi, NGASES,), dtype=np.float64)
    om_frac = 0.0
    o2demand = 0.0
    ch4demand = 0.0
    liqfrac = np.zeros(((bounds.endc) - (bounds.begc) + 1, _elm_varpar.nlevsoi,), dtype=np.float64)
    capthick = 0.0
    satpow = 0.0
    scale_factor_gasdiff = 0.0
    scale_factor_liqdiff = 0.0
    organic_max = 0.0
    aereoxid = 0.0
    ch4_prod_depth = None
    ch4_oxid_depth = None
    ch4_aere_depth = None
    ch4_surf_aere = None
    ch4_ebul_depth = None
    ch4_ebul_total = None
    ch4_surf_ebul = None
    ch4_surf_diff = None
    o2_oxid_depth = None
    o2_decomp_depth = None
    o2_aere_depth = None
    o2stress = None
    ch4stress = None
    co2_decomp_depth = None
    conc_o2 = None
    conc_ch4 = None
    nstep = 0
    subname = ''
    # B001 <- L3038-L3716
    z = _columntype.col_pp.z
    dz = _columntype.col_pp.dz
    zi = _columntype.col_pp.zi
    snl = _columntype.col_pp.snl
    bsw = soilstate_vars.bsw_col
    watsat = soilstate_vars.watsat_col
    cellorg = soilstate_vars.cellorg_col
    t_soisno = _col.col_es.t_soisno
    t_grnd = _col.col_es.t_grnd
    t_h2osfc = _col.col_es.t_h2osfc
    frac_h2osfc = _col.col_ws.frac_h2osfc
    snow_depth = _col.col_ws.snow_depth
    h2osoi_vol = _col.col_ws.h2osoi_vol
    h2osoi_liq = _col.col_ws.h2osoi_liq
    h2osoi_ice = _col.col_ws.h2osoi_ice
    h2osno = _col.col_ws.h2osno
    h2osfc = _col.col_ws.h2osfc
    c_atm = ch4_vars.c_atm_grc
    grnd_ch4_cond = ch4_vars.grnd_ch4_cond_col
    if (sat == 0):
        o2_decomp_depth = ch4_vars.o2_decomp_depth_unsat_col  # ptr alias (view)
        o2stress = ch4_vars.o2stress_unsat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_unsat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_unsat_col  # ptr alias (view)
        ch4_aere_depth = ch4_vars.ch4_aere_depth_unsat_col  # ptr alias (view)
        ch4_surf_aere = ch4_vars.ch4_surf_aere_unsat_col  # ptr alias (view)
        ch4_ebul_depth = ch4_vars.ch4_ebul_depth_unsat_col  # ptr alias (view)
        ch4_ebul_total = ch4_vars.ch4_ebul_total_unsat_col  # ptr alias (view)
        ch4_surf_ebul = ch4_vars.ch4_surf_ebul_unsat_col  # ptr alias (view)
        ch4_surf_diff = ch4_vars.ch4_surf_diff_unsat_col  # ptr alias (view)
        o2_oxid_depth = ch4_vars.o2_oxid_depth_unsat_col  # ptr alias (view)
        o2_aere_depth = ch4_vars.o2_aere_depth_unsat_col  # ptr alias (view)
        ch4stress = ch4_vars.ch4stress_unsat_col  # ptr alias (view)
        co2_decomp_depth = ch4_vars.co2_decomp_depth_unsat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_unsat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_unsat_col  # ptr alias (view)
    else:
        o2_decomp_depth = ch4_vars.o2_decomp_depth_sat_col  # ptr alias (view)
        o2stress = ch4_vars.o2stress_sat_col  # ptr alias (view)
        ch4_oxid_depth = ch4_vars.ch4_oxid_depth_sat_col  # ptr alias (view)
        ch4_prod_depth = ch4_vars.ch4_prod_depth_sat_col  # ptr alias (view)
        ch4_aere_depth = ch4_vars.ch4_aere_depth_sat_col  # ptr alias (view)
        ch4_surf_aere = ch4_vars.ch4_surf_aere_sat_col  # ptr alias (view)
        ch4_ebul_depth = ch4_vars.ch4_ebul_depth_sat_col  # ptr alias (view)
        ch4_ebul_total = ch4_vars.ch4_ebul_total_sat_col  # ptr alias (view)
        ch4_surf_ebul = ch4_vars.ch4_surf_ebul_sat_col  # ptr alias (view)
        ch4_surf_diff = ch4_vars.ch4_surf_diff_sat_col  # ptr alias (view)
        o2_oxid_depth = ch4_vars.o2_oxid_depth_sat_col  # ptr alias (view)
        o2_aere_depth = ch4_vars.o2_aere_depth_sat_col  # ptr alias (view)
        ch4stress = ch4_vars.ch4stress_sat_col  # ptr alias (view)
        co2_decomp_depth = ch4_vars.co2_decomp_depth_sat_col  # ptr alias (view)
        conc_ch4 = ch4_vars.conc_ch4_sat_col  # ptr alias (view)
        conc_o2 = ch4_vars.conc_o2_sat_col  # ptr alias (view)
    satpow = ch4paramsinst.satpow
    scale_factor_gasdiff = ch4paramsinst.scale_factor_gasdiff
    scale_factor_liqdiff = ch4paramsinst.scale_factor_liqdiff
    capthick = ch4paramsinst.capthick
    aereoxid = ch4paramsinst.aereoxid
    organic_max = _sha.paramsshareinst.organic_max
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            o2demand = (o2_decomp_depth[c - 1, j - 1] + o2_oxid_depth[c - 1, j - 1])
            if (o2demand > smallparameter):
                o2stress[c - 1, j - 1] = _f_min(((((conc_o2[c - 1, j - 1] / dtime) + o2_aere_depth[c - 1, j - 1])) / o2demand), 1.0)
            else:
                o2stress[c - 1, j - 1] = 1.0
            ch4demand = ((ch4_oxid_depth[c - 1, j - 1] + ch4_aere_depth[c - 1, j - 1]) + ch4_ebul_depth[c - 1, j - 1])
            if (ch4demand > smallparameter):
                ch4stress[c - 1, j - 1] = _f_min(((((conc_ch4[c - 1, j - 1] / dtime) + ch4_prod_depth[c - 1, j - 1])) / ch4demand), 1.0)
            else:
                ch4stress[c - 1, j - 1] = 1.0
            if ((o2stress[c - 1, j - 1] < 1.0) or (ch4stress[c - 1, j - 1] < 1.0)):
                if (ch4stress[c - 1, j - 1] <= o2stress[c - 1, j - 1]):
                    if (o2stress[c - 1, j - 1] < 1.0):
                        o2demand = o2_decomp_depth[c - 1, j - 1]
                        if (o2demand > 0.0):
                            o2stress[c - 1, j - 1] = _f_min((((((conc_o2[c - 1, j - 1] / dtime) + o2_aere_depth[c - 1, j - 1]) - (ch4stress[c - 1, j - 1] * o2_oxid_depth[c - 1, j - 1]))) / o2demand), 1.0)
                        else:
                            o2stress[c - 1, j - 1] = 1.0
                    ch4_oxid_depth[c - 1, j - 1] = (ch4_oxid_depth[c - 1, j - 1] * ch4stress[c - 1, j - 1])
                    o2_oxid_depth[c - 1, j - 1] = (o2_oxid_depth[c - 1, j - 1] * ch4stress[c - 1, j - 1])
                else:
                    if (ch4stress[c - 1, j - 1] < 1.0):
                        ch4demand = (ch4_aere_depth[c - 1, j - 1] + ch4_ebul_depth[c - 1, j - 1])
                        if (ch4demand > 0.0):
                            ch4stress[c - 1, j - 1] = _f_min((((((conc_ch4[c - 1, j - 1] / dtime) + ch4_prod_depth[c - 1, j - 1]) - (o2stress[c - 1, j - 1] * ch4_oxid_depth[c - 1, j - 1]))) / ch4demand), 1.0)
                        else:
                            ch4stress[c - 1, j - 1] = 1.0
                    ch4_oxid_depth[c - 1, j - 1] = (ch4_oxid_depth[c - 1, j - 1] * o2stress[c - 1, j - 1])
                    o2_oxid_depth[c - 1, j - 1] = (o2_oxid_depth[c - 1, j - 1] * o2stress[c - 1, j - 1])
            ch4_aere_depth[c - 1, j - 1] = (ch4_aere_depth[c - 1, j - 1] * ch4stress[c - 1, j - 1])
            ch4_ebul_depth[c - 1, j - 1] = (ch4_ebul_depth[c - 1, j - 1] * ch4stress[c - 1, j - 1])
            o2_decomp_depth[c - 1, j - 1] = (o2_decomp_depth[c - 1, j - 1] * o2stress[c - 1, j - 1])
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            if (j == 1):
                ch4_ebul_total[c - 1] = 0.0
            ch4_ebul_total[c - 1] = (ch4_ebul_total[c - 1] + (ch4_ebul_depth[c - 1, j - 1] * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]))
    for j in range(0, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            for s in range(1, 2 + 1):
                if (j == 0):
                    k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(s) * (((1.0 / t_grnd[c - 1]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(s))))
                    k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1] = ((t_grnd[c - 1] / k_h_inv) * RGASLATM)
                else:
                    k_h_inv = math.exp(((-(_elm_varcon.c_h_inv(s) * (((1.0 / t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) - (1.0 / _elm_varcon.kh_tbase))))) + _f_log(_elm_varcon.kh_theta(s))))
                    k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1] = ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / k_h_inv) * RGASLATM)
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            if (not _ch4varcon.use_aereoxid_prog):
                ch4_oxid_depth[c - 1, j - 1] = (ch4_oxid_depth[c - 1, j - 1] + (aereoxid * ch4_aere_depth[c - 1, j - 1]))
                ch4_aere_depth[c - 1, j - 1] = (ch4_aere_depth[c - 1, j - 1] - (aereoxid * ch4_aere_depth[c - 1, j - 1]))
            source[(c) - (bounds.begc), j - 1, 0] = (((ch4_prod_depth[c - 1, j - 1] - ch4_oxid_depth[c - 1, j - 1]) - ch4_aere_depth[c - 1, j - 1]) - ch4_ebul_depth[c - 1, j - 1])
            if ((source[(c) - (bounds.begc), j - 1, 0] + (conc_ch4[c - 1, j - 1] / dtime)) < (-F_1PEM12)):
                pass  # write(iulog,...) log — no dataflow
                g = _columntype.col_pp.gridcell[c - 1]
                pass  # write(iulog,...) log — no dataflow
                raise RuntimeError('endrun')  # endrun (infra stub)
            elif ((ch4stress[c - 1, j - 1] < 1.0) and ((source[(c) - (bounds.begc), j - 1, 0] + (conc_ch4[c - 1, j - 1] / dtime)) > F_1PEM12)):
                pass  # write(iulog,...) log — no dataflow
                g = _columntype.col_pp.gridcell[c - 1]
                pass  # write(iulog,...) log — no dataflow
                raise RuntimeError('endrun')  # endrun (infra stub)
            source[(c) - (bounds.begc), j - 1, 1] = (((-o2_oxid_depth[c - 1, j - 1]) - o2_decomp_depth[c - 1, j - 1]) + o2_aere_depth[c - 1, j - 1])
            if ((source[(c) - (bounds.begc), j - 1, 1] + (conc_o2[c - 1, j - 1] / dtime)) < (-F_1PEM12)):
                pass  # write(iulog,...) log — no dataflow
                g = _columntype.col_pp.gridcell[c - 1]
                pass  # write(iulog,...) log — no dataflow
                raise RuntimeError('endrun')  # endrun (infra stub)
            elif ((o2stress[c - 1, j - 1] < 1.0) and ((source[(c) - (bounds.begc), j - 1, 1] + (conc_o2[c - 1, j - 1] / dtime)) > F_1PEM12)):
                pass  # write(iulog,...) log — no dataflow
                g = _columntype.col_pp.gridcell[c - 1]
                pass  # write(iulog,...) log — no dataflow
                raise RuntimeError('endrun')  # endrun (infra stub)
            conc_ch4_bef[(c) - (bounds.begc), j - 1] = conc_ch4[c - 1, j - 1]
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            if (j == 1):
                ch4_surf_aere[c - 1] = 0.0
            ch4_surf_aere[c - 1] = (ch4_surf_aere[c - 1] + (ch4_aere_depth[c - 1, j - 1] * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]))
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        if (jwt[(c) - (bounds.begc)] != 0):
            source[(c) - (bounds.begc), jwt[(c) - (bounds.begc)] - 1, 0] = (source[(c) - (bounds.begc), jwt[(c) - (bounds.begc)] - 1, 0] + (ch4_ebul_total[c - 1] / dz[c - 1, (jwt[(c) - (bounds.begc)]) - (- _elm_varpar.nlevsno + 1)]))
    for j in range(0, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            g = _columntype.col_pp.gridcell[c - 1]
            if (j == 0):
                conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] = c_atm[g - 1, 0]
                conc_o2_rel[(c) - (bounds.begc), (j) - (0)] = c_atm[g - 1, 1]
            else:
                h2osoi_vol_min[(c) - (bounds.begc), j - 1] = _f_min(watsat[c - 1, j - 1], h2osoi_vol[c - 1, j - 1])
                if _ch4varcon.ch4frzout:
                    liqfrac[(c) - (bounds.begc), j - 1] = _f_max(F_0P05, ((((h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + smallnumber)) / ((((h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + (h2osoi_ice[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denice)) + smallnumber))))
                else:
                    liqfrac[(c) - (bounds.begc), j - 1] = 1.0
                if (j <= jwt[(c) - (bounds.begc)]):
                    for s in range(1, 2 + 1):
                        epsilon_t[(c) - (bounds.begc), j - 1, s - 1] = (watsat[c - 1, j - 1] - ((((1.0 - k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1])) * h2osoi_vol_min[(c) - (bounds.begc), j - 1]) * liqfrac[(c) - (bounds.begc), j - 1]))
                else:
                    for s in range(1, 2 + 1):
                        epsilon_t[(c) - (bounds.begc), j - 1, s - 1] = (watsat[c - 1, j - 1] * liqfrac[(c) - (bounds.begc), j - 1])
                conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] = (conc_ch4[c - 1, j - 1] / epsilon_t[(c) - (bounds.begc), j - 1, 0])
                conc_o2_rel[(c) - (bounds.begc), (j) - (0)] = (conc_o2[c - 1, j - 1] / epsilon_t[(c) - (bounds.begc), j - 1, 1])
    for s in range(1, 2 + 1):
        for j in range(((-_elm_varpar.nlevsno) + 1), 0 + 1):
            for fc in range(1, num_methc + 1):
                c = filter_methc[fc - 1]
                if (j == ((-_elm_varpar.nlevsno) + 1)):
                    if ((grnd_ch4_cond[c - 1] < smallnumber) and (s == 1)):
                        grnd_ch4_cond[c - 1] = smallnumber
                    snowres[(c) - (bounds.begc)] = 0.0
                if (j >= (snl[c - 1] + 1)):
                    t_soisno_c = (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - TFRZ)
                    icefrac = ((h2osoi_ice[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denice) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
                    waterfrac = ((h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
                    airfrac = _f_max(((1.0 - icefrac) - waterfrac), 0.0)
                    if (airfrac > F_0P05):
                        f_a = (airfrac / ((airfrac + waterfrac)))
                        eps = airfrac
                        snowdiff = ((((((_elm_varcon.d_con_g(s, 1) + (_elm_varcon.d_con_g(s, 2) * t_soisno_c))) * F_1PEM4) * (f_a ** ((F_10P / F_3P)))) / (((airfrac + waterfrac)) * ((airfrac + waterfrac)))) * scale_factor_gasdiff)
                    else:
                        eps = waterfrac
                        snowdiff = ((((eps ** satpow) * (((_elm_varcon.d_con_w(s, 1) + (_elm_varcon.d_con_w(s, 2) * t_soisno_c)) + (_elm_varcon.d_con_w(s, I_3) * (t_soisno_c * t_soisno_c))))) * F_1PEM9) * scale_factor_liqdiff)
                    snowdiff = _f_max(snowdiff, smallnumber)
                    snowres[(c) - (bounds.begc)] = (snowres[(c) - (bounds.begc)] + (dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / snowdiff))
                if (j == 0):
                    pondres = 0.0
                    if (((not lake) and (snl[c - 1] == 0)) and (h2osoi_vol[c - 1, 0] > watsat[c - 1, 0])):
                        t_soisno_c = (t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] - TFRZ)
                        if (t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] <= TFRZ):
                            ponddiff = (((((((_elm_varcon.d_con_w(s, 1) + (_elm_varcon.d_con_w(s, 2) * t_soisno_c)) + (_elm_varcon.d_con_w(s, I_3) * (t_soisno_c * t_soisno_c)))) * F_1PEM9) * (((h2osoi_liq[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + smallnumber))) / ((((h2osoi_liq[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + (h2osoi_ice[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denice)) + smallnumber))) * scale_factor_liqdiff)
                        else:
                            ponddiff = (((((_elm_varcon.d_con_w(s, 1) + (_elm_varcon.d_con_w(s, 2) * t_soisno_c)) + (_elm_varcon.d_con_w(s, I_3) * (t_soisno_c * t_soisno_c)))) * F_1PEM9) * scale_factor_liqdiff)
                        pondz = (dz[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] * ((h2osoi_vol[c - 1, 0] - watsat[c - 1, 0])))
                        pondres = (pondz / ponddiff)
                    if ((((not lake) and (sat == 1)) and (frac_h2osfc[c - 1] > 0.0)) and (t_h2osfc[c - 1] >= TFRZ)):
                        t_soisno_c = (t_h2osfc[c - 1] - TFRZ)
                        ponddiff = (((((_elm_varcon.d_con_w(s, 1) + (_elm_varcon.d_con_w(s, 2) * t_soisno_c)) + (_elm_varcon.d_con_w(s, I_3) * (t_soisno_c * t_soisno_c)))) * F_1PEM9) * scale_factor_liqdiff)
                        pondz = ((h2osfc[c - 1] / F_1000P) / frac_h2osfc[c - 1])
                        pondres = (pondres + (pondz / ponddiff))
                    elif (((not lake) and (sat == 1)) and (frac_h2osfc[c - 1] > 0.0)):
                        if ((h2osfc[c - 1] / frac_h2osfc[c - 1]) > capthick):
                            pondres = (1 / smallnumber)
                    spec_grnd_cond[(c) - (bounds.begc), s - 1] = (1.0 / ((((1.0 / grnd_ch4_cond[c - 1]) + snowres[(c) - (bounds.begc)]) + pondres)))
        for j in range(1, _elm_varpar.nlevsoi + 1):
            for fc in range(1, num_methc + 1):
                c = filter_methc[fc - 1]
                g = _columntype.col_pp.gridcell[c - 1]
                t_soisno_c = (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] - TFRZ)
                if (j <= jwt[(c) - (bounds.begc)]):
                    f_a = (1.0 - (h2osoi_vol_min[(c) - (bounds.begc), j - 1] / watsat[c - 1, j - 1]))
                    eps = (watsat[c - 1, j - 1] - h2osoi_vol_min[(c) - (bounds.begc), j - 1])
                    if (organic_max > 0.0):
                        om_frac = _f_min((cellorg[c - 1, j - 1] / organic_max), 1.0)
                    else:
                        om_frac = 1.0
                    diffus[(c) - (bounds.begc), (j) - (0)] = (((((_elm_varcon.d_con_g(s, 1) + (_elm_varcon.d_con_g(s, 2) * t_soisno_c))) * F_1PEM4) * ((((om_frac * (f_a ** ((F_10P / F_3P)))) / (watsat[c - 1, j - 1] * watsat[c - 1, j - 1])) + ((((1.0 - om_frac)) * (eps * eps)) * (f_a ** ((F_3P / bsw[c - 1, j - 1]))))))) * scale_factor_gasdiff)
                else:
                    eps = watsat[c - 1, j - 1]
                    diffus[(c) - (bounds.begc), (j) - (0)] = ((((eps ** satpow) * (((_elm_varcon.d_con_w(s, 1) + (_elm_varcon.d_con_w(s, 2) * t_soisno_c)) + (_elm_varcon.d_con_w(s, I_3) * (t_soisno_c * t_soisno_c))))) * F_1PEM9) * scale_factor_liqdiff)
                    if (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= TFRZ):
                        diffus[(c) - (bounds.begc), (j) - (0)] = ((diffus[(c) - (bounds.begc), (j) - (0)] * (((h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + smallnumber))) / ((((h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denh2o) + (h2osoi_ice[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / _elm_varcon.denice)) + smallnumber)))
                diffus[(c) - (bounds.begc), (j) - (0)] = _f_max(diffus[(c) - (bounds.begc), (j) - (0)], smallnumber)
        for j in range(1, _elm_varpar.nlevsoi + 1):
            for fc in range(1, num_methc + 1):
                c = filter_methc[fc - 1]
                if (((j == 1) and (j != jwt[(c) - (bounds.begc)])) and (j != (jwt[(c) - (bounds.begc)] + 1))):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (1.0 / (((1.0 / spec_grnd_cond[(c) - (bounds.begc), s - 1]) + (dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / ((diffus[(c) - (bounds.begc), (j) - (0)] * F_2P))))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif ((j == 1) and (j == jwt[(c) - (bounds.begc)])):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (1.0 / (((1.0 / spec_grnd_cond[(c) - (bounds.begc), s - 1]) + (dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / ((diffus[(c) - (bounds.begc), (j) - (0)] * F_2P))))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / ((((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1]) / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif (j == 1):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (1.0 / (((k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1] / spec_grnd_cond[(c) - (bounds.begc), s - 1]) + (dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / ((diffus[(c) - (bounds.begc), (j) - (0)] * F_2P))))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif (((j <= (_elm_varpar.nlevsoi - 1)) and (j != jwt[(c) - (bounds.begc)])) and (j != (jwt[(c) - (bounds.begc)] + 1))):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j - 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j - 1)) - (0)]))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif ((j <= (_elm_varpar.nlevsoi - 1)) and (j == jwt[(c) - (bounds.begc)])):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j - 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j - 1)) - (0)]))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / ((((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1]) / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif (j <= (_elm_varpar.nlevsoi - 1)):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + ((dz[c - 1, ((j - 1)) - (- _elm_varpar.nlevsno + 1)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1]) / diffus[(c) - (bounds.begc), ((j - 1)) - (0)]))))
                    dp1_zp1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j + 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j + 1)) - (0)]))))
                elif (j != (jwt[(c) - (bounds.begc)] + 1)):
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + (dz[c - 1, ((j - 1)) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), ((j - 1)) - (0)]))))
                else:
                    dm1_zm1[(c) - (bounds.begc), (j) - (0)] = (F_2P / (((dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] / diffus[(c) - (bounds.begc), (j) - (0)]) + ((dz[c - 1, ((j - 1)) - (- _elm_varpar.nlevsno + 1)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1]) / diffus[(c) - (bounds.begc), ((j - 1)) - (0)]))))
        for j in range(0, _elm_varpar.nlevsoi + 1):
            for fc in range(1, num_methc + 1):
                c = filter_methc[fc - 1]
                g = _columntype.col_pp.gridcell[c - 1]
                conc_ch4_rel_old[(c) - (bounds.begc), (j) - (0)] = conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]
                if (j > 0):
                    dzj = dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]
                if (j == 0):
                    at[(c) - (bounds.begc), (j) - (0)] = 0.0
                    bt[(c) - (bounds.begc), (j) - (0)] = 1.0
                    ct[(c) - (bounds.begc), (j) - (0)] = 0.0
                    rt[(c) - (bounds.begc), (j) - (0)] = c_atm[g - 1, s - 1]
                elif ((j < _elm_varpar.nlevsoi) and (j == jwt[(c) - (bounds.begc)])):
                    at[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]))
                    bt[(c) - (bounds.begc), (j) - (0)] = ((epsilon_t[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1]) + dm1_zm1[(c) - (bounds.begc), (j) - (0)]))))
                    ct[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dp1_zp1[(c) - (bounds.begc), (j) - (0)]))
                elif ((j < _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                    at[(c) - (bounds.begc), (j) - (0)] = (-(((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]) * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1]))
                    bt[(c) - (bounds.begc), (j) - (0)] = ((epsilon_t[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) + ((0.5 / dzj) * ((dp1_zp1[(c) - (bounds.begc), (j) - (0)] + dm1_zm1[(c) - (bounds.begc), (j) - (0)]))))
                    ct[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dp1_zp1[(c) - (bounds.begc), (j) - (0)]))
                elif (j < _elm_varpar.nlevsoi):
                    at[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]))
                    bt[(c) - (bounds.begc), (j) - (0)] = ((epsilon_t[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) + ((0.5 / dzj) * ((dp1_zp1[(c) - (bounds.begc), (j) - (0)] + dm1_zm1[(c) - (bounds.begc), (j) - (0)]))))
                    ct[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dp1_zp1[(c) - (bounds.begc), (j) - (0)]))
                elif ((j == _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                    at[(c) - (bounds.begc), (j) - (0)] = (-(((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]) * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1]))
                    bt[(c) - (bounds.begc), (j) - (0)] = ((epsilon_t[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) + ((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]))
                    ct[(c) - (bounds.begc), (j) - (0)] = 0.0
                else:
                    at[(c) - (bounds.begc), (j) - (0)] = (-((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]))
                    bt[(c) - (bounds.begc), (j) - (0)] = ((epsilon_t[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) + ((0.5 / dzj) * dm1_zm1[(c) - (bounds.begc), (j) - (0)]))
                    ct[(c) - (bounds.begc), (j) - (0)] = 0.0
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            jtop[(c) - (bounds.begc)] = 0
        if (s == 1):
            for j in range(1, _elm_varpar.nlevsoi + 1):
                for fc in range(1, num_methc + 1):
                    c = filter_methc[fc - 1]
                    source_old[(c) - (bounds.begc), j - 1, s - 1] = source[(c) - (bounds.begc), j - 1, s - 1]
                    epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] = epsilon_t[(c) - (bounds.begc), j - 1, s - 1]
                    dzj = dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]
                    if ((j < _elm_varpar.nlevsoi) and (j == jwt[(c) - (bounds.begc)])):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - (conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] * k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1])))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] - conc_ch4_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif ((j < _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] - (conc_ch4_rel[(c) - (bounds.begc), ((j - 1)) - (0)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1])))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif (j < _elm_varpar.nlevsoi):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] - conc_ch4_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif ((j == _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * ((-(dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] - (conc_ch4_rel[(c) - (bounds.begc), ((j - 1)) - (0)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1])))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    else:
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_ch4_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * ((-(dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] - conc_ch4_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] = epsilon_t[(c) - (bounds.begc), j - 1, s - 1]
                    source_old[(c) - (bounds.begc), j - 1, s - 1] = source[(c) - (bounds.begc), j - 1, s - 1]
            conc_ch4_rel[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, (0) - (0):(_elm_varpar.nlevsoi) - (0) + 1] = _tri.tridiagonal_sr(bounds, 0, _elm_varpar.nlevsoi, jtop[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1], num_methc, filter_methc, at[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], bt[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], ct[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], rt[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], conc_ch4_rel[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, (0) - (0):(_elm_varpar.nlevsoi) - (0) + 1])
            for fc in range(1, num_methc + 1):
                c = filter_methc[fc - 1]
                g = _columntype.col_pp.gridcell[c - 1]
                if (jwt[(c) - (bounds.begc)] != 0):
                    ch4_surf_diff[c - 1] = (dm1_zm1[(c) - (bounds.begc), (1) - (0)] * (((((conc_ch4_rel[(c) - (bounds.begc), (1) - (0)] + conc_ch4_rel_old[(c) - (bounds.begc), (1) - (0)])) / F_2P) - c_atm[g - 1, s - 1])))
                    ch4_surf_ebul[c - 1] = 0.0
                else:
                    ch4_surf_diff[c - 1] = (dm1_zm1[(c) - (bounds.begc), (1) - (0)] * (((((conc_ch4_rel[(c) - (bounds.begc), (1) - (0)] + conc_ch4_rel_old[(c) - (bounds.begc), (1) - (0)])) / F_2P) - (c_atm[g - 1, s - 1] * k_h_cc[(c) - (bounds.begc), (0) - (0), s - 1]))))
                    ch4_surf_ebul[c - 1] = ch4_ebul_total[c - 1]
            for j in range(1, _elm_varpar.nlevsoi + 1):
                for fc in range(1, num_methc + 1):
                    c = filter_methc[fc - 1]
                    if (conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] < 0.0):
                        deficit = (-((conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] * epsilon_t[(c) - (bounds.begc), j - 1, 0]) * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]))
                        if (deficit > (F_1PEM3 * scale_factor_gasdiff)):
                            if (deficit > F_1PEM2):
                                pass  # write(iulog,...) log — no dataflow
                                g = _columntype.col_pp.gridcell[c - 1]
                                pass  # write(iulog,...) log — no dataflow
                                pass  # write(iulog,...) log — no dataflow
                                pass  # write(iulog,...) log — no dataflow
                        conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] = 0.0
                        ch4_surf_diff[c - 1] = (ch4_surf_diff[c - 1] - (deficit / dtime_ch4))
        elif (s == 2):
            for j in range(1, _elm_varpar.nlevsoi + 1):
                for fc in range(1, num_methc + 1):
                    c = filter_methc[fc - 1]
                    source_old[(c) - (bounds.begc), j - 1, s - 1] = source[(c) - (bounds.begc), j - 1, s - 1]
                    epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] = epsilon_t[(c) - (bounds.begc), j - 1, s - 1]
                    dzj = dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]
                    if ((j < _elm_varpar.nlevsoi) and (j == jwt[(c) - (bounds.begc)])):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_o2_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - (conc_o2_rel[(c) - (bounds.begc), (j) - (0)] * k_h_cc[(c) - (bounds.begc), (j) - (0), s - 1])))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), (j) - (0)] - conc_o2_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif ((j < _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_o2_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - conc_o2_rel[(c) - (bounds.begc), (j) - (0)]))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), (j) - (0)] - (conc_o2_rel[(c) - (bounds.begc), ((j - 1)) - (0)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1])))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif (j < _elm_varpar.nlevsoi):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_o2_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * (((dp1_zp1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), ((j + 1)) - (0)] - conc_o2_rel[(c) - (bounds.begc), (j) - (0)]))) - (dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), (j) - (0)] - conc_o2_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    elif ((j == _elm_varpar.nlevsoi) and (j == (jwt[(c) - (bounds.begc)] + 1))):
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_o2_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * ((-(dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), (j) - (0)] - (conc_o2_rel[(c) - (bounds.begc), ((j - 1)) - (0)] * k_h_cc[(c) - (bounds.begc), ((j - 1)) - (0), s - 1])))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    else:
                        rt[(c) - (bounds.begc), (j) - (0)] = ((((epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] / dtime_ch4) * conc_o2_rel[(c) - (bounds.begc), (j) - (0)]) + ((0.5 / dzj) * ((-(dm1_zm1[(c) - (bounds.begc), (j) - (0)] * ((conc_o2_rel[(c) - (bounds.begc), (j) - (0)] - conc_o2_rel[(c) - (bounds.begc), ((j - 1)) - (0)]))))))) + (0.5 * ((source[(c) - (bounds.begc), j - 1, s - 1] + source_old[(c) - (bounds.begc), j - 1, s - 1]))))
                    epsilon_t_old[(c) - (bounds.begc), j - 1, s - 1] = epsilon_t[(c) - (bounds.begc), j - 1, s - 1]
                    source_old[(c) - (bounds.begc), j - 1, s - 1] = source[(c) - (bounds.begc), j - 1, s - 1]
            conc_o2_rel[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, (0) - (0):(_elm_varpar.nlevsoi) - (0) + 1] = _tri.tridiagonal_sr(bounds, 0, _elm_varpar.nlevsoi, jtop[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1], num_methc, filter_methc, at[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], bt[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], ct[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], rt[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, :], conc_o2_rel[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1, (0) - (0):(_elm_varpar.nlevsoi) - (0) + 1])
            for j in range(1, _elm_varpar.nlevsoi + 1):
                for fc in range(1, num_methc + 1):
                    c = filter_methc[fc - 1]
                    g = _columntype.col_pp.gridcell[c - 1]
                    conc_o2_rel[(c) - (bounds.begc), (j) - (0)] = _f_max(conc_o2_rel[(c) - (bounds.begc), (j) - (0)], F_1PEM12)
                    conc_o2_rel[(c) - (bounds.begc), (j) - (0)] = _f_min(conc_o2_rel[(c) - (bounds.begc), (j) - (0)], (c_atm[g - 1, 1] / epsilon_t[(c) - (bounds.begc), j - 1, 1]))
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            conc_ch4[c - 1, j - 1] = (conc_ch4_rel[(c) - (bounds.begc), (j) - (0)] * epsilon_t[(c) - (bounds.begc), j - 1, 0])
            conc_o2[c - 1, j - 1] = (conc_o2_rel[(c) - (bounds.begc), (j) - (0)] * epsilon_t[(c) - (bounds.begc), j - 1, 1])
    for j in range(1, _elm_varpar.nlevsoi + 1):
        for fc in range(1, num_methc + 1):
            c = filter_methc[fc - 1]
            if (j == 1):
                errch4[(c) - (bounds.begc)] = 0.0
            errch4[(c) - (bounds.begc)] = (errch4[(c) - (bounds.begc)] + (((conc_ch4[c - 1, j - 1] - conc_ch4_bef[(c) - (bounds.begc), j - 1])) * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]))
            errch4[(c) - (bounds.begc)] = (errch4[(c) - (bounds.begc)] - ((ch4_prod_depth[c - 1, j - 1] * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) * dtime))
            errch4[(c) - (bounds.begc)] = (errch4[(c) - (bounds.begc)] + ((ch4_oxid_depth[c - 1, j - 1] * dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) * dtime))
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        grnd_ch4_cond[c - 1] = spec_grnd_cond[(c) - (bounds.begc), 0]
        errch4[(c) - (bounds.begc)] = (errch4[(c) - (bounds.begc)] + ((((ch4_surf_aere[c - 1] + ch4_surf_ebul[c - 1]) + ch4_surf_diff[c - 1])) * dtime))
        if (abs(errch4[(c) - (bounds.begc)]) < F_1PEM8):
            ch4_surf_diff[c - 1] = (ch4_surf_diff[c - 1] - (errch4[(c) - (bounds.begc)] / dtime))
        else:
            pass  # write(iulog,...) log — no dataflow
            g = _columntype.col_pp.gridcell[c - 1]
            pass  # write(iulog,...) log — no dataflow
    return ch4_vars

def get_jwt(bounds, num_methc, filter_methc, jwt, soilstate_vars):
    """L3721-L3781 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    f_sat = 0.0
    c = 0
    j = 0
    perch = 0
    fc = 0
    # B001 <- L3742-L3779
    watsat = soilstate_vars.watsat_col
    h2osoi_vol = _col.col_ws.h2osoi_vol
    t_soisno = _col.col_es.t_soisno
    f_sat = ch4paramsinst.f_sat
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        perch = _elm_varpar.nlevsoi
        for j in range(_elm_varpar.nlevsoi, 1 - 1, (-1)):
            if ((t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] < TFRZ) and (h2osoi_vol[c - 1, j - 1] > (f_sat * watsat[c - 1, j - 1]))):
                perch = (j - 1)
        jwt[(c) - (bounds.begc)] = perch
        for j in range(perch, 2 - 1, (-1)):
            if ((h2osoi_vol[c - 1, j - 1] > (f_sat * watsat[c - 1, j - 1])) and (h2osoi_vol[c - 1, (j - 1) - 1] < (f_sat * watsat[c - 1, (j - 1) - 1]))):
                jwt[(c) - (bounds.begc)] = (j - 1)
                break
        if ((jwt[(c) - (bounds.begc)] == perch) and (h2osoi_vol[c - 1, 0] > (f_sat * watsat[c - 1, 0]))):
            jwt[(c) - (bounds.begc)] = 0
    return jwt

def ch4_annualupdate(bounds, num_methc, filter_methc, num_methp, filter_methp, ch4_vars, dt, dayspyr):
    """L3784-L3913 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    p = 0
    fc = 0
    fp = 0
    secsperyear = 0.0
    newrun = False
    # B001 <- L3814-L3911
    agnpp = _vege.veg_cf.agnpp
    bgnpp = _vege.veg_cf.bgnpp
    somhr = _col.col_cf.somhr
    tempavg_agnpp = _vege.veg_cf.tempavg_agnpp
    annavg_agnpp = _vege.veg_cf.annavg_agnpp
    tempavg_bgnpp = _vege.veg_cf.tempavg_bgnpp
    annavg_bgnpp = _vege.veg_cf.annavg_bgnpp
    finundated = ch4_vars.finundated_col
    annsum_counter = ch4_vars.annsum_counter_col
    tempavg_somhr = ch4_vars.tempavg_somhr_col
    annavg_somhr = ch4_vars.annavg_somhr_col
    tempavg_finrw = ch4_vars.tempavg_finrw_col
    annavg_finrw = ch4_vars.annavg_finrw_col
    secsperyear = np.float64((dayspyr * SECSPDAY))
    newrun = False
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        if (annsum_counter[c - 1] == SPVAL):
            newrun = True
            annsum_counter[c - 1] = 0.0
            tempavg_somhr[c - 1] = 0.0
            tempavg_finrw[c - 1] = 0.0
        annsum_counter[c - 1] = (annsum_counter[c - 1] + dt)
    for fp in range(1, num_methp + 1):
        p = filter_methp[fp - 1]
        c = _veg.veg_pp.column[p - 1]
        if (not _columntype.col_pp.is_fates[c - 1]):
            if (newrun or (tempavg_agnpp[p - 1] == SPVAL)):
                tempavg_agnpp[p - 1] = 0.0
                tempavg_bgnpp[p - 1] = 0.0
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        if (annsum_counter[c - 1] >= secsperyear):
            annavg_somhr[c - 1] = tempavg_somhr[c - 1]
            tempavg_somhr[c - 1] = 0.0
            if (annavg_somhr[c - 1] > 0.0):
                annavg_finrw[c - 1] = (tempavg_finrw[c - 1] / annavg_somhr[c - 1])
            else:
                annavg_finrw[c - 1] = 0.0
            tempavg_finrw[c - 1] = 0.0
        else:
            tempavg_somhr[c - 1] = (tempavg_somhr[c - 1] + ((dt / secsperyear) * somhr[c - 1]))
            tempavg_finrw[c - 1] = (tempavg_finrw[c - 1] + (((dt / secsperyear) * finundated[c - 1]) * somhr[c - 1]))
    for fp in range(1, num_methp + 1):
        p = filter_methp[fp - 1]
        c = _veg.veg_pp.column[p - 1]
        if (not _columntype.col_pp.is_fates[c - 1]):
            if (annsum_counter[c - 1] >= secsperyear):
                annavg_agnpp[p - 1] = tempavg_agnpp[p - 1]
                tempavg_agnpp[p - 1] = 0.0
                annavg_bgnpp[p - 1] = tempavg_bgnpp[p - 1]
                tempavg_bgnpp[p - 1] = 0.0
            else:
                tempavg_agnpp[p - 1] = (tempavg_agnpp[p - 1] + ((dt / secsperyear) * agnpp[p - 1]))
                tempavg_bgnpp[p - 1] = (tempavg_bgnpp[p - 1] + ((dt / secsperyear) * bgnpp[p - 1]))
    for fc in range(1, num_methc + 1):
        c = filter_methc[fc - 1]
        if (annsum_counter[c - 1] >= secsperyear):
            annsum_counter[c - 1] = 0.0
    return ch4_vars


# Flattened adapters for the differential gate (recast.transform.numpy.flat).
class _Record:
    def __init__(self, **fields):
        self.__dict__.update(fields)

    def __getattr__(self, name):
        # A component the flat plan left to the module (a character
        # component, private state): the body reads it, and that is
        # a refusal with a name, not an AttributeError.
        raise AttributeError(
            f'{name}: component not carried by the flat plan (left to the module)'
        )

import ch4mod_numpy as _ch4mod
import columndatatype_numpy as _columndatatype
import columntype_numpy as _columntype
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gridcelltype
import pftvarcon_numpy as _pftvarcon
import sharedparamsmod_numpy as _sharedparamsmod
import timeinfomod_numpy as _timeinfomod
import topounitdatatype_numpy as _topounitdatatype
import vegetationdatatype_numpy as _vegetationdatatype
import vegetationtype_numpy as _vegetationtype

def readch4params_flat(np_, ch4paramsinst__aereoxid, ch4paramsinst__atmch4, ch4paramsinst__capthick, ch4paramsinst__cnscalefactor, ch4paramsinst__f_ch4, ch4paramsinst__f_sat, ch4paramsinst__highlatfact, ch4paramsinst__k_m, ch4paramsinst__k_m_o2, ch4paramsinst__k_m_unsat, ch4paramsinst__lake_decomp_fact, ch4paramsinst__nongrassporosratio, ch4paramsinst__oxinhib, ch4paramsinst__phmax, ch4paramsinst__phmin, ch4paramsinst__porosmin, ch4paramsinst__q10_ch4oxid, ch4paramsinst__q10ch4, ch4paramsinst__q10ch4base, ch4paramsinst__q10lakebase, ch4paramsinst__qflxlagd, ch4paramsinst__redoxlag, ch4paramsinst__redoxlag_vertical, ch4paramsinst__rob, ch4paramsinst__rootlitfrac, ch4paramsinst__satpow, ch4paramsinst__scale_factor_aere, ch4paramsinst__scale_factor_gasdiff, ch4paramsinst__scale_factor_liqdiff, ch4paramsinst__smp_crit, ch4paramsinst__unsat_aere_ratio, ch4paramsinst__vgc_max, ch4paramsinst__vmax_ch4_oxid, ch4paramsinst__vmax_oxid_unsat):
    if not hasattr(getattr(_ch4mod, 'ch4paramsinst', None), '__dict__'):
        _ch4mod.ch4paramsinst = _Record()
    _ch4mod.ch4paramsinst.aereoxid = ch4paramsinst__aereoxid
    _ch4mod.ch4paramsinst.atmch4 = ch4paramsinst__atmch4
    _ch4mod.ch4paramsinst.capthick = ch4paramsinst__capthick
    _ch4mod.ch4paramsinst.cnscalefactor = ch4paramsinst__cnscalefactor
    _ch4mod.ch4paramsinst.f_ch4 = ch4paramsinst__f_ch4
    _ch4mod.ch4paramsinst.f_sat = ch4paramsinst__f_sat
    _ch4mod.ch4paramsinst.highlatfact = ch4paramsinst__highlatfact
    _ch4mod.ch4paramsinst.k_m = ch4paramsinst__k_m
    _ch4mod.ch4paramsinst.k_m_o2 = ch4paramsinst__k_m_o2
    _ch4mod.ch4paramsinst.k_m_unsat = ch4paramsinst__k_m_unsat
    _ch4mod.ch4paramsinst.lake_decomp_fact = ch4paramsinst__lake_decomp_fact
    _ch4mod.ch4paramsinst.nongrassporosratio = ch4paramsinst__nongrassporosratio
    _ch4mod.ch4paramsinst.oxinhib = ch4paramsinst__oxinhib
    _ch4mod.ch4paramsinst.phmax = ch4paramsinst__phmax
    _ch4mod.ch4paramsinst.phmin = ch4paramsinst__phmin
    _ch4mod.ch4paramsinst.porosmin = ch4paramsinst__porosmin
    _ch4mod.ch4paramsinst.q10_ch4oxid = ch4paramsinst__q10_ch4oxid
    _ch4mod.ch4paramsinst.q10ch4 = ch4paramsinst__q10ch4
    _ch4mod.ch4paramsinst.q10ch4base = ch4paramsinst__q10ch4base
    _ch4mod.ch4paramsinst.q10lakebase = ch4paramsinst__q10lakebase
    _ch4mod.ch4paramsinst.qflxlagd = ch4paramsinst__qflxlagd
    _ch4mod.ch4paramsinst.redoxlag = ch4paramsinst__redoxlag
    _ch4mod.ch4paramsinst.redoxlag_vertical = ch4paramsinst__redoxlag_vertical
    _ch4mod.ch4paramsinst.rob = ch4paramsinst__rob
    _ch4mod.ch4paramsinst.rootlitfrac = ch4paramsinst__rootlitfrac
    _ch4mod.ch4paramsinst.satpow = ch4paramsinst__satpow
    _ch4mod.ch4paramsinst.scale_factor_aere = ch4paramsinst__scale_factor_aere
    _ch4mod.ch4paramsinst.scale_factor_gasdiff = ch4paramsinst__scale_factor_gasdiff
    _ch4mod.ch4paramsinst.scale_factor_liqdiff = ch4paramsinst__scale_factor_liqdiff
    _ch4mod.ch4paramsinst.smp_crit = ch4paramsinst__smp_crit
    _ch4mod.ch4paramsinst.unsat_aere_ratio = ch4paramsinst__unsat_aere_ratio
    _ch4mod.ch4paramsinst.vgc_max = ch4paramsinst__vgc_max
    _ch4mod.ch4paramsinst.vmax_ch4_oxid = ch4paramsinst__vmax_ch4_oxid
    _ch4mod.ch4paramsinst.vmax_oxid_unsat = ch4paramsinst__vmax_oxid_unsat
    ncid = _Record()
    _out = readch4params(ncid=ncid)
    _out = (_out,)
    ncid_, = _out
    return ch4paramsinst__aereoxid, ch4paramsinst__atmch4, ch4paramsinst__capthick, ch4paramsinst__cnscalefactor, ch4paramsinst__f_ch4, ch4paramsinst__f_sat, ch4paramsinst__highlatfact, ch4paramsinst__k_m, ch4paramsinst__k_m_o2, ch4paramsinst__k_m_unsat, ch4paramsinst__lake_decomp_fact, ch4paramsinst__nongrassporosratio, ch4paramsinst__oxinhib, ch4paramsinst__phmax, ch4paramsinst__phmin, ch4paramsinst__porosmin, ch4paramsinst__q10_ch4oxid, ch4paramsinst__q10ch4, ch4paramsinst__q10ch4base, ch4paramsinst__q10lakebase, ch4paramsinst__qflxlagd, ch4paramsinst__redoxlag, ch4paramsinst__redoxlag_vertical, ch4paramsinst__rob, ch4paramsinst__rootlitfrac, ch4paramsinst__satpow, ch4paramsinst__scale_factor_aere, ch4paramsinst__scale_factor_gasdiff, ch4paramsinst__scale_factor_liqdiff, ch4paramsinst__smp_crit, ch4paramsinst__unsat_aere_ratio, ch4paramsinst__vgc_max, ch4paramsinst__vmax_ch4_oxid, ch4paramsinst__vmax_oxid_unsat

def ch4_flat(num_soilc, filter_soilc, num_lakec, filter_lakec, num_soilp, filter_soilp, np_, bounds__begc, bounds__begg, bounds__begp, bounds__clump_index, bounds__endc, bounds__endg, bounds__endp, canopystate_vars__elai_patch, ch4_vars__annavg_finrw_col, ch4_vars__annavg_somhr_col, ch4_vars__annsum_counter_col, ch4_vars__c_atm_grc, ch4_vars__ch4_aere_depth_sat_col, ch4_vars__ch4_aere_depth_unsat_col, ch4_vars__ch4_dfsat_flux_col, ch4_vars__ch4_ebul_depth_sat_col, ch4_vars__ch4_ebul_depth_unsat_col, ch4_vars__ch4_ebul_total_sat_col, ch4_vars__ch4_ebul_total_unsat_col, ch4_vars__ch4_oxid_depth_lake_col, ch4_vars__ch4_oxid_depth_sat_col, ch4_vars__ch4_oxid_depth_unsat_col, ch4_vars__ch4_prod_depth_lake_col, ch4_vars__ch4_prod_depth_sat_col, ch4_vars__ch4_prod_depth_unsat_col, ch4_vars__ch4_surf_aere_sat_col, ch4_vars__ch4_surf_aere_unsat_col, ch4_vars__ch4_surf_diff_lake_col, ch4_vars__ch4_surf_diff_sat_col, ch4_vars__ch4_surf_diff_unsat_col, ch4_vars__ch4_surf_ebul_lake_col, ch4_vars__ch4_surf_ebul_sat_col, ch4_vars__ch4_surf_ebul_unsat_col, ch4_vars__ch4_surf_flux_tot_col, ch4_vars__ch4_tran_depth_sat_col, ch4_vars__ch4_tran_depth_unsat_col, ch4_vars__ch4co2f_grc, ch4_vars__ch4prodg_grc, ch4_vars__ch4stress_sat_col, ch4_vars__ch4stress_unsat_col, ch4_vars__co2_decomp_depth_sat_col, ch4_vars__co2_decomp_depth_unsat_col, ch4_vars__co2_oxid_depth_sat_col, ch4_vars__co2_oxid_depth_unsat_col, ch4_vars__conc_ch4_lake_col, ch4_vars__conc_ch4_sat_col, ch4_vars__conc_ch4_unsat_col, ch4_vars__conc_o2_lake_col, ch4_vars__conc_o2_sat_col, ch4_vars__conc_o2_unsat_col, ch4_vars__f0_col, ch4_vars__finundated_col, ch4_vars__finundated_lag_col, ch4_vars__fsat_bef_col, ch4_vars__grnd_ch4_cond_col, ch4_vars__grnd_ch4_cond_patch, ch4_vars__lake_soilc_col, ch4_vars__layer_sat_lag_col, ch4_vars__o2_aere_depth_sat_col, ch4_vars__o2_aere_depth_unsat_col, ch4_vars__o2_decomp_depth_sat_col, ch4_vars__o2_decomp_depth_unsat_col, ch4_vars__o2_oxid_depth_sat_col, ch4_vars__o2_oxid_depth_unsat_col, ch4_vars__o2stress_sat_col, ch4_vars__o2stress_unsat_col, ch4_vars__p3_col, ch4_vars__ph_col, ch4_vars__qflx_surf_lag_col, ch4_vars__sif_col, ch4_vars__tempavg_finrw_col, ch4_vars__tempavg_somhr_col, ch4_vars__totcolch4_col, ch4_vars__zwt0_col, ch4_vars__zwt_ch4_unsat_col, ch4paramsinst__aereoxid, ch4paramsinst__atmch4, ch4paramsinst__capthick, ch4paramsinst__cnscalefactor, ch4paramsinst__f_ch4, ch4paramsinst__f_sat, ch4paramsinst__highlatfact, ch4paramsinst__k_m, ch4paramsinst__k_m_o2, ch4paramsinst__k_m_unsat, ch4paramsinst__lake_decomp_fact, ch4paramsinst__nongrassporosratio, ch4paramsinst__oxinhib, ch4paramsinst__phmax, ch4paramsinst__phmin, ch4paramsinst__porosmin, ch4paramsinst__q10_ch4oxid, ch4paramsinst__q10ch4, ch4paramsinst__q10ch4base, ch4paramsinst__q10lakebase, ch4paramsinst__qflxlagd, ch4paramsinst__redoxlag, ch4paramsinst__redoxlag_vertical, ch4paramsinst__rob, ch4paramsinst__rootlitfrac, ch4paramsinst__satpow, ch4paramsinst__scale_factor_aere, ch4paramsinst__scale_factor_gasdiff, ch4paramsinst__scale_factor_liqdiff, ch4paramsinst__smp_crit, ch4paramsinst__unsat_aere_ratio, ch4paramsinst__vgc_max, ch4paramsinst__vmax_ch4_oxid, ch4paramsinst__vmax_oxid_unsat, col_cf__fphr, col_cf__hr_vr, col_cf__lithr, col_cf__o_scalar, col_cf__rr, col_cf__somhr, col_es__t_grnd, col_es__t_h2osfc, col_es__t_soisno, col_nf__pot_f_nit_vr, col_pp__active, col_pp__dz, col_pp__gridcell, col_pp__is_fates, col_pp__lakedepth, col_pp__pfti, col_pp__snl, col_pp__topounit, col_pp__z, col_pp__zi, col_wf__qflx_surf, col_ws__frac_h2osfc, col_ws__h2osfc, col_ws__h2osno, col_ws__h2osoi_ice, col_ws__h2osoi_liq, col_ws__h2osoi_vol, col_ws__snow_depth, energyflux_vars__canopy_cond_patch, grc_pp__latdeg, grc_pp__londeg, grc_pp__topi, lakestate_vars__lake_icefrac_col, lnd2atm_vars__nem_grc, paramsshareinst__mino2lim, paramsshareinst__organic_max, soilhydrology_vars__zwt_col, soilhydrology_vars__zwt_perched_col, soilstate_vars__bsw_col, soilstate_vars__cellorg_col, soilstate_vars__rootfr_col, soilstate_vars__rootfr_patch, soilstate_vars__rootr_patch, soilstate_vars__smp_l_col, soilstate_vars__watsat_col, top_as__pbot, top_as__pch4bot, top_as__pco2bot, top_as__po2bot, top_as__tbot, veg_cf__agnpp, veg_cf__annavg_agnpp, veg_cf__annavg_bgnpp, veg_cf__annsum_npp, veg_cf__bgnpp, veg_cf__rr, veg_cf__tempavg_agnpp, veg_cf__tempavg_bgnpp, veg_cs__frootc, veg_pp__column, veg_pp__is_bareground, veg_pp__itype, veg_pp__wtcol, veg_wf__qflx_tran_veg, elm_varcon__c_h_inv, elm_varcon__d_con_g, elm_varcon__d_con_w, elm_varcon__denh2o, elm_varcon__denice, elm_varcon__grav, elm_varcon__kh_tbase, elm_varcon__kh_theta, elm_varcon__rgas, elm_varcon__rpi, elm_varctl__anoxia, elm_varctl__use_cn, elm_varctl__use_fates, elm_varpar__mxpft, elm_varpar__nlevdecomp, elm_varpar__nlevdecomp_full, elm_varpar__nlevgrnd, elm_varpar__nlevlak, elm_varpar__nlevsno, elm_varpar__nlevsoi, pftvarcon__crop, pftvarcon__graminoid, pftvarcon__noveg, sharedparamsmod__nlev_soildecomp_standard, timeinfomod__dtime_mod):
    bounds = _Record(begc=bounds__begc, begg=bounds__begg, begp=bounds__begp, clump_index=bounds__clump_index, endc=bounds__endc, endg=bounds__endg, endp=bounds__endp)
    canopystate_vars = _Record(elai_patch=canopystate_vars__elai_patch)
    ch4_vars = _Record(annavg_finrw_col=ch4_vars__annavg_finrw_col, annavg_somhr_col=ch4_vars__annavg_somhr_col, annsum_counter_col=ch4_vars__annsum_counter_col, c_atm_grc=ch4_vars__c_atm_grc, ch4_aere_depth_sat_col=ch4_vars__ch4_aere_depth_sat_col, ch4_aere_depth_unsat_col=ch4_vars__ch4_aere_depth_unsat_col, ch4_dfsat_flux_col=ch4_vars__ch4_dfsat_flux_col, ch4_ebul_depth_sat_col=ch4_vars__ch4_ebul_depth_sat_col, ch4_ebul_depth_unsat_col=ch4_vars__ch4_ebul_depth_unsat_col, ch4_ebul_total_sat_col=ch4_vars__ch4_ebul_total_sat_col, ch4_ebul_total_unsat_col=ch4_vars__ch4_ebul_total_unsat_col, ch4_oxid_depth_lake_col=ch4_vars__ch4_oxid_depth_lake_col, ch4_oxid_depth_sat_col=ch4_vars__ch4_oxid_depth_sat_col, ch4_oxid_depth_unsat_col=ch4_vars__ch4_oxid_depth_unsat_col, ch4_prod_depth_lake_col=ch4_vars__ch4_prod_depth_lake_col, ch4_prod_depth_sat_col=ch4_vars__ch4_prod_depth_sat_col, ch4_prod_depth_unsat_col=ch4_vars__ch4_prod_depth_unsat_col, ch4_surf_aere_sat_col=ch4_vars__ch4_surf_aere_sat_col, ch4_surf_aere_unsat_col=ch4_vars__ch4_surf_aere_unsat_col, ch4_surf_diff_lake_col=ch4_vars__ch4_surf_diff_lake_col, ch4_surf_diff_sat_col=ch4_vars__ch4_surf_diff_sat_col, ch4_surf_diff_unsat_col=ch4_vars__ch4_surf_diff_unsat_col, ch4_surf_ebul_lake_col=ch4_vars__ch4_surf_ebul_lake_col, ch4_surf_ebul_sat_col=ch4_vars__ch4_surf_ebul_sat_col, ch4_surf_ebul_unsat_col=ch4_vars__ch4_surf_ebul_unsat_col, ch4_surf_flux_tot_col=ch4_vars__ch4_surf_flux_tot_col, ch4_tran_depth_sat_col=ch4_vars__ch4_tran_depth_sat_col, ch4_tran_depth_unsat_col=ch4_vars__ch4_tran_depth_unsat_col, ch4co2f_grc=ch4_vars__ch4co2f_grc, ch4prodg_grc=ch4_vars__ch4prodg_grc, ch4stress_sat_col=ch4_vars__ch4stress_sat_col, ch4stress_unsat_col=ch4_vars__ch4stress_unsat_col, co2_decomp_depth_sat_col=ch4_vars__co2_decomp_depth_sat_col, co2_decomp_depth_unsat_col=ch4_vars__co2_decomp_depth_unsat_col, co2_oxid_depth_sat_col=ch4_vars__co2_oxid_depth_sat_col, co2_oxid_depth_unsat_col=ch4_vars__co2_oxid_depth_unsat_col, conc_ch4_lake_col=ch4_vars__conc_ch4_lake_col, conc_ch4_sat_col=ch4_vars__conc_ch4_sat_col, conc_ch4_unsat_col=ch4_vars__conc_ch4_unsat_col, conc_o2_lake_col=ch4_vars__conc_o2_lake_col, conc_o2_sat_col=ch4_vars__conc_o2_sat_col, conc_o2_unsat_col=ch4_vars__conc_o2_unsat_col, f0_col=ch4_vars__f0_col, finundated_col=ch4_vars__finundated_col, finundated_lag_col=ch4_vars__finundated_lag_col, fsat_bef_col=ch4_vars__fsat_bef_col, grnd_ch4_cond_col=ch4_vars__grnd_ch4_cond_col, grnd_ch4_cond_patch=ch4_vars__grnd_ch4_cond_patch, lake_soilc_col=ch4_vars__lake_soilc_col, layer_sat_lag_col=ch4_vars__layer_sat_lag_col, o2_aere_depth_sat_col=ch4_vars__o2_aere_depth_sat_col, o2_aere_depth_unsat_col=ch4_vars__o2_aere_depth_unsat_col, o2_decomp_depth_sat_col=ch4_vars__o2_decomp_depth_sat_col, o2_decomp_depth_unsat_col=ch4_vars__o2_decomp_depth_unsat_col, o2_oxid_depth_sat_col=ch4_vars__o2_oxid_depth_sat_col, o2_oxid_depth_unsat_col=ch4_vars__o2_oxid_depth_unsat_col, o2stress_sat_col=ch4_vars__o2stress_sat_col, o2stress_unsat_col=ch4_vars__o2stress_unsat_col, p3_col=ch4_vars__p3_col, ph_col=ch4_vars__ph_col, qflx_surf_lag_col=ch4_vars__qflx_surf_lag_col, sif_col=ch4_vars__sif_col, tempavg_finrw_col=ch4_vars__tempavg_finrw_col, tempavg_somhr_col=ch4_vars__tempavg_somhr_col, totcolch4_col=ch4_vars__totcolch4_col, zwt0_col=ch4_vars__zwt0_col, zwt_ch4_unsat_col=ch4_vars__zwt_ch4_unsat_col)
    if not hasattr(getattr(_ch4mod, 'ch4paramsinst', None), '__dict__'):
        _ch4mod.ch4paramsinst = _Record()
    _ch4mod.ch4paramsinst.aereoxid = ch4paramsinst__aereoxid
    _ch4mod.ch4paramsinst.atmch4 = ch4paramsinst__atmch4
    _ch4mod.ch4paramsinst.capthick = ch4paramsinst__capthick
    _ch4mod.ch4paramsinst.cnscalefactor = ch4paramsinst__cnscalefactor
    _ch4mod.ch4paramsinst.f_ch4 = ch4paramsinst__f_ch4
    _ch4mod.ch4paramsinst.f_sat = ch4paramsinst__f_sat
    _ch4mod.ch4paramsinst.highlatfact = ch4paramsinst__highlatfact
    _ch4mod.ch4paramsinst.k_m = ch4paramsinst__k_m
    _ch4mod.ch4paramsinst.k_m_o2 = ch4paramsinst__k_m_o2
    _ch4mod.ch4paramsinst.k_m_unsat = ch4paramsinst__k_m_unsat
    _ch4mod.ch4paramsinst.lake_decomp_fact = ch4paramsinst__lake_decomp_fact
    _ch4mod.ch4paramsinst.nongrassporosratio = ch4paramsinst__nongrassporosratio
    _ch4mod.ch4paramsinst.oxinhib = ch4paramsinst__oxinhib
    _ch4mod.ch4paramsinst.phmax = ch4paramsinst__phmax
    _ch4mod.ch4paramsinst.phmin = ch4paramsinst__phmin
    _ch4mod.ch4paramsinst.porosmin = ch4paramsinst__porosmin
    _ch4mod.ch4paramsinst.q10_ch4oxid = ch4paramsinst__q10_ch4oxid
    _ch4mod.ch4paramsinst.q10ch4 = ch4paramsinst__q10ch4
    _ch4mod.ch4paramsinst.q10ch4base = ch4paramsinst__q10ch4base
    _ch4mod.ch4paramsinst.q10lakebase = ch4paramsinst__q10lakebase
    _ch4mod.ch4paramsinst.qflxlagd = ch4paramsinst__qflxlagd
    _ch4mod.ch4paramsinst.redoxlag = ch4paramsinst__redoxlag
    _ch4mod.ch4paramsinst.redoxlag_vertical = ch4paramsinst__redoxlag_vertical
    _ch4mod.ch4paramsinst.rob = ch4paramsinst__rob
    _ch4mod.ch4paramsinst.rootlitfrac = ch4paramsinst__rootlitfrac
    _ch4mod.ch4paramsinst.satpow = ch4paramsinst__satpow
    _ch4mod.ch4paramsinst.scale_factor_aere = ch4paramsinst__scale_factor_aere
    _ch4mod.ch4paramsinst.scale_factor_gasdiff = ch4paramsinst__scale_factor_gasdiff
    _ch4mod.ch4paramsinst.scale_factor_liqdiff = ch4paramsinst__scale_factor_liqdiff
    _ch4mod.ch4paramsinst.smp_crit = ch4paramsinst__smp_crit
    _ch4mod.ch4paramsinst.unsat_aere_ratio = ch4paramsinst__unsat_aere_ratio
    _ch4mod.ch4paramsinst.vgc_max = ch4paramsinst__vgc_max
    _ch4mod.ch4paramsinst.vmax_ch4_oxid = ch4paramsinst__vmax_ch4_oxid
    _ch4mod.ch4paramsinst.vmax_oxid_unsat = ch4paramsinst__vmax_oxid_unsat
    if not hasattr(getattr(_columndatatype, 'col_cf', None), '__dict__'):
        _columndatatype.col_cf = _Record()
    _columndatatype.col_cf.fphr = col_cf__fphr
    _columndatatype.col_cf.hr_vr = col_cf__hr_vr
    _columndatatype.col_cf.lithr = col_cf__lithr
    _columndatatype.col_cf.o_scalar = col_cf__o_scalar
    _columndatatype.col_cf.rr = col_cf__rr
    _columndatatype.col_cf.somhr = col_cf__somhr
    if not hasattr(getattr(_columndatatype, 'col_es', None), '__dict__'):
        _columndatatype.col_es = _Record()
    _columndatatype.col_es.t_grnd = col_es__t_grnd
    _columndatatype.col_es.t_h2osfc = col_es__t_h2osfc
    _columndatatype.col_es.t_soisno = col_es__t_soisno
    if not hasattr(getattr(_columndatatype, 'col_nf', None), '__dict__'):
        _columndatatype.col_nf = _Record()
    _columndatatype.col_nf.pot_f_nit_vr = col_nf__pot_f_nit_vr
    if not hasattr(getattr(_columntype, 'col_pp', None), '__dict__'):
        _columntype.col_pp = _Record()
    _columntype.col_pp.active = col_pp__active
    _columntype.col_pp.dz = col_pp__dz
    _columntype.col_pp.gridcell = col_pp__gridcell
    _columntype.col_pp.is_fates = col_pp__is_fates
    _columntype.col_pp.lakedepth = col_pp__lakedepth
    _columntype.col_pp.pfti = col_pp__pfti
    _columntype.col_pp.snl = col_pp__snl
    _columntype.col_pp.topounit = col_pp__topounit
    _columntype.col_pp.z = col_pp__z
    _columntype.col_pp.zi = col_pp__zi
    if not hasattr(getattr(_columndatatype, 'col_wf', None), '__dict__'):
        _columndatatype.col_wf = _Record()
    _columndatatype.col_wf.qflx_surf = col_wf__qflx_surf
    if not hasattr(getattr(_columndatatype, 'col_ws', None), '__dict__'):
        _columndatatype.col_ws = _Record()
    _columndatatype.col_ws.frac_h2osfc = col_ws__frac_h2osfc
    _columndatatype.col_ws.h2osfc = col_ws__h2osfc
    _columndatatype.col_ws.h2osno = col_ws__h2osno
    _columndatatype.col_ws.h2osoi_ice = col_ws__h2osoi_ice
    _columndatatype.col_ws.h2osoi_liq = col_ws__h2osoi_liq
    _columndatatype.col_ws.h2osoi_vol = col_ws__h2osoi_vol
    _columndatatype.col_ws.snow_depth = col_ws__snow_depth
    energyflux_vars = _Record(canopy_cond_patch=energyflux_vars__canopy_cond_patch)
    if not hasattr(getattr(_gridcelltype, 'grc_pp', None), '__dict__'):
        _gridcelltype.grc_pp = _Record()
    _gridcelltype.grc_pp.latdeg = grc_pp__latdeg
    _gridcelltype.grc_pp.londeg = grc_pp__londeg
    _gridcelltype.grc_pp.topi = grc_pp__topi
    lakestate_vars = _Record(lake_icefrac_col=lakestate_vars__lake_icefrac_col)
    lnd2atm_vars = _Record(nem_grc=lnd2atm_vars__nem_grc)
    if not hasattr(getattr(_sharedparamsmod, 'paramsshareinst', None), '__dict__'):
        _sharedparamsmod.paramsshareinst = _Record()
    _sharedparamsmod.paramsshareinst.mino2lim = paramsshareinst__mino2lim
    _sharedparamsmod.paramsshareinst.organic_max = paramsshareinst__organic_max
    soilhydrology_vars = _Record(zwt_col=soilhydrology_vars__zwt_col, zwt_perched_col=soilhydrology_vars__zwt_perched_col)
    soilstate_vars = _Record(bsw_col=soilstate_vars__bsw_col, cellorg_col=soilstate_vars__cellorg_col, rootfr_col=soilstate_vars__rootfr_col, rootfr_patch=soilstate_vars__rootfr_patch, rootr_patch=soilstate_vars__rootr_patch, smp_l_col=soilstate_vars__smp_l_col, watsat_col=soilstate_vars__watsat_col)
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pbot = top_as__pbot
    _topounitdatatype.top_as.pch4bot = top_as__pch4bot
    _topounitdatatype.top_as.pco2bot = top_as__pco2bot
    _topounitdatatype.top_as.po2bot = top_as__po2bot
    _topounitdatatype.top_as.tbot = top_as__tbot
    if not hasattr(getattr(_vegetationdatatype, 'veg_cf', None), '__dict__'):
        _vegetationdatatype.veg_cf = _Record()
    _vegetationdatatype.veg_cf.agnpp = veg_cf__agnpp
    _vegetationdatatype.veg_cf.annavg_agnpp = veg_cf__annavg_agnpp
    _vegetationdatatype.veg_cf.annavg_bgnpp = veg_cf__annavg_bgnpp
    _vegetationdatatype.veg_cf.annsum_npp = veg_cf__annsum_npp
    _vegetationdatatype.veg_cf.bgnpp = veg_cf__bgnpp
    _vegetationdatatype.veg_cf.rr = veg_cf__rr
    _vegetationdatatype.veg_cf.tempavg_agnpp = veg_cf__tempavg_agnpp
    _vegetationdatatype.veg_cf.tempavg_bgnpp = veg_cf__tempavg_bgnpp
    if not hasattr(getattr(_vegetationdatatype, 'veg_cs', None), '__dict__'):
        _vegetationdatatype.veg_cs = _Record()
    _vegetationdatatype.veg_cs.frootc = veg_cs__frootc
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.column = veg_pp__column
    _vegetationtype.veg_pp.is_bareground = veg_pp__is_bareground
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.wtcol = veg_pp__wtcol
    if not hasattr(getattr(_vegetationdatatype, 'veg_wf', None), '__dict__'):
        _vegetationdatatype.veg_wf = _Record()
    _vegetationdatatype.veg_wf.qflx_tran_veg = veg_wf__qflx_tran_veg
    atm2lnd_vars = _Record()
    elm_fates = _Record()
    _elm_varcon.c_h_inv = elm_varcon__c_h_inv
    _elm_varcon.d_con_g = elm_varcon__d_con_g
    _elm_varcon.d_con_w = elm_varcon__d_con_w
    _elm_varcon.denh2o = elm_varcon__denh2o
    _elm_varcon.denice = elm_varcon__denice
    _elm_varcon.grav = elm_varcon__grav
    _elm_varcon.kh_tbase = elm_varcon__kh_tbase
    _elm_varcon.kh_theta = elm_varcon__kh_theta
    _elm_varcon.rgas = elm_varcon__rgas
    _elm_varcon.rpi = elm_varcon__rpi
    _elm_varctl.anoxia = elm_varctl__anoxia
    _elm_varctl.use_cn = elm_varctl__use_cn
    _elm_varctl.use_fates = elm_varctl__use_fates
    _elm_varpar.mxpft = elm_varpar__mxpft
    _elm_varpar.nlevdecomp = elm_varpar__nlevdecomp
    _elm_varpar.nlevdecomp_full = elm_varpar__nlevdecomp_full
    _elm_varpar.nlevgrnd = elm_varpar__nlevgrnd
    _elm_varpar.nlevlak = elm_varpar__nlevlak
    _elm_varpar.nlevsno = elm_varpar__nlevsno
    _elm_varpar.nlevsoi = elm_varpar__nlevsoi
    _pftvarcon.crop = pftvarcon__crop
    _pftvarcon.graminoid = pftvarcon__graminoid
    _pftvarcon.noveg = pftvarcon__noveg
    _sharedparamsmod.nlev_soildecomp_standard = sharedparamsmod__nlev_soildecomp_standard
    _timeinfomod.dtime_mod = timeinfomod__dtime_mod
    _out = ch4(bounds=bounds, num_soilc=num_soilc, filter_soilc=filter_soilc, num_lakec=num_lakec, filter_lakec=filter_lakec, num_soilp=num_soilp, filter_soilp=filter_soilp, atm2lnd_vars=atm2lnd_vars, lakestate_vars=lakestate_vars, canopystate_vars=canopystate_vars, soilstate_vars=soilstate_vars, soilhydrology_vars=soilhydrology_vars, energyflux_vars=energyflux_vars, ch4_vars=ch4_vars, lnd2atm_vars=lnd2atm_vars, elm_fates=elm_fates)
    atm2lnd_vars_, soilstate_vars_, energyflux_vars_, ch4_vars_, lnd2atm_vars_, elm_fates_, = _out
    ch4_vars__annavg_finrw_col = ch4_vars.annavg_finrw_col
    ch4_vars__annavg_somhr_col = ch4_vars.annavg_somhr_col
    ch4_vars__annsum_counter_col = ch4_vars.annsum_counter_col
    ch4_vars__c_atm_grc = ch4_vars.c_atm_grc
    ch4_vars__ch4_aere_depth_sat_col = ch4_vars.ch4_aere_depth_sat_col
    ch4_vars__ch4_aere_depth_unsat_col = ch4_vars.ch4_aere_depth_unsat_col
    ch4_vars__ch4_dfsat_flux_col = ch4_vars.ch4_dfsat_flux_col
    ch4_vars__ch4_ebul_depth_sat_col = ch4_vars.ch4_ebul_depth_sat_col
    ch4_vars__ch4_ebul_depth_unsat_col = ch4_vars.ch4_ebul_depth_unsat_col
    ch4_vars__ch4_ebul_total_sat_col = ch4_vars.ch4_ebul_total_sat_col
    ch4_vars__ch4_ebul_total_unsat_col = ch4_vars.ch4_ebul_total_unsat_col
    ch4_vars__ch4_oxid_depth_lake_col = ch4_vars.ch4_oxid_depth_lake_col
    ch4_vars__ch4_oxid_depth_sat_col = ch4_vars.ch4_oxid_depth_sat_col
    ch4_vars__ch4_oxid_depth_unsat_col = ch4_vars.ch4_oxid_depth_unsat_col
    ch4_vars__ch4_prod_depth_lake_col = ch4_vars.ch4_prod_depth_lake_col
    ch4_vars__ch4_prod_depth_sat_col = ch4_vars.ch4_prod_depth_sat_col
    ch4_vars__ch4_prod_depth_unsat_col = ch4_vars.ch4_prod_depth_unsat_col
    ch4_vars__ch4_surf_aere_sat_col = ch4_vars.ch4_surf_aere_sat_col
    ch4_vars__ch4_surf_aere_unsat_col = ch4_vars.ch4_surf_aere_unsat_col
    ch4_vars__ch4_surf_diff_lake_col = ch4_vars.ch4_surf_diff_lake_col
    ch4_vars__ch4_surf_diff_sat_col = ch4_vars.ch4_surf_diff_sat_col
    ch4_vars__ch4_surf_diff_unsat_col = ch4_vars.ch4_surf_diff_unsat_col
    ch4_vars__ch4_surf_ebul_lake_col = ch4_vars.ch4_surf_ebul_lake_col
    ch4_vars__ch4_surf_ebul_sat_col = ch4_vars.ch4_surf_ebul_sat_col
    ch4_vars__ch4_surf_ebul_unsat_col = ch4_vars.ch4_surf_ebul_unsat_col
    ch4_vars__ch4_surf_flux_tot_col = ch4_vars.ch4_surf_flux_tot_col
    ch4_vars__ch4_tran_depth_sat_col = ch4_vars.ch4_tran_depth_sat_col
    ch4_vars__ch4_tran_depth_unsat_col = ch4_vars.ch4_tran_depth_unsat_col
    ch4_vars__ch4stress_sat_col = ch4_vars.ch4stress_sat_col
    ch4_vars__ch4stress_unsat_col = ch4_vars.ch4stress_unsat_col
    ch4_vars__conc_ch4_lake_col = ch4_vars.conc_ch4_lake_col
    ch4_vars__conc_ch4_sat_col = ch4_vars.conc_ch4_sat_col
    ch4_vars__conc_ch4_unsat_col = ch4_vars.conc_ch4_unsat_col
    ch4_vars__conc_o2_lake_col = ch4_vars.conc_o2_lake_col
    ch4_vars__conc_o2_sat_col = ch4_vars.conc_o2_sat_col
    ch4_vars__conc_o2_unsat_col = ch4_vars.conc_o2_unsat_col
    ch4_vars__finundated_col = ch4_vars.finundated_col
    ch4_vars__finundated_lag_col = ch4_vars.finundated_lag_col
    ch4_vars__fsat_bef_col = ch4_vars.fsat_bef_col
    ch4_vars__grnd_ch4_cond_col = ch4_vars.grnd_ch4_cond_col
    ch4_vars__lake_soilc_col = ch4_vars.lake_soilc_col
    ch4_vars__layer_sat_lag_col = ch4_vars.layer_sat_lag_col
    ch4_vars__o2_aere_depth_sat_col = ch4_vars.o2_aere_depth_sat_col
    ch4_vars__o2_aere_depth_unsat_col = ch4_vars.o2_aere_depth_unsat_col
    ch4_vars__o2_decomp_depth_sat_col = ch4_vars.o2_decomp_depth_sat_col
    ch4_vars__o2_decomp_depth_unsat_col = ch4_vars.o2_decomp_depth_unsat_col
    ch4_vars__o2_oxid_depth_sat_col = ch4_vars.o2_oxid_depth_sat_col
    ch4_vars__o2_oxid_depth_unsat_col = ch4_vars.o2_oxid_depth_unsat_col
    ch4_vars__o2stress_sat_col = ch4_vars.o2stress_sat_col
    ch4_vars__o2stress_unsat_col = ch4_vars.o2stress_unsat_col
    ch4_vars__qflx_surf_lag_col = ch4_vars.qflx_surf_lag_col
    ch4_vars__sif_col = ch4_vars.sif_col
    ch4_vars__tempavg_finrw_col = ch4_vars.tempavg_finrw_col
    ch4_vars__tempavg_somhr_col = ch4_vars.tempavg_somhr_col
    ch4_vars__totcolch4_col = ch4_vars.totcolch4_col
    ch4_vars__zwt_ch4_unsat_col = ch4_vars.zwt_ch4_unsat_col
    soilstate_vars__rootfr_col = soilstate_vars.rootfr_col
    return ch4_vars__annavg_finrw_col, ch4_vars__annavg_somhr_col, ch4_vars__annsum_counter_col, ch4_vars__c_atm_grc, ch4_vars__ch4_aere_depth_sat_col, ch4_vars__ch4_aere_depth_unsat_col, ch4_vars__ch4_dfsat_flux_col, ch4_vars__ch4_ebul_depth_sat_col, ch4_vars__ch4_ebul_depth_unsat_col, ch4_vars__ch4_ebul_total_sat_col, ch4_vars__ch4_ebul_total_unsat_col, ch4_vars__ch4_oxid_depth_lake_col, ch4_vars__ch4_oxid_depth_sat_col, ch4_vars__ch4_oxid_depth_unsat_col, ch4_vars__ch4_prod_depth_lake_col, ch4_vars__ch4_prod_depth_sat_col, ch4_vars__ch4_prod_depth_unsat_col, ch4_vars__ch4_surf_aere_sat_col, ch4_vars__ch4_surf_aere_unsat_col, ch4_vars__ch4_surf_diff_lake_col, ch4_vars__ch4_surf_diff_sat_col, ch4_vars__ch4_surf_diff_unsat_col, ch4_vars__ch4_surf_ebul_lake_col, ch4_vars__ch4_surf_ebul_sat_col, ch4_vars__ch4_surf_ebul_unsat_col, ch4_vars__ch4_surf_flux_tot_col, ch4_vars__ch4_tran_depth_sat_col, ch4_vars__ch4_tran_depth_unsat_col, ch4_vars__ch4stress_sat_col, ch4_vars__ch4stress_unsat_col, ch4_vars__conc_ch4_lake_col, ch4_vars__conc_ch4_sat_col, ch4_vars__conc_ch4_unsat_col, ch4_vars__conc_o2_lake_col, ch4_vars__conc_o2_sat_col, ch4_vars__conc_o2_unsat_col, ch4_vars__finundated_col, ch4_vars__finundated_lag_col, ch4_vars__fsat_bef_col, ch4_vars__grnd_ch4_cond_col, ch4_vars__lake_soilc_col, ch4_vars__layer_sat_lag_col, ch4_vars__o2_aere_depth_sat_col, ch4_vars__o2_aere_depth_unsat_col, ch4_vars__o2_decomp_depth_sat_col, ch4_vars__o2_decomp_depth_unsat_col, ch4_vars__o2_oxid_depth_sat_col, ch4_vars__o2_oxid_depth_unsat_col, ch4_vars__o2stress_sat_col, ch4_vars__o2stress_unsat_col, ch4_vars__qflx_surf_lag_col, ch4_vars__sif_col, ch4_vars__tempavg_finrw_col, ch4_vars__tempavg_somhr_col, ch4_vars__totcolch4_col, ch4_vars__zwt_ch4_unsat_col, soilstate_vars__rootfr_col, top_as__pch4bot, veg_cf__annavg_agnpp, veg_cf__annavg_bgnpp, veg_cf__tempavg_agnpp, veg_cf__tempavg_bgnpp

_SIGNATURES.update({
    'readch4params_flat': {'kind': 'subroutine', 'args': [{'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'ch4paramsinst__aereoxid', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__atmch4', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__capthick', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__cnscalefactor', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__f_ch4', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__f_sat', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__highlatfact', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m_o2', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m_unsat', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__lake_decomp_fact', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__nongrassporosratio', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__oxinhib', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__phmax', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__phmin', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__porosmin', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10_ch4oxid', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10ch4', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10ch4base', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10lakebase', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__qflxlagd', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__redoxlag', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__redoxlag_vertical', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__rob', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__rootlitfrac', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__satpow', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_aere', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_gasdiff', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_liqdiff', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__smp_crit', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__unsat_aere_ratio', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vgc_max', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vmax_ch4_oxid', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vmax_oxid_unsat', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': []}], 'result': None, 'result_dtype': None},
    'ch4_flat': {'kind': 'subroutine', 'args': [{'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'num_lakec', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_lakec', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__begg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__clump_index', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'canopystate_vars__elai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__annavg_finrw_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__annavg_somhr_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__annsum_counter_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__c_atm_grc', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '3'}]}, {'name': 'ch4_vars__ch4_aere_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_aere_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_dfsat_flux_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_ebul_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_ebul_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_ebul_total_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_ebul_total_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_oxid_depth_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_oxid_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_oxid_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_prod_depth_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_prod_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_prod_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_surf_aere_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_aere_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_diff_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_diff_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_diff_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_ebul_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_ebul_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_ebul_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_surf_flux_tot_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4_tran_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4_tran_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4co2f_grc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4prodg_grc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ch4stress_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__ch4stress_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__co2_decomp_depth_sat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__co2_decomp_depth_unsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__co2_oxid_depth_sat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__co2_oxid_depth_unsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_ch4_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_ch4_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_ch4_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_o2_lake_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_o2_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__conc_o2_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__f0_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__finundated_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__finundated_lag_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__fsat_bef_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__grnd_ch4_cond_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__grnd_ch4_cond_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__lake_soilc_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__layer_sat_lag_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_aere_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_aere_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_decomp_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_decomp_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_oxid_depth_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2_oxid_depth_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2stress_sat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__o2stress_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'ch4_vars__p3_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__ph_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__qflx_surf_lag_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__sif_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__tempavg_finrw_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__tempavg_somhr_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__totcolch4_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__zwt0_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4_vars__zwt_ch4_unsat_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'ch4paramsinst__aereoxid', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__atmch4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__capthick', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__cnscalefactor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__f_ch4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__f_sat', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__highlatfact', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m_o2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__k_m_unsat', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__lake_decomp_fact', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__nongrassporosratio', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__oxinhib', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__phmax', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__phmin', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__porosmin', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10_ch4oxid', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10ch4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10ch4base', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__q10lakebase', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__qflxlagd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__redoxlag', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__redoxlag_vertical', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__rob', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__rootlitfrac', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__satpow', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_aere', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_gasdiff', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__scale_factor_liqdiff', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__smp_crit', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__unsat_aere_ratio', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vgc_max', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vmax_ch4_oxid', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'ch4paramsinst__vmax_oxid_unsat', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'col_cf__fphr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'col_cf__hr_vr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__lithr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_cf__o_scalar', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__rr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_cf__somhr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_grnd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_soisno', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_nf__pot_f_nit_vr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_pp__active', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__dz', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__is_fates', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__lakedepth', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__pfti', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__snl', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__z', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_pp__zi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+0)) + 1'}]}, {'name': 'col_wf__qflx_surf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__frac_h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__h2osno', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__h2osoi_ice', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_ws__h2osoi_liq', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_ws__h2osoi_vol', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'col_ws__snow_depth', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__canopy_cond_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__latdeg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__londeg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__topi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lakestate_vars__lake_icefrac_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevlak)'}]}, {'name': 'lnd2atm_vars__nem_grc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'paramsshareinst__mino2lim', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'paramsshareinst__organic_max', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'soilhydrology_vars__zwt_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'soilhydrology_vars__zwt_perched_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'soilstate_vars__bsw_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__cellorg_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__rootfr_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__rootfr_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__rootr_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__smp_l_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__watsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'top_as__pbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pch4bot', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pco2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__po2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__tbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__agnpp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__annavg_agnpp', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__annavg_bgnpp', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__annsum_npp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__bgnpp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__rr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__tempavg_agnpp', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__tempavg_bgnpp', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__frootc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_bareground', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__wtcol', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_tran_veg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'elm_varcon__c_h_inv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '3'}]}, {'name': 'elm_varcon__d_con_g', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '3'}, {'lb': '1', 'ub': '2'}]}, {'name': 'elm_varcon__d_con_w', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '3'}, {'lb': '1', 'ub': '3'}]}, {'name': 'elm_varcon__denh2o', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__denice', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__grav', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__kh_tbase', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__kh_theta', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '3'}]}, {'name': 'elm_varcon__rgas', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rpi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__anoxia', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_cn', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_fates', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevdecomp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevdecomp_full', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevgrnd', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevlak', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsno', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsoi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__crop', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__graminoid', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__noveg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'sharedparamsmod__nlev_soildecomp_standard', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'timeinfomod__dtime_mod', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
})
