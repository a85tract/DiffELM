"""Machine-translated from dynHarvestMod.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call dynharvest_init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from dynharvestmod_constants import *  # noqa: F401,F403
from dynharvestmod_use_constants import *  # noqa: F401,F403
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import dynfilemod_numpy as _dynfilemod
import dyntimeinfomod_numpy as _dyn
import dynvartimeuninterpmod_numpy as _dynvartimeuninterpmod
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import vegetationdatatype_numpy as _veget
import vegetationpropertiestype_numpy as _veg
import vegetationtype_numpy as _vege

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'dynharvest_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'harvest_filename', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'dynharvest_interp_harvest_types': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'cnharvest': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'cnharvestpfttocolumn': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}}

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

def _make_dyn_file_type():
    """factory for type(dyn_file_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.time_info = None
    return o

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

def _make_year_position_type():
    """factory for type(year_position_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.flag = 0
    return o

def _make_time_info_type():
    """factory for type(time_info_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.nyears = 0
    o.years = None
    o.year_position = None
    o.time_index_lower = 0
    o.time_index_upper = 0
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

dynharvest_file = _make_dyn_file_type()  # module state (UNKNOWN(TYPE(DYN_FILE_TYPE))), set by init
harvest_vars = np.zeros((NUM_HARVEST_VARS,), dtype=np.float64)  # module array state
harvest_rates = None  # allocatable/assumed module array, set by init
do_cn_harvest = None  # module state (bool), set by init

def dynharvest_init(bounds, harvest_filename):
    """L91-L139 subroutine (machine-translated)."""
    global dynharvest_file, harvest_rates, harvest_vars
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = DYNHARVEST_INIT__SUBNAME
    varnum = 0
    harvest_shape = np.zeros((1,), dtype=np.int32)
    num_points = 0
    ier = 0
    # B001 <- L118-L118 AGENT_QUEUE: conflicting allocate lower bounds for harvest_rates
    raise NotImplementedError('conflicting allocate lower bounds for harvest_rates')  # B001
    # B002 <- L119-L119 AGENT_QUEUE: module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate
    raise NotImplementedError("module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate")  # B002
    # B003 <- L120-L122
    if (ier != 0):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B004 <- L125-L125
    dynharvest_file = _copy_derived(_dynfilemod.constructor(harvest_filename, _dyn.year_position_end_of_timestep))
    # B005 <- L128-L137
    if (_elm_varctl.use_cn or _elm_varctl.use_fates):
        num_points = _f_int((((bounds.endg - bounds.begg) + 1)))
        harvest_shape[0] = num_points
        for varnum in range(1, NUM_HARVEST_VARS + 1):
            harvest_vars[varnum - 1] = _dynvartimeuninterpmod.dyn_var_time_uninterp_type(dyn_file=dynharvest_file, varname=HARVEST_VARNAMES[varnum - 1], dim1name=GRLND, conversion_factor=1.0, do_check_sums_equal_1=False, data_shape=harvest_shape)
    return

def dynharvest_interp_harvest_types(bounds):
    """L142-L197 subroutine (machine-translated)."""
    global do_cn_harvest, harvest_rates
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = DYNHARVEST_INTERP_HARVEST_TYPES__SUBNAME
    varnum = 0
    this_data = None
    # B001 <- L173-L173 AGENT_QUEUE: type-bound call dynharvest_file % time_info%set_current_year_get_year with arguments
    raise NotImplementedError('type-bound call dynharvest_file % time_info%set_current_year_get_year with arguments')  # B001
    # B002 <- L174-L196 AGENT_QUEUE: module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate
    raise NotImplementedError("module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate")  # B002
    return

def cnharvest(num_soilc, filter_soilc, num_soilp, filter_soilp, cnstate_vars):
    """L201-L499 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    t = 0
    ti = 0
    topi = 0
    g = 0
    fp = 0
    am = 0.0
    m = 0.0
    days_per_year = 0.0
    varnum = 0
    # B001 <- L230-L498 AGENT_QUEUE: module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate
    raise NotImplementedError("module allocatable 'harvest_rates' is allocated with lower bounds that do not agree, or with one this subprogram cannot evaluate")  # B001
    return

def cnharvestpfttocolumn(num_soilc, filter_soilc, cnstate_vars):
    """L502-L857 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    pi = 0
    p = 0
    j = 0
    # B001 <- L520-L855
    ivt = _vege.veg_pp.itype
    wtcol = _vege.veg_pp.wtcol
    lf_flab = _veg.veg_vp.lf_flab
    lf_fcel = _veg.veg_vp.lf_fcel
    lf_flig = _veg.veg_vp.lf_flig
    fr_flab = _veg.veg_vp.fr_flab
    fr_fcel = _veg.veg_vp.fr_fcel
    fr_flig = _veg.veg_vp.fr_flig
    leaf_prof = cnstate_vars.leaf_prof_patch
    froot_prof = cnstate_vars.froot_prof_patch
    croot_prof = cnstate_vars.croot_prof_patch
    stem_prof = cnstate_vars.stem_prof_patch
    hrv_leafc_to_litter = _veget.veg_cf.hrv_leafc_to_litter
    hrv_frootc_to_litter = _veget.veg_cf.hrv_frootc_to_litter
    hrv_livestemc_to_litter = _veget.veg_cf.hrv_livestemc_to_litter
    phrv_deadstemc_to_prod10c = _veget.veg_cf.hrv_deadstemc_to_prod10c
    phrv_deadstemc_to_prod100c = _veget.veg_cf.hrv_deadstemc_to_prod100c
    hrv_livecrootc_to_litter = _veget.veg_cf.hrv_livecrootc_to_litter
    hrv_deadcrootc_to_litter = _veget.veg_cf.hrv_deadcrootc_to_litter
    hrv_leafc_storage_to_litter = _veget.veg_cf.hrv_leafc_storage_to_litter
    hrv_frootc_storage_to_litter = _veget.veg_cf.hrv_frootc_storage_to_litter
    hrv_livestemc_storage_to_litter = _veget.veg_cf.hrv_livestemc_storage_to_litter
    hrv_deadstemc_storage_to_litter = _veget.veg_cf.hrv_deadstemc_storage_to_litter
    hrv_livecrootc_storage_to_litter = _veget.veg_cf.hrv_livecrootc_storage_to_litter
    hrv_deadcrootc_storage_to_litter = _veget.veg_cf.hrv_deadcrootc_storage_to_litter
    hrv_gresp_storage_to_litter = _veget.veg_cf.hrv_gresp_storage_to_litter
    hrv_leafc_xfer_to_litter = _veget.veg_cf.hrv_leafc_xfer_to_litter
    hrv_frootc_xfer_to_litter = _veget.veg_cf.hrv_frootc_xfer_to_litter
    hrv_livestemc_xfer_to_litter = _veget.veg_cf.hrv_livestemc_xfer_to_litter
    hrv_deadstemc_xfer_to_litter = _veget.veg_cf.hrv_deadstemc_xfer_to_litter
    hrv_livecrootc_xfer_to_litter = _veget.veg_cf.hrv_livecrootc_xfer_to_litter
    hrv_deadcrootc_xfer_to_litter = _veget.veg_cf.hrv_deadcrootc_xfer_to_litter
    hrv_gresp_xfer_to_litter = _veget.veg_cf.hrv_gresp_xfer_to_litter
    hrv_cpool_to_litter = _veget.veg_cf.hrv_cpool_to_litter
    chrv_deadstemc_to_prod10c = _col.col_cf.hrv_deadstemc_to_prod10c
    chrv_deadstemc_to_prod100c = _col.col_cf.hrv_deadstemc_to_prod100c
    harvest_c_to_litr_met_c = _col.col_cf.harvest_c_to_litr_met_c
    harvest_c_to_litr_cel_c = _col.col_cf.harvest_c_to_litr_cel_c
    harvest_c_to_litr_lig_c = _col.col_cf.harvest_c_to_litr_lig_c
    harvest_c_to_cwdc = _col.col_cf.harvest_c_to_cwdc
    hrv_leafn_to_litter = _veget.veg_nf.hrv_leafn_to_litter
    hrv_frootn_to_litter = _veget.veg_nf.hrv_frootn_to_litter
    hrv_livestemn_to_litter = _veget.veg_nf.hrv_livestemn_to_litter
    phrv_deadstemn_to_prod10n = _veget.veg_nf.hrv_deadstemn_to_prod10n
    phrv_deadstemn_to_prod100n = _veget.veg_nf.hrv_deadstemn_to_prod100n
    hrv_livecrootn_to_litter = _veget.veg_nf.hrv_livecrootn_to_litter
    hrv_deadcrootn_to_litter = _veget.veg_nf.hrv_deadcrootn_to_litter
    hrv_retransn_to_litter = _veget.veg_nf.hrv_retransn_to_litter
    hrv_npool_to_litter = _veget.veg_nf.hrv_npool_to_litter
    hrv_leafn_storage_to_litter = _veget.veg_nf.hrv_leafn_storage_to_litter
    hrv_frootn_storage_to_litter = _veget.veg_nf.hrv_frootn_storage_to_litter
    hrv_livestemn_storage_to_litter = _veget.veg_nf.hrv_livestemn_storage_to_litter
    hrv_deadstemn_storage_to_litter = _veget.veg_nf.hrv_deadstemn_storage_to_litter
    hrv_livecrootn_storage_to_litter = _veget.veg_nf.hrv_livecrootn_storage_to_litter
    hrv_deadcrootn_storage_to_litter = _veget.veg_nf.hrv_deadcrootn_storage_to_litter
    hrv_leafn_xfer_to_litter = _veget.veg_nf.hrv_leafn_xfer_to_litter
    hrv_frootn_xfer_to_litter = _veget.veg_nf.hrv_frootn_xfer_to_litter
    hrv_livestemn_xfer_to_litter = _veget.veg_nf.hrv_livestemn_xfer_to_litter
    hrv_deadstemn_xfer_to_litter = _veget.veg_nf.hrv_deadstemn_xfer_to_litter
    hrv_livecrootn_xfer_to_litter = _veget.veg_nf.hrv_livecrootn_xfer_to_litter
    hrv_deadcrootn_xfer_to_litter = _veget.veg_nf.hrv_deadcrootn_xfer_to_litter
    chrv_deadstemn_to_prod10n = _col.col_nf.hrv_deadstemn_to_prod10n
    chrv_deadstemn_to_prod100n = _col.col_nf.hrv_deadstemn_to_prod100n
    harvest_n_to_litr_met_n = _col.col_nf.harvest_n_to_litr_met_n
    harvest_n_to_litr_cel_n = _col.col_nf.harvest_n_to_litr_cel_n
    harvest_n_to_litr_lig_n = _col.col_nf.harvest_n_to_litr_lig_n
    harvest_n_to_cwdn = _col.col_nf.harvest_n_to_cwdn
    hrv_leafp_to_litter = _veget.veg_pf.hrv_leafp_to_litter
    hrv_frootp_to_litter = _veget.veg_pf.hrv_frootp_to_litter
    hrv_livestemp_to_litter = _veget.veg_pf.hrv_livestemp_to_litter
    phrv_deadstemp_to_prod10p = _veget.veg_pf.hrv_deadstemp_to_prod10p
    phrv_deadstemp_to_prod100p = _veget.veg_pf.hrv_deadstemp_to_prod100p
    hrv_livecrootp_to_litter = _veget.veg_pf.hrv_livecrootp_to_litter
    hrv_deadcrootp_to_litter = _veget.veg_pf.hrv_deadcrootp_to_litter
    hrv_retransp_to_litter = _veget.veg_pf.hrv_retransp_to_litter
    hrv_ppool_to_litter = _veget.veg_pf.hrv_ppool_to_litter
    hrv_leafp_storage_to_litter = _veget.veg_pf.hrv_leafp_storage_to_litter
    hrv_frootp_storage_to_litter = _veget.veg_pf.hrv_frootp_storage_to_litter
    hrv_livestemp_storage_to_litter = _veget.veg_pf.hrv_livestemp_storage_to_litter
    hrv_deadstemp_storage_to_litter = _veget.veg_pf.hrv_deadstemp_storage_to_litter
    hrv_livecrootp_storage_to_litter = _veget.veg_pf.hrv_livecrootp_storage_to_litter
    hrv_deadcrootp_storage_to_litter = _veget.veg_pf.hrv_deadcrootp_storage_to_litter
    hrv_leafp_xfer_to_litter = _veget.veg_pf.hrv_leafp_xfer_to_litter
    hrv_frootp_xfer_to_litter = _veget.veg_pf.hrv_frootp_xfer_to_litter
    hrv_livestemp_xfer_to_litter = _veget.veg_pf.hrv_livestemp_xfer_to_litter
    hrv_deadstemp_xfer_to_litter = _veget.veg_pf.hrv_deadstemp_xfer_to_litter
    hrv_livecrootp_xfer_to_litter = _veget.veg_pf.hrv_livecrootp_xfer_to_litter
    hrv_deadcrootp_xfer_to_litter = _veget.veg_pf.hrv_deadcrootp_xfer_to_litter
    chrv_deadstemp_to_prod10p = _col.col_pf.hrv_deadstemp_to_prod10p
    chrv_deadstemp_to_prod100p = _col.col_pf.hrv_deadstemp_to_prod100p
    harvest_p_to_litr_met_p = _col.col_pf.harvest_p_to_litr_met_p
    harvest_p_to_litr_cel_p = _col.col_pf.harvest_p_to_litr_cel_p
    harvest_p_to_litr_lig_p = _col.col_pf.harvest_p_to_litr_lig_p
    harvest_p_to_cwdp = _col.col_pf.harvest_p_to_cwdp
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for pi in range(1, _elm_varpar.maxpatch_pft + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                if (pi <= _columntype.col_pp.npfts[c - 1]):
                    p = ((_columntype.col_pp.pfti[c - 1] + pi) - 1)
                    if _vege.veg_pp.active[p - 1]:
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + (((hrv_leafc_to_litter[p - 1] * lf_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_cel_c[c - 1, j - 1] = (harvest_c_to_litr_cel_c[c - 1, j - 1] + (((hrv_leafc_to_litter[p - 1] * lf_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_lig_c[c - 1, j - 1] = (harvest_c_to_litr_lig_c[c - 1, j - 1] + (((hrv_leafc_to_litter[p - 1] * lf_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + (((hrv_frootc_to_litter[p - 1] * fr_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_cel_c[c - 1, j - 1] = (harvest_c_to_litr_cel_c[c - 1, j - 1] + (((hrv_frootc_to_litter[p - 1] * fr_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_lig_c[c - 1, j - 1] = (harvest_c_to_litr_lig_c[c - 1, j - 1] + (((hrv_frootc_to_litter[p - 1] * fr_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_c_to_cwdc[c - 1, j - 1] = (harvest_c_to_cwdc[c - 1, j - 1] + ((hrv_livestemc_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_c_to_cwdc[c - 1, j - 1] = (harvest_c_to_cwdc[c - 1, j - 1] + ((hrv_livecrootc_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_cwdc[c - 1, j - 1] = (harvest_c_to_cwdc[c - 1, j - 1] + ((hrv_deadcrootc_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_leafc_storage_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_frootc_storage_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_livestemc_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_deadstemc_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_livecrootc_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_deadcrootc_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_gresp_storage_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_cpool_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_leafc_xfer_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_frootc_xfer_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_livestemc_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_deadstemc_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_livecrootc_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_deadcrootc_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_c_to_litr_met_c[c - 1, j - 1] = (harvest_c_to_litr_met_c[c - 1, j - 1] + ((hrv_gresp_xfer_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + (((hrv_leafn_to_litter[p - 1] * lf_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_cel_n[c - 1, j - 1] = (harvest_n_to_litr_cel_n[c - 1, j - 1] + (((hrv_leafn_to_litter[p - 1] * lf_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_lig_n[c - 1, j - 1] = (harvest_n_to_litr_lig_n[c - 1, j - 1] + (((hrv_leafn_to_litter[p - 1] * lf_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + (((hrv_frootn_to_litter[p - 1] * fr_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_cel_n[c - 1, j - 1] = (harvest_n_to_litr_cel_n[c - 1, j - 1] + (((hrv_frootn_to_litter[p - 1] * fr_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_lig_n[c - 1, j - 1] = (harvest_n_to_litr_lig_n[c - 1, j - 1] + (((hrv_frootn_to_litter[p - 1] * fr_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_n_to_cwdn[c - 1, j - 1] = (harvest_n_to_cwdn[c - 1, j - 1] + ((hrv_livestemn_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_n_to_cwdn[c - 1, j - 1] = (harvest_n_to_cwdn[c - 1, j - 1] + ((hrv_livecrootn_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_n_to_cwdn[c - 1, j - 1] = (harvest_n_to_cwdn[c - 1, j - 1] + ((hrv_deadcrootn_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_retransn_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_npool_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_leafn_storage_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_frootn_storage_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_livestemn_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_deadstemn_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_livecrootn_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_deadcrootn_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_leafn_xfer_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_frootn_xfer_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_livestemn_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_deadstemn_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_livecrootn_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_n_to_litr_met_n[c - 1, j - 1] = (harvest_n_to_litr_met_n[c - 1, j - 1] + ((hrv_deadcrootn_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + (((hrv_leafp_to_litter[p - 1] * lf_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_cel_p[c - 1, j - 1] = (harvest_p_to_litr_cel_p[c - 1, j - 1] + (((hrv_leafp_to_litter[p - 1] * lf_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_lig_p[c - 1, j - 1] = (harvest_p_to_litr_lig_p[c - 1, j - 1] + (((hrv_leafp_to_litter[p - 1] * lf_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + (((hrv_frootp_to_litter[p - 1] * fr_flab[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_cel_p[c - 1, j - 1] = (harvest_p_to_litr_cel_p[c - 1, j - 1] + (((hrv_frootp_to_litter[p - 1] * fr_fcel[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_lig_p[c - 1, j - 1] = (harvest_p_to_litr_lig_p[c - 1, j - 1] + (((hrv_frootp_to_litter[p - 1] * fr_flig[(ivt[p - 1]) - (0)]) * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_p_to_cwdp[c - 1, j - 1] = (harvest_p_to_cwdp[c - 1, j - 1] + ((hrv_livestemp_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_p_to_cwdp[c - 1, j - 1] = (harvest_p_to_cwdp[c - 1, j - 1] + ((hrv_livecrootp_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_cwdp[c - 1, j - 1] = (harvest_p_to_cwdp[c - 1, j - 1] + ((hrv_deadcrootp_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_retransp_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_ppool_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_leafp_storage_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_frootp_storage_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_livestemp_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_deadstemp_storage_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_livecrootp_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_deadcrootp_storage_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_leafp_xfer_to_litter[p - 1] * wtcol[p - 1]) * leaf_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_frootp_xfer_to_litter[p - 1] * wtcol[p - 1]) * froot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_livestemp_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_deadstemp_xfer_to_litter[p - 1] * wtcol[p - 1]) * stem_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_livecrootp_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
                        harvest_p_to_litr_met_p[c - 1, j - 1] = (harvest_p_to_litr_met_p[c - 1, j - 1] + ((hrv_deadcrootp_xfer_to_litter[p - 1] * wtcol[p - 1]) * croot_prof[p - 1, j - 1]))
    for pi in range(1, _elm_varpar.maxpatch_pft + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            if (pi <= _columntype.col_pp.npfts[c - 1]):
                p = ((_columntype.col_pp.pfti[c - 1] + pi) - 1)
                if _vege.veg_pp.active[p - 1]:
                    chrv_deadstemc_to_prod10c[c - 1] = (chrv_deadstemc_to_prod10c[c - 1] + (phrv_deadstemc_to_prod10c[p - 1] * wtcol[p - 1]))
                    chrv_deadstemc_to_prod100c[c - 1] = (chrv_deadstemc_to_prod100c[c - 1] + (phrv_deadstemc_to_prod100c[p - 1] * wtcol[p - 1]))
                    chrv_deadstemn_to_prod10n[c - 1] = (chrv_deadstemn_to_prod10n[c - 1] + (phrv_deadstemn_to_prod10n[p - 1] * wtcol[p - 1]))
                    chrv_deadstemn_to_prod100n[c - 1] = (chrv_deadstemn_to_prod100n[c - 1] + (phrv_deadstemn_to_prod100n[p - 1] * wtcol[p - 1]))
                    chrv_deadstemp_to_prod10p[c - 1] = (chrv_deadstemp_to_prod10p[c - 1] + (phrv_deadstemp_to_prod10p[p - 1] * wtcol[p - 1]))
                    chrv_deadstemp_to_prod100p[c - 1] = (chrv_deadstemp_to_prod100p[c - 1] + (phrv_deadstemp_to_prod100p[p - 1] * wtcol[p - 1]))
    return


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

import columndatatype_numpy as _columndatatype
import columntype_numpy as _columntype
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gridcelltype
import pftvarcon_numpy as _pftvarcon
import vegetationdatatype_numpy as _vegetationdatatype
import vegetationpropertiestype_numpy as _vegetationpropertiestype
import vegetationtype_numpy as _vegetationtype

def cnharvest_flat(num_soilc, filter_soilc, num_soilp, filter_soilp, np_, cnstate_vars__croot_prof_patch, cnstate_vars__froot_prof_patch, cnstate_vars__leaf_prof_patch, cnstate_vars__stem_prof_patch, col_cf__harvest_c_to_cwdc, col_cf__harvest_c_to_litr_cel_c, col_cf__harvest_c_to_litr_lig_c, col_cf__harvest_c_to_litr_met_c, col_cf__hrv_deadstemc_to_prod100c, col_cf__hrv_deadstemc_to_prod10c, col_nf__harvest_n_to_cwdn, col_nf__harvest_n_to_litr_cel_n, col_nf__harvest_n_to_litr_lig_n, col_nf__harvest_n_to_litr_met_n, col_nf__hrv_deadstemn_to_prod100n, col_nf__hrv_deadstemn_to_prod10n, col_pf__harvest_p_to_cwdp, col_pf__harvest_p_to_litr_cel_p, col_pf__harvest_p_to_litr_lig_p, col_pf__harvest_p_to_litr_met_p, col_pf__hrv_deadstemp_to_prod100p, col_pf__hrv_deadstemp_to_prod10p, col_pp__npfts, col_pp__pfti, grc_pp__topi, veg_cf__hrv_cpool_to_litter, veg_cf__hrv_deadcrootc_storage_to_litter, veg_cf__hrv_deadcrootc_to_litter, veg_cf__hrv_deadcrootc_xfer_to_litter, veg_cf__hrv_deadstemc_storage_to_litter, veg_cf__hrv_deadstemc_to_prod100c, veg_cf__hrv_deadstemc_to_prod10c, veg_cf__hrv_deadstemc_xfer_to_litter, veg_cf__hrv_frootc_storage_to_litter, veg_cf__hrv_frootc_to_litter, veg_cf__hrv_frootc_xfer_to_litter, veg_cf__hrv_gresp_storage_to_litter, veg_cf__hrv_gresp_xfer_to_litter, veg_cf__hrv_leafc_storage_to_litter, veg_cf__hrv_leafc_to_litter, veg_cf__hrv_leafc_xfer_to_litter, veg_cf__hrv_livecrootc_storage_to_litter, veg_cf__hrv_livecrootc_to_litter, veg_cf__hrv_livecrootc_xfer_to_litter, veg_cf__hrv_livestemc_storage_to_litter, veg_cf__hrv_livestemc_to_litter, veg_cf__hrv_livestemc_xfer_to_litter, veg_cf__hrv_xsmrpool_to_atm, veg_cs__cpool, veg_cs__deadcrootc, veg_cs__deadcrootc_storage, veg_cs__deadcrootc_xfer, veg_cs__deadstemc, veg_cs__deadstemc_storage, veg_cs__deadstemc_xfer, veg_cs__frootc, veg_cs__frootc_storage, veg_cs__frootc_xfer, veg_cs__gresp_storage, veg_cs__gresp_xfer, veg_cs__leafc, veg_cs__leafc_storage, veg_cs__leafc_xfer, veg_cs__livecrootc, veg_cs__livecrootc_storage, veg_cs__livecrootc_xfer, veg_cs__livestemc, veg_cs__livestemc_storage, veg_cs__livestemc_xfer, veg_cs__xsmrpool, veg_nf__hrv_deadcrootn_storage_to_litter, veg_nf__hrv_deadcrootn_to_litter, veg_nf__hrv_deadcrootn_xfer_to_litter, veg_nf__hrv_deadstemn_storage_to_litter, veg_nf__hrv_deadstemn_to_prod100n, veg_nf__hrv_deadstemn_to_prod10n, veg_nf__hrv_deadstemn_xfer_to_litter, veg_nf__hrv_frootn_storage_to_litter, veg_nf__hrv_frootn_to_litter, veg_nf__hrv_frootn_xfer_to_litter, veg_nf__hrv_leafn_storage_to_litter, veg_nf__hrv_leafn_to_litter, veg_nf__hrv_leafn_xfer_to_litter, veg_nf__hrv_livecrootn_storage_to_litter, veg_nf__hrv_livecrootn_to_litter, veg_nf__hrv_livecrootn_xfer_to_litter, veg_nf__hrv_livestemn_storage_to_litter, veg_nf__hrv_livestemn_to_litter, veg_nf__hrv_livestemn_xfer_to_litter, veg_nf__hrv_npool_to_litter, veg_nf__hrv_retransn_to_litter, veg_ns__deadcrootn, veg_ns__deadcrootn_storage, veg_ns__deadcrootn_xfer, veg_ns__deadstemn, veg_ns__deadstemn_storage, veg_ns__deadstemn_xfer, veg_ns__frootn, veg_ns__frootn_storage, veg_ns__frootn_xfer, veg_ns__leafn, veg_ns__leafn_storage, veg_ns__leafn_xfer, veg_ns__livecrootn, veg_ns__livecrootn_storage, veg_ns__livecrootn_xfer, veg_ns__livestemn, veg_ns__livestemn_storage, veg_ns__livestemn_xfer, veg_ns__npool, veg_ns__retransn, veg_pf__hrv_deadcrootp_storage_to_litter, veg_pf__hrv_deadcrootp_to_litter, veg_pf__hrv_deadcrootp_xfer_to_litter, veg_pf__hrv_deadstemp_storage_to_litter, veg_pf__hrv_deadstemp_to_prod100p, veg_pf__hrv_deadstemp_to_prod10p, veg_pf__hrv_deadstemp_xfer_to_litter, veg_pf__hrv_frootp_storage_to_litter, veg_pf__hrv_frootp_to_litter, veg_pf__hrv_frootp_xfer_to_litter, veg_pf__hrv_leafp_storage_to_litter, veg_pf__hrv_leafp_to_litter, veg_pf__hrv_leafp_xfer_to_litter, veg_pf__hrv_livecrootp_storage_to_litter, veg_pf__hrv_livecrootp_to_litter, veg_pf__hrv_livecrootp_xfer_to_litter, veg_pf__hrv_livestemp_storage_to_litter, veg_pf__hrv_livestemp_to_litter, veg_pf__hrv_livestemp_xfer_to_litter, veg_pf__hrv_ppool_to_litter, veg_pf__hrv_retransp_to_litter, veg_pp__active, veg_pp__gridcell, veg_pp__itype, veg_pp__topounit, veg_pp__wtcol, veg_ps__deadcrootp, veg_ps__deadcrootp_storage, veg_ps__deadcrootp_xfer, veg_ps__deadstemp, veg_ps__deadstemp_storage, veg_ps__deadstemp_xfer, veg_ps__frootp, veg_ps__frootp_storage, veg_ps__frootp_xfer, veg_ps__leafp, veg_ps__leafp_storage, veg_ps__leafp_xfer, veg_ps__livecrootp, veg_ps__livecrootp_storage, veg_ps__livecrootp_xfer, veg_ps__livestemp, veg_ps__livestemp_storage, veg_ps__livestemp_xfer, veg_ps__ppool, veg_ps__retransp, veg_vp__fr_fcel, veg_vp__fr_flab, veg_vp__fr_flig, veg_vp__lf_fcel, veg_vp__lf_flab, veg_vp__lf_flig, elm_varpar__maxpatch_pft, elm_varpar__mxpft, elm_varpar__nlevdecomp, elm_varpar__nlevdecomp_full, elm_varpar__numpft, pftvarcon__pprodharv10, pftvarcon__woody):
    cnstate_vars = _Record(croot_prof_patch=cnstate_vars__croot_prof_patch, froot_prof_patch=cnstate_vars__froot_prof_patch, leaf_prof_patch=cnstate_vars__leaf_prof_patch, stem_prof_patch=cnstate_vars__stem_prof_patch)
    if not hasattr(getattr(_columndatatype, 'col_cf', None), '__dict__'):
        _columndatatype.col_cf = _Record()
    _columndatatype.col_cf.harvest_c_to_cwdc = col_cf__harvest_c_to_cwdc
    _columndatatype.col_cf.harvest_c_to_litr_cel_c = col_cf__harvest_c_to_litr_cel_c
    _columndatatype.col_cf.harvest_c_to_litr_lig_c = col_cf__harvest_c_to_litr_lig_c
    _columndatatype.col_cf.harvest_c_to_litr_met_c = col_cf__harvest_c_to_litr_met_c
    _columndatatype.col_cf.hrv_deadstemc_to_prod100c = col_cf__hrv_deadstemc_to_prod100c
    _columndatatype.col_cf.hrv_deadstemc_to_prod10c = col_cf__hrv_deadstemc_to_prod10c
    if not hasattr(getattr(_columndatatype, 'col_nf', None), '__dict__'):
        _columndatatype.col_nf = _Record()
    _columndatatype.col_nf.harvest_n_to_cwdn = col_nf__harvest_n_to_cwdn
    _columndatatype.col_nf.harvest_n_to_litr_cel_n = col_nf__harvest_n_to_litr_cel_n
    _columndatatype.col_nf.harvest_n_to_litr_lig_n = col_nf__harvest_n_to_litr_lig_n
    _columndatatype.col_nf.harvest_n_to_litr_met_n = col_nf__harvest_n_to_litr_met_n
    _columndatatype.col_nf.hrv_deadstemn_to_prod100n = col_nf__hrv_deadstemn_to_prod100n
    _columndatatype.col_nf.hrv_deadstemn_to_prod10n = col_nf__hrv_deadstemn_to_prod10n
    if not hasattr(getattr(_columndatatype, 'col_pf', None), '__dict__'):
        _columndatatype.col_pf = _Record()
    _columndatatype.col_pf.harvest_p_to_cwdp = col_pf__harvest_p_to_cwdp
    _columndatatype.col_pf.harvest_p_to_litr_cel_p = col_pf__harvest_p_to_litr_cel_p
    _columndatatype.col_pf.harvest_p_to_litr_lig_p = col_pf__harvest_p_to_litr_lig_p
    _columndatatype.col_pf.harvest_p_to_litr_met_p = col_pf__harvest_p_to_litr_met_p
    _columndatatype.col_pf.hrv_deadstemp_to_prod100p = col_pf__hrv_deadstemp_to_prod100p
    _columndatatype.col_pf.hrv_deadstemp_to_prod10p = col_pf__hrv_deadstemp_to_prod10p
    if not hasattr(getattr(_columntype, 'col_pp', None), '__dict__'):
        _columntype.col_pp = _Record()
    _columntype.col_pp.npfts = col_pp__npfts
    _columntype.col_pp.pfti = col_pp__pfti
    if not hasattr(getattr(_gridcelltype, 'grc_pp', None), '__dict__'):
        _gridcelltype.grc_pp = _Record()
    _gridcelltype.grc_pp.topi = grc_pp__topi
    if not hasattr(getattr(_vegetationdatatype, 'veg_cf', None), '__dict__'):
        _vegetationdatatype.veg_cf = _Record()
    _vegetationdatatype.veg_cf.hrv_cpool_to_litter = veg_cf__hrv_cpool_to_litter
    _vegetationdatatype.veg_cf.hrv_deadcrootc_storage_to_litter = veg_cf__hrv_deadcrootc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_deadcrootc_to_litter = veg_cf__hrv_deadcrootc_to_litter
    _vegetationdatatype.veg_cf.hrv_deadcrootc_xfer_to_litter = veg_cf__hrv_deadcrootc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_deadstemc_storage_to_litter = veg_cf__hrv_deadstemc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_deadstemc_to_prod100c = veg_cf__hrv_deadstemc_to_prod100c
    _vegetationdatatype.veg_cf.hrv_deadstemc_to_prod10c = veg_cf__hrv_deadstemc_to_prod10c
    _vegetationdatatype.veg_cf.hrv_deadstemc_xfer_to_litter = veg_cf__hrv_deadstemc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_frootc_storage_to_litter = veg_cf__hrv_frootc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_frootc_to_litter = veg_cf__hrv_frootc_to_litter
    _vegetationdatatype.veg_cf.hrv_frootc_xfer_to_litter = veg_cf__hrv_frootc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_gresp_storage_to_litter = veg_cf__hrv_gresp_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_gresp_xfer_to_litter = veg_cf__hrv_gresp_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_leafc_storage_to_litter = veg_cf__hrv_leafc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_leafc_to_litter = veg_cf__hrv_leafc_to_litter
    _vegetationdatatype.veg_cf.hrv_leafc_xfer_to_litter = veg_cf__hrv_leafc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_livecrootc_storage_to_litter = veg_cf__hrv_livecrootc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_livecrootc_to_litter = veg_cf__hrv_livecrootc_to_litter
    _vegetationdatatype.veg_cf.hrv_livecrootc_xfer_to_litter = veg_cf__hrv_livecrootc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_livestemc_storage_to_litter = veg_cf__hrv_livestemc_storage_to_litter
    _vegetationdatatype.veg_cf.hrv_livestemc_to_litter = veg_cf__hrv_livestemc_to_litter
    _vegetationdatatype.veg_cf.hrv_livestemc_xfer_to_litter = veg_cf__hrv_livestemc_xfer_to_litter
    _vegetationdatatype.veg_cf.hrv_xsmrpool_to_atm = veg_cf__hrv_xsmrpool_to_atm
    if not hasattr(getattr(_vegetationdatatype, 'veg_cs', None), '__dict__'):
        _vegetationdatatype.veg_cs = _Record()
    _vegetationdatatype.veg_cs.cpool = veg_cs__cpool
    _vegetationdatatype.veg_cs.deadcrootc = veg_cs__deadcrootc
    _vegetationdatatype.veg_cs.deadcrootc_storage = veg_cs__deadcrootc_storage
    _vegetationdatatype.veg_cs.deadcrootc_xfer = veg_cs__deadcrootc_xfer
    _vegetationdatatype.veg_cs.deadstemc = veg_cs__deadstemc
    _vegetationdatatype.veg_cs.deadstemc_storage = veg_cs__deadstemc_storage
    _vegetationdatatype.veg_cs.deadstemc_xfer = veg_cs__deadstemc_xfer
    _vegetationdatatype.veg_cs.frootc = veg_cs__frootc
    _vegetationdatatype.veg_cs.frootc_storage = veg_cs__frootc_storage
    _vegetationdatatype.veg_cs.frootc_xfer = veg_cs__frootc_xfer
    _vegetationdatatype.veg_cs.gresp_storage = veg_cs__gresp_storage
    _vegetationdatatype.veg_cs.gresp_xfer = veg_cs__gresp_xfer
    _vegetationdatatype.veg_cs.leafc = veg_cs__leafc
    _vegetationdatatype.veg_cs.leafc_storage = veg_cs__leafc_storage
    _vegetationdatatype.veg_cs.leafc_xfer = veg_cs__leafc_xfer
    _vegetationdatatype.veg_cs.livecrootc = veg_cs__livecrootc
    _vegetationdatatype.veg_cs.livecrootc_storage = veg_cs__livecrootc_storage
    _vegetationdatatype.veg_cs.livecrootc_xfer = veg_cs__livecrootc_xfer
    _vegetationdatatype.veg_cs.livestemc = veg_cs__livestemc
    _vegetationdatatype.veg_cs.livestemc_storage = veg_cs__livestemc_storage
    _vegetationdatatype.veg_cs.livestemc_xfer = veg_cs__livestemc_xfer
    _vegetationdatatype.veg_cs.xsmrpool = veg_cs__xsmrpool
    if not hasattr(getattr(_vegetationdatatype, 'veg_nf', None), '__dict__'):
        _vegetationdatatype.veg_nf = _Record()
    _vegetationdatatype.veg_nf.hrv_deadcrootn_storage_to_litter = veg_nf__hrv_deadcrootn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_deadcrootn_to_litter = veg_nf__hrv_deadcrootn_to_litter
    _vegetationdatatype.veg_nf.hrv_deadcrootn_xfer_to_litter = veg_nf__hrv_deadcrootn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_deadstemn_storage_to_litter = veg_nf__hrv_deadstemn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_deadstemn_to_prod100n = veg_nf__hrv_deadstemn_to_prod100n
    _vegetationdatatype.veg_nf.hrv_deadstemn_to_prod10n = veg_nf__hrv_deadstemn_to_prod10n
    _vegetationdatatype.veg_nf.hrv_deadstemn_xfer_to_litter = veg_nf__hrv_deadstemn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_frootn_storage_to_litter = veg_nf__hrv_frootn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_frootn_to_litter = veg_nf__hrv_frootn_to_litter
    _vegetationdatatype.veg_nf.hrv_frootn_xfer_to_litter = veg_nf__hrv_frootn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_leafn_storage_to_litter = veg_nf__hrv_leafn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_leafn_to_litter = veg_nf__hrv_leafn_to_litter
    _vegetationdatatype.veg_nf.hrv_leafn_xfer_to_litter = veg_nf__hrv_leafn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_livecrootn_storage_to_litter = veg_nf__hrv_livecrootn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_livecrootn_to_litter = veg_nf__hrv_livecrootn_to_litter
    _vegetationdatatype.veg_nf.hrv_livecrootn_xfer_to_litter = veg_nf__hrv_livecrootn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_livestemn_storage_to_litter = veg_nf__hrv_livestemn_storage_to_litter
    _vegetationdatatype.veg_nf.hrv_livestemn_to_litter = veg_nf__hrv_livestemn_to_litter
    _vegetationdatatype.veg_nf.hrv_livestemn_xfer_to_litter = veg_nf__hrv_livestemn_xfer_to_litter
    _vegetationdatatype.veg_nf.hrv_npool_to_litter = veg_nf__hrv_npool_to_litter
    _vegetationdatatype.veg_nf.hrv_retransn_to_litter = veg_nf__hrv_retransn_to_litter
    if not hasattr(getattr(_vegetationdatatype, 'veg_ns', None), '__dict__'):
        _vegetationdatatype.veg_ns = _Record()
    _vegetationdatatype.veg_ns.deadcrootn = veg_ns__deadcrootn
    _vegetationdatatype.veg_ns.deadcrootn_storage = veg_ns__deadcrootn_storage
    _vegetationdatatype.veg_ns.deadcrootn_xfer = veg_ns__deadcrootn_xfer
    _vegetationdatatype.veg_ns.deadstemn = veg_ns__deadstemn
    _vegetationdatatype.veg_ns.deadstemn_storage = veg_ns__deadstemn_storage
    _vegetationdatatype.veg_ns.deadstemn_xfer = veg_ns__deadstemn_xfer
    _vegetationdatatype.veg_ns.frootn = veg_ns__frootn
    _vegetationdatatype.veg_ns.frootn_storage = veg_ns__frootn_storage
    _vegetationdatatype.veg_ns.frootn_xfer = veg_ns__frootn_xfer
    _vegetationdatatype.veg_ns.leafn = veg_ns__leafn
    _vegetationdatatype.veg_ns.leafn_storage = veg_ns__leafn_storage
    _vegetationdatatype.veg_ns.leafn_xfer = veg_ns__leafn_xfer
    _vegetationdatatype.veg_ns.livecrootn = veg_ns__livecrootn
    _vegetationdatatype.veg_ns.livecrootn_storage = veg_ns__livecrootn_storage
    _vegetationdatatype.veg_ns.livecrootn_xfer = veg_ns__livecrootn_xfer
    _vegetationdatatype.veg_ns.livestemn = veg_ns__livestemn
    _vegetationdatatype.veg_ns.livestemn_storage = veg_ns__livestemn_storage
    _vegetationdatatype.veg_ns.livestemn_xfer = veg_ns__livestemn_xfer
    _vegetationdatatype.veg_ns.npool = veg_ns__npool
    _vegetationdatatype.veg_ns.retransn = veg_ns__retransn
    if not hasattr(getattr(_vegetationdatatype, 'veg_pf', None), '__dict__'):
        _vegetationdatatype.veg_pf = _Record()
    _vegetationdatatype.veg_pf.hrv_deadcrootp_storage_to_litter = veg_pf__hrv_deadcrootp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_deadcrootp_to_litter = veg_pf__hrv_deadcrootp_to_litter
    _vegetationdatatype.veg_pf.hrv_deadcrootp_xfer_to_litter = veg_pf__hrv_deadcrootp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_deadstemp_storage_to_litter = veg_pf__hrv_deadstemp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_deadstemp_to_prod100p = veg_pf__hrv_deadstemp_to_prod100p
    _vegetationdatatype.veg_pf.hrv_deadstemp_to_prod10p = veg_pf__hrv_deadstemp_to_prod10p
    _vegetationdatatype.veg_pf.hrv_deadstemp_xfer_to_litter = veg_pf__hrv_deadstemp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_frootp_storage_to_litter = veg_pf__hrv_frootp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_frootp_to_litter = veg_pf__hrv_frootp_to_litter
    _vegetationdatatype.veg_pf.hrv_frootp_xfer_to_litter = veg_pf__hrv_frootp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_leafp_storage_to_litter = veg_pf__hrv_leafp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_leafp_to_litter = veg_pf__hrv_leafp_to_litter
    _vegetationdatatype.veg_pf.hrv_leafp_xfer_to_litter = veg_pf__hrv_leafp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_livecrootp_storage_to_litter = veg_pf__hrv_livecrootp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_livecrootp_to_litter = veg_pf__hrv_livecrootp_to_litter
    _vegetationdatatype.veg_pf.hrv_livecrootp_xfer_to_litter = veg_pf__hrv_livecrootp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_livestemp_storage_to_litter = veg_pf__hrv_livestemp_storage_to_litter
    _vegetationdatatype.veg_pf.hrv_livestemp_to_litter = veg_pf__hrv_livestemp_to_litter
    _vegetationdatatype.veg_pf.hrv_livestemp_xfer_to_litter = veg_pf__hrv_livestemp_xfer_to_litter
    _vegetationdatatype.veg_pf.hrv_ppool_to_litter = veg_pf__hrv_ppool_to_litter
    _vegetationdatatype.veg_pf.hrv_retransp_to_litter = veg_pf__hrv_retransp_to_litter
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.active = veg_pp__active
    _vegetationtype.veg_pp.gridcell = veg_pp__gridcell
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    _vegetationtype.veg_pp.wtcol = veg_pp__wtcol
    if not hasattr(getattr(_vegetationdatatype, 'veg_ps', None), '__dict__'):
        _vegetationdatatype.veg_ps = _Record()
    _vegetationdatatype.veg_ps.deadcrootp = veg_ps__deadcrootp
    _vegetationdatatype.veg_ps.deadcrootp_storage = veg_ps__deadcrootp_storage
    _vegetationdatatype.veg_ps.deadcrootp_xfer = veg_ps__deadcrootp_xfer
    _vegetationdatatype.veg_ps.deadstemp = veg_ps__deadstemp
    _vegetationdatatype.veg_ps.deadstemp_storage = veg_ps__deadstemp_storage
    _vegetationdatatype.veg_ps.deadstemp_xfer = veg_ps__deadstemp_xfer
    _vegetationdatatype.veg_ps.frootp = veg_ps__frootp
    _vegetationdatatype.veg_ps.frootp_storage = veg_ps__frootp_storage
    _vegetationdatatype.veg_ps.frootp_xfer = veg_ps__frootp_xfer
    _vegetationdatatype.veg_ps.leafp = veg_ps__leafp
    _vegetationdatatype.veg_ps.leafp_storage = veg_ps__leafp_storage
    _vegetationdatatype.veg_ps.leafp_xfer = veg_ps__leafp_xfer
    _vegetationdatatype.veg_ps.livecrootp = veg_ps__livecrootp
    _vegetationdatatype.veg_ps.livecrootp_storage = veg_ps__livecrootp_storage
    _vegetationdatatype.veg_ps.livecrootp_xfer = veg_ps__livecrootp_xfer
    _vegetationdatatype.veg_ps.livestemp = veg_ps__livestemp
    _vegetationdatatype.veg_ps.livestemp_storage = veg_ps__livestemp_storage
    _vegetationdatatype.veg_ps.livestemp_xfer = veg_ps__livestemp_xfer
    _vegetationdatatype.veg_ps.ppool = veg_ps__ppool
    _vegetationdatatype.veg_ps.retransp = veg_ps__retransp
    if not hasattr(getattr(_vegetationpropertiestype, 'veg_vp', None), '__dict__'):
        _vegetationpropertiestype.veg_vp = _Record()
    _vegetationpropertiestype.veg_vp.fr_fcel = veg_vp__fr_fcel
    _vegetationpropertiestype.veg_vp.fr_flab = veg_vp__fr_flab
    _vegetationpropertiestype.veg_vp.fr_flig = veg_vp__fr_flig
    _vegetationpropertiestype.veg_vp.lf_fcel = veg_vp__lf_fcel
    _vegetationpropertiestype.veg_vp.lf_flab = veg_vp__lf_flab
    _vegetationpropertiestype.veg_vp.lf_flig = veg_vp__lf_flig
    _elm_varpar.maxpatch_pft = elm_varpar__maxpatch_pft
    _elm_varpar.mxpft = elm_varpar__mxpft
    _elm_varpar.nlevdecomp = elm_varpar__nlevdecomp
    _elm_varpar.nlevdecomp_full = elm_varpar__nlevdecomp_full
    _elm_varpar.numpft = elm_varpar__numpft
    _pftvarcon.pprodharv10 = pftvarcon__pprodharv10
    _pftvarcon.woody = pftvarcon__woody
    _out = cnharvest(num_soilc=num_soilc, filter_soilc=filter_soilc, num_soilp=num_soilp, filter_soilp=filter_soilp, cnstate_vars=cnstate_vars)
    return col_cf__harvest_c_to_cwdc, col_cf__harvest_c_to_litr_cel_c, col_cf__harvest_c_to_litr_lig_c, col_cf__harvest_c_to_litr_met_c, col_cf__hrv_deadstemc_to_prod100c, col_cf__hrv_deadstemc_to_prod10c, col_nf__harvest_n_to_cwdn, col_nf__harvest_n_to_litr_cel_n, col_nf__harvest_n_to_litr_lig_n, col_nf__harvest_n_to_litr_met_n, col_nf__hrv_deadstemn_to_prod100n, col_nf__hrv_deadstemn_to_prod10n, col_pf__harvest_p_to_cwdp, col_pf__harvest_p_to_litr_cel_p, col_pf__harvest_p_to_litr_lig_p, col_pf__harvest_p_to_litr_met_p, col_pf__hrv_deadstemp_to_prod100p, col_pf__hrv_deadstemp_to_prod10p, veg_cf__hrv_cpool_to_litter, veg_cf__hrv_deadcrootc_storage_to_litter, veg_cf__hrv_deadcrootc_to_litter, veg_cf__hrv_deadcrootc_xfer_to_litter, veg_cf__hrv_deadstemc_storage_to_litter, veg_cf__hrv_deadstemc_to_prod100c, veg_cf__hrv_deadstemc_to_prod10c, veg_cf__hrv_deadstemc_xfer_to_litter, veg_cf__hrv_frootc_storage_to_litter, veg_cf__hrv_frootc_to_litter, veg_cf__hrv_frootc_xfer_to_litter, veg_cf__hrv_gresp_storage_to_litter, veg_cf__hrv_gresp_xfer_to_litter, veg_cf__hrv_leafc_storage_to_litter, veg_cf__hrv_leafc_to_litter, veg_cf__hrv_leafc_xfer_to_litter, veg_cf__hrv_livecrootc_storage_to_litter, veg_cf__hrv_livecrootc_to_litter, veg_cf__hrv_livecrootc_xfer_to_litter, veg_cf__hrv_livestemc_storage_to_litter, veg_cf__hrv_livestemc_to_litter, veg_cf__hrv_livestemc_xfer_to_litter, veg_cf__hrv_xsmrpool_to_atm, veg_nf__hrv_deadcrootn_storage_to_litter, veg_nf__hrv_deadcrootn_to_litter, veg_nf__hrv_deadcrootn_xfer_to_litter, veg_nf__hrv_deadstemn_storage_to_litter, veg_nf__hrv_deadstemn_to_prod100n, veg_nf__hrv_deadstemn_to_prod10n, veg_nf__hrv_deadstemn_xfer_to_litter, veg_nf__hrv_frootn_storage_to_litter, veg_nf__hrv_frootn_to_litter, veg_nf__hrv_frootn_xfer_to_litter, veg_nf__hrv_leafn_storage_to_litter, veg_nf__hrv_leafn_to_litter, veg_nf__hrv_leafn_xfer_to_litter, veg_nf__hrv_livecrootn_storage_to_litter, veg_nf__hrv_livecrootn_to_litter, veg_nf__hrv_livecrootn_xfer_to_litter, veg_nf__hrv_livestemn_storage_to_litter, veg_nf__hrv_livestemn_to_litter, veg_nf__hrv_livestemn_xfer_to_litter, veg_nf__hrv_npool_to_litter, veg_nf__hrv_retransn_to_litter, veg_pf__hrv_deadcrootp_storage_to_litter, veg_pf__hrv_deadcrootp_to_litter, veg_pf__hrv_deadcrootp_xfer_to_litter, veg_pf__hrv_deadstemp_storage_to_litter, veg_pf__hrv_deadstemp_to_prod100p, veg_pf__hrv_deadstemp_to_prod10p, veg_pf__hrv_deadstemp_xfer_to_litter, veg_pf__hrv_frootp_storage_to_litter, veg_pf__hrv_frootp_to_litter, veg_pf__hrv_frootp_xfer_to_litter, veg_pf__hrv_leafp_storage_to_litter, veg_pf__hrv_leafp_to_litter, veg_pf__hrv_leafp_xfer_to_litter, veg_pf__hrv_livecrootp_storage_to_litter, veg_pf__hrv_livecrootp_to_litter, veg_pf__hrv_livecrootp_xfer_to_litter, veg_pf__hrv_livestemp_storage_to_litter, veg_pf__hrv_livestemp_to_litter, veg_pf__hrv_livestemp_xfer_to_litter, veg_pf__hrv_ppool_to_litter, veg_pf__hrv_retransp_to_litter

_SIGNATURES.update({
    'cnharvest_flat': {'kind': 'subroutine', 'args': [{'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'cnstate_vars__croot_prof_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'cnstate_vars__froot_prof_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'cnstate_vars__leaf_prof_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'cnstate_vars__stem_prof_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__harvest_c_to_cwdc', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__harvest_c_to_litr_cel_c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__harvest_c_to_litr_lig_c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__harvest_c_to_litr_met_c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_cf__hrv_deadstemc_to_prod100c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_cf__hrv_deadstemc_to_prod10c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_nf__harvest_n_to_cwdn', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_nf__harvest_n_to_litr_cel_n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_nf__harvest_n_to_litr_lig_n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_nf__harvest_n_to_litr_met_n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_nf__hrv_deadstemn_to_prod100n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_nf__hrv_deadstemn_to_prod10n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pf__harvest_p_to_cwdp', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_pf__harvest_p_to_litr_cel_p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_pf__harvest_p_to_litr_lig_p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_pf__harvest_p_to_litr_met_p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevdecomp_full)'}]}, {'name': 'col_pf__hrv_deadstemp_to_prod100p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pf__hrv_deadstemp_to_prod10p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__npfts', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__pfti', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__topi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_cpool_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadcrootc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadcrootc_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadcrootc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadstemc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadstemc_to_prod100c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadstemc_to_prod10c', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_deadstemc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_frootc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_frootc_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_frootc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_gresp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_gresp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_leafc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_leafc_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_leafc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livecrootc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livecrootc_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livecrootc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livestemc_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livestemc_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_livestemc_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cf__hrv_xsmrpool_to_atm', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__cpool', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadcrootc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadcrootc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadcrootc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadstemc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadstemc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__deadstemc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__frootc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__frootc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__frootc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__gresp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__gresp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__leafc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__leafc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__leafc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livecrootc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livecrootc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livecrootc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livestemc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livestemc_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__livestemc_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_cs__xsmrpool', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadcrootn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadcrootn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadcrootn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadstemn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadstemn_to_prod100n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadstemn_to_prod10n', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_deadstemn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_frootn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_frootn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_frootn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_leafn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_leafn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_leafn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livecrootn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livecrootn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livecrootn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livestemn_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livestemn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_livestemn_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_npool_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_nf__hrv_retransn_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadcrootn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadcrootn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadcrootn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadstemn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadstemn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__deadstemn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__frootn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__frootn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__frootn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livecrootn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livecrootn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livecrootn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livestemn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livestemn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__livestemn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__npool', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__retransn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadcrootp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadcrootp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadcrootp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadstemp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadstemp_to_prod100p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadstemp_to_prod10p', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_deadstemp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_frootp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_frootp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_frootp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_leafp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_leafp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_leafp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livecrootp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livecrootp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livecrootp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livestemp_storage_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livestemp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_livestemp_xfer_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_ppool_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pf__hrv_retransp_to_litter', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__active', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__wtcol', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadcrootp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadcrootp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadcrootp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadstemp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadstemp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__deadstemp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__frootp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__frootp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__frootp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livecrootp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livecrootp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livecrootp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livestemp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livestemp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__livestemp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__ppool', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__retransp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_vp__fr_fcel', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fr_flab', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fr_flig', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lf_fcel', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lf_flab', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lf_flig', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'elm_varpar__maxpatch_pft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevdecomp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevdecomp_full', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__numpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__pprodharv10', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__woody', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}], 'result': None, 'result_dtype': None},
})
