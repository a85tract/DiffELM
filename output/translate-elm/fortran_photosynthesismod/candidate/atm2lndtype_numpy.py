"""Machine-translated from atm2lndType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from atm2lndtype_constants import *  # noqa: F401,F403
from atm2lndtype_use_constants import *  # noqa: F401,F403
import elm_time_manager_numpy as _elm_time_manager
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import shr_infnan_mod_numpy as _shr_infnan_mod
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'init': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initallocate': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'inithistory': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initaccbuffer': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initaccvars': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'updateaccvars': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(ATM2LND_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}}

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


def init(this, bounds):
    """L154-L162 subroutine (machine-translated)."""
    # B001 <- L159-L159 AGENT_QUEUE: type-bound call this%initallocate with arguments
    raise NotImplementedError('type-bound call this%initallocate with arguments')  # B001
    # B002 <- L160-L160 AGENT_QUEUE: type-bound call this%inithistory with arguments
    raise NotImplementedError('type-bound call this%inithistory with arguments')  # B002
    return

def initallocate(this, bounds):
    """L165-L290 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    ival = np.float64('0.0')  # declared initializer
    ival_float = np.float64('0.0')  # declared initializer
    ival_int = 0  # declared initializer
    ival_short = 0  # declared initializer
    begg = 0
    endg = 0
    begc = 0
    endc = 0
    begp = 0
    endp = 0
    # B001 <- L184-L184
    begg = int(bounds.begg)
    # B002 <- L184-L184
    endg = int(bounds.endg)
    # B003 <- L185-L185
    begc = int(bounds.begc)
    # B004 <- L185-L185
    endc = int(bounds.endc)
    # B005 <- L186-L186
    begp = int(bounds.begp)
    # B006 <- L186-L186
    endp = int(bounds.endp)
    # B007 <- L191-L191
    this.forc_u_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B008 <- L191-L191
    this.forc_u_grc[:] = ival
    # B009 <- L192-L192
    this.forc_v_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B010 <- L192-L192
    this.forc_v_grc[:] = ival
    # B011 <- L193-L193
    this.forc_wind_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B012 <- L193-L193
    this.forc_wind_grc[:] = ival
    # B013 <- L194-L194
    this.forc_rh_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B014 <- L194-L194
    this.forc_rh_grc[:] = ival
    # B015 <- L195-L195
    this.forc_hgt_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B016 <- L195-L195
    this.forc_hgt_grc[:] = ival
    # B017 <- L196-L196
    this.forc_hgt_u_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B018 <- L196-L196
    this.forc_hgt_u_grc[:] = ival
    # B019 <- L197-L197
    this.forc_hgt_t_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B020 <- L197-L197
    this.forc_hgt_t_grc[:] = ival
    # B021 <- L198-L198
    this.forc_hgt_q_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B022 <- L198-L198
    this.forc_hgt_q_grc[:] = ival
    # B023 <- L199-L199
    this.forc_vp_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B024 <- L199-L199
    this.forc_vp_grc[:] = ival
    # B025 <- L200-L200
    this.forc_pco2_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B026 <- L200-L200
    this.forc_pco2_grc[:] = ival
    # B027 <- L201-L201
    this.forc_solad_grc = np.zeros(((endg) - (begg) + 1, NUMRAD), dtype=np.float64)
    # B028 <- L201-L201
    this.forc_solad_grc[:, :] = ival
    # B029 <- L202-L202
    this.forc_solai_grc = np.zeros(((endg) - (begg) + 1, NUMRAD), dtype=np.float64)
    # B030 <- L202-L202
    this.forc_solai_grc[:, :] = ival
    # B031 <- L203-L203
    this.forc_solar_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B032 <- L203-L203
    this.forc_solar_grc[:] = ival
    # B033 <- L204-L204
    this.forc_ndep_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B034 <- L204-L204
    this.forc_ndep_grc[:] = ival
    # B035 <- L205-L205
    this.forc_pdep_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B036 <- L205-L205
    this.forc_pdep_grc[:] = ival
    # B037 <- L206-L206
    this.forc_pc13o2_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B038 <- L206-L206
    this.forc_pc13o2_grc[:] = ival
    # B039 <- L207-L207
    this.forc_po2_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B040 <- L207-L207
    this.forc_po2_grc[:] = ival
    # B041 <- L208-L208
    this.forc_aer_grc = np.zeros(((endg) - (begg) + 1, I_14), dtype=np.float64)
    # B042 <- L208-L208
    this.forc_aer_grc[:, :] = ival
    # B043 <- L209-L209
    this.forc_pch4_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B044 <- L209-L209
    this.forc_pch4_grc[:] = ival
    # B045 <- L212-L212
    this.forc_t_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B046 <- L212-L212
    this.forc_t_not_downscaled_grc[:] = ival
    # B047 <- L213-L213
    this.forc_q_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B048 <- L213-L213
    this.forc_q_not_downscaled_grc[:] = ival
    # B049 <- L214-L214
    this.forc_pbot_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B050 <- L214-L214
    this.forc_pbot_not_downscaled_grc[:] = ival
    # B051 <- L215-L215
    this.forc_th_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B052 <- L215-L215
    this.forc_th_not_downscaled_grc[:] = ival
    # B053 <- L216-L216
    this.forc_rho_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B054 <- L216-L216
    this.forc_rho_not_downscaled_grc[:] = ival
    # B055 <- L217-L217
    this.forc_lwrad_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B056 <- L217-L217
    this.forc_lwrad_not_downscaled_grc[:] = ival
    # B057 <- L218-L218
    this.forc_rain_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B058 <- L218-L218
    this.forc_rain_not_downscaled_grc[:] = ival
    # B059 <- L219-L219
    this.forc_snow_not_downscaled_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B060 <- L219-L219
    this.forc_snow_not_downscaled_grc[:] = ival
    # B061 <- L222-L222
    this.forc_t_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L222-L222
    this.forc_t_downscaled_col[:] = ival
    # B063 <- L223-L223
    this.forc_q_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L223-L223
    this.forc_q_downscaled_col[:] = ival
    # B065 <- L224-L224
    this.forc_pbot_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L224-L224
    this.forc_pbot_downscaled_col[:] = ival
    # B067 <- L225-L225
    this.forc_th_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L225-L225
    this.forc_th_downscaled_col[:] = ival
    # B069 <- L226-L226
    this.forc_rho_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L226-L226
    this.forc_rho_downscaled_col[:] = ival
    # B071 <- L227-L227
    this.forc_lwrad_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L227-L227
    this.forc_lwrad_downscaled_col[:] = ival
    # B073 <- L228-L228
    this.forc_rain_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B074 <- L228-L228
    this.forc_rain_downscaled_col[:] = ival
    # B075 <- L229-L229
    this.forc_snow_downscaled_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B076 <- L229-L229
    this.forc_snow_downscaled_col[:] = ival
    # B077 <- L232-L232
    this.forc_flood_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B078 <- L232-L232
    this.forc_flood_grc[:] = ival
    # B079 <- L233-L233
    this.volr_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B080 <- L233-L233
    this.volr_grc[:] = ival
    # B081 <- L234-L234
    this.volrmch_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B082 <- L234-L234
    this.volrmch_grc[:] = ival
    # B083 <- L235-L235
    this.supply_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B084 <- L235-L235
    this.supply_grc[:] = ival
    # B085 <- L236-L236
    this.deficit_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B086 <- L236-L236
    this.deficit_grc[:] = ival
    # B087 <- L237-L237
    this.h2orof_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B088 <- L237-L237
    this.h2orof_grc[:] = ival
    # B089 <- L238-L238
    this.frac_h2orof_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B090 <- L238-L238
    this.frac_h2orof_grc[:] = ival
    # B091 <- L241-L241
    this.bc_precip_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B092 <- L241-L241
    this.bc_precip_grc[:] = ival
    # B093 <- L242-L242
    this.af_precip_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B094 <- L242-L242
    this.af_precip_grc[:] = ival
    # B095 <- L243-L243
    this.af_uwind_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B096 <- L243-L243
    this.af_uwind_grc[:] = ival
    # B097 <- L244-L244
    this.af_vwind_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B098 <- L244-L244
    this.af_vwind_grc[:] = ival
    # B099 <- L245-L245
    this.af_tbot_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B100 <- L245-L245
    this.af_tbot_grc[:] = ival
    # B101 <- L246-L246
    this.af_pbot_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B102 <- L246-L246
    this.af_pbot_grc[:] = ival
    # B103 <- L247-L247
    this.af_shum_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B104 <- L247-L247
    this.af_shum_grc[:] = ival
    # B105 <- L248-L248
    this.af_swdn_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B106 <- L248-L248
    this.af_swdn_grc[:] = ival
    # B107 <- L249-L249
    this.af_lwdn_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B108 <- L249-L249
    this.af_lwdn_grc[:] = ival
    # B109 <- L251-L251
    this.fsd24_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B110 <- L251-L251
    this.fsd24_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B111 <- L252-L252
    this.fsd240_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B112 <- L252-L252
    this.fsd240_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B113 <- L253-L253
    this.fsi24_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B114 <- L253-L253
    this.fsi24_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B115 <- L254-L254
    this.fsi240_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B116 <- L254-L254
    this.fsi240_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B117 <- L255-L255
    this.prec10_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B118 <- L255-L255
    this.prec10_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B119 <- L256-L256
    this.prec60_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B120 <- L256-L256
    this.prec60_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B121 <- L257-L257
    this.prec365_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B122 <- L257-L257
    this.prec365_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B123 <- L258-L262
    if _elm_varctl.use_fates:
        this.prec24_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.prec24_patch[:] = _shr_infnan_mod.shr_infnan_nan
        this.rh24_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.rh24_patch[:] = _shr_infnan_mod.shr_infnan_nan
        this.wind24_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.wind24_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B124 <- L263-L263
    this.t_mo_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B125 <- L263-L263
    this.t_mo_patch[:] = _shr_infnan_mod.shr_infnan_nan
    # B126 <- L264-L264
    this.t_mo_min_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B127 <- L264-L264
    this.t_mo_min_patch[:] = SPVAL
    # B128 <- L265-L271
    if _elm_varctl.use_fan:
        this.forc_ndep_mgrz_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_ndep_mgrz_grc[:] = ival
        this.forc_ndep_past_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_ndep_past_grc[:] = ival
        this.forc_ndep_urea_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_ndep_urea_grc[:] = ival
        this.forc_ndep_nitr_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_ndep_nitr_grc[:] = ival
        this.forc_soilph_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_soilph_grc[:] = ival
    # B129 <- L273-L273
    this.forc_uovern = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
    # B130 <- L273-L273
    this.forc_uovern[:] = ival
    # B131 <- L275-L288
    if _elm_varctl.use_finetop_rad:
        this.f_short_dir = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.f_short_dir[:] = SPVAL
        this.f_short_dif = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.f_short_dif[:] = SPVAL
        this.f_short_refl = np.zeros(((endg) - (begg) + 1, NUMRAD), dtype=np.float64)
        this.f_short_refl[:, :] = SPVAL
        this.f_long_dif = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.f_long_dif[:] = SPVAL
        this.f_long_refl = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.f_long_refl[:] = SPVAL
        this.sza = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.sza[:] = SPVAL
        this.saa = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.saa[:] = SPVAL
        this.cosinc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.cosinc[:] = SPVAL
        this.forc_solad_pp_grc = np.zeros(((endg) - (begg) + 1, NUMRAD), dtype=np.float64)
        this.forc_solad_pp_grc[:, :] = ival
        this.forc_solai_pp_grc = np.zeros(((endg) - (begg) + 1, NUMRAD), dtype=np.float64)
        this.forc_solai_pp_grc[:, :] = ival
        this.forc_solar_pp_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_solar_pp_grc[:] = ival
        this.forc_lwrad_not_downscaled_pp_grc = np.zeros(((endg) - (begg) + 1,), dtype=np.float64)
        this.forc_lwrad_not_downscaled_pp_grc[:] = ival
    return

def inithistory(this, bounds):
    """L293-L519 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begg = 0
    endg = 0
    begp = 0
    endp = 0
    # B001 <- L307-L307
    begg = int(bounds.begg)
    # B002 <- L307-L307
    endg = int(bounds.endg)
    # B003 <- L308-L308
    begp = int(bounds.begp)
    # B004 <- L308-L308
    endp = int(bounds.endp)
    # B005 <- L310-L310
    this.forc_flood_grc[begg - 1:endg] = SPVAL
    # B006 <- L311-L313
    pass  # hist_addfld1d (infra stub)
    # B007 <- L315-L315
    this.volr_grc[begg - 1:endg] = SPVAL
    # B008 <- L316-L318
    pass  # hist_addfld1d (infra stub)
    # B009 <- L320-L320
    this.volrmch_grc[begg - 1:endg] = SPVAL
    # B010 <- L321-L323
    pass  # hist_addfld1d (infra stub)
    # B011 <- L325-L325
    this.supply_grc[begg - 1:endg] = SPVAL
    # B012 <- L326-L328
    pass  # hist_addfld1d (infra stub)
    # B013 <- L330-L330
    this.deficit_grc[begg - 1:endg] = SPVAL
    # B014 <- L331-L333
    pass  # hist_addfld1d (infra stub)
    # B015 <- L335-L335
    this.h2orof_grc[begg - 1:endg] = SPVAL
    # B016 <- L336-L338
    pass  # hist_addfld1d (infra stub)
    # B017 <- L340-L340
    this.frac_h2orof_grc[begg - 1:endg] = SPVAL
    # B018 <- L341-L343
    pass  # hist_addfld1d (infra stub)
    # B019 <- L351-L353
    pass  # hist_addfld1d (infra stub)
    # B020 <- L370-L370
    this.forc_solar_grc[begg - 1:endg] = SPVAL
    # B021 <- L371-L373
    pass  # hist_addfld1d (infra stub)
    # B022 <- L387-L387
    this.forc_t_not_downscaled_grc[begg - 1:endg] = SPVAL
    # B023 <- L388-L390
    pass  # hist_addfld1d (infra stub)
    # B024 <- L392-L392
    this.forc_pbot_not_downscaled_grc[begg - 1:endg] = SPVAL
    # B025 <- L393-L395
    pass  # hist_addfld1d (infra stub)
    # B026 <- L397-L397
    this.forc_rain_not_downscaled_grc[begg - 1:endg] = SPVAL
    # B027 <- L398-L400
    pass  # hist_addfld1d (infra stub)
    # B028 <- L402-L402
    this.forc_lwrad_not_downscaled_grc[begg - 1:endg] = SPVAL
    # B029 <- L403-L405
    pass  # hist_addfld1d (infra stub)
    # B030 <- L432-L432
    this.forc_q_not_downscaled_grc[begg - 1:endg] = SPVAL
    # B031 <- L433-L435
    pass  # hist_addfld1d (infra stub)
    # B032 <- L449-L449
    this.fsi24_patch[begp - 1:endp] = SPVAL
    # B033 <- L450-L452
    pass  # hist_addfld1d (infra stub)
    # B034 <- L454-L454
    this.fsi240_patch[begp - 1:endp] = SPVAL
    # B035 <- L455-L457
    pass  # hist_addfld1d (infra stub)
    # B036 <- L459-L459
    this.fsd24_patch[begp - 1:endp] = SPVAL
    # B037 <- L460-L462
    pass  # hist_addfld1d (infra stub)
    # B038 <- L464-L464
    this.fsd240_patch[begp - 1:endp] = SPVAL
    # B039 <- L465-L467
    pass  # hist_addfld1d (infra stub)
    # B040 <- L469-L517
    if _elm_varctl.use_finetop_rad:
        this.f_short_dir[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_short_dif[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_short_refl[begg - 1:endg, :] = SPVAL
        pass  # hist_addfld2d (infra stub)
        this.f_long_dif[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_long_refl[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.forc_solad_pp_grc[begg - 1:endg, :] = SPVAL
        pass  # hist_addfld2d (infra stub)
        this.forc_solai_pp_grc[begg - 1:endg, :] = SPVAL
        pass  # hist_addfld2d (infra stub)
        this.forc_solar_pp_grc[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.forc_lwrad_not_downscaled_pp_grc[begg - 1:endg] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.forc_solad_pp_grc[begg - 1:endg, :] = 0.0
        this.forc_solai_pp_grc[begg - 1:endg, :] = 0.0
    return

def initaccbuffer(this, bounds):
    """L522-L583 subroutine (machine-translated)."""
    # B001 <- L538-L538
    this.fsd24_patch[bounds.begp - 1:bounds.endp] = SPVAL
    # B002 <- L539-L541 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B002
    # B003 <- L543-L543
    this.fsd240_patch[bounds.begp - 1:bounds.endp] = SPVAL
    # B004 <- L544-L546 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B004
    # B005 <- L548-L548
    this.fsi24_patch[bounds.begp - 1:bounds.endp] = SPVAL
    # B006 <- L549-L551 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B006
    # B007 <- L553-L553
    this.fsi240_patch[bounds.begp - 1:bounds.endp] = SPVAL
    # B008 <- L554-L556 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B008
    # B009 <- L558-L566 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B009
    # B010 <- L568-L581 AGENT_QUEUE: call to external subroutine 'init_accum_field'
    raise NotImplementedError("call to external subroutine 'init_accum_field'")  # B010
    return

def initaccvars(this, bounds):
    """L586-L655 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    nstep = 0
    ier = 0
    rbufslp = None
    # B001 <- L609-L609
    begp = int(bounds.begp)
    # B002 <- L609-L609
    endp = int(bounds.endp)
    # B003 <- L612-L612
    rbufslp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L613-L617
    if (ier != 0):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B005 <- L620-L620
    nstep = _elm_time_manager.get_nstep()
    # B006 <- L622-L622 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B006
    # B007 <- L623-L623
    this.fsd24_patch[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B008 <- L625-L625 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B008
    # B009 <- L626-L626
    this.fsd240_patch[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B010 <- L628-L628 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B010
    # B011 <- L629-L629
    this.fsi24_patch[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B012 <- L631-L631 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B012
    # B013 <- L632-L632
    this.fsi240_patch[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B014 <- L634-L640 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B014
    # B015 <- L642-L651 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B015
    # B016 <- L653-L653
    rbufslp = None
    return

def updateaccvars(this, bounds):
    """L658-L747 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    g = 0
    c = 0
    p = 0
    dtime = 0
    nstep = 0
    ier = 0
    begp = 0
    endp = 0
    rbufslp = None
    # B001 <- L677-L677
    begp = int(bounds.begp)
    # B002 <- L677-L677
    endp = int(bounds.endp)
    # B003 <- L679-L679
    nstep = _elm_time_manager.get_nstep()
    # B004 <- L683-L683
    rbufslp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B005 <- L684-L687
    if (ier != 0):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B006 <- L690-L693
    for p in range(begp, endp + 1):
        g = _veg.veg_pp.gridcell[p - 1]
        rbufslp[(p) - (begp)] = this.forc_solad_grc[g - 1, 0]
    # B007 <- L694-L694 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B007
    # B008 <- L695-L695 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B008
    # B009 <- L696-L696 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B009
    # B010 <- L697-L697 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B010
    # B011 <- L700-L703
    for p in range(begp, endp + 1):
        g = _veg.veg_pp.gridcell[p - 1]
        rbufslp[(p) - (begp)] = this.forc_solai_grc[g - 1, 0]
    # B012 <- L704-L704 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B012
    # B013 <- L705-L705 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B013
    # B014 <- L706-L706 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B014
    # B015 <- L707-L707 AGENT_QUEUE: call to external subroutine 'extract_accum_field'
    raise NotImplementedError("call to external subroutine 'extract_accum_field'")  # B015
    # B016 <- L709-L712
    for p in range(begp, endp + 1):
        c = _veg.veg_pp.column[p - 1]
        rbufslp[(p) - (begp)] = (this.forc_rain_downscaled_col[c - 1] + this.forc_snow_downscaled_col[c - 1])
    # B017 <- L714-L722 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B017
    # B018 <- L724-L743 AGENT_QUEUE: call to external subroutine 'update_accum_field'
    raise NotImplementedError("call to external subroutine 'update_accum_field'")  # B018
    # B019 <- L745-L745
    rbufslp = None
    return

def restart(this, bounds, ncid, flag):
    """L750-L787 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L766-L769
    pass  # restartvar (infra stub)
    # B002 <- L770-L773
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.forc_flood_grc = 0.0
    # B003 <- L775-L785
    if _elm_varctl.use_finetop_rad:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    return ncid
