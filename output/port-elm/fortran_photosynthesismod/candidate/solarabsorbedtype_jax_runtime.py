"""The ``_f_*`` runtime a jaxized module needs, in JAX rather than NumPy.

Migrated from ``13_jax_backend/jax_shim.py``, behaviour intact and layout
reformatted to this repository's style, so a diff against the origin is not
what holds it: that is done by the anchor check in
``tests/test_jax_backend.py`` and, for the numbers, by the ULP gate every
ported kernel has to pass. Counterpart of the
shim library ``recast.transform.numpy.runtime`` inlines into every translated
module, and deliberately not identical to it:

  - **no strict libm.** ``jnp.exp``/``log``/``power`` lower to XLA's own
    implementations, which differ from glibc by ULPs. That is why this backend
    gates at the ULP tier and never at bit-exactness.
  - ``_f_min``/``_f_max`` reproduce the gfortran SSE ``minsd``/``maxsd`` NaN
    order exactly -- the left operand's NaN absorbed, the right's propagated --
    which matches the NumPy shim bit for bit on every non-transcendental path.

Its twenty anchors are a strict subset of the NumPy runtime's forty-four, and
that is the property worth keeping: two backends held to one set of anchors
rather than drifting into separate notions of correct. The twenty-four it does
not implement are string, bit and pointer intrinsics a numeric kernel does not
reach.

Importing this enables float64, which JAX does not do by default and which has
to happen before any array is created. That is also why nothing in the engine
imports this module: ``backend.emit_runtime`` reads its text off disk instead,
so emitting JAX code never requires JAX to be installed.
"""

import re as _re
from typing import Any

import jax
import numpy as np

jax.config.update("jax_enable_x64", True)

import jax.numpy as jnp  # noqa: E402
from jax import lax  # noqa: E402

# A star-import from the generated module must see the underscore names.
__all__ = [
    "_f_adjustl",
    "_f_buffer",
    "_f_cfold",
    "_f_concrete",
    "_f_dgbsv",
    "_f_dgesv",
    "_f_dim",
    "_f_ecall",
    "_f_epsilon",
    "_f_float32",
    "_f_float64",
    "_f_fmt_write",
    "_f_fori",
    "_f_huge",
    "_f_int",
    "_f_int_div",
    "_f_len_trim",
    "_f_list_write",
    "_f_max",
    "_f_min",
    "_f_mod",
    "_f_modulo",
    "_f_nint",
    "_f_pyfloat",
    "_f_pyint",
    "_f_pymax",
    "_f_pymin",
    "_f_rstep",
    "_f_rstep_any",
    "_f_rstep_lb",
    "_f_seq_tail_out",
    "_f_sign",
    "_f_sign1",
    "_f_sqrt",
    "_f_tiny",
    "_f_trim",
    "_f_trips",
    "_f_vceil",
    "_f_vdot",
    "_f_verf",
    "_f_verfc",
    "_f_vexp",
    "_f_vfloor",
    "_f_vlog",
    "_f_vlog10",
    "_f_vmax",
    "_f_vmin",
    "_f_vpow",
    "_f_vsum",
    "_f_while",
    "_f_window",
    "_f_window_shift",
    "_fstr_eq",
    "jax",
    "jnp",
    "lax",
]


def _f_min(*xs):
    """gfortran MIN, SSE minsd fold order: per step the FIRST operand's
    NaN is absorbed, the second's propagates (x != x is the NaN test —
    valid for int operands too, unlike jnp.isnan)."""
    r = xs[0]
    for b in xs[1:]:
        r = jnp.where(r != r, b, jnp.where(r < b, r, b))
    return r


def _f_max(*xs):
    r = xs[0]
    for b in xs[1:]:
        r = jnp.where(r != r, b, jnp.where(r > b, r, b))
    return r


def _f_vmin(a, b):
    return jnp.where(jnp.isnan(a), b, jnp.where(a < b, a, b))


def _f_vmax(a, b):
    return jnp.where(jnp.isnan(a), b, jnp.where(a > b, a, b))


def _f_sign(a, b):
    """Fortran SIGN(a,b): real b -> copysign (-0.0 aware); integer b ->
    value compare with b == 0 giving +|a|. dtype dispatch is static at
    trace time."""
    b_ = jnp.asarray(b)
    if jnp.issubdtype(b_.dtype, jnp.floating):
        return jnp.copysign(jnp.abs(a), b_)
    return jnp.where(b_ >= 0, jnp.abs(a), -jnp.abs(a))


def _f_dim(x, y):
    """Fortran DIM(x,y) = max(x-y, 0)."""
    return jnp.maximum(jnp.asarray(x) - y, 0)


def _f_mod(a, p):
    """Fortran MOD: truncated, sign follows a."""
    a_, p_ = jnp.asarray(a), jnp.asarray(p)
    q = jnp.trunc(a_ / p_).astype(jnp.result_type(a_, p_))
    return a_ - q * p_


def _f_modulo(a, p):
    """Fortran MODULO: floored, sign follows p."""
    return jnp.mod(jnp.asarray(a), p)


def _f_int(x, kind=None):
    """Fortran INT: truncate toward zero, into an integer of the given kind.

    The counterpart of the NumPy anchor's ``_f_int``: gfortran emits the
    hardware conversion, which answers every value it cannot represent -- NaN
    and overflow alike -- with the most negative integer of the kind, and a
    body that has just taken ``LOG`` of something non-positive is where that
    happens. Matched here so a lowered kernel agrees with the anchor on that
    edge rather than inheriting XLA's own out-of-range convention.
    """
    dtype = jnp.int64 if int(kind or 4) == 8 else jnp.int32
    limit = 2147483648.0 * (2**32 if dtype is jnp.int64 else 1)
    x_ = jnp.asarray(x)
    if jnp.issubdtype(x_.dtype, jnp.integer):
        return x_.astype(dtype)
    trunc = jnp.trunc(x_)
    in_range = (trunc >= -limit) & (trunc < limit)  # NaN compares false -> clamp
    return jnp.where(in_range, trunc, -limit).astype(dtype)


def _f_int_div(a, b):
    """Fortran integer division truncates toward zero.

    Two Python integers stay a Python integer: a constant folded at trace
    time, weakly typed, so ``modulo(local_time - irrig_start_time, ...)``
    over an int32 local stays int32. As arrays they would be int64 under
    x64, and the int64 spread into a ``cond`` arm whose other arm carried
    the int32 the local was declared with (ELM's irrigation clock)."""
    if isinstance(a, (int, np.integer)) and isinstance(b, (int, np.integer)):
        return int(a / b)
    a_, b_ = jnp.asarray(a), jnp.asarray(b)
    return jnp.trunc(a_ / b_).astype(jnp.result_type(a_, b_))


def _f_float64(x):
    """``real(x, r8)``: a Python or NumPy scalar stays NumPy's, so an
    ``int(...)`` over a static expression around it is a Python int at trace
    time (and a loop it bounds a scan); a tracer -- a static dummy where the
    kernel is inlined with a computed actual (#62) -- is ``jnp``'s. Same bits
    either way."""
    if isinstance(x, (int, float, np.generic)):
        return np.float64(x)
    return jnp.asarray(x, dtype=jnp.float64)


def _f_float32(x):
    """``real(x, r4)``; see ``_f_float64``."""
    if isinstance(x, (int, float, np.generic)):
        return np.float32(x)
    return jnp.asarray(x, dtype=jnp.float32)


def _f_nint(x):
    """Fortran NINT: round half away from zero."""
    x_ = jnp.asarray(x)
    r = jnp.where(x_ >= 0, jnp.floor(x_ + 0.5), jnp.ceil(x_ - 0.5))
    return r.astype(jnp.int32)


def _f_vexp(x):
    return jnp.exp(x)


def _f_vlog(x):
    return jnp.log(x)


def _f_vlog10(x):
    return jnp.log10(x)


def _f_vpow(a, b):
    return jnp.asarray(a) ** b


def _f_buffer(x, shape, dtype="float64"):
    """A local derived object's component handed to the callee that
    allocates it: the component when it is bound, else zeros of the
    callee's declared extents (the kernel reads its buffer's shape)."""
    if x is not None:
        return x
    return jnp.zeros(tuple(int(s) for s in shape), dtype=np.dtype(dtype))


def _f_concrete(*values):
    """Whether every value is known at trace time -- a Python or NumPy
    scalar, or a concrete array -- rather than a tracer. A branch over a
    kernel's static scalar argument is a Python ``if`` when the kernel runs
    through its jit wrapper and a ``lax.cond`` when another kernel's traced
    body calls its implementation; this decides which, over the leaves of
    the test (its comparisons and names), since the test itself is spelled
    with Python logic the Python ``if`` evaluates."""
    return not any(isinstance(x, jax.core.Tracer) for x in values)


def _f_fori(lo, hi, body, init, ceiling=None):
    """``lax.fori_loop`` unless the trip count is static and empty, or is
    traced but bounded.

    A Fortran DO over an array's zero-extent axis (CLUBB's scalar tracers
    under ``sclr_dim = 0``) runs no iteration; ``fori_loop`` would still
    trace the body once, and JAX refuses any index into a size-0 axis at
    trace time.

    ``ceiling`` is a static bound on the trip count that the emitter read
    off the body: every trip subscripts an array on an axis of that extent
    with the loop's index, so the DO runs at most that many trips (one
    more would be a subscript outside the array, which the bounds-checked
    reference ends its process on). With a ceiling, a traced trip count
    becomes a scan over the ceiling in which each trip past the count is
    the identity: the same values, in a form reverse mode can transpose,
    where ``fori_loop`` over a traced count lowers to ``while_loop`` and
    has no transpose. A dynamic bound with no ceiling is left to
    ``fori_loop`` and is forward-mode only.
    """
    static = (int, np.integer)
    if isinstance(lo, static) and isinstance(hi, static):
        if int(hi) <= int(lo):
            return init
        # A static trip count: a scan over the indices (reverse-
        # differentiable, as fori_loop's own scan form is), spelled int32
        # -- Fortran's default integer, the dtype every integer local and
        # dummy carries, so a store of the index into one keeps its dtype
        # across a lax.cond. fori_loop's scan form would count in the
        # default int, int64 under x64.
        indices = jnp.arange(int(lo), int(hi), dtype=jnp.int32)

        def step(carry, i):
            return body(i, carry), None

        carry, _ = lax.scan(step, init, indices)
        return carry
    if isinstance(ceiling, static):
        if int(ceiling) <= 0:
            return init
        trips = jnp.asarray(hi, dtype=jnp.int32) - jnp.asarray(lo, dtype=jnp.int32)
        start = jnp.asarray(lo, dtype=jnp.int32)

        def bounded(carry, r):
            live = r < trips
            return lax.cond(live, lambda c: body(start + r, c), lambda c: c, carry), None

        carry, _ = lax.scan(bounded, init, jnp.arange(int(ceiling), dtype=jnp.int32))
        return carry
    return lax.fori_loop(lo, hi, body, init)


def _f_pyint(x):
    """A trace-time integer as a Python int (a NumPy int32 from the gate,
    a Python int from the jit wrapper: one kind, whatever the spelling);
    a tracer, when a traced body reached the kernel, stays one."""
    if isinstance(x, jax.core.Tracer):
        return x
    return int(x)


def _f_pyfloat(x):
    """The same for a trace-time real."""
    if isinstance(x, jax.core.Tracer):
        return x
    return float(x)


def _f_pymax(*values):
    """Python's ``max`` where every value is a Python or NumPy scalar (a
    static bound stays a Python int), ``jnp.maximum`` folded otherwise."""
    if all(isinstance(v, (int, float, np.integer, np.floating)) for v in values):
        return max(values)
    out = values[0]
    for v in values[1:]:
        out = jnp.maximum(out, v)
    return out


def _f_pymin(*values):
    """Python's ``min`` the same way, ``jnp.minimum`` folded."""
    if all(isinstance(v, (int, float, np.integer, np.floating)) for v in values):
        return min(values)
    out = values[0]
    for v in values[1:]:
        out = jnp.minimum(out, v)
    return out


def _f_while(cond, body, init, ceiling=None):
    """``lax.while_loop``, or a scan over ``ceiling`` passes when the
    emitter found a static bound on the passes.

    The bound comes from a counter the body steps by a fixed amount on
    every pass and subscripts an array with: the counter visits distinct
    values inside that axis, so the loop runs at most the axis's extent
    of passes (one more would be a subscript outside the array). Each
    pass of the scan runs the body while the condition holds and is the
    identity after -- the same values as the while, in a form reverse
    mode can transpose. Without a ceiling the loop is a ``while_loop``
    and forward-mode only.
    """
    if isinstance(ceiling, (int, np.integer)):
        if int(ceiling) <= 0:
            return init

        def step(carry, _):
            return lax.cond(cond(carry), body, lambda c: c, carry), None

        carry, _ = lax.scan(step, init, None, length=int(ceiling))
        return carry
    return lax.while_loop(cond, body, init)


def _f_trips(lo, hi, step):
    """How many times ``range(lo, hi, step)`` runs -- Fortran's DO trip
    count, ``max(0, (hi - lo + step - sign(step)) // step)`` -- as a
    Python int when every bound is, else traced."""
    static = (int, np.integer)
    if isinstance(lo, static) and isinstance(hi, static) and isinstance(step, static):
        return len(range(int(lo), int(hi), int(step)))
    return jnp.maximum(0, (hi - lo + step - jnp.sign(step)) // step)


def _f_ecall(fn, *args, **kw):
    """ELEMENTAL procedure broadcast over array actuals: the scalar kernel
    per element, in sequence, as the NumPy runtime's np.vectorize runs it.

    Not jnp.vectorize: under jit that is a vmap, which turns the kernel's
    branches into selects and its loops into batched ones, and CLUBB's
    hybrid PDF closure came out 1e7 ULP from the anchor that way (2 ULP
    this way). lax.map keeps each element's own control flow."""
    arrays = [jnp.asarray(a) for a in args]
    shape = jnp.broadcast_shapes(*[a.shape for a in arrays])
    flat = tuple(jnp.broadcast_to(a, shape).reshape(-1) for a in arrays)
    outs = lax.map(lambda xs: fn(*xs, **kw), flat)
    return jax.tree_util.tree_map(lambda o: o.reshape(shape), outs)


@jax.custom_jvp
def _sqrt_real(x):
    return jnp.sqrt(x)


@_sqrt_real.defjvp
def _sqrt_real_jvp(primals, tangents):
    """d sqrt(x) = dx / (2 sqrt(x)) where x > 0, and 0 at x == 0.

    jnp.sqrt's own rule gives inf at 0, and inf times the zero tangent that
    a quantity vanishing quadratically carries is nan: ELM's co-limitation
    quadratic reaches sqrt(b*b - 4ac) with b = c = 0 exactly whenever both
    rates are zero (ci below the compensation point during the ci iteration,
    seen at US-Blo under drought), the value is right, and every derivative
    through it was nan. The one-sided derivative there is finite -- the
    discriminant is quadratic in the vanishing rates -- but first-order AD
    cannot see it, and the root the solver then picks changes branch at
    the same point, so no local rule reproduces a finite difference. Zero
    is the subgradient at the kink, as jnp.abs and relu choose at theirs;
    it keeps the chain finite and the value untouched. Linear in the
    tangent, so reverse mode transposes it."""
    (x,), (t,) = primals, tangents
    y = jnp.sqrt(x)
    safe = jnp.where(x > 0, y, jnp.ones_like(y))
    return y, jnp.where(x > 0, t / (2.0 * safe), jnp.zeros_like(y))


def _f_sqrt(x):
    """Fortran SQRT: a NaN for a negative real, not an exception, and the
    correctly rounded root otherwise -- what the NumPy shim does with
    math.sqrt, and what jnp.sqrt does by itself. Real arguments take the
    derivative rule above; complex ones go to jnp.sqrt as they are."""
    x = jnp.asarray(x)
    if jnp.issubdtype(x.dtype, jnp.complexfloating):
        return jnp.sqrt(x)
    return _sqrt_real(x)


def _f_verf(x):
    from jax.scipy.special import erf as _erf

    return _erf(x)


def _f_verfc(x):
    from jax.scipy.special import erfc as _erfc

    return _erfc(x)


def _f_vdot(a, b):
    """Fortran DOT_PRODUCT accumulates in order; sequential fori_loop
    keeps the fold order (XLA may still contract the FMA)."""
    af, bf = jnp.ravel(a), jnp.ravel(b)

    def body(i, s):
        return s + af[i] * bf[i]

    return lax.fori_loop(0, af.shape[0], body, jnp.float64(0.0))


def _f_vsum(a, axis=None):
    """Fortran SUM accumulates in element order; a sequential fori_loop keeps
    the fold order, as _f_vdot does. A DIM reduction is XLA's."""
    if axis is not None:
        return jnp.sum(a, axis=axis)
    af = jnp.ravel(a, order="F")

    def body(i, s):
        return s + af[i]

    return lax.fori_loop(0, af.shape[0], body, jnp.zeros((), af.dtype))


def _f_vceil(x):
    return jnp.ceil(x).astype(jnp.int32)


def _f_vfloor(x):
    return jnp.floor(x).astype(jnp.int32)


def _f_huge(x):
    d = jnp.asarray(x).dtype
    if jnp.issubdtype(d, jnp.floating):
        return jnp.finfo(d).max
    return jnp.iinfo(d).max


def _f_tiny(x):
    return jnp.finfo(jnp.asarray(x).dtype).tiny


def _f_epsilon(x):
    return jnp.finfo(jnp.asarray(x).dtype).eps


def _fstr_eq(a: str, b: str) -> bool:
    """Fortran character equality: pad the shorter operand with blanks.
    Characters are static under tracing -- plain Python strings."""
    return a.rstrip(" ") == b.rstrip(" ")


def _f_trim(s: str) -> str:
    """Fortran TRIM: strip trailing blanks only."""
    return s.rstrip(" ")


def _f_len_trim(s: str) -> int:
    return len(s.rstrip(" "))


def _f_adjustl(s: str) -> str:
    return s.lstrip(" ").ljust(len(s))


# -- the NumPy runtime's shims a kernel body still reaches -------------------
# Character and constant-folding shims are pure Python at trace time; the
# section shims build Python slices from static bounds. A tracer handed to a
# writer (a statistics name written from a traced loop index) prints as a
# placeholder: with statistics off nothing reads the name.


def _traced_placeholder(items):
    return tuple("<traced>" if isinstance(it, jax.core.Tracer) else it for it in items)


def _f_cfold(fn: Any, *args: Any) -> Any:
    """gfortran evaluates constant-argument intrinsics at COMPILE time
    with MPFR (correctly rounded) — that value matches no runtime libm
    (proven: gamma(1.8) differs from BOTH libgfortran and glibc)."""
    import mpmath as mp

    with mp.workprec(200):
        return float(getattr(mp, fn)(*[mp.mpf(float(a)) for a in args]))


def _f_rstep(lo: Any, hi: Any, st: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive, 1-based) -> python slice; the
    exclusive stop edge underflows at hi==1, which needs None."""
    return slice(lo - 1, hi - 2 if hi >= 2 else None, st)


def _f_seq_tail_out(dst: Any, start: Any, src: Any) -> Any:
    """The functional form of the anchor's sequence-association write-back:
    ``src``'s column-major storage lands on ``dst``'s from cell ``start``,
    and the new array is returned. ``start`` is a trace-time integer, so the
    slice is static."""
    values = jnp.ravel(jnp.asarray(src), order="F")
    flat = jnp.ravel(dst, order="F")
    at = int(start)
    n = min(int(values.shape[0]), max(int(flat.shape[0]) - at, 0))
    if n <= 0:
        return dst
    flat = flat.at[at : at + n].set(values[:n])
    return jnp.reshape(flat, jnp.shape(dst), order="F")


def _f_rstep_lb(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive) with declared lower bound lb.

    Either edge may be None: Fortran lets a section leave one implied."""
    start = None if lo is None else lo - lb
    stop = None
    if hi is not None:
        index = hi - lb
        stop = index - 1 if index >= 1 else None
    return slice(start, stop, st)


def _f_sign1(step: Any) -> Any:
    """``1 if step > 0 else -1``, the term the emitter adds to a variable-step
    DO loop's stop edge: a Python int for a Python int, so a static trip
    count stays static; ``jnp.sign`` for a tracer (a step the enclosing
    loop carries), where the conditional was a bool of a tracer (#77)."""
    if isinstance(step, (int, np.integer)):
        return 1 if int(step) > 0 else -1
    return jnp.sign(step)


def _f_window(length: Any, lo: Any, hi: Any, step: Any) -> Any:
    """The mask over ``arange(length)`` of the section ``lo:hi:step``,
    zero-based, both edges inclusive, the step of either sign -- a tracer
    or a Python integer. An edge that is None is the end of the axis the
    step walks from (``lo``) or to (``hi``). CLUBB's
    ``field(i, k_start:k_end:grid_dir_indx)`` with traced edges and a step
    that is 1 or -1 with the grid's direction: no slice can take it under
    jit, so the whole axis is read and this says which of it was meant
    (#66, #75)."""
    positions = jnp.arange(length)
    sign = jnp.sign(step)
    first = jnp.where(sign > 0, 0, length - 1) if lo is None else lo
    last = jnp.where(sign > 0, length - 1, 0) if hi is None else hi
    return (
        ((positions - first) * sign >= 0)
        & ((last - positions) * sign >= 0)
        & ((positions - first) % step == 0)
    )


def _f_rstep_any(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st with a step of either sign, inclusive edges, declared
    lower bound lb; either edge may be implied. The step has to be a
    Python integer here -- a slice cannot take a tracer; the tree rewrite
    spells a traced window as a mask instead (#75, #66)."""
    if st < 0:
        return _f_rstep_lb(lo, hi, st, lb)
    start = None if lo is None else lo - lb
    stop = None if hi is None else hi - lb + 1
    return slice(start, stop, st)


def _f_window_shift(dst: Any, lo: Any, hi: Any, src: Any, start: Any) -> Any:
    """``dst[lo:hi] = src[start:start + (hi - lo)]`` along one axis, the
    edges traced or not: ``dst`` whole, with the cells of its window
    replaced by the cells of ``src``'s window of the same length.

    A copy between two traced windows with different edges -- ELM's
    BandDiagonal assembling LAPACK band storage, ``ab(kl+ku-1, 3:n) =
    b(ci, 1, jtop(ci):jbot(ci)-2)`` -- has no slice that jit can take on
    either side and no single mask that says which cells of both were
    meant. The offset into the window says it: cell ``lo + q`` of ``dst``
    takes cell ``start + q`` of ``src`` for ``0 <= q < hi - lo``, a
    gather at a clipped index under a mask, which is what both a forward
    and a reverse pass can follow. Half-open edges, zero-based, as the
    anchor's Python slices spell them."""
    dst = jnp.asarray(dst)
    src = jnp.asarray(src)
    offset = jnp.arange(dst.shape[0]) - lo
    inside = (offset >= 0) & (offset < hi - lo)
    where = jnp.clip(start + offset, 0, src.shape[0] - 1)
    return jnp.where(inside, jnp.take(src, where, axis=0), dst)


def _ref_gepp(a: Any, b: Any, ipiv: Any, n: Any, kl: Any, kv: Any, dmax: int, emax: int) -> Any:
    """Gaussian elimination with partial pivoting over the leading ``n`` rows
    and columns of a dense ``a``, the right-hand sides ``b`` carried along,
    the same operations in the same order as ``recast.references`` performs
    them -- the pivot the first row of largest modulus, the elimination
    right-looking column by column, the back substitution from the last
    row up -- restricted to the band the matrix has: ``kl`` rows below the
    diagonal hold multipliers and ``kv`` columns right of it hold U, and
    outside them every operand the dense sweep touches is an exact zero,
    so the results are the same bits. ``dmax``/``emax`` are the static
    ceilings of those two widths (the loops' trip counts); ``n``, ``kl``
    and ``kv`` may be tracers.

    Returns ``(a, b, ipiv, info)``: the factors over ``a``, the solution
    over ``b``, LAPACK's one-based pivot rows, and the first column with
    no pivot (0 when there is none). Where the reference stops on that
    column, this carries on with a unit divisor in its place, so the trace
    stays finite; the caller's ``info`` check is what it always was.
    Rows and columns past ``n`` are not read and not written, which is
    what lets a kernel hand over a buffer padded to a static extent."""
    size = a.shape[0]
    rows = jnp.arange(size)

    def eliminate(k: Any, carry: Any) -> Any:
        a, b, ipiv, info = carry
        active = k < n

        def pick(d: Any, best: Any) -> Any:
            # ``if (abs(a(i,k)) > amax)``: the first row of largest modulus.
            i = k + d
            ok = active & (d <= kl) & (i < n)
            v = jnp.abs(a[jnp.minimum(i, size - 1), k])
            better = ok & (v > best[1])
            return jnp.where(better, i, best[0]), jnp.where(better, v, best[1])

        p, _ = lax.fori_loop(1, dmax + 1, pick, (k, jnp.abs(a[k, k])))
        ipiv = ipiv.at[k].set(jnp.where(active, p + 1, ipiv[k]))
        pivot = a[p, k]
        info = jnp.where(active & (pivot == 0.0) & (info == 0), k + 1, info)
        # Rows k and p change places, whole: outside the band both hold
        # exact zeros, so the swap of a full row is the swap of the band.
        row_k, row_p = a[k], a[p]
        a = a.at[k].set(row_p).at[p].set(row_k)
        rhs_k, rhs_p = b[k], b[p]
        b = b.at[k].set(rhs_p).at[p].set(rhs_k)
        # The multipliers of the rows below, within the band; a zero pivot
        # divides by one instead, so the trace and its transpose stay finite.
        safe = jnp.where(pivot == 0.0, 1.0, pivot)
        below = (rows > k) & (rows <= k + kl) & (rows < n)
        multipliers = jnp.where(below, a[:, k] / safe, 0.0)
        a = a.at[:, k].set(jnp.where(below, multipliers, a[:, k]))
        # ``a(i,j) = a(i,j) - a(i,k) * a(k,j)`` over the block below and to
        # the right; ``x - 0 * y`` is ``x`` exactly, so the update over the
        # whole array is the update over the band.
        right = (rows > k) & (rows <= k + kv) & (rows < n)
        pivot_row = jnp.where(right, a[k, :], 0.0)
        a = a - multipliers[:, None] * pivot_row[None, :]
        b = b - multipliers[:, None] * b[k, :][None, :]
        return a, b, ipiv, info

    a, b, ipiv, info = lax.fori_loop(0, size, eliminate, (a, b, ipiv, jnp.int32(0)))

    def substitute(ii: Any, b: Any) -> Any:
        i = n - 1 - ii
        active = i >= 0
        at = jnp.maximum(i, 0)

        def accumulate(e: Any, t: Any) -> Any:
            # ``t = t - a(i,k) * b(k,j)``, k rising from i + 1.
            k = at + e
            ok = active & (e <= kv) & (k < n)
            k = jnp.minimum(k, size - 1)
            return jnp.where(ok, t - a[at, k] * b[k, :], t)

        t = lax.fori_loop(1, emax + 1, accumulate, b[at, :])
        diagonal = a[at, at]
        safe = jnp.where(diagonal == 0.0, 1.0, diagonal)
        return b.at[at, :].set(jnp.where(active, t / safe, b[at, :]))

    b = lax.fori_loop(0, size, substitute, b)
    return a, b, ipiv, info


def _static_int(value: Any) -> int | None:
    return int(value) if isinstance(value, (int, np.integer)) else None


def _rhs_matrix(b: Any) -> tuple[Any, bool]:
    """A right-hand side as ``(LDB, NRHS)``: a rank-1 actual is its one column."""
    b = jnp.asarray(b)
    return (b[:, None], True) if b.ndim == 1 else (b, False)


def _f_dgesv(
    n: Any, nrhs: Any, a: Any, lda: Any, ipiv: Any, b: Any, ldb: Any, info: Any = 0
) -> Any:
    """DGESV(N, NRHS, A, LDA, IPIV, B, LDB, INFO) for a kernel: returns the
    three arguments LAPACK overwrites, ``(a, ipiv, b)``, in place of
    writing them. The NumPy side's ``recast.references.dgesv`` is the same
    arithmetic in the same order; a singular matrix stops there and comes
    back finite but meaningless here (see ``_ref_gepp``). ``a`` is read as
    square over its columns; ``n`` may be a tracer smaller than that."""
    a = jnp.asarray(a)
    size = a.shape[1]
    if a.shape[0] != size:
        raise ValueError(f"_f_dgesv: a has shape {a.shape}; the kernel's buffer is square")
    rhs, column = _rhs_matrix(b)
    if rhs.shape[0] != size:
        raise ValueError(
            f"_f_dgesv: b has {rhs.shape[0]} rows for a matrix of order {size}; "
            "the kernel pads both to one extent"
        )
    widths = (size - 1, size - 1, size - 1, size - 1)
    a, rhs, ipiv, _ = _ref_gepp(a, rhs, jnp.asarray(ipiv), n, *widths)
    return a, ipiv, rhs[:, 0] if column else rhs


def _f_dgbsv(
    n: Any,
    kl: Any,
    ku: Any,
    nrhs: Any,
    ab: Any,
    ldab: Any,
    ipiv: Any,
    b: Any,
    ldb: Any,
    info: Any = 0,
) -> Any:
    """DGBSV(N, KL, KU, NRHS, AB, LDAB, IPIV, B, LDB, INFO) for a kernel:
    returns ``(ab, ipiv, b)``, the factors over the band storage, the pivot
    rows, the solution over the right-hand sides. LAPACK's band storage,
    ``A(i,j) = AB(kl+ku+1+i-j, j)``, is expanded to a dense matrix over
    ``ab``'s columns, factored by ``_ref_gepp`` within its band, and the
    factors are written back over the wider band the pivoting fills --
    what ``recast.references.dgbsv`` does, so the two round alike. ``n``,
    ``kl`` and ``ku`` may be tracers: the loops then run to the widths
    ``ab``'s static leading extent admits (``ldab >= 2*kl + ku + 1``)."""
    ab = jnp.asarray(ab)
    width, size = ab.shape
    rhs, column = _rhs_matrix(b)
    if rhs.shape[0] != size:
        raise ValueError(
            f"_f_dgbsv: b has {rhs.shape[0]} rows for band storage of {size} columns; "
            "the kernel pads both to one extent"
        )
    kv = kl + ku
    static_kl, static_kv = _static_int(kl), _static_int(kv)
    dmax = min(size - 1, (width - 1) // 2) if static_kl is None else min(static_kl, size - 1)
    emax = min(size - 1, width - 1) if static_kv is None else min(static_kv, size - 1)
    i = jnp.arange(size)[:, None]
    j = jnp.arange(size)[None, :]
    band_row = kv + i - j
    inside = (i >= j - ku) & (i <= j + kl) & (i < n) & (j < n)
    inside = inside & (band_row >= 0) & (band_row < width)
    dense = jnp.where(inside, ab[jnp.clip(band_row, 0, width - 1), j], 0.0)
    dense, rhs, ipiv, _ = _ref_gepp(dense, rhs, jnp.asarray(ipiv), n, kl, kv, dmax, emax)
    r = jnp.arange(width)[:, None]
    ii = r - kv + j
    filled = (ii >= j - kv) & (ii <= j + kl) & (ii >= 0) & (ii < n) & (j < n)
    ab = jnp.where(filled, dense[jnp.clip(ii, 0, size - 1), j], ab)
    return ab, ipiv, rhs[:, 0] if column else rhs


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
    for it in _traced_placeholder(items):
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
