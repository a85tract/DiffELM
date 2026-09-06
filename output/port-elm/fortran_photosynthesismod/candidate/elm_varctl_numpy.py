"""Machine-translated from elm_varctl.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call elm_varctl_set before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from elm_varctl_constants import *  # noqa: F401,F403

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'elm_varctl_set': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'caseid_in', 'dtype': 'str', 'intent': 'IN', 'optional': True}, {'name': 'ctitle_in', 'dtype': 'str', 'intent': 'IN', 'optional': True}, {'name': 'brnch_retain_casename_in', 'dtype': 'bool', 'intent': 'IN', 'optional': True}, {'name': 'single_column_in', 'dtype': 'bool', 'intent': 'IN', 'optional': True}, {'name': 'scm_multcols_in', 'dtype': 'bool', 'intent': 'IN', 'optional': True}, {'name': 'scmlat_in', 'dtype': 'float64', 'intent': 'IN', 'optional': True}, {'name': 'scmlon_in', 'dtype': 'float64', 'intent': 'IN', 'optional': True}, {'name': 'scm_nx_in', 'dtype': 'int32', 'intent': 'IN', 'optional': True}, {'name': 'scm_ny_in', 'dtype': 'int32', 'intent': 'IN', 'optional': True}, {'name': 'nsrest_in', 'dtype': 'int32', 'intent': 'IN', 'optional': True}, {'name': 'version_in', 'dtype': 'str', 'intent': 'IN', 'optional': True}, {'name': 'hostname_in', 'dtype': 'str', 'intent': 'IN', 'optional': True}, {'name': 'username_in', 'dtype': 'str', 'intent': 'IN', 'optional': True}], 'result': None, 'result_dtype': None}, 'cnallocate_carbon_only_set': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'carbon_only_in', 'dtype': 'bool', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'cnallocate_carbon_only': {'kind': 'function', 'public': True, 'args': [], 'result': 'cnallocate_carbon_only', 'result_dtype': 'bool'}, 'cnallocate_carbonnitrogen_only_set': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'carbonnitrogen_only_in', 'dtype': 'bool', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'cnallocate_carbonnitrogen_only': {'kind': 'function', 'public': True, 'args': [], 'result': 'cnallocate_carbonnitrogen_only', 'result_dtype': 'bool'}, 'cnallocate_carbonphosphorus_only_set': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'carbonphosphorus_only_in', 'dtype': 'bool', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'cnallocate_carbonphosphorus_only': {'kind': 'function', 'public': True, 'args': [], 'result': 'cnallocate_carbonphosphorus_only', 'result_dtype': 'bool'}, 'elm_varctl_set_iac_flag': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'iac_flag_in', 'dtype': 'bool', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'get_carbontag': {'kind': 'function', 'public': True, 'args': [{'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': 'ctag', 'result_dtype': 'str'}}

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

caseid = ' '  # module state (str), Fortran save-init
ctitle = ' '  # module state (str), Fortran save-init
nsrest = IUNDEF  # module state (int32), Fortran save-init
brnch_retain_casename = False  # module state (bool), Fortran save-init
noland = False  # module state (bool), Fortran save-init
hostname = ' '  # module state (str), Fortran save-init
username = ' '  # module state (str), Fortran save-init
source = 'E3SM Land Model'  # module state (str), Fortran save-init
version = ' '  # module state (str), Fortran save-init
conventions = 'CF-1.7'  # module state (str), Fortran save-init
iulog = 6  # module state (int32), Fortran save-init
outnc_large_files = True  # module state (bool), Fortran save-init
finidat = ' '  # module state (str), Fortran save-init
fsurdat = ' '  # module state (str), Fortran save-init
fatmgrid = ' '  # module state (str), Fortran save-init
fatmlndfrc = ' '  # module state (str), Fortran save-init
fatmtopo = ' '  # module state (str), Fortran save-init
flndtopo = ' '  # module state (str), Fortran save-init
paramfile = ' '  # module state (str), Fortran save-init
nrevsn = ' '  # module state (str), Fortran save-init
fsnowoptics = ' '  # module state (str), Fortran save-init
fsnowaging = ' '  # module state (str), Fortran save-init
fsoilordercon = ' '  # module state (str), Fortran save-init
use_voc = True  # module state (bool), Fortran save-init
bound_h2osoi = True  # module state (bool), Fortran save-init
finidat_interp_source = ' '  # module state (str), Fortran save-init
finidat_interp_dest = 'finidat_interp_dest.nc'  # module state (str), Fortran save-init
irrigate = False  # module state (bool), Fortran save-init
tw_irr = False  # module state (bool), Fortran save-init
extra_gw_irr = False  # module state (bool), Fortran save-init
firrig_data = False  # module state (bool), Fortran save-init
create_crop_landunit = False  # module state (bool), Fortran save-init
all_active = False  # module state (bool), Fortran save-init
iac_present = False  # module state (bool), Fortran save-init
co2_type = 'constant'  # module state (str), Fortran save-init
spinup_state = 0  # module state (int32), Fortran save-init
nyears_ad_carbon_only = 0  # module state (int32), Fortran save-init
spinup_mortality_factor = np.float64('1.')  # module state (float64), Fortran save-init
anoxia = True  # module state (bool), Fortran save-init
override_bgc_restart_mismatch_dump = False  # module state (bool), Fortran save-init
carbon_only = None  # module state (bool), set by init
carbonnitrogen_only = None  # module state (bool), set by init
carbonphosphorus_only = None  # module state (bool), set by init
subgridflag = 1  # module state (int32), Fortran save-init
wrtdia = False  # module state (bool), Fortran save-init
co2_ppmv = np.float64('355.')  # module state (float64), Fortran save-init
const_climate_hist = False  # module state (bool), Fortran save-init
use_c13 = False  # module state (bool), Fortran save-init
use_c14 = False  # module state (bool), Fortran save-init
use_fates = False  # module state (bool), Fortran save-init
fates_spitfire_mode = 0  # module state (int32), Fortran save-init
fates_lu_transition_logic = -9  # module state (int32), Fortran save-init
use_fates_managed_fire = False  # module state (bool), Fortran save-init
fates_harvest_mode = ''  # module state (str), Fortran save-init
fates_photosynth_acclimation = ''  # module state (str), Fortran save-init
fates_stomatal_model = ''  # module state (str), Fortran save-init
fates_stomatal_assimilation = ''  # module state (str), Fortran save-init
fates_leafresp_model = ''  # module state (str), Fortran save-init
fates_cstarvation_model = ''  # module state (str), Fortran save-init
fates_regeneration_model = ''  # module state (str), Fortran save-init
fates_hydro_solver = ''  # module state (str), Fortran save-init
fates_radiation_model = ''  # module state (str), Fortran save-init
fates_electron_transport_model = ''  # module state (str), Fortran save-init
use_fates_fixed_biogeog = False  # module state (bool), Fortran save-init
use_fates_planthydro = False  # module state (bool), Fortran save-init
use_fates_cohort_age_tracking = False  # module state (bool), Fortran save-init
use_fates_tree_damage = False  # module state (bool), Fortran save-init
use_fates_ed_st3 = False  # module state (bool), Fortran save-init
use_fates_ed_prescribed_phys = False  # module state (bool), Fortran save-init
use_fates_inventory_init = False  # module state (bool), Fortran save-init
use_fates_dbh_init = False  # module state (bool), Fortran save-init
use_fates_nocomp = False  # module state (bool), Fortran save-init
use_fates_sp = False  # module state (bool), Fortran save-init
use_fates_luh = False  # module state (bool), Fortran save-init
use_fates_lupft = False  # module state (bool), Fortran save-init
use_fates_potentialveg = False  # module state (bool), Fortran save-init
use_fates_daylength_factor = False  # module state (bool), Fortran save-init
fluh_timeseries = ''  # module state (str), Fortran save-init
flandusepftdat = ''  # module state (str), Fortran save-init
fates_inventory_ctrl_filename = ''  # module state (str), Fortran save-init
fates_parteh_mode = ''  # module state (str), Fortran save-init
fates_seeddisp_cadence = IUNDEF  # module state (int32), Fortran save-init
fates_history_dimlevel = np.array([np.float64('2'), np.float64('2')])  # module state (int32), Fortran save-init
use_betr = False  # module state (bool), Fortran save-init
use_lai_streams = False  # module state (bool), Fortran save-init
use_hydrstress = False  # module state (bool), Fortran save-init
use_dynroot = False  # module state (bool), Fortran save-init
create_glacier_mec_landunit = False  # module state (bool), Fortran save-init
glc_smb = True  # module state (bool), Fortran save-init
glc_do_dynglacier = False  # module state (bool), Fortran save-init
glcmec_downscale_rain_snow_convert = False  # module state (bool), Fortran save-init
glcmec_downscale_longwave = True  # module state (bool), Fortran save-init
glc_snow_persistence_max_days = 7300  # module state (int32), Fortran save-init
glc_grid = ' '  # module state (str), Fortran save-init
fglcmask = ' '  # module state (str), Fortran save-init
single_column = False  # module state (bool), Fortran save-init
scm_multcols = False  # module state (bool), Fortran save-init
scmlat = RUNDEF  # module state (float64), Fortran save-init
scmlon = RUNDEF  # module state (float64), Fortran save-init
scm_nx = -1  # module state (int32), Fortran save-init
scm_ny = -1  # module state (int32), Fortran save-init
inst_index = None  # module state (int32), set by init
inst_name = None  # module state (str), set by init
inst_suffix = None  # module state (str), set by init
nsegspc = 20  # module state (int32), Fortran save-init
rpntdir = '.'  # module state (str), Fortran save-init
rpntfil = 'rpointer.lnd'  # module state (str), Fortran save-init
hist_wrtch4diag = False  # module state (bool), Fortran save-init
fates_paramfile = ' '  # module state (str), Fortran save-init
use_nofire = False  # module state (bool), Fortran save-init
use_lch4 = False  # module state (bool), Fortran save-init
use_vertsoilc = False  # module state (bool), Fortran save-init
use_extralakelayers = False  # module state (bool), Fortran save-init
use_vichydro = False  # module state (bool), Fortran save-init
use_century_decomp = False  # module state (bool), Fortran save-init
use_cn = False  # module state (bool), Fortran save-init
use_cndv = False  # module state (bool), Fortran save-init
use_crop = False  # module state (bool), Fortran save-init
use_snicar_frc = False  # module state (bool), Fortran save-init
use_snicar_ad = True  # module state (bool), Fortran save-init
use_extrasnowlayers = False  # module state (bool), Fortran save-init
use_firn_percolation_and_compaction = False  # module state (bool), Fortran save-init
use_vancouver = False  # module state (bool), Fortran save-init
use_mexicocity = False  # module state (bool), Fortran save-init
use_noio = False  # module state (bool), Fortran save-init
use_var_soil_thick = False  # module state (bool), Fortran save-init
use_t_rho_dependent_snowthk = False  # module state (bool), Fortran save-init
use_atm_downscaling_to_topunit = False  # module state (bool), Fortran save-init
precip_downscaling_method = 'ERMM'  # module state (str), Fortran save-init
use_lake_wat_storage = False  # module state (bool), Fortran save-init
use_top_solar_rad = False  # module state (bool), Fortran save-init
use_finetop_rad = False  # module state (bool), Fortran save-init
use_fan = False  # module state (bool), Fortran save-init
fan_mode = 'none'  # module state (str), Fortran save-init
fan_nh3_to_atm = False  # module state (bool), Fortran save-init
fan_to_bgc_crop = False  # module state (bool), Fortran save-init
fan_to_bgc_veg = False  # module state (bool), Fortran save-init
use_polygonal_tundra = False  # module state (bool), Fortran save-init
use_arctic_init = False  # module state (bool), Fortran save-init
use_vsfm = False  # module state (bool), Fortran save-init
vsfm_use_dynamic_linesearch = False  # module state (bool), Fortran save-init
vsfm_include_seepage_bc = False  # module state (bool), Fortran save-init
vsfm_satfunc_type = 'smooth_brooks_corey_bz3'  # module state (str), Fortran save-init
vsfm_lateral_model_type = 'none'  # module state (str), Fortran save-init
use_petsc_thermal_model = False  # module state (bool), Fortran save-init
use_em_stub = False  # module state (bool), Fortran save-init
nlfilename_in = None  # module state (str), set by init
elmvarctl_isset = False  # module state (bool), Fortran save-init
nu_com = 'RD'  # module state (str), Fortran save-init
forest_fert_exp = False  # module state (bool), Fortran save-init
eca_pconst_rgspin = False  # module state (bool), Fortran save-init
nfix_ptase_plant = False  # module state (bool), Fortran save-init
startdate_add_temperature = '99991231'  # module state (str), Fortran save-init
startdate_add_co2 = '99991231'  # module state (str), Fortran save-init
add_co2 = np.float64('0e0')  # module state (float64), Fortran save-init
add_temperature = np.float64('0e0')  # module state (float64), Fortran save-init
lateral_connectivity = False  # module state (bool), Fortran save-init
domain_decomp_type = 'round_robin'  # module state (str), Fortran save-init
use_im2_hillslope_hydrology = False  # module state (bool), Fortran save-init
use_pheno_flux_limiter = False  # module state (bool), Fortran save-init
use_erosion = False  # module state (bool), Fortran save-init
ero_ccycle = False  # module state (bool), Fortran save-init
use_elm_interface = False  # module state (bool), Fortran save-init
use_elm_bgc = False  # module state (bool), Fortran save-init
use_pflotran = False  # module state (bool), Fortran save-init
pf_surfaceflow = False  # module state (bool), Fortran save-init
pf_cmode = False  # module state (bool), Fortran save-init
pf_hmode = False  # module state (bool), Fortran save-init
pf_tmode = False  # module state (bool), Fortran save-init
pf_frzmode = False  # module state (bool), Fortran save-init
initth_pf2clm = False  # module state (bool), Fortran save-init
pf_elmnstep0 = 0  # module state (int32), Fortran save-init
metdata_type = ' '  # module state (str), Fortran save-init
metdata_bypass = ' '  # module state (str), Fortran save-init
metdata_biases = ' '  # module state (str), Fortran save-init
co2_file = ' '  # module state (str), Fortran save-init
aero_file = ' '  # module state (str), Fortran save-init
do_budgets = False  # module state (bool), Fortran save-init
budget_inst = 0  # module state (int32), Fortran save-init
budget_daily = 0  # module state (int32), Fortran save-init
budget_month = 1  # module state (int32), Fortran save-init
budget_ann = 1  # module state (int32), Fortran save-init
budget_ltann = 1  # module state (int32), Fortran save-init
budget_ltend = 0  # module state (int32), Fortran save-init
use_lnd_rof_two_way = False  # module state (bool), Fortran save-init
lnd_rof_coupling_nstep = 0  # module state (int32), Fortran save-init
use_ocn_lnd_one_way = False  # module state (bool), Fortran save-init
snow_shape = 'hexagonal_plate'  # module state (str), Fortran save-init
snicar_atm_type = 'default'  # module state (str), Fortran save-init
use_dust_snow_internal_mixing = False  # module state (bool), Fortran save-init
mpi_sync_nstep_freq = 0  # module state (int32), Fortran save-init
use_modified_infil = False  # module state (bool), Fortran save-init

def elm_varctl_set(caseid_in=None, ctitle_in=None, brnch_retain_casename_in=None, single_column_in=None, scm_multcols_in=None, scmlat_in=None, scmlon_in=None, scm_nx_in=None, scm_ny_in=None, nsrest_in=None, version_in=None, hostname_in=None, username_in=None):
    """L604-L646 subroutine (machine-translated)."""
    global brnch_retain_casename, caseid, ctitle, hostname, nsrest, scm_multcols, scm_nx, scm_ny, scmlat, scmlon, single_column, username, version
    # B001 <- L628-L630
    if elmvarctl_isset:
        raise RuntimeError('endrun')  # shr_sys_abort (infra stub)
    # B002 <- L632-L632
    if (caseid_in is not None):
        caseid = caseid_in
    # B003 <- L633-L633
    if (ctitle_in is not None):
        ctitle = ctitle_in
    # B004 <- L634-L634
    if (single_column_in is not None):
        single_column = single_column_in
    # B005 <- L635-L635
    if (scm_multcols_in is not None):
        scm_multcols = scm_multcols_in
    # B006 <- L636-L636
    if (scmlat_in is not None):
        scmlat = scmlat_in
    # B007 <- L637-L637
    if (scmlon_in is not None):
        scmlon = scmlon_in
    # B008 <- L638-L638
    if (scm_nx_in is not None):
        scm_nx = scm_nx_in
    # B009 <- L639-L639
    if (scm_ny_in is not None):
        scm_ny = scm_ny_in
    # B010 <- L640-L640
    if (nsrest_in is not None):
        nsrest = nsrest_in
    # B011 <- L641-L641
    if (brnch_retain_casename_in is not None):
        brnch_retain_casename = brnch_retain_casename_in
    # B012 <- L642-L642
    if (version_in is not None):
        version = version_in
    # B013 <- L643-L643
    if (username_in is not None):
        username = username_in
    # B014 <- L644-L644
    if (hostname_in is not None):
        hostname = hostname_in
    return

def cnallocate_carbon_only_set(carbon_only_in):
    """L649-L652 subroutine (machine-translated)."""
    global carbon_only
    # B001 <- L651-L651
    carbon_only = carbon_only_in
    return

def cnallocate_carbon_only():
    """L655-L657 function (machine-translated)."""
    cnallocate_carbon_only = False
    # B001 <- L656-L656
    cnallocate_carbon_only = carbon_only
    return cnallocate_carbon_only

def cnallocate_carbonnitrogen_only_set(carbonnitrogen_only_in):
    """L660-L663 subroutine (machine-translated)."""
    global carbonnitrogen_only
    # B001 <- L662-L662
    carbonnitrogen_only = carbonnitrogen_only_in
    return

def cnallocate_carbonnitrogen_only():
    """L666-L668 function (machine-translated)."""
    cnallocate_carbonnitrogen_only = False
    # B001 <- L667-L667
    cnallocate_carbonnitrogen_only = carbonnitrogen_only
    return cnallocate_carbonnitrogen_only

def cnallocate_carbonphosphorus_only_set(carbonphosphorus_only_in):
    """L672-L675 subroutine (machine-translated)."""
    global carbonphosphorus_only
    # B001 <- L674-L674
    carbonphosphorus_only = carbonphosphorus_only_in
    return

def cnallocate_carbonphosphorus_only():
    """L678-L680 function (machine-translated)."""
    cnallocate_carbonphosphorus_only = False
    # B001 <- L679-L679
    cnallocate_carbonphosphorus_only = carbonphosphorus_only
    return cnallocate_carbonphosphorus_only

def elm_varctl_set_iac_flag(iac_flag_in):
    """L683-L686 subroutine (machine-translated)."""
    global iac_present
    # B001 <- L685-L685
    iac_present = iac_flag_in
    return

def get_carbontag(carbon_type):
    """L688-L702 function (machine-translated)."""
    ctag = ''
    # B001 <- L695-L701
    if (_fstr_eq(carbon_type, 'c12')):
        ctag = 'C'
    elif (_fstr_eq(carbon_type, 'c13')):
        ctag = 'C13'
    elif (_fstr_eq(carbon_type, 'c14')):
        ctag = 'C14'
    return ctag
