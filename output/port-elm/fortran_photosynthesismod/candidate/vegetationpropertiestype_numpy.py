"""Machine-translated from VegetationPropertiesType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call veg_vp_init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from vegetationpropertiestype_constants import *  # noqa: F401,F403
from vegetationpropertiestype_use_constants import *  # noqa: F401,F403
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import pftvarcon_numpy as _pftvarcon

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'veg_vp_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PROPERTIES_TYPE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}}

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

def _make_vegetation_properties_type():
    """factory for type(vegetation_properties_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.noveg = None
    o.smpso = None
    o.smpsc = None
    o.fnitr = None
    o.foln = None
    o.dleaf = None
    o.c3psn = None
    o.xl = None
    o.rhol = None
    o.rhos = None
    o.taul = None
    o.taus = None
    o.z0mr = None
    o.displar = None
    o.roota_par = None
    o.rootb_par = None
    o.rootprof_beta = None
    o.dwood = None
    o.slatop = None
    o.root_radius = None
    o.root_density = None
    o.dsladlai = None
    o.leafcn = None
    o.flnr = None
    o.woody = None
    o.lflitcn = None
    o.frootcn = None
    o.livewdcn = None
    o.deadwdcn = None
    o.graincn = None
    o.froot_leaf = None
    o.stem_leaf = None
    o.croot_stem = None
    o.flivewd = None
    o.fcur = None
    o.lf_flab = None
    o.lf_fcel = None
    o.lf_flig = None
    o.fr_flab = None
    o.fr_fcel = None
    o.fr_flig = None
    o.leaf_long = None
    o.froot_long = None
    o.evergreen = None
    o.stress_decid = None
    o.season_decid = None
    o.cc_leaf = None
    o.cc_lstem = None
    o.cc_dstem = None
    o.cc_other = None
    o.fm_leaf = None
    o.fm_lstem = None
    o.fm_dstem = None
    o.fm_other = None
    o.fm_root = None
    o.fm_lroot = None
    o.fm_droot = None
    o.manunitro = None
    o.fleafcn = None
    o.ffrootcn = None
    o.fstemcn = None
    o.presharv = None
    o.convfact = None
    o.fyield = None
    o.leafcp = None
    o.lflitcp = None
    o.frootcp = None
    o.livewdcp = None
    o.deadwdcp = None
    o.graincp = None
    o.vmax_plant_nh4 = None
    o.vmax_plant_no3 = None
    o.vmax_plant_p = None
    o.vmax_minsurf_p_vr = None
    o.km_plant_nh4 = None
    o.km_plant_no3 = None
    o.km_plant_p = None
    o.km_minsurf_p_vr = None
    o.km_decomp_nh4 = 0.0
    o.km_decomp_no3 = 0.0
    o.km_decomp_p = 0.0
    o.km_nit = 0.0
    o.km_den = 0.0
    o.decompmicc_patch_vr = None
    o.vmax_nfix = None
    o.km_nfix = None
    o.vmax_ptase = None
    o.km_ptase = 0.0
    o.lamda_ptase = 0.0
    o.i_vc = None
    o.s_vc = None
    o.nsc_rtime = None
    o.pinit_beta1 = None
    o.pinit_beta2 = None
    o.alpha_nfix = None
    o.alpha_ptase = None
    o.ccost_nfix = None
    o.ccost_ptase = None
    o.fnr = None
    o.act25 = None
    o.kcha = None
    o.koha = None
    o.cpha = None
    o.vcmaxha = None
    o.jmaxha = None
    o.tpuha = None
    o.lmrha = None
    o.vcmaxhd = None
    o.jmaxhd = None
    o.tpuhd = None
    o.lmrhd = None
    o.lmrse = None
    o.qe = None
    o.theta_cj = None
    o.bbbopt = None
    o.mbbopt = None
    o.nstor = None
    o.br_xr = None
    o.tc_stress = 0.0
    o.climatezone = None
    o.nonvascular = None
    o.graminoid = None
    o.iscft = None
    o.needleleaf = None
    o.nfixer = None
    o.bendresist = None
    o.vegshape = None
    o.stocking = None
    o.taper = None
    return o

veg_vp = _make_vegetation_properties_type()  # module state (UNKNOWN(TYPE(VEGETATION_PROPERTIES_TYPE))), set by init

def veg_vp_init(this):
    """L172-L496 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    m = 0
    ib = 0
    j = 0
    # B001 <- L210-L210
    this.noveg = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B002 <- L210-L210
    this.noveg[:] = _f_huge(1)
    # B003 <- L212-L212
    this.smpso = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B004 <- L212-L212
    this.smpso[:] = SPVAL
    # B005 <- L213-L213
    this.smpsc = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B006 <- L213-L213
    this.smpsc[:] = SPVAL
    # B007 <- L214-L214
    this.fnitr = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B008 <- L214-L214
    this.fnitr[:] = SPVAL
    # B009 <- L215-L215
    this.foln = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B010 <- L215-L215
    this.foln[:] = SPVAL
    # B011 <- L216-L216
    this.dleaf = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B012 <- L216-L216
    this.dleaf[:] = SPVAL
    # B013 <- L217-L217
    this.c3psn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B014 <- L217-L217
    this.c3psn[:] = SPVAL
    # B015 <- L218-L218
    this.xl = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B016 <- L218-L218
    this.xl[:] = SPVAL
    # B017 <- L219-L219
    this.rhol = np.zeros(((_elm_varpar.numpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B018 <- L219-L219
    this.rhol[:, :] = SPVAL
    # B019 <- L220-L220
    this.rhos = np.zeros(((_elm_varpar.numpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B020 <- L220-L220
    this.rhos[:, :] = SPVAL
    # B021 <- L221-L221
    this.taul = np.zeros(((_elm_varpar.numpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B022 <- L221-L221
    this.taul[:, :] = SPVAL
    # B023 <- L222-L222
    this.taus = np.zeros(((_elm_varpar.numpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B024 <- L222-L222
    this.taus[:, :] = SPVAL
    # B025 <- L223-L223
    this.z0mr = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B026 <- L223-L223
    this.z0mr[:] = SPVAL
    # B027 <- L224-L224
    this.displar = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B028 <- L224-L224
    this.displar[:] = SPVAL
    # B029 <- L225-L225
    this.roota_par = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B030 <- L225-L225
    this.roota_par[:] = SPVAL
    # B031 <- L226-L226
    this.rootb_par = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B032 <- L226-L226
    this.rootb_par[:] = SPVAL
    # B033 <- L227-L227
    this.slatop = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B034 <- L227-L227
    this.slatop[:] = SPVAL
    # B035 <- L228-L228
    this.dsladlai = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B036 <- L228-L228
    this.dsladlai[:] = SPVAL
    # B037 <- L229-L229
    this.leafcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B038 <- L229-L229
    this.leafcn[:] = SPVAL
    # B039 <- L230-L230
    this.flnr = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B040 <- L230-L230
    this.flnr[:] = SPVAL
    # B041 <- L231-L231
    this.woody = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B042 <- L231-L231
    this.woody[:] = SPVAL
    # B043 <- L232-L232
    this.lflitcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B044 <- L232-L232
    this.lflitcn[:] = SPVAL
    # B045 <- L233-L233
    this.frootcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B046 <- L233-L233
    this.frootcn[:] = SPVAL
    # B047 <- L234-L234
    this.livewdcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B048 <- L234-L234
    this.livewdcn[:] = SPVAL
    # B049 <- L235-L235
    this.deadwdcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B050 <- L235-L235
    this.deadwdcn[:] = SPVAL
    # B051 <- L236-L236
    this.graincn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B052 <- L236-L236
    this.graincn[:] = SPVAL
    # B053 <- L237-L237
    this.froot_leaf = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B054 <- L237-L237
    this.froot_leaf[:] = SPVAL
    # B055 <- L238-L238
    this.stem_leaf = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B056 <- L238-L238
    this.stem_leaf[:] = SPVAL
    # B057 <- L239-L239
    this.croot_stem = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B058 <- L239-L239
    this.croot_stem[:] = SPVAL
    # B059 <- L240-L240
    this.flivewd = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B060 <- L240-L240
    this.flivewd[:] = SPVAL
    # B061 <- L241-L241
    this.fcur = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B062 <- L241-L241
    this.fcur[:] = SPVAL
    # B063 <- L242-L242
    this.lf_flab = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B064 <- L242-L242
    this.lf_flab[:] = SPVAL
    # B065 <- L243-L243
    this.lf_fcel = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B066 <- L243-L243
    this.lf_fcel[:] = SPVAL
    # B067 <- L244-L244
    this.lf_flig = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B068 <- L244-L244
    this.lf_flig[:] = SPVAL
    # B069 <- L245-L245
    this.fr_flab = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B070 <- L245-L245
    this.fr_flab[:] = SPVAL
    # B071 <- L246-L246
    this.fr_fcel = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B072 <- L246-L246
    this.fr_fcel[:] = SPVAL
    # B073 <- L247-L247
    this.fr_flig = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B074 <- L247-L247
    this.fr_flig[:] = SPVAL
    # B075 <- L248-L248
    this.leaf_long = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B076 <- L248-L248
    this.leaf_long[:] = SPVAL
    # B077 <- L249-L249
    this.froot_long = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B078 <- L249-L249
    this.froot_long[:] = SPVAL
    # B079 <- L250-L250
    this.evergreen = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B080 <- L250-L250
    this.evergreen[:] = SPVAL
    # B081 <- L251-L251
    this.stress_decid = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B082 <- L251-L251
    this.stress_decid[:] = SPVAL
    # B083 <- L252-L252
    this.season_decid = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B084 <- L252-L252
    this.season_decid[:] = SPVAL
    # B085 <- L253-L253
    this.dwood = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B086 <- L253-L253
    this.dwood[:] = SPVAL
    # B087 <- L254-L254
    this.root_radius = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B088 <- L254-L254
    this.root_radius[:] = SPVAL
    # B089 <- L255-L255
    this.root_density = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B090 <- L255-L255
    this.root_density[:] = SPVAL
    # B091 <- L256-L256
    this.rootprof_beta = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B092 <- L256-L256
    this.rootprof_beta[:] = SPVAL
    # B093 <- L257-L257
    this.manunitro = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B094 <- L257-L257
    this.manunitro[:] = SPVAL
    # B095 <- L258-L258
    this.fleafcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B096 <- L258-L258
    this.fleafcn[:] = SPVAL
    # B097 <- L259-L259
    this.ffrootcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B098 <- L259-L259
    this.ffrootcn[:] = SPVAL
    # B099 <- L260-L260
    this.fstemcn = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B100 <- L260-L260
    this.fstemcn[:] = SPVAL
    # B101 <- L261-L261
    this.presharv = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B102 <- L261-L261
    this.presharv[:] = SPVAL
    # B103 <- L262-L262
    this.convfact = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B104 <- L262-L262
    this.convfact[:] = SPVAL
    # B105 <- L263-L263
    this.fyield = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B106 <- L263-L263
    this.fyield[:] = SPVAL
    # B107 <- L266-L266
    this.leafcp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B108 <- L266-L266
    this.leafcp[:] = SPVAL
    # B109 <- L267-L267
    this.lflitcp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B110 <- L267-L267
    this.lflitcp[:] = SPVAL
    # B111 <- L268-L268
    this.frootcp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B112 <- L268-L268
    this.frootcp[:] = SPVAL
    # B113 <- L269-L269
    this.livewdcp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B114 <- L269-L269
    this.livewdcp[:] = SPVAL
    # B115 <- L270-L270
    this.deadwdcp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B116 <- L270-L270
    this.deadwdcp[:] = SPVAL
    # B117 <- L271-L271
    this.graincp = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B118 <- L271-L271
    this.graincp[:] = SPVAL
    # B119 <- L273-L273
    this.alpha_nfix = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B120 <- L273-L273
    this.alpha_nfix[:] = SPVAL
    # B121 <- L274-L274
    this.alpha_ptase = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B122 <- L274-L274
    this.alpha_ptase[:] = SPVAL
    # B123 <- L275-L275
    this.ccost_nfix = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B124 <- L275-L275
    this.ccost_nfix[:] = SPVAL
    # B125 <- L276-L276
    this.ccost_ptase = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B126 <- L276-L276
    this.ccost_ptase[:] = SPVAL
    # B127 <- L277-L277
    this.vmax_plant_nh4 = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B128 <- L277-L277
    this.vmax_plant_nh4[:] = SPVAL
    # B129 <- L278-L278
    this.vmax_plant_no3 = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B130 <- L278-L278
    this.vmax_plant_no3[:] = SPVAL
    # B131 <- L279-L279
    this.vmax_plant_p = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B132 <- L279-L279
    this.vmax_plant_p[:] = SPVAL
    # B133 <- L280-L280
    this.vmax_minsurf_p_vr = np.zeros(((NSOILORDER) - (0) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B134 <- L280-L280
    this.vmax_minsurf_p_vr[:, :] = SPVAL
    # B135 <- L281-L281
    this.km_plant_nh4 = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B136 <- L281-L281
    this.km_plant_nh4[:] = SPVAL
    # B137 <- L282-L282
    this.km_plant_no3 = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B138 <- L282-L282
    this.km_plant_no3[:] = SPVAL
    # B139 <- L283-L283
    this.km_plant_p = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B140 <- L283-L283
    this.km_plant_p[:] = SPVAL
    # B141 <- L284-L284
    this.km_minsurf_p_vr = np.zeros(((NSOILORDER) - (0) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B142 <- L284-L284
    this.km_minsurf_p_vr[:, :] = SPVAL
    # B143 <- L285-L285
    this.decompmicc_patch_vr = np.zeros(((_elm_varpar.numpft) - (0) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B144 <- L285-L285
    this.decompmicc_patch_vr[:, :] = SPVAL
    # B145 <- L286-L286
    this.vmax_ptase = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B146 <- L286-L286
    this.vmax_ptase[:] = SPVAL
    # B147 <- L287-L287
    this.i_vc = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B148 <- L287-L287
    this.i_vc[:] = SPVAL
    # B149 <- L288-L288
    this.s_vc = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B150 <- L288-L288
    this.s_vc[:] = SPVAL
    # B151 <- L289-L289
    this.nsc_rtime = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B152 <- L289-L289
    this.nsc_rtime[:] = SPVAL
    # B153 <- L290-L290
    this.pinit_beta1 = np.zeros(((NSOILORDER) - (0) + 1,), dtype=np.float64)
    # B154 <- L290-L290
    this.pinit_beta1[:] = SPVAL
    # B155 <- L291-L291
    this.pinit_beta2 = np.zeros(((NSOILORDER) - (0) + 1,), dtype=np.float64)
    # B156 <- L291-L291
    this.pinit_beta2[:] = SPVAL
    # B157 <- L292-L292
    this.vmax_nfix = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B158 <- L292-L292
    this.vmax_nfix[:] = SPVAL
    # B159 <- L293-L293
    this.km_nfix = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B160 <- L293-L293
    this.km_nfix[:] = SPVAL
    # B161 <- L294-L294
    this.fnr = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B162 <- L294-L294
    this.fnr[:] = SPVAL
    # B163 <- L295-L295
    this.act25 = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B164 <- L295-L295
    this.act25[:] = SPVAL
    # B165 <- L296-L296
    this.kcha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B166 <- L296-L296
    this.kcha[:] = SPVAL
    # B167 <- L297-L297
    this.koha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B168 <- L297-L297
    this.koha[:] = SPVAL
    # B169 <- L298-L298
    this.cpha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B170 <- L298-L298
    this.cpha[:] = SPVAL
    # B171 <- L299-L299
    this.vcmaxha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B172 <- L299-L299
    this.vcmaxha[:] = SPVAL
    # B173 <- L300-L300
    this.jmaxha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B174 <- L300-L300
    this.jmaxha[:] = SPVAL
    # B175 <- L301-L301
    this.tpuha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B176 <- L301-L301
    this.tpuha[:] = SPVAL
    # B177 <- L302-L302
    this.lmrha = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B178 <- L302-L302
    this.lmrha[:] = SPVAL
    # B179 <- L303-L303
    this.vcmaxhd = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B180 <- L303-L303
    this.vcmaxhd[:] = SPVAL
    # B181 <- L304-L304
    this.jmaxhd = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B182 <- L304-L304
    this.jmaxhd[:] = SPVAL
    # B183 <- L305-L305
    this.tpuhd = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B184 <- L305-L305
    this.tpuhd[:] = SPVAL
    # B185 <- L306-L306
    this.lmrhd = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B186 <- L306-L306
    this.lmrhd[:] = SPVAL
    # B187 <- L307-L307
    this.lmrse = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B188 <- L307-L307
    this.lmrse[:] = SPVAL
    # B189 <- L308-L308
    this.qe = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B190 <- L308-L308
    this.qe[:] = SPVAL
    # B191 <- L309-L309
    this.theta_cj = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B192 <- L309-L309
    this.theta_cj[:] = SPVAL
    # B193 <- L310-L310
    this.bbbopt = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B194 <- L310-L310
    this.bbbopt[:] = SPVAL
    # B195 <- L311-L311
    this.mbbopt = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B196 <- L311-L311
    this.mbbopt[:] = SPVAL
    # B197 <- L312-L312
    this.nstor = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B198 <- L312-L312
    this.nstor[:] = SPVAL
    # B199 <- L313-L313
    this.br_xr = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B200 <- L313-L313
    this.br_xr[:] = SPVAL
    # B201 <- L316-L316
    this.km_decomp_nh4 = _new_derived()
    # B202 <- L317-L317
    this.km_decomp_no3 = _new_derived()
    # B203 <- L318-L318
    this.km_decomp_p = _new_derived()
    # B204 <- L319-L319
    this.km_nit = _new_derived()
    # B205 <- L320-L320
    this.km_den = _new_derived()
    # B206 <- L321-L321
    this.km_ptase = _new_derived()
    # B207 <- L322-L322
    this.lamda_ptase = _new_derived()
    # B208 <- L323-L323
    this.tc_stress = _new_derived()
    # B209 <- L327-L327
    this.climatezone = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B210 <- L327-L327
    this.climatezone[:] = SPVAL
    # B211 <- L328-L328
    this.nonvascular = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B212 <- L328-L328
    this.nonvascular[:] = SPVAL
    # B213 <- L329-L329
    this.graminoid = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B214 <- L329-L329
    this.graminoid[:] = SPVAL
    # B215 <- L330-L330
    this.iscft = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B216 <- L330-L330
    this.iscft[:] = False
    # B217 <- L331-L331
    this.needleleaf = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B218 <- L331-L331
    this.needleleaf[:] = SPVAL
    # B219 <- L332-L332
    this.nfixer = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B220 <- L332-L332
    this.nfixer[:] = SPVAL
    # B221 <- L335-L335
    this.bendresist = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B222 <- L335-L335
    this.bendresist[:] = SPVAL
    # B223 <- L336-L336
    this.vegshape = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B224 <- L336-L336
    this.vegshape[:] = SPVAL
    # B225 <- L337-L337
    this.stocking = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B226 <- L337-L337
    this.stocking[:] = SPVAL
    # B227 <- L338-L338
    this.taper = np.zeros(((_elm_varpar.numpft) - (0) + 1,), dtype=np.float64)
    # B228 <- L338-L338
    this.taper[:] = SPVAL
    # B229 <- L340-L435
    for m in range(0, _elm_varpar.numpft + 1):
        for ib in range(1, NUMRAD + 1):
            this.rhol[m - 1, ib - 1] = _pftvarcon.rhol[(m) - (0), ib - 1]
            this.rhos[m - 1, ib - 1] = _pftvarcon.rhos[(m) - (0), ib - 1]
            this.taul[m - 1, ib - 1] = _pftvarcon.taul[(m) - (0), ib - 1]
            this.taus[m - 1, ib - 1] = _pftvarcon.taus[(m) - (0), ib - 1]
        this.z0mr[m - 1] = _pftvarcon.z0mr[(m) - (0)]
        this.displar[m - 1] = _pftvarcon.displar[(m) - (0)]
        this.dleaf[m - 1] = _pftvarcon.dleaf[(m) - (0)]
        this.xl[m - 1] = _pftvarcon.xl[(m) - (0)]
        this.c3psn[m - 1] = _pftvarcon.c3psn[(m) - (0)]
        this.slatop[m - 1] = _pftvarcon.slatop[(m) - (0)]
        this.dsladlai[m - 1] = _pftvarcon.dsladlai[(m) - (0)]
        this.leafcn[m - 1] = _pftvarcon.leafcn[(m) - (0)]
        this.flnr[m - 1] = _pftvarcon.flnr[(m) - (0)]
        this.smpso[m - 1] = _pftvarcon.smpso[(m) - (0)]
        this.smpsc[m - 1] = _pftvarcon.smpsc[(m) - (0)]
        this.fnitr[m - 1] = _pftvarcon.fnitr[(m) - (0)]
        this.woody[m - 1] = _pftvarcon.woody[(m) - (0)]
        this.lflitcn[m - 1] = _pftvarcon.lflitcn[(m) - (0)]
        this.frootcn[m - 1] = _pftvarcon.frootcn[(m) - (0)]
        this.livewdcn[m - 1] = _pftvarcon.livewdcn[(m) - (0)]
        this.deadwdcn[m - 1] = _pftvarcon.deadwdcn[(m) - (0)]
        this.graincn[m - 1] = _pftvarcon.graincn[(m) - (0)]
        this.froot_leaf[m - 1] = _pftvarcon.froot_leaf[(m) - (0)]
        this.stem_leaf[m - 1] = _pftvarcon.stem_leaf[(m) - (0)]
        this.croot_stem[m - 1] = _pftvarcon.croot_stem[(m) - (0)]
        this.flivewd[m - 1] = _pftvarcon.flivewd[(m) - (0)]
        this.fcur[m - 1] = _pftvarcon.fcur[(m) - (0)]
        this.lf_flab[m - 1] = _pftvarcon.lf_flab[(m) - (0)]
        this.lf_fcel[m - 1] = _pftvarcon.lf_fcel[(m) - (0)]
        this.lf_flig[m - 1] = _pftvarcon.lf_flig[(m) - (0)]
        this.fr_flab[m - 1] = _pftvarcon.fr_flab[(m) - (0)]
        this.fr_fcel[m - 1] = _pftvarcon.fr_fcel[(m) - (0)]
        this.fr_flig[m - 1] = _pftvarcon.fr_flig[(m) - (0)]
        this.leaf_long[m - 1] = _pftvarcon.leaf_long[(m) - (0)]
        this.froot_long[m - 1] = _pftvarcon.froot_long[(m) - (0)]
        this.evergreen[m - 1] = _pftvarcon.evergreen[(m) - (0)]
        this.stress_decid[m - 1] = _pftvarcon.stress_decid[(m) - (0)]
        this.season_decid[m - 1] = _pftvarcon.season_decid[(m) - (0)]
        this.dwood[m - 1] = _pftvarcon.dwood
        this.root_radius[m - 1] = F_0P29EM03
        this.root_density[m - 1] = F_0P31E06
        this.manunitro[m - 1] = _pftvarcon.manunitro[(m) - (0)]
        this.fleafcn[m - 1] = _pftvarcon.fleafcn[(m) - (0)]
        this.ffrootcn[m - 1] = _pftvarcon.ffrootcn[(m) - (0)]
        this.fstemcn[m - 1] = _pftvarcon.fstemcn[(m) - (0)]
        this.presharv[m - 1] = _pftvarcon.presharv[(m) - (0)]
        this.convfact[m - 1] = _pftvarcon.convfact[(m) - (0)]
        this.fyield[m - 1] = _pftvarcon.fyield[(m) - (0)]
        this.leafcp[m - 1] = _pftvarcon.leafcp[(m) - (0)]
        this.lflitcp[m - 1] = _pftvarcon.lflitcp[(m) - (0)]
        this.frootcp[m - 1] = _pftvarcon.frootcp[(m) - (0)]
        this.livewdcp[m - 1] = _pftvarcon.livewdcp[(m) - (0)]
        this.deadwdcp[m - 1] = _pftvarcon.deadwdcp[(m) - (0)]
        this.graincp[m - 1] = _pftvarcon.graincp[(m) - (0)]
        this.fnr[m - 1] = _pftvarcon.fnr[(m) - (0)]
        this.act25[m - 1] = _pftvarcon.act25[(m) - (0)]
        this.kcha[m - 1] = _pftvarcon.kcha[(m) - (0)]
        this.koha[m - 1] = _pftvarcon.koha[(m) - (0)]
        this.cpha[m - 1] = _pftvarcon.cpha[(m) - (0)]
        this.vcmaxha[m - 1] = _pftvarcon.vcmaxha[(m) - (0)]
        this.jmaxha[m - 1] = _pftvarcon.jmaxha[(m) - (0)]
        this.tpuha[m - 1] = _pftvarcon.tpuha[(m) - (0)]
        this.lmrha[m - 1] = _pftvarcon.lmrha[(m) - (0)]
        this.vcmaxhd[m - 1] = _pftvarcon.vcmaxhd[(m) - (0)]
        this.jmaxhd[m - 1] = _pftvarcon.jmaxhd[(m) - (0)]
        this.tpuhd[m - 1] = _pftvarcon.tpuhd[(m) - (0)]
        this.lmrhd[m - 1] = _pftvarcon.lmrhd[(m) - (0)]
        this.lmrse[m - 1] = _pftvarcon.lmrse[(m) - (0)]
        this.qe[m - 1] = _pftvarcon.qe[(m) - (0)]
        this.theta_cj[m - 1] = _pftvarcon.theta_cj[(m) - (0)]
        this.bbbopt[m - 1] = _pftvarcon.bbbopt[(m) - (0)]
        this.mbbopt[m - 1] = _pftvarcon.mbbopt[(m) - (0)]
        this.nstor[m - 1] = _pftvarcon.nstor[(m) - (0)]
        this.br_xr[m - 1] = _pftvarcon.br_xr[(m) - (0)]
        this.climatezone[m - 1] = _pftvarcon.climatezone[(m) - (0)]
        this.nonvascular[m - 1] = _pftvarcon.nonvascular[(m) - (0)]
        this.graminoid[m - 1] = _pftvarcon.graminoid[(m) - (0)]
        this.iscft[m - 1] = _pftvarcon.iscft[(m) - (0)]
        this.needleleaf[m - 1] = _pftvarcon.needleleaf[(m) - (0)]
        this.nfixer[m - 1] = _pftvarcon.nfixer[(m) - (0)]
    # B230 <- L437-L469
    for m in range(0, _elm_varpar.numpft + 1):
        this.alpha_nfix[m - 1] = _pftvarcon.alpha_nfix[(m) - (0)]
        this.alpha_ptase[m - 1] = _pftvarcon.alpha_ptase[(m) - (0)]
        this.ccost_nfix[m - 1] = _pftvarcon.ccost_nfix[(m) - (0)]
        this.ccost_ptase[m - 1] = _pftvarcon.ccost_ptase[(m) - (0)]
        this.vmax_plant_nh4[m - 1] = _pftvarcon.vmax_plant_nh4[(m) - (0)]
        this.vmax_plant_no3[m - 1] = _pftvarcon.vmax_plant_no3[(m) - (0)]
        this.vmax_plant_p[m - 1] = _pftvarcon.vmax_plant_p[(m) - (0)]
        this.km_plant_nh4[m - 1] = _pftvarcon.km_plant_nh4[(m) - (0)]
        this.km_plant_no3[m - 1] = _pftvarcon.km_plant_no3[(m) - (0)]
        this.km_plant_p[m - 1] = _pftvarcon.km_plant_p[(m) - (0)]
        this.i_vc[m - 1] = _pftvarcon.i_vc[(m) - (0)]
        this.s_vc[m - 1] = _pftvarcon.s_vc[(m) - (0)]
        this.nsc_rtime[m - 1] = _pftvarcon.nsc_rtime[(m) - (0)]
        this.vmax_nfix[m - 1] = _pftvarcon.vmax_nfix[(m) - (0)]
        this.km_nfix[m - 1] = _pftvarcon.km_nfix[(m) - (0)]
        this.vmax_ptase[m - 1] = _pftvarcon.vmax_ptase[(m) - (0)]
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            this.decompmicc_patch_vr[m - 1, j - 1] = _pftvarcon.decompmicc_patch_vr[j - 1, (m) - (0)]
        if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
            this.leafcn[m - 1] = _pftvarcon.leafcn_obs[(m) - (0)]
            this.frootcn[m - 1] = _pftvarcon.frootcn_obs[(m) - (0)]
            this.livewdcn[m - 1] = _pftvarcon.livewdcn_obs[(m) - (0)]
            this.deadwdcn[m - 1] = _pftvarcon.deadwdcn_obs[(m) - (0)]
            this.leafcp[m - 1] = _pftvarcon.leafcp_obs[(m) - (0)]
            this.frootcp[m - 1] = _pftvarcon.frootcp_obs[(m) - (0)]
            this.livewdcp[m - 1] = _pftvarcon.livewdcp_obs[(m) - (0)]
            this.deadwdcp[m - 1] = _pftvarcon.deadwdcp_obs[(m) - (0)]
    # B231 <- L471-L478
    for m in range(0, NSOILORDER + 1):
        this.pinit_beta1[m - 1] = _pftvarcon.pinit_beta1[(m) - (0)]
        this.pinit_beta2[m - 1] = _pftvarcon.pinit_beta2[(m) - (0)]
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            this.vmax_minsurf_p_vr[m - 1, j - 1] = _pftvarcon.vmax_minsurf_p_vr[j - 1, (m) - (0)]
            this.km_minsurf_p_vr[m - 1, j - 1] = _pftvarcon.km_minsurf_p_vr[j - 1, (m) - (0)]
    # B232 <- L480-L480
    this.km_decomp_nh4 = _pftvarcon.km_decomp_nh4
    # B233 <- L481-L481
    this.km_decomp_no3 = _pftvarcon.km_decomp_no3
    # B234 <- L482-L482
    this.km_decomp_p = _pftvarcon.km_decomp_p
    # B235 <- L483-L483
    this.km_nit = _pftvarcon.km_nit
    # B236 <- L484-L484
    this.km_den = _pftvarcon.km_den
    # B237 <- L485-L485
    this.km_ptase = _pftvarcon.km_ptase
    # B238 <- L486-L486
    this.lamda_ptase = _pftvarcon.lamda_ptase
    # B239 <- L487-L487
    this.tc_stress = _pftvarcon.tc_stress
    # B240 <- L490-L495
    for m in range(0, _elm_varpar.numpft + 1):
        this.bendresist[m - 1] = _pftvarcon.bendresist[(m) - (0)]
        this.vegshape[m - 1] = _pftvarcon.vegshape[(m) - (0)]
        this.stocking[m - 1] = _pftvarcon.stocking[(m) - (0)]
        this.taper[m - 1] = _pftvarcon.taper[(m) - (0)]
    return
