"""Stand-in for Fortran module shr_infnan_mod, written by RecastEngine.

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

shr_infnan_nan = np.nan
shr_infnan_posinf = np.inf
shr_infnan_neginf = -np.inf
nan = np.nan
def shr_infnan_isnan(x):
    return np.isnan(x)

def __getattr__(name):
    raise AttributeError(
        f'shr_infnan_mod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
