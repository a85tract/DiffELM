"""Machine-translated from WaterfluxType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from waterfluxtype_constants import *  # noqa: F401,F403
from waterfluxtype_use_constants import *  # noqa: F401,F403
import annualfluxdribbler_numpy as _ann
import column_varcon_numpy as _col
import columntype_numpy as _columntype
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import landunit_varcon_numpy as _land
import landunittype_numpy as _lan
import shr_infnan_mod_numpy as _shr_infnan_mod
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'init': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initallocate': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'inithistory': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initcold': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'reset': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(WATERFLUX_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'numf', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}}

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

def _make_annual_flux_dribbler_type():
    """factory for type(annual_flux_dribbler_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.name = None
    o.units = None
    o.allows_non_annual_delta = False
    o.dim1name = None
    o.name_subgrid = None
    o.bounds_subgrid_level = 0
    o.amount_to_dribble = None
    o.amount_from_this_timestep = None
    return o

def _make_waterflux_type():
    """factory for type(waterflux_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd_patch = None
    o.qflx_prec_grnd_col = None
    o.qflx_rain_grnd_patch = None
    o.qflx_rain_grnd_col = None
    o.qflx_snow_grnd_patch = None
    o.qflx_snow_grnd_col = None
    o.qflx_sub_snow_patch = None
    o.qflx_sub_snow_col = None
    o.qflx_sub_snow_vol_col = None
    o.qflx_evap_soi_patch = None
    o.qflx_evap_soi_col = None
    o.qflx_evap_veg_patch = None
    o.qflx_evap_veg_col = None
    o.qflx_evap_can_patch = None
    o.qflx_evap_can_col = None
    o.qflx_evap_tot_patch = None
    o.qflx_evap_tot_col = None
    o.qflx_evap_grnd_patch = None
    o.qflx_evap_grnd_col = None
    o.qflx_phs_neg_col = None
    o.qflx_snwcp_liq_patch = None
    o.qflx_snwcp_liq_col = None
    o.qflx_snwcp_ice_patch = None
    o.qflx_snwcp_ice_col = None
    o.qflx_tran_veg_patch = None
    o.qflx_tran_veg_col = None
    o.qflx_dew_snow_patch = None
    o.qflx_dew_snow_col = None
    o.qflx_dew_grnd_patch = None
    o.qflx_dew_grnd_col = None
    o.qflx_prec_intr_patch = None
    o.qflx_prec_intr_col = None
    o.qflx_ev_snow_patch = None
    o.qflx_ev_snow_col = None
    o.qflx_ev_soil_patch = None
    o.qflx_ev_soil_col = None
    o.qflx_ev_h2osfc_patch = None
    o.qflx_ev_h2osfc_col = None
    o.qflx_gross_evap_soil_col = None
    o.qflx_gross_infl_soil_col = None
    o.qflx_adv_col = None
    o.qflx_rootsoi_col = None
    o.qflx_rootsoi_frac_patch = None
    o.dwb_col = None
    o.qflx_infl_col = None
    o.qflx_surf_col = None
    o.qflx_drain_col = None
    o.qflx_totdrain_col = None
    o.qflx_top_soil_col = None
    o.qflx_h2osfc_to_ice_col = None
    o.qflx_h2osfc_surf_col = None
    o.qflx_snow_h2osfc_col = None
    o.qflx_drain_perched_col = None
    o.qflx_deficit_col = None
    o.qflx_floodc_col = None
    o.qflx_sl_top_soil_col = None
    o.qflx_snomelt_col = None
    o.qflx_snow_melt_col = None
    o.qflx_qrgwl_col = None
    o.qflx_runoff_col = None
    o.qflx_runoff_r_col = None
    o.qflx_runoff_u_col = None
    o.qflx_rsub_sat_col = None
    o.qflx_snofrz_lyr_col = None
    o.qflx_snofrz_col = None
    o.qflx_glcice_col = None
    o.qflx_glcice_frz_col = None
    o.qflx_glcice_melt_col = None
    o.qflx_drain_vr_col = None
    o.qflx_h2osfc2topsoi_col = None
    o.qflx_snow2topsoi_col = None
    o.qflx_lateral_col = None
    o.snow_sources_col = None
    o.snow_sinks_col = None
    o.qflx_liq_dynbal_grc = None
    o.qflx_ice_dynbal_grc = None
    o.qflx_irrig_patch = None
    o.qflx_real_irrig_patch = None
    o.qflx_surf_irrig_col = None
    o.qflx_grnd_irrig_col = None
    o.qflx_grnd_irrig_patch = None
    o.qflx_surf_irrig_patch = None
    o.qflx_supply_patch = None
    o.qflx_irrig_col = None
    o.qflx_irr_demand_col = None
    o.irrig_rate_patch = None
    o.qflx_over_supply_patch = None
    o.qflx_over_supply_col = None
    o.n_irrig_steps_left_patch = None
    o.mflx_infl_col_1d = None
    o.mflx_dew_col_1d = None
    o.mflx_et_col_1d = None
    o.mflx_drain_col_1d = None
    o.mflx_drain_perched_col_1d = None
    o.mflx_snowlyr_col_1d = None
    o.mflx_sub_snow_col_1d = None
    o.mflx_snowlyr_col = None
    o.mflx_neg_snow_col_1d = None
    o.mflx_infl_col = None
    o.mflx_dew_col = None
    o.mflx_snowlyr_disp_col = None
    o.mflx_sub_snow_col = None
    o.mflx_et_col = None
    o.mflx_drain_col = None
    o.mflx_recharge_col = None
    o.sapflow_patch = None
    return o

waterflux_vars = _make_waterflux_type()  # module state (UNKNOWN(TYPE(WATERFLUX_TYPE))), set by init

def init(this, bounds):
    """L160-L169 subroutine (machine-translated)."""
    # B001 <- L165-L165 AGENT_QUEUE: type-bound call this%initallocate with arguments
    raise NotImplementedError('type-bound call this%initallocate with arguments')  # B001
    # B002 <- L166-L166 AGENT_QUEUE: type-bound call this%inithistory with arguments
    raise NotImplementedError('type-bound call this%inithistory with arguments')  # B002
    # B003 <- L167-L167 AGENT_QUEUE: type-bound call this%initcold with arguments
    raise NotImplementedError('type-bound call this%initcold with arguments')  # B003
    return

def initallocate(this, bounds):
    """L172-L316 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    begg = 0
    endg = 0
    ncells = 0
    # B001 <- L192-L192
    begp = int(bounds.begp)
    # B002 <- L192-L192
    endp = int(bounds.endp)
    # B003 <- L193-L193
    begc = int(bounds.begc)
    # B004 <- L193-L193
    endc = int(bounds.endc)
    # B005 <- L194-L194
    begg = int(bounds.begg)
    # B006 <- L194-L194
    endg = int(bounds.endg)
    # B007 <- L196-L196
    this.qflx_prec_intr_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L196-L196
    this.qflx_prec_intr_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B009 <- L197-L197
    this.qflx_prec_grnd_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L197-L197
    this.qflx_prec_grnd_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B011 <- L198-L198
    this.qflx_rain_grnd_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L198-L198
    this.qflx_rain_grnd_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B013 <- L199-L199
    this.qflx_snow_grnd_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L199-L199
    this.qflx_snow_grnd_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B015 <- L200-L200
    this.qflx_sub_snow_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L200-L200
    this.qflx_sub_snow_patch[:] = 0.0
    # B017 <- L201-L201
    this.qflx_snwcp_liq_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L201-L201
    this.qflx_snwcp_liq_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B019 <- L202-L202
    this.qflx_snwcp_ice_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L202-L202
    this.qflx_snwcp_ice_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B021 <- L203-L203
    this.qflx_tran_veg_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L203-L203
    this.qflx_tran_veg_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B023 <- L205-L205
    this.qflx_dew_grnd_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L205-L205
    this.qflx_dew_grnd_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B025 <- L206-L206
    this.qflx_dew_snow_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L206-L206
    this.qflx_dew_snow_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B027 <- L208-L208
    this.qflx_prec_intr_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L208-L208
    this.qflx_prec_intr_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B029 <- L209-L209
    this.qflx_prec_grnd_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L209-L209
    this.qflx_prec_grnd_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B031 <- L210-L210
    this.qflx_rain_grnd_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L210-L210
    this.qflx_rain_grnd_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B033 <- L211-L211
    this.qflx_snow_grnd_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L211-L211
    this.qflx_snow_grnd_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B035 <- L212-L212
    this.qflx_sub_snow_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L212-L212
    this.qflx_sub_snow_col[:] = 0.0
    # B037 <- L213-L213
    this.qflx_snwcp_liq_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L213-L213
    this.qflx_snwcp_liq_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B039 <- L214-L214
    this.qflx_snwcp_ice_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L214-L214
    this.qflx_snwcp_ice_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B041 <- L215-L215
    this.qflx_tran_veg_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L215-L215
    this.qflx_tran_veg_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B043 <- L216-L216
    this.qflx_sub_snow_vol_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L216-L216
    this.qflx_sub_snow_vol_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B045 <- L217-L217
    this.qflx_evap_veg_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L217-L217
    this.qflx_evap_veg_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B047 <- L218-L218
    this.qflx_evap_can_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L218-L218
    this.qflx_evap_can_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B049 <- L219-L219
    this.qflx_evap_soi_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L219-L219
    this.qflx_evap_soi_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B051 <- L220-L220
    this.qflx_evap_tot_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L220-L220
    this.qflx_evap_tot_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B053 <- L221-L221
    this.qflx_evap_grnd_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L221-L221
    this.qflx_evap_grnd_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B055 <- L222-L222
    this.qflx_phs_neg_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L222-L222
    this.qflx_phs_neg_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B057 <- L223-L223
    this.qflx_dew_grnd_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L223-L223
    this.qflx_dew_grnd_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B059 <- L224-L224
    this.qflx_dew_snow_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L224-L224
    this.qflx_dew_snow_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B061 <- L225-L225
    this.qflx_evap_veg_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L225-L225
    this.qflx_evap_veg_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B063 <- L226-L226
    this.qflx_evap_can_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L226-L226
    this.qflx_evap_can_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B065 <- L227-L227
    this.qflx_evap_soi_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L227-L227
    this.qflx_evap_soi_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B067 <- L228-L228
    this.qflx_evap_tot_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L228-L228
    this.qflx_evap_tot_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B069 <- L229-L229
    this.qflx_evap_grnd_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L229-L229
    this.qflx_evap_grnd_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B071 <- L231-L231
    this.dwb_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L231-L231
    this.dwb_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B073 <- L232-L232
    this.qflx_ev_snow_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L232-L232
    this.qflx_ev_snow_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B075 <- L233-L233
    this.qflx_ev_snow_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B076 <- L233-L233
    this.qflx_ev_snow_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B077 <- L234-L234
    this.qflx_ev_soil_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L234-L234
    this.qflx_ev_soil_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B079 <- L235-L235
    this.qflx_ev_soil_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B080 <- L235-L235
    this.qflx_ev_soil_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B081 <- L236-L236
    this.qflx_ev_h2osfc_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B082 <- L236-L236
    this.qflx_ev_h2osfc_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B083 <- L237-L237
    this.qflx_ev_h2osfc_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L237-L237
    this.qflx_ev_h2osfc_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B085 <- L239-L239
    this.qflx_gross_evap_soil_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L239-L239
    this.qflx_gross_evap_soil_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B087 <- L240-L240
    this.qflx_gross_infl_soil_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L240-L240
    this.qflx_gross_infl_soil_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B089 <- L241-L241
    this.qflx_drain_vr_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B090 <- L241-L241
    this.qflx_drain_vr_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B091 <- L242-L242
    this.qflx_adv_col = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (0) + 1), dtype=np.float64)
    # B092 <- L242-L242
    this.qflx_adv_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B093 <- L243-L243
    this.qflx_rootsoi_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B094 <- L243-L243
    this.qflx_rootsoi_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B095 <- L244-L244
    this.qflx_rootsoi_frac_patch = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B096 <- L244-L244
    this.qflx_rootsoi_frac_patch[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B097 <- L245-L245
    this.qflx_infl_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L245-L245
    this.qflx_infl_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B099 <- L246-L246
    this.qflx_surf_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L246-L246
    this.qflx_surf_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B101 <- L247-L247
    this.qflx_totdrain_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L247-L247
    this.qflx_totdrain_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B103 <- L248-L248
    this.qflx_drain_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L248-L248
    this.qflx_drain_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B105 <- L249-L249
    this.qflx_top_soil_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L249-L249
    this.qflx_top_soil_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B107 <- L250-L250
    this.qflx_h2osfc_to_ice_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L250-L250
    this.qflx_h2osfc_to_ice_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B109 <- L251-L251
    this.qflx_h2osfc_surf_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L251-L251
    this.qflx_h2osfc_surf_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B111 <- L252-L252
    this.qflx_snow_h2osfc_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L252-L252
    this.qflx_snow_h2osfc_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B113 <- L253-L253
    this.qflx_snomelt_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L253-L253
    this.qflx_snomelt_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B115 <- L254-L254
    this.qflx_snow_melt_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L254-L254
    this.qflx_snow_melt_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B117 <- L255-L255
    this.qflx_snofrz_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L255-L255
    this.qflx_snofrz_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B119 <- L256-L256
    this.qflx_snofrz_lyr_col = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B120 <- L256-L256
    this.qflx_snofrz_lyr_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B121 <- L257-L257
    this.qflx_qrgwl_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B122 <- L257-L257
    this.qflx_qrgwl_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B123 <- L258-L258
    this.qflx_drain_perched_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L258-L258
    this.qflx_drain_perched_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B125 <- L259-L259
    this.qflx_deficit_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L259-L259
    this.qflx_deficit_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B127 <- L260-L260
    this.qflx_floodc_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B128 <- L260-L260
    this.qflx_floodc_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B129 <- L261-L261
    this.qflx_sl_top_soil_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B130 <- L261-L261
    this.qflx_sl_top_soil_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B131 <- L262-L262
    this.qflx_runoff_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B132 <- L262-L262
    this.qflx_runoff_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B133 <- L263-L263
    this.qflx_runoff_r_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B134 <- L263-L263
    this.qflx_runoff_r_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B135 <- L264-L264
    this.qflx_runoff_u_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B136 <- L264-L264
    this.qflx_runoff_u_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B137 <- L265-L265
    this.qflx_rsub_sat_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B138 <- L265-L265
    this.qflx_rsub_sat_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B139 <- L266-L266
    this.qflx_glcice_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B140 <- L266-L266
    this.qflx_glcice_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B141 <- L267-L267
    this.qflx_glcice_frz_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B142 <- L267-L267
    this.qflx_glcice_frz_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B143 <- L268-L268
    this.qflx_glcice_melt_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B144 <- L268-L268
    this.qflx_glcice_melt_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B145 <- L269-L269
    this.snow_sources_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B146 <- L269-L269
    this.snow_sources_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B147 <- L270-L270
    this.snow_sinks_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B148 <- L270-L270
    this.snow_sinks_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B149 <- L272-L272
    this.qflx_liq_dynbal_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B150 <- L272-L272
    this.qflx_liq_dynbal_grc[:] = _shr_infnan_mod.shr_infnan_nan
    # B151 <- L273-L273
    this.qflx_ice_dynbal_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B152 <- L273-L273
    this.qflx_ice_dynbal_grc[:] = _shr_infnan_mod.shr_infnan_nan
    # B153 <- L275-L275
    this.qflx_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B154 <- L275-L275
    this.qflx_irrig_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B155 <- L276-L276
    this.qflx_real_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B156 <- L276-L276
    this.qflx_real_irrig_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B157 <- L277-L277
    this.qflx_surf_irrig_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B158 <- L277-L277
    this.qflx_surf_irrig_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B159 <- L278-L278
    this.qflx_grnd_irrig_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B160 <- L278-L278
    this.qflx_grnd_irrig_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B161 <- L279-L279
    this.qflx_grnd_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B162 <- L279-L279
    this.qflx_grnd_irrig_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B163 <- L280-L280
    this.qflx_surf_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B164 <- L280-L280
    this.qflx_surf_irrig_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B165 <- L281-L281
    this.qflx_supply_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B166 <- L281-L281
    this.qflx_supply_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B167 <- L282-L282
    this.qflx_over_supply_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B168 <- L282-L282
    this.qflx_over_supply_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B169 <- L283-L283
    this.qflx_over_supply_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B170 <- L283-L283
    this.qflx_over_supply_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B171 <- L284-L284
    this.qflx_irrig_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B172 <- L284-L284
    this.qflx_irrig_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B173 <- L285-L285
    this.qflx_irr_demand_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B174 <- L285-L285
    this.qflx_irr_demand_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B175 <- L286-L286
    this.irrig_rate_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B176 <- L286-L286
    this.irrig_rate_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B177 <- L287-L287
    this.n_irrig_steps_left_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B178 <- L287-L287
    this.n_irrig_steps_left_patch[:] = 0
    # B179 <- L289-L289
    this.qflx_snow2topsoi_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B180 <- L289-L289
    this.qflx_snow2topsoi_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B181 <- L290-L290
    this.qflx_h2osfc2topsoi_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B182 <- L290-L290
    this.qflx_h2osfc2topsoi_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B183 <- L292-L292
    this.qflx_lateral_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B184 <- L292-L292
    this.qflx_lateral_col[:] = 0.0
    # B185 <- L294-L294
    ncells = ((endc - begc) + 1)
    # B186 <- L295-L295
    this.mflx_infl_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B187 <- L295-L295
    this.mflx_infl_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B188 <- L296-L296
    this.mflx_dew_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B189 <- L296-L296
    this.mflx_dew_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B190 <- L297-L297
    this.mflx_snowlyr_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B191 <- L297-L297
    this.mflx_snowlyr_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B192 <- L298-L298
    this.mflx_sub_snow_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B193 <- L298-L298
    this.mflx_sub_snow_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B194 <- L299-L299
    this.mflx_snowlyr_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B195 <- L299-L299
    this.mflx_snowlyr_col[:] = 0.0
    # B196 <- L300-L300
    this.mflx_neg_snow_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B197 <- L300-L300
    this.mflx_neg_snow_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B198 <- L302-L302
    ncells = ((((endc - begc) + 1)) * _elm_varpar.nlevgrnd)
    # B199 <- L303-L303
    this.mflx_et_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B200 <- L303-L303
    this.mflx_et_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B201 <- L304-L304
    this.mflx_drain_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B202 <- L304-L304
    this.mflx_drain_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B203 <- L305-L305
    this.mflx_drain_perched_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B204 <- L305-L305
    this.mflx_drain_perched_col_1d[:] = _shr_infnan_mod.shr_infnan_nan
    # B205 <- L307-L307
    this.mflx_infl_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B206 <- L307-L307
    this.mflx_infl_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B207 <- L308-L308
    this.mflx_dew_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B208 <- L308-L308
    this.mflx_dew_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B209 <- L309-L309
    this.mflx_snowlyr_disp_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B210 <- L309-L309
    this.mflx_snowlyr_disp_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B211 <- L310-L310
    this.mflx_sub_snow_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B212 <- L310-L310
    this.mflx_sub_snow_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B213 <- L311-L311
    this.mflx_et_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B214 <- L311-L311
    this.mflx_et_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B215 <- L312-L312
    this.mflx_drain_col = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B216 <- L312-L312
    this.mflx_drain_col[:, :] = _shr_infnan_mod.shr_infnan_nan
    # B217 <- L313-L313
    this.mflx_recharge_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B218 <- L313-L313
    this.mflx_recharge_col[:] = _shr_infnan_mod.shr_infnan_nan
    # B219 <- L314-L314
    this.sapflow_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B220 <- L314-L314
    this.sapflow_patch[:] = _shr_infnan_mod.shr_infnan_nan
    return

def inithistory(this, bounds):
    """L319-L345 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    begg = 0
    endg = 0
    active = ''
    data2dptr = None
    data1dptr = None
    # B001 <- L339-L339
    begp = int(bounds.begp)
    # B002 <- L339-L339
    endp = int(bounds.endp)
    # B003 <- L340-L340
    begc = int(bounds.begc)
    # B004 <- L340-L340
    endc = int(bounds.endc)
    # B005 <- L341-L341
    begg = int(bounds.begg)
    # B006 <- L341-L341
    endg = int(bounds.endg)
    return

def initcold(this, bounds):
    """L348-L394 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    # B001 <- L361-L361
    this.qflx_evap_grnd_patch[bounds.begp - 1:bounds.endp] = 0.0
    # B002 <- L362-L362
    this.qflx_dew_grnd_patch[bounds.begp - 1:bounds.endp] = 0.0
    # B003 <- L363-L363
    this.qflx_dew_snow_patch[bounds.begp - 1:bounds.endp] = 0.0
    # B004 <- L365-L365
    this.qflx_evap_grnd_col[bounds.begc - 1:bounds.endc] = 0.0
    # B005 <- L366-L366
    this.qflx_dew_grnd_col[bounds.begc - 1:bounds.endc] = 0.0
    # B006 <- L367-L367
    this.qflx_dew_snow_col[bounds.begc - 1:bounds.endc] = 0.0
    # B007 <- L369-L369
    this.qflx_phs_neg_col[bounds.begc - 1:bounds.endc] = 0.0
    # B008 <- L371-L371
    this.qflx_h2osfc_surf_col[bounds.begc - 1:bounds.endc] = 0.0
    # B009 <- L372-L372
    this.qflx_snow_melt_col[bounds.begc - 1:bounds.endc] = 0.0
    # B010 <- L374-L374
    this.dwb_col[bounds.begc - 1:bounds.endc] = 0.0
    # B011 <- L376-L383
    for c in range(bounds.begc, bounds.endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.qflx_drain_col[c - 1] = 0.0
            this.qflx_surf_col[c - 1] = 0.0
            this.qflx_irr_demand_col[c - 1] = 0.0
    # B012 <- L385-L392
    for p in range(bounds.begp, bounds.endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _veg.veg_pp.is_on_soil_col[p - 1]:
            this.n_irrig_steps_left_patch[p - 1] = 0
            this.irrig_rate_patch[p - 1] = 0.0
    return

def restart(this, bounds, ncid, flag):
    """L397-L423 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    dimlen = 0
    nump_global = 0
    err_code = 0
    do_io = False
    return ncid

def reset(this, bounds, numf, filter):
    """L426-L445 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    column = 0
    # B001 <- L440-L444
    for fc in range(1, numf + 1):
        column = filter[fc - 1]
        this.qflx_snow2topsoi_col[column - 1] = 0.0
        this.qflx_h2osfc2topsoi_col[column - 1] = 0.0
    return
