"""Stand-in for Fortran module decompmod, written by RecastEngine.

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

BOUNDS_SUBGRID_GRIDCELL = 1  # decompMod.f90:23
BOUNDS_SUBGRID_TOPOUNIT = 2  # decompMod.f90:24
BOUNDS_SUBGRID_LANDUNIT = 3  # decompMod.f90:25
BOUNDS_SUBGRID_COLUMN = 4  # decompMod.f90:26
BOUNDS_SUBGRID_PATCH = 5  # decompMod.f90:27
BOUNDS_SUBGRID_COHORT = 6  # decompMod.f90:28
BOUNDS_LEVEL_PROC = 1  # decompMod.f90:32
BOUNDS_LEVEL_CLUMP = 2  # decompMod.f90:33

bounds_subgrid_gridcell = BOUNDS_SUBGRID_GRIDCELL
bounds_subgrid_topounit = BOUNDS_SUBGRID_TOPOUNIT
bounds_subgrid_landunit = BOUNDS_SUBGRID_LANDUNIT
bounds_subgrid_column = BOUNDS_SUBGRID_COLUMN
bounds_subgrid_patch = BOUNDS_SUBGRID_PATCH
bounds_subgrid_cohort = BOUNDS_SUBGRID_COHORT
bounds_level_proc = BOUNDS_LEVEL_PROC
bounds_level_clump = BOUNDS_LEVEL_CLUMP

procinfo = _Record()
clumps = _Record()
ldecomp = _Record()
gsmap_lnd_gdc2glo = _Record()
gsmap_gce_gdc2glo = _Record()
gsmap_top_gdc2glo = _Record()
gsmap_lun_gdc2glo = _Record()
gsmap_col_gdc2glo = _Record()
gsmap_patch_gdc2glo = _Record()
gsmap_cohort_gdc2glo = _Record()

def __getattr__(name):
    raise AttributeError(
        f'decompmod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
