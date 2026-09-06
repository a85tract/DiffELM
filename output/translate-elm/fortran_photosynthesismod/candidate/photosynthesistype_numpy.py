"""Machine-translated from PhotosynthesisType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from photosynthesistype_constants import *  # noqa: F401,F403
from photosynthesistype_use_constants import *  # noqa: F401,F403
import column_varcon_numpy as _colu
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gri
import landunit_varcon_numpy as _land
import landunittype_numpy as _lan
import pftvarcon_numpy as _pftvarcon
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'init': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initallocate': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'inithistory': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initcold': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'timestepinit': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'photosyns_vars_timestepinit': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'newpatchinit': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTOSYNS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}}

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
        return np.array([math.log(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log(x)


def _f_vlog10(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([math.log10(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log10(x)


def _f_vpow(a: Any, b: Any) -> Any:
    """array ** : CPython scalar pow == gfortran (libm pow / squaring for
    int exponents); np.power is 1 ULP off either."""
    if _LIBM_STRICT:
        bc = np.broadcast(a, b)
        return np.array([x**y for x, y in bc]).reshape(bc.shape)
    return a**b


def _f_cfold(fn: Any, *args: Any) -> Any:
    """gfortran evaluates constant-argument intrinsics at COMPILE time
    with MPFR (correctly rounded) — that value matches no runtime libm
    (proven: gamma(1.8) differs from BOTH libgfortran and glibc)."""
    import mpmath as mp

    with mp.workprec(200):
        return float(getattr(mp, fn)(*[mp.mpf(float(a)) for a in args]))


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
    """Fortran SUM accumulates in array element order; np.sum is pairwise
    (eight partial sums past eight elements) and rounds differently. The
    whole-array sum folds left over the elements in Fortran order; a DIM
    reduction keeps NumPy's, which the ULP gate judges."""
    if axis is None and _LIBM_STRICT:
        flat = np.ravel(a, order="F")
        s = flat.dtype.type(0) if flat.dtype.kind in "fc" else 0
        for x in flat:
            s = s + x
        return s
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


def _f_min(*xs: Any) -> Any:
    """gfortran MIN (SSE minsd order, MEASURED): per fold step the FIRST
    operand's NaN is absorbed, the second's propagates:
    min(NaN,0)=0 but min(0,NaN)=NaN. Python's builtin min returns the
    first arg on NaN — a one-sided-NaN behavior trap."""
    r = xs[0]
    for b in xs[1:]:
        r = b if (r != r) else (r if r < b else b)
    return r


def _f_max(*xs: Any) -> Any:
    r = xs[0]
    for b in xs[1:]:
        r = b if (r != r) else (r if r > b else b)
    return r


def _f_vmin(a: Any, b: Any) -> Any:
    """elementwise gfortran MIN semantics (see _f_min)."""
    return np.where(np.isnan(a), b, np.where(a < b, a, b))


def _f_vmax(a: Any, b: Any) -> Any:
    return np.where(np.isnan(a), b, np.where(a > b, a, b))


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


def _f_list_write(*items: Any) -> Any:
    """gfortran list-directed internal WRITE shim.

    Byte-exact against reference probes: a record starts with one blank,
    strings print verbatim, ``int32`` becomes I12 plus a blank separator,
    ``real(8)`` becomes G25.17E3 plus a blank.

    Percent formatting throughout, deliberately. The point of this function
    is to reproduce another language's output byte for byte, and ``%`` is
    the spelling whose width, precision and sign rules match the Fortran
    edit descriptors it is emulating. Restating them in ``format`` would be
    a re-derivation of something already validated against real output.
    """
    out = " "
    for it in items:
        if isinstance(it, str):
            out += it
        elif isinstance(it, (int, np.integer)):
            out += "%12d " % int(it)  # noqa: UP031
        else:
            v = float(it)
            av = abs(v)
            if v == 0.0 or (0.1 <= av < 1e17):
                int_digits = 0 if av < 1.0 else len(str(int(av)))
                out += "%21.*f" % (17 - int_digits, v) + " " * 6  # noqa: UP031
            else:
                mant, ex = ("%.16E" % v).split("E")  # noqa: UP031
                out += ("%sE%+04d" % (mant, int(ex))).rjust(26) + " "  # noqa: UP031
    return out


_FMT_TOKEN = _re.compile(
    r"\s*(?:(?P<rep>\d+)?\s*(?P<ed>I\d+(?:\.\d+)?|F\d+\.\d+"
    r"|E[SN]?\d+\.\d+(?:E\d+)?|G\d+\.\d+|A(?:\d+)?|L\d+|\d*X|/"
    r"|'[^']*'|\"[^\"]*\"))\s*,?",
    _re.I,
)


def _f_fmt_write(fmt: str, *vals: Any) -> str:
    """Formatted internal WRITE (#16), for the edit descriptors the corpus
    uses: ``Iw[.m]``, ``Fw.d``, ``Ew.d`` / ``ESw.d``, ``Gw.d``, ``A[w]``,
    ``Lw``, ``nX``, ``/``, literals, repeat counts. Fortran field semantics:
    right-justified, asterisks on overflow, ``Iw.m`` zero-filled to ``m``
    digits, ``E`` as ``0.dddE+ee``."""
    body = fmt.strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1]
    out: list[str] = []
    values = list(vals)
    pos = 0
    while pos < len(body):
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
                out.append("\n")
            else:
                if not values:
                    return "".join(out)
                out.append(_fmt_one(u, values.pop(0)))
    return "".join(out)


def _fmt_one(u: str, v: Any) -> str:
    def fit(s: str, w: int) -> str:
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

def _make_photosyns_type():
    """factory for type(photosyns_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.c3flag_patch = None
    o.ac_patch = None
    o.aj_patch = None
    o.ap_patch = None
    o.ag_patch = None
    o.an_patch = None
    o.vcmax_z_patch = None
    o.vcmax25_top_patch = None
    o.cp_patch = None
    o.kc_patch = None
    o.ko_patch = None
    o.qe_patch = None
    o.tpu_z_patch = None
    o.kp_z_patch = None
    o.theta_cj_patch = None
    o.bbb_patch = None
    o.mbb_patch = None
    o.gs_mol_patch = None
    o.gb_mol_patch = None
    o.rh_leaf_patch = None
    o.alphapsnsun_patch = None
    o.alphapsnsha_patch = None
    o.rc13_canair_patch = None
    o.rc13_psnsun_patch = None
    o.rc13_psnsha_patch = None
    o.psnsun_patch = None
    o.psnsha_patch = None
    o.c13_psnsun_patch = None
    o.c13_psnsha_patch = None
    o.c14_psnsun_patch = None
    o.c14_psnsha_patch = None
    o.psnsun_z_patch = None
    o.psnsha_z_patch = None
    o.psnsun_wc_patch = None
    o.psnsha_wc_patch = None
    o.psnsun_wj_patch = None
    o.psnsha_wj_patch = None
    o.psnsun_wp_patch = None
    o.psnsha_wp_patch = None
    o.fpsn_patch = None
    o.fpsn_wc_patch = None
    o.fpsn_wj_patch = None
    o.fpsn_wp_patch = None
    o.lmrsun_patch = None
    o.lmrsha_patch = None
    o.lmrsun_z_patch = None
    o.lmrsha_z_patch = None
    o.cisun_z_patch = None
    o.cisha_z_patch = None
    o.rssun_z_patch = None
    o.rssha_z_patch = None
    o.rssun_patch = None
    o.rssha_patch = None
    o.psncanopy_patch = None
    o.lmrcanopy_patch = None
    o.ac_phs_patch = None
    o.aj_phs_patch = None
    o.ap_phs_patch = None
    o.ag_phs_patch = None
    o.an_sun_patch = None
    o.an_sha_patch = None
    o.vcmax_z_phs_patch = None
    o.kp_z_phs_patch = None
    o.tpu_z_phs_patch = None
    o.gs_mol_sun_patch = None
    o.gs_mol_sha_patch = None
    return o


def init(this, bounds):
    """L118-L127 subroutine (machine-translated)."""
    # B001 <- L123-L123 AGENT_QUEUE: type-bound call this%initallocate with arguments
    raise NotImplementedError('type-bound call this%initallocate with arguments')  # B001
    # B002 <- L124-L124 AGENT_QUEUE: type-bound call this%inithistory with arguments
    raise NotImplementedError('type-bound call this%inithistory with arguments')  # B002
    # B003 <- L125-L125 AGENT_QUEUE: type-bound call this%initcold with arguments
    raise NotImplementedError('type-bound call this%initcold with arguments')  # B003
    return

def initallocate(this, bounds):
    """L129-L219 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    # B001 <- L140-L140
    begp = int(bounds.begp)
    # B002 <- L140-L140
    endp = int(bounds.endp)
    # B003 <- L141-L141
    begc = int(bounds.begc)
    # B004 <- L141-L141
    endc = int(bounds.endc)
    # B005 <- L143-L143
    this.c3flag_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L143-L143
    this.c3flag_patch[:] = False
    # B007 <- L144-L144
    this.ac_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B008 <- L144-L144
    this.ac_patch[:, :] = SPVAL
    # B009 <- L145-L145
    this.aj_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B010 <- L145-L145
    this.aj_patch[:, :] = SPVAL
    # B011 <- L146-L146
    this.ap_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B012 <- L146-L146
    this.ap_patch[:, :] = SPVAL
    # B013 <- L147-L147
    this.ag_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B014 <- L147-L147
    this.ag_patch[:, :] = SPVAL
    # B015 <- L148-L148
    this.an_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B016 <- L148-L148
    this.an_patch[:, :] = SPVAL
    # B017 <- L149-L149
    this.vcmax_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B018 <- L149-L149
    this.vcmax_z_patch[:, :] = SPVAL
    # B019 <- L150-L150
    this.vcmax25_top_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L150-L150
    this.vcmax25_top_patch[:] = SPVAL
    # B021 <- L151-L151
    this.cp_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L151-L151
    this.cp_patch[:] = SPVAL
    # B023 <- L152-L152
    this.kc_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L152-L152
    this.kc_patch[:] = SPVAL
    # B025 <- L153-L153
    this.ko_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L153-L153
    this.ko_patch[:] = SPVAL
    # B027 <- L154-L154
    this.qe_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L154-L154
    this.qe_patch[:] = SPVAL
    # B029 <- L155-L155
    this.tpu_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B030 <- L155-L155
    this.tpu_z_patch[:, :] = SPVAL
    # B031 <- L156-L156
    this.kp_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B032 <- L156-L156
    this.kp_z_patch[:, :] = SPVAL
    # B033 <- L157-L157
    this.theta_cj_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L157-L157
    this.theta_cj_patch[:] = SPVAL
    # B035 <- L158-L158
    this.bbb_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L158-L158
    this.bbb_patch[:] = SPVAL
    # B037 <- L159-L159
    this.mbb_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L159-L159
    this.mbb_patch[:] = SPVAL
    # B039 <- L160-L160
    this.gb_mol_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L160-L160
    this.gb_mol_patch[:] = SPVAL
    # B041 <- L161-L161
    this.gs_mol_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B042 <- L161-L161
    this.gs_mol_patch[:, :] = SPVAL
    # B043 <- L162-L162
    this.rh_leaf_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L162-L162
    this.rh_leaf_patch[:] = SPVAL
    # B045 <- L164-L164
    this.psnsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L164-L164
    this.psnsun_patch[:] = SPVAL
    # B047 <- L165-L165
    this.psnsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L165-L165
    this.psnsha_patch[:] = SPVAL
    # B049 <- L166-L166
    this.c13_psnsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L166-L166
    this.c13_psnsun_patch[:] = SPVAL
    # B051 <- L167-L167
    this.c13_psnsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L167-L167
    this.c13_psnsha_patch[:] = SPVAL
    # B053 <- L168-L168
    this.c14_psnsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L168-L168
    this.c14_psnsun_patch[:] = SPVAL
    # B055 <- L169-L169
    this.c14_psnsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L169-L169
    this.c14_psnsha_patch[:] = SPVAL
    # B057 <- L171-L171
    this.psnsun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B058 <- L171-L171
    this.psnsun_z_patch[:, :] = SPVAL
    # B059 <- L172-L172
    this.psnsha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B060 <- L172-L172
    this.psnsha_z_patch[:, :] = SPVAL
    # B061 <- L173-L173
    this.psnsun_wc_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L173-L173
    this.psnsun_wc_patch[:] = SPVAL
    # B063 <- L174-L174
    this.psnsha_wc_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L174-L174
    this.psnsha_wc_patch[:] = SPVAL
    # B065 <- L175-L175
    this.psnsun_wj_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L175-L175
    this.psnsun_wj_patch[:] = SPVAL
    # B067 <- L176-L176
    this.psnsha_wj_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L176-L176
    this.psnsha_wj_patch[:] = SPVAL
    # B069 <- L177-L177
    this.psnsun_wp_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L177-L177
    this.psnsun_wp_patch[:] = SPVAL
    # B071 <- L178-L178
    this.psnsha_wp_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B072 <- L178-L178
    this.psnsha_wp_patch[:] = SPVAL
    # B073 <- L179-L179
    this.fpsn_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L179-L179
    this.fpsn_patch[:] = SPVAL
    # B075 <- L180-L180
    this.fpsn_wc_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B076 <- L180-L180
    this.fpsn_wc_patch[:] = SPVAL
    # B077 <- L181-L181
    this.fpsn_wj_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L181-L181
    this.fpsn_wj_patch[:] = SPVAL
    # B079 <- L182-L182
    this.fpsn_wp_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B080 <- L182-L182
    this.fpsn_wp_patch[:] = SPVAL
    # B081 <- L184-L184
    this.lmrsun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B082 <- L184-L184
    this.lmrsun_z_patch[:, :] = SPVAL
    # B083 <- L185-L185
    this.lmrsha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B084 <- L185-L185
    this.lmrsha_z_patch[:, :] = SPVAL
    # B085 <- L186-L186
    this.lmrsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B086 <- L186-L186
    this.lmrsun_patch[:] = SPVAL
    # B087 <- L187-L187
    this.lmrsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B088 <- L187-L187
    this.lmrsha_patch[:] = SPVAL
    # B089 <- L189-L189
    this.alphapsnsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B090 <- L189-L189
    this.alphapsnsun_patch[:] = SPVAL
    # B091 <- L190-L190
    this.alphapsnsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B092 <- L190-L190
    this.alphapsnsha_patch[:] = SPVAL
    # B093 <- L191-L191
    this.rc13_canair_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B094 <- L191-L191
    this.rc13_canair_patch[:] = SPVAL
    # B095 <- L192-L192
    this.rc13_psnsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B096 <- L192-L192
    this.rc13_psnsun_patch[:] = SPVAL
    # B097 <- L193-L193
    this.rc13_psnsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B098 <- L193-L193
    this.rc13_psnsha_patch[:] = SPVAL
    # B099 <- L195-L195
    this.cisun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B100 <- L195-L195
    this.cisun_z_patch[:, :] = SPVAL
    # B101 <- L196-L196
    this.cisha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B102 <- L196-L196
    this.cisha_z_patch[:, :] = SPVAL
    # B103 <- L198-L198
    this.rssun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B104 <- L198-L198
    this.rssun_z_patch[:, :] = SPVAL
    # B105 <- L199-L199
    this.rssha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B106 <- L199-L199
    this.rssha_z_patch[:, :] = SPVAL
    # B107 <- L200-L200
    this.rssun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B108 <- L200-L200
    this.rssun_patch[:] = SPVAL
    # B109 <- L201-L201
    this.rssha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B110 <- L201-L201
    this.rssha_patch[:] = SPVAL
    # B111 <- L203-L203
    this.psncanopy_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B112 <- L203-L203
    this.psncanopy_patch[:] = SPVAL
    # B113 <- L205-L205
    this.lmrcanopy_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B114 <- L205-L205
    this.lmrcanopy_patch[:] = SPVAL
    # B115 <- L207-L207
    this.ac_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B116 <- L207-L207
    this.ac_phs_patch[:, :, :] = SPVAL
    # B117 <- L208-L208
    this.aj_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B118 <- L208-L208
    this.aj_phs_patch[:, :, :] = SPVAL
    # B119 <- L209-L209
    this.ap_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B120 <- L209-L209
    this.ap_phs_patch[:, :, :] = SPVAL
    # B121 <- L210-L210
    this.ag_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B122 <- L210-L210
    this.ag_phs_patch[:, :, :] = SPVAL
    # B123 <- L211-L211
    this.an_sun_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B124 <- L211-L211
    this.an_sun_patch[:, :] = SPVAL
    # B125 <- L212-L212
    this.an_sha_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B126 <- L212-L212
    this.an_sha_patch[:, :] = SPVAL
    # B127 <- L213-L213
    this.vcmax_z_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B128 <- L213-L213
    this.vcmax_z_phs_patch[:, :, :] = SPVAL
    # B129 <- L214-L214
    this.tpu_z_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B130 <- L214-L214
    this.tpu_z_phs_patch[:, :, :] = SPVAL
    # B131 <- L215-L215
    this.kp_z_phs_patch = np.zeros(((endp) - (begp) + 1, 2, NLEVCAN), dtype=np.float64)
    # B132 <- L215-L215
    this.kp_z_phs_patch[:, :, :] = SPVAL
    # B133 <- L216-L216
    this.gs_mol_sun_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B134 <- L216-L216
    this.gs_mol_sun_patch[:, :] = SPVAL
    # B135 <- L217-L217
    this.gs_mol_sha_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B136 <- L217-L217
    this.gs_mol_sha_patch[:, :] = SPVAL
    return

def inithistory(this, bounds):
    """L221-L344 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    # B001 <- L234-L234
    begp = int(bounds.begp)
    # B002 <- L234-L234
    endp = int(bounds.endp)
    # B003 <- L236-L236
    this.rh_leaf_patch[begp - 1:endp] = SPVAL
    # B004 <- L237-L239
    pass  # hist_addfld1d (infra stub)
    # B005 <- L241-L241
    this.fpsn_patch[begp - 1:endp] = SPVAL
    # B006 <- L242-L244
    pass  # hist_addfld1d (infra stub)
    # B007 <- L246-L246
    this.fpsn_wc_patch[begp - 1:endp] = SPVAL
    # B008 <- L247-L249
    pass  # hist_addfld1d (infra stub)
    # B009 <- L251-L251
    this.fpsn_wj_patch[begp - 1:endp] = SPVAL
    # B010 <- L252-L254
    pass  # hist_addfld1d (infra stub)
    # B011 <- L256-L256
    this.fpsn_wp_patch[begp - 1:endp] = SPVAL
    # B012 <- L257-L259
    pass  # hist_addfld1d (infra stub)
    # B013 <- L261-L277
    if _elm_varctl.use_cn:
        this.psnsun_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnsha_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.vcmax25_top_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B014 <- L279-L289
    if _elm_varctl.use_c13:
        this.c13_psnsun_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.c13_psnsha_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B015 <- L291-L301
    if _elm_varctl.use_c14:
        this.c14_psnsun_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.c14_psnsha_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B016 <- L303-L318
    if _elm_varctl.use_c13:
        this.rc13_canair_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.rc13_psnsun_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.rc13_psnsha_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B017 <- L322-L332
    if _elm_varctl.use_c13:
        this.alphapsnsun_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.alphapsnsha_patch[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B018 <- L334-L334
    this.rssun_patch[begp - 1:endp] = SPVAL
    # B019 <- L335-L337
    pass  # hist_addfld1d (infra stub)
    # B020 <- L339-L339
    this.rssha_patch[begp - 1:endp] = SPVAL
    # B021 <- L340-L342
    pass  # hist_addfld1d (infra stub)
    return

def initcold(this, bounds):
    """L347-L379 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    l = 0
    # B001 <- L357-L377
    for p in range(bounds.begp, bounds.endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        this.lmrcanopy_patch[p - 1] = 0.0
        this.alphapsnsun_patch[p - 1] = SPVAL
        this.alphapsnsha_patch[p - 1] = SPVAL
        if _lan.lun_pp.ifspecial[l - 1]:
            this.psnsun_patch[p - 1] = 0.0
            this.psnsha_patch[p - 1] = 0.0
            if _elm_varctl.use_c13:
                this.c13_psnsun_patch[p - 1] = 0.0
                this.c13_psnsha_patch[p - 1] = 0.0
            if _elm_varctl.use_c14:
                this.c14_psnsun_patch[p - 1] = 0.0
                this.c14_psnsha_patch[p - 1] = 0.0
    return

def restart(this, bounds, ncid, flag):
    """L382-L412 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    j = 0
    c = 0
    readvar = False
    # B001 <- L398-L410
    if _elm_varctl.use_c13:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    return ncid

def timestepinit(this, bounds):
    """L414-L471 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    # B001 <- L429-L469
    for p in range(bounds.begp, bounds.endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (not _lan.lun_pp.lakpoi[l - 1]):
            this.psnsun_patch[p - 1] = 0.0
            this.psnsun_wc_patch[p - 1] = 0.0
            this.psnsun_wj_patch[p - 1] = 0.0
            this.psnsun_wp_patch[p - 1] = 0.0
            this.vcmax25_top_patch[p - 1] = 0.0
            this.psnsha_patch[p - 1] = 0.0
            this.psnsha_wc_patch[p - 1] = 0.0
            this.psnsha_wj_patch[p - 1] = 0.0
            this.psnsha_wp_patch[p - 1] = 0.0
            this.fpsn_patch[p - 1] = 0.0
            this.fpsn_wc_patch[p - 1] = 0.0
            this.fpsn_wj_patch[p - 1] = 0.0
            this.fpsn_wp_patch[p - 1] = 0.0
            if _elm_varctl.use_c13:
                this.alphapsnsun_patch[p - 1] = 0.0
                this.alphapsnsha_patch[p - 1] = 0.0
                this.c13_psnsun_patch[p - 1] = 0.0
                this.c13_psnsha_patch[p - 1] = 0.0
            if _elm_varctl.use_c14:
                this.c14_psnsun_patch[p - 1] = 0.0
                this.c14_psnsha_patch[p - 1] = 0.0
        if ((((_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]) or (_lan.lun_pp.itype[l - 1] == _land.ISTICE)) or (_lan.lun_pp.itype[l - 1] == _land.ISTICE_MEC)) or (_lan.lun_pp.itype[l - 1] == _land.ISTWET)):
            if _elm_varctl.use_c13:
                this.rc13_canair_patch[p - 1] = 0.0
                this.rc13_psnsun_patch[p - 1] = 0.0
                this.rc13_psnsha_patch[p - 1] = 0.0
    return

def photosyns_vars_timestepinit(photosyns_vars, bounds):
    """L474-L529 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    # B001 <- L489-L527
    for p in range(bounds.begp, bounds.endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (not _lan.lun_pp.lakpoi[l - 1]):
            photosyns_vars.psnsun_patch[p - 1] = 0.0
            photosyns_vars.psnsun_wc_patch[p - 1] = 0.0
            photosyns_vars.psnsun_wj_patch[p - 1] = 0.0
            photosyns_vars.psnsun_wp_patch[p - 1] = 0.0
            photosyns_vars.psnsha_patch[p - 1] = 0.0
            photosyns_vars.psnsha_wc_patch[p - 1] = 0.0
            photosyns_vars.psnsha_wj_patch[p - 1] = 0.0
            photosyns_vars.psnsha_wp_patch[p - 1] = 0.0
            photosyns_vars.fpsn_patch[p - 1] = 0.0
            photosyns_vars.fpsn_wc_patch[p - 1] = 0.0
            photosyns_vars.fpsn_wj_patch[p - 1] = 0.0
            photosyns_vars.fpsn_wp_patch[p - 1] = 0.0
            if _elm_varctl.use_c13:
                photosyns_vars.alphapsnsun_patch[p - 1] = 0.0
                photosyns_vars.alphapsnsha_patch[p - 1] = 0.0
                photosyns_vars.c13_psnsun_patch[p - 1] = 0.0
                photosyns_vars.c13_psnsha_patch[p - 1] = 0.0
            if _elm_varctl.use_c14:
                photosyns_vars.c14_psnsun_patch[p - 1] = 0.0
                photosyns_vars.c14_psnsha_patch[p - 1] = 0.0
        if ((((_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]) or (_lan.lun_pp.itype[l - 1] == _land.ISTICE)) or (_lan.lun_pp.itype[l - 1] == _land.ISTICE_MEC)) or (_lan.lun_pp.itype[l - 1] == _land.ISTWET)):
            if _elm_varctl.use_c13:
                photosyns_vars.rc13_canair_patch[p - 1] = 0.0
                photosyns_vars.rc13_psnsun_patch[p - 1] = 0.0
                photosyns_vars.rc13_psnsha_patch[p - 1] = 0.0
    return photosyns_vars

def newpatchinit(this, p):
    """L531-L562 subroutine (machine-translated)."""
    # B001 <- L542-L548
    if _elm_varctl.use_c13:
        this.alphapsnsun_patch[p - 1] = 0.0
        this.alphapsnsha_patch[p - 1] = 0.0
        this.rc13_canair_patch[p - 1] = 0.0
        this.rc13_psnsun_patch[p - 1] = 0.0
        this.rc13_psnsha_patch[p - 1] = 0.0
    # B002 <- L550-L550
    this.psnsun_patch[p - 1] = 0.0
    # B003 <- L551-L551
    this.psnsha_patch[p - 1] = 0.0
    # B004 <- L553-L556
    if _elm_varctl.use_c13:
        this.c13_psnsun_patch[p - 1] = 0.0
        this.c13_psnsha_patch[p - 1] = 0.0
    # B005 <- L557-L560
    if _elm_varctl.use_c14:
        this.c14_psnsun_patch[p - 1] = 0.0
        this.c14_psnsha_patch[p - 1] = 0.0
    return


# Flattened adapters for the differential gate (recast.transform.numpy.flat).
class _Record:
    def __init__(self, **fields):
        self.__dict__.update(fields)

def photosyns_vars_timestepinit_flat(np_, bounds__begp, bounds__endp, lun_pp__itype, lun_pp__lakpoi, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch, veg_pp__is_on_crop_col, veg_pp__is_on_soil_col, veg_pp__landunit, elm_varctl__use_c13, elm_varctl__use_c14):
    bounds = _Record(begp=bounds__begp, endp=bounds__endp)
    import landunittype_numpy as _landunittype
    if not hasattr(getattr(_landunittype, 'lun_pp', None), '__dict__'):
        _landunittype.lun_pp = _Record()
    _landunittype.lun_pp.itype = lun_pp__itype
    _landunittype.lun_pp.lakpoi = lun_pp__lakpoi
    photosyns_vars = _Record(alphapsnsha_patch=photosyns_vars__alphapsnsha_patch, alphapsnsun_patch=photosyns_vars__alphapsnsun_patch, c13_psnsha_patch=photosyns_vars__c13_psnsha_patch, c13_psnsun_patch=photosyns_vars__c13_psnsun_patch, c14_psnsha_patch=photosyns_vars__c14_psnsha_patch, c14_psnsun_patch=photosyns_vars__c14_psnsun_patch, fpsn_patch=photosyns_vars__fpsn_patch, fpsn_wc_patch=photosyns_vars__fpsn_wc_patch, fpsn_wj_patch=photosyns_vars__fpsn_wj_patch, fpsn_wp_patch=photosyns_vars__fpsn_wp_patch, psnsha_patch=photosyns_vars__psnsha_patch, psnsha_wc_patch=photosyns_vars__psnsha_wc_patch, psnsha_wj_patch=photosyns_vars__psnsha_wj_patch, psnsha_wp_patch=photosyns_vars__psnsha_wp_patch, psnsun_patch=photosyns_vars__psnsun_patch, psnsun_wc_patch=photosyns_vars__psnsun_wc_patch, psnsun_wj_patch=photosyns_vars__psnsun_wj_patch, psnsun_wp_patch=photosyns_vars__psnsun_wp_patch, rc13_canair_patch=photosyns_vars__rc13_canair_patch, rc13_psnsha_patch=photosyns_vars__rc13_psnsha_patch, rc13_psnsun_patch=photosyns_vars__rc13_psnsun_patch)
    import vegetationtype_numpy as _vegetationtype
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.is_on_crop_col = veg_pp__is_on_crop_col
    _vegetationtype.veg_pp.is_on_soil_col = veg_pp__is_on_soil_col
    _vegetationtype.veg_pp.landunit = veg_pp__landunit
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c13 = elm_varctl__use_c13
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c14 = elm_varctl__use_c14
    _out = photosyns_vars_timestepinit(photosyns_vars=photosyns_vars, bounds=bounds)
    _out = (_out,)
    photosyns_vars_, = _out
    photosyns_vars__alphapsnsha_patch = photosyns_vars.alphapsnsha_patch
    photosyns_vars__alphapsnsun_patch = photosyns_vars.alphapsnsun_patch
    photosyns_vars__c13_psnsha_patch = photosyns_vars.c13_psnsha_patch
    photosyns_vars__c13_psnsun_patch = photosyns_vars.c13_psnsun_patch
    photosyns_vars__c14_psnsha_patch = photosyns_vars.c14_psnsha_patch
    photosyns_vars__c14_psnsun_patch = photosyns_vars.c14_psnsun_patch
    photosyns_vars__fpsn_patch = photosyns_vars.fpsn_patch
    photosyns_vars__fpsn_wc_patch = photosyns_vars.fpsn_wc_patch
    photosyns_vars__fpsn_wj_patch = photosyns_vars.fpsn_wj_patch
    photosyns_vars__fpsn_wp_patch = photosyns_vars.fpsn_wp_patch
    photosyns_vars__psnsha_patch = photosyns_vars.psnsha_patch
    photosyns_vars__psnsha_wc_patch = photosyns_vars.psnsha_wc_patch
    photosyns_vars__psnsha_wj_patch = photosyns_vars.psnsha_wj_patch
    photosyns_vars__psnsha_wp_patch = photosyns_vars.psnsha_wp_patch
    photosyns_vars__psnsun_patch = photosyns_vars.psnsun_patch
    photosyns_vars__psnsun_wc_patch = photosyns_vars.psnsun_wc_patch
    photosyns_vars__psnsun_wj_patch = photosyns_vars.psnsun_wj_patch
    photosyns_vars__psnsun_wp_patch = photosyns_vars.psnsun_wp_patch
    photosyns_vars__rc13_canair_patch = photosyns_vars.rc13_canair_patch
    photosyns_vars__rc13_psnsha_patch = photosyns_vars.rc13_psnsha_patch
    photosyns_vars__rc13_psnsun_patch = photosyns_vars.rc13_psnsun_patch
    return photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch

_SIGNATURES.update({
    'photosyns_vars_timestepinit_flat': {'kind': 'subroutine', 'args': [{'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'lun_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__lakpoi', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_canair_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_on_crop_col', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_on_soil_col', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__landunit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'elm_varctl__use_c13', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c14', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
})
