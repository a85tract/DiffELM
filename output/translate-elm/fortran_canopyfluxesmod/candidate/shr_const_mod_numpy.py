"""Stand-in for Fortran module shr_const_mod, written by RecastEngine.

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

SHR_CONST_PI = np.float64('3.14159265358979323846')  # shr_const_mod.f90:18
SHR_CONST_CDAY = np.float64('86400.0')  # shr_const_mod.f90:19
SHR_CONST_SDAY = np.float64('86164.0')  # shr_const_mod.f90:20
SHR_CONST_OMEGA = ((np.float64('2.0') * SHR_CONST_PI) / SHR_CONST_SDAY)  # shr_const_mod.f90:21
SHR_CONST_REARTH = np.float64('6.37122e6')  # shr_const_mod.f90:22
SHR_CONST_G = np.float64('9.80616')  # shr_const_mod.f90:23
SHR_CONST_STEBOL = np.float64('5.670374419e-8')  # shr_const_mod.f90:25
SHR_CONST_BOLTZ = np.float64('1.38065e-23')  # shr_const_mod.f90:26
SHR_CONST_AVOGAD = np.float64('6.02214e26')  # shr_const_mod.f90:27
SHR_CONST_RGAS = (SHR_CONST_AVOGAD * SHR_CONST_BOLTZ)  # shr_const_mod.f90:28
SHR_CONST_MWDAIR = np.float64('28.966')  # shr_const_mod.f90:29
SHR_CONST_MWWV = np.float64('18.016')  # shr_const_mod.f90:30
SHR_CONST_MWC = np.float64('12.0107')  # shr_const_mod.f90:31
SHR_CONST_MWO = np.float64('15.9994')  # shr_const_mod.f90:32
SHR_CONST_MWCO2 = np.float64('44.0095')  # shr_const_mod.f90:33
SHR_CONST_MWFE = np.float64('55.845')  # shr_const_mod.f90:34
SHR_CONST_RDAIR = (SHR_CONST_RGAS / SHR_CONST_MWDAIR)  # shr_const_mod.f90:35
SHR_CONST_RWV = (SHR_CONST_RGAS / SHR_CONST_MWWV)  # shr_const_mod.f90:36
SHR_CONST_ZVIR = (((SHR_CONST_RWV / SHR_CONST_RDAIR)) - np.float64('1.0'))  # shr_const_mod.f90:37
SHR_CONST_KARMAN = np.float64('0.4')  # shr_const_mod.f90:38
SHR_CONST_PSTD = np.float64('101325.0')  # shr_const_mod.f90:39
SHR_CONST_PDB = np.float64('0.0112372')  # shr_const_mod.f90:40
SHR_CONST_TKTRIP = np.float64('273.16')  # shr_const_mod.f90:42
SHR_CONST_TKFRZ = np.float64('273.15')  # shr_const_mod.f90:43
SHR_CONST_TKFRZSW = (SHR_CONST_TKFRZ - np.float64('1.8'))  # shr_const_mod.f90:44
SHR_CONST_ZSRFLYR = np.float64('3.0')  # shr_const_mod.f90:45
SHR_CONST_RHODAIR = (SHR_CONST_PSTD / ((SHR_CONST_RDAIR * SHR_CONST_TKFRZ)))  # shr_const_mod.f90:47
SHR_CONST_RHOFW = np.float64('1.000e3')  # shr_const_mod.f90:49
SHR_CONST_RHOSW = np.float64('1.026e3')  # shr_const_mod.f90:50
SHR_CONST_RHOICE = np.float64('0.917e3')  # shr_const_mod.f90:51
SHR_CONST_CPDAIR = np.float64('1.00464e3')  # shr_const_mod.f90:52
SHR_CONST_CPWV = np.float64('1.810e3')  # shr_const_mod.f90:53
SHR_CONST_CPVIR = (((SHR_CONST_CPWV / SHR_CONST_CPDAIR)) - np.float64('1.0'))  # shr_const_mod.f90:54
SHR_CONST_CPFW = np.float64('4.188e3')  # shr_const_mod.f90:55
SHR_CONST_CPSW = np.float64('3.996e3')  # shr_const_mod.f90:56
SHR_CONST_CPICE = np.float64('2.11727e3')  # shr_const_mod.f90:57
SHR_CONST_LATICE = np.float64('3.337e5')  # shr_const_mod.f90:58
SHR_CONST_LATVAP = np.float64('2.501e6')  # shr_const_mod.f90:59
SHR_CONST_LATSUB = (SHR_CONST_LATICE + SHR_CONST_LATVAP)  # shr_const_mod.f90:60
SHR_CONST_CONDICE = np.float64('2.1')  # shr_const_mod.f90:62
SHR_CONST_KAPPA_LAND_ICE = (SHR_CONST_CONDICE / ((SHR_CONST_RHOICE * SHR_CONST_CPICE)))  # shr_const_mod.f90:63
SHR_CONST_TF0 = np.float64('6.22e-2')  # shr_const_mod.f90:65
SHR_CONST_DTF_DP = (-np.float64('7.43e-8'))  # shr_const_mod.f90:67
SHR_CONST_DTF_DS = (-np.float64('5.63e-2'))  # shr_const_mod.f90:69
SHR_CONST_DTF_DPDS = (-np.float64('1.74e-10'))  # shr_const_mod.f90:71
SHR_CONST_OCN_REF_SAL = np.float64('34.7')  # shr_const_mod.f90:73
SHR_CONST_ICE_REF_SAL = np.float64('4.0')  # shr_const_mod.f90:74
SHR_CONST_SPVAL = np.float64('1.0e30')  # shr_const_mod.f90:76
SHR_CONST_SPVAL_TOLMIN = (np.float64('0.99') * SHR_CONST_SPVAL)  # shr_const_mod.f90:77
SHR_CONST_SPVAL_TOLMAX = (np.float64('1.01') * SHR_CONST_SPVAL)  # shr_const_mod.f90:78
SHR_CONST_SPVAL_AERODEP = np.float64('1.e29')  # shr_const_mod.f90:79
SHR_CONST_VSMOW_18O = np.float64('2005.2e-6')  # shr_const_mod.f90:82
SHR_CONST_VSMOW_17O = np.float64('379.e-6')  # shr_const_mod.f90:83
SHR_CONST_VSMOW_16O = np.float64('0.997628')  # shr_const_mod.f90:84
SHR_CONST_VSMOW_D = np.float64('155.76e-6')  # shr_const_mod.f90:85
SHR_CONST_VSMOW_T = np.float64('1.85e-6')  # shr_const_mod.f90:86
SHR_CONST_VSMOW_H = np.float64('0.99984426')  # shr_const_mod.f90:87
SHR_CONST_RSTD_H2ODEV = np.float64('1.0')  # shr_const_mod.f90:89

shr_const_pi = SHR_CONST_PI
shr_const_cday = SHR_CONST_CDAY
shr_const_sday = SHR_CONST_SDAY
shr_const_omega = SHR_CONST_OMEGA
shr_const_rearth = SHR_CONST_REARTH
shr_const_g = SHR_CONST_G
shr_const_stebol = SHR_CONST_STEBOL
shr_const_boltz = SHR_CONST_BOLTZ
shr_const_avogad = SHR_CONST_AVOGAD
shr_const_rgas = SHR_CONST_RGAS
shr_const_mwdair = SHR_CONST_MWDAIR
shr_const_mwwv = SHR_CONST_MWWV
shr_const_mwc = SHR_CONST_MWC
shr_const_mwo = SHR_CONST_MWO
shr_const_mwco2 = SHR_CONST_MWCO2
shr_const_mwfe = SHR_CONST_MWFE
shr_const_rdair = SHR_CONST_RDAIR
shr_const_rwv = SHR_CONST_RWV
shr_const_zvir = SHR_CONST_ZVIR
shr_const_karman = SHR_CONST_KARMAN
shr_const_pstd = SHR_CONST_PSTD
shr_const_pdb = SHR_CONST_PDB
shr_const_tktrip = SHR_CONST_TKTRIP
shr_const_tkfrz = SHR_CONST_TKFRZ
shr_const_tkfrzsw = SHR_CONST_TKFRZSW
shr_const_zsrflyr = SHR_CONST_ZSRFLYR
shr_const_rhodair = SHR_CONST_RHODAIR
shr_const_rhofw = SHR_CONST_RHOFW
shr_const_rhosw = SHR_CONST_RHOSW
shr_const_rhoice = SHR_CONST_RHOICE
shr_const_cpdair = SHR_CONST_CPDAIR
shr_const_cpwv = SHR_CONST_CPWV
shr_const_cpvir = SHR_CONST_CPVIR
shr_const_cpfw = SHR_CONST_CPFW
shr_const_cpsw = SHR_CONST_CPSW
shr_const_cpice = SHR_CONST_CPICE
shr_const_latice = SHR_CONST_LATICE
shr_const_latvap = SHR_CONST_LATVAP
shr_const_latsub = SHR_CONST_LATSUB
shr_const_condice = SHR_CONST_CONDICE
shr_const_kappa_land_ice = SHR_CONST_KAPPA_LAND_ICE
shr_const_tf0 = SHR_CONST_TF0
shr_const_dtf_dp = SHR_CONST_DTF_DP
shr_const_dtf_ds = SHR_CONST_DTF_DS
shr_const_dtf_dpds = SHR_CONST_DTF_DPDS
shr_const_ocn_ref_sal = SHR_CONST_OCN_REF_SAL
shr_const_ice_ref_sal = SHR_CONST_ICE_REF_SAL
shr_const_spval = SHR_CONST_SPVAL
shr_const_spval_tolmin = SHR_CONST_SPVAL_TOLMIN
shr_const_spval_tolmax = SHR_CONST_SPVAL_TOLMAX
shr_const_spval_aerodep = SHR_CONST_SPVAL_AERODEP
shr_const_vsmow_18o = SHR_CONST_VSMOW_18O
shr_const_vsmow_17o = SHR_CONST_VSMOW_17O
shr_const_vsmow_16o = SHR_CONST_VSMOW_16O
shr_const_vsmow_d = SHR_CONST_VSMOW_D
shr_const_vsmow_t = SHR_CONST_VSMOW_T
shr_const_vsmow_h = SHR_CONST_VSMOW_H
shr_const_rstd_h2odev = SHR_CONST_RSTD_H2ODEV

def __getattr__(name):
    raise AttributeError(
        f'shr_const_mod.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
