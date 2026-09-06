"""Machine-translated from pftvarcon.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call pftconrd before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from pftvarcon_constants import *  # noqa: F401,F403
from pftvarcon_use_constants import *  # noqa: F401,F403
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import spmdmod_numpy as _spmdmod

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'pftconrd': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'set_is_pft_known_to_model': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'set_num_cfts_known_to_model': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}}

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

noveg = None  # module state (int32), set by init
ndllf_evr_tmp_tree = None  # module state (int32), set by init
ndllf_evr_brl_tree = None  # module state (int32), set by init
ndllf_dcd_brl_tree = None  # module state (int32), set by init
nbrdlf_evr_trp_tree = None  # module state (int32), set by init
nbrdlf_evr_tmp_tree = None  # module state (int32), set by init
nbrdlf_dcd_trp_tree = None  # module state (int32), set by init
nbrdlf_dcd_tmp_tree = None  # module state (int32), set by init
nbrdlf_dcd_brl_tree = None  # module state (int32), set by init
ntree = None  # module state (int32), set by init
nbrdlf_evr_shrub = None  # module state (int32), set by init
nbrdlf_dcd_tmp_shrub = None  # module state (int32), set by init
nbrdlf_dcd_brl_shrub = None  # module state (int32), set by init
nc3_arctic_grass = None  # module state (int32), set by init
nc3_nonarctic_grass = None  # module state (int32), set by init
nc4_grass = None  # module state (int32), set by init
npcropmin = None  # module state (int32), set by init
nppercropmin = None  # module state (int32), set by init
ncorn = None  # module state (int32), set by init
ncornirrig = None  # module state (int32), set by init
nscereal = None  # module state (int32), set by init
nscerealirrig = None  # module state (int32), set by init
nwcereal = None  # module state (int32), set by init
nwcerealirrig = None  # module state (int32), set by init
nsoybean = None  # module state (int32), set by init
nsoybeanirrig = None  # module state (int32), set by init
npcropmax = None  # module state (int32), set by init
nppercropmax = None  # module state (int32), set by init
nc3crop = None  # module state (int32), set by init
nc3irrig = None  # module state (int32), set by init
ncassava = None  # module state (int32), set by init
ncassavairrig = None  # module state (int32), set by init
ncotton = None  # module state (int32), set by init
ncottonirrig = None  # module state (int32), set by init
nfoddergrass = None  # module state (int32), set by init
nfoddergrassirrig = None  # module state (int32), set by init
noilpalm = None  # module state (int32), set by init
noilpalmirrig = None  # module state (int32), set by init
nograins = None  # module state (int32), set by init
nograinsirrig = None  # module state (int32), set by init
nrapeseed = None  # module state (int32), set by init
nrapeseedirrig = None  # module state (int32), set by init
nrice = None  # module state (int32), set by init
nriceirrig = None  # module state (int32), set by init
nrtubers = None  # module state (int32), set by init
nrtubersirrig = None  # module state (int32), set by init
nsugarcane = None  # module state (int32), set by init
nsugarcaneirrig = None  # module state (int32), set by init
nmiscanthus = None  # module state (int32), set by init
nmiscanthusirrig = None  # module state (int32), set by init
nswitchgrass = None  # module state (int32), set by init
nswitchgrassirrig = None  # module state (int32), set by init
npoplar = None  # module state (int32), set by init
npoplarirrig = None  # module state (int32), set by init
nwillow = None  # module state (int32), set by init
nwillowirrig = None  # module state (int32), set by init
num_cfts_known_to_model = None  # module state (int32), set by init
dleaf = None  # allocatable/assumed module array, set by init
c3psn = None  # allocatable/assumed module array, set by init
xl = None  # allocatable/assumed module array, set by init
rhol = None  # allocatable/assumed module array, set by init
rhos = None  # allocatable/assumed module array, set by init
taul = None  # allocatable/assumed module array, set by init
taus = None  # allocatable/assumed module array, set by init
z0mr = None  # allocatable/assumed module array, set by init
displar = None  # allocatable/assumed module array, set by init
roota_par = None  # allocatable/assumed module array, set by init
rootb_par = None  # allocatable/assumed module array, set by init
crop = None  # allocatable/assumed module array, set by init
percrop = None  # allocatable/assumed module array, set by init
irrigated = None  # allocatable/assumed module array, set by init
smpso = None  # allocatable/assumed module array, set by init
smpsc = None  # allocatable/assumed module array, set by init
fnitr = None  # allocatable/assumed module array, set by init
slatop = None  # allocatable/assumed module array, set by init
dsladlai = None  # allocatable/assumed module array, set by init
leafcn = None  # allocatable/assumed module array, set by init
flnr = None  # allocatable/assumed module array, set by init
woody = None  # allocatable/assumed module array, set by init
lflitcn = None  # allocatable/assumed module array, set by init
frootcn = None  # allocatable/assumed module array, set by init
livewdcn = None  # allocatable/assumed module array, set by init
deadwdcn = None  # allocatable/assumed module array, set by init
grperc = None  # allocatable/assumed module array, set by init
grpnow = None  # allocatable/assumed module array, set by init
rootprof_beta = None  # allocatable/assumed module array, set by init
leafcp = None  # allocatable/assumed module array, set by init
lflitcp = None  # allocatable/assumed module array, set by init
frootcp = None  # allocatable/assumed module array, set by init
livewdcp = None  # allocatable/assumed module array, set by init
deadwdcp = None  # allocatable/assumed module array, set by init
mergetoelmpft = None  # allocatable/assumed module array, set by init
is_pft_known_to_model = None  # allocatable/assumed module array, set by init
graincn = None  # allocatable/assumed module array, set by init
graincp = None  # allocatable/assumed module array, set by init
mxtmp = None  # allocatable/assumed module array, set by init
baset = None  # allocatable/assumed module array, set by init
declfact = None  # allocatable/assumed module array, set by init
bfact = None  # allocatable/assumed module array, set by init
aleaff = None  # allocatable/assumed module array, set by init
arootf = None  # allocatable/assumed module array, set by init
astemf = None  # allocatable/assumed module array, set by init
arooti = None  # allocatable/assumed module array, set by init
fleafi = None  # allocatable/assumed module array, set by init
allconsl = None  # allocatable/assumed module array, set by init
allconss = None  # allocatable/assumed module array, set by init
ztopmx = None  # allocatable/assumed module array, set by init
laimx = None  # allocatable/assumed module array, set by init
gddmin = None  # allocatable/assumed module array, set by init
hybgdd = None  # allocatable/assumed module array, set by init
lfemerg = None  # allocatable/assumed module array, set by init
grnfill = None  # allocatable/assumed module array, set by init
mxmat = None  # allocatable/assumed module array, set by init
mnnhplantdate = None  # allocatable/assumed module array, set by init
mxnhplantdate = None  # allocatable/assumed module array, set by init
mnshplantdate = None  # allocatable/assumed module array, set by init
mxshplantdate = None  # allocatable/assumed module array, set by init
planttemp = None  # allocatable/assumed module array, set by init
minplanttemp = None  # allocatable/assumed module array, set by init
senestemp = None  # allocatable/assumed module array, set by init
min_days_senes = None  # allocatable/assumed module array, set by init
froot_leaf = None  # allocatable/assumed module array, set by init
stem_leaf = None  # allocatable/assumed module array, set by init
croot_stem = None  # allocatable/assumed module array, set by init
flivewd = None  # allocatable/assumed module array, set by init
fcur = None  # allocatable/assumed module array, set by init
lf_flab = None  # allocatable/assumed module array, set by init
lf_fcel = None  # allocatable/assumed module array, set by init
lf_flig = None  # allocatable/assumed module array, set by init
fr_flab = None  # allocatable/assumed module array, set by init
fr_fcel = None  # allocatable/assumed module array, set by init
fr_flig = None  # allocatable/assumed module array, set by init
leaf_long = None  # allocatable/assumed module array, set by init
froot_long = None  # allocatable/assumed module array, set by init
evergreen = None  # allocatable/assumed module array, set by init
stress_decid = None  # allocatable/assumed module array, set by init
season_decid = None  # allocatable/assumed module array, set by init
pconv = None  # allocatable/assumed module array, set by init
pprod10 = None  # allocatable/assumed module array, set by init
pprod100 = None  # allocatable/assumed module array, set by init
pprodharv10 = None  # allocatable/assumed module array, set by init
cc_leaf = None  # allocatable/assumed module array, set by init
cc_lstem = None  # allocatable/assumed module array, set by init
cc_dstem = None  # allocatable/assumed module array, set by init
cc_other = None  # allocatable/assumed module array, set by init
fm_leaf = None  # allocatable/assumed module array, set by init
fm_lstem = None  # allocatable/assumed module array, set by init
fm_dstem = None  # allocatable/assumed module array, set by init
fm_other = None  # allocatable/assumed module array, set by init
fm_root = None  # allocatable/assumed module array, set by init
fm_lroot = None  # allocatable/assumed module array, set by init
fm_droot = None  # allocatable/assumed module array, set by init
fsr_pft = None  # allocatable/assumed module array, set by init
fd_pft = None  # allocatable/assumed module array, set by init
manunitro = None  # allocatable/assumed module array, set by init
fleafcn = None  # allocatable/assumed module array, set by init
ffrootcn = None  # allocatable/assumed module array, set by init
fstemcn = None  # allocatable/assumed module array, set by init
presharv = None  # allocatable/assumed module array, set by init
convfact = None  # allocatable/assumed module array, set by init
fyield = None  # allocatable/assumed module array, set by init
root_dmx = None  # allocatable/assumed module array, set by init
pftname = None  # allocatable/assumed module array, set by init
vmax_plant_nh4 = None  # allocatable/assumed module array, set by init
vmax_plant_no3 = None  # allocatable/assumed module array, set by init
vmax_plant_p = None  # allocatable/assumed module array, set by init
vmax_minsurf_p_vr = None  # allocatable/assumed module array, set by init
km_plant_nh4 = None  # allocatable/assumed module array, set by init
km_plant_no3 = None  # allocatable/assumed module array, set by init
km_plant_p = None  # allocatable/assumed module array, set by init
km_minsurf_p_vr = None  # allocatable/assumed module array, set by init
km_decomp_nh4 = None  # module state (float64), set by init
km_decomp_no3 = None  # module state (float64), set by init
km_decomp_p = None  # module state (float64), set by init
km_nit = None  # module state (float64), set by init
km_den = None  # module state (float64), set by init
decompmicc_patch_vr = None  # allocatable/assumed module array, set by init
alpha_nfix = None  # allocatable/assumed module array, set by init
alpha_ptase = None  # allocatable/assumed module array, set by init
ccost_nfix = None  # allocatable/assumed module array, set by init
pcost_nfix = None  # allocatable/assumed module array, set by init
ccost_ptase = None  # allocatable/assumed module array, set by init
ncost_ptase = None  # allocatable/assumed module array, set by init
vmax_nfix = None  # allocatable/assumed module array, set by init
km_nfix = None  # allocatable/assumed module array, set by init
vmax_ptase = None  # allocatable/assumed module array, set by init
km_ptase = None  # module state (float64), set by init
lamda_ptase = None  # module state (float64), set by init
i_vc = None  # allocatable/assumed module array, set by init
s_vc = None  # allocatable/assumed module array, set by init
nsc_rtime = None  # allocatable/assumed module array, set by init
pinit_beta1 = None  # allocatable/assumed module array, set by init
pinit_beta2 = None  # allocatable/assumed module array, set by init
leafcn_obs = None  # allocatable/assumed module array, set by init
frootcn_obs = None  # allocatable/assumed module array, set by init
livewdcn_obs = None  # allocatable/assumed module array, set by init
deadwdcn_obs = None  # allocatable/assumed module array, set by init
leafcp_obs = None  # allocatable/assumed module array, set by init
frootcp_obs = None  # allocatable/assumed module array, set by init
livewdcp_obs = None  # allocatable/assumed module array, set by init
deadwdcp_obs = None  # allocatable/assumed module array, set by init
leafcn_obs_flex = None  # allocatable/assumed module array, set by init
frootcn_obs_flex = None  # allocatable/assumed module array, set by init
livewdcn_obs_flex = None  # allocatable/assumed module array, set by init
deadwdcn_obs_flex = None  # allocatable/assumed module array, set by init
leafcp_obs_flex = None  # allocatable/assumed module array, set by init
frootcp_obs_flex = None  # allocatable/assumed module array, set by init
livewdcp_obs_flex = None  # allocatable/assumed module array, set by init
deadwdcp_obs_flex = None  # allocatable/assumed module array, set by init
fnr = None  # allocatable/assumed module array, set by init
act25 = None  # allocatable/assumed module array, set by init
kcha = None  # allocatable/assumed module array, set by init
koha = None  # allocatable/assumed module array, set by init
cpha = None  # allocatable/assumed module array, set by init
vcmaxha = None  # allocatable/assumed module array, set by init
jmaxha = None  # allocatable/assumed module array, set by init
tpuha = None  # allocatable/assumed module array, set by init
lmrha = None  # allocatable/assumed module array, set by init
vcmaxhd = None  # allocatable/assumed module array, set by init
jmaxhd = None  # allocatable/assumed module array, set by init
tpuhd = None  # allocatable/assumed module array, set by init
lmrhd = None  # allocatable/assumed module array, set by init
lmrse = None  # allocatable/assumed module array, set by init
qe = None  # allocatable/assumed module array, set by init
theta_cj = None  # allocatable/assumed module array, set by init
bbbopt = None  # allocatable/assumed module array, set by init
mbbopt = None  # allocatable/assumed module array, set by init
nstor = None  # allocatable/assumed module array, set by init
br_xr = None  # allocatable/assumed module array, set by init
tc_stress = None  # module state (float64), set by init
vcmax_np1 = None  # allocatable/assumed module array, set by init
vcmax_np2 = None  # allocatable/assumed module array, set by init
vcmax_np3 = None  # allocatable/assumed module array, set by init
vcmax_np4 = None  # allocatable/assumed module array, set by init
jmax_np1 = None  # module state (float64), set by init
jmax_np2 = None  # module state (float64), set by init
jmax_np3 = None  # module state (float64), set by init
laimax = None  # module state (float64), set by init
rsub_top_globalmax = None  # module state (float64), set by init
gcbc_p = None  # allocatable/assumed module array, set by init
gcbc_q = None  # allocatable/assumed module array, set by init
gcbr_p = None  # allocatable/assumed module array, set by init
gcbr_q = None  # allocatable/assumed module array, set by init
bendresist = None  # allocatable/assumed module array, set by init
vegshape = None  # allocatable/assumed module array, set by init
stocking = None  # allocatable/assumed module array, set by init
taper = None  # allocatable/assumed module array, set by init
taper_defaults = None  # module state (bool), set by init
climatezone = None  # allocatable/assumed module array, set by init
nonvascular = None  # allocatable/assumed module array, set by init
needleleaf = None  # allocatable/assumed module array, set by init
graminoid = None  # allocatable/assumed module array, set by init
iscft = None  # allocatable/assumed module array, set by init
temp_iscft = None  # allocatable/assumed module array, set by init
nfixer = None  # allocatable/assumed module array, set by init

def pftconrd():
    """L349-L1578 subroutine (machine-translated)."""
    global act25, aleaff, allconsl, allconss, alpha_nfix, alpha_ptase, arootf, arooti, astemf, baset, bbbopt, bendresist, bfact, br_xr, c3psn, cc_dstem, cc_leaf, cc_lstem, cc_other, ccost_nfix, ccost_ptase, climatezone, convfact, cpha, croot_stem, crop, deadwdcn, deadwdcn_obs, deadwdcn_obs_flex, deadwdcp, deadwdcp_obs, deadwdcp_obs_flex, declfact, decompmicc_patch_vr, displar, dleaf, dsladlai, evergreen, fcur, fd_pft, ffrootcn, fleafcn, fleafi, flivewd, flnr, fm_droot, fm_dstem, fm_leaf, fm_lroot, fm_lstem, fm_other, fm_root, fnitr, fnr, fr_fcel, fr_flab, fr_flig, froot_leaf, froot_long, frootcn, frootcn_obs, frootcn_obs_flex, frootcp, frootcp_obs, frootcp_obs_flex, fsr_pft, fstemcn, fyield, gcbc_p, gcbc_q, gcbr_p, gcbr_q, gddmin, graincn, graincp, graminoid, grnfill, grperc, grpnow, hybgdd, i_vc, irrigated, is_pft_known_to_model, iscft, jmax_np1, jmax_np2, jmax_np3, jmaxha, jmaxhd, kcha, km_decomp_nh4, km_decomp_no3, km_decomp_p, km_den, km_minsurf_p_vr, km_nfix, km_nit, km_plant_nh4, km_plant_no3, km_plant_p, km_ptase, koha, laimax, laimx, lamda_ptase, leaf_long, leafcn, leafcn_obs, leafcn_obs_flex, leafcp, leafcp_obs, leafcp_obs_flex, lf_fcel, lf_flab, lf_flig, lfemerg, lflitcn, lflitcp, livewdcn, livewdcn_obs, livewdcn_obs_flex, livewdcp, livewdcp_obs, livewdcp_obs_flex, lmrha, lmrhd, lmrse, manunitro, mbbopt, mergetoelmpft, min_days_senes, minplanttemp, mnnhplantdate, mnshplantdate, mxmat, mxnhplantdate, mxshplantdate, mxtmp, nbrdlf_dcd_brl_shrub, nbrdlf_dcd_brl_tree, nbrdlf_dcd_tmp_shrub, nbrdlf_dcd_tmp_tree, nbrdlf_dcd_trp_tree, nbrdlf_evr_shrub, nbrdlf_evr_tmp_tree, nbrdlf_evr_trp_tree, nc3_arctic_grass, nc3_nonarctic_grass, nc3crop, nc3irrig, nc4_grass, ncassava, ncassavairrig, ncorn, ncornirrig, ncost_ptase, ncotton, ncottonirrig, ndllf_dcd_brl_tree, ndllf_evr_brl_tree, ndllf_evr_tmp_tree, needleleaf, nfixer, nfoddergrass, nfoddergrassirrig, nmiscanthus, nmiscanthusirrig, nograins, nograinsirrig, noilpalm, noilpalmirrig, nonvascular, noveg, npcropmax, npcropmin, npoplar, npoplarirrig, nppercropmax, nppercropmin, nrapeseed, nrapeseedirrig, nrice, nriceirrig, nrtubers, nrtubersirrig, nsc_rtime, nscereal, nscerealirrig, nsoybean, nsoybeanirrig, nstor, nsugarcane, nsugarcaneirrig, nswitchgrass, nswitchgrassirrig, ntree, nwcereal, nwcerealirrig, nwillow, nwillowirrig, pconv, pcost_nfix, percrop, pftname, pinit_beta1, pinit_beta2, planttemp, pprod10, pprod100, pprodharv10, presharv, qe, rhol, rhos, root_dmx, roota_par, rootb_par, rootprof_beta, rsub_top_globalmax, s_vc, season_decid, senestemp, slatop, smpsc, smpso, stem_leaf, stocking, stress_decid, taper, taper_defaults, taul, taus, tc_stress, temp_iscft, theta_cj, tpuha, tpuhd, vcmax_np1, vcmax_np2, vcmax_np3, vcmax_np4, vcmaxha, vcmaxhd, vegshape, vmax_minsurf_p_vr, vmax_nfix, vmax_plant_nh4, vmax_plant_no3, vmax_plant_p, vmax_ptase, woody, xl, z0mr, ztopmx
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    locfn = ''
    i = 0
    n = 0
    ier = 0
    ncid = _new_derived()
    dimid = 0
    npft = 0
    readv = False
    pft_default = False
    ncft0 = 0
    ncft = 0
    noncropmax = 0
    local_iscft = 0.0
    subname = ''
    expected_pftnames = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=object)
    # B001 <- L394-L394
    expected_pftnames[(0) - (0)] = 'not_vegetated                      '
    # B002 <- L395-L395
    expected_pftnames[(1) - (0)] = 'needleleaf_evergreen_temperate_tree'
    # B003 <- L396-L396
    expected_pftnames[(2) - (0)] = 'needleleaf_evergreen_boreal_tree   '
    # B004 <- L397-L397
    expected_pftnames[(I_3) - (0)] = 'needleleaf_deciduous_boreal_tree   '
    # B005 <- L398-L398
    expected_pftnames[(I_4) - (0)] = 'broadleaf_evergreen_tropical_tree  '
    # B006 <- L399-L399
    expected_pftnames[(I_5) - (0)] = 'broadleaf_evergreen_temperate_tree '
    # B007 <- L400-L400
    expected_pftnames[(I_6) - (0)] = 'broadleaf_deciduous_tropical_tree  '
    # B008 <- L401-L401
    expected_pftnames[(I_7) - (0)] = 'broadleaf_deciduous_temperate_tree '
    # B009 <- L402-L402
    expected_pftnames[(I_8) - (0)] = 'broadleaf_deciduous_boreal_tree    '
    # B010 <- L403-L403
    expected_pftnames[(I_9) - (0)] = 'broadleaf_evergreen_shrub          '
    # B011 <- L404-L404
    expected_pftnames[(I_10) - (0)] = 'broadleaf_deciduous_temperate_shrub'
    # B012 <- L405-L405
    expected_pftnames[(I_11) - (0)] = 'broadleaf_deciduous_boreal_shrub   '
    # B013 <- L406-L406
    expected_pftnames[(I_12) - (0)] = 'c3_arctic_grass                    '
    # B014 <- L407-L407
    expected_pftnames[(I_13) - (0)] = 'c3_non-arctic_grass                '
    # B015 <- L408-L408
    expected_pftnames[(I_14) - (0)] = 'c4_grass                           '
    # B016 <- L409-L409
    expected_pftnames[(I_15) - (0)] = 'c3_crop                            '
    # B017 <- L410-L410
    expected_pftnames[(I_16) - (0)] = 'c3_irrigated                       '
    # B018 <- L411-L411
    expected_pftnames[(I_17) - (0)] = 'corn                               '
    # B019 <- L412-L412
    expected_pftnames[(I_18) - (0)] = 'irrigated_corn                     '
    # B020 <- L413-L413
    expected_pftnames[(I_19) - (0)] = 'spring_temperate_cereal            '
    # B021 <- L414-L414
    expected_pftnames[(I_20) - (0)] = 'irrigated_spring_temperate_cereal  '
    # B022 <- L415-L415
    expected_pftnames[(I_21) - (0)] = 'winter_temperate_cereal            '
    # B023 <- L416-L416
    expected_pftnames[(I_22) - (0)] = 'irrigated_winter_temperate_cereal  '
    # B024 <- L417-L417
    expected_pftnames[(I_23) - (0)] = 'soybean                            '
    # B025 <- L418-L418
    expected_pftnames[(I_24) - (0)] = 'irrigated_soybean                  '
    # B026 <- L419-L419
    expected_pftnames[(I_25) - (0)] = 'cassava                            '
    # B027 <- L420-L420
    expected_pftnames[(I_26) - (0)] = 'irrigated_cassava                  '
    # B028 <- L421-L421
    expected_pftnames[(I_27) - (0)] = 'cotton                             '
    # B029 <- L422-L422
    expected_pftnames[(I_28) - (0)] = 'irrigated_cotton                   '
    # B030 <- L423-L423
    expected_pftnames[(I_29) - (0)] = 'foddergrass                        '
    # B031 <- L424-L424
    expected_pftnames[(I_30) - (0)] = 'irrigated_foddergrass              '
    # B032 <- L425-L425
    expected_pftnames[(I_31) - (0)] = 'oilpalm                            '
    # B033 <- L426-L426
    expected_pftnames[(I_32) - (0)] = 'irrigated_oilpalm                  '
    # B034 <- L427-L427
    expected_pftnames[(I_33) - (0)] = 'other_grains                       '
    # B035 <- L428-L428
    expected_pftnames[(I_34) - (0)] = 'irrigated_other_grains             '
    # B036 <- L429-L429
    expected_pftnames[(I_35) - (0)] = 'rapeseed                           '
    # B037 <- L430-L430
    expected_pftnames[(I_36) - (0)] = 'irrigated_rapeseed                 '
    # B038 <- L431-L431
    expected_pftnames[(I_37) - (0)] = 'rice                               '
    # B039 <- L432-L432
    expected_pftnames[(I_38) - (0)] = 'irrigated_rice                     '
    # B040 <- L433-L433
    expected_pftnames[(I_39) - (0)] = 'root_tubers                        '
    # B041 <- L434-L434
    expected_pftnames[(I_40) - (0)] = 'irrigated_root_tubers              '
    # B042 <- L435-L435
    expected_pftnames[(I_41) - (0)] = 'sugarcane                          '
    # B043 <- L436-L436
    expected_pftnames[(I_42) - (0)] = 'irrigated_sugarcane                '
    # B044 <- L437-L437
    expected_pftnames[(I_43) - (0)] = 'miscanthus                         '
    # B045 <- L438-L438
    expected_pftnames[(I_44) - (0)] = 'irrigated_miscanthus               '
    # B046 <- L439-L439
    expected_pftnames[(I_45) - (0)] = 'switchgrass                        '
    # B047 <- L440-L440
    expected_pftnames[(I_46) - (0)] = 'irrigated_switchgrass              '
    # B048 <- L441-L441
    expected_pftnames[(I_47) - (0)] = 'poplar                             '
    # B049 <- L442-L442
    expected_pftnames[(I_48) - (0)] = 'irrigated_poplar                   '
    # B050 <- L443-L443
    expected_pftnames[(I_49) - (0)] = 'willow                             '
    # B051 <- L444-L444
    expected_pftnames[(I_50) - (0)] = 'irrigated_willow                   '
    # B052 <- L447-L449
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
    # B053 <- L450-L450 AGENT_QUEUE: call to external subroutine 'getfil'
    raise NotImplementedError("call to external subroutine 'getfil'")  # B053
    # B054 <- L451-L451
    pass  # ncd_pio_openfile (infra stub)
    # B055 <- L452-L452
    pass  # ncd_inqdid (infra stub)
    # B056 <- L453-L453
    pass  # ncd_inqdlen (infra stub)
    # B057 <- L456-L456
    _elm_varpar.mxpft = (npft - 1)
    # B058 <- L457-L457
    _elm_varpar.mxpft_nc = (npft - 1)
    # B059 <- L462-L462
    if ((npft < _elm_varpar.maxpatch_pft) and (not _elm_varctl.use_crop)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B060 <- L464-L464
    dleaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B061 <- L465-L465
    c3psn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B062 <- L466-L466
    xl = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B063 <- L467-L467
    rhol = np.zeros(((_elm_varpar.mxpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B064 <- L468-L468
    rhos = np.zeros(((_elm_varpar.mxpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B065 <- L469-L469
    taul = np.zeros(((_elm_varpar.mxpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B066 <- L470-L470
    taus = np.zeros(((_elm_varpar.mxpft) - (0) + 1, NUMRAD), dtype=np.float64)
    # B067 <- L471-L471
    z0mr = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B068 <- L472-L472
    displar = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B069 <- L473-L473
    roota_par = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B070 <- L474-L474
    rootb_par = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B071 <- L475-L475
    crop = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B072 <- L476-L476
    percrop = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B073 <- L477-L477
    irrigated = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B074 <- L478-L478
    smpso = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B075 <- L479-L479
    smpsc = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B076 <- L480-L480
    fnitr = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B077 <- L481-L481
    slatop = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B078 <- L482-L482
    dsladlai = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B079 <- L483-L483
    leafcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B080 <- L484-L484
    flnr = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B081 <- L485-L485
    woody = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B082 <- L486-L486
    lflitcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B083 <- L487-L487
    frootcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B084 <- L488-L488
    livewdcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B085 <- L489-L489
    deadwdcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B086 <- L492-L492
    leafcp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B087 <- L493-L493
    lflitcp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B088 <- L494-L494
    frootcp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B089 <- L495-L495
    livewdcp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B090 <- L496-L496
    deadwdcp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B091 <- L498-L498
    grperc = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B092 <- L499-L499
    grpnow = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B093 <- L500-L500
    rootprof_beta = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B094 <- L502-L502
    mergetoelmpft = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B095 <- L503-L503
    is_pft_known_to_model = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.bool_)
    # B096 <- L505-L505
    graincn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B097 <- L506-L506
    graincp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B098 <- L507-L507
    mxtmp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B099 <- L508-L508
    baset = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B100 <- L509-L509
    declfact = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B101 <- L510-L510
    bfact = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B102 <- L511-L511
    aleaff = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B103 <- L512-L512
    arootf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B104 <- L513-L513
    astemf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B105 <- L514-L514
    arooti = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B106 <- L515-L515
    fleafi = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B107 <- L516-L516
    allconsl = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B108 <- L517-L517
    allconss = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B109 <- L518-L518
    ztopmx = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B110 <- L519-L519
    laimx = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B111 <- L520-L520
    gddmin = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B112 <- L521-L521
    hybgdd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B113 <- L522-L522
    lfemerg = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B114 <- L523-L523
    grnfill = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B115 <- L524-L524
    mxmat = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B116 <- L525-L525
    mnnhplantdate = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B117 <- L526-L526
    mxnhplantdate = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B118 <- L527-L527
    mnshplantdate = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B119 <- L528-L528
    mxshplantdate = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.int32)
    # B120 <- L529-L529
    planttemp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B121 <- L530-L530
    minplanttemp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B122 <- L531-L531
    senestemp = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B123 <- L532-L532
    min_days_senes = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B124 <- L533-L533
    froot_leaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B125 <- L534-L534
    stem_leaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B126 <- L535-L535
    croot_stem = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B127 <- L536-L536
    flivewd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B128 <- L537-L537
    fcur = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B129 <- L538-L538
    lf_flab = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B130 <- L539-L539
    lf_fcel = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B131 <- L540-L540
    lf_flig = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B132 <- L541-L541
    fr_flab = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B133 <- L542-L542
    fr_fcel = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B134 <- L543-L543
    fr_flig = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B135 <- L544-L544
    leaf_long = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B136 <- L545-L545
    froot_long = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B137 <- L546-L546
    evergreen = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B138 <- L547-L547
    stress_decid = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B139 <- L548-L548
    season_decid = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B140 <- L549-L549
    pconv = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B141 <- L550-L550
    pprod10 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B142 <- L551-L551
    pprod100 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B143 <- L552-L552
    pprodharv10 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B144 <- L553-L553
    cc_leaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B145 <- L554-L554
    cc_lstem = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B146 <- L555-L555
    cc_dstem = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B147 <- L556-L556
    cc_other = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B148 <- L557-L557
    fm_leaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B149 <- L558-L558
    fm_lstem = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B150 <- L559-L559
    fm_dstem = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B151 <- L560-L560
    fm_other = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B152 <- L561-L561
    fm_root = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B153 <- L562-L562
    fm_lroot = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B154 <- L563-L563
    fm_droot = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B155 <- L564-L564
    fsr_pft = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B156 <- L565-L565
    fd_pft = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B157 <- L566-L566
    manunitro = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B158 <- L567-L567
    fleafcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B159 <- L568-L568
    ffrootcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B160 <- L569-L569
    fstemcn = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B161 <- L570-L570
    presharv = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B162 <- L571-L571
    convfact = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B163 <- L572-L572
    fyield = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B164 <- L573-L573
    root_dmx = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B165 <- L575-L579
    if _elm_varctl.use_crop:
        pftname = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=object)
    else:
        pftname = np.zeros(((_elm_varpar.mxpft_nc) - (0) + 1,), dtype=object)
    # B166 <- L581-L581
    vmax_plant_nh4 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B167 <- L582-L582
    vmax_plant_no3 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B168 <- L583-L583
    vmax_plant_p = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B169 <- L584-L584
    vmax_minsurf_p_vr = np.zeros((_elm_varpar.nlevdecomp_full, (NSOILORDER) - (0) + 1), dtype=np.float64)
    # B170 <- L585-L585
    km_plant_nh4 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B171 <- L586-L586
    km_plant_no3 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B172 <- L587-L587
    km_plant_p = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B173 <- L588-L588
    km_minsurf_p_vr = np.zeros((_elm_varpar.nlevdecomp_full, (NSOILORDER) - (0) + 1), dtype=np.float64)
    # B174 <- L589-L589
    decompmicc_patch_vr = np.zeros((_elm_varpar.nlevdecomp_full, (_elm_varpar.mxpft) - (0) + 1), dtype=np.float64)
    # B175 <- L590-L590
    vmax_ptase = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B176 <- L591-L591
    i_vc = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B177 <- L592-L592
    s_vc = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B178 <- L593-L593
    nsc_rtime = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B179 <- L594-L594
    pinit_beta1 = np.zeros(((NSOILORDER) - (0) + 1,), dtype=np.float64)
    # B180 <- L595-L595
    pinit_beta2 = np.zeros(((NSOILORDER) - (0) + 1,), dtype=np.float64)
    # B181 <- L596-L596
    alpha_nfix = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B182 <- L597-L597
    alpha_ptase = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B183 <- L598-L598
    ccost_nfix = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B184 <- L599-L599
    pcost_nfix = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B185 <- L600-L600
    ccost_ptase = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B186 <- L601-L601
    ncost_ptase = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B187 <- L602-L602
    vmax_nfix = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B188 <- L603-L603
    km_nfix = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B189 <- L605-L605
    leafcn_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B190 <- L606-L606
    frootcn_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B191 <- L607-L607
    livewdcn_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B192 <- L608-L608
    deadwdcn_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B193 <- L609-L609
    leafcp_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B194 <- L610-L610
    frootcp_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B195 <- L611-L611
    livewdcp_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B196 <- L612-L612
    deadwdcp_obs = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B197 <- L613-L613
    leafcn_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B198 <- L614-L614
    frootcn_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B199 <- L615-L615
    livewdcn_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B200 <- L616-L616
    deadwdcn_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B201 <- L617-L617
    leafcp_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B202 <- L618-L618
    frootcp_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B203 <- L619-L619
    livewdcp_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B204 <- L620-L620
    deadwdcp_obs_flex = np.zeros(((_elm_varpar.mxpft) - (0) + 1, 2), dtype=np.float64)
    # B205 <- L621-L621
    vcmax_np1 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B206 <- L622-L622
    vcmax_np2 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B207 <- L623-L623
    vcmax_np3 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B208 <- L624-L624
    vcmax_np4 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B209 <- L626-L626
    fnr = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B210 <- L627-L627
    act25 = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B211 <- L628-L628
    kcha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B212 <- L629-L629
    koha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B213 <- L630-L630
    cpha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B214 <- L631-L631
    vcmaxha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B215 <- L632-L632
    jmaxha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B216 <- L633-L633
    tpuha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B217 <- L634-L634
    lmrha = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B218 <- L635-L635
    vcmaxhd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B219 <- L636-L636
    jmaxhd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B220 <- L637-L637
    tpuhd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B221 <- L638-L638
    lmrhd = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B222 <- L639-L639
    lmrse = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B223 <- L640-L640
    qe = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B224 <- L641-L641
    theta_cj = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B225 <- L642-L642
    bbbopt = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B226 <- L643-L643
    mbbopt = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B227 <- L644-L644
    nstor = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B228 <- L645-L645
    br_xr = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B229 <- L647-L647
    gcbc_p = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B230 <- L648-L648
    gcbc_q = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B231 <- L649-L649
    gcbr_p = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B232 <- L650-L650
    gcbr_q = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B233 <- L652-L652
    climatezone = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B234 <- L653-L653
    nonvascular = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B235 <- L654-L654
    graminoid = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B236 <- L655-L655
    iscft = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.bool_)
    # B237 <- L656-L656
    temp_iscft = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B238 <- L657-L657
    needleleaf = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B239 <- L658-L658
    nfixer = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B240 <- L661-L661
    bendresist = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B241 <- L662-L662
    vegshape = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B242 <- L663-L663
    stocking = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B243 <- L664-L664
    taper = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B244 <- L669-L669
    pass  # ncd_io (infra stub)
    # B245 <- L670-L670
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B246 <- L673-L673
    pft_default = True
    # B247 <- L674-L678
    for i in range(0, (_f_min(npft, np.size(expected_pftnames)) - 1) + 1):
        if (_f_trim(_f_adjustl(pftname[(i) - (0)])) != _f_trim(expected_pftnames[(i) - (0)])):
            pft_default = False
    # B248 <- L680-L680
    pass  # ncd_io (infra stub)
    # B249 <- L681-L681
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B250 <- L682-L682
    pass  # ncd_io (infra stub)
    # B251 <- L683-L683
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B252 <- L684-L684
    pass  # ncd_io (infra stub)
    # B253 <- L685-L685
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B254 <- L686-L686
    pass  # ncd_io (infra stub)
    # B255 <- L687-L687
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B256 <- L688-L688
    pass  # ncd_io (infra stub)
    # B257 <- L689-L689
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B258 <- L690-L690
    pass  # ncd_io (infra stub)
    # B259 <- L691-L691
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B260 <- L692-L692
    pass  # ncd_io (infra stub)
    # B261 <- L693-L693
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B262 <- L694-L694
    pass  # ncd_io (infra stub)
    # B263 <- L695-L695
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B264 <- L696-L696
    pass  # ncd_io (infra stub)
    # B265 <- L697-L697
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B266 <- L698-L698
    pass  # ncd_io (infra stub)
    # B267 <- L699-L699
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B268 <- L700-L700
    pass  # ncd_io (infra stub)
    # B269 <- L701-L701
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B270 <- L702-L702
    pass  # ncd_io (infra stub)
    # B271 <- L703-L703
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B272 <- L704-L704
    pass  # ncd_io (infra stub)
    # B273 <- L705-L705
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B274 <- L706-L706
    pass  # ncd_io (infra stub)
    # B275 <- L707-L707
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B276 <- L708-L708
    pass  # ncd_io (infra stub)
    # B277 <- L709-L709
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B278 <- L710-L710
    pass  # ncd_io (infra stub)
    # B279 <- L711-L711
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B280 <- L712-L712
    pass  # ncd_io (infra stub)
    # B281 <- L713-L713
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B282 <- L714-L714
    pass  # ncd_io (infra stub)
    # B283 <- L715-L715
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B284 <- L716-L716
    pass  # ncd_io (infra stub)
    # B285 <- L717-L717
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B286 <- L718-L718
    pass  # ncd_io (infra stub)
    # B287 <- L719-L719
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B288 <- L720-L720
    pass  # ncd_io (infra stub)
    # B289 <- L721-L721
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B290 <- L722-L722
    pass  # ncd_io (infra stub)
    # B291 <- L723-L723
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B292 <- L724-L724
    pass  # ncd_io (infra stub)
    # B293 <- L725-L725
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B294 <- L726-L726
    pass  # ncd_io (infra stub)
    # B295 <- L727-L727
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B296 <- L728-L728
    pass  # ncd_io (infra stub)
    # B297 <- L729-L729
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B298 <- L730-L730
    pass  # ncd_io (infra stub)
    # B299 <- L731-L731
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B300 <- L732-L732
    pass  # ncd_io (infra stub)
    # B301 <- L733-L733
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B302 <- L736-L736
    pass  # ncd_io (infra stub)
    # B303 <- L737-L737
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B304 <- L738-L738
    pass  # ncd_io (infra stub)
    # B305 <- L739-L739
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B306 <- L740-L740
    pass  # ncd_io (infra stub)
    # B307 <- L741-L741
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B308 <- L742-L742
    pass  # ncd_io (infra stub)
    # B309 <- L743-L743
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B310 <- L744-L744
    pass  # ncd_io (infra stub)
    # B311 <- L745-L745
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B312 <- L748-L748
    pass  # ncd_io (infra stub)
    # B313 <- L749-L749
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B314 <- L750-L750
    pass  # ncd_io (infra stub)
    # B315 <- L751-L751
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B316 <- L752-L752
    pass  # ncd_io (infra stub)
    # B317 <- L753-L753
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B318 <- L754-L754
    pass  # ncd_io (infra stub)
    # B319 <- L755-L755
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B320 <- L756-L756
    pass  # ncd_io (infra stub)
    # B321 <- L757-L757
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B322 <- L758-L758
    pass  # ncd_io (infra stub)
    # B323 <- L759-L759
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B324 <- L760-L760
    pass  # ncd_io (infra stub)
    # B325 <- L761-L761
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B326 <- L762-L762
    pass  # ncd_io (infra stub)
    # B327 <- L763-L763
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B328 <- L764-L764
    pass  # ncd_io (infra stub)
    # B329 <- L765-L765
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B330 <- L766-L766
    pass  # ncd_io (infra stub)
    # B331 <- L767-L767
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B332 <- L768-L768
    pass  # ncd_io (infra stub)
    # B333 <- L769-L769
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B334 <- L770-L770
    pass  # ncd_io (infra stub)
    # B335 <- L771-L771
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B336 <- L772-L772
    pass  # ncd_io (infra stub)
    # B337 <- L773-L773
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B338 <- L774-L774
    pass  # ncd_io (infra stub)
    # B339 <- L775-L775
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B340 <- L776-L776
    pass  # ncd_io (infra stub)
    # B341 <- L777-L777
    if (not readv):
        froot_long[...] = leaf_long
    # B342 <- L779-L779
    pass  # ncd_io (infra stub)
    # B343 <- L780-L780
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B344 <- L781-L781
    pass  # ncd_io (infra stub)
    # B345 <- L782-L782
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B346 <- L783-L783
    pass  # ncd_io (infra stub)
    # B347 <- L784-L784
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B348 <- L785-L785
    pass  # ncd_io (infra stub)
    # B349 <- L786-L791
    if (not readv):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B350 <- L792-L792
    pass  # ncd_io (infra stub)
    # B351 <- L793-L793
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B352 <- L794-L794
    pass  # ncd_io (infra stub)
    # B353 <- L795-L795
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B354 <- L796-L796
    pass  # ncd_io (infra stub)
    # B355 <- L797-L797
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B356 <- L798-L814
    if _elm_varctl.use_crop:
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
    else:
        pass  # ncd_io (infra stub)
        if (not readv):
            percrop[:] = 0.0
    # B357 <- L815-L818
    if _elm_varctl.use_dynroot:
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B358 <- L820-L823
    if _elm_varctl.use_vertsoilc:
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B359 <- L824-L824
    pass  # ncd_io (infra stub)
    # B360 <- L825-L825
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B361 <- L826-L826
    pass  # ncd_io (infra stub)
    # B362 <- L827-L827
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B363 <- L828-L828
    pass  # ncd_io (infra stub)
    # B364 <- L829-L829
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B365 <- L830-L830
    pass  # ncd_io (infra stub)
    # B366 <- L831-L831
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B367 <- L832-L832
    pass  # ncd_io (infra stub)
    # B368 <- L833-L833
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B369 <- L834-L834
    pass  # ncd_io (infra stub)
    # B370 <- L835-L835
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B371 <- L836-L836
    pass  # ncd_io (infra stub)
    # B372 <- L837-L837
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B373 <- L838-L838
    pass  # ncd_io (infra stub)
    # B374 <- L839-L839
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B375 <- L840-L840
    pass  # ncd_io (infra stub)
    # B376 <- L841-L841
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B377 <- L842-L842
    pass  # ncd_io (infra stub)
    # B378 <- L843-L843
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B379 <- L844-L844
    pass  # ncd_io (infra stub)
    # B380 <- L845-L845
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B381 <- L846-L846
    pass  # ncd_io (infra stub)
    # B382 <- L847-L847
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B383 <- L848-L848
    pass  # ncd_io (infra stub)
    # B384 <- L849-L849
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B385 <- L850-L850
    pass  # ncd_io (infra stub)
    # B386 <- L851-L851
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B387 <- L852-L852
    pass  # ncd_io (infra stub)
    # B388 <- L853-L853
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B389 <- L854-L854
    pass  # ncd_io (infra stub)
    # B390 <- L855-L855
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B391 <- L856-L856
    pass  # ncd_io (infra stub)
    # B392 <- L857-L857
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B393 <- L858-L858
    pass  # ncd_io (infra stub)
    # B394 <- L859-L859
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B395 <- L860-L860
    pass  # ncd_io (infra stub)
    # B396 <- L861-L861
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B397 <- L862-L862
    pass  # ncd_io (infra stub)
    # B398 <- L863-L863
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B399 <- L864-L864
    pass  # ncd_io (infra stub)
    # B400 <- L865-L865
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B401 <- L866-L866
    pass  # ncd_io (infra stub)
    # B402 <- L867-L867
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B403 <- L868-L868
    pass  # ncd_io (infra stub)
    # B404 <- L869-L869
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B405 <- L870-L870
    pass  # ncd_io (infra stub)
    # B406 <- L871-L871
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B407 <- L872-L872
    pass  # ncd_io (infra stub)
    # B408 <- L873-L873
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B409 <- L874-L874
    pass  # ncd_io (infra stub)
    # B410 <- L875-L875
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B411 <- L876-L876
    pass  # ncd_io (infra stub)
    # B412 <- L877-L877
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B413 <- L878-L878
    pass  # ncd_io (infra stub)
    # B414 <- L879-L879
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B415 <- L880-L880
    pass  # ncd_io (infra stub)
    # B416 <- L881-L881
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B417 <- L882-L882
    pass  # ncd_io (infra stub)
    # B418 <- L883-L883
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B419 <- L884-L884
    pass  # ncd_io (infra stub)
    # B420 <- L885-L885
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B421 <- L886-L886
    pass  # ncd_io (infra stub)
    # B422 <- L887-L887
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B423 <- L888-L888
    pass  # ncd_io (infra stub)
    # B424 <- L889-L889
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B425 <- L890-L890
    pass  # ncd_io (infra stub)
    # B426 <- L891-L891
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B427 <- L892-L892
    pass  # ncd_io (infra stub)
    # B428 <- L893-L893
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B429 <- L894-L894
    pass  # ncd_io (infra stub)
    # B430 <- L895-L895
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B431 <- L896-L896
    pass  # ncd_io (infra stub)
    # B432 <- L897-L897
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B433 <- L898-L898
    pass  # ncd_io (infra stub)
    # B434 <- L899-L899
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B435 <- L900-L900
    pass  # ncd_io (infra stub)
    # B436 <- L901-L901
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B437 <- L902-L902
    pass  # ncd_io (infra stub)
    # B438 <- L903-L903
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B439 <- L904-L904
    pass  # ncd_io (infra stub)
    # B440 <- L905-L905
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B441 <- L906-L906
    pass  # ncd_io (infra stub)
    # B442 <- L907-L907
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B443 <- L908-L908
    pass  # ncd_io (infra stub)
    # B444 <- L909-L909
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B445 <- L910-L910
    pass  # ncd_io (infra stub)
    # B446 <- L911-L911
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B447 <- L912-L912
    pass  # ncd_io (infra stub)
    # B448 <- L913-L913
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B449 <- L915-L1034
    if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            raise RuntimeError('endrun')  # endrun (infra stub)
        pass  # ncd_io (infra stub)
        if (not readv):
            pinit_beta1[:] = 0.5
        pass  # ncd_io (infra stub)
        if (not readv):
            pinit_beta2[:] = F_0P1
        if (not _elm_varctl.use_fates):
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                alpha_nfix[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                alpha_ptase[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                ccost_nfix[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                pcost_nfix[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                ccost_ptase[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                ncost_ptase[:] = 0.0
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                nsc_rtime[:] = 1.0
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
            pass  # ncd_io (infra stub)
            if (not readv):
                raise RuntimeError('endrun')  # endrun (infra stub)
    # B450 <- L1035-L1035
    pass  # ncd_io (infra stub)
    # B451 <- L1036-L1036
    if (not readv):
        rsub_top_globalmax = F_10P
    # B452 <- L1038-L1038
    pass  # ncd_io (infra stub)
    # B453 <- L1039-L1039
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B454 <- L1040-L1040
    pass  # ncd_io (infra stub)
    # B455 <- L1041-L1041
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B456 <- L1042-L1042
    pass  # ncd_io (infra stub)
    # B457 <- L1043-L1043
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B458 <- L1044-L1044
    pass  # ncd_io (infra stub)
    # B459 <- L1045-L1045
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B460 <- L1046-L1046
    pass  # ncd_io (infra stub)
    # B461 <- L1047-L1047
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B462 <- L1048-L1048
    pass  # ncd_io (infra stub)
    # B463 <- L1049-L1049
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B464 <- L1050-L1050
    pass  # ncd_io (infra stub)
    # B465 <- L1051-L1051
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B466 <- L1052-L1052
    pass  # ncd_io (infra stub)
    # B467 <- L1053-L1053
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B468 <- L1054-L1054
    pass  # ncd_io (infra stub)
    # B469 <- L1055-L1055
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B470 <- L1056-L1056
    pass  # ncd_io (infra stub)
    # B471 <- L1057-L1057
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B472 <- L1058-L1058
    pass  # ncd_io (infra stub)
    # B473 <- L1059-L1059
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B474 <- L1060-L1060
    pass  # ncd_io (infra stub)
    # B475 <- L1061-L1061
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B476 <- L1062-L1062
    pass  # ncd_io (infra stub)
    # B477 <- L1063-L1063
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B478 <- L1064-L1064
    pass  # ncd_io (infra stub)
    # B479 <- L1065-L1065
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B480 <- L1066-L1066
    pass  # ncd_io (infra stub)
    # B481 <- L1067-L1067
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B482 <- L1068-L1068
    pass  # ncd_io (infra stub)
    # B483 <- L1069-L1069
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B484 <- L1070-L1070
    pass  # ncd_io (infra stub)
    # B485 <- L1071-L1071
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B486 <- L1072-L1072
    pass  # ncd_io (infra stub)
    # B487 <- L1073-L1073
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B488 <- L1074-L1074
    pass  # ncd_io (infra stub)
    # B489 <- L1075-L1075
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B490 <- L1076-L1076
    pass  # ncd_io (infra stub)
    # B491 <- L1078-L1078
    if (not readv):
        br_xr[:] = 0.0
    # B492 <- L1079-L1079
    pass  # ncd_io (infra stub)
    # B493 <- L1080-L1080
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B494 <- L1081-L1081
    pass  # ncd_io (infra stub)
    # B495 <- L1082-L1082
    if (not readv):
        gcbc_p[:] = 0.0
    # B496 <- L1083-L1083
    pass  # ncd_io (infra stub)
    # B497 <- L1084-L1084
    if (not readv):
        gcbc_q[:] = 0.0
    # B498 <- L1085-L1085
    pass  # ncd_io (infra stub)
    # B499 <- L1086-L1086
    if (not readv):
        gcbr_p[:] = 0.0
    # B500 <- L1087-L1087
    pass  # ncd_io (infra stub)
    # B501 <- L1088-L1088
    if (not readv):
        gcbr_q[:] = 0.0
    # B502 <- L1090-L1090
    pass  # ncd_io (infra stub)
    # B503 <- L1092-L1092
    if (not readv):
        pass  # ncd_io (infra stub)
    # B504 <- L1093-L1097
    if (not readv):
        for i in range(0, _elm_varpar.mxpft + 1):
            mergetoelmpft[(i) - (0)] = i
    # B505 <- L1100-L1100
    pass  # ncd_io (infra stub)
    # B506 <- L1101-L1101
    if (not readv):
        bendresist[:] = 1.0
    # B507 <- L1102-L1102
    pass  # ncd_io (infra stub)
    # B508 <- L1103-L1103
    if (not readv):
        vegshape[:] = 1.0
    # B509 <- L1105-L1112
    for i in range(0, (npft - 1) + 1):
        if ((bendresist[(i) - (0)] > 1.0) or (bendresist[(i) - (0)] <= 0.0)):
            raise RuntimeError('endrun')  # endrun (infra stub)
        if ((vegshape[(i) - (0)] > F_2P0) or (vegshape[(i) - (0)] < 1.0)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B510 <- L1114-L1114
    pass  # ncd_io (infra stub)
    # B511 <- L1115-L1119
    if (not readv):
        stocking[:] = F_0P1
    else:
        stocking[:] = (stocking[:] / F_10000P)
    # B512 <- L1120-L1122
    if np.any((stocking[:] >= F_1000P)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B513 <- L1124-L1124
    taper_defaults = False
    # B514 <- L1125-L1125
    pass  # ncd_io (infra stub)
    # B515 <- L1126-L1129
    if (not readv):
        taper[:] = F_200P
        taper_defaults = True
    # B516 <- L1136-L1136
    pass  # ncd_io (infra stub)
    # B517 <- L1137-L1143
    if (not readv):
        if pft_default:
            needleleaf[:] = 0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B518 <- L1146-L1146
    pass  # ncd_io (infra stub)
    # B519 <- L1147-L1153
    if (not readv):
        if pft_default:
            climatezone[:] = 0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B520 <- L1156-L1156
    pass  # ncd_io (infra stub)
    # B521 <- L1157-L1163
    if (not readv):
        if pft_default:
            nfixer[:] = 0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B522 <- L1166-L1166
    pass  # ncd_io (infra stub)
    # B523 <- L1167-L1173
    if (not readv):
        if pft_default:
            nonvascular[:] = 0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B524 <- L1175-L1175
    pass  # ncd_io (infra stub)
    # B525 <- L1176-L1182
    if (not readv):
        if pft_default:
            graminoid[:] = 0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B526 <- L1184-L1184
    pass  # ncd_io (infra stub)
    # B527 <- L1185-L1191
    if (not readv):
        if pft_default:
            temp_iscft[:] = 0.0
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B528 <- L1193-L1193
    pass  # ncd_pio_closefile (infra stub)
    # B529 <- L1196-L1199
    for i in range(0, _elm_varpar.mxpft + 1):
        if (temp_iscft[(i) - (0)] == 1.0):
            iscft[(i) - (0)] = True
        if (temp_iscft[(i) - (0)] == 0.0):
            iscft[(i) - (0)] = False
    # B530 <- L1201-L1422
    if pft_default:
        for i in range(0, _elm_varpar.mxpft + 1):
            if ((not _elm_varctl.use_crop) and (i > _elm_varpar.mxpft_nc)):
                break
            if (not _elm_varctl.use_fates):
                if (_f_trim(_f_adjustl(pftname[(i) - (0)])) != _f_trim(expected_pftnames[(i) - (0)])):
                    pass  # write(iulog,...) log — no dataflow
                    raise RuntimeError('endrun')  # endrun (infra stub)
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'not_vegetated')):
                noveg = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'needleleaf_evergreen_temperate_tree')):
                ndllf_evr_tmp_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'needleleaf_evergreen_boreal_tree')):
                ndllf_evr_brl_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'needleleaf_deciduous_boreal_tree')):
                ndllf_dcd_brl_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_evergreen_tropical_tree')):
                nbrdlf_evr_trp_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_evergreen_temperate_tree')):
                nbrdlf_evr_tmp_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_deciduous_tropical_tree')):
                nbrdlf_dcd_trp_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_deciduous_temperate_tree')):
                nbrdlf_dcd_tmp_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_deciduous_boreal_tree')):
                nbrdlf_dcd_brl_tree = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_evergreen_shrub')):
                nbrdlf_evr_shrub = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_deciduous_temperate_shrub')):
                nbrdlf_dcd_tmp_shrub = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'broadleaf_deciduous_boreal_shrub')):
                nbrdlf_dcd_brl_shrub = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'c3_arctic_grass')):
                nc3_arctic_grass = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'c3_non-arctic_grass')):
                nc3_nonarctic_grass = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'c4_grass')):
                nc4_grass = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'c3_crop')):
                nc3crop = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'c3_irrigated')):
                nc3irrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'corn')):
                ncorn = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_corn')):
                ncornirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'spring_temperate_cereal')):
                nscereal = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_spring_temperate_cereal')):
                nscerealirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'winter_temperate_cereal')):
                nwcereal = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_winter_temperate_cereal')):
                nwcerealirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'soybean')):
                nsoybean = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_soybean')):
                nsoybeanirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'cassava')):
                ncassava = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_cassava')):
                ncassavairrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'cotton')):
                ncotton = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_cotton')):
                ncottonirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'foddergrass')):
                nfoddergrass = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_foddergrass')):
                nfoddergrassirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'oilpalm')):
                noilpalm = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_oilpalm')):
                noilpalmirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'other_grains')):
                nograins = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_other_grains')):
                nograinsirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'rapeseed')):
                nrapeseed = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_rapeseed')):
                nrapeseedirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'rice')):
                nrice = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_rice')):
                nriceirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'root_tubers')):
                nrtubers = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_root_tubers')):
                nrtubersirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'sugarcane')):
                nsugarcane = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_sugarcane')):
                nsugarcaneirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'miscanthus')):
                nmiscanthus = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_miscanthus')):
                nmiscanthusirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'switchgrass')):
                nswitchgrass = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_switchgrass')):
                nswitchgrassirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'poplar')):
                npoplar = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_poplar')):
                npoplarirrig = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'willow')):
                nwillow = i
            if (_fstr_eq(_f_trim(pftname[(i) - (0)]), 'irrigated_willow')):
                nwillowirrig = i
        ntree = nbrdlf_dcd_brl_tree
        npcropmin = ncorn
        if (not _elm_varctl.use_crop):
            npcropmax = nsoybeanirrig
            nppercropmax = 0
        else:
            npcropmax = nrtubersirrig
            nppercropmin = nsugarcane
            nppercropmax = nwillowirrig
        woody[(ndllf_evr_tmp_tree) - (0):(nbrdlf_dcd_brl_tree) - (0) + 1] = 1
        woody[(nbrdlf_evr_shrub) - (0):(nbrdlf_dcd_brl_shrub) - (0) + 1] = 2
        needleleaf[((noveg + 1)) - (0):(ndllf_dcd_brl_tree) - (0) + 1] = 1
        graminoid[(nc3_arctic_grass) - (0):(nc4_grass) - (0) + 1] = 1
        iscft[(npcropmin) - (0):(_f_max(npcropmax, nppercropmax)) - (0) + 1] = True
        nfixer[(nsoybean) - (0)] = 1
        nfixer[(nsoybeanirrig) - (0)] = 1
        climatezone[(ndllf_evr_tmp_tree) - (0)] = 2
        climatezone[(ndllf_evr_brl_tree) - (0)] = I_3
        climatezone[(ndllf_dcd_brl_tree) - (0)] = I_3
        climatezone[(nbrdlf_evr_trp_tree) - (0)] = 1
        climatezone[(nbrdlf_evr_tmp_tree) - (0)] = 2
        climatezone[(nbrdlf_dcd_trp_tree) - (0)] = 1
        climatezone[(nbrdlf_dcd_tmp_tree) - (0)] = 2
        climatezone[(nbrdlf_dcd_brl_tree) - (0)] = I_3
        climatezone[(nbrdlf_dcd_tmp_shrub) - (0)] = 2
        climatezone[(nbrdlf_dcd_brl_shrub) - (0)] = I_3
        climatezone[(nc3_arctic_grass) - (0)] = I_4
    else:
        noveg = (-1)
        npcropmin = (-1)
        npcropmax = (-1)
        nppercropmin = (-1)
        nppercropmax = (-1)
        _elm_varpar.numcft = 0
        ncft = (-1)
        ncft0 = (-1)
        noncropmax = 0
        for i in range(0, (npft - 1) + 1):
            if (((crop[(i) - (0)] >= 1) or (percrop[(i) - (0)] >= 1)) or iscft[(i) - (0)]):
                _elm_varpar.numcft = (_elm_varpar.numcft + 1)
                if _elm_varctl.use_crop:
                    if ((crop[(i) - (0)] >= 1) and iscft[(i) - (0)]):
                        npcropmax = i
                        if (npcropmin <= 0):
                            npcropmin = i
                    if (percrop[(i) - (0)] == 1):
                        nppercropmax = i
                        if (nppercropmin <= 0):
                            nppercropmin = i
                else:
                    if ((crop[(i) - (0)] >= 1) or (percrop[(i) - (0)] >= 1)):
                        iscft[(i) - (0)] = False
                if _elm_varctl.create_crop_landunit:
                    ncft = (ncft + 1)
                    if (ncft0 < 0):
                        ncft0 = i
            elif _elm_varctl.create_crop_landunit:
                noncropmax = i
            if ((((((woody[(i) - (0)] <= 0) and (graminoid[(i) - (0)] <= 0)) and (nonvascular[(i) - (0)] <= 0)) and (not iscft[(i) - (0)])) and (crop[(i) - (0)] <= 0)) and (percrop[(i) - (0)] <= 0)):
                if (noveg >= 0):
                    raise RuntimeError('endrun')  # endrun (infra stub)
                else:
                    noveg = i
        if ((npcropmin < 0) and (npcropmax < 0)):
            npcropmin = npft
            npcropmax = npft
        _elm_varpar.mxpft_nc = (_f_min(_elm_varpar.maxpatch_pft, npft) - 1)
        _elm_varpar.numpft = (_f_min(_elm_varpar.maxpatch_pft, npft) - 1)
        if _elm_varctl.create_crop_landunit:
            if (ncft0 != (noncropmax + 1)):
                raise RuntimeError('endrun')  # endrun (infra stub)
            if (ncft != (npft - 1)):
                raise RuntimeError('endrun')  # endrun (infra stub)
            _elm_varpar.natpft_size = (((_elm_varpar.numpft + 1)) - _elm_varpar.numcft)
            _elm_varpar.cft_size = _elm_varpar.numcft
        else:
            _elm_varpar.natpft_size = (_elm_varpar.numpft + 1)
            _elm_varpar.cft_size = 0
        _elm_varpar.natpft_lb = 0
        _elm_varpar.natpft_ub = ((_elm_varpar.natpft_lb + _elm_varpar.natpft_size) - 1)
        _elm_varpar.cft_lb = (_elm_varpar.natpft_ub + 1)
        _elm_varpar.cft_ub = _f_max(_elm_varpar.cft_lb, ((_elm_varpar.cft_lb + _elm_varpar.cft_size) - 1))
        _elm_varpar.surfpft_lb = _elm_varpar.natpft_lb
        _elm_varpar.surfpft_ub = _elm_varpar.natpft_ub
        _elm_varpar.surfpft_size = _elm_varpar.natpft_size
        _elm_varpar.max_patch_per_col = _f_max((_elm_varpar.numpft + 1), _elm_varpar.numcft, _elm_varpar.maxpatch_urb)
    # B531 <- L1425-L1466
    if (not _elm_varctl.use_fates):
        for i in range(0, _elm_varpar.mxpft + 1):
            if iscft[(i) - (0)]:
                local_iscft = 1.0
            if (not iscft[(i) - (0)]):
                local_iscft = 0.0
            if (i == noveg):
                if ((((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1) or ((((((needleleaf[(i) - (0)] + evergreen[(i) - (0)]) + stress_decid[(i) - (0)]) + season_decid[(i) - (0)]) + nfixer[(i) - (0)])) >= 1)):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
            elif (((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1):
                if ((nonvascular[(i) - (0)] >= 1) and ((((woody[(i) - (0)] + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif ((woody[(i) - (0)] >= 1) and ((((nonvascular[(i) - (0)] + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif ((graminoid[(i) - (0)] >= 1) and ((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif (((_f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)]))) >= 1) and ((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + graminoid[(i) - (0)])) >= 1)):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
                if (((stress_decid[(i) - (0)] * season_decid[(i) - (0)])) >= 1):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif (((evergreen[(i) - (0)] * ((stress_decid[(i) - (0)] + season_decid[(i) - (0)])))) >= 1):
                    pass  # PRINT (diagnostic only, no dataflow)
                    raise RuntimeError('endrun')  # endrun (infra stub)
            else:
                raise RuntimeError('endrun')  # endrun (infra stub)
    # B532 <- L1469-L1479
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
        for i in range(0, (npft - 1) + 1):
            pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
    # B533 <- L1484-L1484
    set_is_pft_known_to_model()
    # B534 <- L1485-L1485
    if (_elm_varpar.cft_size > 0):
        set_num_cfts_known_to_model()
    # B535 <- L1487-L1560
    if (not _elm_varctl.use_fates):
        if (not _elm_varctl.use_crop):
            if ((npcropmax != _elm_varpar.mxpft_nc) and _elm_varpar.crop_prog):
                raise RuntimeError('endrun')  # endrun (infra stub)
        else:
            if (nppercropmax != _elm_varpar.mxpft):
                raise RuntimeError('endrun')  # endrun (infra stub)
        for i in range(0, _elm_varpar.mxpft + 1):
            if ((not _elm_varctl.use_crop) and (i > _elm_varpar.mxpft_nc)):
                break
            if (not pft_default):
                break
            if (not _elm_varctl.use_crop):
                if ((irrigated[(i) - (0)] == 1.0) and ((((((i == nc3irrig) or (i == ncornirrig)) or (i == nscerealirrig)) or (i == nwcerealirrig)) or (i == nsoybeanirrig)))):
                    pass
                elif (irrigated[(i) - (0)] == 0.0):
                    pass
                else:
                    raise RuntimeError('endrun')  # endrun (infra stub)
            else:
                if ((irrigated[(i) - (0)] == 1.0) and (((((((((((((((((((i == nc3irrig) or (i == ncornirrig)) or (i == nscerealirrig)) or (i == nwcerealirrig)) or (i == nsoybeanirrig)) or (i == ncassavairrig)) or (i == ncottonirrig)) or (i == nfoddergrassirrig)) or (i == noilpalmirrig)) or (i == nograinsirrig)) or (i == nrapeseedirrig)) or (i == nriceirrig)) or (i == nrtubersirrig)) or (i == nsugarcaneirrig)) or (i == nmiscanthusirrig)) or (i == nswitchgrassirrig)) or (i == npoplarirrig)) or (i == nwillowirrig)))):
                    pass
                elif (irrigated[(i) - (0)] == 0.0):
                    pass
                else:
                    raise RuntimeError('endrun')  # endrun (infra stub)
                if ((percrop[(i) - (0)] == 1.0) and (((i >= nsugarcane) and (i <= nppercropmax)))):
                    pass
                elif (percrop[(i) - (0)] == 0.0):
                    pass
                else:
                    raise RuntimeError('endrun')  # endrun (infra stub)
            if ((crop[(i) - (0)] == 1.0) and (((i >= nc3crop) and (i <= npcropmax)))):
                pass
            elif (crop[(i) - (0)] == 0.0):
                pass
            else:
                raise RuntimeError('endrun')  # endrun (infra stub)
            if ((((i != noveg)) and ((i < npcropmin))) and (abs((((pconv[(i) - (0)] + pprod10[(i) - (0)]) + pprod100[(i) - (0)]) - 1.0)) > F_1PEM7)):
                raise RuntimeError('endrun')  # endrun (infra stub)
            if ((pprodharv10[(i) - (0)] > 1.0) or (pprodharv10[(i) - (0)] < 0.0)):
                raise RuntimeError('endrun')  # endrun (infra stub)
    # B536 <- L1563-L1571
    if taper_defaults:
        for i in range(0, (npft - 1) + 1):
            if (woody[(i) - (0)] == F_2P):
                taper[(i) - (0)] = F_10P
            elif (woody[(i) - (0)] == 1.0):
                taper[(i) - (0)] = F_200P
    # B537 <- L1573-L1576
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
    return

def set_is_pft_known_to_model():
    """L1581-L1609 subroutine (machine-translated)."""
    global is_pft_known_to_model
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = SET_IS_PFT_KNOWN_TO_MODEL__SUBNAME
    m = 0
    merge_type = 0
    # B001 <- L1594-L1594
    is_pft_known_to_model[:] = False
    # B002 <- L1599-L1599
    is_pft_known_to_model[(0) - (0)] = True
    # B003 <- L1604-L1607
    for m in range(1, _elm_varpar.mxpft + 1):
        merge_type = mergetoelmpft[(m) - (0)]
        is_pft_known_to_model[(merge_type) - (0)] = True
    return

def set_num_cfts_known_to_model():
    """L1612-L1632 subroutine (machine-translated)."""
    global num_cfts_known_to_model
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = SET_NUM_CFTS_KNOWN_TO_MODEL__SUBNAME
    m = 0
    # B001 <- L1625-L1625
    num_cfts_known_to_model = 0
    # B002 <- L1626-L1630
    for m in range(_elm_varpar.cft_lb, _elm_varpar.cft_ub + 1):
        if is_pft_known_to_model[(m) - (0)]:
            num_cfts_known_to_model = (num_cfts_known_to_model + 1)
    return
