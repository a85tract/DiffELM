"""Stand-in for Fortran module accumulmod, written by RecastEngine.

Not a translation: the module is a stub under the frontend. Its
initialized entities are resolved from the source tree; framework
calls are answered the way a standalone run answers them."""

import numpy as np  # noqa: F401


class _Record:
    """A module variable of derived type: components are set by whoever
    drives the translation (the flat adapters, a harness)."""

    def __init__(self, **fields):
        self.__dict__.update(fields)

    def __getattr__(self, name):
        raise AttributeError(
            f'{name}: component not carried by the flat plan (left to the module)'
        )

ACCUMRESETVAL = (-np.float64('99999.'))  # accumulMod.f90:66
MAX_ACCUM = 100  # accumulMod.f90:68
NACCFLDS = 0  # accumulMod.f90:70

accumresetval = ACCUMRESETVAL
max_accum = MAX_ACCUM
naccflds = NACCFLDS

accum = _Record()

def __getattr__(name):
    raise AttributeError(
        f'accumulmod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
