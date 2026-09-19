"""Stand-in for Fortran module histfilemod, written by RecastEngine.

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

MAX_TAPES = 6  # histFileMod.f90:50
MAX_FLDS = 2500  # histFileMod.f90:51
MAX_NAMLEN = 64  # histFileMod.f90:52
HIST_DIM_NAME_LENGTH = 16  # histFileMod.f90:53
HIST_DATE_STR_LEN = 8  # histFileMod.f90:54
NO_SNOW_MIN = 1  # histFileMod.f90:60
NO_SNOW_NORMAL = 1  # histFileMod.f90:61
NO_SNOW_ZERO = 2  # histFileMod.f90:62
NO_SNOW_MAX = 2  # histFileMod.f90:63
NO_SNOW_UNSET = (NO_SNOW_MIN - 1)  # histFileMod.f90:64
NTAPES = 0  # histFileMod.f90:68
HIST_NDENS = 2  # histFileMod.f90:75
HIST_FINCL1 = ' '  # histFileMod.f90:91
HIST_FINCL2 = ' '  # histFileMod.f90:93
HIST_FINCL3 = ' '  # histFileMod.f90:95
HIST_FINCL4 = ' '  # histFileMod.f90:97
HIST_FINCL5 = ' '  # histFileMod.f90:99
HIST_FINCL6 = ' '  # histFileMod.f90:101
HIST_FEXCL1 = ' '  # histFileMod.f90:107
HIST_FEXCL2 = ' '  # histFileMod.f90:109
HIST_FEXCL3 = ' '  # histFileMod.f90:111
HIST_FEXCL4 = ' '  # histFileMod.f90:113
HIST_FEXCL5 = ' '  # histFileMod.f90:115
HIST_FEXCL6 = ' '  # histFileMod.f90:117
MAX_CHARS = 256  # histFileMod.f90:162
MAX_SUBS = 100  # histFileMod.f90:163
NUM_SUBS = 0  # histFileMod.f90:164
MAX_MAPFLDS = 2500  # histFileMod.f90:227
NFMASTER = 0  # histFileMod.f90:243
TIMECONST3DVARS_FILENAME = ' '  # histFileMod.f90:262
TIMECONST3DVARS = ' '  # histFileMod.f90:263

max_tapes = MAX_TAPES
max_flds = MAX_FLDS
max_namlen = MAX_NAMLEN
hist_dim_name_length = HIST_DIM_NAME_LENGTH
hist_date_str_len = HIST_DATE_STR_LEN
no_snow_min = NO_SNOW_MIN
no_snow_normal = NO_SNOW_NORMAL
no_snow_zero = NO_SNOW_ZERO
no_snow_max = NO_SNOW_MAX
no_snow_unset = NO_SNOW_UNSET
ntapes = NTAPES
hist_ndens = HIST_NDENS
hist_fincl1 = HIST_FINCL1
hist_fincl2 = HIST_FINCL2
hist_fincl3 = HIST_FINCL3
hist_fincl4 = HIST_FINCL4
hist_fincl5 = HIST_FINCL5
hist_fincl6 = HIST_FINCL6
hist_fexcl1 = HIST_FEXCL1
hist_fexcl2 = HIST_FEXCL2
hist_fexcl3 = HIST_FEXCL3
hist_fexcl4 = HIST_FEXCL4
hist_fexcl5 = HIST_FEXCL5
hist_fexcl6 = HIST_FEXCL6
max_chars = MAX_CHARS
max_subs = MAX_SUBS
num_subs = NUM_SUBS
max_mapflds = MAX_MAPFLDS
nfmaster = NFMASTER
timeconst3dvars_filename = TIMECONST3DVARS_FILENAME
timeconst3dvars = TIMECONST3DVARS

elmptr_rs = _Record()
elmptr_ra = _Record()
masterlist = _Record()
tape = _Record()
nfid = _Record()
ncid_hist = _Record()

def __getattr__(name):
    raise AttributeError(
        f'histfilemod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
