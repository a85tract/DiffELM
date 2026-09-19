"""Stand-in for Fortran module elm_time_manager, written by RecastEngine.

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

NO_LEAP_C = 'NO_LEAP'  # elm_time_manager.f90:64
GREGORIAN_C = 'GREGORIAN'  # elm_time_manager.f90:65
CALENDAR = NO_LEAP_C  # elm_time_manager.f90:71
UNINIT_INT = (-999999999)  # elm_time_manager.f90:73
UNINIT_R8 = np.float64(np.float32((-np.float32('999999999.0'))))  # elm_time_manager.f90:74
DTIME = UNINIT_INT  # elm_time_manager.f90:77
DTIME_RAD = UNINIT_INT  # elm_time_manager.f90:77
NSTEP_RAD_PREV = UNINIT_INT  # elm_time_manager.f90:77
NELAPSE = UNINIT_INT  # elm_time_manager.f90:83
START_YMD = UNINIT_INT  # elm_time_manager.f90:83
START_TOD = 0  # elm_time_manager.f90:83
STOP_YMD = UNINIT_INT  # elm_time_manager.f90:83
STOP_TOD = 0  # elm_time_manager.f90:83
REF_YMD = UNINIT_INT  # elm_time_manager.f90:83
REF_TOD = 0  # elm_time_manager.f90:83
RST_STEP_SEC = UNINIT_INT  # elm_time_manager.f90:96
RST_START_YMD = UNINIT_INT  # elm_time_manager.f90:97
RST_START_TOD = UNINIT_INT  # elm_time_manager.f90:98
RST_REF_YMD = UNINIT_INT  # elm_time_manager.f90:99
RST_REF_TOD = UNINIT_INT  # elm_time_manager.f90:100
RST_CURR_YMD = UNINIT_INT  # elm_time_manager.f90:101
RST_CURR_TOD = UNINIT_INT  # elm_time_manager.f90:102
PERPETUAL_YMD = UNINIT_INT  # elm_time_manager.f90:105
NESTEP = UNINIT_INT  # elm_time_manager.f90:109
NSSTEP = 0  # elm_time_manager.f90:110
NEXTSW_CDAY = UNINIT_R8  # elm_time_manager.f90:114

no_leap_c = NO_LEAP_C
gregorian_c = GREGORIAN_C
calendar = CALENDAR
uninit_int = UNINIT_INT
uninit_r8 = UNINIT_R8
dtime = DTIME
dtime_rad = DTIME_RAD
nstep_rad_prev = NSTEP_RAD_PREV
nelapse = NELAPSE
start_ymd = START_YMD
start_tod = START_TOD
stop_ymd = STOP_YMD
stop_tod = STOP_TOD
ref_ymd = REF_YMD
ref_tod = REF_TOD
rst_step_sec = RST_STEP_SEC
rst_start_ymd = RST_START_YMD
rst_start_tod = RST_START_TOD
rst_ref_ymd = RST_REF_YMD
rst_ref_tod = RST_REF_TOD
rst_curr_ymd = RST_CURR_YMD
rst_curr_tod = RST_CURR_TOD
perpetual_ymd = PERPETUAL_YMD
nestep = NESTEP
nsstep = NSSTEP
nextsw_cday = NEXTSW_CDAY

tm_cal = _Record()
tm_clock = _Record()
tm_perp_date = _Record()

# Recorded inputs: the value the run held for each argument-less function
# of this module the unit calls, set by the flat adapter before the body
# runs (the plan's ``<module>__<function>``; RecastEngine #96).
_answers = {}


def get_step_size():
    if 'get_step_size' in _answers:
        return _answers['get_step_size']
    raise RuntimeError(
        "elm_time_manager.get_step_size: argument-less framework function; no framework answer "
        "and no recorded input -- the flat plan carries it as elm_time_manager__get_step_size, and the "
        "adapter sets elm_time_manager_numpy._answers['get_step_size'] from the recording"
    )


def __getattr__(name):
    raise AttributeError(
        f'elm_time_manager.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
