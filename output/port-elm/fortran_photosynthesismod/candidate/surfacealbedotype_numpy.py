"""Machine-translated from SurfaceAlbedoType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call surfacealbedoinittimeconst before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from surfacealbedotype_constants import *  # noqa: F401,F403
from surfacealbedotype_use_constants import *  # noqa: F401,F403
import columntype_numpy as _columntype
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gri
import spmdmod_numpy as _spmdmod
import topounit_varcon_numpy as _top

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'surfacealbedoinittimeconst': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(SURFALB_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initallocate': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(SURFALB_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'inithistory': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(SURFALB_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initcold': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(SURFALB_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(SURFALB_TYPE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'tlai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'tsai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}], 'result': None, 'result_dtype': None}}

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

def _make_surfalb_type():
    """factory for type(surfalb_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.coszen_col = None
    o.cosinc_col = None
    o.albd_patch = None
    o.albi_patch = None
    o.albgrd_pur_col = None
    o.albgri_pur_col = None
    o.albgrd_bc_col = None
    o.albgri_bc_col = None
    o.albgrd_oc_col = None
    o.albgri_oc_col = None
    o.albgrd_dst_col = None
    o.albgri_dst_col = None
    o.albgrd_col = None
    o.albgri_col = None
    o.albsod_col = None
    o.albsoi_col = None
    o.albsnd_hst_col = None
    o.albsni_hst_col = None
    o.fd_top_adjust = None
    o.fi_top_adjust = None
    o.f_dir = None
    o.f_rdir = None
    o.f_dif = None
    o.f_rdif = None
    o.ftdd_patch = None
    o.ftid_patch = None
    o.ftii_patch = None
    o.fabd_patch = None
    o.fabd_sun_patch = None
    o.fabd_sha_patch = None
    o.fabi_patch = None
    o.fabi_sun_patch = None
    o.fabi_sha_patch = None
    o.fabd_sun_z_patch = None
    o.fabd_sha_z_patch = None
    o.fabi_sun_z_patch = None
    o.fabi_sha_z_patch = None
    o.flx_absdv_col = None
    o.flx_absdn_col = None
    o.flx_absiv_col = None
    o.flx_absin_col = None
    o.fsun_z_patch = None
    o.tlai_z_patch = None
    o.tsai_z_patch = None
    o.ncan_patch = None
    o.nrad_patch = None
    o.vcmaxcintsun_patch = None
    o.vcmaxcintsha_patch = None
    return o

albice = np.array([np.float64('0.80'), np.float64('0.55')])  # module state (float64), Fortran save-init
lake_melt_icealb = np.array([np.float64('0.10'), np.float64('0.10')])  # module state (float64), Fortran save-init
alblak = np.array([np.float64('0.60'), np.float64('0.40')])  # module state (float64), Fortran save-init
alblakwi = None  # allocatable/assumed module array, set by init
albsat = None  # allocatable/assumed module array, set by init
albdry = None  # allocatable/assumed module array, set by init
isoicol = None  # allocatable/assumed module array, set by init

def surfacealbedoinittimeconst(bounds):
    """L132-L225 subroutine (machine-translated)."""
    global albdry, alblakwi, albsat, isoicol
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    g = 0
    t = 0
    ti = 0
    topi = 0
    mxsoil_color = 0
    ncid = _new_derived()
    locfn = ''
    ier = 0
    readvar = False
    soic2d = None
    # B001 <- L161-L161 AGENT_QUEUE: conflicting allocate lower bounds for isoicol
    raise NotImplementedError('conflicting allocate lower bounds for isoicol')  # B001
    # B002 <- L166-L166 AGENT_QUEUE: call to external subroutine 'getfil'
    raise NotImplementedError("call to external subroutine 'getfil'")  # B002
    # B003 <- L167-L167
    pass  # ncd_pio_openfile (infra stub)
    # B004 <- L169-L169
    pass  # ncd_io (infra stub)
    # B005 <- L170-L170
    if (not readvar):
        mxsoil_color = I_8
    # B006 <- L172-L172
    soic2d = np.zeros(((bounds.endg) - (bounds.begg) + 1, _top.max_topounits), dtype=np.int32)
    # B007 <- L173-L173
    pass  # ncd_io (infra stub)
    # B008 <- L174-L176
    if (not readvar):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B009 <- L177-L184 AGENT_QUEUE: module allocatable 'isoicol' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate
    raise NotImplementedError("module allocatable 'isoicol' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate")  # B009
    # B010 <- L185-L185
    soic2d = None
    # B011 <- L187-L187
    pass  # ncd_pio_closefile (infra stub)
    # B012 <- L192-L192
    albsat = np.zeros((mxsoil_color, NUMRAD), dtype=np.float64)
    albdry = np.zeros((mxsoil_color, NUMRAD), dtype=np.float64)
    # B013 <- L193-L196
    if (ier != 0):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B014 <- L198-L200
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
    # B015 <- L202-L219
    if (mxsoil_color == I_8):
        albsat[0:I_8, 0] = np.array([F_0P12, F_0P11, F_0P10, F_0P09, F_0P08, F_0P07, F_0P06, F_0P05])
        albsat[0:I_8, 1] = np.array([F_0P24, F_0P22, F_0P20, F_0P18, F_0P16, F_0P14, F_0P12, F_0P10])
        albdry[0:I_8, 0] = np.array([F_0P24, F_0P22, F_0P20, F_0P18, F_0P16, F_0P14, F_0P12, F_0P10])
        albdry[0:I_8, 1] = np.array([F_0P48, F_0P44, F_0P40, F_0P36, F_0P32, F_0P28, F_0P24, F_0P20])
    elif (mxsoil_color == I_20):
        albsat[0:I_20, 0] = np.array([F_0P25, F_0P23, F_0P21, F_0P20, F_0P19, F_0P18, F_0P17, F_0P16, F_0P15, F_0P14, F_0P13, F_0P12, F_0P11, F_0P10, F_0P09, F_0P08, F_0P07, F_0P06, F_0P05, F_0P04])
        albsat[0:I_20, 1] = np.array([0.5, F_0P46, F_0P42, F_0P40, F_0P38, F_0P36, F_0P34, F_0P32, F_0P30, F_0P28, F_0P26, F_0P24, F_0P22, F_0P20, F_0P18, F_0P16, F_0P14, F_0P12, F_0P10, F_0P08])
        albdry[0:I_20, 0] = np.array([F_0P36, F_0P34, F_0P32, F_0P31, F_0P30, F_0P29, F_0P28, F_0P27, F_0P26, F_0P25, F_0P24, F_0P23, F_0P22, F_0P20, F_0P18, F_0P16, F_0P14, F_0P12, F_0P10, F_0P08])
        albdry[0:I_20, 1] = np.array([F_0P61, F_0P57, F_0P53, F_0P51, F_0P49, F_0P48, F_0P45, F_0P43, F_0P41, F_0P39, F_0P37, F_0P35, F_0P33, F_0P31, F_0P29, F_0P27, F_0P25, F_0P23, F_0P21, F_0P16])
    else:
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B016 <- L222-L222
    alblakwi[:] = lake_melt_icealb[:]
    return

def init(this, bounds):
    """L228-L237 subroutine (machine-translated)."""
    # B001 <- L233-L233 AGENT_QUEUE: type-bound call this%initallocate with arguments
    raise NotImplementedError('type-bound call this%initallocate with arguments')  # B001
    # B002 <- L234-L234 AGENT_QUEUE: type-bound call this%inithistory with arguments
    raise NotImplementedError('type-bound call this%inithistory with arguments')  # B002
    # B003 <- L235-L235 AGENT_QUEUE: type-bound call this%initcold with arguments
    raise NotImplementedError('type-bound call this%initcold with arguments')  # B003
    return

def initallocate(this, bounds):
    """L241-L312 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    # B001 <- L257-L257
    begp = int(bounds.begp)
    # B002 <- L257-L257
    endp = int(bounds.endp)
    # B003 <- L258-L258
    begc = int(bounds.begc)
    # B004 <- L258-L258
    endc = int(bounds.endc)
    # B005 <- L260-L260
    this.coszen_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L260-L260
    this.coszen_col[:] = SPVAL
    # B007 <- L261-L261
    this.cosinc_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L261-L261
    this.cosinc_col[:] = SPVAL
    # B009 <- L262-L262
    this.albgrd_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B010 <- L262-L262
    this.albgrd_col[:, :] = SPVAL
    # B011 <- L263-L263
    this.albgri_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B012 <- L263-L263
    this.albgri_col[:, :] = SPVAL
    # B013 <- L264-L264
    this.albsnd_hst_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B014 <- L264-L264
    this.albsnd_hst_col[:, :] = SPVAL
    # B015 <- L265-L265
    this.albsni_hst_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B016 <- L265-L265
    this.albsni_hst_col[:, :] = SPVAL
    # B017 <- L266-L266
    this.albsod_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B018 <- L266-L266
    this.albsod_col[:, :] = SPVAL
    # B019 <- L267-L267
    this.albsoi_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B020 <- L267-L267
    this.albsoi_col[:, :] = SPVAL
    # B021 <- L268-L268
    this.albgrd_pur_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B022 <- L268-L268
    this.albgrd_pur_col[:, :] = SPVAL
    # B023 <- L269-L269
    this.albgri_pur_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B024 <- L269-L269
    this.albgri_pur_col[:, :] = SPVAL
    # B025 <- L270-L270
    this.albgrd_bc_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B026 <- L270-L270
    this.albgrd_bc_col[:, :] = SPVAL
    # B027 <- L271-L271
    this.albgri_bc_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B028 <- L271-L271
    this.albgri_bc_col[:, :] = SPVAL
    # B029 <- L272-L272
    this.albgrd_oc_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B030 <- L272-L272
    this.albgrd_oc_col[:, :] = SPVAL
    # B031 <- L273-L273
    this.albgri_oc_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B032 <- L273-L273
    this.albgri_oc_col[:, :] = SPVAL
    # B033 <- L274-L274
    this.albgrd_dst_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B034 <- L274-L274
    this.albgrd_dst_col[:, :] = SPVAL
    # B035 <- L275-L275
    this.albgri_dst_col = np.zeros(((endc) - (begc) + 1, NUMRAD), dtype=np.float64)
    # B036 <- L275-L275
    this.albgri_dst_col[:, :] = SPVAL
    # B037 <- L276-L276
    this.albd_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B038 <- L276-L276
    this.albd_patch[:, :] = SPVAL
    # B039 <- L277-L277
    this.albi_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B040 <- L277-L277
    this.albi_patch[:, :] = SPVAL
    # B041 <- L279-L279
    this.fd_top_adjust = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B042 <- L279-L279
    this.fd_top_adjust[:, :] = 1.0
    # B043 <- L280-L280
    this.fi_top_adjust = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B044 <- L280-L280
    this.fi_top_adjust[:, :] = 1.0
    # B045 <- L281-L281
    this.f_dir = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B046 <- L281-L281
    this.f_dir[:, :] = 0.0
    # B047 <- L282-L282
    this.f_rdir = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B048 <- L282-L282
    this.f_rdir[:, :] = 0.0
    # B049 <- L283-L283
    this.f_dif = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B050 <- L283-L283
    this.f_dif[:, :] = 0.0
    # B051 <- L284-L284
    this.f_rdif = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B052 <- L284-L284
    this.f_rdif[:, :] = 0.0
    # B053 <- L286-L286
    this.ftdd_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B054 <- L286-L286
    this.ftdd_patch[:, :] = SPVAL
    # B055 <- L287-L287
    this.ftid_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B056 <- L287-L287
    this.ftid_patch[:, :] = SPVAL
    # B057 <- L288-L288
    this.ftii_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B058 <- L288-L288
    this.ftii_patch[:, :] = SPVAL
    # B059 <- L289-L289
    this.fabd_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B060 <- L289-L289
    this.fabd_patch[:, :] = SPVAL
    # B061 <- L290-L290
    this.fabd_sun_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B062 <- L290-L290
    this.fabd_sun_patch[:, :] = SPVAL
    # B063 <- L291-L291
    this.fabd_sha_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B064 <- L291-L291
    this.fabd_sha_patch[:, :] = SPVAL
    # B065 <- L292-L292
    this.fabi_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B066 <- L292-L292
    this.fabi_patch[:, :] = SPVAL
    # B067 <- L293-L293
    this.fabi_sun_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B068 <- L293-L293
    this.fabi_sun_patch[:, :] = SPVAL
    # B069 <- L294-L294
    this.fabi_sha_patch = np.zeros(((endp) - (begp) + 1, NUMRAD), dtype=np.float64)
    # B070 <- L294-L294
    this.fabi_sha_patch[:, :] = SPVAL
    # B071 <- L295-L295
    this.fabd_sun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B072 <- L295-L295
    this.fabd_sun_z_patch[:, :] = 0.0
    # B073 <- L296-L296
    this.fabd_sha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B074 <- L296-L296
    this.fabd_sha_z_patch[:, :] = 0.0
    # B075 <- L297-L297
    this.fabi_sun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B076 <- L297-L297
    this.fabi_sun_z_patch[:, :] = 0.0
    # B077 <- L298-L298
    this.fabi_sha_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B078 <- L298-L298
    this.fabi_sha_z_patch[:, :] = 0.0
    # B079 <- L299-L299
    this.flx_absdv_col = np.zeros(((endc) - (begc) + 1, (1) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B080 <- L299-L299
    this.flx_absdv_col[:, :] = SPVAL
    # B081 <- L300-L300
    this.flx_absdn_col = np.zeros(((endc) - (begc) + 1, (1) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B082 <- L300-L300
    this.flx_absdn_col[:, :] = SPVAL
    # B083 <- L301-L301
    this.flx_absiv_col = np.zeros(((endc) - (begc) + 1, (1) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B084 <- L301-L301
    this.flx_absiv_col[:, :] = SPVAL
    # B085 <- L302-L302
    this.flx_absin_col = np.zeros(((endc) - (begc) + 1, (1) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B086 <- L302-L302
    this.flx_absin_col[:, :] = SPVAL
    # B087 <- L304-L304
    this.fsun_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B088 <- L304-L304
    this.fsun_z_patch[:, :] = 0.0
    # B089 <- L305-L305
    this.tlai_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B090 <- L305-L305
    this.tlai_z_patch[:, :] = 0.0
    # B091 <- L306-L306
    this.tsai_z_patch = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B092 <- L306-L306
    this.tsai_z_patch[:, :] = 0.0
    # B093 <- L307-L307
    this.ncan_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B094 <- L307-L307
    this.ncan_patch[:] = 0
    # B095 <- L308-L308
    this.nrad_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B096 <- L308-L308
    this.nrad_patch[:] = 0
    # B097 <- L309-L309
    this.vcmaxcintsun_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B098 <- L309-L309
    this.vcmaxcintsun_patch[:] = SPVAL
    # B099 <- L310-L310
    this.vcmaxcintsha_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B100 <- L310-L310
    this.vcmaxcintsha_patch[:] = SPVAL
    return

def inithistory(this, bounds):
    """L315-L366 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    # B001 <- L333-L333
    begp = int(bounds.begp)
    # B002 <- L333-L333
    endp = int(bounds.endp)
    # B003 <- L334-L334
    begc = int(bounds.begc)
    # B004 <- L334-L334
    endc = int(bounds.endc)
    # B005 <- L336-L336
    this.coszen_col[begc - 1:endc] = SPVAL
    # B006 <- L337-L339
    pass  # hist_addfld1d (infra stub)
    # B007 <- L341-L341
    this.cosinc_col[begc - 1:endc] = SPVAL
    # B008 <- L342-L344
    pass  # hist_addfld1d (infra stub)
    # B009 <- L346-L346
    this.albgri_col[begc - 1:endc, :] = SPVAL
    # B010 <- L347-L349
    pass  # hist_addfld2d (infra stub)
    # B011 <- L351-L351
    this.albgri_col[begc - 1:endc, :] = SPVAL
    # B012 <- L352-L354
    pass  # hist_addfld2d (infra stub)
    # B013 <- L356-L356
    this.albd_patch[begp - 1:endp, :] = SPVAL
    # B014 <- L357-L359
    pass  # hist_addfld2d (infra stub)
    # B015 <- L361-L361
    this.albi_patch[begp - 1:endp, :] = SPVAL
    # B016 <- L362-L364
    pass  # hist_addfld2d (infra stub)
    return

def initcold(this, bounds):
    """L369-L419 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begc = 0
    endc = 0
    begp = 0
    endp = 0
    # B001 <- L382-L382
    begp = int(bounds.begp)
    # B002 <- L382-L382
    endp = int(bounds.endp)
    # B003 <- L383-L383
    begc = int(bounds.begc)
    # B004 <- L383-L383
    endc = int(bounds.endc)
    # B005 <- L385-L385
    this.albgrd_col[begc - 1:endc, :] = F_0P2
    # B006 <- L386-L386
    this.albgri_col[begc - 1:endc, :] = F_0P2
    # B007 <- L387-L387
    this.albsod_col[begc - 1:endc, :] = F_0P2
    # B008 <- L388-L388
    this.albsoi_col[begc - 1:endc, :] = F_0P2
    # B009 <- L389-L389
    this.albsnd_hst_col[begc - 1:endc, :] = F_0P6
    # B010 <- L390-L390
    this.albsni_hst_col[begc - 1:endc, :] = F_0P6
    # B011 <- L391-L391
    this.albd_patch[begp - 1:endp, :] = F_0P2
    # B012 <- L392-L392
    this.albi_patch[begp - 1:endp, :] = F_0P2
    # B013 <- L394-L394
    this.albgrd_pur_col[begc - 1:endc, :] = F_0P2
    # B014 <- L395-L395
    this.albgri_pur_col[begc - 1:endc, :] = F_0P2
    # B015 <- L396-L396
    this.albgrd_bc_col[begc - 1:endc, :] = F_0P2
    # B016 <- L397-L397
    this.albgri_bc_col[begc - 1:endc, :] = F_0P2
    # B017 <- L398-L398
    this.albgrd_oc_col[begc - 1:endc, :] = F_0P2
    # B018 <- L399-L399
    this.albgri_oc_col[begc - 1:endc, :] = F_0P2
    # B019 <- L400-L400
    this.albgrd_dst_col[begc - 1:endc, :] = F_0P2
    # B020 <- L401-L401
    this.albgri_dst_col[begc - 1:endc, :] = F_0P2
    # B021 <- L403-L403
    this.fabi_patch[begp - 1:endp, :] = 0.0
    # B022 <- L404-L404
    this.fabd_patch[begp - 1:endp, :] = 0.0
    # B023 <- L405-L405
    this.fabi_sun_patch[begp - 1:endp, :] = 0.0
    # B024 <- L406-L406
    this.fabd_sun_patch[begp - 1:endp, :] = 0.0
    # B025 <- L407-L407
    this.fabd_sha_patch[begp - 1:endp, :] = 0.0
    # B026 <- L408-L408
    this.fabi_sha_patch[begp - 1:endp, :] = 0.0
    # B027 <- L409-L409
    this.ftdd_patch[begp - 1:endp, :] = 1.0
    # B028 <- L410-L410
    this.ftid_patch[begp - 1:endp, :] = 0.0
    # B029 <- L411-L411
    this.ftii_patch[begp - 1:endp, :] = 1.0
    # B030 <- L413-L413
    this.fd_top_adjust[begp - 1:endp, :] = 1.0
    # B031 <- L414-L414
    this.fi_top_adjust[begp - 1:endp, :] = 1.0
    # B032 <- L415-L415
    this.f_dir[begp - 1:endp, :] = 0.0
    # B033 <- L416-L416
    this.f_rdir[begp - 1:endp, :] = 0.0
    # B034 <- L417-L417
    this.f_dif[begp - 1:endp, :] = 0.0
    # B035 <- L418-L418
    this.f_rdif[begp - 1:endp, :] = 0.0
    return

def restart(this, bounds, ncid, flag, tlai_patch, tsai_patch):
    """L422-L808 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    iv = 0
    begp = 0
    endp = 0
    begc = 0
    endc = 0
    # B001 <- L454-L454
    begp = int(bounds.begp)
    # B002 <- L454-L454
    endp = int(bounds.endp)
    # B003 <- L455-L455
    begc = int(bounds.begc)
    # B004 <- L455-L455
    endc = int(bounds.endc)
    # B005 <- L457-L460
    pass  # restartvar (infra stub)
    # B006 <- L462-L467
    if _elm_varctl.use_finetop_rad:
        pass  # restartvar (infra stub)
    # B007 <- L469-L472
    pass  # restartvar (infra stub)
    # B008 <- L474-L477
    pass  # restartvar (infra stub)
    # B009 <- L479-L482
    pass  # restartvar (infra stub)
    # B010 <- L484-L487
    pass  # restartvar (infra stub)
    # B011 <- L489-L492
    pass  # restartvar (infra stub)
    # B012 <- L494-L497
    pass  # restartvar (infra stub)
    # B013 <- L499-L502
    pass  # restartvar (infra stub)
    # B014 <- L504-L507
    pass  # restartvar (infra stub)
    # B015 <- L509-L512
    pass  # restartvar (infra stub)
    # B016 <- L513-L521
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.tlai_z_patch[begp - 1:endp, iv - 1] = (tlai_patch[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1] / NLEVCAN)
    # B017 <- L523-L526
    pass  # restartvar (infra stub)
    # B018 <- L527-L535
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.tsai_z_patch[begp - 1:endp, iv - 1] = (tsai_patch[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1] / NLEVCAN)
    # B019 <- L537-L539
    pass  # restartvar (infra stub)
    # B020 <- L540-L544
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.ncan_patch[begp - 1:endp] = NLEVCAN
    # B021 <- L546-L548
    pass  # restartvar (infra stub)
    # B022 <- L549-L553
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.nrad_patch[begp - 1:endp] = NLEVCAN
    # B023 <- L555-L558
    pass  # restartvar (infra stub)
    # B024 <- L559-L565
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.fsun_z_patch[begp - 1:endp, iv - 1] = 0.0
    # B025 <- L567-L569
    pass  # restartvar (infra stub)
    # B026 <- L570-L574
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.vcmaxcintsun_patch[begp - 1:endp] = 1.0
    # B027 <- L576-L578
    pass  # restartvar (infra stub)
    # B028 <- L579-L583
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.vcmaxcintsha_patch[begp - 1:endp] = 1.0
    # B029 <- L585-L667
    if _elm_varctl.use_snicar_frc:
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgrd_bc_col[begc - 1:endc, :] = this.albgrd_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgri_bc_col[begc - 1:endc, :] = this.albgri_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgrd_pur_col[begc - 1:endc, :] = this.albgrd_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgri_pur_col[begc - 1:endc, :] = this.albgri_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgrd_oc_col[begc - 1:endc, :] = this.albgrd_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgri_oc_col[begc - 1:endc, :] = this.albgri_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgrd_dst_col[begc - 1:endc, :] = this.albgrd_col[begc - 1:endc, :]
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            this.albgri_dst_col[begc - 1:endc, :] = this.albgri_col[begc - 1:endc, :]
    # B030 <- L670-L673
    pass  # restartvar (infra stub)
    # B031 <- L675-L678
    pass  # restartvar (infra stub)
    # B032 <- L680-L683
    pass  # restartvar (infra stub)
    # B033 <- L684-L688
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.fabd_sun_patch[begp - 1:endp, :] = (this.fabd_patch[begp - 1:endp, :] / F_2P)
    # B034 <- L690-L693
    pass  # restartvar (infra stub)
    # B035 <- L694-L698
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.fabd_sha_patch[begp - 1:endp, :] = (this.fabd_patch[begp - 1:endp, :] / F_2P)
    # B036 <- L700-L703
    pass  # restartvar (infra stub)
    # B037 <- L704-L708
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.fabi_sun_patch[begp - 1:endp, :] = (this.fabi_patch[begp - 1:endp, :] / F_2P)
    # B038 <- L710-L713
    pass  # restartvar (infra stub)
    # B039 <- L714-L718
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        this.fabi_sha_patch[begp - 1:endp, :] = (this.fabi_patch[begp - 1:endp, :] / F_2P)
    # B040 <- L720-L723
    pass  # restartvar (infra stub)
    # B041 <- L724-L730
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.fabd_sun_z_patch[begp - 1:endp, iv - 1] = (((this.fabd_patch[begp - 1:endp, 0] / F_2P)) / NLEVCAN)
    # B042 <- L732-L735
    pass  # restartvar (infra stub)
    # B043 <- L736-L742
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.fabd_sha_z_patch[begp - 1:endp, iv - 1] = (((this.fabd_patch[begp - 1:endp, 0] / F_2P)) / NLEVCAN)
    # B044 <- L744-L747
    pass  # restartvar (infra stub)
    # B045 <- L748-L754
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.fabi_sun_z_patch[begp - 1:endp, iv - 1] = (((this.fabi_patch[begp - 1:endp, 0] / F_2P)) / NLEVCAN)
    # B046 <- L756-L759
    pass  # restartvar (infra stub)
    # B047 <- L760-L767
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for iv in range(1, NLEVCAN + 1):
            this.fabi_sha_z_patch[begp - 1:endp, iv - 1] = (((this.fabi_patch[begp - 1:endp, 0] / F_2P)) / NLEVCAN)
    # B048 <- L769-L772
    pass  # restartvar (infra stub)
    # B049 <- L774-L777
    pass  # restartvar (infra stub)
    # B050 <- L779-L782
    pass  # restartvar (infra stub)
    # B051 <- L788-L791
    pass  # restartvar (infra stub)
    # B052 <- L793-L796
    pass  # restartvar (infra stub)
    # B053 <- L798-L801
    pass  # restartvar (infra stub)
    # B054 <- L803-L806
    pass  # restartvar (infra stub)
    return ncid


# Flattened adapters for the differential gate (recast.transform.numpy.flat).
class _Record:
    def __init__(self, **fields):
        self.__dict__.update(fields)

def surfacealbedoinittimeconst_flat(np_, bounds__begc, bounds__begg, bounds__endc, bounds__endg, col_pp__gridcell, col_pp__topounit, grc_pp__topi, spmdmod__masterproc, topounit_varcon__max_topounits):
    bounds = _Record(begc=bounds__begc, begg=bounds__begg, endc=bounds__endc, endg=bounds__endg)
    import columntype_numpy as _columntype
    if not hasattr(getattr(_columntype, 'col_pp', None), '__dict__'):
        _columntype.col_pp = _Record()
    _columntype.col_pp.gridcell = col_pp__gridcell
    _columntype.col_pp.topounit = col_pp__topounit
    import gridcelltype_numpy as _gridcelltype
    if not hasattr(getattr(_gridcelltype, 'grc_pp', None), '__dict__'):
        _gridcelltype.grc_pp = _Record()
    _gridcelltype.grc_pp.topi = grc_pp__topi
    import spmdmod_numpy as _spmdmod
    _spmdmod.masterproc = spmdmod__masterproc
    import topounit_varcon_numpy as _topounit_varcon
    _topounit_varcon.max_topounits = topounit_varcon__max_topounits
    _out = surfacealbedoinittimeconst(bounds=bounds)
    return None

_SIGNATURES.update({
    'surfacealbedoinittimeconst_flat': {'kind': 'subroutine', 'args': [{'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__begg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'col_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__topi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'spmdmod__masterproc', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'topounit_varcon__max_topounits', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
})
