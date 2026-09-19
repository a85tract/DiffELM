"""Stand-in for Fortran module elm_varcon, written by RecastEngine.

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
RPI = SHR_CONST_PI  # elm_varcon.f90:39
N_MELT = np.float64(np.float32('0.7'))  # elm_varcon.f90:45
E_ICE = np.float64(np.float32('6.0'))  # elm_varcon.f90:46
MU = np.float64(np.float32('0.13889'))  # elm_varcon.f90:47
SHR_CONST_G = np.float64('9.80616')  # shr_const_mod.f90:23
GRAV = SHR_CONST_G  # elm_varcon.f90:48
SHR_CONST_STEBOL = np.float64('5.670374419e-8')  # shr_const_mod.f90:25
SB = SHR_CONST_STEBOL  # elm_varcon.f90:49
SHR_CONST_KARMAN = np.float64('0.4')  # shr_const_mod.f90:38
VKC = SHR_CONST_KARMAN  # elm_varcon.f90:50
SHR_CONST_AVOGAD = np.float64('6.02214e26')  # shr_const_mod.f90:27
SHR_CONST_BOLTZ = np.float64('1.38065e-23')  # shr_const_mod.f90:26
SHR_CONST_RGAS = (SHR_CONST_AVOGAD * SHR_CONST_BOLTZ)  # shr_const_mod.f90:28
SHR_CONST_MWWV = np.float64('18.016')  # shr_const_mod.f90:30
SHR_CONST_RWV = (SHR_CONST_RGAS / SHR_CONST_MWWV)  # shr_const_mod.f90:36
RWAT = SHR_CONST_RWV  # elm_varcon.f90:51
SHR_CONST_MWDAIR = np.float64('28.966')  # shr_const_mod.f90:29
SHR_CONST_RDAIR = (SHR_CONST_RGAS / SHR_CONST_MWDAIR)  # shr_const_mod.f90:35
RAIR = SHR_CONST_RDAIR  # elm_varcon.f90:52
ROVERG = ((SHR_CONST_RWV / SHR_CONST_G) * np.float64('1000.'))  # elm_varcon.f90:53
SHR_CONST_CPFW = np.float64('4.188e3')  # shr_const_mod.f90:55
CPLIQ = SHR_CONST_CPFW  # elm_varcon.f90:54
SHR_CONST_CPICE = np.float64('2.11727e3')  # shr_const_mod.f90:57
CPICE = SHR_CONST_CPICE  # elm_varcon.f90:55
SHR_CONST_CPDAIR = np.float64('1.00464e3')  # shr_const_mod.f90:52
CPAIR = SHR_CONST_CPDAIR  # elm_varcon.f90:56
SHR_CONST_LATVAP = np.float64('2.501e6')  # shr_const_mod.f90:59
HVAP = SHR_CONST_LATVAP  # elm_varcon.f90:57
SHR_CONST_LATICE = np.float64('3.337e5')  # shr_const_mod.f90:58
SHR_CONST_LATSUB = (SHR_CONST_LATICE + SHR_CONST_LATVAP)  # shr_const_mod.f90:60
HSUB = SHR_CONST_LATSUB  # elm_varcon.f90:58
HFUS = SHR_CONST_LATICE  # elm_varcon.f90:59
SHR_CONST_RHOFW = np.float64('1.000e3')  # shr_const_mod.f90:49
DENH2O = SHR_CONST_RHOFW  # elm_varcon.f90:60
SHR_CONST_RHOICE = np.float64('0.917e3')  # shr_const_mod.f90:51
DENICE = SHR_CONST_RHOICE  # elm_varcon.f90:61
RGAS = SHR_CONST_RGAS  # elm_varcon.f90:62
TKAIR = np.float64('0.023')  # elm_varcon.f90:63
TKICE = np.float64('2.290')  # elm_varcon.f90:64
TKWAT = np.float64('0.57')  # elm_varcon.f90:65
SHR_CONST_TKFRZ = np.float64('273.15')  # shr_const_mod.f90:43
TFRZ = SHR_CONST_TKFRZ  # elm_varcon.f90:66
TCRIT = np.float64('2.5')  # elm_varcon.f90:67
O2_MOLAR_CONST = np.float64('0.209')  # elm_varcon.f90:68
ONEATM = np.float64('1.01325e5')  # elm_varcon.f90:69
BDSNO = np.float64('250.')  # elm_varcon.f90:71
BDFIRN = np.float64('730.')  # elm_varcon.f90:72
ALPHA_AERO = np.float64('1.0')  # elm_varcon.f90:73
TLSAI_CRIT = np.float64('2.0')  # elm_varcon.f90:74
WATMIN = np.float64('0.01')  # elm_varcon.f90:75
MM_EPSILON = np.float64('0.622')  # elm_varcon.f90:77
SHR_CONST_REARTH = np.float64('6.37122e6')  # shr_const_mod.f90:22
RE = (SHR_CONST_REARTH * np.float64('0.001'))  # elm_varcon.f90:81
DEGPSEC = (np.float64('15.') / np.float64('3600.0'))  # elm_varcon.f90:83
SHR_CONST_CDAY = np.float64('86400.0')  # shr_const_mod.f90:19
SECSPDAY = SHR_CONST_CDAY  # elm_varcon.f90:84
ISECSPDAY = int(SECSPDAY)  # elm_varcon.f90:85
SPVAL = np.float64('1.e36')  # elm_varcon.f90:86
ISPVAL = (-9999)  # elm_varcon.f90:87
PA_TO_KPA = np.float64('0.001')  # elm_varcon.f90:95
ZLND = np.float64('0.01')  # elm_varcon.f90:99
ZSNO = np.float64('0.0024')  # elm_varcon.f90:100
CSOILC = np.float64('0.004')  # elm_varcon.f90:101
CAPR = np.float64('0.34')  # elm_varcon.f90:102
CNFAC = np.float64('0.5')  # elm_varcon.f90:103
SSI = np.float64('0.033')  # elm_varcon.f90:104
WIMP = np.float64('0.05')  # elm_varcon.f90:105
PONDMX = np.float64('0.0')  # elm_varcon.f90:106
PONDMX_URBAN = np.float64('1.0')  # elm_varcon.f90:107
THK_BEDROCK = np.float64('3.0')  # elm_varcon.f90:109
AQUIFER_WATER_BASELINE = np.float64('5000.')  # elm_varcon.f90:112
PREIND_ATM_DEL13C = np.float64(np.float32((-np.float32('6.0'))))  # elm_varcon.f90:115
SHR_CONST_PDB = np.float64('0.0112372')  # shr_const_mod.f90:40
PREIND_ATM_RATIO = (SHR_CONST_PDB + (((PREIND_ATM_DEL13C * SHR_CONST_PDB)) / np.float32('1000.0')))  # elm_varcon.f90:116
C13RATIO = (PREIND_ATM_RATIO / ((np.float32('1.0') + PREIND_ATM_RATIO)))  # elm_varcon.f90:117
C3_DEL13C = (-np.float64('28.'))  # elm_varcon.f90:120
C4_DEL13C = (-np.float64('13.'))  # elm_varcon.f90:123
C3_R1 = (SHR_CONST_PDB + ((((C3_DEL13C * SHR_CONST_PDB)) / np.float64('1000.'))))  # elm_varcon.f90:126
C3_R2 = (C3_R1 / ((np.float64('1.') + C3_R1)))  # elm_varcon.f90:129
C4_R1 = (SHR_CONST_PDB + ((((C4_DEL13C * SHR_CONST_PDB)) / np.float64('1000.'))))  # elm_varcon.f90:132
C4_R2 = (C4_R1 / ((np.float64('1.') + C4_R1)))  # elm_varcon.f90:135
C14RATIO = np.float64('1.e-12')  # elm_varcon.f90:138
HT_WASTEHEAT_FACTOR = np.float64('0.0')  # elm_varcon.f90:143
AC_WASTEHEAT_FACTOR = np.float64('0.0')  # elm_varcon.f90:144
WASTEHEAT_LIMIT = np.float64('100.')  # elm_varcon.f90:145
H2OSNO_MAX = np.float64('1000.')  # elm_varcon.f90:147
LAPSE_GLCMEC = np.float64('0.006')  # elm_varcon.f90:148
GLCMEC_RAIN_SNOW_THRESHOLD = SHR_CONST_TKFRZ  # elm_varcon.f90:150
NITRIF_N2O_LOSS_FRAC = np.float64('6.e-4')  # elm_varcon.f90:155
FRAC_MINRLZTN_TO_NO3 = np.float64('0.2')  # elm_varcon.f90:156
GRLND = 'lndgrid'  # elm_varcon.f90:162
NAMEA = 'gridcellatm'  # elm_varcon.f90:163
NAMEG = 'gridcell'  # elm_varcon.f90:164
NAMET = 'topounit'  # elm_varcon.f90:165
NAMEL = 'landunit'  # elm_varcon.f90:166
NAMEC = 'column'  # elm_varcon.f90:167
NAMEP = 'pft'  # elm_varcon.f90:168
NAMECOHORT = 'cohort'  # elm_varcon.f90:169
BETADS = np.float64('0.5')  # elm_varcon.f90:175
BETAIS = np.float64('0.5')  # elm_varcon.f90:176
CATOMW = np.float64('12.011')  # elm_varcon.f90:205
NATOMW = np.float64('14.007')  # elm_varcon.f90:206
KH_TBASE = np.float64('298.')  # elm_varcon.f90:229
SNW_RDS_MIN = np.float64('54.526')  # elm_varcon.f90:235
FRAC_TO_DOWNHILL = np.float64('1.0')  # elm_varcon.f90:242
FRAC_FROM_UPHILL = np.float64('0.5')  # elm_varcon.f90:244

shr_const_pi = SHR_CONST_PI
rpi = RPI
n_melt = N_MELT
e_ice = E_ICE
mu = MU
shr_const_g = SHR_CONST_G
grav = GRAV
shr_const_stebol = SHR_CONST_STEBOL
sb = SB
shr_const_karman = SHR_CONST_KARMAN
vkc = VKC
shr_const_avogad = SHR_CONST_AVOGAD
shr_const_boltz = SHR_CONST_BOLTZ
shr_const_rgas = SHR_CONST_RGAS
shr_const_mwwv = SHR_CONST_MWWV
shr_const_rwv = SHR_CONST_RWV
rwat = RWAT
shr_const_mwdair = SHR_CONST_MWDAIR
shr_const_rdair = SHR_CONST_RDAIR
rair = RAIR
roverg = ROVERG
shr_const_cpfw = SHR_CONST_CPFW
cpliq = CPLIQ
shr_const_cpice = SHR_CONST_CPICE
cpice = CPICE
shr_const_cpdair = SHR_CONST_CPDAIR
cpair = CPAIR
shr_const_latvap = SHR_CONST_LATVAP
hvap = HVAP
shr_const_latice = SHR_CONST_LATICE
shr_const_latsub = SHR_CONST_LATSUB
hsub = HSUB
hfus = HFUS
shr_const_rhofw = SHR_CONST_RHOFW
denh2o = DENH2O
shr_const_rhoice = SHR_CONST_RHOICE
denice = DENICE
rgas = RGAS
tkair = TKAIR
tkice = TKICE
tkwat = TKWAT
shr_const_tkfrz = SHR_CONST_TKFRZ
tfrz = TFRZ
tcrit = TCRIT
o2_molar_const = O2_MOLAR_CONST
oneatm = ONEATM
bdsno = BDSNO
bdfirn = BDFIRN
alpha_aero = ALPHA_AERO
tlsai_crit = TLSAI_CRIT
watmin = WATMIN
mm_epsilon = MM_EPSILON
shr_const_rearth = SHR_CONST_REARTH
re = RE
degpsec = DEGPSEC
shr_const_cday = SHR_CONST_CDAY
secspday = SECSPDAY
isecspday = ISECSPDAY
spval = SPVAL
ispval = ISPVAL
pa_to_kpa = PA_TO_KPA
zlnd = ZLND
zsno = ZSNO
csoilc = CSOILC
capr = CAPR
cnfac = CNFAC
ssi = SSI
wimp = WIMP
pondmx = PONDMX
pondmx_urban = PONDMX_URBAN
thk_bedrock = THK_BEDROCK
aquifer_water_baseline = AQUIFER_WATER_BASELINE
preind_atm_del13c = PREIND_ATM_DEL13C
shr_const_pdb = SHR_CONST_PDB
preind_atm_ratio = PREIND_ATM_RATIO
c13ratio = C13RATIO
c3_del13c = C3_DEL13C
c4_del13c = C4_DEL13C
c3_r1 = C3_R1
c3_r2 = C3_R2
c4_r1 = C4_R1
c4_r2 = C4_R2
c14ratio = C14RATIO
ht_wasteheat_factor = HT_WASTEHEAT_FACTOR
ac_wasteheat_factor = AC_WASTEHEAT_FACTOR
wasteheat_limit = WASTEHEAT_LIMIT
h2osno_max = H2OSNO_MAX
lapse_glcmec = LAPSE_GLCMEC
glcmec_rain_snow_threshold = GLCMEC_RAIN_SNOW_THRESHOLD
nitrif_n2o_loss_frac = NITRIF_N2O_LOSS_FRAC
frac_minrlztn_to_no3 = FRAC_MINRLZTN_TO_NO3
grlnd = GRLND
namea = NAMEA
nameg = NAMEG
namet = NAMET
namel = NAMEL
namec = NAMEC
namep = NAMEP
namecohort = NAMECOHORT
betads = BETADS
betais = BETAIS
catomw = CATOMW
natomw = NATOMW
kh_tbase = KH_TBASE
snw_rds_min = SNW_RDS_MIN
frac_to_downhill = FRAC_TO_DOWNHILL
frac_from_uphill = FRAC_FROM_UPHILL

def __getattr__(name):
    raise AttributeError(
        f'elm_varcon.{name}: not carried by this stand-in -- a stub module answers '
        'only its resolved constants, the framework table, and the recorded '
        'argument-less functions of the plan (RecastEngine #96)'
    )
