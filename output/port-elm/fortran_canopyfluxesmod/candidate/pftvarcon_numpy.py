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
    # B053 <- L450-L450
    raise NotImplementedError('getfil: procedure of a stubbed module, not ported')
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
                    _f_print(None, 'ERROR: Incorrect not-vegetated PFT flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
            elif (((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1):
                if ((nonvascular[(i) - (0)] >= 1) and ((((woody[(i) - (0)] + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    _f_print(None, 'ERROR: Incorrect nonvasculr PFT flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif ((woody[(i) - (0)] >= 1) and ((((nonvascular[(i) - (0)] + graminoid[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    _f_print(None, 'ERROR: Incorrect woody PFT flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif ((graminoid[(i) - (0)] >= 1) and ((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + _f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)])))) >= 1)):
                    _f_print(None, 'ERROR: Incorrect graminoid PFT flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif (((_f_max(local_iscft, (crop[(i) - (0)] + percrop[(i) - (0)]))) >= 1) and ((((nonvascular[(i) - (0)] + woody[(i) - (0)]) + graminoid[(i) - (0)])) >= 1)):
                    _f_print(None, 'ERROR: Incorrect crop PFT flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
                if (((stress_decid[(i) - (0)] * season_decid[(i) - (0)])) >= 1):
                    _f_print(None, 'ERROR: Incorrect stress_decid or season_decid flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
                    raise RuntimeError('endrun')  # endrun (infra stub)
                elif (((evergreen[(i) - (0)] * ((stress_decid[(i) - (0)] + season_decid[(i) - (0)])))) >= 1):
                    _f_print(None, 'ERROR: Incorrect evergreen AND season_/stress_decid flags: ', i, ' ', _f_trim(pftname[(i) - (0)]))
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
