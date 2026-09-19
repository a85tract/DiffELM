"""Machine-translated from CanopyFluxesMod.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call canopyfluxes before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from canopyfluxesmod_constants import *  # noqa: F401,F403
from canopyfluxesmod_use_constants import *  # noqa: F401,F403
import canopystatetype_numpy as _can
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import elm_varsur_numpy as _elm_varsur
import frictionvelocitymod_numpy as _fric
import gridcelltype_numpy as _gri
import pftvarcon_numpy as _pftvarcon
import photosynthesismod_numpy as _pho
import photosynthesistype_numpy as _phot
import qsatmod_numpy as _qsatmod
import soilmoiststressmod_numpy as _soi
import surfaceresistancemod_numpy as _sur
import timeinfomod_numpy as _tim
import topounitdatatype_numpy as _top
import topounittype_numpy as _topo
import vegetationdatatype_numpy as _veget
import vegetationpropertiestype_numpy as _veg
import vegetationtype_numpy as _vege

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'canopyfluxes': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_nolakeurbanp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_nolakeurbanp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_vars', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'energyflux_vars', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'frictionvel_vars', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilstate_vars', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'solarabs_vars', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'surfalb_vars', 'dtype': 'UNKNOWN(TYPE(SURFALB_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'ch4_vars', 'dtype': 'UNKNOWN(TYPE(CH4_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}}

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

def _make_photo_params_type():
    """factory for type(photo_params_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.krmax = None
    o.kmax = None
    o.psi50 = None
    o.ck = None
    o.psi_soil_ref = None
    o.lmr_intercept_atkin = None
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

def _make_frictionvel_type():
    """factory for type(frictionvel_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.forc_hgt_u_patch = None
    o.forc_hgt_t_patch = None
    o.forc_hgt_q_patch = None
    o.u10_patch = None
    o.u10_elm_patch = None
    o.u10_with_gusts_elm_patch = None
    o.va_patch = None
    o.vds_patch = None
    o.fv_patch = None
    o.rb1_patch = None
    o.ram1_patch = None
    o.z0m_patch = None
    o.z0mv_patch = None
    o.z0hv_patch = None
    o.z0qv_patch = None
    o.z0mg_col = None
    o.z0hg_col = None
    o.z0qg_col = None
    o.num_iter_patch = None
    o.rah_above_patch = None
    o.rah_below_patch = None
    o.raw_above_patch = None
    o.raw_below_patch = None
    o.ustar_patch = None
    o.um_patch = None
    o.uaf_patch = None
    o.taf_patch = None
    o.qaf_patch = None
    o.obu_patch = None
    o.zeta_patch = None
    o.vpd_patch = None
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

def _make_solarabs_type():
    """factory for type(solarabs_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fsr_patch = None
    o.fsa_patch = None
    o.fsa_u_patch = None
    o.fsa_r_patch = None
    o.parsun_z_patch = None
    o.parsha_z_patch = None
    o.sabg_soil_patch = None
    o.sabg_snow_patch = None
    o.sabg_patch = None
    o.sabg_chk_patch = None
    o.sabg_lyr_patch = None
    o.sabg_pen_patch = None
    o.sub_surf_abs_sw_col = None
    o.sabv_patch = None
    o.sabs_roof_dir_lun = None
    o.sabs_roof_dif_lun = None
    o.sabs_sunwall_dir_lun = None
    o.sabs_sunwall_dif_lun = None
    o.sabs_shadewall_dir_lun = None
    o.sabs_shadewall_dif_lun = None
    o.sabs_improad_dir_lun = None
    o.sabs_improad_dif_lun = None
    o.sabs_perroad_dir_lun = None
    o.sabs_perroad_dif_lun = None
    o.fsds_nir_d_patch = None
    o.fsds_nir_i_patch = None
    o.fsds_nir_d_ln_patch = None
    o.fsr_nir_d_patch = None
    o.fsr_nir_i_patch = None
    o.fsr_nir_d_ln_patch = None
    o.fsr_vis_d_patch = None
    o.fsr_vis_i_patch = None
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

def _make_temperature_type():
    """factory for type(temperature_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_veg_patch = None
    o.t_h2osfc_col = None
    o.t_h2osfc_bef_col = None
    o.t_ssbef_col = None
    o.t_soisno_col = None
    o.t_soi10cm_col = None
    o.t_soi17cm_col = None
    o.t_lake_col = None
    o.t_grnd_col = None
    o.t_grnd_r_col = None
    o.t_grnd_u_col = None
    o.t_building_lun = None
    o.snot_top_col = None
    o.dtdz_top_col = None
    o.thv_col = None
    o.thm_patch = None
    o.t_a10_patch = None
    o.t_a10min_patch = None
    o.t_a5min_patch = None
    o.taf_lun = None
    o.t_ref2m_patch = None
    o.t_ref2m_r_patch = None
    o.t_ref2m_u_patch = None
    o.t_ref2m_min_patch = None
    o.t_ref2m_min_r_patch = None
    o.t_ref2m_min_u_patch = None
    o.t_ref2m_max_patch = None
    o.t_ref2m_max_r_patch = None
    o.t_ref2m_max_u_patch = None
    o.t_ref2m_min_inst_patch = None
    o.t_ref2m_min_inst_r_patch = None
    o.t_ref2m_min_inst_u_patch = None
    o.t_ref2m_max_inst_patch = None
    o.t_ref2m_max_inst_r_patch = None
    o.t_ref2m_max_inst_u_patch = None
    o.t_veg24_patch = None
    o.t_veg240_patch = None
    o.gdd0_patch = None
    o.gdd8_patch = None
    o.gdd10_patch = None
    o.gdd020_patch = None
    o.gdd820_patch = None
    o.gdd1020_patch = None
    o.hc_soi_col = None
    o.hc_soisno_col = None
    o.heat1_grc = None
    o.heat2_grc = None
    o.liquid_water_temp1_grc = None
    o.liquid_water_temp2_grc = None
    o.imelt_col = None
    o.emv_patch = None
    o.emg_col = None
    o.xmf_col = None
    o.xmf_h2osfc_col = None
    o.fact_col = None
    o.c_h2osfc_col = None
    o.t_soil_col_1d = None
    o.t_nearsurf_col = None
    return o

def _make_topounit_physical_properties():
    """factory for type(topounit_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.topo_grc_ind = None
    o.wtgcell = None
    o.downhill_ti = None
    o.uphill_wt = None
    o.lndi = None
    o.lndf = None
    o.nlandunits = None
    o.coli = None
    o.colf = None
    o.ncolumns = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.landunit_indices = None
    o.active = None
    o.area = None
    o.lat = None
    o.lon = None
    o.elevation = None
    o.slope = None
    o.aspect = None
    o.emissivity = None
    o.surfalb_dir = None
    o.surfalb_dif = None
    return o

def _make_soil_water_retention_curve_type():
    """factory for type(soil_water_retention_curve_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    return o


def canopyfluxes(bounds, num_nolakeurbanp, filter_nolakeurbanp, atm2lnd_vars, canopystate_vars, cnstate_vars, energyflux_vars, frictionvel_vars, soilstate_vars, solarabs_vars, surfalb_vars, ch4_vars, photosyns_vars):
    """L65-L1355 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    btran0 = np.float64('0.0')
    zii = np.float64('1000.0')
    beta = np.float64('1.0')
    delmax = np.float64('1.0')
    dlemin = np.float64('0.1')
    dtmin = np.float64('0.01')
    dtaumin = np.float64('0.01')
    itmax = 41
    itmin = 3
    irrig_min_lai = np.float64('0.0')
    irrig_btran_thresh = np.float64('0.999999')
    irrig_start_time = _f_int_div(ISECSPDAY, 4)
    irrig_length = _f_int_div(ISECSPDAY, 6)
    irrig_factor = np.float64('0.7')
    lai_dl = np.float64('0.5')
    z_dl = np.float64('0.05')
    ria = np.float64('0.5')
    above_canopy = 1
    below_canopy = 2
    vpd_min = np.float64('50.')
    dtime = 0.0
    time = 0
    bsun = None
    bsha = None
    zldis = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wc = 0.0
    ugust_total = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dth = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dthv = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dqh = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    ur = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    temp1 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    temp12m = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    temp2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    temp22m = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    tstar = 0.0
    qstar = 0.0
    thvstar = 0.0
    taf = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    qaf = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    rpp = 0.0
    rppdry = 0.0
    cf = 0.0
    cf_bare = 0.0
    rb = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    rah = np.zeros(((bounds.endp) - (bounds.begp) + 1, 2,), dtype=np.float64)
    raw = np.zeros(((bounds.endp) - (bounds.begp) + 1, 2,), dtype=np.float64)
    wta = 0.0
    wtg = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtl = 0.0
    wta0 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtl0 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtg0 = 0.0
    wtal = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtga = 0.0
    wtaq = 0.0
    wtlq = 0.0
    wtgq = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtaq0 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtlq0 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtgq0 = 0.0
    wtalq = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtgaq = 0.0
    el = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    deldt = 0.0
    qsatl = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    qsatldt = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    e_ref2m = 0.0
    de2mdt = 0.0
    qsat_ref2m = 0.0
    dqsat2mdt = 0.0
    air = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    bir = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    cir = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dc1 = 0.0
    dc2 = 0.0
    delt = 0.0
    delq = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    del_ = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    del2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dele = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    dels = 0.0
    det = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    efeb = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    efeold = 0.0
    efpot = 0.0
    efe = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    efsh = 0.0
    obuold = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    tlbef = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    ecidif = 0.0
    err = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    erre = 0.0
    co2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    c13o2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    o2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    svpts = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    eah = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    s_node = 0.0
    smp_node = 0.0
    smp_node_lf = 0.0
    vol_liq = 0.0
    itlef = 0
    iter_final = 0
    nmozsgn = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.int32)
    w = 0.0
    csoilcn = 0.0
    fm = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wtshi = 0.0
    wtsqi = 0.0
    j = 0
    p = 0
    c = 0
    l = 0
    t = 0
    tpu_ind = 0
    g = 0
    fp = 0
    fn_noveg = 0
    filterp_noveg = np.zeros((bounds.endp - bounds.begp + 1,), dtype=np.int32)
    fn = 0
    filterp = np.zeros((bounds.endp - bounds.begp + 1,), dtype=np.int32)
    fnorig = 0
    fporig = np.zeros((bounds.endp - bounds.begp + 1,), dtype=np.int32)
    fnold = 0
    f = 0
    found = False
    index = 0
    egvf = 0.0
    lt = 0.0
    ri = 0.0
    csoilb = 0.0
    ricsoilc = 0.0
    snow_depth_c = 0.0
    rdl = 0.0
    elai_dl = 0.0
    fsno_dl = 0.0
    dayl_factor = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    rootsum = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    delt_snow = 0.0
    delt_soil = 0.0
    delt_h2osfc = 0.0
    lw_grnd = 0.0
    delq_snow = 0.0
    delq_soil = 0.0
    delq_h2osfc = 0.0
    local_time = 0
    seconds_since_irrig_start_time = 0
    irrig_nsteps_per_day = 0
    check_for_irrig = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.bool_)
    frozen_soil = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.bool_)
    vol_liq_so = 0.0
    h2osoi_liq_so = 0.0
    h2osoi_liq_sat = 0.0
    deficit = 0.0
    dt_veg = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    jtop = np.zeros(((bounds.endc) - (bounds.begc) + 1,), dtype=np.int32)
    filterc_tmp = np.zeros((bounds.endp - bounds.begp + 1,), dtype=np.int32)
    ft = 0
    temprootr = 0.0
    dt_veg_temp = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    iv = 0
    wind_speed0 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    wind_speed_adj = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    tau = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    tau_diff = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    prev_tau = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    prev_tau_diff = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    slope_rad = 0.0
    deg2rad = 0.0
    # B001 <- L330-L1352
    snl = _columntype.col_pp.snl
    dayl = _gri.grc_pp.dayl
    max_dayl = _gri.grc_pp.max_dayl
    slope_deg = _gri.grc_pp.slope_deg
    forc_lwrad = _top.top_af.lwrad
    forc_q = _top.top_as.qbot
    forc_pbot = _top.top_as.pbot
    forc_th = _top.top_as.thbot
    forc_rho = _top.top_as.rhobot
    forc_t = _top.top_as.tbot
    forc_u = _top.top_as.ubot
    forc_v = _top.top_as.vbot
    wsresp = _top.top_as.wsresp
    tau_est = _top.top_as.tau_est
    ugust = _top.top_as.ugust
    forc_pco2 = _top.top_as.pco2bot
    forc_pc13o2 = _top.top_as.pc13o2bot
    forc_po2 = _top.top_as.po2bot
    dleaf = _veg.veg_vp.dleaf
    smpso = _veg.veg_vp.smpso
    smpsc = _veg.veg_vp.smpsc
    htvp = _col.col_ef.htvp
    sabv = solarabs_vars.sabv_patch
    lbl_rsc_h2o = canopystate_vars.lbl_rsc_h2o_patch
    frac_veg_nosno = canopystate_vars.frac_veg_nosno_patch
    elai = canopystate_vars.elai_patch
    esai = canopystate_vars.esai_patch
    laisun = canopystate_vars.laisun_patch
    laisha = canopystate_vars.laisha_patch
    displa = canopystate_vars.displa_patch
    htop = canopystate_vars.htop_patch
    altmax_lastyear_indx = canopystate_vars.altmax_lastyear_indx_col
    altmax_indx = canopystate_vars.altmax_indx_col
    dleaf_patch = canopystate_vars.dleaf_patch
    watsat = soilstate_vars.watsat_col
    watdry = soilstate_vars.watdry_col
    watopt = soilstate_vars.watopt_col
    eff_porosity = soilstate_vars.eff_porosity_col
    sucsat = soilstate_vars.sucsat_col
    bsw = soilstate_vars.bsw_col
    rootfr = soilstate_vars.rootfr_patch
    soilbeta = soilstate_vars.soilbeta_col
    rootr = soilstate_vars.rootr_patch
    forc_hgt_u_patch = frictionvel_vars.forc_hgt_u_patch
    z0mg = frictionvel_vars.z0mg_col
    ram1 = frictionvel_vars.ram1_patch
    z0mv = frictionvel_vars.z0mv_patch
    z0hv = frictionvel_vars.z0hv_patch
    z0qv = frictionvel_vars.z0qv_patch
    rb1 = frictionvel_vars.rb1_patch
    num_iter = frictionvel_vars.num_iter_patch
    t_h2osfc = _col.col_es.t_h2osfc
    t_soisno = _col.col_es.t_soisno
    t_grnd = _col.col_es.t_grnd
    thv = _col.col_es.thv
    thm = _veget.veg_es.thm
    emv = _veget.veg_es.emv
    emg = _col.col_es.emg
    t_veg = _veget.veg_es.t_veg
    t_ref2m = _veget.veg_es.t_ref2m
    t_ref2m_r = _veget.veg_es.t_ref2m_r
    frac_h2osfc = _col.col_ws.frac_h2osfc
    fwet = _veget.veg_ws.fwet
    fdry = _veget.veg_ws.fdry
    frac_sno = _col.col_ws.frac_sno_eff
    snow_depth = _col.col_ws.snow_depth
    qg_snow = _col.col_ws.qg_snow
    qg_soil = _col.col_ws.qg_soil
    qg_h2osfc = _col.col_ws.qg_h2osfc
    qg = _col.col_ws.qg
    dqgdt = _col.col_ws.dqgdt
    h2osoi_ice = _col.col_ws.h2osoi_ice
    h2osoi_vol = _col.col_ws.h2osoi_vol
    h2osoi_liq = _col.col_ws.h2osoi_liq
    h2osoi_liqvol = _col.col_ws.h2osoi_liqvol
    h2ocan = _veget.veg_ws.h2ocan
    q_ref2m = _veget.veg_ws.q_ref2m
    rh_ref2m_r = _veget.veg_ws.rh_ref2m_r
    rh_ref2m = _veget.veg_ws.rh_ref2m
    rhaf = _veget.veg_ws.rh_af
    n_irrig_steps_left = _veget.veg_wf.n_irrig_steps_left
    irrig_rate = _veget.veg_wf.irrig_rate
    qflx_tran_veg = _veget.veg_wf.qflx_tran_veg
    qflx_evap_veg = _veget.veg_wf.qflx_evap_veg
    qflx_evap_soi = _veget.veg_wf.qflx_evap_soi
    qflx_ev_snow = _veget.veg_wf.qflx_ev_snow
    qflx_ev_soil = _veget.veg_wf.qflx_ev_soil
    qflx_ev_h2osfc = _veget.veg_wf.qflx_ev_h2osfc
    rssun = photosyns_vars.rssun_patch
    rssha = photosyns_vars.rssha_patch
    grnd_ch4_cond = ch4_vars.grnd_ch4_cond_patch
    btran2 = energyflux_vars.btran2_patch
    btran = energyflux_vars.btran_patch
    rresis = energyflux_vars.rresis_patch
    taux = _veget.veg_ef.taux
    tauy = _veget.veg_ef.tauy
    canopy_cond = energyflux_vars.canopy_cond_patch
    cgrnds = _veget.veg_ef.cgrnds
    cgrndl = _veget.veg_ef.cgrndl
    dlrad = _veget.veg_ef.dlrad
    ulrad = _veget.veg_ef.ulrad
    cgrnd = _veget.veg_ef.cgrnd
    eflx_sh_snow = _veget.veg_ef.eflx_sh_snow
    eflx_sh_h2osfc = _veget.veg_ef.eflx_sh_h2osfc
    eflx_sh_soil = _veget.veg_ef.eflx_sh_soil
    eflx_sh_veg = _veget.veg_ef.eflx_sh_veg
    eflx_sh_grnd = _veget.veg_ef.eflx_sh_grnd
    rah_above = frictionvel_vars.rah_above_patch
    rah_below = frictionvel_vars.rah_above_patch
    raw_above = frictionvel_vars.raw_below_patch
    raw_below = frictionvel_vars.raw_below_patch
    ustar = frictionvel_vars.ustar_patch
    um = frictionvel_vars.um_patch
    uaf = frictionvel_vars.uaf_patch
    taf = frictionvel_vars.taf_patch
    qaf = frictionvel_vars.qaf_patch
    obu = frictionvel_vars.obu_patch
    zeta = frictionvel_vars.zeta_patch
    vpd = frictionvel_vars.vpd_patch
    begp = bounds.begp
    endp = bounds.endp
    if _elm_varctl.use_hydrstress:
        bsun = energyflux_vars.bsun_patch  # ptr alias (view)
        bsha = energyflux_vars.bsha_patch  # ptr alias (view)
    dtime = _tim.dtime_mod
    time = _tim.secs_curr
    irrig_nsteps_per_day = _f_int(((((irrig_length + ((dtime - 1)))) / dtime)))
    for fp in range(1, num_nolakeurbanp + 1):
        p = filter_nolakeurbanp[fp - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        if (frac_veg_nosno[p - 1] == 0):
            btran[p - 1] = 0.0
            t_veg[p - 1] = forc_t[t - 1]
            cf_bare = ((forc_pbot[t - 1] / (((SHR_CONST_RGAS * F_0P001) * thm[p - 1]))) * F_1PE06)
            rssun[p - 1] = ((1.0 / F_1PE15) * cf_bare)
            rssha[p - 1] = ((1.0 / F_1PE15) * cf_bare)
            lbl_rsc_h2o[p - 1] = 0.0
            for j in range(1, _elm_varpar.nlevgrnd + 1):
                rootr[p - 1, j - 1] = 0.0
                rresis[p - 1, j - 1] = 0.0
    photosyns_vars = _phot.photosyns_vars_timestepinit(photosyns_vars, bounds)
    fn = 0
    for fp in range(1, num_nolakeurbanp + 1):
        p = filter_nolakeurbanp[fp - 1]
        if (frac_veg_nosno[p - 1] != 0):
            fn = (fn + 1)
            filterp[fn - 1] = p
    if _elm_varctl.use_fates:
        raise RuntimeError('FATES path reached: use_fates is .false. on every recorded case')  # alm_fates%prep_canopyfluxes (infra stub)
    deg2rad = (SHR_CONST_PI / F_180P)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        del_[(p) - (bounds.begp)] = 0.0
        efeb[(p) - (bounds.begp)] = 0.0
        wtlq0[(p) - (bounds.begp)] = 0.0
        wtalq[(p) - (bounds.begp)] = 0.0
        wtgq[(p) - (bounds.begp)] = 0.0
        wtaq0[(p) - (bounds.begp)] = 0.0
        obuold[(p) - (bounds.begp)] = 0.0
        btran[p - 1] = btran0
        btran2[p - 1] = btran0
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        dayl_factor[(p) - (bounds.begp)] = _f_min(1.0, _f_max(F_0P01, (((dayl[g - 1] * dayl[g - 1])) / ((max_dayl[g - 1] * max_dayl[g - 1])))))
    rb1[begp - 1:endp] = 0.0
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        filterc_tmp[f - 1] = _vege.veg_pp.column[p - 1]
    eff_porosity[bounds.begc - 1:bounds.endc, 0:_elm_varpar.nlevgrnd] = _soi.calc_effective_soilporosity(bounds, _elm_varpar.nlevgrnd, fn, filterc_tmp[0:fn], watsat[bounds.begc - 1:bounds.endc, 0:_elm_varpar.nlevgrnd], h2osoi_ice[bounds.begc - 1:bounds.endc, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevgrnd) - (- _elm_varpar.nlevsno + 1) + 1], _elm_varcon.denice, eff_porosity[bounds.begc - 1:bounds.endc, 0:_elm_varpar.nlevgrnd])
    jtop[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1] = 1
    h2osoi_liqvol[bounds.begc - 1:bounds.endc, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevgrnd) - (- _elm_varpar.nlevsno + 1) + 1] = _soi.calc_volumetric_h2oliq(bounds, jtop[(bounds.begc) - (bounds.begc):(bounds.endc) - (bounds.begc) + 1], 1, _elm_varpar.nlevgrnd, fn, filterc_tmp[0:fn], eff_porosity[bounds.begc - 1:bounds.endc, 0:_elm_varpar.nlevgrnd], h2osoi_liq[bounds.begc - 1:bounds.endc, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevgrnd) - (- _elm_varpar.nlevsno + 1) + 1], _elm_varcon.denh2o, h2osoi_liqvol[bounds.begc - 1:bounds.endc, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevgrnd) - (- _elm_varpar.nlevsno + 1) + 1])
    _soi.set_perchroot_opt(_can.perchroot, _can.perchroot_alt)
    if _elm_varctl.use_fates:
        raise RuntimeError('FATES path reached: use_fates is .false. on every recorded case')  # alm_fates%wrap_btran (infra stub)
    else:
        energyflux_vars, soilstate_vars = _soi.calc_root_moist_stress(bounds, _elm_varpar.nlevgrnd, fn, filterp, canopystate_vars, energyflux_vars, soilstate_vars)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        if ((((not _vege.veg_pp.is_fates[p - 1]) and (_pftvarcon.irrigated[(_vege.veg_pp.itype[p - 1]) - (0)] == 1.0)) and (elai[p - 1] > irrig_min_lai)) and (btran[p - 1] < irrig_btran_thresh)):
            local_time = _f_modulo((time + _f_nint((_gri.grc_pp.londeg[g - 1] / DEGPSEC))), ISECSPDAY)
            seconds_since_irrig_start_time = _f_modulo((local_time - irrig_start_time), ISECSPDAY)
            if (seconds_since_irrig_start_time < dtime):
                check_for_irrig[(p) - (bounds.begp)] = True
                n_irrig_steps_left[p - 1] = irrig_nsteps_per_day
                irrig_rate[p - 1] = 0.0
            else:
                check_for_irrig[(p) - (bounds.begp)] = False
        else:
            check_for_irrig[(p) - (bounds.begp)] = False
    frozen_soil[(bounds.begp) - (bounds.begp):(bounds.endp) - (bounds.begp) + 1] = False
    for j in range(1, _elm_varpar.nlevgrnd + 1):
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            c = _vege.veg_pp.column[p - 1]
            t = _vege.veg_pp.topounit[p - 1]
            tpu_ind = _topo.top_pp.topo_grc_ind[t - 1]
            g = _vege.veg_pp.gridcell[p - 1]
            if (check_for_irrig[(p) - (bounds.begp)] and (not frozen_soil[(p) - (bounds.begp)])):
                if (t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= SHR_CONST_TKFRZ):
                    frozen_soil[(p) - (bounds.begp)] = True
                elif (rootfr[p - 1, j - 1] > 0.0):
                    vol_liq_so = (eff_porosity[c - 1, j - 1] * (((-(smpso[(_vege.veg_pp.itype[p - 1]) - (0)] / sucsat[c - 1, j - 1]))) ** ((-(1 / bsw[c - 1, j - 1])))))
                    h2osoi_liq_so = ((vol_liq_so * _elm_varcon.denh2o) * _columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
                    h2osoi_liq_sat = ((eff_porosity[c - 1, j - 1] * _elm_varcon.denh2o) * _columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
                    deficit = _f_max((((h2osoi_liq_so + (_elm_varsur.firrig[g - 1, tpu_ind - 1] * ((h2osoi_liq_sat - h2osoi_liq_so))))) - h2osoi_liq[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]), 0.0)
                    irrig_rate[p - 1] = (irrig_rate[p - 1] + (deficit / ((dtime * irrig_nsteps_per_day))))
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        lt = _f_min((elai[p - 1] + esai[p - 1]), _elm_varcon.tlsai_crit)
        egvf = (((1.0 - (_elm_varcon.alpha_aero * math.exp((-lt))))) / ((1.0 - (_elm_varcon.alpha_aero * math.exp((-_elm_varcon.tlsai_crit))))))
        displa[p - 1] = (egvf * displa[p - 1])
        z0mv[p - 1] = math.exp(((egvf * _f_log(z0mv[p - 1])) + (((1.0 - egvf)) * _f_log(z0mg[c - 1]))))
        z0hv[p - 1] = z0mv[p - 1]
        z0qv[p - 1] = z0mv[p - 1]
    found = False
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        air[(p) - (bounds.begp)] = ((emv[p - 1] * ((1.0 + (((1.0 - emv[p - 1])) * ((1.0 - emg[c - 1])))))) * forc_lwrad[t - 1])
        bir[(p) - (bounds.begp)] = (-((((F_2P - (emv[p - 1] * ((1.0 - emg[c - 1]))))) * emv[p - 1]) * _elm_varcon.sb))
        cir[(p) - (bounds.begp)] = ((emv[p - 1] * emg[c - 1]) * _elm_varcon.sb)
        if _elm_varctl.use_finetop_rad:
            slope_rad = (slope_deg[g - 1] * deg2rad)
            bir[(p) - (bounds.begp)] = (bir[(p) - (bounds.begp)] / math.cos(slope_rad))
            cir[(p) - (bounds.begp)] = (cir[(p) - (bounds.begp)] / math.cos(slope_rad))
        el[(p) - (bounds.begp)], deldt, qsatl[(p) - (bounds.begp)], qsatldt[(p) - (bounds.begp)] = _qsatmod.qsat(t_veg[p - 1], forc_pbot[t - 1])
        co2[(p) - (bounds.begp)] = forc_pco2[t - 1]
        o2[(p) - (bounds.begp)] = forc_po2[t - 1]
        if _elm_varctl.use_c13:
            c13o2[(p) - (bounds.begp)] = forc_pc13o2[t - 1]
        nmozsgn[(p) - (bounds.begp)] = 0
        taf[p - 1] = (((t_grnd[c - 1] + thm[p - 1])) / F_2P)
        qaf[p - 1] = (((forc_q[t - 1] + qg[c - 1])) / F_2P)
        if _fric.implicit_stress:
            wind_speed0[(p) - (bounds.begp)] = _f_max(F_0P01, hypot[forc_u[t - 1] - 1, forc_v[t - 1] - 1])
            wind_speed_adj[(p) - (bounds.begp)] = wind_speed0[(p) - (bounds.begp)]
            ur[(p) - (bounds.begp)] = _f_max(1.0, _f_sqrt(((wind_speed_adj[(p) - (bounds.begp)] * wind_speed_adj[(p) - (bounds.begp)]) + (ugust[t - 1] * ugust[t - 1]))))
            prev_tau[(p) - (bounds.begp)] = tau_est[t - 1]
        else:
            ur[(p) - (bounds.begp)] = _f_max(1.0, _f_sqrt((((forc_u[t - 1] * forc_u[t - 1]) + (forc_v[t - 1] * forc_v[t - 1])) + (ugust[t - 1] * ugust[t - 1]))))
        tau_diff[(p) - (bounds.begp)] = F_1PE100
        ugust_total[(p) - (bounds.begp)] = ugust[t - 1]
        dth[(p) - (bounds.begp)] = (thm[p - 1] - taf[p - 1])
        dqh[(p) - (bounds.begp)] = (forc_q[t - 1] - qaf[p - 1])
        delq[(p) - (bounds.begp)] = (qg[c - 1] - qaf[p - 1])
        dthv[(p) - (bounds.begp)] = ((dth[(p) - (bounds.begp)] * ((1.0 + (F_0P61 * forc_q[t - 1])))) + ((F_0P61 * forc_th[t - 1]) * dqh[(p) - (bounds.begp)]))
        zldis[(p) - (bounds.begp)] = (forc_hgt_u_patch[p - 1] - displa[p - 1])
        if (zldis[(p) - (bounds.begp)] < 0.0):
            found = True
            index = p
    if found:
        if (not _elm_varctl.use_fates):
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        um[p - 1], obu[p - 1] = _fric.moninobukini(ur[(p) - (bounds.begp)], thv[c - 1], dthv[(p) - (bounds.begp)], zldis[(p) - (bounds.begp)], z0mv[p - 1])
        num_iter[p - 1] = 0.0
    itlef = 1
    fnorig = fn
    fporig[0:fn] = filterp[0:fn]
    pass  # t_startf (infra stub)
    while ((itlef <= itmax) and (fn > 0)):
        ustar[begp - 1:endp], temp1[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp12m[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp22m[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], fm[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], frictionvel_vars = _fric.frictionvelocity(begp, endp, fn, filterp, displa[begp - 1:endp], z0mv[begp - 1:endp], z0hv[begp - 1:endp], z0qv[begp - 1:endp], obu[begp - 1:endp], itlef, ur[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], um[begp - 1:endp], ugust_total[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], ustar[begp - 1:endp], temp1[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp12m[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], temp22m[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], fm[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], frictionvel_vars)
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            c = _vege.veg_pp.column[p - 1]
            t = _vege.veg_pp.topounit[p - 1]
            g = _vege.veg_pp.gridcell[p - 1]
            tlbef[(p) - (bounds.begp)] = t_veg[p - 1]
            del2[(p) - (bounds.begp)] = del_[(p) - (bounds.begp)]
            ram1[p - 1] = (1.0 / (((ustar[p - 1] * ustar[p - 1]) / um[p - 1])))
            rah[(p) - (bounds.begp), above_canopy - 1] = (1.0 / ((temp1[(p) - (bounds.begp)] * ustar[p - 1])))
            raw[(p) - (bounds.begp), above_canopy - 1] = (1.0 / ((temp2[(p) - (bounds.begp)] * ustar[p - 1])))
            if _fric.implicit_stress:
                tau[(p) - (bounds.begp)] = ((forc_rho[t - 1] * wind_speed_adj[(p) - (bounds.begp)]) / ram1[p - 1])
                raise RuntimeError('shr_flux_update_stress reached: implicit_stress is .false. on every recorded case')  # shr_flux_update_stress (infra stub)
                ur[(p) - (bounds.begp)] = _f_max(1.0, _f_sqrt(((wind_speed_adj[(p) - (bounds.begp)] * wind_speed_adj[(p) - (bounds.begp)]) + (ugust[t - 1] * ugust[t - 1]))))
            uaf[p - 1] = (um[p - 1] * _f_sqrt((1.0 / ((ram1[p - 1] * um[p - 1])))))
            if (not _vege.veg_pp.is_fates[p - 1]):
                dleaf_patch[p - 1] = dleaf[(_vege.veg_pp.itype[p - 1]) - (0)]
            cf = (F_0P01 / ((_f_sqrt(uaf[p - 1]) * _f_sqrt(dleaf_patch[p - 1]))))
            rb[(p) - (bounds.begp)] = (1.0 / ((cf * uaf[p - 1])))
            rb1[p - 1] = rb[(p) - (bounds.begp)]
            w = math.exp((-((elai[p - 1] + esai[p - 1]))))
            csoilb = ((_elm_varcon.vkc / ((F_0P13 * ((((z0mg[c - 1] * uaf[p - 1]) / F_1P5EM5)) ** F_0P45)))))
            ri = ((((_elm_varcon.grav * htop[p - 1]) * ((taf[p - 1] - t_grnd[c - 1])))) / ((taf[p - 1] * (uaf[p - 1] * uaf[p - 1]))))
            if (((taf[p - 1] - t_grnd[c - 1])) > 0.0):
                ricsoilc = (_elm_varcon.csoilc / ((1.0 + (ria * _f_min(ri, F_10P0)))))
                csoilcn = ((csoilb * w) + (ricsoilc * ((1.0 - w))))
            else:
                csoilcn = ((csoilb * w) + (_elm_varcon.csoilc * ((1.0 - w))))
            rah[(p) - (bounds.begp), below_canopy - 1] = (1.0 / ((csoilcn * uaf[p - 1])))
            raw[(p) - (bounds.begp), below_canopy - 1] = rah[(p) - (bounds.begp), below_canopy - 1]
            if _elm_varctl.use_lch4:
                grnd_ch4_cond[p - 1] = (1.0 / ((raw[(p) - (bounds.begp), above_canopy - 1] + raw[(p) - (bounds.begp), below_canopy - 1])))
            svpts[(p) - (bounds.begp)] = el[(p) - (bounds.begp)]
            eah[(p) - (bounds.begp)] = ((forc_pbot[t - 1] * qaf[p - 1]) / MM_EPSILON)
            rhaf[p - 1] = (eah[(p) - (bounds.begp)] / svpts[(p) - (bounds.begp)])
            rah_above[p - 1] = rah[(p) - (bounds.begp), above_canopy - 1]
            raw_above[p - 1] = raw[(p) - (bounds.begp), above_canopy - 1]
            rah_below[p - 1] = rah[(p) - (bounds.begp), below_canopy - 1]
            raw_below[p - 1] = raw[(p) - (bounds.begp), below_canopy - 1]
            vpd[p - 1] = (_f_max(((svpts[(p) - (bounds.begp)] - eah[(p) - (bounds.begp)])), vpd_min) * PA_TO_KPA)
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            c = _vege.veg_pp.column[p - 1]
            if (not _vege.veg_pp.is_fates[p - 1]):
                if ((_pftvarcon.crop[(_vege.veg_pp.itype[p - 1]) - (0)] >= 1) and (_pftvarcon.nfixer[(_vege.veg_pp.itype[p - 1]) - (0)] == 1)):
                    btran[p - 1] = _f_min(1.0, (btran[p - 1] * F_1P25))
        if _elm_varctl.use_fates:
            raise RuntimeError('FATES path reached: use_fates is .false. on every recorded case')  # alm_fates%wrap_photosynthesis (infra stub)
        else:
            if _elm_varctl.use_hydrstress:
                bsun[begp - 1:endp], bsha[begp - 1:endp], btran[begp - 1:endp], soilstate_vars, canopystate_vars, photosyns_vars = _pho.photosynthesishydraulicstress(bounds, fn, filterp, svpts[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], eah[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], o2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], co2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], rb[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], bsun[begp - 1:endp], bsha[begp - 1:endp], btran[begp - 1:endp], dayl_factor[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], qsatl[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], qaf[begp - 1:endp], atm2lnd_vars, soilstate_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars)
            else:
                atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars = _pho.photosynthesis(bounds, fn, filterp, svpts[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], eah[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], o2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], co2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], rb[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], btran[begp - 1:endp], dayl_factor[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars, 'sun')
            if _elm_varctl.use_c13:
                photosyns_vars = _pho.fractionation(bounds, fn, filterp, cnstate_vars, solarabs_vars, surfalb_vars, photosyns_vars, 1)
            for f in range(1, fn + 1):
                p = filterp[f - 1]
                c = _vege.veg_pp.column[p - 1]
                if ((_pftvarcon.crop[(_vege.veg_pp.itype[p - 1]) - (0)] >= 1) and (_pftvarcon.nfixer[(_vege.veg_pp.itype[p - 1]) - (0)] == 1)):
                    btran[p - 1] = _f_min(1.0, (btran[p - 1] * F_1P25))
            if (not _elm_varctl.use_hydrstress):
                atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars = _pho.photosynthesis(bounds, fn, filterp, svpts[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], eah[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], o2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], co2[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], rb[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], btran[begp - 1:endp], dayl_factor[(begp) - (bounds.begp):(endp) - (bounds.begp) + 1], atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars, 'sha')
            if _elm_varctl.use_c13:
                photosyns_vars = _pho.fractionation(bounds, fn, filterp, cnstate_vars, solarabs_vars, surfalb_vars, photosyns_vars, 0)
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            c = _vege.veg_pp.column[p - 1]
            t = _vege.veg_pp.topounit[p - 1]
            g = _vege.veg_pp.gridcell[p - 1]
            wta = (1.0 / rah[(p) - (bounds.begp), above_canopy - 1])
            wtl = (((elai[p - 1] + esai[p - 1])) / rb[(p) - (bounds.begp)])
            wtg[(p) - (bounds.begp)] = (1.0 / rah[(p) - (bounds.begp), below_canopy - 1])
            wtshi = (1.0 / (((wta + wtl) + wtg[(p) - (bounds.begp)])))
            wtl0[(p) - (bounds.begp)] = (wtl * wtshi)
            wtg0 = (wtg[(p) - (bounds.begp)] * wtshi)
            wta0[(p) - (bounds.begp)] = (wta * wtshi)
            wtga = (wta0[(p) - (bounds.begp)] + wtg0)
            wtal[(p) - (bounds.begp)] = (wta0[(p) - (bounds.begp)] + wtl0[(p) - (bounds.begp)])
            if (fdry[p - 1] > 0.0):
                rppdry = (((fdry[p - 1] * rb[(p) - (bounds.begp)]) * (((laisun[p - 1] / ((rb[(p) - (bounds.begp)] + rssun[p - 1]))) + (laisha[p - 1] / ((rb[(p) - (bounds.begp)] + rssha[p - 1])))))) / elai[p - 1])
            else:
                rppdry = 0.0
            if _elm_varctl.use_lch4:
                canopy_cond[p - 1] = ((((laisun[p - 1] / ((rb[(p) - (bounds.begp)] + rssun[p - 1]))) + (laisha[p - 1] / ((rb[(p) - (bounds.begp)] + rssha[p - 1]))))) / _f_max(elai[p - 1], F_0P01))
            efpot = ((forc_rho[t - 1] * wtl) * ((qsatl[(p) - (bounds.begp)] - qaf[p - 1])))
            if _elm_varctl.use_hydrstress:
                if (efpot > 0.0):
                    if (btran[p - 1] > btran0):
                        rpp = (rppdry + fwet[p - 1])
                    else:
                        rpp = fwet[p - 1]
                    rpp = _f_min(rpp, (((qflx_tran_veg[p - 1] + (h2ocan[p - 1] / dtime))) / efpot))
                else:
                    rpp = 1.0
            else:
                if (efpot > 0.0):
                    if (btran[p - 1] > btran0):
                        qflx_tran_veg[p - 1] = (efpot * rppdry)
                        rpp = (rppdry + fwet[p - 1])
                    else:
                        rpp = fwet[p - 1]
                        qflx_tran_veg[p - 1] = 0.0
                    rpp = _f_min(rpp, (((qflx_tran_veg[p - 1] + (h2ocan[p - 1] / dtime))) / efpot))
                else:
                    rpp = 1.0
                    qflx_tran_veg[p - 1] = 0.0
            wtaq = (frac_veg_nosno[p - 1] / raw[(p) - (bounds.begp), above_canopy - 1])
            wtlq = (((frac_veg_nosno[p - 1] * ((elai[p - 1] + esai[p - 1]))) / rb[(p) - (bounds.begp)]) * rpp)
            snow_depth_c = z_dl
            fsno_dl = (snow_depth[c - 1] / snow_depth_c)
            elai_dl = (lai_dl * ((1.0 - _f_min(fsno_dl, 1.0))))
            rdl = (((1.0 - math.exp((-elai_dl)))) / ((F_0P004 * uaf[p - 1])))
            if (delq[(p) - (bounds.begp)] < 0.0):
                wtgq[(p) - (bounds.begp)] = (frac_veg_nosno[p - 1] / ((raw[(p) - (bounds.begp), below_canopy - 1] + rdl)))
            else:
                if _sur.do_soilevap_beta():
                    wtgq[(p) - (bounds.begp)] = ((soilbeta[c - 1] * frac_veg_nosno[p - 1]) / ((raw[(p) - (bounds.begp), below_canopy - 1] + rdl)))
            wtsqi = (1.0 / (((wtaq + wtlq) + wtgq[(p) - (bounds.begp)])))
            wtgq0 = (wtgq[(p) - (bounds.begp)] * wtsqi)
            wtlq0[(p) - (bounds.begp)] = (wtlq * wtsqi)
            wtaq0[(p) - (bounds.begp)] = (wtaq * wtsqi)
            wtgaq = (wtaq0[(p) - (bounds.begp)] + wtgq0)
            wtalq[(p) - (bounds.begp)] = (wtaq0[(p) - (bounds.begp)] + wtlq0[(p) - (bounds.begp)])
            dc1 = ((forc_rho[t - 1] * _elm_varcon.cpair) * wtl)
            dc2 = ((_elm_varcon.hvap * forc_rho[t - 1]) * wtlq)
            efsh = (dc1 * ((((wtga * t_veg[p - 1]) - (wtg0 * t_grnd[c - 1])) - (wta0[(p) - (bounds.begp)] * thm[p - 1]))))
            efe[(p) - (bounds.begp)] = (dc2 * ((((wtgaq * qsatl[(p) - (bounds.begp)]) - (wtgq0 * qg[c - 1])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))))
            erre = 0.0
            if ((efe[(p) - (bounds.begp)] * efeb[(p) - (bounds.begp)]) < 0.0):
                efeold = efe[(p) - (bounds.begp)]
                efe[(p) - (bounds.begp)] = (F_0P1 * efeold)
                erre = (efe[(p) - (bounds.begp)] - efeold)
            lw_grnd = ((((frac_sno[c - 1] * ((t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)]) * (t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)]))) + ((((1.0 - frac_sno[c - 1]) - frac_h2osfc[c - 1])) * ((t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)]) * (t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)])))) + (frac_h2osfc[c - 1] * ((t_h2osfc[c - 1] * t_h2osfc[c - 1]) * (t_h2osfc[c - 1] * t_h2osfc[c - 1])))))
            dt_veg[(p) - (bounds.begp)] = (((((((sabv[p - 1] + air[(p) - (bounds.begp)]) + (bir[(p) - (bounds.begp)] * ((t_veg[p - 1] * t_veg[p - 1]) * (t_veg[p - 1] * t_veg[p - 1])))) + (cir[(p) - (bounds.begp)] * lw_grnd)) - efsh) - efe[(p) - (bounds.begp)])) / ((((-((F_4P * bir[(p) - (bounds.begp)]) * (t_veg[p - 1] * (t_veg[p - 1] * t_veg[p - 1])))) + (dc1 * wtga)) + ((dc2 * wtgaq) * qsatldt[(p) - (bounds.begp)]))))
            t_veg[p - 1] = (tlbef[(p) - (bounds.begp)] + dt_veg[(p) - (bounds.begp)])
            dels = dt_veg[(p) - (bounds.begp)]
            del_[(p) - (bounds.begp)] = abs(dels)
            err[(p) - (bounds.begp)] = 0.0
            if (del_[(p) - (bounds.begp)] > delmax):
                dt_veg[(p) - (bounds.begp)] = ((delmax * dels) / del_[(p) - (bounds.begp)])
                t_veg[p - 1] = (tlbef[(p) - (bounds.begp)] + dt_veg[(p) - (bounds.begp)])
                err[(p) - (bounds.begp)] = (((((sabv[p - 1] + air[(p) - (bounds.begp)]) + ((bir[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)]))))) + (cir[(p) - (bounds.begp)] * lw_grnd)) - ((efsh + ((dc1 * wtga) * dt_veg[(p) - (bounds.begp)])))) - ((efe[(p) - (bounds.begp)] + (((dc2 * wtgaq) * qsatldt[(p) - (bounds.begp)]) * dt_veg[(p) - (bounds.begp)]))))
            efpot = ((forc_rho[t - 1] * wtl) * ((((wtgaq * ((qsatl[(p) - (bounds.begp)] + (qsatldt[(p) - (bounds.begp)] * dt_veg[(p) - (bounds.begp)])))) - (wtgq0 * qg[c - 1])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))))
            qflx_evap_veg[p - 1] = (rpp * efpot)
            if _elm_varctl.use_hydrstress:
                ecidif = _f_max(0.0, ((qflx_evap_veg[p - 1] - qflx_tran_veg[p - 1]) - (h2ocan[p - 1] / dtime)))
                qflx_evap_veg[p - 1] = _f_min(qflx_evap_veg[p - 1], (qflx_tran_veg[p - 1] + (h2ocan[p - 1] / dtime)))
            else:
                ecidif = 0.0
                if ((efpot > 0.0) and (btran[p - 1] > btran0)):
                    qflx_tran_veg[p - 1] = (efpot * rppdry)
                else:
                    qflx_tran_veg[p - 1] = 0.0
                ecidif = _f_max(0.0, ((qflx_evap_veg[p - 1] - qflx_tran_veg[p - 1]) - (h2ocan[p - 1] / dtime)))
                qflx_evap_veg[p - 1] = _f_min(qflx_evap_veg[p - 1], (qflx_tran_veg[p - 1] + (h2ocan[p - 1] / dtime)))
            eflx_sh_veg[p - 1] = ((((efsh + ((dc1 * wtga) * dt_veg[(p) - (bounds.begp)])) + err[(p) - (bounds.begp)]) + erre) + (_elm_varcon.hvap * ecidif))
            el[(p) - (bounds.begp)], deldt, qsatl[(p) - (bounds.begp)], qsatldt[(p) - (bounds.begp)] = _qsatmod.qsat(t_veg[p - 1], forc_pbot[t - 1])
            taf[p - 1] = (((wtg0 * t_grnd[c - 1]) + (wta0[(p) - (bounds.begp)] * thm[p - 1])) + (wtl0[(p) - (bounds.begp)] * t_veg[p - 1]))
            qaf[p - 1] = (((wtlq0[(p) - (bounds.begp)] * qsatl[(p) - (bounds.begp)]) + (wtgq0 * qg[c - 1])) + (forc_q[t - 1] * wtaq0[(p) - (bounds.begp)]))
            dth[(p) - (bounds.begp)] = (thm[p - 1] - taf[p - 1])
            dqh[(p) - (bounds.begp)] = (forc_q[t - 1] - qaf[p - 1])
            delq[(p) - (bounds.begp)] = (((wtalq[(p) - (bounds.begp)] * qg[c - 1]) - (wtlq0[(p) - (bounds.begp)] * qsatl[(p) - (bounds.begp)])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))
            tstar = (temp1[(p) - (bounds.begp)] * dth[(p) - (bounds.begp)])
            qstar = (temp2[(p) - (bounds.begp)] * dqh[(p) - (bounds.begp)])
            thvstar = ((tstar * ((1.0 + (F_0P61 * forc_q[t - 1])))) + ((F_0P61 * forc_th[t - 1]) * qstar))
            zeta[p - 1] = ((((zldis[(p) - (bounds.begp)] * _elm_varcon.vkc) * _elm_varcon.grav) * thvstar) / (((ustar[p - 1] * ustar[p - 1]) * thv[c - 1])))
            if (zeta[p - 1] >= 0.0):
                zeta[p - 1] = _f_min(F_2P, _f_max(zeta[p - 1], F_0P01))
                um[p - 1] = _f_max(ur[(p) - (bounds.begp)], F_0P1)
            else:
                zeta[p - 1] = _f_max((-F_100P), _f_min(zeta[p - 1], (-F_0P01)))
                if (((not _fric.atm_gustiness)) or _fric.force_land_gustiness):
                    wc = (beta * (((-((((_elm_varcon.grav * ustar[p - 1]) * thvstar) * zii) / thv[c - 1]))) ** F_0P333))
                    ugust_total[(p) - (bounds.begp)] = _f_sqrt(((ugust[t - 1] * ugust[t - 1]) + (wc * wc)))
                    um[p - 1] = _f_sqrt(((ur[(p) - (bounds.begp)] * ur[(p) - (bounds.begp)]) + (wc * wc)))
                else:
                    um[p - 1] = _f_max(ur[(p) - (bounds.begp)], F_0P1)
            obu[p - 1] = (zldis[(p) - (bounds.begp)] / zeta[p - 1])
            if ((obuold[(p) - (bounds.begp)] * obu[p - 1]) < 0.0):
                nmozsgn[(p) - (bounds.begp)] = (nmozsgn[(p) - (bounds.begp)] + 1)
            if (nmozsgn[(p) - (bounds.begp)] >= I_4):
                obu[p - 1] = (zldis[(p) - (bounds.begp)] / ((-F_0P01)))
            obuold[(p) - (bounds.begp)] = obu[p - 1]
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            t = _vege.veg_pp.topounit[p - 1]
            lbl_rsc_h2o[p - 1] = ((_sur.getlblcef(forc_rho[t - 1], t_veg[p - 1]) * uaf[p - 1]) / (((uaf[p - 1] * uaf[p - 1]) + F_1PEM10)))
        iter_final = itlef
        itlef = (itlef + 1)
        if (itlef > itmin):
            for f in range(1, fn + 1):
                p = filterp[f - 1]
                dele[(p) - (bounds.begp)] = abs((efe[(p) - (bounds.begp)] - efeb[(p) - (bounds.begp)]))
                efeb[(p) - (bounds.begp)] = efe[(p) - (bounds.begp)]
                det[(p) - (bounds.begp)] = _f_max(del_[(p) - (bounds.begp)], del2[(p) - (bounds.begp)])
                num_iter[p - 1] = np.float64(itlef)
            fnold = fn
            fn = 0
            for f in range(1, fnold + 1):
                p = filterp[f - 1]
                if ((not (((det[(p) - (bounds.begp)] < dtmin) and (dele[(p) - (bounds.begp)] < dlemin)))) or ((_fric.implicit_stress and (abs(tau_diff[(p) - (bounds.begp)]) >= dtaumin)))):
                    fn = (fn + 1)
                    filterp[fn - 1] = p
    pass  # t_stopf (infra stub)
    fn = fnorig
    filterp[0:fn] = fporig[0:fn]
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        lw_grnd = ((((frac_sno[c - 1] * ((t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)]) * (t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)]))) + ((((1.0 - frac_sno[c - 1]) - frac_h2osfc[c - 1])) * ((t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)]) * (t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)] * t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)])))) + (frac_h2osfc[c - 1] * ((t_h2osfc[c - 1] * t_h2osfc[c - 1]) * (t_h2osfc[c - 1] * t_h2osfc[c - 1])))))
        err[(p) - (bounds.begp)] = (((((sabv[p - 1] + air[(p) - (bounds.begp)]) + ((bir[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)]))))) + (cir[(p) - (bounds.begp)] * lw_grnd)) - eflx_sh_veg[p - 1]) - (_elm_varcon.hvap * qflx_evap_veg[p - 1]))
        delt = (((wtal[(p) - (bounds.begp)] * t_grnd[c - 1]) - (wtl0[(p) - (bounds.begp)] * t_veg[p - 1])) - (wta0[(p) - (bounds.begp)] * thm[p - 1]))
        taux[p - 1] = (-((forc_rho[t - 1] * forc_u[t - 1]) / ram1[p - 1]))
        tauy[p - 1] = (-((forc_rho[t - 1] * forc_v[t - 1]) / ram1[p - 1]))
        if _fric.implicit_stress:
            taux[p - 1] = (taux[p - 1] * ((wind_speed_adj[(p) - (bounds.begp)] / wind_speed0[(p) - (bounds.begp)])))
            tauy[p - 1] = (tauy[p - 1] * ((wind_speed_adj[(p) - (bounds.begp)] / wind_speed0[(p) - (bounds.begp)])))
        eflx_sh_grnd[p - 1] = (((_elm_varcon.cpair * forc_rho[t - 1]) * wtg[(p) - (bounds.begp)]) * delt)
        delt_snow = (((wtal[(p) - (bounds.begp)] * t_soisno[c - 1, ((snl[c - 1] + 1)) - (- _elm_varpar.nlevsno + 1)]) - (wtl0[(p) - (bounds.begp)] * t_veg[p - 1])) - (wta0[(p) - (bounds.begp)] * thm[p - 1]))
        eflx_sh_snow[p - 1] = (((_elm_varcon.cpair * forc_rho[t - 1]) * wtg[(p) - (bounds.begp)]) * delt_snow)
        delt_soil = (((wtal[(p) - (bounds.begp)] * t_soisno[c - 1, (1) - (- _elm_varpar.nlevsno + 1)]) - (wtl0[(p) - (bounds.begp)] * t_veg[p - 1])) - (wta0[(p) - (bounds.begp)] * thm[p - 1]))
        eflx_sh_soil[p - 1] = (((_elm_varcon.cpair * forc_rho[t - 1]) * wtg[(p) - (bounds.begp)]) * delt_soil)
        delt_h2osfc = (((wtal[(p) - (bounds.begp)] * t_h2osfc[c - 1]) - (wtl0[(p) - (bounds.begp)] * t_veg[p - 1])) - (wta0[(p) - (bounds.begp)] * thm[p - 1]))
        eflx_sh_h2osfc[p - 1] = (((_elm_varcon.cpair * forc_rho[t - 1]) * wtg[(p) - (bounds.begp)]) * delt_h2osfc)
        qflx_evap_soi[p - 1] = ((forc_rho[t - 1] * wtgq[(p) - (bounds.begp)]) * delq[(p) - (bounds.begp)])
        delq_snow = (((wtalq[(p) - (bounds.begp)] * qg_snow[c - 1]) - (wtlq0[(p) - (bounds.begp)] * qsatl[(p) - (bounds.begp)])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))
        qflx_ev_snow[p - 1] = ((forc_rho[t - 1] * wtgq[(p) - (bounds.begp)]) * delq_snow)
        delq_soil = (((wtalq[(p) - (bounds.begp)] * qg_soil[c - 1]) - (wtlq0[(p) - (bounds.begp)] * qsatl[(p) - (bounds.begp)])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))
        qflx_ev_soil[p - 1] = ((forc_rho[t - 1] * wtgq[(p) - (bounds.begp)]) * delq_soil)
        delq_h2osfc = (((wtalq[(p) - (bounds.begp)] * qg_h2osfc[c - 1]) - (wtlq0[(p) - (bounds.begp)] * qsatl[(p) - (bounds.begp)])) - (wtaq0[(p) - (bounds.begp)] * forc_q[t - 1]))
        qflx_ev_h2osfc[p - 1] = ((forc_rho[t - 1] * wtgq[(p) - (bounds.begp)]) * delq_h2osfc)
        t_ref2m[p - 1] = (thm[p - 1] + ((temp1[(p) - (bounds.begp)] * dth[(p) - (bounds.begp)]) * (((1.0 / temp12m[(p) - (bounds.begp)]) - (1.0 / temp1[(p) - (bounds.begp)])))))
        t_ref2m_r[p - 1] = t_ref2m[p - 1]
        q_ref2m[p - 1] = (forc_q[t - 1] + ((temp2[(p) - (bounds.begp)] * dqh[(p) - (bounds.begp)]) * (((1.0 / temp22m[(p) - (bounds.begp)]) - (1.0 / temp2[(p) - (bounds.begp)])))))
        e_ref2m, de2mdt, qsat_ref2m, dqsat2mdt = _qsatmod.qsat(t_ref2m[p - 1], forc_pbot[t - 1])
        rh_ref2m[p - 1] = _f_min(F_100P, ((q_ref2m[p - 1] / qsat_ref2m) * F_100P))
        rh_ref2m_r[p - 1] = rh_ref2m[p - 1]
        if _elm_varctl.use_finetop_rad:
            slope_rad = (slope_deg[g - 1] * deg2rad)
            dlrad[p - 1] = (((((1.0 - emv[p - 1])) * emg[c - 1]) * forc_lwrad[t - 1]) + (((((emv[p - 1] * emg[c - 1]) * _elm_varcon.sb) * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)])))) / math.cos(slope_rad)))
        else:
            dlrad[p - 1] = (((((1.0 - emv[p - 1])) * emg[c - 1]) * forc_lwrad[t - 1]) + ((((emv[p - 1] * emg[c - 1]) * _elm_varcon.sb) * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)])))))
        if _elm_varctl.use_finetop_rad:
            slope_rad = (slope_deg[g - 1] * deg2rad)
            ulrad[p - 1] = ((((((((1.0 - emg[c - 1])) * ((1.0 - emv[p - 1]))) * ((1.0 - emv[p - 1]))) * forc_lwrad[t - 1]) + (((((emv[p - 1] * ((1.0 + (((1.0 - emg[c - 1])) * ((1.0 - emv[p - 1])))))) * _elm_varcon.sb) * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)])))) / math.cos(slope_rad))) + ((((emg[c - 1] * ((1.0 - emv[p - 1]))) * _elm_varcon.sb) * lw_grnd) / math.cos(slope_rad))))
        else:
            ulrad[p - 1] = ((((((((1.0 - emg[c - 1])) * ((1.0 - emv[p - 1]))) * ((1.0 - emv[p - 1]))) * forc_lwrad[t - 1]) + ((((emv[p - 1] * ((1.0 + (((1.0 - emg[c - 1])) * ((1.0 - emv[p - 1])))))) * _elm_varcon.sb) * (tlbef[(p) - (bounds.begp)] * (tlbef[(p) - (bounds.begp)] * tlbef[(p) - (bounds.begp)]))) * ((tlbef[(p) - (bounds.begp)] + (F_4P * dt_veg[(p) - (bounds.begp)]))))) + (((emg[c - 1] * ((1.0 - emv[p - 1]))) * _elm_varcon.sb) * lw_grnd)))
        cgrnds[p - 1] = (cgrnds[p - 1] + (((_elm_varcon.cpair * forc_rho[t - 1]) * wtg[(p) - (bounds.begp)]) * wtal[(p) - (bounds.begp)]))
        cgrndl[p - 1] = (cgrndl[p - 1] + (((forc_rho[t - 1] * wtgq[(p) - (bounds.begp)]) * wtalq[(p) - (bounds.begp)]) * dqgdt[c - 1]))
        cgrnd[p - 1] = (cgrnds[p - 1] + (cgrndl[p - 1] * htvp[c - 1]))
        h2ocan[p - 1] = _f_max(0.0, (h2ocan[p - 1] + (((qflx_tran_veg[p - 1] - qflx_evap_veg[p - 1])) * dtime)))
        if (_fric.implicit_stress and (abs(tau_diff[(p) - (bounds.begp)]) > dtaumin)):
            if (_tim.nstep_mod > 0):
                pass  # write(iulog,...) log — no dataflow
    if _elm_varctl.use_fates:
        raise RuntimeError('FATES path reached: use_fates is .false. on every recorded case')  # alm_fates%wrap_accumulatefluxes (infra stub)
        raise RuntimeError('FATES path reached: use_fates is .false. on every recorded case')  # alm_fates%wrap_hydraulics_drive (infra stub)
    else:
        photosyns_vars = _pho.photosynthesistotal(fn, filterp, atm2lnd_vars, cnstate_vars, canopystate_vars, photosyns_vars)
        fnold = fn
        fn = 0
        for f in range(1, fnold + 1):
            p = filterp[f - 1]
            if (abs(err[(p) - (bounds.begp)]) > F_0P1):
                fn = (fn + 1)
                filterp[fn - 1] = p
        for f in range(1, fn + 1):
            p = filterp[f - 1]
            pass  # write(iulog,...) log — no dataflow
    return atm2lnd_vars, canopystate_vars, cnstate_vars, energyflux_vars, frictionvel_vars, soilstate_vars, solarabs_vars, surfalb_vars, ch4_vars, photosyns_vars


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

import allocationmod_numpy as _allocationmod
import canopystatetype_numpy as _canopystatetype
import columndatatype_numpy as _columndatatype
import columntype_numpy as _columntype
import elm_time_manager_numpy as _elm_time_manager
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import elm_varsur_numpy as _elm_varsur
import frictionvelocitymod_numpy as _frictionvelocitymod
import gridcelltype_numpy as _gridcelltype
import landunittype_numpy as _landunittype
import pftvarcon_numpy as _pftvarcon
import photosynthesismod_numpy as _photosynthesismod
import sharedparamsmod_numpy as _sharedparamsmod
import soilmoiststressmod_numpy as _soilmoiststressmod
import surfaceresistancemod_numpy as _surfaceresistancemod
import timeinfomod_numpy as _timeinfomod
import topounit_varcon_numpy as _topounit_varcon
import topounitdatatype_numpy as _topounitdatatype
import topounittype_numpy as _topounittype
import vegetationdatatype_numpy as _vegetationdatatype
import vegetationpropertiestype_numpy as _vegetationpropertiestype
import vegetationtype_numpy as _vegetationtype

def canopyfluxes_flat(num_nolakeurbanp, filter_nolakeurbanp, np_, bounds__begc, bounds__begp, bounds__endc, bounds__endp, canopystate_vars__altmax_indx_col, canopystate_vars__altmax_lastyear_indx_col, canopystate_vars__displa_patch, canopystate_vars__dleaf_patch, canopystate_vars__elai_patch, canopystate_vars__esai_patch, canopystate_vars__frac_veg_nosno_patch, canopystate_vars__htop_patch, canopystate_vars__laisha_patch, canopystate_vars__laisha_z_patch, canopystate_vars__laisun_patch, canopystate_vars__laisun_z_patch, canopystate_vars__lbl_rsc_h2o_patch, canopystate_vars__tlai_patch, canopystate_vars__tsai_patch, canopystate_vars__vegwp_patch, ch4_vars__grnd_ch4_cond_patch, cnstate_vars__downreg_patch, cnstate_vars__rc14_atm_patch, col_ef__htvp, col_es__emg, col_es__t_grnd, col_es__t_h2osfc, col_es__t_soisno, col_es__thv, col_pp__dz, col_pp__snl, col_pp__z, col_wf__qflx_rootsoi, col_ws__dqgdt, col_ws__frac_h2osfc, col_ws__frac_sno_eff, col_ws__h2osoi_ice, col_ws__h2osoi_liq, col_ws__h2osoi_liqvol, col_ws__h2osoi_vol, col_ws__qg, col_ws__qg_h2osfc, col_ws__qg_snow, col_ws__qg_soil, col_ws__snow_depth, energyflux_vars__bsha_patch, energyflux_vars__bsun_patch, energyflux_vars__btran2_patch, energyflux_vars__btran_patch, energyflux_vars__canopy_cond_patch, energyflux_vars__rresis_patch, frictionvel_vars__forc_hgt_q_patch, frictionvel_vars__forc_hgt_t_patch, frictionvel_vars__forc_hgt_u_patch, frictionvel_vars__fv_patch, frictionvel_vars__num_iter_patch, frictionvel_vars__obu_patch, frictionvel_vars__qaf_patch, frictionvel_vars__rah_above_patch, frictionvel_vars__ram1_patch, frictionvel_vars__raw_below_patch, frictionvel_vars__rb1_patch, frictionvel_vars__taf_patch, frictionvel_vars__u10_elm_patch, frictionvel_vars__u10_patch, frictionvel_vars__u10_with_gusts_elm_patch, frictionvel_vars__uaf_patch, frictionvel_vars__um_patch, frictionvel_vars__ustar_patch, frictionvel_vars__va_patch, frictionvel_vars__vds_patch, frictionvel_vars__vpd_patch, frictionvel_vars__z0hv_patch, frictionvel_vars__z0mg_col, frictionvel_vars__z0mv_patch, frictionvel_vars__z0qv_patch, frictionvel_vars__zeta_patch, grc_pp__dayl, grc_pp__londeg, grc_pp__max_dayl, grc_pp__slope_deg, lun_pp__gridcell, lun_pp__itype, lun_pp__lakpoi, lun_pp__pftf, lun_pp__pfti, params_inst__ck, params_inst__kmax, params_inst__krmax, params_inst__psi50, paramsshareinst__q10_mr, photosyns_vars__ac_patch, photosyns_vars__ac_phs_patch, photosyns_vars__ag_patch, photosyns_vars__ag_phs_patch, photosyns_vars__aj_patch, photosyns_vars__aj_phs_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__an_patch, photosyns_vars__an_sha_patch, photosyns_vars__an_sun_patch, photosyns_vars__ap_patch, photosyns_vars__ap_phs_patch, photosyns_vars__bbb_patch, photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__c3flag_patch, photosyns_vars__cisha_z_patch, photosyns_vars__cisun_z_patch, photosyns_vars__cp_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__gb_mol_patch, photosyns_vars__gs_mol_patch, photosyns_vars__gs_mol_sha_patch, photosyns_vars__gs_mol_sun_patch, photosyns_vars__kc_patch, photosyns_vars__ko_patch, photosyns_vars__kp_z_patch, photosyns_vars__kp_z_phs_patch, photosyns_vars__lmrsha_patch, photosyns_vars__lmrsha_z_patch, photosyns_vars__lmrsun_patch, photosyns_vars__lmrsun_z_patch, photosyns_vars__mbb_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsha_z_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__psnsun_z_patch, photosyns_vars__qe_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch, photosyns_vars__rh_leaf_patch, photosyns_vars__rssha_patch, photosyns_vars__rssha_z_patch, photosyns_vars__rssun_patch, photosyns_vars__rssun_z_patch, photosyns_vars__theta_cj_patch, photosyns_vars__tpu_z_patch, photosyns_vars__tpu_z_phs_patch, photosyns_vars__vcmax25_top_patch, photosyns_vars__vcmax_z_patch, photosyns_vars__vcmax_z_phs_patch, soilstate_vars__bsw_col, soilstate_vars__eff_porosity_col, soilstate_vars__hk_l_col, soilstate_vars__hksat_col, soilstate_vars__k_soil_root_patch, soilstate_vars__root_conductance_patch, soilstate_vars__rootfr_patch, soilstate_vars__rootr_patch, soilstate_vars__smp_l_col, soilstate_vars__soil_conductance_patch, soilstate_vars__soilbeta_col, soilstate_vars__sucsat_col, soilstate_vars__watdry_col, soilstate_vars__watopt_col, soilstate_vars__watsat_col, solarabs_vars__parsha_z_patch, solarabs_vars__parsun_z_patch, solarabs_vars__sabv_patch, surfalb_vars__nrad_patch, surfalb_vars__tlai_z_patch, surfalb_vars__vcmaxcintsha_patch, surfalb_vars__vcmaxcintsun_patch, top_af__lwrad, top_as__pbot, top_as__pc13o2bot, top_as__pco2bot, top_as__po2bot, top_as__qbot, top_as__rhobot, top_as__tau_est, top_as__tbot, top_as__thbot, top_as__ubot, top_as__ugust, top_as__vbot, top_as__wsresp, top_pp__topo_grc_ind, veg_ef__cgrnd, veg_ef__cgrndl, veg_ef__cgrnds, veg_ef__dlrad, veg_ef__eflx_sh_grnd, veg_ef__eflx_sh_h2osfc, veg_ef__eflx_sh_snow, veg_ef__eflx_sh_soil, veg_ef__eflx_sh_veg, veg_ef__taux, veg_ef__tauy, veg_ef__ulrad, veg_es__emv, veg_es__t_a10, veg_es__t_ref2m, veg_es__t_ref2m_r, veg_es__t_veg, veg_es__thm, veg_ns__leafn, veg_ns__leafn_storage, veg_ns__leafn_xfer, veg_pp__active, veg_pp__column, veg_pp__gridcell, veg_pp__is_fates, veg_pp__is_on_crop_col, veg_pp__is_on_soil_col, veg_pp__itype, veg_pp__landunit, veg_pp__topounit, veg_ps__leafp, veg_ps__leafp_storage, veg_ps__leafp_xfer, veg_vp__act25, veg_vp__bbbopt, veg_vp__c3psn, veg_vp__cpha, veg_vp__croot_stem, veg_vp__dleaf, veg_vp__flnr, veg_vp__fnitr, veg_vp__fnr, veg_vp__froot_leaf, veg_vp__i_vc, veg_vp__jmaxha, veg_vp__jmaxhd, veg_vp__kcha, veg_vp__koha, veg_vp__leafcn, veg_vp__lmrha, veg_vp__lmrhd, veg_vp__lmrse, veg_vp__mbbopt, veg_vp__qe, veg_vp__root_density, veg_vp__root_radius, veg_vp__s_vc, veg_vp__slatop, veg_vp__smpsc, veg_vp__smpso, veg_vp__stem_leaf, veg_vp__tc_stress, veg_vp__theta_cj, veg_vp__tpuha, veg_vp__tpuhd, veg_vp__vcmaxha, veg_vp__vcmaxhd, veg_wf__irrig_rate, veg_wf__n_irrig_steps_left, veg_wf__qflx_ev_h2osfc, veg_wf__qflx_ev_snow, veg_wf__qflx_ev_soil, veg_wf__qflx_evap_soi, veg_wf__qflx_evap_veg, veg_wf__qflx_tran_veg, veg_ws__fdry, veg_ws__fwet, veg_ws__h2ocan, veg_ws__q_ref2m, veg_ws__rh_af, veg_ws__rh_ref2m, veg_ws__rh_ref2m_r, allocationmod__nu_com_leaf_physiology, canopystatetype__perchroot, canopystatetype__perchroot_alt, elm_varcon__alpha_aero, elm_varcon__cpair, elm_varcon__csoilc, elm_varcon__denh2o, elm_varcon__denice, elm_varcon__grav, elm_varcon__hvap, elm_varcon__rgas, elm_varcon__rpi, elm_varcon__sb, elm_varcon__tlsai_crit, elm_varcon__vkc, elm_varctl__carbon_only, elm_varctl__carbonnitrogen_only, elm_varctl__carbonphosphorus_only, elm_varctl__use_c13, elm_varctl__use_c14, elm_varctl__use_cn, elm_varctl__use_fates, elm_varctl__use_finetop_rad, elm_varctl__use_hydrstress, elm_varctl__use_lch4, elm_varpar__mxpft, elm_varpar__mxpft_nc, elm_varpar__nlevgrnd, elm_varpar__nlevsno, elm_varpar__nlevsoi, elm_varpar__numpft, elm_varsur__firrig, frictionvelocitymod__atm_gustiness, frictionvelocitymod__force_land_gustiness, frictionvelocitymod__implicit_stress, pftvarcon__crop, pftvarcon__irrigated, pftvarcon__jmax_np1, pftvarcon__jmax_np2, pftvarcon__jmax_np3, pftvarcon__nfixer, pftvarcon__noveg, pftvarcon__vcmax_np1, pftvarcon__vcmax_np2, pftvarcon__vcmax_np3, pftvarcon__vcmax_np4, timeinfomod__dtime_mod, timeinfomod__nstep_mod, timeinfomod__secs_curr, topounit_varcon__max_topounits, elm_time_manager__get_step_size):
    bounds = _Record(begc=bounds__begc, begp=bounds__begp, endc=bounds__endc, endp=bounds__endp)
    canopystate_vars = _Record(altmax_indx_col=canopystate_vars__altmax_indx_col, altmax_lastyear_indx_col=canopystate_vars__altmax_lastyear_indx_col, displa_patch=canopystate_vars__displa_patch, dleaf_patch=canopystate_vars__dleaf_patch, elai_patch=canopystate_vars__elai_patch, esai_patch=canopystate_vars__esai_patch, frac_veg_nosno_patch=canopystate_vars__frac_veg_nosno_patch, htop_patch=canopystate_vars__htop_patch, laisha_patch=canopystate_vars__laisha_patch, laisha_z_patch=canopystate_vars__laisha_z_patch, laisun_patch=canopystate_vars__laisun_patch, laisun_z_patch=canopystate_vars__laisun_z_patch, lbl_rsc_h2o_patch=canopystate_vars__lbl_rsc_h2o_patch, tlai_patch=canopystate_vars__tlai_patch, tsai_patch=canopystate_vars__tsai_patch, vegwp_patch=canopystate_vars__vegwp_patch)
    ch4_vars = _Record(grnd_ch4_cond_patch=ch4_vars__grnd_ch4_cond_patch)
    cnstate_vars = _Record(downreg_patch=cnstate_vars__downreg_patch, rc14_atm_patch=cnstate_vars__rc14_atm_patch)
    if not hasattr(getattr(_columndatatype, 'col_ef', None), '__dict__'):
        _columndatatype.col_ef = _Record()
    _columndatatype.col_ef.htvp = col_ef__htvp
    if not hasattr(getattr(_columndatatype, 'col_es', None), '__dict__'):
        _columndatatype.col_es = _Record()
    _columndatatype.col_es.emg = col_es__emg
    _columndatatype.col_es.t_grnd = col_es__t_grnd
    _columndatatype.col_es.t_h2osfc = col_es__t_h2osfc
    _columndatatype.col_es.t_soisno = col_es__t_soisno
    _columndatatype.col_es.thv = col_es__thv
    if not hasattr(getattr(_columntype, 'col_pp', None), '__dict__'):
        _columntype.col_pp = _Record()
    _columntype.col_pp.dz = col_pp__dz
    _columntype.col_pp.snl = col_pp__snl
    _columntype.col_pp.z = col_pp__z
    if not hasattr(getattr(_columndatatype, 'col_wf', None), '__dict__'):
        _columndatatype.col_wf = _Record()
    _columndatatype.col_wf.qflx_rootsoi = col_wf__qflx_rootsoi
    if not hasattr(getattr(_columndatatype, 'col_ws', None), '__dict__'):
        _columndatatype.col_ws = _Record()
    _columndatatype.col_ws.dqgdt = col_ws__dqgdt
    _columndatatype.col_ws.frac_h2osfc = col_ws__frac_h2osfc
    _columndatatype.col_ws.frac_sno_eff = col_ws__frac_sno_eff
    _columndatatype.col_ws.h2osoi_ice = col_ws__h2osoi_ice
    _columndatatype.col_ws.h2osoi_liq = col_ws__h2osoi_liq
    _columndatatype.col_ws.h2osoi_liqvol = col_ws__h2osoi_liqvol
    _columndatatype.col_ws.h2osoi_vol = col_ws__h2osoi_vol
    _columndatatype.col_ws.qg = col_ws__qg
    _columndatatype.col_ws.qg_h2osfc = col_ws__qg_h2osfc
    _columndatatype.col_ws.qg_snow = col_ws__qg_snow
    _columndatatype.col_ws.qg_soil = col_ws__qg_soil
    _columndatatype.col_ws.snow_depth = col_ws__snow_depth
    energyflux_vars = _Record(bsha_patch=energyflux_vars__bsha_patch, bsun_patch=energyflux_vars__bsun_patch, btran2_patch=energyflux_vars__btran2_patch, btran_patch=energyflux_vars__btran_patch, canopy_cond_patch=energyflux_vars__canopy_cond_patch, rresis_patch=energyflux_vars__rresis_patch)
    frictionvel_vars = _Record(forc_hgt_q_patch=frictionvel_vars__forc_hgt_q_patch, forc_hgt_t_patch=frictionvel_vars__forc_hgt_t_patch, forc_hgt_u_patch=frictionvel_vars__forc_hgt_u_patch, fv_patch=frictionvel_vars__fv_patch, num_iter_patch=frictionvel_vars__num_iter_patch, obu_patch=frictionvel_vars__obu_patch, qaf_patch=frictionvel_vars__qaf_patch, rah_above_patch=frictionvel_vars__rah_above_patch, ram1_patch=frictionvel_vars__ram1_patch, raw_below_patch=frictionvel_vars__raw_below_patch, rb1_patch=frictionvel_vars__rb1_patch, taf_patch=frictionvel_vars__taf_patch, u10_elm_patch=frictionvel_vars__u10_elm_patch, u10_patch=frictionvel_vars__u10_patch, u10_with_gusts_elm_patch=frictionvel_vars__u10_with_gusts_elm_patch, uaf_patch=frictionvel_vars__uaf_patch, um_patch=frictionvel_vars__um_patch, ustar_patch=frictionvel_vars__ustar_patch, va_patch=frictionvel_vars__va_patch, vds_patch=frictionvel_vars__vds_patch, vpd_patch=frictionvel_vars__vpd_patch, z0hv_patch=frictionvel_vars__z0hv_patch, z0mg_col=frictionvel_vars__z0mg_col, z0mv_patch=frictionvel_vars__z0mv_patch, z0qv_patch=frictionvel_vars__z0qv_patch, zeta_patch=frictionvel_vars__zeta_patch)
    if not hasattr(getattr(_gridcelltype, 'grc_pp', None), '__dict__'):
        _gridcelltype.grc_pp = _Record()
    _gridcelltype.grc_pp.dayl = grc_pp__dayl
    _gridcelltype.grc_pp.londeg = grc_pp__londeg
    _gridcelltype.grc_pp.max_dayl = grc_pp__max_dayl
    _gridcelltype.grc_pp.slope_deg = grc_pp__slope_deg
    if not hasattr(getattr(_landunittype, 'lun_pp', None), '__dict__'):
        _landunittype.lun_pp = _Record()
    _landunittype.lun_pp.gridcell = lun_pp__gridcell
    _landunittype.lun_pp.itype = lun_pp__itype
    _landunittype.lun_pp.lakpoi = lun_pp__lakpoi
    _landunittype.lun_pp.pftf = lun_pp__pftf
    _landunittype.lun_pp.pfti = lun_pp__pfti
    if not hasattr(getattr(_photosynthesismod, 'params_inst', None), '__dict__'):
        _photosynthesismod.params_inst = _Record()
    _photosynthesismod.params_inst.ck = params_inst__ck
    _photosynthesismod.params_inst.kmax = params_inst__kmax
    _photosynthesismod.params_inst.krmax = params_inst__krmax
    _photosynthesismod.params_inst.psi50 = params_inst__psi50
    if not hasattr(getattr(_sharedparamsmod, 'paramsshareinst', None), '__dict__'):
        _sharedparamsmod.paramsshareinst = _Record()
    _sharedparamsmod.paramsshareinst.q10_mr = paramsshareinst__q10_mr
    photosyns_vars = _Record(ac_patch=photosyns_vars__ac_patch, ac_phs_patch=photosyns_vars__ac_phs_patch, ag_patch=photosyns_vars__ag_patch, ag_phs_patch=photosyns_vars__ag_phs_patch, aj_patch=photosyns_vars__aj_patch, aj_phs_patch=photosyns_vars__aj_phs_patch, alphapsnsha_patch=photosyns_vars__alphapsnsha_patch, alphapsnsun_patch=photosyns_vars__alphapsnsun_patch, an_patch=photosyns_vars__an_patch, an_sha_patch=photosyns_vars__an_sha_patch, an_sun_patch=photosyns_vars__an_sun_patch, ap_patch=photosyns_vars__ap_patch, ap_phs_patch=photosyns_vars__ap_phs_patch, bbb_patch=photosyns_vars__bbb_patch, c13_psnsha_patch=photosyns_vars__c13_psnsha_patch, c13_psnsun_patch=photosyns_vars__c13_psnsun_patch, c14_psnsha_patch=photosyns_vars__c14_psnsha_patch, c14_psnsun_patch=photosyns_vars__c14_psnsun_patch, c3flag_patch=photosyns_vars__c3flag_patch, cisha_z_patch=photosyns_vars__cisha_z_patch, cisun_z_patch=photosyns_vars__cisun_z_patch, cp_patch=photosyns_vars__cp_patch, fpsn_patch=photosyns_vars__fpsn_patch, fpsn_wc_patch=photosyns_vars__fpsn_wc_patch, fpsn_wj_patch=photosyns_vars__fpsn_wj_patch, fpsn_wp_patch=photosyns_vars__fpsn_wp_patch, gb_mol_patch=photosyns_vars__gb_mol_patch, gs_mol_patch=photosyns_vars__gs_mol_patch, gs_mol_sha_patch=photosyns_vars__gs_mol_sha_patch, gs_mol_sun_patch=photosyns_vars__gs_mol_sun_patch, kc_patch=photosyns_vars__kc_patch, ko_patch=photosyns_vars__ko_patch, kp_z_patch=photosyns_vars__kp_z_patch, kp_z_phs_patch=photosyns_vars__kp_z_phs_patch, lmrsha_patch=photosyns_vars__lmrsha_patch, lmrsha_z_patch=photosyns_vars__lmrsha_z_patch, lmrsun_patch=photosyns_vars__lmrsun_patch, lmrsun_z_patch=photosyns_vars__lmrsun_z_patch, mbb_patch=photosyns_vars__mbb_patch, psnsha_patch=photosyns_vars__psnsha_patch, psnsha_wc_patch=photosyns_vars__psnsha_wc_patch, psnsha_wj_patch=photosyns_vars__psnsha_wj_patch, psnsha_wp_patch=photosyns_vars__psnsha_wp_patch, psnsha_z_patch=photosyns_vars__psnsha_z_patch, psnsun_patch=photosyns_vars__psnsun_patch, psnsun_wc_patch=photosyns_vars__psnsun_wc_patch, psnsun_wj_patch=photosyns_vars__psnsun_wj_patch, psnsun_wp_patch=photosyns_vars__psnsun_wp_patch, psnsun_z_patch=photosyns_vars__psnsun_z_patch, qe_patch=photosyns_vars__qe_patch, rc13_canair_patch=photosyns_vars__rc13_canair_patch, rc13_psnsha_patch=photosyns_vars__rc13_psnsha_patch, rc13_psnsun_patch=photosyns_vars__rc13_psnsun_patch, rh_leaf_patch=photosyns_vars__rh_leaf_patch, rssha_patch=photosyns_vars__rssha_patch, rssha_z_patch=photosyns_vars__rssha_z_patch, rssun_patch=photosyns_vars__rssun_patch, rssun_z_patch=photosyns_vars__rssun_z_patch, theta_cj_patch=photosyns_vars__theta_cj_patch, tpu_z_patch=photosyns_vars__tpu_z_patch, tpu_z_phs_patch=photosyns_vars__tpu_z_phs_patch, vcmax25_top_patch=photosyns_vars__vcmax25_top_patch, vcmax_z_patch=photosyns_vars__vcmax_z_patch, vcmax_z_phs_patch=photosyns_vars__vcmax_z_phs_patch)
    soilstate_vars = _Record(bsw_col=soilstate_vars__bsw_col, eff_porosity_col=soilstate_vars__eff_porosity_col, hk_l_col=soilstate_vars__hk_l_col, hksat_col=soilstate_vars__hksat_col, k_soil_root_patch=soilstate_vars__k_soil_root_patch, root_conductance_patch=soilstate_vars__root_conductance_patch, rootfr_patch=soilstate_vars__rootfr_patch, rootr_patch=soilstate_vars__rootr_patch, smp_l_col=soilstate_vars__smp_l_col, soil_conductance_patch=soilstate_vars__soil_conductance_patch, soilbeta_col=soilstate_vars__soilbeta_col, sucsat_col=soilstate_vars__sucsat_col, watdry_col=soilstate_vars__watdry_col, watopt_col=soilstate_vars__watopt_col, watsat_col=soilstate_vars__watsat_col)
    solarabs_vars = _Record(parsha_z_patch=solarabs_vars__parsha_z_patch, parsun_z_patch=solarabs_vars__parsun_z_patch, sabv_patch=solarabs_vars__sabv_patch)
    surfalb_vars = _Record(nrad_patch=surfalb_vars__nrad_patch, tlai_z_patch=surfalb_vars__tlai_z_patch, vcmaxcintsha_patch=surfalb_vars__vcmaxcintsha_patch, vcmaxcintsun_patch=surfalb_vars__vcmaxcintsun_patch)
    if not hasattr(getattr(_topounitdatatype, 'top_af', None), '__dict__'):
        _topounitdatatype.top_af = _Record()
    _topounitdatatype.top_af.lwrad = top_af__lwrad
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pbot = top_as__pbot
    _topounitdatatype.top_as.pc13o2bot = top_as__pc13o2bot
    _topounitdatatype.top_as.pco2bot = top_as__pco2bot
    _topounitdatatype.top_as.po2bot = top_as__po2bot
    _topounitdatatype.top_as.qbot = top_as__qbot
    _topounitdatatype.top_as.rhobot = top_as__rhobot
    _topounitdatatype.top_as.tau_est = top_as__tau_est
    _topounitdatatype.top_as.tbot = top_as__tbot
    _topounitdatatype.top_as.thbot = top_as__thbot
    _topounitdatatype.top_as.ubot = top_as__ubot
    _topounitdatatype.top_as.ugust = top_as__ugust
    _topounitdatatype.top_as.vbot = top_as__vbot
    _topounitdatatype.top_as.wsresp = top_as__wsresp
    if not hasattr(getattr(_topounittype, 'top_pp', None), '__dict__'):
        _topounittype.top_pp = _Record()
    _topounittype.top_pp.topo_grc_ind = top_pp__topo_grc_ind
    if not hasattr(getattr(_vegetationdatatype, 'veg_ef', None), '__dict__'):
        _vegetationdatatype.veg_ef = _Record()
    _vegetationdatatype.veg_ef.cgrnd = veg_ef__cgrnd
    _vegetationdatatype.veg_ef.cgrndl = veg_ef__cgrndl
    _vegetationdatatype.veg_ef.cgrnds = veg_ef__cgrnds
    _vegetationdatatype.veg_ef.dlrad = veg_ef__dlrad
    _vegetationdatatype.veg_ef.eflx_sh_grnd = veg_ef__eflx_sh_grnd
    _vegetationdatatype.veg_ef.eflx_sh_h2osfc = veg_ef__eflx_sh_h2osfc
    _vegetationdatatype.veg_ef.eflx_sh_snow = veg_ef__eflx_sh_snow
    _vegetationdatatype.veg_ef.eflx_sh_soil = veg_ef__eflx_sh_soil
    _vegetationdatatype.veg_ef.eflx_sh_veg = veg_ef__eflx_sh_veg
    _vegetationdatatype.veg_ef.taux = veg_ef__taux
    _vegetationdatatype.veg_ef.tauy = veg_ef__tauy
    _vegetationdatatype.veg_ef.ulrad = veg_ef__ulrad
    if not hasattr(getattr(_vegetationdatatype, 'veg_es', None), '__dict__'):
        _vegetationdatatype.veg_es = _Record()
    _vegetationdatatype.veg_es.emv = veg_es__emv
    _vegetationdatatype.veg_es.t_a10 = veg_es__t_a10
    _vegetationdatatype.veg_es.t_ref2m = veg_es__t_ref2m
    _vegetationdatatype.veg_es.t_ref2m_r = veg_es__t_ref2m_r
    _vegetationdatatype.veg_es.t_veg = veg_es__t_veg
    _vegetationdatatype.veg_es.thm = veg_es__thm
    if not hasattr(getattr(_vegetationdatatype, 'veg_ns', None), '__dict__'):
        _vegetationdatatype.veg_ns = _Record()
    _vegetationdatatype.veg_ns.leafn = veg_ns__leafn
    _vegetationdatatype.veg_ns.leafn_storage = veg_ns__leafn_storage
    _vegetationdatatype.veg_ns.leafn_xfer = veg_ns__leafn_xfer
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.active = veg_pp__active
    _vegetationtype.veg_pp.column = veg_pp__column
    _vegetationtype.veg_pp.gridcell = veg_pp__gridcell
    _vegetationtype.veg_pp.is_fates = veg_pp__is_fates
    _vegetationtype.veg_pp.is_on_crop_col = veg_pp__is_on_crop_col
    _vegetationtype.veg_pp.is_on_soil_col = veg_pp__is_on_soil_col
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.landunit = veg_pp__landunit
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    if not hasattr(getattr(_vegetationdatatype, 'veg_ps', None), '__dict__'):
        _vegetationdatatype.veg_ps = _Record()
    _vegetationdatatype.veg_ps.leafp = veg_ps__leafp
    _vegetationdatatype.veg_ps.leafp_storage = veg_ps__leafp_storage
    _vegetationdatatype.veg_ps.leafp_xfer = veg_ps__leafp_xfer
    if not hasattr(getattr(_vegetationpropertiestype, 'veg_vp', None), '__dict__'):
        _vegetationpropertiestype.veg_vp = _Record()
    _vegetationpropertiestype.veg_vp.act25 = veg_vp__act25
    _vegetationpropertiestype.veg_vp.bbbopt = veg_vp__bbbopt
    _vegetationpropertiestype.veg_vp.c3psn = veg_vp__c3psn
    _vegetationpropertiestype.veg_vp.cpha = veg_vp__cpha
    _vegetationpropertiestype.veg_vp.croot_stem = veg_vp__croot_stem
    _vegetationpropertiestype.veg_vp.dleaf = veg_vp__dleaf
    _vegetationpropertiestype.veg_vp.flnr = veg_vp__flnr
    _vegetationpropertiestype.veg_vp.fnitr = veg_vp__fnitr
    _vegetationpropertiestype.veg_vp.fnr = veg_vp__fnr
    _vegetationpropertiestype.veg_vp.froot_leaf = veg_vp__froot_leaf
    _vegetationpropertiestype.veg_vp.i_vc = veg_vp__i_vc
    _vegetationpropertiestype.veg_vp.jmaxha = veg_vp__jmaxha
    _vegetationpropertiestype.veg_vp.jmaxhd = veg_vp__jmaxhd
    _vegetationpropertiestype.veg_vp.kcha = veg_vp__kcha
    _vegetationpropertiestype.veg_vp.koha = veg_vp__koha
    _vegetationpropertiestype.veg_vp.leafcn = veg_vp__leafcn
    _vegetationpropertiestype.veg_vp.lmrha = veg_vp__lmrha
    _vegetationpropertiestype.veg_vp.lmrhd = veg_vp__lmrhd
    _vegetationpropertiestype.veg_vp.lmrse = veg_vp__lmrse
    _vegetationpropertiestype.veg_vp.mbbopt = veg_vp__mbbopt
    _vegetationpropertiestype.veg_vp.qe = veg_vp__qe
    _vegetationpropertiestype.veg_vp.root_density = veg_vp__root_density
    _vegetationpropertiestype.veg_vp.root_radius = veg_vp__root_radius
    _vegetationpropertiestype.veg_vp.s_vc = veg_vp__s_vc
    _vegetationpropertiestype.veg_vp.slatop = veg_vp__slatop
    _vegetationpropertiestype.veg_vp.smpsc = veg_vp__smpsc
    _vegetationpropertiestype.veg_vp.smpso = veg_vp__smpso
    _vegetationpropertiestype.veg_vp.stem_leaf = veg_vp__stem_leaf
    _vegetationpropertiestype.veg_vp.tc_stress = veg_vp__tc_stress
    _vegetationpropertiestype.veg_vp.theta_cj = veg_vp__theta_cj
    _vegetationpropertiestype.veg_vp.tpuha = veg_vp__tpuha
    _vegetationpropertiestype.veg_vp.tpuhd = veg_vp__tpuhd
    _vegetationpropertiestype.veg_vp.vcmaxha = veg_vp__vcmaxha
    _vegetationpropertiestype.veg_vp.vcmaxhd = veg_vp__vcmaxhd
    if not hasattr(getattr(_vegetationdatatype, 'veg_wf', None), '__dict__'):
        _vegetationdatatype.veg_wf = _Record()
    _vegetationdatatype.veg_wf.irrig_rate = veg_wf__irrig_rate
    _vegetationdatatype.veg_wf.n_irrig_steps_left = veg_wf__n_irrig_steps_left
    _vegetationdatatype.veg_wf.qflx_ev_h2osfc = veg_wf__qflx_ev_h2osfc
    _vegetationdatatype.veg_wf.qflx_ev_snow = veg_wf__qflx_ev_snow
    _vegetationdatatype.veg_wf.qflx_ev_soil = veg_wf__qflx_ev_soil
    _vegetationdatatype.veg_wf.qflx_evap_soi = veg_wf__qflx_evap_soi
    _vegetationdatatype.veg_wf.qflx_evap_veg = veg_wf__qflx_evap_veg
    _vegetationdatatype.veg_wf.qflx_tran_veg = veg_wf__qflx_tran_veg
    if not hasattr(getattr(_vegetationdatatype, 'veg_ws', None), '__dict__'):
        _vegetationdatatype.veg_ws = _Record()
    _vegetationdatatype.veg_ws.fdry = veg_ws__fdry
    _vegetationdatatype.veg_ws.fwet = veg_ws__fwet
    _vegetationdatatype.veg_ws.h2ocan = veg_ws__h2ocan
    _vegetationdatatype.veg_ws.q_ref2m = veg_ws__q_ref2m
    _vegetationdatatype.veg_ws.rh_af = veg_ws__rh_af
    _vegetationdatatype.veg_ws.rh_ref2m = veg_ws__rh_ref2m
    _vegetationdatatype.veg_ws.rh_ref2m_r = veg_ws__rh_ref2m_r
    atm2lnd_vars = _Record()
    _soilmoiststressmod.init_root_moist_stress()
    _surfaceresistancemod.init_soil_stress()
    _allocationmod.nu_com_leaf_physiology = allocationmod__nu_com_leaf_physiology
    _canopystatetype.perchroot = canopystatetype__perchroot
    _canopystatetype.perchroot_alt = canopystatetype__perchroot_alt
    _elm_varcon.alpha_aero = elm_varcon__alpha_aero
    _elm_varcon.cpair = elm_varcon__cpair
    _elm_varcon.csoilc = elm_varcon__csoilc
    _elm_varcon.denh2o = elm_varcon__denh2o
    _elm_varcon.denice = elm_varcon__denice
    _elm_varcon.grav = elm_varcon__grav
    _elm_varcon.hvap = elm_varcon__hvap
    _elm_varcon.rgas = elm_varcon__rgas
    _elm_varcon.rpi = elm_varcon__rpi
    _elm_varcon.sb = elm_varcon__sb
    _elm_varcon.tlsai_crit = elm_varcon__tlsai_crit
    _elm_varcon.vkc = elm_varcon__vkc
    _elm_varctl.carbon_only = elm_varctl__carbon_only
    _elm_varctl.carbonnitrogen_only = elm_varctl__carbonnitrogen_only
    _elm_varctl.carbonphosphorus_only = elm_varctl__carbonphosphorus_only
    _elm_varctl.use_c13 = elm_varctl__use_c13
    _elm_varctl.use_c14 = elm_varctl__use_c14
    _elm_varctl.use_cn = elm_varctl__use_cn
    _elm_varctl.use_fates = elm_varctl__use_fates
    _elm_varctl.use_finetop_rad = elm_varctl__use_finetop_rad
    _elm_varctl.use_hydrstress = elm_varctl__use_hydrstress
    _elm_varctl.use_lch4 = elm_varctl__use_lch4
    _elm_varpar.mxpft = elm_varpar__mxpft
    _elm_varpar.mxpft_nc = elm_varpar__mxpft_nc
    _elm_varpar.nlevgrnd = elm_varpar__nlevgrnd
    _elm_varpar.nlevsno = elm_varpar__nlevsno
    _elm_varpar.nlevsoi = elm_varpar__nlevsoi
    _elm_varpar.numpft = elm_varpar__numpft
    _elm_varsur.firrig = elm_varsur__firrig
    _frictionvelocitymod.atm_gustiness = frictionvelocitymod__atm_gustiness
    _frictionvelocitymod.force_land_gustiness = frictionvelocitymod__force_land_gustiness
    _frictionvelocitymod.implicit_stress = frictionvelocitymod__implicit_stress
    _pftvarcon.crop = pftvarcon__crop
    _pftvarcon.irrigated = pftvarcon__irrigated
    _pftvarcon.jmax_np1 = pftvarcon__jmax_np1
    _pftvarcon.jmax_np2 = pftvarcon__jmax_np2
    _pftvarcon.jmax_np3 = pftvarcon__jmax_np3
    _pftvarcon.nfixer = pftvarcon__nfixer
    _pftvarcon.noveg = pftvarcon__noveg
    _pftvarcon.vcmax_np1 = pftvarcon__vcmax_np1
    _pftvarcon.vcmax_np2 = pftvarcon__vcmax_np2
    _pftvarcon.vcmax_np3 = pftvarcon__vcmax_np3
    _pftvarcon.vcmax_np4 = pftvarcon__vcmax_np4
    _timeinfomod.dtime_mod = timeinfomod__dtime_mod
    _timeinfomod.nstep_mod = timeinfomod__nstep_mod
    _timeinfomod.secs_curr = timeinfomod__secs_curr
    _topounit_varcon.max_topounits = topounit_varcon__max_topounits
    _elm_time_manager._answers['get_step_size'] = elm_time_manager__get_step_size
    _out = canopyfluxes(bounds=bounds, num_nolakeurbanp=num_nolakeurbanp, filter_nolakeurbanp=filter_nolakeurbanp, atm2lnd_vars=atm2lnd_vars, canopystate_vars=canopystate_vars, cnstate_vars=cnstate_vars, energyflux_vars=energyflux_vars, frictionvel_vars=frictionvel_vars, soilstate_vars=soilstate_vars, solarabs_vars=solarabs_vars, surfalb_vars=surfalb_vars, ch4_vars=ch4_vars, photosyns_vars=photosyns_vars)
    atm2lnd_vars_, canopystate_vars_, cnstate_vars_, energyflux_vars_, frictionvel_vars_, soilstate_vars_, solarabs_vars_, surfalb_vars_, ch4_vars_, photosyns_vars_, = _out
    canopystate_vars__displa_patch = canopystate_vars.displa_patch
    canopystate_vars__dleaf_patch = canopystate_vars.dleaf_patch
    canopystate_vars__lbl_rsc_h2o_patch = canopystate_vars.lbl_rsc_h2o_patch
    canopystate_vars__vegwp_patch = canopystate_vars.vegwp_patch
    ch4_vars__grnd_ch4_cond_patch = ch4_vars.grnd_ch4_cond_patch
    energyflux_vars__btran2_patch = energyflux_vars.btran2_patch
    energyflux_vars__btran_patch = energyflux_vars.btran_patch
    energyflux_vars__canopy_cond_patch = energyflux_vars.canopy_cond_patch
    energyflux_vars__rresis_patch = energyflux_vars.rresis_patch
    frictionvel_vars__fv_patch = frictionvel_vars.fv_patch
    frictionvel_vars__num_iter_patch = frictionvel_vars.num_iter_patch
    frictionvel_vars__obu_patch = frictionvel_vars.obu_patch
    frictionvel_vars__qaf_patch = frictionvel_vars.qaf_patch
    frictionvel_vars__rah_above_patch = frictionvel_vars.rah_above_patch
    frictionvel_vars__ram1_patch = frictionvel_vars.ram1_patch
    frictionvel_vars__raw_below_patch = frictionvel_vars.raw_below_patch
    frictionvel_vars__rb1_patch = frictionvel_vars.rb1_patch
    frictionvel_vars__taf_patch = frictionvel_vars.taf_patch
    frictionvel_vars__u10_elm_patch = frictionvel_vars.u10_elm_patch
    frictionvel_vars__u10_patch = frictionvel_vars.u10_patch
    frictionvel_vars__u10_with_gusts_elm_patch = frictionvel_vars.u10_with_gusts_elm_patch
    frictionvel_vars__uaf_patch = frictionvel_vars.uaf_patch
    frictionvel_vars__um_patch = frictionvel_vars.um_patch
    frictionvel_vars__ustar_patch = frictionvel_vars.ustar_patch
    frictionvel_vars__va_patch = frictionvel_vars.va_patch
    frictionvel_vars__vds_patch = frictionvel_vars.vds_patch
    frictionvel_vars__vpd_patch = frictionvel_vars.vpd_patch
    frictionvel_vars__z0hv_patch = frictionvel_vars.z0hv_patch
    frictionvel_vars__z0mv_patch = frictionvel_vars.z0mv_patch
    frictionvel_vars__z0qv_patch = frictionvel_vars.z0qv_patch
    frictionvel_vars__zeta_patch = frictionvel_vars.zeta_patch
    photosyns_vars__ac_patch = photosyns_vars.ac_patch
    photosyns_vars__ac_phs_patch = photosyns_vars.ac_phs_patch
    photosyns_vars__ag_patch = photosyns_vars.ag_patch
    photosyns_vars__ag_phs_patch = photosyns_vars.ag_phs_patch
    photosyns_vars__aj_patch = photosyns_vars.aj_patch
    photosyns_vars__aj_phs_patch = photosyns_vars.aj_phs_patch
    photosyns_vars__alphapsnsha_patch = photosyns_vars.alphapsnsha_patch
    photosyns_vars__alphapsnsun_patch = photosyns_vars.alphapsnsun_patch
    photosyns_vars__an_patch = photosyns_vars.an_patch
    photosyns_vars__an_sha_patch = photosyns_vars.an_sha_patch
    photosyns_vars__an_sun_patch = photosyns_vars.an_sun_patch
    photosyns_vars__ap_patch = photosyns_vars.ap_patch
    photosyns_vars__ap_phs_patch = photosyns_vars.ap_phs_patch
    photosyns_vars__bbb_patch = photosyns_vars.bbb_patch
    photosyns_vars__c13_psnsha_patch = photosyns_vars.c13_psnsha_patch
    photosyns_vars__c13_psnsun_patch = photosyns_vars.c13_psnsun_patch
    photosyns_vars__c14_psnsha_patch = photosyns_vars.c14_psnsha_patch
    photosyns_vars__c14_psnsun_patch = photosyns_vars.c14_psnsun_patch
    photosyns_vars__c3flag_patch = photosyns_vars.c3flag_patch
    photosyns_vars__cisha_z_patch = photosyns_vars.cisha_z_patch
    photosyns_vars__cisun_z_patch = photosyns_vars.cisun_z_patch
    photosyns_vars__cp_patch = photosyns_vars.cp_patch
    photosyns_vars__fpsn_patch = photosyns_vars.fpsn_patch
    photosyns_vars__fpsn_wc_patch = photosyns_vars.fpsn_wc_patch
    photosyns_vars__fpsn_wj_patch = photosyns_vars.fpsn_wj_patch
    photosyns_vars__fpsn_wp_patch = photosyns_vars.fpsn_wp_patch
    photosyns_vars__gb_mol_patch = photosyns_vars.gb_mol_patch
    photosyns_vars__gs_mol_patch = photosyns_vars.gs_mol_patch
    photosyns_vars__gs_mol_sha_patch = photosyns_vars.gs_mol_sha_patch
    photosyns_vars__gs_mol_sun_patch = photosyns_vars.gs_mol_sun_patch
    photosyns_vars__kc_patch = photosyns_vars.kc_patch
    photosyns_vars__ko_patch = photosyns_vars.ko_patch
    photosyns_vars__kp_z_patch = photosyns_vars.kp_z_patch
    photosyns_vars__kp_z_phs_patch = photosyns_vars.kp_z_phs_patch
    photosyns_vars__lmrsha_patch = photosyns_vars.lmrsha_patch
    photosyns_vars__lmrsha_z_patch = photosyns_vars.lmrsha_z_patch
    photosyns_vars__lmrsun_patch = photosyns_vars.lmrsun_patch
    photosyns_vars__lmrsun_z_patch = photosyns_vars.lmrsun_z_patch
    photosyns_vars__mbb_patch = photosyns_vars.mbb_patch
    photosyns_vars__psnsha_patch = photosyns_vars.psnsha_patch
    photosyns_vars__psnsha_wc_patch = photosyns_vars.psnsha_wc_patch
    photosyns_vars__psnsha_wj_patch = photosyns_vars.psnsha_wj_patch
    photosyns_vars__psnsha_wp_patch = photosyns_vars.psnsha_wp_patch
    photosyns_vars__psnsha_z_patch = photosyns_vars.psnsha_z_patch
    photosyns_vars__psnsun_patch = photosyns_vars.psnsun_patch
    photosyns_vars__psnsun_wc_patch = photosyns_vars.psnsun_wc_patch
    photosyns_vars__psnsun_wj_patch = photosyns_vars.psnsun_wj_patch
    photosyns_vars__psnsun_wp_patch = photosyns_vars.psnsun_wp_patch
    photosyns_vars__psnsun_z_patch = photosyns_vars.psnsun_z_patch
    photosyns_vars__qe_patch = photosyns_vars.qe_patch
    photosyns_vars__rc13_canair_patch = photosyns_vars.rc13_canair_patch
    photosyns_vars__rc13_psnsha_patch = photosyns_vars.rc13_psnsha_patch
    photosyns_vars__rc13_psnsun_patch = photosyns_vars.rc13_psnsun_patch
    photosyns_vars__rh_leaf_patch = photosyns_vars.rh_leaf_patch
    photosyns_vars__rssha_patch = photosyns_vars.rssha_patch
    photosyns_vars__rssha_z_patch = photosyns_vars.rssha_z_patch
    photosyns_vars__rssun_patch = photosyns_vars.rssun_patch
    photosyns_vars__rssun_z_patch = photosyns_vars.rssun_z_patch
    photosyns_vars__theta_cj_patch = photosyns_vars.theta_cj_patch
    photosyns_vars__tpu_z_patch = photosyns_vars.tpu_z_patch
    photosyns_vars__tpu_z_phs_patch = photosyns_vars.tpu_z_phs_patch
    photosyns_vars__vcmax25_top_patch = photosyns_vars.vcmax25_top_patch
    photosyns_vars__vcmax_z_patch = photosyns_vars.vcmax_z_patch
    photosyns_vars__vcmax_z_phs_patch = photosyns_vars.vcmax_z_phs_patch
    soilstate_vars__eff_porosity_col = soilstate_vars.eff_porosity_col
    soilstate_vars__k_soil_root_patch = soilstate_vars.k_soil_root_patch
    soilstate_vars__root_conductance_patch = soilstate_vars.root_conductance_patch
    soilstate_vars__rootr_patch = soilstate_vars.rootr_patch
    soilstate_vars__soil_conductance_patch = soilstate_vars.soil_conductance_patch
    canopystatetype__perchroot = _canopystatetype.perchroot
    canopystatetype__perchroot_alt = _canopystatetype.perchroot_alt
    return canopystate_vars__displa_patch, canopystate_vars__dleaf_patch, canopystate_vars__lbl_rsc_h2o_patch, canopystate_vars__vegwp_patch, ch4_vars__grnd_ch4_cond_patch, col_ws__h2osoi_liqvol, energyflux_vars__btran2_patch, energyflux_vars__btran_patch, energyflux_vars__canopy_cond_patch, energyflux_vars__rresis_patch, frictionvel_vars__fv_patch, frictionvel_vars__num_iter_patch, frictionvel_vars__obu_patch, frictionvel_vars__qaf_patch, frictionvel_vars__rah_above_patch, frictionvel_vars__ram1_patch, frictionvel_vars__raw_below_patch, frictionvel_vars__rb1_patch, frictionvel_vars__taf_patch, frictionvel_vars__u10_elm_patch, frictionvel_vars__u10_patch, frictionvel_vars__u10_with_gusts_elm_patch, frictionvel_vars__uaf_patch, frictionvel_vars__um_patch, frictionvel_vars__ustar_patch, frictionvel_vars__va_patch, frictionvel_vars__vds_patch, frictionvel_vars__vpd_patch, frictionvel_vars__z0hv_patch, frictionvel_vars__z0mv_patch, frictionvel_vars__z0qv_patch, frictionvel_vars__zeta_patch, photosyns_vars__ac_patch, photosyns_vars__ac_phs_patch, photosyns_vars__ag_patch, photosyns_vars__ag_phs_patch, photosyns_vars__aj_patch, photosyns_vars__aj_phs_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__an_patch, photosyns_vars__an_sha_patch, photosyns_vars__an_sun_patch, photosyns_vars__ap_patch, photosyns_vars__ap_phs_patch, photosyns_vars__bbb_patch, photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__c3flag_patch, photosyns_vars__cisha_z_patch, photosyns_vars__cisun_z_patch, photosyns_vars__cp_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__gb_mol_patch, photosyns_vars__gs_mol_patch, photosyns_vars__gs_mol_sha_patch, photosyns_vars__gs_mol_sun_patch, photosyns_vars__kc_patch, photosyns_vars__ko_patch, photosyns_vars__kp_z_patch, photosyns_vars__kp_z_phs_patch, photosyns_vars__lmrsha_patch, photosyns_vars__lmrsha_z_patch, photosyns_vars__lmrsun_patch, photosyns_vars__lmrsun_z_patch, photosyns_vars__mbb_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsha_z_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__psnsun_z_patch, photosyns_vars__qe_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch, photosyns_vars__rh_leaf_patch, photosyns_vars__rssha_patch, photosyns_vars__rssha_z_patch, photosyns_vars__rssun_patch, photosyns_vars__rssun_z_patch, photosyns_vars__theta_cj_patch, photosyns_vars__tpu_z_patch, photosyns_vars__tpu_z_phs_patch, photosyns_vars__vcmax25_top_patch, photosyns_vars__vcmax_z_patch, photosyns_vars__vcmax_z_phs_patch, soilstate_vars__eff_porosity_col, soilstate_vars__k_soil_root_patch, soilstate_vars__root_conductance_patch, soilstate_vars__rootr_patch, soilstate_vars__soil_conductance_patch, veg_ef__cgrnd, veg_ef__cgrndl, veg_ef__cgrnds, veg_ef__dlrad, veg_ef__eflx_sh_grnd, veg_ef__eflx_sh_h2osfc, veg_ef__eflx_sh_snow, veg_ef__eflx_sh_soil, veg_ef__eflx_sh_veg, veg_ef__taux, veg_ef__tauy, veg_ef__ulrad, veg_es__t_ref2m, veg_es__t_ref2m_r, veg_es__t_veg, veg_wf__irrig_rate, veg_wf__n_irrig_steps_left, veg_wf__qflx_ev_h2osfc, veg_wf__qflx_ev_snow, veg_wf__qflx_ev_soil, veg_wf__qflx_evap_soi, veg_wf__qflx_evap_veg, veg_wf__qflx_tran_veg, veg_ws__h2ocan, veg_ws__q_ref2m, veg_ws__rh_af, veg_ws__rh_ref2m, veg_ws__rh_ref2m_r, canopystatetype__perchroot, canopystatetype__perchroot_alt

_SIGNATURES.update({
    'canopyfluxes_flat': {'kind': 'subroutine', 'args': [{'name': 'num_nolakeurbanp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filter_nolakeurbanp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'canopystate_vars__altmax_indx_col', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__altmax_lastyear_indx_col', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__displa_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__dleaf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__elai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__esai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__frac_veg_nosno_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__htop_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__laisha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__laisha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'canopystate_vars__laisun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__laisun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'canopystate_vars__lbl_rsc_h2o_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__tlai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__tsai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__vegwp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '4'}]}, {'name': 'ch4_vars__grnd_ch4_cond_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'cnstate_vars__downreg_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'cnstate_vars__rc14_atm_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ef__htvp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__emg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_grnd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_es__t_soisno', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_es__thv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__dz', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_pp__snl', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_pp__z', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_wf__qflx_rootsoi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'col_ws__dqgdt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__frac_h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__frac_sno_eff', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__h2osoi_ice', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_ws__h2osoi_liq', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_ws__h2osoi_liqvol', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_ws__h2osoi_vol', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'col_ws__qg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__qg_h2osfc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__qg_snow', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__qg_soil', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'col_ws__snow_depth', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__bsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__bsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__btran2_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__btran_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__canopy_cond_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'energyflux_vars__rresis_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'frictionvel_vars__forc_hgt_q_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__forc_hgt_t_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__forc_hgt_u_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__fv_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__num_iter_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__obu_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__qaf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__rah_above_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__ram1_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__raw_below_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__rb1_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__taf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__u10_elm_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__u10_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__u10_with_gusts_elm_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__uaf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__um_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__ustar_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__va_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__vds_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__vpd_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__z0hv_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__z0mg_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__z0mv_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__z0qv_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'frictionvel_vars__zeta_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__dayl', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__londeg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__max_dayl', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'grc_pp__slope_deg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__lakpoi', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__pftf', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'lun_pp__pfti', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'params_inst__ck', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'params_inst__kmax', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'params_inst__krmax', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft)) - (0) + 1'}]}, {'name': 'params_inst__psi50', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'paramsshareinst__q10_mr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'photosyns_vars__ac_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ac_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ag_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ag_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__aj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__aj_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__an_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__an_sha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__an_sun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ap_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ap_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__bbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c3flag_patch', 'dtype': 'bool', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__cisha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__cisun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__cp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__gb_mol_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__gs_mol_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__gs_mol_sha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__gs_mol_sun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__kc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__ko_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__kp_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__kp_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__lmrsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__lmrsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__lmrsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__lmrsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__mbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__qe_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_canair_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rh_leaf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__rssun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__theta_cj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__tpu_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__tpu_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__vcmax25_top_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__vcmax_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__vcmax_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'soilstate_vars__bsw_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__eff_porosity_col', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__hk_l_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__hksat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__k_soil_root_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_vars__root_conductance_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_vars__rootfr_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__rootr_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__smp_l_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__soil_conductance_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_vars__soilbeta_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'soilstate_vars__sucsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__watdry_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__watopt_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_vars__watsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'solarabs_vars__parsha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__parsun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__sabv_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_vars__nrad_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_vars__tlai_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_vars__vcmaxcintsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_vars__vcmaxcintsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_af__lwrad', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pc13o2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pco2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__po2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__qbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__rhobot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__tau_est', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__tbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__thbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__ubot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__ugust', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__vbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__wsresp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_pp__topo_grc_ind', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__cgrnd', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__cgrndl', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__cgrnds', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__dlrad', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__eflx_sh_grnd', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__eflx_sh_h2osfc', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__eflx_sh_snow', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__eflx_sh_soil', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__eflx_sh_veg', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__taux', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__tauy', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ef__ulrad', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__emv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_a10', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_ref2m', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_ref2m_r', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_veg', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__thm', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__active', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_fates', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_on_crop_col', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__is_on_soil_col', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__landunit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_vp__act25', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__bbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__c3psn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__cpha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__croot_stem', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__dleaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__flnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnitr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__froot_leaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__i_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__kcha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__koha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__leafcn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrse', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__mbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__qe', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__root_density', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__root_radius', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__s_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__slatop', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__smpsc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__smpso', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__stem_leaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tc_stress', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'veg_vp__theta_cj', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_wf__irrig_rate', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__n_irrig_steps_left', 'dtype': 'int32', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_ev_h2osfc', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_ev_snow', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_ev_soil', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_evap_soi', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_evap_veg', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_wf__qflx_tran_veg', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__fdry', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__fwet', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__h2ocan', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__q_ref2m', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__rh_af', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__rh_ref2m', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__rh_ref2m_r', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'allocationmod__nu_com_leaf_physiology', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'canopystatetype__perchroot', 'dtype': 'bool', 'intent': 'INOUT', 'optional': False, 'dims': None}, {'name': 'canopystatetype__perchroot_alt', 'dtype': 'bool', 'intent': 'INOUT', 'optional': False, 'dims': None}, {'name': 'elm_varcon__alpha_aero', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__cpair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__csoilc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__denh2o', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__denice', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__grav', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__hvap', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rgas', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rpi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__sb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__tlsai_crit', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__vkc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbon_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonnitrogen_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonphosphorus_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c13', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c14', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_cn', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_fates', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_finetop_rad', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_hydrstress', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_lch4', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft_nc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevgrnd', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsno', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsoi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__numpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varsur__firrig', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((np_) - (1) + 1)'}, {'lb': '1', 'ub': '((topounit_varcon__max_topounits) - (1) + 1)'}]}, {'name': 'frictionvelocitymod__atm_gustiness', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'frictionvelocitymod__force_land_gustiness', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'frictionvelocitymod__implicit_stress', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__crop', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__irrigated', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__jmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__nfixer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__noveg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__vcmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'timeinfomod__dtime_mod', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'timeinfomod__nstep_mod', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'timeinfomod__secs_curr', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'topounit_varcon__max_topounits', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_time_manager__get_step_size', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
})
