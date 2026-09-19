"""Stand-in for Fortran module allocationmod, written by RecastEngine.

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

SUPLNALL = 'ALL'  # AllocationMod.f90:90
SUPLNNON = 'NONE'  # AllocationMod.f90:91
SUPLNITRO = SUPLNNON  # AllocationMod.f90:92
SUPLPALL = 'ALL'  # AllocationMod.f90:94
SUPLPNON = 'NONE'  # AllocationMod.f90:95
SUPLPHOS = SUPLPALL  # AllocationMod.f90:96
E_PLANT_SCALAR = np.float64('0.0000125')  # AllocationMod.f90:134
E_DECOMP_SCALAR = np.float64('0.05')  # AllocationMod.f90:137

suplnall = SUPLNALL
suplnnon = SUPLNNON
suplnitro = SUPLNITRO
suplpall = SUPLPALL
suplpnon = SUPLPNON
suplphos = SUPLPHOS
e_plant_scalar = E_PLANT_SCALAR
e_decomp_scalar = E_DECOMP_SCALAR

allocparamsinst = _Record()

nu_com_leaf_physiology = False

def __getattr__(name):
    raise AttributeError(
        f'allocationmod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
