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
import types
from typing import Any

import jax
import numpy as np

jax.config.update("jax_enable_x64", True)

import jax.numpy as jnp  # noqa: E402
from jax import lax  # noqa: E402

# A star-import from the generated module must see the underscore names.
__all__ = [
    "_f_adjustl",
    "_f_bands",
    "_f_buffer",
    "_f_cast",
    "_f_cfold",
    "_f_concrete",
    "_f_dgbsv",
    "_f_dgesv",
    "_f_dim",
    "_f_distinct",
    "_f_ecall",
    "_f_epsilon",
    "_f_fill",
    "_f_first",
    "_f_float32",
    "_f_float64",
    "_f_fmt_write",
    "_f_foldable",
    "_f_fori",
    "_f_huge",
    "_f_int",
    "_f_inside",
    "_f_int_div",
    "_f_last",
    "_f_last_true",
    "_f_len_trim",
    "_f_liftable",
    "_f_list_write",
    "_f_max",
    "_f_max_int",
    "_f_min",
    "_f_min_int",
    "_f_mod",
    "_f_modulo",
    "_f_nint",
    "_f_pick",
    "_f_put",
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
    "_f_splice",
    "_f_sqrt",
    "_f_tiny",
    "_f_trim",
    "_f_trip_ends",
    "_f_trips",
    "_f_unit_step",
    "_f_vceil",
    "_f_vdot",
    "_f_verf",
    "_f_verfc",
    "_f_vexp",
    "_f_vfloor",
    "_f_vlog",
    "_f_vlog10",
    "_f_vmap",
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


_FAST_REDUCTIONS = False
"""Rule JAXGEN-8's ``fast_reductions``, written here by ``emit_runtime``.

The emitted half of that rule is ``fastreduce.py``, which turns a bounded
sequential fold in a kernel into a masked tree reduction. This is the half no
emission pass can reach: ``_f_vsum``'s own fold over a whole array.
"""

_MASK_BOUNDED_TRIPS = False
"""Rule JAXGEN-23's ``mask_bounded_trips``, written here by ``emit_runtime``.

A bounded scan runs its ceiling's worth of trips and keeps only the live ones.
It does that with a ``lax.cond`` per trip, which on XLA's CPU thunk runtime is
a dispatch per trip: the accepted package's profile has ``fill_holes``'
bounded scan firing its conditional 88 times a step -- ninth heaviest thunk in
the kernel -- and the ``_f_fori`` shim's class at 4.7% of the step. Twenty of
the sixty-four traced loops are bounded.

With this on the body runs on **every** trip and a ``jnp.where`` per carried
leaf keeps the live trip's values and the dead trip's incoming ones. A live
trip takes exactly the body's values and a dead trip exactly the ones it came
in with, so the two forms agree bit for bit: the mask selects, it does not
compute.

What it costs is stated rather than assumed -- one ``where`` over each carried
array per trip, against one dispatch per trip. A carry of scalars is a clear
win; a carry of a whole ``(4, 87)`` field is 348 elements of select per trip
to save one dispatch, which is a trade a measurement settles and a docstring
should not pretend to.

A dead trip still *runs*, so the body has to be safe there, and two things
make it so while one does not. An index past the count is a gather JAX clamps
and a scatter JAX drops, both by default; and a dead trip's in-range write is
undone, because the ``where`` covers the whole array rather than the cell. But
a ``_host.`` call or an ``_f_ecall`` is neither: it leaves the trace and runs,
and running it on a dead trip is a side effect no select takes back. Those
bodies keep the conditional, decided on the body's own code object in
``_f_maskable``.
"""


_FAST_MINMAX = False
"""Rule JAXGEN-8's ``fast_minmax``, written here by ``emit_runtime``.

The four shims below exist to reproduce gfortran's fold order for a NaN
operand: per step the *first* operand's NaN is absorbed and the second's
propagates. ``jnp.minimum`` and ``jnp.maximum`` propagate either. Only a lane
with a NaN operand can tell the two apart -- everywhere else they are the same
instruction, and the shim's ``jnp.where`` chain is three operations where the
intrinsic is one.

A switch here rather than in the emitted kernels, so it reaches every call
site including the ones no lifting rule ever looked at. The branch is a Python
``if`` on a module constant: decided once per trace, never at run time.
"""


def _f_min(*xs):
    """gfortran MIN, SSE minsd fold order: per step the FIRST operand's
    NaN is absorbed, the second's propagates (x != x is the NaN test —
    valid for int operands too, unlike jnp.isnan)."""
    r = xs[0]
    for b in xs[1:]:
        r = jnp.minimum(r, b) if _FAST_MINMAX else jnp.where(r != r, b, jnp.where(r < b, r, b))
    return r


def _f_max(*xs):
    r = xs[0]
    for b in xs[1:]:
        r = jnp.maximum(r, b) if _FAST_MINMAX else jnp.where(r != r, b, jnp.where(r > b, r, b))
    return r


def _f_vmin(a, b):
    if _FAST_MINMAX:
        return jnp.minimum(a, b)
    return jnp.where(jnp.isnan(a), b, jnp.where(a < b, a, b))


def _f_vmax(a, b):
    if _FAST_MINMAX:
        return jnp.maximum(a, b)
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


_PEEL_SINGLETON_SCANS = False
"""Rule JAXGEN-2, **off by default**: a static trip count of exactly one calls
the body once instead of scanning a length-1 index array.

``_f_fori`` emits a scan for every positive static count, and CLUBB's column
loops are commonly ``ngrdcol = 1``. The static empty count is already answered
by returning the carry; this is the other end of the same interval.

It is off by default because peeling moves a **compilation boundary**, and that
is a numerical change, not only a structural one. Under default XLA flags a
cancelling float64 ``a*b+c`` (``a = 1+2**-27``, ``b = 1-2**-27``, ``c = -1``)
returns ``-2**-54`` through the scan and ``0.0`` peeled, evaluated eagerly --
zero against nonzero -- and an eager nonlinear JVP/VJP differed by one ULP.
Under the frozen strict CLUBB flags
(``--xla_backend_optimization_level=0 --xla_disable_hlo_passes=algsimp``) the
tested fixtures matched bitwise in both eager and jitted form. So the rule is
opt-in for a declared, verified numerical policy; it is not a generally exact
rewrite, and nothing here should be read as claiming one.

The surveyed compiled CLUBB specialization also contains no singleton loop at
all -- 678 ``while`` instructions, every known trip count at least two -- so
the hypothesis this rule serves is generation, tracing and compilation cost,
not warmed execution.

``backend.emit_runtime`` writes the requested value into this line, so the
emitted runtime says which rule it was generated under. Nothing is patched
into a frozen reference, and a scan whose count is traced is untouched: a
bounded scan stays a scan and never becomes a ``while_loop``.
"""


def _f_carry_shape(carry):
    """The carry's tree, and each leaf's dtype, shape and weak type.

    The tree is part of it and not a detail: flattened alone, a scalar and a
    one-element tuple holding it have identical leaves, and ``lax.scan``
    refuses that change of structure. Comparing leaves only would peel a body
    the scan rejects -- which is exactly what happened, and what the reviewer's
    own ``tree_change`` fixture caught. The structure is compared through its
    repr, which is how that fixture describes it too.

    A *representation*, and only that. Two executions that agree here can
    still round differently, because they are two different compilation
    boundaries -- which is why this function decides eligibility and never
    licenses a claim of numerical equality.
    """
    known = jax.eval_shape(lambda c: c, carry)
    treedef: Any = jax.tree_util.tree_structure(known)
    return (
        treedef,
        [
            (leaf.dtype, leaf.shape, bool(getattr(leaf, "weak_type", False)))
            for leaf in jax.tree_util.tree_leaves(known)
        ],
    )


def _f_same_shape(one, other):
    """Whether two ``_f_carry_shape`` results describe the same carry.

    The treedefs are compared by their own equality, not by their reprs. A
    custom PyTree node's metadata takes part in ``PyTreeDef`` equality without
    necessarily appearing in its display string, so two structures that print
    identically can still be unequal -- and ``lax.scan`` rejects that change
    while a repr comparison accepted it.
    """
    left: Any = one[0]
    right: Any = other[0]
    return bool(left == right) and one[1] == other[1]


def _f_peelable(body, indices, init):
    """Whether one trip may stand in for the scan, decided **abstractly**.

    ``jax.eval_shape`` traces without data, so nothing in the body is
    performed: an ordered ``jax.debug.callback`` inside it does not fire, and
    a body that turns out to be ineligible costs no discarded work. Deciding
    by *running* the body first and checking afterwards duplicated exactly
    those effects -- the callback fired twice, once for the peel and once for
    the scan that followed it.

    ``lax.scan``'s contract is that the carry it returns has the aval of the
    carry it was given, so a body whose one trip already reproduces the entry
    representation is eligible with no further question. When it does not,
    scan may still accept it by promoting a weak entry carry to the body's
    strong dtype, and scan is the authority on that -- so it is asked, also
    abstractly, and only in that case. Anything either refuses falls through
    to the real scan, which then raises whatever it would have raised.
    """

    def step(carry, i):
        return body(i, carry), None

    try:
        peeled = _f_carry_shape(jax.eval_shape(lambda c: body(indices[0], c), init))
    except Exception:  # any refusal here is the scan's to report, not ours
        return False
    try:
        if _f_same_shape(peeled, _f_carry_shape(init)):
            return True
        return _f_same_shape(
            peeled,
            _f_carry_shape(jax.eval_shape(lambda c: lax.scan(step, c, indices)[0], init)),
        )
    except Exception:  # likewise: fall through and let the scan decide
        return False


def _f_max_int(*values):
    """The largest of these, when every one is a trace-time integer.

    ``_f_min_int``'s mirror, for the *lower* bound. A descending sweep's
    retained guard is two-sided, so the domain's start is the maximum of the
    loop's own start and the guard's, and that maximum has to be taken without
    asking a tracer anything.
    """
    largest = None
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
            return None
        if largest is None or int(value) > largest:
            largest = int(value)
    return largest


def _f_min_int(*values):
    """The smallest of these, when every one is a trace-time integer.

    ``min`` is a comparison, and a comparison on a tracer raises before any
    eligibility check could run. Rule JAXGEN-3's upper bound is the minimum of
    a widened loop's extent and the stop of the guard the flat rewrite kept, so
    that minimum has to be taken without asking a tracer anything: this returns
    None instead, and ``_f_liftable`` refuses a bound that is not an integer.
    """
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
            return None
    return min(int(value) for value in values)


def _f_liftable(bounds, spans):
    """Whether rule JAXGEN-3's slice form may run in this trace.

    Two questions, and the order of the checks is the point of the function.

    Every loop bound and fixed index has to be a trace-time integer: the
    emitter cannot know that, because a nominally static callee argument can
    arrive as a tracer through an inlined call. And every span the slices
    derive has to lie inside its array's axis, which needs the operand shapes
    the emitter also does not have.

    Types are tested before any comparison or conversion, so a tracer is never
    asked for its truth value. A ``bool`` is not accepted as an integer bound:
    a loop bounded by ``True`` is not something to guess about. An empty or
    reversed span fails here and takes the scan, whose static-empty path
    already returns the carry without evaluating a body -- which is why no
    operand expression is evaluated for a domain with no lanes.
    """
    for value in bounds:
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
            return False
    for span in spans:
        # A strided axis (rule JAXGEN-12) carries its coefficient as a seventh
        # element rather than arriving pre-multiplied: ``2 * _pw_hi`` in the
        # argument list would run before this function could say the bound is
        # not an integer, and a traced bound makes ``_f_min_int`` answer None.
        array, axis, low, high, low_offset, high_offset = span[:6]
        stride = span[6] if len(span) > 6 else 1
        for value in (low, high):
            if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
                return False
        shape = getattr(array, "shape", None)
        if shape is None or axis >= len(shape):
            return False
        extent = shape[axis]
        if not isinstance(extent, (int, np.integer)):
            return False
        # Only now, with every operand known to be an integer, is the span
        # arithmetic safe to do at all.
        start = stride * int(low) + low_offset
        stop = stride * int(high) + high_offset
        if start < 0 or stop <= start or stop > extent:
            # ``stop == start`` is an *empty* span, and an empty domain has to
            # take the scan: its static-empty path returns the carry without
            # evaluating a body, which is the source's own no-body semantics.
            # The slice form would evaluate every operand expression first --
            # harmless for ordinary arithmetic, wrong for a body that only
            # makes sense when there is a lane to run.
            return False
    return True


def _f_first(mask):
    """The first trip a search's predicate holds at, or -1.

    Rule JAXGEN-24. The mask is already in the source's trip order -- the
    emission gathers every read through the trips' own index list -- so the
    first hit is ``argmax`` and nothing has to be reversed for a search that
    walks down the column. ``argmax`` answers 0 for an all-false mask, which
    is a hit at the first trip, so ``any`` is what tells the two apart.
    """
    flags = jnp.asarray(mask)
    return jnp.where(jnp.any(flags), jnp.argmax(flags), -1).astype(jnp.int32)


def _f_inside(low, high, extent):
    """Whether a loop's visited indices all lie inside a one-based axis.

    Rule JAXGEN-15's stride half rewrites ``do k = start, stop, dir`` into the
    axis's whole extent under a mask, because the loop visits a contiguous set
    of indices and nothing else. That rewrite is the *anchor's* loop only
    while every index it visits is a subscript of the array: the anchor spells
    ``out[k - 1]``, so ``k = 0`` writes ``out[-1]`` -- the top of the column,
    because NumPy and ``jnp`` both count a negative index from the end -- and
    the widened domain, which runs from one, has no lane for it at all. The
    two would differ on the cell at the far end.

    So the rewrite is guarded on this, and the answer is no whenever it cannot
    be had: a bound that is not known at trace time takes the faithful loop,
    like every other question ``_f_liftable`` cannot answer. An empty range
    visits nothing and is inside every axis.

    "Known at trace time" is ``_f_concrete``'s sense and not
    ``_f_liftable``'s. The edges of these masks are commonly a local the
    kernel computed from its static arguments -- ``start_indx =
    jnp.int32(int(lower_hf_level + grid_dir_indx * NUM_HF_DRAW_POINTS))`` is
    ten of ``fill_holes``' masked sites -- which is a concrete integer array
    rather than a Python ``int``. Refusing those would refuse the rule at the
    sites it exists for, and the value is right there to be read. A tracer is
    refused; so is a float or a boolean, which are not indices.
    """
    edges = []
    for value in (low, high, extent):
        if isinstance(value, jax.core.Tracer) or isinstance(value, bool):
            return False
        if isinstance(value, (int, np.integer)):
            edges.append(int(value))
            continue
        dtype = getattr(value, "dtype", None)
        if dtype is None or not np.issubdtype(dtype, np.integer):
            return False
        if np.shape(value) != ():
            return False
        edges.append(int(value))
    start, stop, axis = edges
    if start > stop:
        return True
    return 1 <= start and stop <= axis


def _f_unit_step(step):
    """Whether a windowed fold's direction really is plus or minus one.

    Rule JAXGEN-14 counts the fold's trips as ``(stop - start) * direction``,
    which is the number of elements only for a step of one. ``fill_holes``
    steps by the grid direction, a traced plus or minus one, and that is the
    reason the rule admits a step that is not a literal at all -- but nothing
    in the emitted code says so, and a step of two would fold every element
    between the ones the source visited. So the question is asked where the
    value exists. A step that is not a trace-time integer cannot be checked
    and takes the scan, like every other question ``_f_liftable`` cannot
    answer.
    """
    if isinstance(step, bool) or not isinstance(step, (int, np.integer)):
        return False
    return abs(int(step)) == 1


def _f_distinct(keys):
    """Whether these index keys are different elements, at trace time.

    Rule JAXGEN-4 writes one update per ``(array, cell)`` and each reads its
    own cell's value from *before* the chain. That is what the source's arms
    mean -- they are alternatives -- and it holds exactly while the cells are
    different elements: two updates to the same element would have the second
    read the first one's result where the scan read the pre-chain value for
    both. ``mean_adv``'s three band indices are module constants, so this is
    a Python comparison decided once per trace; a band index that is a tracer
    cannot be compared and takes the scan, like every other question
    ``_f_liftable`` cannot answer.
    """
    seen = []
    for key in keys:
        if isinstance(key, bool) or not isinstance(key, (int, np.integer)):
            return False
        value = int(key)
        if value in seen:
            return False
        seen.append(value)
    return True


def _f_last(value):
    """The last lane of a lifted temporary, or the value when it has no lanes.

    Rule JAXGEN-3b keeps a lane temporary in an array over the whole slice and
    then puts it back into the source name the leaf gave it, because the scan
    it replaces leaves the *last trip's* value there and anything after the
    loop reads that. Which is the last trip is the largest index on every axis,
    so it is the last element on every axis of the lifted array.

    Asked here rather than decided by the emitter, and that is the point: the
    emitter guessed the rank from whether the value read a swept array, and a
    temporary computed from *another temporary* reads none -- so it kept its
    whole slice, left the lifted arm as a vector where the scan arm had a
    scalar, and every ``lax.cond`` around it refused to trace. The shapes are
    known here and guessed nowhere.

    A value that is already a scalar is returned untouched rather than made
    into a 0-d array, so a Python float stays one and the two arms of a cond
    agree on its weak type as well as its shape.
    """
    rank = getattr(value, "ndim", 0)
    if rank == 0:
        return value
    return value[(-1,) * rank]


def _f_cast(value, like):
    """``value`` in ``like``'s dtype: exactly what ``.at[...].set`` would do.

    Rule JAXGEN-7 keeps a lifted store's value in a local instead of writing it
    back and reading it again, so that a chain of stores into one cell becomes
    one expression and one update. ``.at[...].set`` casts to the destination's
    dtype on the way in, and a float64 expression stored into a float32 array
    is *rounded* there -- a later read of that cell sees the rounded value. The
    local has to be rounded the same way or the two forms would differ in the
    one case the rule most wants to be invisible in.

    Rule JAXGEN-10 needs it for a second reason: ``jnp.sum`` and
    ``jnp.count_nonzero`` follow NumPy and widen a small integer to the
    platform's, so a fold into an ``int32`` counter would come back ``int64``
    and the two arms of the dispatch would disagree about the carry.

    A trace-time comparison, so where the dtypes already agree (which is every
    CLUBB array) nothing is emitted at all.
    """
    value = jnp.asarray(value)
    # ``like`` is normally an array, and asking it for its dtype is free. A
    # scalar accumulator (rule JAXGEN-10's folds) may still be a Python bool
    # or int where nothing has staged it yet, and it has a dtype too -- the one
    # it would be staged as.
    dtype = getattr(like, "dtype", None)
    if dtype is None:
        dtype = jnp.asarray(like).dtype
    return value if value.dtype == dtype else value.astype(dtype)


def _f_put(dst, key, value):
    """``dst.at[key].set(value)``, or the value when the key is all of ``dst``.

    A slice update that covers its destination is the destination, but XLA is
    only allowed to notice that when algebraic simplification is on, and the
    gate this backend is measured under runs with ``algsimp`` disabled. So the
    emitter decides it instead -- at trace time, where the shapes are known,
    which the emitter itself is not.

    Every part of "covers" is checked and none of it is assumed: one index per
    axis once an ellipsis has been written out, each a plain ``slice`` with no
    step, and each spanning its axis from 0 to its extent. Bounds are tested
    for being trace-time integers before any comparison, so a tracer is never
    asked for its truth value.

    What the covering key is answered with is ``_f_fill``: the value broadcast
    to the destination's shape and cast to its dtype, which is the whole of
    what ``.at[...].set`` does to a value. Two spellings reach the elision
    that way and did not before -- a key written ``...``, which is how a
    whole-array Fortran statement comes out, and a value that has to be
    *stretched* into its destination (a scalar, a column), which the shape
    test used to refuse. Measured on the accepted 4-column kernel: 20 lifted
    puts covering their destination whole that this declined to elide.
    """
    shape = getattr(dst, "shape", None)
    if shape is None:
        return dst.at[key].set(value)
    indices = _f_spread(key if isinstance(key, tuple) else (key,), len(shape))
    if indices is None or len(indices) != len(shape):
        return dst.at[key].set(value)
    for index, extent in zip(indices, shape):
        if not _f_whole_slice(index, extent):
            return dst.at[key].set(value)
    return _f_fill(value, dst)


def _f_spread(indices, rank):
    """The index tuple with an ellipsis written out as the axes it stands for.

    ``x.at[...]`` is how the generator spells a whole-array Fortran statement
    and ``x.at[..., 0]`` how it spells a trailing plane, and neither is one
    index per axis until the ellipsis is expanded. None for an index tuple
    this cannot do to: two ellipses, more indices than the destination has
    axes, or a ``None`` -- a new axis changes the rank, and a key that changes
    the rank is not a key that covers the destination.
    """
    if any(index is None for index in indices):
        return None
    found = [position for position, index in enumerate(indices) if index is Ellipsis]
    if not found:
        return indices
    if len(found) != 1:
        return None
    missing = rank - (len(indices) - 1)
    if missing < 0:
        return None
    (at,) = found
    return (*indices[:at], *(slice(None),) * missing, *indices[at + 1 :])


def _f_vmap(fn, in_axes, out_axes, *operands):
    """``jax.vmap(fn, ...)(operands)``, or ``fn`` on the one lane when there is
    one.

    Rule JAXGEN-5 replaces a column loop with a map over the columns, and at
    ``ngrdcol = 1`` that is a bad trade: ``vmap`` batches every operation in
    the body and turns every ``lax.cond`` in it into a select over both arms,
    all to cover a single lane. Measured on CLUBB's step, the mapped form is
    14.2 ms against 29.7 ms at four columns and **6.9 ms against 5.0 ms at
    one** -- the rule pays for itself several times over on the wide case and
    costs 1.9 ms on the narrow one.

    So when every mapped axis has extent exactly one, the lane is taken out
    and the body is called on it directly: no batching, no selects, and the
    same arithmetic the scan fallback would have done on its single trip.

    Whether that really is the same thing is checked rather than assumed. Both
    forms are evaluated *abstractly* first -- ``jax.eval_shape``, which stages
    no operations -- and the direct result's shape with the output axis
    inserted has to equal the mapped result's, dtype included, for every
    output. Anything else, including an extent that is not one, an axis that
    is not an integer, an operand with no shape, or a body whose abstract
    evaluation fails, takes the real ``vmap``. Nothing is ever staged and
    discarded, so a refusal leaves no dead equations behind.
    """
    mapped = jax.vmap(fn, in_axes=in_axes, out_axes=out_axes)
    count = len(operands)
    axes = in_axes if isinstance(in_axes, tuple) else (in_axes,) * count
    if len(axes) != count or not count:
        return mapped(*operands)
    extents = set()
    for operand, axis in zip(operands, axes):
        if axis is None:
            # Broadcast: one value for every lane, so it has no extent of its
            # own and its lane value is itself.
            continue
        shape = getattr(operand, "shape", None)
        if shape is None or not isinstance(axis, int) or not 0 <= axis < len(shape):
            return mapped(*operands)
        extents.add(shape[axis])
    if extents != {1}:
        return mapped(*operands)
    lane = [
        operand if axis is None else operand[(slice(None),) * axis + (0,)]
        for operand, axis in zip(operands, axes)
    ]
    try:
        reference = jax.eval_shape(mapped, *operands)
        direct = jax.eval_shape(fn, *lane)
    except Exception:  # noqa: BLE001 -- any refusal means take the map
        return mapped(*operands)
    if not isinstance(reference, tuple) or not isinstance(direct, tuple):
        return mapped(*operands)
    outs = out_axes if isinstance(out_axes, tuple) else (out_axes,) * len(direct)
    if len(outs) != len(direct) or len(direct) != len(reference):
        return mapped(*operands)
    for one, whole, axis in zip(direct, reference, outs):
        if not isinstance(axis, int) or not 0 <= axis <= len(one.shape):
            return mapped(*operands)
        widened = one.shape[:axis] + (1,) + one.shape[axis:]
        if widened != whole.shape or one.dtype != whole.dtype:
            return mapped(*operands)
    return tuple(
        jnp.expand_dims(result, axis)
        for result, axis in zip(fn(*lane), outs)
    )


def _f_foldable(kind, accumulator):
    """Whether this accumulator's dtype makes rule JAXGEN-10's fold exact.

    A tree reduction is the same operations in a different order, which is the
    same *value* only where the operation is associative and exact. Boolean
    ``or`` and integer addition are both; floating-point addition is neither.
    So "this fold is exact" is a claim about the accumulator's dtype -- and the
    emitter cannot check it, because the accumulator is initialized at the top
    of the kernel, outside the nest being folded.

    It is checked here instead, beside ``_f_liftable``, against the real dtype.
    A float accumulator that something counted into takes the scan rather than
    quietly getting a different answer; the relaxed key is the way to ask for
    the tree form anyway.
    """
    dtype = jnp.asarray(accumulator).dtype
    if kind == "bool":
        return dtype == jnp.bool_
    return bool(jnp.issubdtype(dtype, jnp.integer))


def _f_last_true(mask, values, incoming, order=None):
    """The last element of ``values`` where ``mask`` is true, else ``incoming``.

    What a scan leaves in a scalar its body assigns only under a guard. Rule
    JAXGEN-15 masks a loop whose bounds are tracers, so a lane temporary the
    loop keeps is not the *last lane's* value but the value at the last lane
    the guard admitted -- and the incoming one if it admitted none.

    ``_f_last`` is the unguarded case and stays the unguarded case: this is
    only reached where a mask exists.

    **Which cell is "last" depends on which loop was outer**, and ``order``
    is how the caller says so: the destination axes in the source's nesting
    order, outermost first. The scan's last trip is the largest index of the
    outermost loop, and within it the largest of the next, so transposing into
    that order and flattening row-major finds exactly that cell.

    For rule JAXGEN-15 the order never mattered and the argument used to say
    so: its guard names one axis, the mask is a product of per-axis ranges,
    and the last admitted cell is the largest admitted index on every axis at
    once -- which row-major finds whichever way the loops nested. M5 hands
    this an arm's *data-dependent* test, and that argument does not carry
    over: at 2x2 two of the sixteen sign patterns already disagree.

    A ``values`` of lower rank than ``order`` is left alone: it does not vary
    along the axes it is missing, so every cell of those gives the same
    answer and the order among them cannot change the value. A ``values`` that
    is a *scalar* is the limit of that and is answered directly.
    """
    values = jnp.asarray(values)
    if values.ndim == 0:
        # The arm assigned a *constant* -- ``l_spur_supersat = .true.`` under a
        # data-dependent test -- so the inlined value is one scalar and not an
        # array over the lift. Every admitted lane holds the same thing, so
        # "the last admitted one" is that thing wherever the mask is true at
        # all, and the order among the lanes cannot matter. Broadcasting it to
        # the mask's shape would answer the same and allocate a lane array to
        # do it.
        return jnp.where(jnp.any(jnp.asarray(mask)), values, _f_cast(incoming, values))
    # Broadcast *before* flattening: the mask names one axis, so it arrives
    # with singletons for the others and flattening it first would give a
    # shorter vector than the values.
    full_mask = jnp.broadcast_to(jnp.asarray(mask), values.shape)
    if order is not None and len(order) == values.ndim:
        values = jnp.transpose(values, order)
        full_mask = jnp.transpose(full_mask, order)
    flat_mask = jnp.reshape(full_mask, (-1,))
    flat = jnp.reshape(values, (-1,))
    if flat.size == 0:
        return incoming
    positions = jnp.arange(flat.size)
    last = jnp.max(jnp.where(flat_mask, positions, -1))
    return jnp.where(last < 0, _f_cast(incoming, flat), flat[jnp.maximum(last, 0)])


def _f_pick(test, when_true, when_false):
    """One of two already-computed slices, selected the way the branch was.

    Rule JAXGEN-9 looks through a two-arm branch whose arms write the same
    slice of the same array -- CLUBB writes a field's boundary plane one way
    on an ascending grid and another on a descending one -- so that the
    interior and both boundaries can be joined. Collapsing the branch to a
    value is what makes the boundary a *piece* rather than a statement.

    A traced test becomes ``jnp.where``, which is what a hand port writes
    (``lower = where(is_ascending, lower_asc, lower_desc)``) and what rule
    JAXGEN-4 already does to a guard inside a lifted lane: both sides are
    evaluated on every lane. A test that is concrete at trace time selects
    instead, so a branch over a static argument still costs nothing and a
    static value on the chosen side stays static rather than being staged
    into an array.

    Unlike the branch it replaces this is not lazy -- both sides are
    arguments, so both are evaluated. That is why the rule only does this
    where both arms are lifted slice writes, whose values are slices of
    arrays that exist either way.
    """
    if isinstance(test, jax.core.Tracer):
        return jnp.where(test, when_true, when_false)
    return when_true if test else when_false


def _f_splice(dst, axis, keys, values):
    """One ``concatenate`` where a run of slice updates tiles an axis.

    CLUBB writes a field's interior levels in a loop and each of its two
    boundary levels separately, so a lifted ``zt2zm`` becomes three updates of
    one array over three disjoint level ranges that together are the whole
    axis. A hand-written port builds that array with one ``concatenate``
    instead, and under the flags this backend is measured with -- algebraic
    simplification off -- XLA will not turn the one into the other.

    Whether the pieces really do tile the axis cannot be decided where the code
    is emitted, because the bounds are expressions there. It is decided here,
    against the real shapes, and **everything** about it is checked rather than
    assumed: one index per axis, the differing axis covered from 0 to its
    extent by consecutive pieces in order, every other axis covered whole, no
    step, no traced bound, and each piece exactly the shape that slot needs.
    Anything else falls back to the updates themselves, applied in the order
    they were written, which is what the caller would have emitted anyway.

    Byte-equal by construction when it does fire: every element of the result
    comes from exactly one piece, and from the same piece it would have come
    from, cast to the destination's dtype the way ``.at[...].set`` casts.
    """

    def written():
        out = dst
        for key, value in zip(keys, values):
            out = out.at[key].set(value)
        return out

    shape = getattr(dst, "shape", None)
    if shape is None or not isinstance(axis, int) or not 0 <= axis < len(shape):
        return written()
    ranges = []
    for key, value in zip(keys, values):
        index = key if isinstance(key, tuple) else (key,)
        if len(index) != len(shape):
            return written()
        for position, item in enumerate(index):
            if position == axis:
                continue
            if not _f_whole_slice(item, shape[position]):
                return written()
        span = index[axis]
        if isinstance(span, slice):
            if span.step is not None:
                return written()
            start, stop = span.start, span.stop
            if start is None:
                start = 0
            if stop is None:
                stop = shape[axis]
            piece = value
        elif not isinstance(span, bool) and isinstance(span, (int, np.integer)):
            start, stop = int(span), int(span) + 1
            piece = jnp.expand_dims(jnp.asarray(value), axis)
        else:
            return written()
        if isinstance(start, bool) or not isinstance(start, (int, np.integer)):
            return written()
        if isinstance(stop, bool) or not isinstance(stop, (int, np.integer)):
            return written()
        wanted = tuple(
            int(stop) - int(start) if position == axis else extent
            for position, extent in enumerate(shape)
        )
        if getattr(piece, "shape", None) != wanted:
            return written()
        ranges.append((int(start), int(stop), piece))
    # The interior of a field is written before its boundaries, so the pieces
    # do not arrive in axis order. Sorting them is only safe because the tiling
    # test below is what accepts the run at all: consecutive from 0 to the
    # extent means no two pieces overlap, so no element is written twice and
    # the order they were written in cannot matter.
    ranges.sort(key=lambda span: span[0])
    filled = 0
    for start, stop, _piece in ranges:
        if start != filled:
            return written()
        filled = stop
    if filled != shape[axis] or not ranges:
        return written()
    return jnp.concatenate([_f_cast(piece, dst) for _, _, piece in ranges], axis=axis)


def _f_whole_slice(item, extent):
    """Whether this index is a plain slice covering all ``extent`` of its axis."""
    if not isinstance(item, slice) or item.step is not None:
        return False
    start, stop = item.start, item.stop
    if start is not None and (isinstance(start, bool) or not isinstance(start, (int, np.integer))):
        return False
    if stop is not None and (isinstance(stop, bool) or not isinstance(stop, (int, np.integer))):
        return False
    if not isinstance(extent, (int, np.integer)):
        return False
    return (start is None or int(start) == 0) and (stop is None or int(stop) == int(extent))


def _f_bands(dst, key, bands, values):
    """One construction where a run of writes fills the bands of one matrix.

    CLUBB's solvers build a banded matrix a band at a time -- ``lhs(1,i,k)``,
    ``lhs(2,i,k)``, ``lhs(3,i,k)`` in three statements of one loop body -- and
    once that body is lifted each of those is a scatter over the whole lifted
    slice. A hand-written port stacks the bands and writes them once. Rule
    JAXGEN-18 emits that here: ``key`` is the index tuple the run shares with
    ``None`` where the band went, ``bands`` are the positions in source order
    and ``values`` are their values, moved rather than recomputed.

    What the emitter cannot know is checked here, against the real shapes and
    the real indices, and **all** of it: exactly one hole in the key, a
    trace-time integer for every band, no band twice, the bands together a
    consecutive stretch of their axis, every other position a plain index that
    contributes a dimension or drops one, and every value a shape its slot can
    take. Anything else applies the writes themselves, in the order they were
    written, which is what the caller would have emitted.

    Byte-equal by construction when it does fire: each value is the expression
    it was, cast to the destination's dtype the way ``.at[...].set`` casts it,
    and lands in the band it named. The bands are sorted into axis order on the
    way into the stack, which is safe for the same reason it is in
    ``_f_splice``: they are distinct and consecutive, so no cell is written
    twice and the order they were written in cannot matter.
    """

    def written():
        out = dst
        for at, band in enumerate(bands):
            spelled = tuple(band if item is None else item for item in key)
            out = _f_put(out, spelled, values[at])
        return out

    shape = getattr(dst, "shape", None)
    if shape is None or not isinstance(key, tuple) or len(key) > len(shape):
        return written()
    holes = [position for position, item in enumerate(key) if item is None]
    if len(holes) != 1 or len(bands) != len(values) or len(bands) < 2:
        return written()
    (axis,) = holes
    positions = []
    for band in bands:
        if isinstance(band, bool) or not isinstance(band, (int, np.integer)) or int(band) < 0:
            return written()
        positions.append(int(band))
    if len(set(positions)) != len(positions):
        return written()
    lowest = min(positions)
    if sorted(positions) != list(range(lowest, lowest + len(positions))):
        return written()
    # The shape one value has to be: a dimension per axis the key slices,
    # nothing where it takes a single index, and whatever is left over at the
    # end. The band's own axis is the hole and contributes nothing yet.
    sized = []
    depth = 0
    for position, item in enumerate(key):
        extent = shape[position]
        if position == axis:
            if not isinstance(extent, (int, np.integer)) or lowest + len(positions) > int(extent):
                return written()
            continue
        if isinstance(item, slice):
            if not _f_static_slice(item, extent):
                return written()
            sized.append(len(range(*item.indices(int(extent)))))
            if position < axis:
                depth += 1
        elif getattr(item, "ndim", 0) != 0 or isinstance(item, (tuple, list)):
            return written()
    wanted = (*sized, *shape[len(key) :])
    pieces = []
    for value in values:
        piece = _f_cast(value, dst)
        given = getattr(piece, "shape", None)
        if given is None:
            return written()
        if given != wanted:
            # ``.at[...].set`` stretches a piece into its slot -- a band of
            # zeros is written as the scalar ``0.0`` -- and ``stack`` does
            # not, so the stretch happens here, by the same rule.
            if not _f_stretches(given, wanted):
                return written()
            piece = jnp.broadcast_to(piece, wanted)
        pieces.append(piece)
    order = sorted(range(len(positions)), key=lambda at: positions[at])
    # Staged to the destination's *strong* dtype, for ``_f_fill``'s reason: a
    # band written as the Python scalar ``0.0`` is weakly typed, a stack of
    # weak pieces is weak, and where the bands cover the destination whole
    # that stack becomes the array itself and would promote differently at the
    # next operation than the scattered-into one. A no-op on anything already
    # strong, which is every value the emitter casts.
    stacked = jnp.asarray(jnp.stack([pieces[at] for at in order], axis=depth), dtype=dst.dtype)
    merged = tuple(slice(lowest, lowest + len(positions)) if item is None else item for item in key)
    return _f_put(dst, merged, stacked)


def _f_stretches(given, wanted):
    """Whether a piece of this shape is what ``.at[...].set`` would stretch
    into that slot: right-aligned, each axis the slot's extent or one.

    Asked rather than caught, because a piece that does not fit is a run this
    rule declines, not an error -- the writes it falls back to are what the
    emitter wrote.
    """
    if len(given) > len(wanted):
        return False
    offset = len(wanted) - len(given)
    for position, size in enumerate(given):
        if size != wanted[position + offset] and size != 1:
            return False
    return True


def _f_static_slice(item, extent):
    """Whether this slice is one the emitter can be held to: trace-time bounds
    against a trace-time extent, so what it selects is known here."""
    if not isinstance(extent, (int, np.integer)):
        return False
    for part in (item.start, item.stop, item.step):
        if part is None:
            continue
        if isinstance(part, bool) or not isinstance(part, (int, np.integer)):
            return False
    return True


def _f_fill(value, like):
    """``like.at[...].set(value)`` without the destination.

    A local allocated with ``jnp.zeros`` and filled by one elementwise
    statement is materialized, scattered into and thrown away, all to end up
    holding the value the statement computed. Rule JAXGEN-19 emits this
    instead, and it is the same three things ``.at[...].set`` does to the
    value and nothing else: broadcast it to the destination's shape, cast it
    to the destination's dtype, and give it the destination's strong type --
    a Python scalar's weak dtype would otherwise promote differently at the
    next operation than the array it replaces would have.

    ``like`` is read for its shape and its dtype only, which is why the
    allocation it comes from can stay where it is and still cost nothing.
    """
    staged = jnp.asarray(value, dtype=like.dtype)
    return staged if staged.shape == like.shape else jnp.broadcast_to(staged, like.shape)


_ESCAPES = ("_host", "_f_ecall")
"""Names whose presence in a loop body means a dead trip must not run it.

``_host.<name>`` is the NumPy anchor's own function, kept on the host where
the backend could not lower an intra-module call; ``_f_ecall`` broadcasts an
ELEMENTAL procedure through ``lax.map``. Both leave the trace, so a trip the
mask would discard would still have happened.
"""


def _f_maskable(body):
    """Whether this loop body may be run on a trip that is then masked away.

    Read off the body's code object and the code objects nested in it -- the
    emitted ``_body_N`` closes over its arms rather than inlining them -- so
    the question is answered before anything is staged. A name this cannot
    resolve is not a reason to allow it: the test is for absence, and anything
    it cannot see keeps the conditional.
    """
    seen, stack = set(), [getattr(body, "__code__", None)]
    while stack:
        code = stack.pop()
        if code is None or id(code) in seen:
            continue
        seen.add(id(code))
        if any(name in _ESCAPES for name in code.co_names + code.co_freevars):
            return False
        stack.extend(c for c in code.co_consts if isinstance(c, types.CodeType))
    return True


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

        if _PEEL_SINGLETON_SCANS and int(hi) - int(lo) == 1 and _f_peelable(body, indices, init):
            # Rule JAXGEN-2: one trip, so the scan is the body, and the body
            # runs exactly once. The index is the element the scan would have
            # sliced -- the same int32 scalar of shape (), and inside a jit
            # trace, where a kernel calls this, as much a tracer as the scan's
            # own index is. Called outside a trace it is concrete instead, and
            # a branch on it then takes the Python arm of the emitter's dual
            # form rather than the cond arm: the same choice ``_f_concrete``
            # makes for every other concrete value.
            #
            # A descending or non-unit DO is already an ascending unit loop by
            # the time it reaches here -- the backend hoisted its bounds and
            # put the index remapping inside the body -- so peeling the trip
            # keeps that remapping and cannot reverse or restride anything.
            return body(indices[0], init)

        carry, _ = lax.scan(step, init, indices)
        return carry
    if isinstance(ceiling, static):
        if int(ceiling) <= 0:
            return init
        trips = jnp.asarray(hi, dtype=jnp.int32) - jnp.asarray(lo, dtype=jnp.int32)
        start = jnp.asarray(lo, dtype=jnp.int32)

        masked = _MASK_BOUNDED_TRIPS and _f_maskable(body)
        if masked:
            # Rule JAXGEN-23. Both forms have to produce the same carry, and
            # that is checked abstractly before either is staged: ``where``
            # would happily promote a trip whose body returns a wider dtype,
            # where ``lax.cond`` refuses it, and a rule that is byte-equal
            # only when the body happens to agree is not byte-equal.
            probe = jnp.zeros((), jnp.int32)
            try:
                out = jax.eval_shape(lambda c: body(start + probe, c), init)
            # Any refusal at all keeps the conditional: the question is whether
            # the two forms agree, and a body that cannot be evaluated
            # abstractly has not answered it.
            except Exception:
                masked = False
            else:
                leaves = jax.tree.leaves(out)
                incoming = jax.tree.leaves(init)
                masked = len(leaves) == len(incoming) and all(
                    a.shape == jnp.shape(b) and a.dtype == jnp.result_type(b)
                    for a, b in zip(leaves, incoming, strict=True)
                )

        def bounded(carry, r):
            live = r < trips
            if masked:
                return (
                    jax.tree.map(
                        lambda new, old: jnp.where(live, new, old),
                        body(start + r, carry),
                        carry,
                    ),
                    None,
                )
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


def _f_trip_ends(lo, hi, step):
    """``(trips, last index)`` for a Fortran DO, or ``(None, None)``.

    Rule JAXGEN-24 needs both before its guard can ask whether the search's
    reads are inside their axis, and *neither* may be arithmetic in the
    guard's own argument list: a bound narrowed by ``_f_min_int`` is None
    where the narrowing could not be done, and ``None - 1`` raises where the
    whole point is to fall back. So the arithmetic is here, after the type
    test, and a domain with no trips answers None as well -- an empty search
    has no first hit, and its scan does nothing, which is the same answer.
    """
    for value in (lo, hi, step):
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
            return None, None
    if int(step) == 0:
        return None, None
    trips = len(range(int(lo), int(hi), int(step)))
    if not trips:
        return None, None
    return trips, int(lo) + (trips - 1) * int(step)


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
    the fold order, as _f_vdot does. A DIM reduction is XLA's.

    Under rule JAXGEN-8's ``fast_reductions`` the whole-array fold is a tree
    too. It is the same admission the emitted folds get -- a sum in a
    different order is a different number, judged at the tolerance tier and
    never in the bit-exact profile -- and it is here rather than in the
    emitter because this loop is the *shim's*, not a kernel's: on the accepted
    package it is eighteen of the surviving ``while``s and no emission pass
    can see it.
    """
    if axis is not None:
        return jnp.sum(a, axis=axis)
    af = jnp.ravel(a, order="F")
    if _FAST_REDUCTIONS:
        return jnp.sum(af)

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
