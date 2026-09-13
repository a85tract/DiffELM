"""Machine-translated from elmfates_interfaceMod.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call elmfatesglobals1 before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from elmfatesinterfacemod_constants import *  # noqa: F401,F403
from elmfatesinterfacemod_use_constants import *  # noqa: F401,F403
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import decompmod_numpy as _decompmod
import edparamsmod_numpy as _edparamsmod
import elm_time_manager_numpy as _elm_time_manager
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import fatesconstantsmod_numpy as _fatesconstantsmod
import fatesdispersalmod_numpy as _fatesdispersalmod
import fatesfirefactorymod_numpy as _fate
import fatesfuelclassesmod_numpy as _fatesfuelclassesmod
import fateshistoryinterfacemod_numpy as _fateshistoryinterfacemod
import fatesinterfacetypesmod_numpy as _fatesinterfacetypesmod
import fatesiovariablekindmod_numpy as _fatesiovariablekindmod
import fateslittermod_numpy as _fateslittermod
import histfilemod_numpy as _histfilemod
import landunit_varcon_numpy as _land
import landunittype_numpy as _lan
import prtgenericmod_numpy as _prtgenericmod
import spmdmod_numpy as _spmdmod
import vegetationdatatype_numpy as _vege
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'elmfatesglobals1': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'elmfatesglobals2': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'crossrefhistoryfields': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'elmfatestimesteps': {'kind': 'subroutine', 'public': True, 'args': [], 'result': None, 'result_dtype': None}, 'init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_proc', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'flandusepftdat', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'check_hlm_active': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'nc', 'dtype': 'int32', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'dynamics_driv': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'top_as_inst', 'dtype': 'UNKNOWN(TYPE(TOPOUNIT_ATMOSPHERIC_STATE))', 'intent': 'IN', 'optional': False}, {'name': 'top_af_inst', 'dtype': 'UNKNOWN(TYPE(TOPOUNIT_ATMOSPHERIC_FLUX))', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'frictionvel_inst', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soil_water_retention_curve', 'dtype': 'UNKNOWN(CLASS(SOIL_WATER_RETENTION_CURVE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'updatelitterfluxes': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_update_hlmfates_dyn': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'nc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'frictionvel_inst', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'is_initing_from_restart', 'dtype': 'bool', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_proc', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'frictionvel_inst', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'init_coldstart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'frictionvel_inst', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_sunfrac': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'top_af_inst', 'dtype': 'UNKNOWN(TYPE(TOPOUNIT_ATMOSPHERIC_FLUX))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'prep_canopyfluxes': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_btran': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'energyflux_inst', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soil_water_retention_curve', 'dtype': 'UNKNOWN(CLASS(SOIL_WATER_RETENTION_CURVE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_photosynthesis': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'esat_tv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'eair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'rb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'dayl_factor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds_clump % begp', 'ub': None}]}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'photosyns_inst', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_accumulatefluxes': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}], 'result': None, 'result_dtype': None}, 'wrap_woodproducts': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fc'}]}], 'result': None, 'result_dtype': None}, 'wrap_fatesatmosphericcarbonfluxes': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fc'}]}], 'result': None, 'result_dtype': None}, 'wrap_fatescarbonstocks': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fc'}]}], 'result': None, 'result_dtype': None}, 'wrap_canopy_radiation': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'surfalb_inst', 'dtype': 'UNKNOWN(TYPE(SURFALB_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'nextsw_cday', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'declinp1', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrapglobalseeddispersal': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'is_restart_flag', 'dtype': 'bool', 'intent': 'UNKNOWN', 'optional': True}], 'result': None, 'result_dtype': None}, 'wrapupdatefatesseedinout': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_update_hifrq_hist': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'solarabs_inst', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'transferz0mdisp': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'frictionvel_inst', 'dtype': 'UNKNOWN(TYPE(FRICTIONVEL_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'interpfileinputs': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init2': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'nlfilename', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initaccbuffer': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'initaccvars': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'updateaccvars': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_proc', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrapupdatefatesrmean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'nc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init_history_io': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_proc', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init_soil_depths': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'nc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'computerootsoilflux': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'num_filterc'}]}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'wrap_hydraulics_drive': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(HLM_FATES_INTERFACE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'bounds_clump', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'solarabs_inst', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'energyflux_inst', 'dtype': 'UNKNOWN(TYPE(ENERGYFLUX_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'hlm_bounds_to_fates_bounds': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'hlm', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fates', 'dtype': 'UNKNOWN(TYPE(FATES_BOUNDS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'getandsettime': {'kind': 'subroutine', 'public': False, 'args': [], 'result': None, 'result_dtype': None}, 'getlandusepftdata': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'landuse_pft_file', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'landuse_pft_map', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': None}, {'lb': '1', 'ub': None}, {'lb': '1', 'ub': None}]}, {'name': 'landuse_bareground', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}}

_LIBM_STRICT = os.environ.get("PY_LIBM_STRICT", "1") == "1"
"""Strict libm, on by default.

``np.exp``/``log``/``power`` (npy_math, SIMD) differ from glibc libm by one
ULP. This backend serves the bit-exact gates, so agreement wins; setting
``PY_LIBM_STRICT=0`` buys throughput, and the njit and CUDA backends are the
ones to reach for when throughput is the point.
"""


def _f_vexp(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([math.exp(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.exp(x)


def _f_vlog(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([_f_log(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log(x)


def _f_vlog10(x: Any) -> Any:
    if _LIBM_STRICT:
        return np.array([_f_log10(v) for v in np.ravel(x)]).reshape(np.shape(x))
    return np.log10(x)


def _f_vpow(a: Any, b: Any) -> Any:
    """array ** : CPython scalar pow == gfortran (libm pow / squaring for
    int exponents); np.power is 1 ULP off either."""
    if _LIBM_STRICT:
        bc = np.broadcast(a, b)
        return np.array([x**y for x, y in bc]).reshape(bc.shape)
    return a**b


def _f_powi(x: Any, n: Any) -> Any:
    """``x ** n`` for an integer exponent the compiler could not read off.

    ``(xe(i)-x0)**(j-1)`` inside a loop is one: there is no literal to
    expand, so what the emitter had left was Python's ``**``, which is a
    libm ``pow`` call. gfortran does not call ``pow`` for an integer
    exponent at any point -- libgcc's ``__powidf2`` squares and multiplies,
    LSB first, exactly as ``expand_power`` spells out when the exponent *is*
    a literal -- and the two are one to two ULP apart, which is enough to
    fail a bit-exact gate and not enough to notice by looking.
    """
    count = int(n)
    remaining = -count if count < 0 else count
    result: Any = None
    square = x
    while remaining:
        if remaining & 1:
            result = square if result is None else result * square
        remaining >>= 1
        if remaining:
            square = square * square
    if result is None:
        return x**0
    return 1.0 / result if count < 0 else result


def _f_cfold(fn: Any, *args: Any) -> Any:
    """gfortran evaluates constant-argument intrinsics at COMPILE time
    with MPFR (correctly rounded) — that value matches no runtime libm
    (proven: gamma(1.8) differs from BOTH libgfortran and glibc)."""
    import mpmath as mp

    with mp.workprec(200):
        return float(getattr(mp, fn)(*[mp.mpf(float(a)) for a in args]))


def _f_vachar(x: Any) -> Any:
    """Fortran ACHAR over an array: one character per element.

    ``chr`` elementwise rather than a NumPy ``str_`` view, because the
    result is an item list a WRITE hands to the formatter one value at a
    time, and a fixed-width NumPy string array would pad every one of them.
    """
    return np.array([chr(int(v)) for v in np.ravel(x)], dtype=object).reshape(np.shape(x))


def _f_vceil(x: Any) -> Any:
    """Fortran CEILING returns default INTEGER."""
    return np.ceil(x).astype(np.int32)


def _f_vfloor(x: Any) -> Any:
    """Fortran FLOOR returns default INTEGER; np.floor returns float."""
    return np.floor(x).astype(np.int32)


class _FLoopExit(Exception):
    """``EXIT <name>`` naming a DO that is not the innermost one.

    Python's ``break`` leaves one loop, and Fortran's named EXIT leaves the
    one it names. Emitting ``break`` for both is not a shape difference: it
    leaves the *inner* loop and then runs whatever follows it inside the
    outer one, so the program keeps going down a path the Fortran had
    abandoned. The named loop catches this and checks the name, so an EXIT
    crossing two loops passes through the first.
    """


class _FLoopCycle(Exception):
    """``CYCLE <name>`` naming a DO that is not the innermost one.

    The counterpart of ``_FLoopExit``, and the more dangerous of the two: a
    wrong ``continue`` re-runs an inner loop that was supposed to be
    finished, which usually still terminates and still produces numbers.
    """


class _FBlockExit(Exception):
    """``EXIT <name>`` naming an enclosing BLOCK construct.

    A BLOCK is inlined rather than emitted as a scope of its own, so there
    is no Python construct for a ``break`` to leave -- it would bind to
    whatever loop happens to be outside.
    """


class _FGoto(Exception):
    """forward-goto region jump (structured replacement for `goto L`)."""


def _f_ecall(fn: Any, *args: Any, **kw: Any) -> Any:
    """ELEMENTAL procedure broadcast over array actuals: run the scalar
    translation per element (keeps the strict-libm scalar paths and the
    scalar control flow intact). Keywords (optional/want_ sentinels)
    broadcast alongside."""
    return np.vectorize(fn)(*args, **kw)


def _f_copy_out(dst: Any, src: Any) -> None:
    """Copy a callee's returned OUT array into the caller's buffer.

    ``dst[...] = src`` when the shapes agree; when they do not -- a
    ``pcols``-wide buffer receiving an ``ncol``-wide result, or a rank-1
    buffer receiving a section -- the overlap is copied and the rest left as
    it was, which is what Fortran's by-reference OUT did. ``None`` is an
    unsupplied optional, and nothing is written."""
    if dst is None:
        return
    if not isinstance(src, np.ndarray):
        dst[...] = src
        return
    if src.shape == dst.shape:
        dst[...] = src
        return
    if src.ndim == dst.ndim and src.ndim > 1:
        slices = tuple(slice(0, min(s, d)) for s, d in zip(src.shape, dst.shape, strict=True))
        dst[slices] = src[slices]
    else:
        n = min(src.size, dst.size)
        dst.ravel()[:n] = src.ravel()[:n]


def _f_seq_tail(arr: Any, start: Any, *leading: Any) -> Any:
    """Sequence association of an array element with an assumed-size dummy.

    The caller's storage from 0-based column-major position ``start`` to the
    end of ``arr``, which is what ``x(*)`` spans when ``a(i, j)`` is passed
    for it. A view when ``arr`` is Fortran-contiguous -- every array the gate
    draws and every reshaped window is -- so the callee's in-place writes
    land in the caller's array; otherwise a copy, which ``_f_seq_tail_out``
    writes back.

    ``leading`` are the extents of a rank-2 dummy's leading axes, ``u(iue,
    *)``. The BLAS idiom ``h12(..., a(i, 1), mda, ...)`` -- a row of the
    matrix walked with the matrix's own leading extent -- is the matrix from
    that row and column on, ``a[i-1:, :]``: a view whatever the memory order,
    and its last column is the partial one Fortran's storage has. Any other
    leading extent folds the tail in column-major order onto as many whole
    columns as the storage holds."""
    at = int(start)
    extents = [int(e) for e in leading]
    if len(extents) == 1 and np.ndim(arr) == 2 and extents[0] == np.shape(arr)[0] > 0:
        return arr[at % extents[0] :, at // extents[0] :]
    flat = np.ravel(arr, order="F")[at:]
    if not extents:
        return flat
    block = 1
    for extent in extents:
        block *= extent
    whole = (flat.size // block) * block if block else 0
    return np.reshape(flat[:whole], (*extents, -1), order="F")


def _f_seq_tail_out(dst: Any, start: Any, src: Any) -> None:
    """Copy a callee's returned assumed-size array back onto the storage
    ``_f_seq_tail(dst, start, ...)`` handed it.

    Where the tail was a view the callee wrote the caller's array in place
    and there is nothing to do; where ``dst`` is not Fortran-contiguous the
    tail was a copy, and the callee's writes reach ``dst`` only through
    here, at the same column-major positions."""
    if dst is None or not isinstance(src, np.ndarray):
        return
    if np.may_share_memory(src, dst):
        return
    values = np.ravel(src, order="F")
    flat = np.ravel(dst, order="F")
    at = int(start)
    n = min(values.size, max(flat.size - at, 0))
    if n <= 0:
        return
    flat[at : at + n] = values[:n]
    if not np.may_share_memory(flat, dst):
        dst[...] = np.reshape(flat, np.shape(dst), order="F")


def _f_rstep(lo: Any, hi: Any, st: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive, 1-based) -> python slice; the
    exclusive stop edge underflows at hi==1, which needs None."""
    return slice(lo - 1, hi - 2 if hi >= 2 else None, st)


def _f_rstep_lb(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st (st<0, inclusive) with declared lower bound lb.

    Either edge may be None: Fortran lets a section leave one implied."""
    start = None if lo is None else lo - lb
    stop = None
    if hi is not None:
        index = hi - lb
        stop = index - 1 if index >= 1 else None
    return slice(start, stop, st)


def _f_rstep_any(lo: Any, hi: Any, st: Any, lb: Any) -> Any:
    """Fortran lo:hi:st with a step of either sign (a variable the source
    reads at run time), inclusive edges, declared lower bound lb; either
    edge may be implied. Ascending, the stop edge is one past ``hi``;
    descending, ``_f_rstep_lb`` works it out (#75)."""
    if st < 0:
        return _f_rstep_lb(lo, hi, st, lb)
    start = None if lo is None else lo - lb
    stop = None if hi is None else hi - lb + 1
    return slice(start, stop, st)


def _f_vdot(a: Any, b: Any) -> Any:
    """Fortran DOT_PRODUCT accumulates in order; np.dot (BLAS/pairwise)
    rounds differently."""
    if _LIBM_STRICT:
        s = 0.0
        # Unchecked on purpose: this is the emitted runtime, and it has
        # been through bit-exact gates in this form. A length mismatch is
        # invalid Fortran that never reaches here.
        for x, y in zip(np.ravel(a), np.ravel(b)):  # noqa: B905
            s += x * y
        return s
    return np.dot(a, b)


def _f_vsum(a: Any, axis: Any = None) -> Any:
    """Fortran SUM accumulates in element order; np.sum pairs terms and
    rounds differently (CLUBB's vertical_integral: 12 ULP)."""
    if _LIBM_STRICT:
        arr = np.asarray(a)
        if axis is None:
            s = arr.dtype.type(0) if arr.dtype.kind in "fc" else 0
            for x in np.ravel(arr, order="F"):
                s = s + x
            return s
        out = np.zeros(arr.shape[:axis] + arr.shape[axis + 1 :], dtype=arr.dtype)
        for i in range(arr.shape[axis]):
            out = out + np.take(arr, i, axis=axis)
        return out
    return np.sum(a, axis=axis)


def _fstr_eq(a: str, b: str) -> bool:
    """Fortran character equality: pad shorter operand with blanks."""
    return a.rstrip(" ") == b.rstrip(" ")


class _new_derived:  # noqa: N801  (the emitted name; not a class the engine exposes)
    """Fortran derived-type local: attribute container (components are
    attached by translated allocate statements)."""

    pass


def _copy_derived(obj: Any) -> Any:
    """Fortran derived-type assignment is a DEEP copy (incl. array
    components); python name binding is not."""
    import copy

    return copy.deepcopy(obj)


def _f_trim(s: str) -> str:
    """Fortran TRIM: strip trailing blanks only."""
    return s.rstrip(" ")


def _f_len_trim(s: str) -> int:
    return len(s.rstrip(" "))


def _f_adjustl(s: str) -> str:
    """Fortran ADJUSTL keeps length (pads right)."""
    return s.lstrip(" ").ljust(len(s))


def _f_sqrt(x: Any) -> Any:
    """Fortran SQRT of a negative real is a NaN, not an exception.

    ``math.sqrt`` raises ValueError there, which turns a number the Fortran
    would have carried on computing with into a crash -- and a crash the
    differential gate reports as "the candidate raised" rather than as the
    NaN both sides produce. Non-negative arguments go through ``math.sqrt``
    unchanged: the correctly-rounded hardware square root, bit for bit what
    the compiled reference does.
    """
    return math.sqrt(x) if x >= 0.0 else float("nan")


def _f_log(x: Any) -> Any:
    """Fortran LOG outside its domain is an IEEE value, not an exception.

    ``math.log`` raises ValueError at zero and below, where the compiled
    reference carries on with ``-Infinity`` and ``NaN`` -- and where the body
    that reached it usually clamps the result a line later, as
    ``iixexp`` does with an index off an exponential mesh. Raising there
    turns a number both sides agree on into "the candidate raised", which
    the differential gate reports as no comparison at all. Positive
    arguments go through ``math.log`` unchanged, which is the compiled
    reference's own libm call.
    """
    if x > 0.0:
        return math.log(x)
    return float("-inf") if x == 0.0 else float("nan")


def _f_log10(x: Any) -> Any:
    """Fortran LOG10 outside its domain, for the reason ``_f_log`` gives."""
    if x > 0.0:
        return math.log10(x)
    return float("-inf") if x == 0.0 else float("nan")


_INT32_LIMIT = 2147483648.0
"""One past the largest default INTEGER, as a float: the conversion's edge."""


def _f_int(x: Any, kind: Any = None) -> Any:
    """Fortran INT: truncate toward zero, into an integer of the given kind.

    Python's ``int`` raises on a NaN and grows without bound on a value no
    INTEGER can hold; the compiled reference does neither. gfortran emits the
    hardware conversion, which answers every value it cannot represent --
    NaN and overflow alike -- with the most negative integer of the kind, and
    a body that has just taken ``LOG`` of something non-positive is exactly
    where that happens. ``iixexp`` then clamps the index to ``1``, on both
    sides, which is the number the comparison is about.
    """
    dtype = np.int64 if int(kind or 4) == 8 else np.int32
    limit = _INT32_LIMIT * (2**32 if dtype is np.int64 else 1)
    if isinstance(x, (int, np.integer)):
        return dtype(x)
    value = float(x)
    if not -limit <= value < limit:  # NaN compares false and lands here too
        return dtype(-limit)
    return dtype(int(value))


def _f_min(*xs: Any) -> Any:
    """gfortran MIN, as the f2py reference actually computes it (measured
    against the built module, not a standalone toy): a NaN operand is
    absorbed and the other returned wherever it falls -- ``min(NaN, x)`` and
    ``min(x, NaN)`` are both ``x`` -- and the result is NaN only when every
    operand is. This is IEEE ``fmin`` order. gfortran at the golden ``-O1
    -fno-fast-math`` flags emits the comparison with the *computed* operand in
    the position that makes the constant win, so a body reaching ``min(1.0_wp,
    x)`` with ``x`` gone NaN keeps the 1.0 -- a comparison model
    (``(a<b)?a:b``) would let that NaN through and mismatch the reference,
    which is what the earlier "propagate on the right" rule did. Python's
    builtin ``min`` returns its first argument on a NaN, a different trap
    again."""
    r = xs[0]
    for b in xs[1:]:
        if r != r:
            r = b
        elif b == b and b < r:
            r = b
    return r


def _f_max(*xs: Any) -> Any:
    r = xs[0]
    for b in xs[1:]:
        if r != r:
            r = b
        elif b == b and b > r:
            r = b
    return r


def _f_vmin(a: Any, b: Any) -> Any:
    """elementwise gfortran MIN semantics (see _f_min): a NaN in either
    operand is absorbed, so ``fmin`` rather than a comparison that would let
    an operand's NaN through."""
    return np.fmin(a, b)


def _f_vmax(a: Any, b: Any) -> Any:
    return np.fmax(a, b)


def _f_nint(x: Any) -> Any:
    """Fortran NINT: round half away from zero (not banker's rounding).
    Python round() uses banker's rounding: round(0.5)=0, round(2.5)=2.
    Fortran NINT: NINT(0.5)=1, NINT(2.5)=3."""
    if isinstance(x, (float, np.floating)):
        return np.int32(math.floor(x + 0.5)) if x >= 0 else np.int32(math.ceil(x - 0.5))
    return np.int32(x)


def _f_sign(a: Any, b: Any) -> Any:
    """Fortran SIGN(a,b). Real b: IEEE copysign (gfortran distinguishes
    -0.0 -> -|a|). Integer b: value compare, b == 0 -> +|a| (differs from
    copysign there — the classic port trap)."""
    if isinstance(b, (float, np.floating)):
        return math.copysign(abs(a), b)
    return abs(a) if b >= 0 else -abs(a)


def _f_mod(a: Any, p: Any) -> Any:
    """Fortran MOD(a,p) = a - int(a/p)*p (truncated, sign follows a).
    Python % floors (sign follows p) — not equivalent for negatives."""
    return a - int(a / p) * p


def _f_int_div(a: Any, b: Any) -> Any:
    """Fortran integer division truncates toward zero; Python // floors."""
    return int(a / b)


def _f_io_values(items: Any) -> list[Any]:
    """An output item list, one value per element.

    A whole array is as many values as it has elements -- Fortran writes them
    all, and repeats the format over them -- so an item that is an array is
    flattened here rather than handed to a formatter that would ask an array
    for its single float.
    """
    values: list[Any] = []
    for item in items:
        if isinstance(item, np.ndarray) and item.ndim:
            values.extend(np.ravel(item).tolist())
        else:
            values.append(item)
    return values


def _f_list_write(*items: Any) -> Any:
    """gfortran list-directed WRITE: the record it produces, item by item.

    Measured against gfortran, because the point of this function is to
    reproduce another language's output byte for byte. An ``integer`` is a
    12-column right-justified field; a ``real(8)`` is 26 columns (a G25.17E3
    field and the blank that separates it from the next); a ``character`` is a
    blank and then its own characters; a ``logical`` is a blank and ``T`` or
    ``F``. Nothing is prepended to the record: the leading blank a
    list-directed record famously starts with is the first field's own
    padding, and adding one as well put every record a column out.

    Percent formatting throughout, deliberately: ``%`` is the spelling whose
    width, precision and sign rules match the Fortran edit descriptors this
    is emulating, and restating them in ``format`` would be a re-derivation
    of something already validated against real output.
    """
    out = ""
    for it in _f_io_values(items):
        if isinstance(it, str):
            out += " " + it
        elif isinstance(it, (bool, np.bool_)):
            out += " T" if it else " F"
        elif isinstance(it, (int, np.integer)):
            out += "%12d" % int(it)  # noqa: UP031
        else:
            out += _f_list_real(float(it))
    return out


def _f_list_real(v: float) -> str:
    """One ``real(8)`` of a list-directed record.

    The F form is right-justified in 21 columns with five blanks after it;
    the E form is right-justified in 26. How many decimals the F form carries
    is decided by the digits before the point -- seventeen significant
    figures in all -- and zero has one such digit, which is why ``0.0`` comes
    out with sixteen decimals where ``0.5`` has seventeen.
    """
    av = abs(v)
    if v == 0.0 or (0.1 <= av < 1e17):
        int_digits = 1 if v == 0.0 else (0 if av < 1.0 else len(str(int(av))))
        return ("%.*f" % (17 - int_digits, v)).rjust(21) + " " * 5  # noqa: UP031
    mant, ex = ("%.16E" % v).split("E")  # noqa: UP031
    return ("%sE%+04d" % (mant, int(ex))).rjust(26)  # noqa: UP031


_FMT_TOKEN = _re.compile(
    r"\s*(?:(?P<rep>\d+)?\s*(?P<ed>I\d+(?:\.\d+)?|F\d+\.\d+"
    r"|E[SN]?\d+\.\d+(?:E\d+)?|G\d+\.\d+|A(?:\d+)?|L\d+|\d*X|/"
    r"|'[^']*'|\"[^\"]*\"))\s*,?",
    _re.I,
)


def _f_fmt_records(fmt: str, values: list[Any]) -> list[str]:
    """The records one formatted transfer writes, for the edit descriptors
    the corpus uses: ``Iw[.m]``, ``Fw.d``, ``Ew.d`` / ``ESw.d``, ``Gw.d``,
    ``A[w]``, ``Lw``, ``nX``, ``/``, literals, repeat counts. Fortran field
    semantics: right-justified, asterisks on overflow, ``Iw.m`` zero-filled
    to ``m`` digits, ``E`` as ``0.dddE+ee``.

    A *list* because a format shorter than its item list does not truncate:
    Fortran reverts to the start of the format and, in doing so, ends the
    record and begins another. ``write(u, '(3a1)') achar(pixel)`` on a
    four-component pixel writes two records, and a translation that wrote one
    would be a file the source never produced. ``/`` ends a record the same
    way.
    """
    body = fmt.strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1]
    records: list[str] = []
    out: list[str] = []
    pos = 0
    while True:
        if pos >= len(body):
            if not values:
                break
            if not body:
                raise ValueError(f"_f_fmt_write: format {fmt!r} has no edit descriptor")
            records.append("".join(out))  # format reversion ends the record
            out, pos = [], 0
            continue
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
                records.append("".join(out))
                out = []
            else:
                if not values:
                    # A data edit descriptor with no value left: the transfer
                    # ends here, and whatever the format has after it is not
                    # written.
                    records.append("".join(out))
                    return records
                out.append(_fmt_one(u, values.pop(0)))
    records.append("".join(out))
    return records


def _f_fmt_write(fmt: str, *vals: Any) -> str:
    """Formatted internal WRITE (#16): every record the format produces, the
    record terminators between them spelled ``\n`` the way an internal write
    to a character array would hold them."""
    return "\n".join(_f_fmt_records(fmt, _f_io_values(vals)))


def _fmt_one(u: str, v: Any) -> str:
    def fit(s: str, w: int) -> str:
        # ``w = 0`` asks for the shortest field the value fits in -- what
        # ``(i0)`` and ``(f0.6)`` are written for; the value never overflows
        # a width it chooses itself.
        if w == 0:
            return s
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


def _f_unpack(vector: Any, mask: Any, field: Any) -> Any:
    """Fortran UNPACK: scatter vector elements into field where mask is True."""
    result = field.copy()
    result[mask] = vector[: np.count_nonzero(mask)]
    return result


def _f_eoshift(array: Any, shift: Any, axis: Any = 0) -> Any:
    """Fortran EOSHIFT: shift and fill with zeros (no wrap-around)."""
    result = np.zeros_like(array)
    n = array.shape[axis]
    s = int(shift)
    if s > 0:
        slc_src = [slice(None)] * array.ndim
        slc_dst = [slice(None)] * array.ndim
        slc_src[axis] = slice(s, None)
        slc_dst[axis] = slice(None, n - s)
        result[tuple(slc_dst)] = array[tuple(slc_src)]
    elif s < 0:
        slc_src = [slice(None)] * array.ndim
        slc_dst = [slice(None)] * array.ndim
        slc_src[axis] = slice(None, s)
        slc_dst[axis] = slice(-s, None)
        result[tuple(slc_dst)] = array[tuple(slc_src)]
    else:
        result[...] = array
    return result


def _f_index(string: str, substring: str) -> int:
    """Fortran INDEX: 1-based position, 0 if not found."""
    p = string.find(substring)
    return p + 1 if p >= 0 else 0


def _f_huge(x: Any) -> Any:
    """Fortran HUGE: largest representable value of same type."""
    if isinstance(x, (float, np.floating)):
        return np.finfo(np.float64).max
    return np.iinfo(np.int32).max


def _f_tiny(x: Any) -> Any:
    """Fortran TINY: smallest positive normalized value."""
    return np.finfo(np.float64).tiny


def _f_epsilon(x: Any) -> Any:
    """Fortran EPSILON: smallest difference from 1.0 of same type."""
    return np.finfo(np.float64).eps


def _f_modulo(a: Any, p: Any) -> Any:
    """Fortran MODULO(a,p): result has sign of p (floored). Python % semantics."""
    return a % p


def _int_bits(*vals: Any) -> int | None:
    """The widest integer KIND among the operands, in bits, or ``None`` when
    none carries a dtype -- a bare literal -- in which case the operation
    stays unbounded, as it always was.

    Fortran's bit intrinsics work on the operand's KIND, 32- or 64-bit two's
    complement; a Python int is unbounded and keeps bits Fortran drops, which
    put ``mt19937_64`` wrong past its first tempering step (#15)."""
    width = None
    for v in vals:
        dt = getattr(v, "dtype", None)
        if dt is not None and np.issubdtype(dt, np.integer):
            b = dt.itemsize * 8
            width = b if width is None else max(width, b)
    return width


def _wrap_signed(v: Any, bits: int | None) -> Any:
    if bits is None:
        return int(v)
    v = int(v) & ((1 << bits) - 1)
    if v >= (1 << (bits - 1)):
        v -= 1 << bits
    return v


def _f_iand(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) & (int(b) & m), bits)


def _f_ior(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) | (int(b) & m), bits)


def _f_ieor(a: Any, b: Any) -> Any:
    bits = _int_bits(a, b)
    m = (1 << bits) - 1 if bits is not None else -1
    return _wrap_signed((int(a) & m) ^ (int(b) & m), bits)


def _f_ishft(i: Any, shift: Any) -> Any:
    """Fortran ISHFT: a LOGICAL shift (zero-fill), positive = left, negative
    = right, within the operand's bit width (#15)."""
    s = int(shift)
    bits = _int_bits(i)
    v = int(i)
    if bits is not None:
        v &= (1 << bits) - 1  # the unsigned view, for a logical shift
    r = (v << s) if s >= 0 else (v >> (-s))
    return _wrap_signed(r, bits)


def _f_scan(string: str, set_chars: str) -> int:
    """Fortran SCAN: 1-based index of first char in set, 0 if none."""
    for i, c in enumerate(string):
        if c in set_chars:
            return i + 1
    return 0


def _f_kind(x: Any) -> Any:
    if isinstance(x, (float, np.floating)):
        return 8
    if isinstance(x, (int, np.integer)):
        return 4
    return 1


def _f_precision(x: Any) -> Any:
    return 15


def _f_radix(x: Any) -> Any:
    """Fortran RADIX: the base of the model number system, 2 for every
    integer and IEEE real kind numpy has. A Python int, as RADIX is a
    default integer: ``base**l`` then stays exact where an int32 would
    wrap, and it widens to float64 the moment it meets one."""
    return 2


def _f_transfer(source: Any, mold: Any) -> Any:
    """Fortran TRANSFER: reinterpret bit pattern."""
    src = np.array(source)
    viewed = src.view(np.array(mold).dtype)
    if hasattr(mold, "__len__"):
        return viewed.reshape(np.shape(mold))
    return viewed.flat[0]


def _f_is_iostat_end(stat: int) -> bool:
    return stat < 0


def _f_lbound(arr: Any, dim: Any = None) -> Any:
    """Fortran LBOUND is always 1 for standard arrays."""
    if dim is not None:
        return 1
    return np.ones(arr.ndim, dtype=np.int32)


def _f_c_loc(x: Any) -> Any:
    return id(x)


def _f_dim(x: Any, y: Any) -> Any:
    """Fortran DIM(x,y) = max(x-y, 0)."""
    return max(x - y, 0)


def _f_mvbits(from_val: Any, frompos: Any, length: Any, to_val: Any, topos: Any) -> Any:
    """Fortran MVBITS: copy bits. Returns modified to_val."""
    mask = (1 << length) - 1
    bits = (int(from_val) >> int(frompos)) & mask
    to_int = int(to_val)
    to_int &= ~(mask << int(topos))
    to_int |= bits << int(topos)
    return type(to_val)(to_int)


def _f_verf(x: Any) -> Any:
    from scipy.special import erf as _sp_erf

    return _sp_erf(x)


def _f_verfc(x: Any) -> Any:
    from scipy.special import erfc as _sp_erfc

    return _sp_erfc(x)


class _FIntrinsicModule:
    """The public names of one Fortran intrinsic module, as a namespace.

    ``USE ISO_FORTRAN_ENV`` names a module the standard (or the compiler)
    provides rather than one sitting in the tree, so there is no companion to
    translate and nothing to import. Binding such a USE the way an ordinary
    one is bound emits ``import iso_fortran_env_numpy``, a module that can
    never exist, and the translated file fails at import before any number is
    wrong. The emitter binds it to one of the objects below instead, and
    because they are part of this runtime they are already in the generated
    file -- no import line is emitted for them at all.
    """

    def __init__(self, **names: Any) -> None:
        self.__dict__.update(names)


def _f_ieee_value(x: Any, cls: Any) -> Any:
    """``IEEE_VALUE(X, CLASS)``: the class constants are spelled as themselves."""
    return {
        "ieee_positive_inf": np.inf,
        "ieee_negative_inf": -np.inf,
        "ieee_quiet_nan": np.nan,
        "ieee_signaling_nan": np.nan,
        "ieee_positive_zero": 0.0,
        "ieee_negative_zero": -0.0,
    }[cls]


# The named constants of these modules are kind *numbers* -- ``real64`` is 8,
# not a dtype -- because that is what the source reads when it compares one
# (``if (kind(x) /= real64)``). The frontend has a table of its own mapping the
# same names to dtypes for a declaration; the two are different questions.
_iso_fortran_env = _FIntrinsicModule(
    int8=np.int32(1),
    int16=np.int32(2),
    int32=np.int32(4),
    int64=np.int32(8),
    real32=np.int32(4),
    real64=np.int32(8),
    real128=np.int32(16),
    input_unit=np.int32(5),
    output_unit=np.int32(6),
    error_unit=np.int32(0),
    iostat_end=np.int32(-1),
    iostat_eor=np.int32(-2),
    numeric_storage_size=np.int32(32),
    character_storage_size=np.int32(8),
    file_storage_size=np.int32(8),
)

# ``c_null_char`` and ``c_new_line`` are the characters, not the two-character
# escapes that spell them in source: ``C_NULL_CHAR`` is ``ACHAR(0)``, and a
# string terminated with a literal backslash-zero is not terminated at all.
_iso_c_binding = _FIntrinsicModule(
    c_int=np.int32(4),
    c_short=np.int32(2),
    c_long=np.int32(8),
    c_long_long=np.int32(8),
    c_size_t=np.int32(8),
    c_int8_t=np.int32(1),
    c_int16_t=np.int32(2),
    c_int32_t=np.int32(4),
    c_int64_t=np.int32(8),
    c_float=np.int32(4),
    c_double=np.int32(8),
    c_long_double=np.int32(16),
    c_float_complex=np.int32(4),
    c_double_complex=np.int32(8),
    c_bool=np.int32(1),
    c_char=np.int32(1),
    c_null_char=chr(0),
    c_new_line=chr(10),
    c_carriage_return=chr(13),
    c_horizontal_tab=chr(9),
    c_null_ptr=None,
    c_loc=_f_c_loc,
)

_ieee_arithmetic = _FIntrinsicModule(
    ieee_is_nan=np.isnan,
    ieee_is_finite=np.isfinite,
    ieee_is_negative=np.signbit,
    ieee_is_normal=lambda x: np.isfinite(x) & (x != 0.0),
    ieee_value=_f_ieee_value,
    ieee_support_datatype=lambda *_a: True,
    ieee_positive_inf="ieee_positive_inf",
    ieee_negative_inf="ieee_negative_inf",
    ieee_quiet_nan="ieee_quiet_nan",
    ieee_signaling_nan="ieee_signaling_nan",
    ieee_positive_zero="ieee_positive_zero",
    ieee_negative_zero="ieee_negative_zero",
)

_ieee_exceptions = _FIntrinsicModule()
_ieee_features = _FIntrinsicModule()

# The translated module is serial, so the OpenMP enquiries answer as the
# runtime library does outside a parallel region. A translation that reported
# more than one thread would be describing a program that is not running.
_omp_lib = _FIntrinsicModule(
    omp_get_num_threads=lambda: np.int32(1),
    omp_get_max_threads=lambda: np.int32(1),
    omp_get_thread_num=lambda: np.int32(0),
    omp_get_num_procs=lambda: np.int32(1),
    omp_in_parallel=lambda: False,
    omp_get_wtime=lambda: 0.0,
)
_omp_lib_kinds = _FIntrinsicModule()
_openacc = _FIntrinsicModule(acc_get_num_devices=lambda *_a: np.int32(0))


# -- external files ----------------------------------------------------------
#
# The I/O statements that write a variable -- READ, INQUIRE, OPEN's NEWUNIT=
# and IOSTAT= -- are translated rather than stubbed, because a stub drops
# those writes silently and leaves the variable at whatever it held. So is a
# WRITE to a unit the translation itself connected to a file, because for a
# subprogram whose only product is that file the stub leaves nothing at all.
# That needs a unit table, and the table needs a file position Fortran would
# recognise: between records after every advancing statement, inside one
# after a non-advancing transfer.
#
# Formatted sequential and stream access. Direct access, unformatted
# sequential records and namelists are refused by the emitter rather than
# approximated here.

_F_UNITS: dict[int, Any] = {}
"""Connected unit number -> its connection. Module state, as Fortran's is."""

_F_PRECONNECTED = (0, 5, 6)
"""stderr, stdin, stdout: connected before the program starts, so INQUIRE
reports them OPENED without anything having opened them."""


class _FConnection:
    """One connected external file, positioned the way Fortran positions one.

    ``record`` is the record the file is positioned *inside* -- what a
    non-advancing READ leaves behind. ``None`` means positioned between
    records, which is where every advancing statement leaves it. ``starts``
    is where each record read so far began, which is what BACKSPACE needs.
    """

    def __init__(self, unit: int, path: Any, handle: Any, form: str, access: str) -> None:
        self.unit = int(unit)
        self.path = path
        self.handle = handle
        self.form = form
        self.access = access
        self.record: Any = None
        self.column = 0
        self.starts: list[int] = []
        self.partial = False
        """Whether a non-advancing WRITE left the file inside a record.

        Fortran has no incomplete record: CLOSE (and the end of the program)
        terminates the one a ``advance='no'`` transfer left open, so a file
        whose last write was non-advancing still ends with a record
        terminator. ``saveppm``'s last pixel is written that way, and a
        translation that dropped the terminator would be one byte short of
        the file the source writes.
        """


def _f_default_form(access: str) -> str:
    """The FORM a connection has when OPEN did not say: what the standard
    says, which is unformatted for direct and stream access and formatted
    otherwise.

    Stream is the one worth spelling out. ``open(newunit=u, file=f,
    access='stream')`` with no FORM= is how a Fortran program reads a file
    byte by byte -- gfortran reports UNFORMATTED for it -- and reading those
    bytes as text records would take a PPM's pixels for a record.
    """
    return "unformatted" if access in ("direct", "stream") else "formatted"


def _f_newunit() -> int:
    """A unit number NEWUNIT= can hand out: negative, the way gfortran's is,
    so a routine scanning 10..999 with INQUIRE never collides with one."""
    n = -10
    while n in _F_UNITS:
        n -= 1
    return n


def _f_open(
    unit: Any = None,
    file: Any = None,
    status: str = "unknown",
    access: str = "sequential",
    form: Any = None,
    position: str = "asis",
    action: str = "readwrite",
    recl: Any = None,
    strict: bool = True,
) -> tuple[Any, Any]:
    """Fortran OPEN. ``unit=None`` is NEWUNIT=. Returns ``(iostat, unit)``.

    ``strict`` is False only where the source wrote IOSTAT=: a statement
    without it aborts the program in Fortran, so this raises there.
    """
    number = _f_newunit() if unit is None else int(unit)
    st, act, acc = str(status).lower(), str(action).lower(), str(access).lower()
    shape = str(form).lower() if form is not None else _f_default_form(acc)
    path = None if file is None else str(file)
    if path is None:
        return _f_io_error(5000, "OPEN without FILE= (STATUS='SCRATCH' is refused)", strict, number)
    exists = os.path.exists(path)
    if st == "old" and not exists:
        missing = f"OPEN(STATUS='OLD') on {path!r}, which does not exist"
        return _f_io_error(2, missing, strict, number)
    if st == "new" and exists:
        return _f_io_error(17, f"OPEN(STATUS='NEW') on {path!r}, which exists", strict, number)
    if act == "read":
        mode = "r"
    elif st in ("new", "replace") or not exists:
        mode = "w+"
    else:
        mode = "r+"
    try:
        # A formatted connection is text, but Fortran's characters are bytes:
        # a program that reads a PPM header with FORM='FORMATTED' and its
        # pixels through a second connection would hit a decode error on the
        # binary tail of the very first buffered read. latin-1 is the codec
        # that maps every byte to one character, and ``newline=""`` leaves the
        # record terminators as they lie, so POS= counts what the file holds.
        handle = (
            open(path, mode + "b")
            if shape == "unformatted"
            else open(path, mode, encoding="latin-1", newline="")
        )
    except OSError as error:
        return _f_io_error(error.errno or 5000, str(error), strict, number)
    if str(position).lower() == "append":
        handle.seek(0, 2)
    _f_close(number, strict=False)
    _F_UNITS[number] = _FConnection(number, path, handle, shape, acc)
    return np.int32(0), np.int32(number)


def _f_io_error(code: int, message: str, strict: bool, unit: Any = -1) -> tuple[Any, Any]:
    if strict:
        raise OSError(f"Fortran I/O error {code}: {message}")
    return np.int32(code), np.int32(unit)


def _f_close(unit: Any, status: Any = None, strict: bool = True) -> Any:
    """Fortran CLOSE. Closing a unit nothing connected is not an error."""
    conn = _F_UNITS.pop(int(unit), None)
    if conn is None:
        return np.int32(0)
    if conn.partial:
        conn.handle.write("\n")
    conn.handle.close()
    if str(status).lower() == "delete" and conn.path is not None:
        try:
            os.remove(conn.path)
        except OSError as error:
            return _f_io_error(error.errno or 5000, str(error), strict)[0]
    return np.int32(0)


def _f_connection(unit: Any, strict: bool) -> Any:
    conn = _F_UNITS.get(int(unit))
    if conn is None and strict:
        raise OSError(f"Fortran I/O error: unit {int(unit)} is not connected")
    return conn


def _f_rewind(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.seek(0)
    conn.record, conn.column, conn.starts = None, 0, []
    return np.int32(0)


def _f_backspace(unit: Any, strict: bool = True) -> Any:
    """Fortran BACKSPACE: position before the record just read."""
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    if conn.starts:
        conn.handle.seek(conn.starts.pop())
    conn.record, conn.column = None, 0
    return np.int32(0)


def _f_endfile(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.truncate()
    conn.record, conn.column = None, 0
    return np.int32(0)


def _f_flush(unit: Any, strict: bool = True) -> Any:
    conn = _f_connection(unit, strict)
    if conn is None:
        return np.int32(5001)
    conn.handle.flush()
    return np.int32(0)


def _f_inquire(unit: Any, file: Any, what: str) -> Any:
    """One INQUIRE output specifier's value.

    One call per specifier, because every specifier is a write and the
    emitter renders each as its own assignment.
    """
    key = str(what).lower()
    conn = None
    path = None if file is None else str(file)
    if path is not None:
        conn = next((c for c in _F_UNITS.values() if c.path == path), None)
    elif unit is not None:
        conn = _F_UNITS.get(int(unit))
    connected = conn is not None or (
        path is None and unit is not None and int(unit) in _F_PRECONNECTED
    )
    if key == "opened":
        return bool(connected)
    if key == "exist":
        return bool(os.path.exists(path)) if path is not None else bool(connected)
    if key == "named":
        return bool(conn is not None and conn.path is not None)
    if key == "name":
        return conn.path if conn is not None and conn.path is not None else ""
    if key == "number":
        return np.int32(conn.unit if conn is not None else -1)
    if key == "size":
        target = path if path is not None else (conn.path if conn is not None else None)
        return np.int32(os.path.getsize(target) if target and os.path.exists(target) else -1)
    if key == "pos":
        return np.int32(conn.handle.tell() + 1 if conn is not None else -1)
    if key == "iostat":
        return np.int32(0)
    if key == "iomsg":
        return ""
    if key in (
        "form",
        "access",
        "action",
        "position",
        "sequential",
        "direct",
        "formatted",
        "unformatted",
        "recl",
        "nextrec",
    ):
        return _f_inquire_connection(conn, key)
    raise ValueError(f"_f_inquire: unsupported specifier {what!r}")


def _f_inquire_connection(conn: Any, key: str) -> Any:
    """The specifiers that describe *how* a unit is connected."""
    if key == "recl":
        return np.int32(-1)
    if key == "nextrec":
        return np.int32(0)
    if conn is None:
        return np.int32(-1) if key in ("recl", "nextrec") else "UNDEFINED"
    if key == "form":
        return conn.form.upper()
    if key == "access":
        return conn.access.upper()
    if key == "action":
        return "READWRITE"
    if key == "position":
        return "ASIS"
    if key == "sequential":
        return "YES" if conn.access == "sequential" else "NO"
    if key == "direct":
        return "YES" if conn.access == "direct" else "NO"
    if key == "formatted":
        return "YES" if conn.form == "formatted" else "NO"
    return "YES" if conn.form == "unformatted" else "NO"


def _f_print(fmt: Any, *items: Any) -> None:
    """PRINT: the record it writes to standard output, formatted the way
    gfortran formats one. Kept rather than stubbed because the item list is
    a read, and a stub told the read/write gate nothing was read."""
    print(_f_list_write(*items) if fmt is None else _f_fmt_write(str(fmt), *items))


def _f_write(unit: Any, fmt: Any = None, items: Any = (), advance: Any = "yes") -> Any:
    """Fortran WRITE to an external unit: the records it puts in the file.

    Translated rather than stubbed for a unit the program itself connected,
    because for a routine whose whole purpose is the file it produces --
    ``saveppm`` writes a PPM and returns nothing else -- a stub is not a
    lossy translation but an empty one, and there is nothing left for a
    differential to compare.

    A unit no OPEN in this translation connected is the log destination it
    always was: the preconnected standard output, or a diagnostic the source
    sends to a unit the caller connected. Those records are written where
    ``PRINT``'s go, so the item list is still read, and no file is invented
    for a connection this translation does not hold.

    ``advance='no'`` leaves the file inside the record, which is what the
    next WRITE then continues; every other transfer ends it.
    """
    values = _f_io_values(items)
    conn = _F_UNITS.get(int(unit))
    if conn is None:
        print(_f_list_write(*values) if fmt is None else _f_fmt_write(str(fmt), *values))
        return np.int32(0)
    if conn.form == "unformatted":
        conn.handle.write(_f_unformatted_bytes(values))
        return np.int32(0)
    records = [_f_list_write(*values)] if fmt is None else _f_fmt_records(str(fmt), values)
    text = "\n".join(records)
    nonadvancing = str(advance).strip().lower() == "no"
    if not nonadvancing:
        text += "\n"
    conn.handle.write(text)
    conn.partial = nonadvancing
    return np.int32(0)


def _f_unformatted_bytes(values: list[Any]) -> bytes:
    """One unformatted transfer's item list, as the bytes gfortran writes for
    a stream connection: a character is its own byte, a number its raw
    little-endian image. A LOGICAL is refused for the reason
    ``_f_read_stream`` refuses to read one -- four bytes to gfortran, one to
    NumPy."""
    out = bytearray()
    for value in values:
        if isinstance(value, str):
            out += value.encode("latin-1")
        elif isinstance(value, (bool, np.bool_)):
            raise OSError("Fortran I/O error: unformatted stream WRITE of bool")
        else:
            out += np.asarray(value).tobytes()
    return bytes(out)


_F_READ_DTYPES = {
    "float64": np.float64,
    "float32": np.float32,
    "int32": np.int32,
    "int64": np.int64,
    "bool": np.bool_,
}
"""Item dtype -> what a parsed field becomes. ``str`` is the field itself."""

_F_REPEAT = _re.compile(r"(\d+)\*(.*)")
"""``3*1.0`` in list-directed input: three values, not one."""


def _f_seek(conn: Any, pos: Any) -> None:
    """POS=: put the connection at the ``pos``th byte of the file, counting
    from one, the way Fortran counts a stream position. Whatever record the
    connection was positioned inside is left behind with it."""
    conn.handle.seek(max(int(pos) - 1, 0))
    conn.record, conn.column = None, 0


def _f_read(
    unit: Any,
    fmt: Any = None,
    items: Any = (),
    advance: str = "yes",
    pos: Any = None,
    strict: bool = True,
) -> tuple[Any, ...]:
    """Fortran READ from a connected unit.

    ``items`` is one ``(dtype, count, width)`` per input item: ``count`` is
    None for a scalar and the element count for an array item, ``width`` the
    declared character length. Returns ``(iostat, value, ...)`` in item
    order, so the emitter unpacks the statement's item list straight out of
    it -- which is the point of translating READ at all.
    """
    blanks = tuple(_f_read_blank(spec) for spec in items)
    conn = _F_UNITS.get(int(unit))
    if conn is None:
        if strict:
            raise OSError(f"Fortran I/O error: READ on unit {int(unit)}, which is not connected")
        return (np.int32(5002), *blanks)
    if pos is not None:
        _f_seek(conn, pos)
    if conn.form != "formatted":
        if conn.access != "stream":
            # Refused rather than approximated: an unformatted *record's*
            # layout -- the length markers around it -- is the compiler's, and
            # guessing at it would put wrong numbers in the right variables.
            # An unformatted stream has no records and nothing to guess: the
            # file is the values, laid end to end, which is why it is read
            # below rather than refused with them.
            raise OSError(f"Fortran I/O error: READ from unformatted unit {int(unit)}")
        values, ios = _f_read_stream(conn, items)
        if ios == 0:
            return (np.int32(0), *values)
        if strict:
            raise EOFError(f"Fortran I/O error {ios} reading unit {int(unit)}")
        return (np.int32(ios), *blanks)
    spelled = "*" if fmt is None else str(fmt).strip()
    if spelled == "*":
        values, ios = _f_read_list(conn, items)
    else:
        values, ios = _f_read_formatted(conn, spelled, items, str(advance).lower() == "no")
    if ios != 0:
        if strict:
            raise EOFError(f"Fortran I/O error {ios} reading unit {int(unit)}")
        return (np.int32(ios), *blanks)
    return (np.int32(0), *values)


def _f_read_blank(spec: Any) -> Any:
    """What an item keeps when the READ that would have written it failed."""
    dtype, count, _width = spec
    if count is not None:
        if dtype == "str":
            return np.array([""] * int(count), dtype=object)
        return np.zeros(int(count), dtype=_F_READ_DTYPES.get(dtype, np.float64))
    if dtype == "str":
        return ""
    return _F_READ_DTYPES.get(dtype, np.float64)(0)


def _f_read_stream(conn: Any, items: Any) -> tuple[Any, int]:
    """An unformatted stream READ: the items, taken from the file as bytes.

    No records and no length markers -- ``access='stream'`` with no FORM= is
    the connection a program reads a PPM's pixels through, one ``character``
    per byte -- so each item takes exactly the storage its type occupies.
    A short read is end of file, and leaves the items alone.
    """
    values: list[Any] = []
    for dtype, count, width in items:
        size = int(count) if count is not None else 1
        if dtype == "str":
            each = int(width) if width else 1
            raw = conn.handle.read(size * each)
            if len(raw) < size * each:
                return (), -1  # IOSTAT_END
            text = raw.decode("latin-1")
            taken: Any = [text[at * each : (at + 1) * each] for at in range(size)]
            if count is None:
                values.append(taken[0])
                continue
            values.append(np.array(taken, dtype=object))
            continue
        if dtype not in _F_READ_DTYPES or dtype == "bool":
            # A LOGICAL is four bytes to gfortran and one to NumPy; reading it
            # here would put the wrong bytes in the right variable.
            raise OSError(f"Fortran I/O error: unformatted stream READ of {dtype}")
        element = np.dtype(_F_READ_DTYPES[dtype])
        raw = conn.handle.read(size * element.itemsize)
        if len(raw) < size * element.itemsize:
            return (), -1
        parsed = np.frombuffer(raw, dtype=element)
        values.append(element.type(parsed[0]) if count is None else parsed.copy())
    return tuple(values), 0


def _f_next_record(conn: Any) -> Any:
    """The next record, or None at end of file."""
    start = conn.handle.tell()
    line = conn.handle.readline()
    if line == "":
        return None
    conn.starts.append(start)
    return line.rstrip("\n").rstrip("\r")


def _f_list_tokens(text: str) -> list[str]:
    """One record's list-directed values. Blanks and commas separate them,
    quotes group them, ``r*v`` repeats one."""
    tokens: list[str] = []
    current, quote = "", ""
    for ch in text:
        if quote:
            if ch == quote:
                tokens.append(current)
                current, quote = "", ""
            else:
                current += ch
        elif ch in "'\"":
            quote = ch
        elif ch in " \t,":
            if current:
                tokens.append(current)
                current = ""
        else:
            current += ch
    if current:
        tokens.append(current)
    expanded: list[str] = []
    for token in tokens:
        repeat = _F_REPEAT.fullmatch(token)
        if repeat and repeat.group(2):
            expanded.extend([repeat.group(2)] * int(repeat.group(1)))
        else:
            expanded.append(token)
    return expanded


def _f_read_list(conn: Any, items: Any) -> tuple[Any, int]:
    """A list-directed READ: values, across as many records as it takes."""
    needed = sum(1 if count is None else int(count) for _d, count, _w in items)
    tokens: list[str] = []
    while len(tokens) < needed:
        if conn.record is None:
            record = _f_next_record(conn)
            if record is None:
                return (), -1  # IOSTAT_END
            conn.record, conn.column = record, 0
        tokens.extend(_f_list_tokens(conn.record[conn.column :]))
        conn.column = len(conn.record)
        if len(tokens) < needed:
            conn.record = None  # the item list is not satisfied: read on
    conn.record, conn.column = None, 0  # a list-directed READ advances
    return _f_group(items, tokens[:needed]), 0


def _f_read_formatted(conn: Any, fmt: str, items: Any, nonadvancing: bool) -> tuple[Any, int]:
    """A formatted READ, over the edit descriptors ``_f_fmt_write`` writes."""
    body = fmt.strip()
    if body.startswith("(") and body.endswith(")"):
        body = body[1:-1]
    slots = [
        (dtype, width)
        for dtype, count, width in items
        for _ in range(1 if count is None else int(count))
    ]
    if conn.record is None:
        record = _f_next_record(conn)
        if record is None:
            return (), -1
        conn.record, conn.column = record, 0
    values: list[Any] = []
    pos = 0
    while len(values) < len(slots):
        if pos >= len(body):
            # The format is exhausted before the item list: Fortran starts it
            # again on the next record.
            record = _f_next_record(conn)
            if record is None:
                return (), -1
            conn.record, conn.column, pos = record, 0, 0
            if not body:
                raise ValueError(f"_f_read: format {fmt!r} has no edit descriptor")
        match = _FMT_TOKEN.match(body, pos)
        if not match or match.end() == pos:
            raise ValueError(f"_f_read: cannot parse {fmt!r}")
        pos = match.end()
        repeat = int(match.group("rep")) if match.group("rep") else 1
        edit = match.group("ed")
        upper = edit.upper()
        for _ in range(repeat):
            if upper.startswith(("'", '"')):
                conn.column += len(edit) - 2
            elif upper.endswith("X"):
                conn.column += int(upper[:-1]) if upper[:-1] else 1
            elif upper == "/":
                record = _f_next_record(conn)
                if record is None:
                    return (), -1
                conn.record, conn.column = record, 0
            elif len(values) < len(slots):
                if nonadvancing and conn.column >= len(conn.record):
                    # End of record: the file is positioned after it, and the
                    # loop that reads a record character by character stops
                    # here rather than running into the next one.
                    conn.record, conn.column = None, 0
                    return (), -2  # IOSTAT_EOR
                values.append(_f_take_field(conn, upper, slots[len(values)][1]))
    if not nonadvancing:
        conn.record, conn.column = None, 0
    return _f_group(items, values), 0


def _f_take_field(conn: Any, upper: str, width: Any) -> str:
    """The characters one data edit descriptor consumes, blank-padded (the
    default PAD='YES') when the record ends inside the field."""
    if upper[0] == "A":
        rest = len(conn.record) - conn.column
        size = int(upper[1:]) if len(upper) > 1 else (int(width) if width else rest)
    else:
        spec = upper[2:] if upper.startswith(("ES", "EN")) else upper[1:]
        size = int(spec.split(".")[0].split("E")[0])
    field = str(conn.record[conn.column : conn.column + size])
    conn.column += size
    return field.ljust(size)


def _f_read_value(field: str, dtype: Any) -> Any:
    """One field, as the value its item's declared type gives it."""
    text = field.strip()
    if dtype == "str":
        return field
    if dtype == "bool":
        return np.bool_(text[:1].upper() == "T" or text[:2].upper() == ".T")
    if not text:
        return _F_READ_DTYPES.get(dtype, np.float64)(0)
    if dtype in ("int32", "int64"):
        return _F_READ_DTYPES[dtype](int(float(text.replace("d", "e").replace("D", "e"))))
    return _F_READ_DTYPES.get(dtype, np.float64)(float(text.replace("d", "e").replace("D", "e")))


def _f_group(items: Any, fields: Any) -> tuple[Any, ...]:
    """The fields read, grouped back onto the items that asked for them."""
    grouped: list[Any] = []
    at = 0
    for dtype, count, _width in items:
        if count is None:
            grouped.append(_f_read_value(fields[at], dtype))
            at += 1
        else:
            size = int(count)
            taken = [_f_read_value(f, dtype) for f in fields[at : at + size]]
            at += size
            grouped.append(
                np.array(taken, dtype=object if dtype == "str" else _F_READ_DTYPES[dtype])
            )
    return tuple(grouped)

def _make_vegetation_physical_properties():
    """factory for type(vegetation_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.wtgcell_iac = None
    o.topounit = None
    o.wttopounit = None
    o.landunit = None
    o.wtlunit = None
    o.column = None
    o.wtcol = None
    o.itype = None
    o.mxy = None
    o.active = None
    o.is_on_soil_col = None
    o.is_on_crop_col = None
    o.is_veg = None
    o.is_bareground = None
    o.wt_ed = None
    o.sp_pftorder_index = None
    o.is_fates = None
    return o

def _make_waterstate_type():
    """factory for type(waterstate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.do_capsnow_col = None
    o.snow_depth_col = None
    o.snow_persistence_col = None
    o.snowdp_col = None
    o.snowice_col = None
    o.snowliq_col = None
    o.int_snow_col = None
    o.snow_layer_unity_col = None
    o.bw_col = None
    o.finundated_col = None
    o.h2osoi_tend_tsl_col = None
    o.rhvap_soi_col = None
    o.rho_vap_col = None
    o.smp_l_col = None
    o.h2osno_col = None
    o.h2osno_old_col = None
    o.h2osoi_liq_col = None
    o.h2osoi_ice_col = None
    o.h2osoi_liq_old_col = None
    o.h2osoi_ice_old_col = None
    o.h2osoi_liqice_10cm_col = None
    o.h2osoi_vol_col = None
    o.air_vol_col = None
    o.h2osoi_liqvol_col = None
    o.h2osoi_icevol_col = None
    o.h2ocan_patch = None
    o.h2ocan_col = None
    o.h2osfc_col = None
    o.swe_old_col = None
    o.liq1_grc = None
    o.liq2_grc = None
    o.ice1_grc = None
    o.ice2_grc = None
    o.tws_grc = None
    o.tws_month_beg_grc = None
    o.tws_month_end_grc = None
    o.total_plant_stored_h2o_col = None
    o.snw_rds_col = None
    o.snw_rds_top_col = None
    o.h2osno_top_col = None
    o.sno_liq_top_col = None
    o.q_ref2m_patch = None
    o.rh_ref2m_patch = None
    o.rh_ref2m_r_patch = None
    o.rh_ref2m_u_patch = None
    o.rh_af_patch = None
    o.qg_snow_col = None
    o.qg_soil_col = None
    o.qg_h2osfc_col = None
    o.qg_col = None
    o.dqgdt_col = None
    o.qaf_lun = None
    o.frac_sno_col = None
    o.frac_sno_eff_col = None
    o.frac_iceold_col = None
    o.frac_h2osfc_col = None
    o.wf_col = None
    o.wf2_col = None
    o.fwet_patch = None
    o.fdry_patch = None
    o.begwb_patch = None
    o.begwb_col = None
    o.begwb_grc = None
    o.endwb_patch = None
    o.endwb_col = None
    o.endwb_grc = None
    o.errh2o_patch = None
    o.errh2o_col = None
    o.errh2o_grc = None
    o.errh2osno_col = None
    o.h2osoi_liq_depth_intg_col = None
    o.h2osoi_ice_depth_intg_col = None
    o.beg_h2ocan_grc = None
    o.beg_h2osno_grc = None
    o.beg_h2osfc_grc = None
    o.beg_h2osoi_liq_grc = None
    o.beg_h2osoi_ice_grc = None
    o.end_h2ocan_grc = None
    o.end_h2osno_grc = None
    o.end_h2osfc_grc = None
    o.end_h2osoi_liq_grc = None
    o.end_h2osoi_ice_grc = None
    o.vsfm_fliq_col_1d = None
    o.vsfm_sat_col_1d = None
    o.vsfm_mass_col_1d = None
    o.vsfm_smpl_col_1d = None
    o.vsfm_soilp_col_1d = None
    o.soilp_col = None
    return o

def _make_waterflux_type():
    """factory for type(waterflux_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd_patch = None
    o.qflx_prec_grnd_col = None
    o.qflx_rain_grnd_patch = None
    o.qflx_rain_grnd_col = None
    o.qflx_snow_grnd_patch = None
    o.qflx_snow_grnd_col = None
    o.qflx_sub_snow_patch = None
    o.qflx_sub_snow_col = None
    o.qflx_sub_snow_vol_col = None
    o.qflx_evap_soi_patch = None
    o.qflx_evap_soi_col = None
    o.qflx_evap_veg_patch = None
    o.qflx_evap_veg_col = None
    o.qflx_evap_can_patch = None
    o.qflx_evap_can_col = None
    o.qflx_evap_tot_patch = None
    o.qflx_evap_tot_col = None
    o.qflx_evap_grnd_patch = None
    o.qflx_evap_grnd_col = None
    o.qflx_phs_neg_col = None
    o.qflx_snwcp_liq_patch = None
    o.qflx_snwcp_liq_col = None
    o.qflx_snwcp_ice_patch = None
    o.qflx_snwcp_ice_col = None
    o.qflx_tran_veg_patch = None
    o.qflx_tran_veg_col = None
    o.qflx_dew_snow_patch = None
    o.qflx_dew_snow_col = None
    o.qflx_dew_grnd_patch = None
    o.qflx_dew_grnd_col = None
    o.qflx_prec_intr_patch = None
    o.qflx_prec_intr_col = None
    o.qflx_ev_snow_patch = None
    o.qflx_ev_snow_col = None
    o.qflx_ev_soil_patch = None
    o.qflx_ev_soil_col = None
    o.qflx_ev_h2osfc_patch = None
    o.qflx_ev_h2osfc_col = None
    o.qflx_gross_evap_soil_col = None
    o.qflx_gross_infl_soil_col = None
    o.qflx_adv_col = None
    o.qflx_rootsoi_col = None
    o.qflx_rootsoi_frac_patch = None
    o.dwb_col = None
    o.qflx_infl_col = None
    o.qflx_surf_col = None
    o.qflx_drain_col = None
    o.qflx_totdrain_col = None
    o.qflx_top_soil_col = None
    o.qflx_h2osfc_to_ice_col = None
    o.qflx_h2osfc_surf_col = None
    o.qflx_snow_h2osfc_col = None
    o.qflx_drain_perched_col = None
    o.qflx_deficit_col = None
    o.qflx_floodc_col = None
    o.qflx_sl_top_soil_col = None
    o.qflx_snomelt_col = None
    o.qflx_snow_melt_col = None
    o.qflx_qrgwl_col = None
    o.qflx_runoff_col = None
    o.qflx_runoff_r_col = None
    o.qflx_runoff_u_col = None
    o.qflx_rsub_sat_col = None
    o.qflx_snofrz_lyr_col = None
    o.qflx_snofrz_col = None
    o.qflx_glcice_col = None
    o.qflx_glcice_frz_col = None
    o.qflx_glcice_melt_col = None
    o.qflx_drain_vr_col = None
    o.qflx_h2osfc2topsoi_col = None
    o.qflx_snow2topsoi_col = None
    o.qflx_lateral_col = None
    o.snow_sources_col = None
    o.snow_sinks_col = None
    o.qflx_liq_dynbal_grc = None
    o.qflx_ice_dynbal_grc = None
    o.qflx_irrig_patch = None
    o.qflx_real_irrig_patch = None
    o.qflx_surf_irrig_col = None
    o.qflx_grnd_irrig_col = None
    o.qflx_grnd_irrig_patch = None
    o.qflx_surf_irrig_patch = None
    o.qflx_supply_patch = None
    o.qflx_irrig_col = None
    o.qflx_irr_demand_col = None
    o.irrig_rate_patch = None
    o.qflx_over_supply_patch = None
    o.qflx_over_supply_col = None
    o.n_irrig_steps_left_patch = None
    o.mflx_infl_col_1d = None
    o.mflx_dew_col_1d = None
    o.mflx_et_col_1d = None
    o.mflx_drain_col_1d = None
    o.mflx_drain_perched_col_1d = None
    o.mflx_snowlyr_col_1d = None
    o.mflx_sub_snow_col_1d = None
    o.mflx_snowlyr_col = None
    o.mflx_neg_snow_col_1d = None
    o.mflx_infl_col = None
    o.mflx_dew_col = None
    o.mflx_snowlyr_disp_col = None
    o.mflx_sub_snow_col = None
    o.mflx_et_col = None
    o.mflx_drain_col = None
    o.mflx_recharge_col = None
    o.sapflow_patch = None
    return o

def _make_canopystate_type():
    """factory for type(canopystate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.frac_veg_nosno_patch = None
    o.frac_veg_nosno_alb_patch = None
    o.tlai_patch = None
    o.tsai_patch = None
    o.tlai_hist_patch = None
    o.tsai_hist_patch = None
    o.htop_hist_patch = None
    o.elai_patch = None
    o.esai_patch = None
    o.elai240_patch = None
    o.laisun_patch = None
    o.laisha_patch = None
    o.laisun_z_patch = None
    o.laisha_z_patch = None
    o.mlaidiff_patch = None
    o.annlai_patch = None
    o.htop_patch = None
    o.hbot_patch = None
    o.displa_patch = None
    o.fsun_patch = None
    o.fsun24_patch = None
    o.fsun240_patch = None
    o.alt_col = None
    o.alt_indx_col = None
    o.altmax_col = None
    o.altmax_lastyear_col = None
    o.altmax_indx_col = None
    o.altmax_lastyear_indx_col = None
    o.altmax_1989_col = None
    o.altmax_ever_col = None
    o.altmax_1989_indx_col = None
    o.altmax_ever_indx_col = None
    o.dewmx_patch = None
    o.dleaf_patch = None
    o.lbl_rsc_h2o_patch = None
    o.vegwp_patch = None
    return o

def _make_temperature_type():
    """factory for type(temperature_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_veg_patch = None
    o.t_h2osfc_col = None
    o.t_h2osfc_bef_col = None
    o.t_ssbef_col = None
    o.t_soisno_col = None
    o.t_soi10cm_col = None
    o.t_soi17cm_col = None
    o.t_lake_col = None
    o.t_grnd_col = None
    o.t_grnd_r_col = None
    o.t_grnd_u_col = None
    o.t_building_lun = None
    o.snot_top_col = None
    o.dtdz_top_col = None
    o.thv_col = None
    o.thm_patch = None
    o.t_a10_patch = None
    o.t_a10min_patch = None
    o.t_a5min_patch = None
    o.taf_lun = None
    o.t_ref2m_patch = None
    o.t_ref2m_r_patch = None
    o.t_ref2m_u_patch = None
    o.t_ref2m_min_patch = None
    o.t_ref2m_min_r_patch = None
    o.t_ref2m_min_u_patch = None
    o.t_ref2m_max_patch = None
    o.t_ref2m_max_r_patch = None
    o.t_ref2m_max_u_patch = None
    o.t_ref2m_min_inst_patch = None
    o.t_ref2m_min_inst_r_patch = None
    o.t_ref2m_min_inst_u_patch = None
    o.t_ref2m_max_inst_patch = None
    o.t_ref2m_max_inst_r_patch = None
    o.t_ref2m_max_inst_u_patch = None
    o.t_veg24_patch = None
    o.t_veg240_patch = None
    o.gdd0_patch = None
    o.gdd8_patch = None
    o.gdd10_patch = None
    o.gdd020_patch = None
    o.gdd820_patch = None
    o.gdd1020_patch = None
    o.hc_soi_col = None
    o.hc_soisno_col = None
    o.heat1_grc = None
    o.heat2_grc = None
    o.liquid_water_temp1_grc = None
    o.liquid_water_temp2_grc = None
    o.imelt_col = None
    o.emv_patch = None
    o.emg_col = None
    o.xmf_col = None
    o.xmf_h2osfc_col = None
    o.fact_col = None
    o.c_h2osfc_col = None
    o.t_soil_col_1d = None
    o.t_nearsurf_col = None
    return o

def _make_energyflux_type():
    """factory for type(energyflux_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_h2osfc_to_snow_col = None
    o.eflx_sh_grnd_patch = None
    o.eflx_sh_veg_patch = None
    o.eflx_sh_snow_patch = None
    o.eflx_sh_soil_patch = None
    o.eflx_sh_h2osfc_patch = None
    o.eflx_sh_tot_patch = None
    o.eflx_sh_tot_u_patch = None
    o.eflx_sh_tot_r_patch = None
    o.eflx_lh_tot_patch = None
    o.eflx_lh_tot_u_patch = None
    o.eflx_lh_tot_r_patch = None
    o.eflx_lh_vegt_patch = None
    o.eflx_lh_vege_patch = None
    o.eflx_lh_grnd_patch = None
    o.eflx_soil_grnd_patch = None
    o.eflx_soil_grnd_u_patch = None
    o.eflx_soil_grnd_r_patch = None
    o.eflx_lwrad_net_patch = None
    o.eflx_lwrad_net_r_patch = None
    o.eflx_lwrad_net_u_patch = None
    o.eflx_lwrad_out_patch = None
    o.eflx_lwrad_out_r_patch = None
    o.eflx_lwrad_out_u_patch = None
    o.eflx_snomelt_col = None
    o.eflx_snomelt_r_col = None
    o.eflx_snomelt_u_col = None
    o.eflx_gnet_patch = None
    o.eflx_grnd_lake_patch = None
    o.eflx_dynbal_grc = None
    o.eflx_bot_col = None
    o.eflx_fgr12_col = None
    o.eflx_fgr_col = None
    o.eflx_building_heat_col = None
    o.eflx_urban_ac_col = None
    o.eflx_urban_heat_col = None
    o.eflx_anthro_patch = None
    o.eflx_traffic_patch = None
    o.eflx_wasteheat_patch = None
    o.eflx_heat_from_ac_patch = None
    o.eflx_traffic_lun = None
    o.eflx_wasteheat_lun = None
    o.eflx_heat_from_ac_lun = None
    o.eflx_hs_h2osfc_col = None
    o.eflx_hs_top_snow_col = None
    o.eflx_hs_soil_col = None
    o.eflx_sabg_lyr_col = None
    o.dgnetdt_patch = None
    o.netrad_patch = None
    o.cgrnd_patch = None
    o.cgrndl_patch = None
    o.cgrnds_patch = None
    o.eflx_dhsdt_col = None
    o.dlrad_patch = None
    o.ulrad_patch = None
    o.taux_patch = None
    o.tauy_patch = None
    o.canopy_cond_patch = None
    o.btran_patch = None
    o.btran_min_patch = None
    o.btran_min_inst_patch = None
    o.bsun_patch = None
    o.bsha_patch = None
    o.btran2_patch = None
    o.rresis_patch = None
    o.htvp_col = None
    o.eflx_soil_grnd_col = None
    o.eflx_rnet_soil_col = None
    o.eflx_fgr0_soil_col = None
    o.eflx_fgr0_snow_col = None
    o.eflx_fgr0_h2osfc_col = None
    o.errsoi_patch = None
    o.errsoi_col = None
    o.errseb_patch = None
    o.errseb_col = None
    o.errsol_patch = None
    o.errsol_col = None
    o.errlon_patch = None
    o.errlon_col = None
    o.eflx_dynbal_dribbler = None
    return o

def _make_soilstate_type():
    """factory for type(soilstate_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.sandfrac_patch = None
    o.clayfrac_patch = None
    o.grvlfrac_patch = None
    o.mss_frc_cly_vld_col = None
    o.cellorg_col = None
    o.cellsand_col = None
    o.cellclay_col = None
    o.cellgrvl_col = None
    o.bd_col = None
    o.hksat_col = None
    o.hksat_min_col = None
    o.hk_l_col = None
    o.smp_l_col = None
    o.smpmin_col = None
    o.bsw_col = None
    o.watsat_col = None
    o.watdry_col = None
    o.watopt_col = None
    o.watfc_col = None
    o.watmin_col = None
    o.sucsat_col = None
    o.sucmin_col = None
    o.soilbeta_col = None
    o.soilalpha_col = None
    o.soilalpha_u_col = None
    o.soilpsi_col = None
    o.wtfact_col = None
    o.porosity_col = None
    o.eff_porosity_col = None
    o.gwc_thr_col = None
    o.thk_col = None
    o.tkmg_col = None
    o.tkdry_col = None
    o.tksatu_col = None
    o.csol_col = None
    o.rootr_patch = None
    o.rootr_col = None
    o.rootfr_col = None
    o.rootfr_patch = None
    o.rootr_road_perv_col = None
    o.rootfr_road_perv_col = None
    o.root_depth_patch = None
    o.k_soil_root_patch = None
    o.root_conductance_patch = None
    o.soil_conductance_patch = None
    o.tillage_col = None
    o.litho_col = None
    return o

def _make_photosyns_type():
    """factory for type(photosyns_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.c3flag_patch = None
    o.ac_patch = None
    o.aj_patch = None
    o.ap_patch = None
    o.ag_patch = None
    o.an_patch = None
    o.vcmax_z_patch = None
    o.vcmax25_top_patch = None
    o.cp_patch = None
    o.kc_patch = None
    o.ko_patch = None
    o.qe_patch = None
    o.tpu_z_patch = None
    o.kp_z_patch = None
    o.theta_cj_patch = None
    o.bbb_patch = None
    o.mbb_patch = None
    o.gs_mol_patch = None
    o.gb_mol_patch = None
    o.rh_leaf_patch = None
    o.alphapsnsun_patch = None
    o.alphapsnsha_patch = None
    o.rc13_canair_patch = None
    o.rc13_psnsun_patch = None
    o.rc13_psnsha_patch = None
    o.psnsun_patch = None
    o.psnsha_patch = None
    o.c13_psnsun_patch = None
    o.c13_psnsha_patch = None
    o.c14_psnsun_patch = None
    o.c14_psnsha_patch = None
    o.psnsun_z_patch = None
    o.psnsha_z_patch = None
    o.psnsun_wc_patch = None
    o.psnsha_wc_patch = None
    o.psnsun_wj_patch = None
    o.psnsha_wj_patch = None
    o.psnsun_wp_patch = None
    o.psnsha_wp_patch = None
    o.fpsn_patch = None
    o.fpsn_wc_patch = None
    o.fpsn_wj_patch = None
    o.fpsn_wp_patch = None
    o.lmrsun_patch = None
    o.lmrsha_patch = None
    o.lmrsun_z_patch = None
    o.lmrsha_z_patch = None
    o.cisun_z_patch = None
    o.cisha_z_patch = None
    o.rssun_z_patch = None
    o.rssha_z_patch = None
    o.rssun_patch = None
    o.rssha_patch = None
    o.psncanopy_patch = None
    o.lmrcanopy_patch = None
    o.ac_phs_patch = None
    o.aj_phs_patch = None
    o.ap_phs_patch = None
    o.ag_phs_patch = None
    o.an_sun_patch = None
    o.an_sha_patch = None
    o.vcmax_z_phs_patch = None
    o.kp_z_phs_patch = None
    o.tpu_z_phs_patch = None
    o.gs_mol_sun_patch = None
    o.gs_mol_sha_patch = None
    return o

def _make_topounit_atmospheric_state():
    """factory for type(topounit_atmospheric_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.tbot = None
    o.thbot = None
    o.pbot = None
    o.rhobot = None
    o.qbot = None
    o.rhbot = None
    o.ubot = None
    o.vbot = None
    o.wsresp = None
    o.tau_est = None
    o.ugust = None
    o.windbot = None
    o.zbot = None
    o.po2bot = None
    o.pco2bot = None
    o.pc13o2bot = None
    o.pch4bot = None
    o.rh24h = None
    o.wind24h = None
    return o

def _make_topounit_atmospheric_flux():
    """factory for type(topounit_atmospheric_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.rain = None
    o.snow = None
    o.solad = None
    o.solai = None
    o.solar = None
    o.lwrad = None
    o.solad_pp = None
    o.solai_pp = None
    o.solar_pp = None
    o.lwrad_pp = None
    o.prec24h = None
    o.prec10d = None
    o.prec60d = None
    o.fsd24h = None
    o.fsd240h = None
    o.fsi24h = None
    o.fsi240h = None
    return o

def _make_topounit_energy_state():
    """factory for type(topounit_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_rad = None
    o.eflx_lwrad_out_topo = None
    o.t_grnd = None
    return o

def _make_topounit_water_state():
    """factory for type(topounit_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.from_uphill = None
    return o

def _make_atm2lnd_type():
    """factory for type(atm2lnd_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.forc_u_grc = None
    o.forc_v_grc = None
    o.forc_wind_grc = None
    o.forc_hgt_grc = None
    o.forc_hgt_u_grc = None
    o.forc_hgt_t_grc = None
    o.forc_hgt_q_grc = None
    o.forc_vp_grc = None
    o.forc_rh_grc = None
    o.forc_pco2_grc = None
    o.forc_solad_grc = None
    o.forc_solai_grc = None
    o.forc_solar_grc = None
    o.forc_ndep_grc = None
    o.forc_pdep_grc = None
    o.forc_pc13o2_grc = None
    o.forc_po2_grc = None
    o.forc_aer_grc = None
    o.forc_pch4_grc = None
    o.forc_ndep_mgrz_grc = None
    o.forc_ndep_past_grc = None
    o.forc_ndep_urea_grc = None
    o.forc_ndep_nitr_grc = None
    o.forc_soilph_grc = None
    o.forc_t_not_downscaled_grc = None
    o.forc_th_not_downscaled_grc = None
    o.forc_q_not_downscaled_grc = None
    o.forc_pbot_not_downscaled_grc = None
    o.forc_rho_not_downscaled_grc = None
    o.forc_rain_not_downscaled_grc = None
    o.forc_snow_not_downscaled_grc = None
    o.forc_lwrad_not_downscaled_grc = None
    o.forc_t_downscaled_col = None
    o.forc_th_downscaled_col = None
    o.forc_q_downscaled_col = None
    o.forc_pbot_downscaled_col = None
    o.forc_rho_downscaled_col = None
    o.forc_rain_downscaled_col = None
    o.forc_snow_downscaled_col = None
    o.forc_lwrad_downscaled_col = None
    o.forc_flood_grc = None
    o.volr_grc = None
    o.volrmch_grc = None
    o.supply_grc = None
    o.deficit_grc = None
    o.h2orof_grc = None
    o.frac_h2orof_grc = None
    o.af_precip_grc = None
    o.af_uwind_grc = None
    o.af_vwind_grc = None
    o.af_tbot_grc = None
    o.af_pbot_grc = None
    o.af_shum_grc = None
    o.af_swdn_grc = None
    o.af_lwdn_grc = None
    o.bc_precip_grc = None
    o.fsd24_patch = None
    o.fsd240_patch = None
    o.fsi24_patch = None
    o.fsi240_patch = None
    o.prec365_patch = None
    o.prec60_patch = None
    o.prec10_patch = None
    o.prec24_patch = None
    o.rh24_patch = None
    o.wind24_patch = None
    o.t_mo_patch = None
    o.t_mo_min_patch = None
    o.forc_uovern = None
    o.sza = None
    o.saa = None
    o.cosinc = None
    o.f_short_dir = None
    o.f_short_dif = None
    o.f_short_refl = None
    o.f_long_dif = None
    o.f_long_refl = None
    o.forc_solad_pp_grc = None
    o.forc_solai_pp_grc = None
    o.forc_solar_pp_grc = None
    o.forc_lwrad_not_downscaled_pp_grc = None
    return o

def _make_surfalb_type():
    """factory for type(surfalb_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.coszen_col = None
    o.cosinc_col = None
    o.albd_patch = None
    o.albi_patch = None
    o.albgrd_pur_col = None
    o.albgri_pur_col = None
    o.albgrd_bc_col = None
    o.albgri_bc_col = None
    o.albgrd_oc_col = None
    o.albgri_oc_col = None
    o.albgrd_dst_col = None
    o.albgri_dst_col = None
    o.albgrd_col = None
    o.albgri_col = None
    o.albsod_col = None
    o.albsoi_col = None
    o.albsnd_hst_col = None
    o.albsni_hst_col = None
    o.fd_top_adjust = None
    o.fi_top_adjust = None
    o.f_dir = None
    o.f_rdir = None
    o.f_dif = None
    o.f_rdif = None
    o.ftdd_patch = None
    o.ftid_patch = None
    o.ftii_patch = None
    o.fabd_patch = None
    o.fabd_sun_patch = None
    o.fabd_sha_patch = None
    o.fabi_patch = None
    o.fabi_sun_patch = None
    o.fabi_sha_patch = None
    o.fabd_sun_z_patch = None
    o.fabd_sha_z_patch = None
    o.fabi_sun_z_patch = None
    o.fabi_sha_z_patch = None
    o.flx_absdv_col = None
    o.flx_absdn_col = None
    o.flx_absiv_col = None
    o.flx_absin_col = None
    o.fsun_z_patch = None
    o.tlai_z_patch = None
    o.tsai_z_patch = None
    o.ncan_patch = None
    o.nrad_patch = None
    o.vcmaxcintsun_patch = None
    o.vcmaxcintsha_patch = None
    return o

def _make_solarabs_type():
    """factory for type(solarabs_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fsr_patch = None
    o.fsa_patch = None
    o.fsa_u_patch = None
    o.fsa_r_patch = None
    o.parsun_z_patch = None
    o.parsha_z_patch = None
    o.sabg_soil_patch = None
    o.sabg_snow_patch = None
    o.sabg_patch = None
    o.sabg_chk_patch = None
    o.sabg_lyr_patch = None
    o.sabg_pen_patch = None
    o.sub_surf_abs_sw_col = None
    o.sabv_patch = None
    o.sabs_roof_dir_lun = None
    o.sabs_roof_dif_lun = None
    o.sabs_sunwall_dir_lun = None
    o.sabs_sunwall_dif_lun = None
    o.sabs_shadewall_dir_lun = None
    o.sabs_shadewall_dif_lun = None
    o.sabs_improad_dir_lun = None
    o.sabs_improad_dif_lun = None
    o.sabs_perroad_dir_lun = None
    o.sabs_perroad_dif_lun = None
    o.fsds_nir_d_patch = None
    o.fsds_nir_i_patch = None
    o.fsds_nir_d_ln_patch = None
    o.fsr_nir_d_patch = None
    o.fsr_nir_i_patch = None
    o.fsr_nir_d_ln_patch = None
    o.fsr_vis_d_patch = None
    o.fsr_vis_i_patch = None
    return o

def _make_frictionvel_type():
    """factory for type(frictionvel_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.forc_hgt_u_patch = None
    o.forc_hgt_t_patch = None
    o.forc_hgt_q_patch = None
    o.u10_patch = None
    o.u10_elm_patch = None
    o.u10_with_gusts_elm_patch = None
    o.va_patch = None
    o.vds_patch = None
    o.fv_patch = None
    o.rb1_patch = None
    o.ram1_patch = None
    o.z0m_patch = None
    o.z0mv_patch = None
    o.z0hv_patch = None
    o.z0qv_patch = None
    o.z0mg_col = None
    o.z0hg_col = None
    o.z0qg_col = None
    o.num_iter_patch = None
    o.rah_above_patch = None
    o.rah_below_patch = None
    o.raw_above_patch = None
    o.raw_below_patch = None
    o.ustar_patch = None
    o.um_patch = None
    o.uaf_patch = None
    o.taf_patch = None
    o.qaf_patch = None
    o.obu_patch = None
    o.zeta_patch = None
    o.vpd_patch = None
    return o

def _make_gridcell_physical_properties_type():
    """factory for type(gridcell_physical_properties_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gindex = None
    o.area = None
    o.lat = None
    o.lon = None
    o.latdeg = None
    o.londeg = None
    o.topi = None
    o.topf = None
    o.ntopounits = None
    o.lndi = None
    o.lndf = None
    o.nlandunits = None
    o.coli = None
    o.colf = None
    o.ncolumns = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.stdev_elev = None
    o.sky_view = None
    o.terrain_config = None
    o.sinsl_cosas = None
    o.sinsl_sinas = None
    o.slope_deg = None
    o.aspect_deg = None
    o.horizon_angle_deg = None
    o.sky_view_factor = None
    o.terrain_config_factor = None
    o.max_dayl = None
    o.dayl = None
    o.prev_dayl = None
    o.elevation = None
    o.froudenum = None
    o.maxelevation = None
    o.landunit_indices = None
    return o

def _make_column_physical_properties():
    """factory for type(column_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.topounit = None
    o.wttopounit = None
    o.landunit = None
    o.wtlunit = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.itype = None
    o.active = None
    o.glc_topo = None
    o.micro_sigma = None
    o.n_melt = None
    o.topo_slope = None
    o.topo_std = None
    o.hslp_p10 = None
    o.nlevbed = None
    o.zibed = None
    o.meangradz = None
    o.snl = None
    o.dz = None
    o.z = None
    o.zi = None
    o.zii = None
    o.dz_lake = None
    o.z_lake = None
    o.lakedepth = None
    o.hydrologically_active = None
    o.is_fates = None
    o.is_soil = None
    o.is_crop = None
    o.is_lake = None
    return o

def _make_column_energy_state():
    """factory for type(column_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_soisno = None
    o.t_ssbef = None
    o.t_h2osfc = None
    o.t_h2osfc_bef = None
    o.t_soi10cm = None
    o.t_soi17cm = None
    o.t_grnd = None
    o.t_lake = None
    o.t_grnd_r = None
    o.t_grnd_u = None
    o.snot_top = None
    o.dtdz_top = None
    o.thv = None
    o.hc_soi = None
    o.hc_soisno = None
    o.emg = None
    o.fact = None
    o.c_h2osfc = None
    o.t_nearsurf = None
    return o

def _make_column_water_state():
    """factory for type(column_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.h2osoi_liq = None
    o.h2osoi_ice = None
    o.h2osoi_vol = None
    o.h2osfc = None
    o.h2ocan = None
    o.total_plant_stored_h2o = None
    o.wslake_col = None
    o.h2osoi_liqvol = None
    o.h2osoi_icevol = None
    o.h2osoi_liq_old = None
    o.h2osoi_ice_old = None
    o.bw = None
    o.smp_l = None
    o.soilp = None
    o.swe_old = None
    o.snw_rds = None
    o.air_vol = None
    o.qg_snow = None
    o.qg_soil = None
    o.qg_h2osfc = None
    o.qg = None
    o.dqgdt = None
    o.h2osoi_liqice_10cm = None
    o.h2osno = None
    o.h2osno_old = None
    o.h2osno_top = None
    o.sno_liq_top = None
    o.snowice = None
    o.snowliq = None
    o.int_snow = None
    o.snow_depth = None
    o.snowdp = None
    o.snow_persistence = None
    o.snw_rds_top = None
    o.do_capsnow = None
    o.h2osoi_tend_tsl_col = None
    o.frac_sno = None
    o.frac_sno_eff = None
    o.frac_iceold = None
    o.frac_h2osfc = None
    o.frac_h2osfc_act = None
    o.wf = None
    o.wf2 = None
    o.finundated = None
    o.begwb = None
    o.endwb = None
    o.errh2o = None
    o.errh2osno = None
    o.h2osoi_liq_depth_intg = None
    o.h2osoi_ice_depth_intg = None
    o.vsfm_fliq_col_1d = None
    o.vsfm_sat_col_1d = None
    o.vsfm_mass_col_1d = None
    o.vsfm_smpl_col_1d = None
    o.vsfm_soilp_col_1d = None
    o.h2orof = None
    o.frac_h2orof = None
    o.frac_h2oocn = None
    o.iwp_microrel = None
    o.iwp_exclvol = None
    o.iwp_ddep = None
    o.iwp_subsidence = None
    o.excess_ice = None
    o.frac_melted = None
    return o

def _make_column_carbon_state():
    """factory for type(column_carbon_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.species = 0
    o.rootc = None
    o.totvegc = None
    o.leafc = None
    o.deadstemc = None
    o.fuelc = None
    o.fuelc_crop = None
    o.decomp_cpools_vr = None
    o.ctrunc_vr = None
    o.frootc = None
    o.seedc = None
    o.prod1c = None
    o.prod10c = None
    o.prod100c = None
    o.totprodc = None
    o.dyn_cbal_adjustments = None
    o.totpftc = None
    o.decomp_cpools_1m = None
    o.decomp_cpools = None
    o.cwdc = None
    o.ctrunc = None
    o.totlitc = None
    o.totsomc = None
    o.som1c = None
    o.som2c = None
    o.som3c = None
    o.totlitc_1m = None
    o.totsomc_1m = None
    o.totecosysc = None
    o.totcolc = None
    o.totabgc = None
    o.totblgc = None
    o.totvegc_abg = None
    o.begcb = None
    o.endcb = None
    o.errcb = None
    o.totpftc_beg = None
    o.cwdc_beg = None
    o.totlitc_beg = None
    o.totsomc_beg = None
    o.totpftc_end = None
    o.cwdc_end = None
    o.totlitc_end = None
    o.totsomc_end = None
    o.decomp_som2c_vr = None
    o.cropseedc_deficit = None
    return o

def _make_column_nitrogen_state():
    """factory for type(column_nitrogen_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_npools_vr = None
    o.decomp_npools = None
    o.decomp_npools_1m = None
    o.ntrunc_vr = None
    o.sminn_vr = None
    o.smin_no3_vr = None
    o.smin_nh4_vr = None
    o.smin_nh4sorb_vr = None
    o.smin_no3 = None
    o.smin_nh4 = None
    o.smin_nh4sorb = None
    o.sminn = None
    o.ntrunc = None
    o.cwdn = None
    o.totlitn = None
    o.totsomn = None
    o.som1n = None
    o.som2n = None
    o.som3n = None
    o.totlitn_1m = None
    o.totsomn_1m = None
    o.totecosysn = None
    o.totcoln = None
    o.totabgn = None
    o.totblgn = None
    o.totvegn = None
    o.totpftn = None
    o.plant_n_buffer = None
    o.plant_nbuffer = None
    o.seedn = None
    o.cropseedn_deficit = None
    o.prod1n = None
    o.prod10n = None
    o.prod100n = None
    o.totprodn = None
    o.dyn_nbal_adjustments = None
    o.tan_g1 = None
    o.tan_g2 = None
    o.tan_g3 = None
    o.tan_s0 = None
    o.tan_s1 = None
    o.tan_s2 = None
    o.tan_s3 = None
    o.tan_f1 = None
    o.tan_f2 = None
    o.tan_f3 = None
    o.tan_f4 = None
    o.fert_u1 = None
    o.fert_u2 = None
    o.manure_u_grz = None
    o.manure_a_grz = None
    o.manure_r_grz = None
    o.manure_u_app = None
    o.manure_a_app = None
    o.manure_r_app = None
    o.manure_n_stored = None
    o.manure_tan_stored = None
    o.fan_grz_fract = None
    o.fan_totn = None
    o.totpftn_beg = None
    o.totpftn_end = None
    o.cwdn_beg = None
    o.cwdn_end = None
    o.totlitn_beg = None
    o.totlitn_end = None
    o.totsomn_beg = None
    o.totsomn_end = None
    o.sminn_beg = None
    o.sminn_end = None
    o.smin_no3_beg = None
    o.smin_no3_end = None
    o.smin_nh4_beg = None
    o.smin_nh4_end = None
    o.totprodn_beg = None
    o.totprodn_end = None
    o.seedn_beg = None
    o.seedn_end = None
    o.ntrunc_beg = None
    o.ntrunc_end = None
    o.begnb = None
    o.endnb = None
    o.errnb = None
    return o

def _make_column_phosphorus_state():
    """factory for type(column_phosphorus_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_ppools_vr = None
    o.solutionp_vr = None
    o.labilep_vr = None
    o.secondp_vr = None
    o.occlp_vr = None
    o.primp_vr = None
    o.sminp_vr = None
    o.ptrunc_vr = None
    o.seedp = None
    o.prod1p = None
    o.prod10p = None
    o.prod100p = None
    o.totprodp = None
    o.dyn_pbal_adjustments = None
    o.decomp_ppools = None
    o.decomp_ppools_1m = None
    o.sminp = None
    o.solutionp = None
    o.labilep = None
    o.secondp = None
    o.occlp = None
    o.primp = None
    o.ptrunc = None
    o.cwdp = None
    o.totlitp = None
    o.totsomp = None
    o.totlitp_1m = None
    o.totsomp_1m = None
    o.totecosysp = None
    o.totcolp = None
    o.totvegp = None
    o.totpftp = None
    o.begpb = None
    o.endpb = None
    o.errpb = None
    o.solutionp_vr_cur = None
    o.solutionp_vr_prev = None
    o.labilep_vr_cur = None
    o.labilep_vr_prev = None
    o.secondp_vr_cur = None
    o.secondp_vr_prev = None
    o.occlp_vr_cur = None
    o.occlp_vr_prev = None
    o.primp_vr_cur = None
    o.primp_vr_prev = None
    o.totpftp_beg = None
    o.solutionp_beg = None
    o.labilep_beg = None
    o.secondp_beg = None
    o.totlitp_beg = None
    o.cwdp_beg = None
    o.totsomp_beg = None
    o.totlitp_end = None
    o.totpftp_end = None
    o.solutionp_end = None
    o.labilep_end = None
    o.secondp_end = None
    o.cwdp_end = None
    o.totsomp_end = None
    o.cropseedp_deficit = None
    o.som1p = None
    o.som2p = None
    o.som3p = None
    return o

def _make_column_energy_flux():
    """factory for type(column_energy_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_h2osfc_to_snow = None
    o.eflx_snomelt = None
    o.eflx_snomelt_r = None
    o.eflx_snomelt_u = None
    o.eflx_bot = None
    o.eflx_fgr12 = None
    o.eflx_fgr = None
    o.eflx_building_heat = None
    o.eflx_urban_ac = None
    o.eflx_urban_heat = None
    o.eflx_hs_h2osfc = None
    o.eflx_hs_top_snow = None
    o.eflx_hs_soil = None
    o.eflx_sabg_lyr = None
    o.eflx_dhsdt = None
    o.htvp = None
    o.xmf = None
    o.xmf_h2osfc = None
    o.imelt = None
    o.eflx_soil_grnd = None
    o.eflx_rnet_soil = None
    o.eflx_fgr0_soil = None
    o.eflx_fgr0_snow = None
    o.eflx_fgr0_h2osfc = None
    o.errsoi = None
    o.errseb = None
    o.errsol = None
    o.errlon = None
    return o

def _make_column_water_flux():
    """factory for type(column_water_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd = None
    o.qflx_rain_grnd = None
    o.qflx_snow_grnd = None
    o.qflx_sub_snow = None
    o.qflx_sub_snow_vol = None
    o.qflx_evap_soi = None
    o.qflx_evap_veg = None
    o.qflx_evap_can = None
    o.qflx_evap_tot = None
    o.qflx_evap_grnd = None
    o.qflx_snwcp_liq = None
    o.qflx_snwcp_ice = None
    o.qflx_ice_runoff_xs = None
    o.qflx_tran_veg = None
    o.qflx_dew_snow = None
    o.qflx_dew_grnd = None
    o.qflx_prec_intr = None
    o.qflx_dirct_rain = None
    o.qflx_leafdrip = None
    o.qflx_ev_snow = None
    o.qflx_ev_soil = None
    o.qflx_ev_h2osfc = None
    o.qflx_gross_evap_soil = None
    o.qflx_gross_infl_soil = None
    o.qflx_adv = None
    o.qflx_rootsoi = None
    o.dwb = None
    o.qflx_infl = None
    o.qflx_surf = None
    o.qflx_drain = None
    o.qflx_totdrain = None
    o.qflx_top_soil = None
    o.qflx_h2osfc_to_ice = None
    o.qflx_h2osfc_surf = None
    o.qflx_snow_h2osfc = None
    o.qflx_drain_perched = None
    o.qflx_deficit = None
    o.qflx_floodc = None
    o.qflx_sl_top_soil = None
    o.qflx_snomelt = None
    o.qflx_snow_melt = None
    o.qflx_snomelt_lyr = None
    o.qflx_qrgwl = None
    o.qflx_runoff = None
    o.qflx_runoff_r = None
    o.qflx_runoff_u = None
    o.qflx_rsub_sat = None
    o.qflx_snofrz_lyr = None
    o.qflx_snofrz = None
    o.qflx_glcice = None
    o.qflx_glcice_frz = None
    o.qflx_glcice_melt = None
    o.qflx_glcice_diag = None
    o.qflx_glcice_frz_diag = None
    o.qflx_glcice_melt_diag = None
    o.qflx_drain_vr = None
    o.qflx_h2osfc2topsoi = None
    o.qflx_snow2topsoi = None
    o.qflx_lateral = None
    o.qflx_lnd2ocn = None
    o.snow_sources = None
    o.snow_sinks = None
    o.qflx_surf_irrig = None
    o.qflx_grnd_irrig = None
    o.qflx_irrig = None
    o.qflx_irr_demand = None
    o.qflx_over_supply = None
    o.qflx_h2orof_drain = None
    o.qflx_h2oocn_drain = None
    o.qflx_from_uphill = None
    o.qflx_to_downhill = None
    o.mflx_infl_1d = None
    o.mflx_dew_1d = None
    o.mflx_et_1d = None
    o.mflx_drain_1d = None
    o.mflx_drain_perched_1d = None
    o.mflx_snowlyr_1d = None
    o.mflx_sub_snow_1d = None
    o.mflx_neg_snow_1d = None
    o.mflx_snowlyr = None
    o.mflx_infl = None
    o.mflx_dew = None
    o.mflx_snowlyr_disp = None
    o.mflx_sub_snow = None
    o.mflx_et = None
    o.mflx_drain = None
    o.mflx_recharge = None
    return o

def _make_column_carbon_flux():
    """factory for type(column_carbon_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.decomp_cpools_sourcesink = None
    o.decomp_cascade_hr_vr = None
    o.decomp_cascade_ctransfer_vr = None
    o.decomp_k = None
    o.decomp_cpools_transport_tendency = None
    o.decomp_cascade_hr = None
    o.decomp_cascade_ctransfer = None
    o.hr_vr = None
    o.o_scalar = None
    o.w_scalar = None
    o.t_scalar = None
    o.decomp_cpools_leached = None
    o.phr_vr = None
    o.fphr = None
    o.som_c_leached = None
    o.som_c_runoff = None
    o.phenology_c_to_litr_met_c = None
    o.phenology_c_to_litr_cel_c = None
    o.phenology_c_to_litr_lig_c = None
    o.gap_mortality_c_to_litr_met_c = None
    o.gap_mortality_c_to_litr_cel_c = None
    o.gap_mortality_c_to_litr_lig_c = None
    o.gap_mortality_c_to_cwdc = None
    o.m_decomp_cpools_to_fire_vr = None
    o.m_decomp_cpools_to_fire = None
    o.m_c_to_litr_met_fire = None
    o.m_c_to_litr_cel_fire = None
    o.m_c_to_litr_lig_fire = None
    o.fire_mortality_c_to_cwdc = None
    o.somc_fire = None
    o.somc_erode = None
    o.somc_deposit = None
    o.somc_yield = None
    o.decomp_cpools_erode = None
    o.decomp_cpools_deposit = None
    o.decomp_cpools_yield = None
    o.decomp_cpools_yield_vr = None
    o.harvest_c_to_litr_met_c = None
    o.harvest_c_to_litr_cel_c = None
    o.harvest_c_to_litr_lig_c = None
    o.harvest_c_to_cwdc = None
    o.hrv_deadstemc_to_prod10c = None
    o.hrv_deadstemc_to_prod100c = None
    o.hrv_cropc_to_prod1c = None
    o.dwt_frootc_to_litr_met_c = None
    o.dwt_frootc_to_litr_cel_c = None
    o.dwt_frootc_to_litr_lig_c = None
    o.dwt_livecrootc_to_cwdc = None
    o.dwt_deadcrootc_to_cwdc = None
    o.dwt_slash_cflux = None
    o.dwt_conv_cflux = None
    o.dwt_prod10c_gain = None
    o.dwt_prod100c_gain = None
    o.dwt_crop_productc_gain = None
    o.dwt_closs = None
    o.landuseflux = None
    o.landuptake = None
    o.prod1c_loss = None
    o.prod10c_loss = None
    o.prod100c_loss = None
    o.product_closs = None
    o.lithr = None
    o.somhr = None
    o.hr = None
    o.sr = None
    o.er = None
    o.litfire = None
    o.somfire = None
    o.totfire = None
    o.nep = None
    o.nbp = None
    o.nee = None
    o.cinputs = None
    o.coutputs = None
    o.bgc_cpool_ext_inputs_vr = None
    o.bgc_cpool_ext_loss_vr = None
    o.cwdc_hr = None
    o.cwdc_loss = None
    o.litterc_loss = None
    o.rr = None
    o.rr_vr = None
    o.ar = None
    o.gpp = None
    o.npp = None
    o.fire_closs_p2c = None
    o.fire_closs = None
    o.fire_decomp_closs = None
    o.litfall = None
    o.vegfire = None
    o.wood_harvestc = None
    o.hrv_xsmrpool_to_atm = None
    o.plant_to_litter_cflux = None
    o.plant_to_cwd_cflux = None
    o.annsum_npp = None
    o.plant_c_to_cwdc = None
    o.plant_p_to_cwdp = None
    o.lag_npp = None
    o.externalc_to_decomp_cpools = None
    o.externalc_to_decomp_delta = None
    o.f_co2_soil_vr = None
    o.f_co2_soil = None
    return o

def _make_column_nitrogen_flux():
    """factory for type(column_nitrogen_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.hrv_deadstemn_to_prod10n = None
    o.hrv_deadstemn_to_prod100n = None
    o.m_n_to_litr_met_fire = None
    o.m_n_to_litr_cel_fire = None
    o.m_n_to_litr_lig_fire = None
    o.harvest_n_to_litr_met_n = None
    o.harvest_n_to_litr_cel_n = None
    o.harvest_n_to_litr_lig_n = None
    o.harvest_n_to_cwdn = None
    o.hrv_cropn_to_prod1n = None
    o.m_decomp_npools_to_fire_vr = None
    o.m_decomp_npools_to_fire = None
    o.fire_nloss = None
    o.fire_decomp_nloss = None
    o.fire_nloss_p2c = None
    o.fire_mortality_n_to_cwdn = None
    o.somn_erode = None
    o.somn_deposit = None
    o.somn_yield = None
    o.decomp_npools_erode = None
    o.decomp_npools_deposit = None
    o.decomp_npools_yield = None
    o.decomp_npools_yield_vr = None
    o.wood_harvestn = None
    o.ndep_to_sminn = None
    o.ndep_to_sminn_nh3 = None
    o.ndep_to_sminn_no3 = None
    o.nfix_to_sminn = None
    o.nfix_to_ecosysn = None
    o.fert_to_sminn = None
    o.soyfixn_to_sminn = None
    o.phenology_n_to_litr_met_n = None
    o.phenology_n_to_litr_cel_n = None
    o.phenology_n_to_litr_lig_n = None
    o.gap_mortality_n_to_litr_met_n = None
    o.gap_mortality_n_to_litr_cel_n = None
    o.gap_mortality_n_to_litr_lig_n = None
    o.gap_mortality_n_to_cwdn = None
    o.decomp_cascade_ntransfer_vr = None
    o.decomp_cascade_ntransfer = None
    o.decomp_cascade_sminn_flux_vr = None
    o.decomp_cascade_sminn_flux = None
    o.potential_immob_vr = None
    o.potential_immob = None
    o.actual_immob_vr = None
    o.actual_immob = None
    o.sminn_to_plant_vr = None
    o.sminn_to_plant = None
    o.supplement_to_sminn_vr = None
    o.supplement_to_sminn = None
    o.gross_nmin_vr = None
    o.gross_nmin = None
    o.net_nmin_vr = None
    o.net_nmin = None
    o.sminn_no3_input_vr = None
    o.sminn_nh4_input_vr = None
    o.sminn_no3_input = None
    o.sminn_nh4_input = None
    o.sminn_input = None
    o.bgc_npool_ext_inputs_vr = None
    o.bgc_npool_ext_loss_vr = None
    o.bgc_npool_inputs = None
    o.f_nit_vr = None
    o.f_denit_vr = None
    o.f_nit = None
    o.f_denit = None
    o.pot_f_nit_vr = None
    o.pot_f_denit_vr = None
    o.pot_f_nit = None
    o.pot_f_denit = None
    o.n2_n2o_ratio_denit_vr = None
    o.f_n2o_denit_vr = None
    o.f_n2o_denit = None
    o.f_n2o_nit_vr = None
    o.f_n2o_nit = None
    o.actual_immob_no3_vr = None
    o.actual_immob_nh4_vr = None
    o.smin_no3_to_plant_vr = None
    o.smin_nh4_to_plant_vr = None
    o.actual_immob_no3 = None
    o.actual_immob_nh4 = None
    o.smin_no3_to_plant = None
    o.smin_nh4_to_plant = None
    o.smin_no3_leached_vr = None
    o.smin_no3_leached = None
    o.smin_nh4_leached = None
    o.smin_no3_runoff_vr = None
    o.smin_no3_runoff = None
    o.smin_nh4_runoff = None
    o.nh3_soi_flx = None
    o.smin_no3_massdens_vr = None
    o.soil_bulkdensity = None
    o.k_nitr_t_vr = None
    o.k_nitr_ph_vr = None
    o.k_nitr_h2o_vr = None
    o.k_nitr_vr = None
    o.wfps_vr = None
    o.fmax_denit_carbonsubstrate_vr = None
    o.fmax_denit_nitrate_vr = None
    o.f_denit_base_vr = None
    o.diffus = None
    o.ratio_k1 = None
    o.ratio_no3_co2 = None
    o.soil_co2_prod = None
    o.fr_wfps = None
    o.r_psi = None
    o.anaerobic_frac = None
    o.sminn_to_denit_decomp_cascade_vr = None
    o.sminn_to_denit_decomp_cascade = None
    o.sminn_to_denit_excess_vr = None
    o.sminn_to_denit_excess = None
    o.sminn_leached_vr = None
    o.sminn_leached = None
    o.dwt_slash_nflux = None
    o.dwt_conv_nflux = None
    o.dwt_prod10n_gain = None
    o.dwt_prod100n_gain = None
    o.dwt_crop_productn_gain = None
    o.dwt_frootn_to_litr_met_n = None
    o.dwt_frootn_to_litr_cel_n = None
    o.dwt_frootn_to_litr_lig_n = None
    o.dwt_livecrootn_to_cwdn = None
    o.dwt_deadcrootn_to_cwdn = None
    o.dwt_nloss = None
    o.prod1n_loss = None
    o.prod10n_loss = None
    o.prod100n_loss = None
    o.product_nloss = None
    o.denit = None
    o.ninputs = None
    o.noutputs = None
    o.som_n_leached = None
    o.som_n_runoff = None
    o.decomp_npools_leached = None
    o.decomp_npools_transport_tendency = None
    o.decomp_npools_sourcesink = None
    o.plant_ndemand = None
    o.plant_ndemand_vr = None
    o.f_ngas_decomp_vr = None
    o.f_ngas_decomp = None
    o.f_ngas_nitri_vr = None
    o.f_ngas_nitri = None
    o.f_ngas_denit_vr = None
    o.f_ngas_denit = None
    o.f_n2o_soil_vr = None
    o.f_n2o_soil = None
    o.f_n2_soil_vr = None
    o.f_n2_soil = None
    o.externaln_to_decomp_npools = None
    o.externaln_to_decomp_delta = None
    o.no3_net_transport_vr = None
    o.nh4_net_transport_vr = None
    o.col_plant_ndemand_vr = None
    o.col_plant_nh4demand_vr = None
    o.col_plant_no3demand_vr = None
    o.pmnf_decomp_cascade = None
    o.plant_n_uptake_flux = None
    o.soil_n_immob_flux = None
    o.soil_n_immob_flux_vr = None
    o.soil_n_grossmin_flux = None
    o.plant_to_litter_nflux = None
    o.plant_to_cwd_nflux = None
    o.plant_n_to_cwdn = None
    o.manure_tan_appl = None
    o.manure_n_appl = None
    o.manure_n_grz = None
    o.manure_n_mix = None
    o.manure_n_barns = None
    o.fert_n_appl = None
    o.otherfert_n_appl = None
    o.manure_n_transf = None
    o.nh3_barns = None
    o.nh3_stores = None
    o.nh3_grz = None
    o.nh3_manure_app = None
    o.nh3_fert = None
    o.nh3_otherfert = None
    o.nh3_total = None
    o.manure_no3_to_soil = None
    o.fert_no3_to_soil = None
    o.manure_nh4_to_soil = None
    o.fert_nh4_to_soil = None
    o.manure_nh4_runoff = None
    o.fert_nh4_runoff = None
    o.fan_totnout = None
    o.fan_totnin = None
    o.manure_n_to_sminn = None
    o.synthfert_n_to_sminn = None
    o.manure_n_total = None
    return o

def _make_column_phosphorus_flux():
    """factory for type(column_phosphorus_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.hrv_deadstemp_to_prod10p = None
    o.hrv_deadstemp_to_prod100p = None
    o.m_p_to_litr_met_fire = None
    o.m_p_to_litr_cel_fire = None
    o.m_p_to_litr_lig_fire = None
    o.harvest_p_to_litr_met_p = None
    o.harvest_p_to_litr_cel_p = None
    o.harvest_p_to_litr_lig_p = None
    o.harvest_p_to_cwdp = None
    o.hrv_cropp_to_prod1p = None
    o.m_decomp_ppools_to_fire_vr = None
    o.m_decomp_ppools_to_fire = None
    o.fire_ploss = None
    o.fire_decomp_ploss = None
    o.fire_ploss_p2c = None
    o.fire_mortality_p_to_cwdp = None
    o.wood_harvestp = None
    o.pdep_to_sminp = None
    o.fert_p_to_sminp = None
    o.phenology_p_to_litr_met_p = None
    o.phenology_p_to_litr_cel_p = None
    o.phenology_p_to_litr_lig_p = None
    o.gap_mortality_p_to_litr_met_p = None
    o.gap_mortality_p_to_litr_cel_p = None
    o.gap_mortality_p_to_litr_lig_p = None
    o.gap_mortality_p_to_cwdp = None
    o.decomp_cascade_ptransfer_vr = None
    o.decomp_cascade_ptransfer = None
    o.decomp_cascade_sminp_flux_vr = None
    o.decomp_cascade_sminp_flux = None
    o.potential_immob_p_vr = None
    o.potential_immob_p = None
    o.actual_immob_p_vr = None
    o.actual_immob_p = None
    o.sminp_to_plant_vr = None
    o.sminp_to_plant = None
    o.net_mineralization_p_vr = None
    o.supplement_to_sminp_vr = None
    o.supplement_to_sminp = None
    o.gross_pmin_vr = None
    o.gross_pmin = None
    o.net_pmin_vr = None
    o.net_pmin = None
    o.biochem_pmin_ppools_vr = None
    o.biochem_pmin_vr = None
    o.biochem_pmin_to_ecosysp_vr = None
    o.biochem_pmin = None
    o.biochem_pmin_to_plant = None
    o.primp_to_labilep_vr = None
    o.primp_to_labilep = None
    o.labilep_to_secondp_vr = None
    o.labilep_to_secondp = None
    o.secondp_to_labilep_vr = None
    o.secondp_to_labilep = None
    o.secondp_to_occlp_vr = None
    o.secondp_to_occlp = None
    o.sminp_leached_vr = None
    o.sminp_leached = None
    o.sminp_runoff = None
    o.som_p_runoff = None
    o.somp_erode = None
    o.somp_deposit = None
    o.somp_yield = None
    o.labilep_erode = None
    o.labilep_deposit = None
    o.labilep_yield = None
    o.secondp_erode = None
    o.secondp_deposit = None
    o.secondp_yield = None
    o.occlp_erode = None
    o.occlp_deposit = None
    o.occlp_yield = None
    o.primp_erode = None
    o.primp_deposit = None
    o.primp_yield = None
    o.decomp_ppools_erode = None
    o.decomp_ppools_deposit = None
    o.decomp_ppools_yield = None
    o.decomp_ppools_yield_vr = None
    o.labilep_yield_vr = None
    o.secondp_yield_vr = None
    o.occlp_yield_vr = None
    o.primp_yield_vr = None
    o.dwt_slash_pflux = None
    o.dwt_conv_pflux = None
    o.dwt_prod10p_gain = None
    o.dwt_prod100p_gain = None
    o.dwt_crop_productp_gain = None
    o.dwt_frootp_to_litr_met_p = None
    o.dwt_frootp_to_litr_cel_p = None
    o.dwt_frootp_to_litr_lig_p = None
    o.dwt_livecrootp_to_cwdp = None
    o.dwt_deadcrootp_to_cwdp = None
    o.dwt_ploss = None
    o.prod1p_loss = None
    o.prod10p_loss = None
    o.prod100p_loss = None
    o.product_ploss = None
    o.pinputs = None
    o.poutputs = None
    o.som_p_leached = None
    o.decomp_ppools_leached = None
    o.decomp_ppools_transport_tendency = None
    o.decomp_ppools_sourcesink = None
    o.plant_pdemand = None
    o.plant_pdemand_vr = None
    o.externalp_to_decomp_ppools = None
    o.externalp_to_decomp_delta = None
    o.sminp_net_transport_vr = None
    o.sminp_net_transport_delta = None
    o.adsorb_to_labilep_vr = None
    o.desorb_to_solutionp_vr = None
    o.adsorb_to_labilep = None
    o.desorb_to_solutionp = None
    o.pmpf_decomp_cascade = None
    o.plant_p_uptake_flux = None
    o.col_plant_pdemand_vr = None
    o.soil_p_immob_flux = None
    o.soil_p_immob_flux_vr = None
    o.soil_p_grossmin_flux = None
    o.smin_p_to_plant = None
    o.plant_to_litter_pflux = None
    o.plant_to_cwd_pflux = None
    return o

def _make_vegetation_energy_state():
    """factory for type(vegetation_energy_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.t_veg = None
    o.t_ref2m = None
    o.t_ref2m_r = None
    o.t_ref2m_u = None
    o.t_a10 = None
    o.t_a10min = None
    o.t_a5min = None
    o.t_ref2m_min = None
    o.t_ref2m_min_r = None
    o.t_ref2m_min_u = None
    o.t_ref2m_max = None
    o.t_ref2m_max_r = None
    o.t_ref2m_max_u = None
    o.t_ref2m_min_inst = None
    o.t_ref2m_min_inst_r = None
    o.t_ref2m_min_inst_u = None
    o.t_ref2m_max_inst = None
    o.t_ref2m_max_inst_r = None
    o.t_ref2m_max_inst_u = None
    o.t_veg24 = None
    o.t_veg240 = None
    o.gdd0 = None
    o.gdd8 = None
    o.gdd10 = None
    o.gdd020 = None
    o.gdd820 = None
    o.gdd1020 = None
    o.thm = None
    o.emv = None
    return o

def _make_vegetation_water_state():
    """factory for type(vegetation_water_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.h2ocan = None
    o.q_ref2m = None
    o.rh_ref2m = None
    o.rh_ref2m_r = None
    o.rh_ref2m_u = None
    o.rh_af = None
    o.fwet = None
    o.fdry = None
    o.begwb = None
    o.endwb = None
    o.errh2o = None
    return o

def _make_vegetation_carbon_state():
    """factory for type(vegetation_carbon_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.species = 0
    o.leafc = None
    o.leafc_storage = None
    o.leafc_xfer = None
    o.frootc = None
    o.frootc_storage = None
    o.frootc_xfer = None
    o.livestemc = None
    o.livestemc_storage = None
    o.livestemc_xfer = None
    o.deadstemc = None
    o.deadstemc_storage = None
    o.deadstemc_xfer = None
    o.livecrootc = None
    o.livecrootc_storage = None
    o.livecrootc_xfer = None
    o.deadcrootc = None
    o.deadcrootc_storage = None
    o.deadcrootc_xfer = None
    o.gresp_storage = None
    o.gresp_xfer = None
    o.cpool = None
    o.xsmrpool = None
    o.grainc = None
    o.grainc_storage = None
    o.grainc_xfer = None
    o.ctrunc = None
    o.woodc = None
    o.leafcmax = None
    o.cropseedc_deficit = None
    o.dispvegc = None
    o.storvegc = None
    o.totvegc = None
    o.totpftc = None
    o.totvegc_abg = None
    o.begcb = None
    o.endcb = None
    o.errcb = None
    return o

def _make_vegetation_nitrogen_state():
    """factory for type(vegetation_nitrogen_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.leafn = None
    o.leafn_storage = None
    o.leafn_xfer = None
    o.frootn = None
    o.frootn_storage = None
    o.frootn_xfer = None
    o.livestemn = None
    o.livestemn_storage = None
    o.livestemn_xfer = None
    o.deadstemn = None
    o.deadstemn_storage = None
    o.deadstemn_xfer = None
    o.livecrootn = None
    o.livecrootn_storage = None
    o.livecrootn_xfer = None
    o.deadcrootn = None
    o.deadcrootn_storage = None
    o.deadcrootn_xfer = None
    o.retransn = None
    o.npool = None
    o.ntrunc = None
    o.plant_n_buffer = None
    o.grainn = None
    o.grainn_storage = None
    o.grainn_xfer = None
    o.cropseedn_deficit = None
    o.dispvegn = None
    o.storvegn = None
    o.totvegn = None
    o.totpftn = None
    o.begnb = None
    o.endnb = None
    o.errnb = None
    o.npimbalance = None
    o.pnup_pfrootc = None
    o.ppup_pfrootc = None
    o.ptlai_pleafc = None
    o.ppsnsun_ptlai = None
    o.ppsnsun_pleafn = None
    o.ppsnsun_pleafp = None
    o.plmrsun_ptlai = None
    o.plmrsun_pleafn = None
    o.plaisun_ptlai = None
    o.ppsnsha_ptlai = None
    o.ppsnsha_pleafn = None
    o.ppsnsha_pleafp = None
    o.plmrsha_ptlai = None
    o.plmrsha_pleafn = None
    o.plaisha_ptlai = None
    o.benefit_pgpp_pleafc = None
    o.benefit_pgpp_pleafn = None
    o.benefit_pgpp_pleafp = None
    o.cost_pgpp_pfrootc = None
    o.cost_plmr_pleafc = None
    o.cost_plmr_pleafn = None
    o.ppsn_ptlai_z = None
    o.ppsn_pleafn_z = None
    o.ppsn_pleafp_z = None
    o.ppsn_ptlai_z_vcmax = None
    o.ppsn_pleafn_z_vcmax = None
    o.ppsn_pleafp_z_vcmax = None
    o.ppsn_ptlai_z_jmax = None
    o.ppsn_pleafn_z_jmax = None
    o.ppsn_pleafp_z_jmax = None
    o.ppsn_ptlai_z_tpu = None
    o.ppsn_pleafn_z_tpu = None
    o.ppsn_pleafp_z_tpu = None
    o.plmr_ptlai_z = None
    o.plmr_pleafn_z = None
    return o

def _make_vegetation_phosphorus_state():
    """factory for type(vegetation_phosphorus_state) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.grainp = None
    o.grainp_storage = None
    o.grainp_xfer = None
    o.leafp = None
    o.leafp_storage = None
    o.leafp_xfer = None
    o.frootp = None
    o.frootp_storage = None
    o.frootp_xfer = None
    o.livestemp = None
    o.livestemp_storage = None
    o.livestemp_xfer = None
    o.deadstemp = None
    o.deadstemp_storage = None
    o.deadstemp_xfer = None
    o.livecrootp = None
    o.livecrootp_storage = None
    o.livecrootp_xfer = None
    o.deadcrootp = None
    o.deadcrootp_storage = None
    o.deadcrootp_xfer = None
    o.retransp = None
    o.ppool = None
    o.ptrunc = None
    o.plant_p_buffer = None
    o.cropseedp_deficit = None
    o.dispvegp = None
    o.storvegp = None
    o.totvegp = None
    o.totpftp = None
    o.begpb = None
    o.endpb = None
    o.errpb = None
    return o

def _make_vegetation_energy_flux():
    """factory for type(vegetation_energy_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.eflx_sh_grnd = None
    o.eflx_sh_veg = None
    o.eflx_sh_snow = None
    o.eflx_sh_soil = None
    o.eflx_sh_h2osfc = None
    o.eflx_sh_tot = None
    o.eflx_sh_tot_u = None
    o.eflx_sh_tot_r = None
    o.eflx_lh_tot = None
    o.eflx_lh_tot_u = None
    o.eflx_lh_tot_r = None
    o.eflx_lh_vegt = None
    o.eflx_lh_vege = None
    o.eflx_lh_grnd = None
    o.eflx_soil_grnd = None
    o.eflx_soil_grnd_u = None
    o.eflx_soil_grnd_r = None
    o.eflx_lwrad_net = None
    o.eflx_lwrad_net_r = None
    o.eflx_lwrad_net_u = None
    o.eflx_lwrad_out = None
    o.eflx_lwrad_out_r = None
    o.eflx_lwrad_out_u = None
    o.eflx_gnet = None
    o.eflx_grnd_lake = None
    o.eflx_anthro = None
    o.eflx_traffic = None
    o.eflx_wasteheat = None
    o.eflx_heat_from_ac = None
    o.dlrad = None
    o.ulrad = None
    o.taux = None
    o.tauy = None
    o.dgnetdt = None
    o.netrad = None
    o.cgrnd = None
    o.cgrndl = None
    o.cgrnds = None
    o.errsoi = None
    o.errseb = None
    o.errsol = None
    o.errlon = None
    return o

def _make_vegetation_water_flux():
    """factory for type(vegetation_water_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.qflx_prec_grnd = None
    o.qflx_rain_grnd = None
    o.qflx_snow_grnd = None
    o.qflx_sub_snow = None
    o.qflx_evap_soi = None
    o.qflx_evap_veg = None
    o.qflx_evap_can = None
    o.qflx_evap_tot = None
    o.qflx_evap_grnd = None
    o.qflx_snwcp_liq = None
    o.qflx_snwcp_ice = None
    o.qflx_tran_veg = None
    o.qflx_dew_snow = None
    o.qflx_dew_grnd = None
    o.qflx_prec_intr = None
    o.qflx_dirct_rain = None
    o.qflx_leafdrip = None
    o.qflx_ev_snow = None
    o.qflx_ev_soil = None
    o.qflx_ev_h2osfc = None
    o.qflx_rootsoi_frac = None
    o.irrig_rate = None
    o.qflx_irrig_patch = None
    o.qflx_real_irrig_patch = None
    o.qflx_grnd_irrig_patch = None
    o.qflx_surf_irrig_patch = None
    o.qflx_supply_patch = None
    o.qflx_over_supply_patch = None
    o.n_irrig_steps_left = None
    return o

def _make_vegetation_carbon_flux():
    """factory for type(vegetation_carbon_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafc_to_litter = None
    o.m_leafc_storage_to_litter = None
    o.m_leafc_xfer_to_litter = None
    o.m_frootc_to_litter = None
    o.m_frootc_storage_to_litter = None
    o.m_frootc_xfer_to_litter = None
    o.m_livestemc_to_litter = None
    o.m_livestemc_storage_to_litter = None
    o.m_livestemc_xfer_to_litter = None
    o.m_deadstemc_to_litter = None
    o.m_deadstemc_storage_to_litter = None
    o.m_deadstemc_xfer_to_litter = None
    o.m_livecrootc_to_litter = None
    o.m_livecrootc_storage_to_litter = None
    o.m_livecrootc_xfer_to_litter = None
    o.m_deadcrootc_to_litter = None
    o.m_deadcrootc_storage_to_litter = None
    o.m_deadcrootc_xfer_to_litter = None
    o.m_gresp_storage_to_litter = None
    o.m_gresp_xfer_to_litter = None
    o.m_cpool_to_litter = None
    o.hrv_leafc_to_litter = None
    o.hrv_leafc_storage_to_litter = None
    o.hrv_leafc_xfer_to_litter = None
    o.hrv_frootc_to_litter = None
    o.hrv_frootc_storage_to_litter = None
    o.hrv_frootc_xfer_to_litter = None
    o.hrv_livestemc_to_litter = None
    o.hrv_livestemc_storage_to_litter = None
    o.hrv_livestemc_xfer_to_litter = None
    o.hrv_deadstemc_to_prod10c = None
    o.hrv_deadstemc_to_prod100c = None
    o.hrv_deadstemc_storage_to_litter = None
    o.hrv_deadstemc_xfer_to_litter = None
    o.hrv_livecrootc_to_litter = None
    o.hrv_livecrootc_storage_to_litter = None
    o.hrv_livecrootc_xfer_to_litter = None
    o.hrv_deadcrootc_to_litter = None
    o.hrv_deadcrootc_storage_to_litter = None
    o.hrv_deadcrootc_xfer_to_litter = None
    o.hrv_gresp_storage_to_litter = None
    o.hrv_gresp_xfer_to_litter = None
    o.hrv_xsmrpool_to_atm = None
    o.hrv_cpool_to_litter = None
    o.hrv_leafc_to_prod1c = None
    o.hrv_livestemc_to_prod1c = None
    o.hrv_grainc_to_prod1c = None
    o.hrv_cropc_to_prod1c = None
    o.m_leafc_to_fire = None
    o.m_leafc_storage_to_fire = None
    o.m_leafc_xfer_to_fire = None
    o.m_livestemc_to_fire = None
    o.m_livestemc_storage_to_fire = None
    o.m_livestemc_xfer_to_fire = None
    o.m_deadstemc_to_fire = None
    o.m_deadstemc_storage_to_fire = None
    o.m_deadstemc_xfer_to_fire = None
    o.m_frootc_to_fire = None
    o.m_frootc_storage_to_fire = None
    o.m_frootc_xfer_to_fire = None
    o.m_livecrootc_to_fire = None
    o.m_livecrootc_storage_to_fire = None
    o.m_livecrootc_xfer_to_fire = None
    o.m_deadcrootc_to_fire = None
    o.m_deadcrootc_storage_to_fire = None
    o.m_deadcrootc_xfer_to_fire = None
    o.m_gresp_storage_to_fire = None
    o.m_gresp_xfer_to_fire = None
    o.m_cpool_to_fire = None
    o.m_leafc_to_litter_fire = None
    o.m_leafc_storage_to_litter_fire = None
    o.m_leafc_xfer_to_litter_fire = None
    o.m_livestemc_to_litter_fire = None
    o.m_livestemc_storage_to_litter_fire = None
    o.m_livestemc_xfer_to_litter_fire = None
    o.m_livestemc_to_deadstemc_fire = None
    o.m_deadstemc_to_litter_fire = None
    o.m_deadstemc_storage_to_litter_fire = None
    o.m_deadstemc_xfer_to_litter_fire = None
    o.m_frootc_to_litter_fire = None
    o.m_frootc_storage_to_litter_fire = None
    o.m_frootc_xfer_to_litter_fire = None
    o.m_livecrootc_to_litter_fire = None
    o.m_livecrootc_storage_to_litter_fire = None
    o.m_livecrootc_xfer_to_litter_fire = None
    o.m_livecrootc_to_deadcrootc_fire = None
    o.m_deadcrootc_to_litter_fire = None
    o.m_deadcrootc_storage_to_litter_fire = None
    o.m_deadcrootc_xfer_to_litter_fire = None
    o.m_gresp_storage_to_litter_fire = None
    o.m_gresp_xfer_to_litter_fire = None
    o.m_cpool_to_litter_fire = None
    o.grainc_xfer_to_grainc = None
    o.leafc_xfer_to_leafc = None
    o.frootc_xfer_to_frootc = None
    o.livestemc_xfer_to_livestemc = None
    o.deadstemc_xfer_to_deadstemc = None
    o.livecrootc_xfer_to_livecrootc = None
    o.deadcrootc_xfer_to_deadcrootc = None
    o.leafc_to_litter = None
    o.frootc_to_litter = None
    o.livestemc_to_litter = None
    o.grainc_to_food = None
    o.leaf_mr = None
    o.froot_mr = None
    o.livestem_mr = None
    o.livecroot_mr = None
    o.grain_mr = None
    o.leaf_curmr = None
    o.froot_curmr = None
    o.livestem_curmr = None
    o.livecroot_curmr = None
    o.grain_curmr = None
    o.leaf_xsmr = None
    o.froot_xsmr = None
    o.livestem_xsmr = None
    o.livecroot_xsmr = None
    o.grain_xsmr = None
    o.xr = None
    o.psnsun_to_cpool = None
    o.psnshade_to_cpool = None
    o.cpool_to_xsmrpool = None
    o.cpool_to_grainc = None
    o.cpool_to_grainc_storage = None
    o.cpool_to_leafc = None
    o.cpool_to_leafc_storage = None
    o.cpool_to_frootc = None
    o.cpool_to_frootc_storage = None
    o.cpool_to_livestemc = None
    o.cpool_to_livestemc_storage = None
    o.cpool_to_deadstemc = None
    o.cpool_to_deadstemc_storage = None
    o.cpool_to_livecrootc = None
    o.cpool_to_livecrootc_storage = None
    o.cpool_to_deadcrootc = None
    o.cpool_to_deadcrootc_storage = None
    o.cpool_to_gresp_storage = None
    o.xsmrpool_to_atm = None
    o.cpool_leaf_gr = None
    o.cpool_leaf_storage_gr = None
    o.transfer_leaf_gr = None
    o.cpool_froot_gr = None
    o.cpool_froot_storage_gr = None
    o.transfer_froot_gr = None
    o.cpool_livestem_gr = None
    o.cpool_livestem_storage_gr = None
    o.transfer_livestem_gr = None
    o.cpool_deadstem_gr = None
    o.cpool_deadstem_storage_gr = None
    o.transfer_deadstem_gr = None
    o.cpool_livecroot_gr = None
    o.cpool_livecroot_storage_gr = None
    o.transfer_livecroot_gr = None
    o.cpool_deadcroot_gr = None
    o.cpool_deadcroot_storage_gr = None
    o.transfer_deadcroot_gr = None
    o.cpool_grain_gr = None
    o.cpool_grain_storage_gr = None
    o.transfer_grain_gr = None
    o.grainc_storage_to_xfer = None
    o.leafc_storage_to_xfer = None
    o.frootc_storage_to_xfer = None
    o.livestemc_storage_to_xfer = None
    o.deadstemc_storage_to_xfer = None
    o.livecrootc_storage_to_xfer = None
    o.deadcrootc_storage_to_xfer = None
    o.gresp_storage_to_xfer = None
    o.livestemc_to_deadstemc = None
    o.livecrootc_to_deadcrootc = None
    o.gpp = None
    o.gpp_before_downreg = None
    o.mr = None
    o.current_gr = None
    o.transfer_gr = None
    o.storage_gr = None
    o.gr = None
    o.ar = None
    o.rr = None
    o.npp = None
    o.agnpp = None
    o.bgnpp = None
    o.litfall = None
    o.vegfire = None
    o.wood_harvestc = None
    o.cinputs = None
    o.coutputs = None
    o.plant_calloc = None
    o.excess_cflux = None
    o.prev_leafc_to_litter = None
    o.prev_frootc_to_litter = None
    o.availc = None
    o.xsmrpool_recover = None
    o.xsmrpool_c13ratio = None
    o.xsmrpool_turnover = None
    o.frootc_alloc = None
    o.frootc_loss = None
    o.leafc_alloc = None
    o.leafc_loss = None
    o.woodc_alloc = None
    o.woodc_loss = None
    o.fire_closs = None
    o.crop_seedc_to_leaf = None
    o.dwt_seedc_to_leaf = None
    o.dwt_seedc_to_deadstem = None
    o.dwt_conv_cflux = None
    o.dwt_prod10c_gain = None
    o.dwt_prod100c_gain = None
    o.dwt_crop_productc_gain = None
    o.tempsum_npp = None
    o.annsum_npp = None
    o.annavg_agnpp = None
    o.annavg_bgnpp = None
    o.tempavg_agnpp = None
    o.tempavg_bgnpp = None
    o.allocation_leaf = None
    o.allocation_stem = None
    o.allocation_froot = None
    o.agwdnpp = None
    return o

def _make_vegetation_nitrogen_flux():
    """factory for type(vegetation_nitrogen_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafn_to_litter = None
    o.m_frootn_to_litter = None
    o.m_leafn_storage_to_litter = None
    o.m_frootn_storage_to_litter = None
    o.m_livestemn_storage_to_litter = None
    o.m_deadstemn_storage_to_litter = None
    o.m_livecrootn_storage_to_litter = None
    o.m_deadcrootn_storage_to_litter = None
    o.m_leafn_xfer_to_litter = None
    o.m_frootn_xfer_to_litter = None
    o.m_livestemn_xfer_to_litter = None
    o.m_deadstemn_xfer_to_litter = None
    o.m_livecrootn_xfer_to_litter = None
    o.m_deadcrootn_xfer_to_litter = None
    o.m_livestemn_to_litter = None
    o.m_deadstemn_to_litter = None
    o.m_livecrootn_to_litter = None
    o.m_deadcrootn_to_litter = None
    o.m_retransn_to_litter = None
    o.m_npool_to_litter = None
    o.hrv_leafn_to_litter = None
    o.hrv_frootn_to_litter = None
    o.hrv_leafn_storage_to_litter = None
    o.hrv_frootn_storage_to_litter = None
    o.hrv_livestemn_storage_to_litter = None
    o.hrv_deadstemn_storage_to_litter = None
    o.hrv_livecrootn_storage_to_litter = None
    o.hrv_deadcrootn_storage_to_litter = None
    o.hrv_leafn_xfer_to_litter = None
    o.hrv_frootn_xfer_to_litter = None
    o.hrv_livestemn_xfer_to_litter = None
    o.hrv_deadstemn_xfer_to_litter = None
    o.hrv_livecrootn_xfer_to_litter = None
    o.hrv_deadcrootn_xfer_to_litter = None
    o.hrv_livestemn_to_litter = None
    o.hrv_deadstemn_to_prod10n = None
    o.hrv_deadstemn_to_prod100n = None
    o.hrv_livecrootn_to_litter = None
    o.hrv_deadcrootn_to_litter = None
    o.hrv_retransn_to_litter = None
    o.hrv_npool_to_litter = None
    o.hrv_leafn_to_prod1n = None
    o.hrv_livestemn_to_prod1n = None
    o.hrv_grainn_to_prod1n = None
    o.hrv_cropn_to_prod1n = None
    o.m_leafn_to_fire = None
    o.m_leafn_storage_to_fire = None
    o.m_leafn_xfer_to_fire = None
    o.m_livestemn_to_fire = None
    o.m_livestemn_storage_to_fire = None
    o.m_livestemn_xfer_to_fire = None
    o.m_deadstemn_to_fire = None
    o.m_deadstemn_storage_to_fire = None
    o.m_deadstemn_xfer_to_fire = None
    o.m_frootn_to_fire = None
    o.m_frootn_storage_to_fire = None
    o.m_frootn_xfer_to_fire = None
    o.m_livecrootn_to_fire = None
    o.m_livecrootn_storage_to_fire = None
    o.m_livecrootn_xfer_to_fire = None
    o.m_deadcrootn_to_fire = None
    o.m_deadcrootn_storage_to_fire = None
    o.m_deadcrootn_xfer_to_fire = None
    o.m_retransn_to_fire = None
    o.m_npool_to_fire = None
    o.m_leafn_to_litter_fire = None
    o.m_leafn_storage_to_litter_fire = None
    o.m_leafn_xfer_to_litter_fire = None
    o.m_livestemn_to_litter_fire = None
    o.m_livestemn_storage_to_litter_fire = None
    o.m_livestemn_xfer_to_litter_fire = None
    o.m_livestemn_to_deadstemn_fire = None
    o.m_deadstemn_to_litter_fire = None
    o.m_deadstemn_storage_to_litter_fire = None
    o.m_deadstemn_xfer_to_litter_fire = None
    o.m_frootn_to_litter_fire = None
    o.m_frootn_storage_to_litter_fire = None
    o.m_frootn_xfer_to_litter_fire = None
    o.m_livecrootn_to_litter_fire = None
    o.m_livecrootn_storage_to_litter_fire = None
    o.m_livecrootn_xfer_to_litter_fire = None
    o.m_livecrootn_to_deadcrootn_fire = None
    o.m_deadcrootn_to_litter_fire = None
    o.m_deadcrootn_storage_to_litter_fire = None
    o.m_deadcrootn_xfer_to_litter_fire = None
    o.m_retransn_to_litter_fire = None
    o.m_npool_to_litter_fire = None
    o.fire_nloss = None
    o.grainn_xfer_to_grainn = None
    o.leafn_xfer_to_leafn = None
    o.frootn_xfer_to_frootn = None
    o.livestemn_xfer_to_livestemn = None
    o.deadstemn_xfer_to_deadstemn = None
    o.livecrootn_xfer_to_livecrootn = None
    o.deadcrootn_xfer_to_deadcrootn = None
    o.livestemn_to_litter = None
    o.grainn_to_food = None
    o.leafn_to_litter = None
    o.leafn_to_retransn = None
    o.frootn_to_retransn = None
    o.frootn_to_litter = None
    o.retransn_to_npool = None
    o.sminn_to_npool = None
    o.smin_no3_to_plant_vr = None
    o.smin_nh4_to_plant_vr = None
    o.npool_to_grainn = None
    o.npool_to_grainn_storage = None
    o.npool_to_leafn = None
    o.npool_to_leafn_storage = None
    o.npool_to_frootn = None
    o.npool_to_frootn_storage = None
    o.npool_to_livestemn = None
    o.npool_to_livestemn_storage = None
    o.npool_to_deadstemn = None
    o.npool_to_deadstemn_storage = None
    o.npool_to_livecrootn = None
    o.npool_to_livecrootn_storage = None
    o.npool_to_deadcrootn = None
    o.npool_to_deadcrootn_storage = None
    o.grainn_storage_to_xfer = None
    o.leafn_storage_to_xfer = None
    o.frootn_storage_to_xfer = None
    o.livestemn_storage_to_xfer = None
    o.deadstemn_storage_to_xfer = None
    o.livecrootn_storage_to_xfer = None
    o.deadcrootn_storage_to_xfer = None
    o.synthfert = None
    o.manure = None
    o.nfertilization = None
    o.fert_counter = None
    o.soyfixn = None
    o.livestemn_to_deadstemn = None
    o.livestemn_to_retransn = None
    o.livecrootn_to_deadcrootn = None
    o.livecrootn_to_retransn = None
    o.ndeploy = None
    o.wood_harvestn = None
    o.nfix_to_plantn = None
    o.crop_seedn_to_leaf = None
    o.dwt_seedn_to_leaf = None
    o.dwt_seedn_to_deadstem = None
    o.dwt_conv_nflux = None
    o.dwt_prod10n_gain = None
    o.dwt_prod100n_gain = None
    o.dwt_crop_productn_gain = None
    o.dwt_seedn_to_npool = None
    o.plant_ndemand = None
    o.avail_retransn = None
    o.plant_nalloc = None
    o.smin_no3_to_plant = None
    o.smin_nh4_to_plant = None
    o.sminn_to_plant = None
    o.plant_nh4demand_vr = None
    o.plant_no3demand_vr = None
    o.plant_ndemand_vr = None
    o.prev_leafn_to_litter = None
    o.prev_frootn_to_litter = None
    o.supplement_to_plantn = None
    o.gap_nloss_litter = None
    o.fire_nloss_litter = None
    o.hrv_nloss_litter = None
    o.sen_nloss_litter = None
    return o

def _make_vegetation_phosphorus_flux():
    """factory for type(vegetation_phosphorus_flux) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.m_leafp_to_litter = None
    o.m_frootp_to_litter = None
    o.m_leafp_storage_to_litter = None
    o.m_frootp_storage_to_litter = None
    o.m_livestemp_storage_to_litter = None
    o.m_deadstemp_storage_to_litter = None
    o.m_livecrootp_storage_to_litter = None
    o.m_deadcrootp_storage_to_litter = None
    o.m_leafp_xfer_to_litter = None
    o.m_frootp_xfer_to_litter = None
    o.m_livestemp_xfer_to_litter = None
    o.m_deadstemp_xfer_to_litter = None
    o.m_livecrootp_xfer_to_litter = None
    o.m_deadcrootp_xfer_to_litter = None
    o.m_livestemp_to_litter = None
    o.m_deadstemp_to_litter = None
    o.m_livecrootp_to_litter = None
    o.m_deadcrootp_to_litter = None
    o.m_retransp_to_litter = None
    o.m_ppool_to_litter = None
    o.hrv_leafp_to_litter = None
    o.hrv_frootp_to_litter = None
    o.hrv_leafp_storage_to_litter = None
    o.hrv_frootp_storage_to_litter = None
    o.hrv_livestemp_storage_to_litter = None
    o.hrv_deadstemp_storage_to_litter = None
    o.hrv_livecrootp_storage_to_litter = None
    o.hrv_deadcrootp_storage_to_litter = None
    o.hrv_leafp_xfer_to_litter = None
    o.hrv_frootp_xfer_to_litter = None
    o.hrv_livestemp_xfer_to_litter = None
    o.hrv_deadstemp_xfer_to_litter = None
    o.hrv_livecrootp_xfer_to_litter = None
    o.hrv_deadcrootp_xfer_to_litter = None
    o.hrv_livestemp_to_litter = None
    o.hrv_deadstemp_to_prod10p = None
    o.hrv_deadstemp_to_prod100p = None
    o.hrv_livecrootp_to_litter = None
    o.hrv_deadcrootp_to_litter = None
    o.hrv_retransp_to_litter = None
    o.hrv_ppool_to_litter = None
    o.hrv_leafp_to_prod1p = None
    o.hrv_livestemp_to_prod1p = None
    o.hrv_grainp_to_prod1p = None
    o.hrv_cropp_to_prod1p = None
    o.m_leafp_to_fire = None
    o.m_leafp_storage_to_fire = None
    o.m_leafp_xfer_to_fire = None
    o.m_livestemp_to_fire = None
    o.m_livestemp_storage_to_fire = None
    o.m_livestemp_xfer_to_fire = None
    o.m_deadstemp_to_fire = None
    o.m_deadstemp_storage_to_fire = None
    o.m_deadstemp_xfer_to_fire = None
    o.m_frootp_to_fire = None
    o.m_frootp_storage_to_fire = None
    o.m_frootp_xfer_to_fire = None
    o.m_livecrootp_to_fire = None
    o.m_livecrootp_storage_to_fire = None
    o.m_livecrootp_xfer_to_fire = None
    o.m_deadcrootp_to_fire = None
    o.m_deadcrootp_storage_to_fire = None
    o.m_deadcrootp_xfer_to_fire = None
    o.m_retransp_to_fire = None
    o.m_ppool_to_fire = None
    o.m_leafp_to_litter_fire = None
    o.m_leafp_storage_to_litter_fire = None
    o.m_leafp_xfer_to_litter_fire = None
    o.m_livestemp_to_litter_fire = None
    o.m_livestemp_storage_to_litter_fire = None
    o.m_livestemp_xfer_to_litter_fire = None
    o.m_livestemp_to_deadstemp_fire = None
    o.m_deadstemp_to_litter_fire = None
    o.m_deadstemp_storage_to_litter_fire = None
    o.m_deadstemp_xfer_to_litter_fire = None
    o.m_frootp_to_litter_fire = None
    o.m_frootp_storage_to_litter_fire = None
    o.m_frootp_xfer_to_litter_fire = None
    o.m_livecrootp_to_litter_fire = None
    o.m_livecrootp_storage_to_litter_fire = None
    o.m_livecrootp_xfer_to_litter_fire = None
    o.m_livecrootp_to_deadcrootp_fire = None
    o.m_deadcrootp_to_litter_fire = None
    o.m_deadcrootp_storage_to_litter_fire = None
    o.m_deadcrootp_xfer_to_litter_fire = None
    o.m_retransp_to_litter_fire = None
    o.m_ppool_to_litter_fire = None
    o.fire_ploss = None
    o.grainp_xfer_to_grainp = None
    o.leafp_xfer_to_leafp = None
    o.frootp_xfer_to_frootp = None
    o.livestemp_xfer_to_livestemp = None
    o.deadstemp_xfer_to_deadstemp = None
    o.livecrootp_xfer_to_livecrootp = None
    o.deadcrootp_xfer_to_deadcrootp = None
    o.livestemp_to_litter = None
    o.grainp_to_food = None
    o.leafp_to_litter = None
    o.leafp_to_retransp = None
    o.frootp_to_retransp = None
    o.frootp_to_litter = None
    o.retransp_to_ppool = None
    o.sminp_to_ppool = None
    o.ppool_to_grainp = None
    o.ppool_to_grainp_storage = None
    o.ppool_to_leafp = None
    o.ppool_to_leafp_storage = None
    o.ppool_to_frootp = None
    o.ppool_to_frootp_storage = None
    o.ppool_to_livestemp = None
    o.ppool_to_livestemp_storage = None
    o.ppool_to_deadstemp = None
    o.ppool_to_deadstemp_storage = None
    o.ppool_to_livecrootp = None
    o.ppool_to_livecrootp_storage = None
    o.ppool_to_deadcrootp = None
    o.ppool_to_deadcrootp_storage = None
    o.grainp_storage_to_xfer = None
    o.leafp_storage_to_xfer = None
    o.frootp_storage_to_xfer = None
    o.livestemp_storage_to_xfer = None
    o.deadstemp_storage_to_xfer = None
    o.livecrootp_storage_to_xfer = None
    o.deadcrootp_storage_to_xfer = None
    o.fert_p = None
    o.fert_p_counter = None
    o.livestemp_to_deadstemp = None
    o.livestemp_to_retransp = None
    o.livecrootp_to_deadcrootp = None
    o.livecrootp_to_retransp = None
    o.pdeploy = None
    o.wood_harvestp = None
    o.biochem_pmin_to_plant = None
    o.crop_seedp_to_leaf = None
    o.dwt_seedp_to_leaf = None
    o.dwt_seedp_to_deadstem = None
    o.dwt_conv_pflux = None
    o.dwt_prod10p_gain = None
    o.dwt_prod100p_gain = None
    o.dwt_crop_productp_gain = None
    o.dwt_seedp_to_ppool = None
    o.plant_pdemand = None
    o.avail_retransp = None
    o.plant_palloc = None
    o.sminp_to_plant = None
    o.sminp_to_plant_trans = None
    o.plant_pdemand_vr = None
    o.prev_leafp_to_litter = None
    o.prev_frootp_to_litter = None
    o.supplement_to_plantp = None
    o.gap_ploss_litter = None
    o.fire_ploss_litter = None
    o.hrv_ploss_litter = None
    o.sen_ploss_litter = None
    return o

def _make_landunit_physical_properties():
    """factory for type(landunit_physical_properties) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.gridcell = None
    o.wtgcell = None
    o.topounit = None
    o.wttopounit = None
    o.coli = None
    o.colf = None
    o.ncolumns = None
    o.pfti = None
    o.pftf = None
    o.npfts = None
    o.itype = None
    o.ifspecial = None
    o.lakpoi = None
    o.urbpoi = None
    o.glcmecpoi = None
    o.active = None
    o.ispolygon = None
    o.polygontype = None
    o.canyon_hwr = None
    o.wtroad_perv = None
    o.wtlunit_roof = None
    o.ht_roof = None
    o.z_0_town = None
    o.z_d_town = None
    return o

def _make_soil_water_retention_curve_type():
    """factory for type(soil_water_retention_curve_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    return o

def _make_fates_fire_base_type():
    """factory for type(fates_fire_base_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    return o

def _make_f2hmap_type():
    """factory for type(f2hmap_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fcolumn = None
    o.hsites = None
    return o

def _make_hlm_fates_interface_type():
    """factory for type(hlm_fates_interface_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.fates = None
    o.f2hmap = None
    o.fates_restart = None
    o.fates_fire_data_method = None
    o.fates_seed = None
    return o

debug = False  # module state (bool), Fortran save-init

def elmfatesglobals1():
    """L324-L427 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    pass_use_biogeog = 0
    pass_use_nocomp = 0
    pass_use_sp = 0
    pass_use_luh2 = 0
    pass_masterproc = 0
    pass_parteh_mode = 0
    verbose_output = False
    # B001 <- L341-L405 AGENT_QUEUE: call to external subroutine 'fatesinterfaceinit'
    raise NotImplementedError("call to external subroutine 'fatesinterfaceinit'")  # B001
    # B002 <- L421-L421 AGENT_QUEUE: call to external subroutine 'setfatesglobalelements1'
    raise NotImplementedError("call to external subroutine 'setfatesglobalelements1'")  # B002
    # B003 <- L423-L423
    _elm_varpar.natpft_size = _fatesinterfacetypesmod.fates_maxpatchespersite
    # B004 <- L424-L424
    _elm_varpar.max_patch_per_col = _f_max(_elm_varpar.natpft_size, _elm_varpar.numcft, _elm_varpar.maxpatch_urb)
    # B005 <- L426-L426
    return 

def elmfatesglobals2():
    """L431-L756 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    no_fire = 0
    scalar_lightning = 1
    external_lightning = 2
    successful_ignitions = 3
    anthro_ignitions = 4
    do_elm_fates_harvest = False
    pass_vertsoilc = 0
    pass_ed_st3 = 0
    pass_logging = 0
    pass_ch4 = 0
    pass_ed_prescribed_phys = 0
    pass_planthydro = 0
    pass_inventory_init = 0
    pass_is_restart = 0
    pass_cohort_age_tracking = 0
    pass_num_lu_harvest_cats = 0
    pass_lu_harvest = 0
    pass_tree_damage = 0
    pass_use_potentialveg = 0
    pass_num_luh_states = 0
    pass_num_luh_transitions = 0
    pass_lupftdat = 0
    pass_daylength_factor_switch = 0
    pass_photosynth_acclimation_switch = 0
    pass_stomatal_model = 0
    pass_stomatal_assimilation = 0
    pass_leafresp_model = 0
    pass_cstarvation_model = 0
    pass_regeneration_model = 0
    pass_hydro_solver = 0
    pass_radiation_model = 0
    pass_electron_transport_model = 0
    pass_managed_fire = 0
    # B001 <- L493-L740 AGENT_QUEUE: call to external subroutine 'set_fates_ctrlparms'
    raise NotImplementedError("call to external subroutine 'set_fates_ctrlparms'")  # B001
    # B002 <- L753-L753 AGENT_QUEUE: call to external subroutine 'setfatesglobalelements2'
    raise NotImplementedError("call to external subroutine 'setfatesglobalelements2'")  # B002
    # B003 <- L755-L755
    return 

def crossrefhistoryfields():
    """L760-L836 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    t = 0
    f = 0
    nh = 0
    is_fates_field = False
    found = False
    fincl_name = ''
    fincl = np.zeros((_histfilemod.max_flds, _histfilemod.max_tapes,), dtype=object)
    # B001 <- L788-L788
    fincl[:, 0] = _histfilemod.hist_fincl1(slice(None, None))
    # B002 <- L789-L789
    fincl[:, 1] = _histfilemod.hist_fincl2(slice(None, None))
    # B003 <- L790-L790
    fincl[:, 2] = _histfilemod.hist_fincl3(slice(None, None))
    # B004 <- L791-L791
    fincl[:, I_4 - 1] = _histfilemod.hist_fincl4(slice(None, None))
    # B005 <- L792-L792
    fincl[:, I_5 - 1] = _histfilemod.hist_fincl5(slice(None, None))
    # B006 <- L793-L793
    fincl[:, I_6 - 1] = _histfilemod.hist_fincl6(slice(None, None))
    # B007 <- L795-L835 AGENT_QUEUE: no expression rule for Function_Reference: fates_hist % num_history_vars()
    raise NotImplementedError('no expression rule for Function_Reference: fates_hist % num_history_vars()')  # B007
    return

def elmfatestimesteps():
    """L840-L847 subroutine (machine-translated)."""
    # B001 <- L842-L842
    _fatesinterfacetypesmod.hlm_stepsize = np.float64(_elm_time_manager.get_step_size())
    # B002 <- L844-L844 AGENT_QUEUE: call to external subroutine 'inittimeaveragingglobals'
    raise NotImplementedError("call to external subroutine 'inittimeaveragingglobals'")  # B002
    # B003 <- L846-L846
    return 

def init(this, bounds_proc, flandusepftdat):
    """L851-L1116 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nclumps = 0
    nc = 0
    s = 0
    t = 0
    c = 0
    l = 0
    g = 0
    m = 0
    ft = 0
    pi = 0
    pf = 0
    collist = None
    bounds_clump = _new_derived()
    nmaxcol = 0
    ndecomp = 0
    numg = 0
    landuse_pft_map = None
    landuse_bareground = None
    # B001 <- L908-L908 AGENT_QUEUE: type-bound call param_derived%init with arguments
    raise NotImplementedError('type-bound call param_derived%init with arguments')  # B001
    # B002 <- L911-L919 AGENT_QUEUE: type-bound call this % fates_seed%init with arguments
    raise NotImplementedError('type-bound call this % fates_seed%init with arguments')  # B002
    # B003 <- L921-L921
    nclumps = _decompmod.get_proc_clumps()
    # B004 <- L922-L922
    this.fates = np.zeros((nclumps,), dtype=np.float64)
    # B005 <- L923-L923
    this.f2hmap = np.zeros((nclumps,), dtype=np.float64)
    # B006 <- L925-L927
    if debug:
        pass  # write(iulog,...) log — no dataflow
    # B007 <- L930-L932
    if (_elm_varctl.use_fates_fixed_biogeog and _elm_varctl.use_fates_luh):
        _out = getlandusepftdata(bounds_proc, flandusepftdat, landuse_pft_map, landuse_bareground)
        _f_copy_out(landuse_pft_map, _out[0])
        _f_copy_out(landuse_bareground, _out[1])
    # B008 <- L934-L934
    nclumps = _decompmod.get_proc_clumps()
    # B009 <- L937-L1102 AGENT_QUEUE: call to external subroutine 'allocate_bcpconst'
    raise NotImplementedError("call to external subroutine 'allocate_bcpconst'")  # B009
    # B010 <- L1105-L1105 AGENT_QUEUE: type-bound call this%init_history_io with arguments
    raise NotImplementedError('type-bound call this%init_history_io with arguments')  # B010
    # B011 <- L1108-L1108
    this.fates_fire_data_method = _fate.create_fates_fire_data_method(this.fates_fire_data_method)
    # B012 <- L1111-L1114
    if (_elm_varctl.use_fates_fixed_biogeog and _elm_varctl.use_fates_luh):
        landuse_pft_map = None
        landuse_bareground = None
    return this

def check_hlm_active(this, nc, bounds_clump):
    """L1120-L1152 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    # B001 <- L1135-L1150
    for c in range(bounds_clump.begc, bounds_clump.endc + 1):
        if ((this.f2hmap[nc - 1].hsites[c - 1] > 0) and (not _columntype.col_pp.active[c - 1])):
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
        elif ((this.f2hmap[nc - 1].hsites[c - 1] == 0) and _columntype.col_pp.active[c - 1]):
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    return this

def dynamics_driv(this, bounds_clump, top_as_inst, top_af_inst, atm2lnd_inst, soilstate_inst, canopystate_inst, frictionvel_inst, soil_water_retention_curve):
    """L1156-L1431 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    i = 0
    c = 0
    j = 0
    t = 0
    ifp = 0
    ft = 0
    p = 0
    g = 0
    nc = 0
    nlevsoil = 0
    ier = 0
    s_node = 0.0
    smp_node = 0.0
    nitr_suppl = False
    phos_suppl = False
    lnfm24 = None
    gdp_lf_col = None
    do_landuse_update = False
    # B001 <- L1200-L1202
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
    # B002 <- L1205-L1205
    nc = _f_int(bounds_clump.clump_index)
    # B003 <- L1217-L1217
    getandsettime()
    # B004 <- L1219-L1226 AGENT_QUEUE: no expression rule for Function_Reference: this % fates_fire_data_method % GetLight24()
    raise NotImplementedError('no expression rule for Function_Reference: this % fates_fire_data_method % GetLight24()')  # B004
    # B005 <- L1228-L1235 AGENT_QUEUE: no expression rule for Function_Reference: this % fates_fire_data_method % GetGDP()
    raise NotImplementedError('no expression rule for Function_Reference: this % fates_fire_data_method % GetGDP()')  # B005
    # B006 <- L1237-L1352 AGENT_QUEUE: call to external subroutine 'get_active_suction_layers'
    raise NotImplementedError("call to external subroutine 'get_active_suction_layers'")  # B006
    # B007 <- L1359-L1373
    if _elm_varctl.carbon_only:
        nitr_suppl = True
        phos_suppl = True
    else:
        if _elm_varctl.carbonnitrogen_only:
            phos_suppl = True
        else:
            phos_suppl = False
        if _elm_varctl.carbonphosphorus_only:
            nitr_suppl = True
        else:
            nitr_suppl = False
    # B008 <- L1375-L1375 AGENT_QUEUE: call to external subroutine 'unpacknutrientaquisitionbcs'
    raise NotImplementedError("call to external subroutine 'unpacknutrientaquisitionbcs'")  # B008
    # B009 <- L1379-L1381 AGENT_QUEUE: type-bound call this%wrapupdatefatesseedinout with arguments
    raise NotImplementedError('type-bound call this%wrapupdatefatesseedinout with arguments')  # B009
    # B010 <- L1387-L1387 AGENT_QUEUE: type-bound call fates_hist%flush_hvars with arguments
    raise NotImplementedError('type-bound call fates_hist%flush_hvars with arguments')  # B010
    # B011 <- L1388-L1388 AGENT_QUEUE: type-bound call fates_hist%flush_hvars with arguments
    raise NotImplementedError('type-bound call fates_hist%flush_hvars with arguments')  # B011
    # B012 <- L1395-L1405 AGENT_QUEUE: call to external subroutine 'ed_ecosystem_dynamics'
    raise NotImplementedError("call to external subroutine 'ed_ecosystem_dynamics'")  # B012
    # B013 <- L1411-L1414 AGENT_QUEUE: type-bound call this%wrap_update_hlmfates_dyn with arguments
    raise NotImplementedError('type-bound call this%wrap_update_hlmfates_dyn with arguments')  # B013
    # B014 <- L1420-L1423 AGENT_QUEUE: type-bound call fates_hist%update_history_dyn with arguments
    raise NotImplementedError('type-bound call fates_hist%update_history_dyn with arguments')  # B014
    # B015 <- L1425-L1427
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
    # B016 <- L1430-L1430
    return this, canopystate_inst, frictionvel_inst

def updatelitterfluxes(this, bounds_clump):
    """L1450-L1536 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    nc = 0
    nld_si = 0
    dtime = 0.0
    # B001 <- L1463-L1463
    dtime = np.float64(_elm_time_manager.get_step_size())
    # B002 <- L1464-L1464
    nc = _f_int(bounds_clump.clump_index)
    # B003 <- L1466-L1534 AGENT_QUEUE: call to external subroutine 'fluxintolitterpools'
    raise NotImplementedError("call to external subroutine 'fluxintolitterpools'")  # B003
    return this

def wrap_update_hlmfates_dyn(this, nc, bounds_clump, canopystate_inst, frictionvel_inst, is_initing_from_restart):
    """L1540-L1748 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    dispersal_flag = False
    npatch = 0
    ifp = 0
    p = 0
    s = 0
    c = 0
    g = 0
    areacheck = 0.0
    # B001 <- L1572-L1747 AGENT_QUEUE: call to external subroutine 'updatefatesavgsnowdepth'
    raise NotImplementedError("call to external subroutine 'updatefatesavgsnowdepth'")  # B001
    return this, canopystate_inst, frictionvel_inst

def restart(this, bounds_proc, ncid, flag, canopystate_inst, frictionvel_inst, soilstate_inst):
    """L1752-L2113 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    bounds_clump = _new_derived()
    nc = 0
    nclumps = 0
    fates_bounds = _new_derived()
    fates_clump = _new_derived()
    c = 0
    s = 0
    g = 0
    p = 0
    ft = 0
    dk_index = 0
    ioname = ''
    nvar = 0
    nlevsoil = 0
    ivar = 0
    readvar = False
    initialized = False  # declared initializer
    # B001 <- L1810-L1810
    nclumps = _decompmod.get_proc_clumps()
    # B002 <- L1832-L1883 AGENT_QUEUE: type-bound call this % fates_restart%init with arguments
    raise NotImplementedError('type-bound call this % fates_restart%init with arguments')  # B002
    # B003 <- L1890-L1900 AGENT_QUEUE: type-bound call this % fates_restart%set_restart_vectors with arguments
    raise NotImplementedError('type-bound call this % fates_restart%set_restart_vectors with arguments')  # B003
    # B004 <- L1909-L1909 AGENT_QUEUE: no expression rule for Function_Reference: this % fates_restart % num_restart_vars()
    raise NotImplementedError('no expression rule for Function_Reference: this % fates_restart % num_restart_vars()')  # B004
    # B005 <- L1910-L1955
    for ivar in range(1, nvar + 1):
        vname = this.fates_restart.rvars[ivar - 1].vname
        vunits = this.fates_restart.rvars[ivar - 1].units
        vlong = this.fates_restart.rvars[ivar - 1].long
        dk_index = _f_int(this.fates_restart.rvars[ivar - 1].dim_kinds_index)
        ioname = _f_trim(this.fates_restart.dim_kinds[dk_index - 1].name)
        if (_f_trim(ioname) == _fatesiovariablekindmod.cohort_r8):
            pass  # restartvar (infra stub)
        elif (_f_trim(ioname) == _fatesiovariablekindmod.site_r8):
            pass  # restartvar (infra stub)
        elif (_f_trim(ioname) == _fatesiovariablekindmod.cohort_int):
            pass  # restartvar (infra stub)
        elif (_f_trim(ioname) == _fatesiovariablekindmod.site_int):
            pass  # restartvar (infra stub)
        else:
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B006 <- L1963-L2110 AGENT_QUEUE: type-bound call this % fates_restart%create_patchcohort_structure with arguments
    raise NotImplementedError('type-bound call this % fates_restart%create_patchcohort_structure with arguments')  # B006
    # B007 <- L2112-L2112
    return this, ncid, canopystate_inst, frictionvel_inst, soilstate_inst

def init_coldstart(this, canopystate_inst, soilstate_inst, frictionvel_inst):
    """L2117-L2293 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nclumps = 0
    nc = 0
    bounds_clump = _new_derived()
    vol_ice = 0.0
    eff_porosity = 0.0
    nlevsoil = 0
    j = 0
    i = 0
    s = 0
    c = 0
    g = 0
    p = 0
    ft = 0
    do_landuse_update = False
    # B001 <- L2141-L2141
    getandsettime()
    # B002 <- L2143-L2143
    nclumps = _decompmod.get_proc_clumps()
    # B003 <- L2146-L2290 AGENT_QUEUE: call to external subroutine 'init_site_vars'
    raise NotImplementedError("call to external subroutine 'init_site_vars'")  # B003
    return this, canopystate_inst, soilstate_inst, frictionvel_inst

def wrap_sunfrac(this, bounds_clump, top_af_inst, canopystate_inst):
    """L2297-L2382 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    g = 0
    t = 0
    c = 0
    s = 0
    ifp = 0
    nc = 0
    cpatch = _new_derived()
    # B001 <- L2332-L2380 AGENT_QUEUE: call to external subroutine 'fatessunshadefracs'
    raise NotImplementedError("call to external subroutine 'fatessunshadefracs'")  # B001
    return this, canopystate_inst

def prep_canopyfluxes(this, bounds_clump):
    """L2386-L2416 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    s = 0
    nc = 0
    # B001 <- L2404-L2404
    nc = _f_int(bounds_clump.clump_index)
    # B002 <- L2405-L2415
    for s in range(1, this.fates[nc - 1].nsites + 1):
        this.fates[nc - 1].bc_in[s - 1].filter_photo_pa[:] = 1
        if _elm_varctl.use_fates_planthydro:
            this.fates[nc - 1].bc_in[s - 1].qflx_transp_pa[:] = 0.0
    return this

def wrap_btran(this, bounds_clump, fn, filterc, soilstate_inst, energyflux_inst, soil_water_retention_curve):
    """L2420-L2596 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    smp_node = 0.0
    s_node = 0.0
    s = 0
    c = 0
    j = 0
    ifp = 0
    p = 0
    nlevsoil = 0
    nc = 0
    # B001 <- L2457-L2594 AGENT_QUEUE: call to external subroutine 'get_active_suction_layers'
    raise NotImplementedError("call to external subroutine 'get_active_suction_layers'")  # B001
    return this, soilstate_inst, energyflux_inst

def wrap_photosynthesis(this, bounds_clump, fn, filterp, esat_tv, eair, oair, cair, rb, dayl_factor, atm2lnd_inst, canopystate_inst, photosyns_inst):
    """L2600-L2723 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nlevsoil = 0
    s = 0
    t = 0
    c = 0
    p = 0
    ifp = 0
    j = 0
    icp = 0
    nc = 0
    dtime = 0.0
    # B001 <- L2631-L2631
    pass  # t_startf (infra stub)
    # B002 <- L2632-L2720 AGENT_QUEUE: call to external subroutine 'fatesplantrespphotosynthdrive'
    raise NotImplementedError("call to external subroutine 'fatesplantrespphotosynthdrive'")  # B002
    # B003 <- L2721-L2721
    pass  # t_stopf (infra stub)
    return this, canopystate_inst, photosyns_inst

def wrap_accumulatefluxes(this, bounds_clump, fn, filterp):
    """L2727-L2763 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    p = 0
    ifp = 0
    icp = 0
    dtime = 0.0
    nc = 0
    # B001 <- L2740-L2740
    nc = _f_int(bounds_clump.clump_index)
    # B002 <- L2742-L2752
    for icp in range(1, fn + 1):
        p = filterp[icp - 1]
        c = _veg.veg_pp.column[p - 1]
        s = _f_int(this.f2hmap[nc - 1].hsites[c - 1])
        ifp = (p - _columntype.col_pp.pfti[c - 1])
        if (this.fates[nc - 1].bc_in[s - 1].filter_photo_pa[ifp - 1] != I_3):
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B003 <- L2755-L2755
    dtime = np.float64(_elm_time_manager.get_step_size())
    # B004 <- L2757-L2761 AGENT_QUEUE: call to external subroutine 'accumulatefluxes_ed'
    raise NotImplementedError("call to external subroutine 'accumulatefluxes_ed'")  # B004
    # B005 <- L2762-L2762
    return this

def wrap_woodproducts(this, bounds_clump, fc, filterc):
    """L2767-L2799 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    icc = 0
    nc = 0
    # B001 <- L2781-L2797
    hrv_deadstemc_to_prod10c = _col.col_cf.hrv_deadstemc_to_prod10c
    hrv_deadstemc_to_prod100c = _col.col_cf.hrv_deadstemc_to_prod100c
    nc = _f_int(bounds_clump.clump_index)
    for icc in range(1, fc + 1):
        c = filterc[icc - 1]
        s = _f_int(this.f2hmap[nc - 1].hsites[c - 1])
        hrv_deadstemc_to_prod10c[c - 1] = this.fates[nc - 1].bc_out[s - 1].hrv_deadstemc_to_prod10c
        hrv_deadstemc_to_prod100c[c - 1] = this.fates[nc - 1].bc_out[s - 1].hrv_deadstemc_to_prod100c
    # B002 <- L2798-L2798
    return this

def wrap_fatesatmosphericcarbonfluxes(this, bounds_clump, fc, filterc):
    """L2803-L2848 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    icc = 0
    nc = 0
    # B001 <- L2820-L2846
    nep = _col.col_cf.nep
    nee = _col.col_cf.nee
    nbp = _col.col_cf.nbp
    product_closs = _col.col_cf.product_closs
    hr = _col.col_cf.hr
    nc = _f_int(bounds_clump.clump_index)
    for icc in range(1, fc + 1):
        c = filterc[icc - 1]
        s = _f_int(this.f2hmap[nc - 1].hsites[c - 1])
        nep[c - 1] = (((this.fates[nc - 1].bc_out[s - 1].gpp_site * _fatesconstantsmod.g_per_kg) - (this.fates[nc - 1].bc_out[s - 1].ar_site * _fatesconstantsmod.g_per_kg)) - hr[c - 1])
        nbp[c - 1] = (((nep[c - 1] - (this.fates[nc - 1].bc_out[s - 1].grazing_closs_to_atm_si * _fatesconstantsmod.g_per_kg)) - (this.fates[nc - 1].bc_out[s - 1].fire_closs_to_atm_si * _fatesconstantsmod.g_per_kg)) - product_closs[c - 1])
        nee[c - 1] = (-nbp[c - 1])
    # B002 <- L2847-L2847
    return this

def wrap_fatescarbonstocks(this, bounds_clump, fc, filterc):
    """L2852-L2890 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    icc = 0
    nc = 0
    # B001 <- L2869-L2888
    totecosysc = _col.col_cs.totecosysc
    totlitc = _col.col_cs.totlitc
    totsomc = _col.col_cs.totsomc
    totprodc = _col.col_cs.totprodc
    nc = _f_int(bounds_clump.clump_index)
    for icc in range(1, fc + 1):
        c = filterc[icc - 1]
        s = _f_int(this.f2hmap[nc - 1].hsites[c - 1])
        totecosysc[c - 1] = (((((totsomc[c - 1] + totlitc[c - 1]) + totprodc[c - 1]) + this.fates[nc - 1].bc_out[s - 1].veg_c_si) + this.fates[nc - 1].bc_out[s - 1].litter_cwd_c_si) + this.fates[nc - 1].bc_out[s - 1].seed_c_si)
    # B002 <- L2889-L2889
    return this

def wrap_canopy_radiation(this, bounds_clump, surfalb_inst, nextsw_cday, declinp1):
    """L2894-L2977 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    p = 0
    ifp = 0
    icp = 0
    nc = 0
    g = 0
    # B001 <- L2907-L2975 AGENT_QUEUE: call to external subroutine 'fatesnormalizedcanopyradiation'
    raise NotImplementedError("call to external subroutine 'fatesnormalizedcanopyradiation'")  # B001
    return this, surfalb_inst

def wrapglobalseeddispersal(this, is_restart_flag=None):
    """L2981-L3067 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    numg = 0
    ier = 0
    g = 0
    set_restart_flag = False
    neighbor = _new_derived()
    # B001 <- L3017-L3064 AGENT_QUEUE: call to external subroutine 'mpi_allgatherv'
    raise NotImplementedError("call to external subroutine 'mpi_allgatherv'")  # B001
    # B002 <- L3065-L3065
    pass  # t_stopf (infra stub)
    return this

def wrapupdatefatesseedinout(this, bounds_clump):
    """L3071-L3105 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    g = 0
    c = 0
    s = 0
    nc = 0
    # B001 <- L3084-L3084
    pass  # t_startf (infra stub)
    # B002 <- L3086-L3086
    nc = _f_int(bounds_clump.clump_index)
    # B003 <- L3089-L3101
    if _fatesdispersalmod.isitdispersaltime():
        _dolo_s = 1
        _dohi_s = this.fates[nc - 1].nsites
        for s in range(_dolo_s, _dohi_s + 1):
            c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
            g = _columntype.col_pp.gridcell[c - 1]
            this.fates[nc - 1].sites[s - 1].seed_in[:] = this.fates_seed.incoming_global[g - 1, :]
            this.fates[nc - 1].sites[s - 1].seed_out[:] = 0.0
        else:
            s = (_dolo_s) + max(0, ((_dohi_s) - (_dolo_s) + (1)) // (1)) * (1)
    else:
        this.fates[nc - 1].sites[s - 1].seed_in[:] = 0.0
    # B004 <- L3103-L3103
    pass  # t_stopf (infra stub)
    return this

def wrap_update_hifrq_hist(this, bounds_clump, solarabs_inst):
    """L3109-L3172 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    dtime = 0.0
    nstep = 0
    is_beg_day = False
    s = 0
    c = 0
    nc = 0
    ifp = 0
    p = 0
    # B001 <- L3125-L3171 AGENT_QUEUE: type-bound call fates_hist%update_history_hifrq with arguments
    raise NotImplementedError('type-bound call fates_hist%update_history_hifrq with arguments')  # B001
    return this

def transferz0mdisp(this, bounds_clump, frictionvel_inst, canopystate_inst):
    """L3177-L3208 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    ci = 0
    s = 0
    c = 0
    ifp = 0
    p = 0
    # B001 <- L3192-L3192
    ci = _f_int(bounds_clump.clump_index)
    # B002 <- L3194-L3205
    for s in range(1, this.fates[ci - 1].nsites + 1):
        c = _f_int(this.f2hmap[ci - 1].fcolumn[s - 1])
        frictionvel_inst.z0m_patch[(_columntype.col_pp.pfti[c - 1] + 1) - 1:_columntype.col_pp.pftf[c - 1]] = 0.0
        canopystate_inst.displa_patch[(_columntype.col_pp.pfti[c - 1] + 1) - 1:_columntype.col_pp.pftf[c - 1]] = 0.0
        for ifp in range(1, this.fates[ci - 1].sites[s - 1].youngest_patch.patchno + 1):
            p = (ifp + _columntype.col_pp.pfti[c - 1])
            frictionvel_inst.z0m_patch[p - 1] = this.fates[ci - 1].bc_out[s - 1].z0m_pa[ifp - 1]
            canopystate_inst.displa_patch[p - 1] = this.fates[ci - 1].bc_out[s - 1].displa_pa[ifp - 1]
    # B003 <- L3207-L3207
    return this, frictionvel_inst, canopystate_inst

def interpfileinputs(this, bounds):
    """L3212-L3248 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = INTERPFILEINPUTS__SUBNAME
    # B001 <- L3242-L3242
    pass  # t_startf (infra stub)
    # B002 <- L3244-L3244 AGENT_QUEUE: type-bound call this % fates_fire_data_method%fireinterp with arguments
    raise NotImplementedError('type-bound call this % fates_fire_data_method%fireinterp with arguments')  # B002
    # B003 <- L3246-L3246
    pass  # t_stopf (infra stub)
    return this

def init2(this, bounds, nlfilename):
    """L3252-L3281 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = INIT2__SUBNAME
    # B001 <- L3274-L3274
    pass  # t_startf (infra stub)
    # B002 <- L3276-L3276
    pass  # write(iulog,...) log — no dataflow
    # B003 <- L3277-L3277 AGENT_QUEUE: type-bound call this % fates_fire_data_method%fireinit with arguments
    raise NotImplementedError('type-bound call this % fates_fire_data_method%fireinit with arguments')  # B003
    # B004 <- L3279-L3279
    pass  # t_stopf (infra stub)
    return this

def initaccbuffer(this, bounds):
    """L3285-L3307 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = INITACCBUFFER__SUBNAME
    # B001 <- L3301-L3301
    pass  # t_startf (infra stub)
    # B002 <- L3303-L3303 AGENT_QUEUE: type-bound call this % fates_fire_data_method%initaccbuffer with arguments
    raise NotImplementedError('type-bound call this % fates_fire_data_method%initaccbuffer with arguments')  # B002
    # B003 <- L3305-L3305
    pass  # t_stopf (infra stub)
    return this

def initaccvars(this, bounds):
    """L3311-L3333 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = INITACCVARS__SUBNAME
    # B001 <- L3327-L3327
    pass  # t_startf (infra stub)
    # B002 <- L3329-L3329 AGENT_QUEUE: type-bound call this % fates_fire_data_method%initaccvars with arguments
    raise NotImplementedError('type-bound call this % fates_fire_data_method%initaccvars with arguments')  # B002
    # B003 <- L3331-L3331
    pass  # t_stopf (infra stub)
    return this

def updateaccvars(this, bounds_proc):
    """L3337-L3358 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = UPDATEACCVARS__SUBNAME
    # B001 <- L3352-L3352
    pass  # t_startf (infra stub)
    # B002 <- L3354-L3354 AGENT_QUEUE: type-bound call this % fates_fire_data_method%updateaccvars with arguments
    raise NotImplementedError('type-bound call this % fates_fire_data_method%updateaccvars with arguments')  # B002
    # B003 <- L3356-L3356
    pass  # t_stopf (infra stub)
    return this

def wrapupdatefatesrmean(this, nc):
    """L3362-L3380 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    p = 0
    ifp = 0
    # B001 <- L3370-L3376
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        for ifp in range(1, this.fates[nc - 1].sites[s - 1].youngest_patch.patchno + 1):
            p = (ifp + _columntype.col_pp.pfti[c - 1])
            this.fates[nc - 1].bc_in[s - 1].t_veg_pa[ifp - 1] = _vege.veg_es.t_veg[p - 1]
    # B002 <- L3378-L3378 AGENT_QUEUE: call to external subroutine 'updatefatesrmeanststep'
    raise NotImplementedError("call to external subroutine 'updatefatesrmeanststep'")  # B002
    return this

def init_history_io(this, bounds_proc):
    """L3384-L3518 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    bounds_clump = _new_derived()
    nvar = 0
    ivar = 0
    nc = 0
    nclumps = 0
    s = 0
    c = 0
    dim2name = ''
    ioname = ''
    d_index = 0
    dk_index = 0
    fates_bounds = _new_derived()
    fates_clump = _new_derived()
    # B001 <- L3426-L3426
    nclumps = _decompmod.get_proc_clumps()
    # B002 <- L3445-L3445
    fates_bounds = hlm_bounds_to_fates_bounds(bounds_proc, fates_bounds)
    # B003 <- L3447-L3447 AGENT_QUEUE: type-bound call fates_hist%init with arguments
    raise NotImplementedError('type-bound call fates_hist%init with arguments')  # B003
    # B004 <- L3451-L3458 AGENT_QUEUE: type-bound call fates_hist%setthreadboundseach with arguments
    raise NotImplementedError('type-bound call fates_hist%setthreadboundseach with arguments')  # B004
    # B005 <- L3465-L3465
    pass  # fates_hist%assemble_history_output_types (OOP method stub)
    # B006 <- L3471-L3471
    pass  # fates_hist%initialize_history_vars (OOP method stub)
    # B007 <- L3472-L3472 AGENT_QUEUE: no expression rule for Function_Reference: fates_hist % num_history_vars()
    raise NotImplementedError('no expression rule for Function_Reference: fates_hist % num_history_vars()')  # B007
    # B008 <- L3474-L3474
    crossrefhistoryfields()
    # B009 <- L3476-L3517
    for ivar in range(1, nvar + 1):
        vname = _fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].vname
        vunits = _fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].units
        vlong = _fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].long
        vdefault = _fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].use_default
        vavgflag = _fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].avgflag
        dk_index = _f_int(_fateshistoryinterfacemod.fates_hist.hvars[ivar - 1].dim_kinds_index)
        ioname = _f_trim(_fateshistoryinterfacemod.fates_hist.dim_kinds[dk_index - 1].name)
        if (_f_trim(ioname) == _fatesiovariablekindmod.site_r8):
            pass  # hist_addfld1d (infra stub)
        elif (_f_trim(ioname) == _fatesiovariablekindmod.site_soil_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_size_pft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_size_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_pft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_age_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_height_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_fuel_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cwdsc_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_can_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cnlf_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cnlfpft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_scag_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_scagpft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_agepft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_elem_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_elpft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_elcwd_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_elage_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_coage_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_coage_pft_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_agefuel_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cdsc_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cdpf_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_cdam_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_landuse_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_lulu_r8) or (_f_trim(ioname) == _fatesiovariablekindmod.site_lupft_r8):
            d_index = _f_int(_fateshistoryinterfacemod.fates_hist.dim_kinds[dk_index - 1].dim2_index)
            dim2name = _fateshistoryinterfacemod.fates_hist.dim_bounds[d_index - 1].name
            pass  # hist_addfld2d (infra stub)
        else:
            pass  # write(iulog,...) log — no dataflow
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    return this

def init_soil_depths(this, nc):
    """L3522-L3569 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    j = 0
    nlevsoil = 0
    # B001 <- L3534-L3566
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        nlevsoil = _f_int(this.fates[nc - 1].bc_in[s - 1].nlevsoil)
        this.fates[nc - 1].bc_in[s - 1].zi_sisl[0 - 1:nlevsoil] = _columntype.col_pp.zi[c - 1, (0) - (- _elm_varpar.nlevsno + 0):(nlevsoil) - (- _elm_varpar.nlevsno + 0) + 1]
        this.fates[nc - 1].bc_in[s - 1].dz_sisl[0:nlevsoil] = _columntype.col_pp.dz[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(nlevsoil) - (- _elm_varpar.nlevsno + 1) + 1]
        this.fates[nc - 1].bc_in[s - 1].z_sisl[0:nlevsoil] = _columntype.col_pp.z[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(nlevsoil) - (- _elm_varpar.nlevsno + 1) + 1]
        this.fates[nc - 1].bc_in[s - 1].dz_decomp_sisl[0:_elm_varpar.nlevdecomp] = _elm_varcon.dzsoi_decomp(slice((1) - 1, _elm_varpar.nlevdecomp))
        if _elm_varctl.use_vertsoilc:
            for j in range(1, nlevsoil + 1):
                this.fates[nc - 1].bc_in[s - 1].decomp_id[j - 1] = j
                if (abs((this.fates[nc - 1].bc_in[s - 1].dz_decomp_sisl[j - 1] - this.fates[nc - 1].bc_in[s - 1].dz_sisl[j - 1])) > F_1PEM10):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    raise RuntimeError('endrun')  # endrun (infra stub)
        else:
            for j in range(1, nlevsoil + 1):
                this.fates[nc - 1].bc_in[s - 1].decomp_id[j - 1] = 1
    # B002 <- L3568-L3568
    return this

def computerootsoilflux(this, bounds_clump, num_filterc, filterc, soilstate_inst):
    """L3573-L3638 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    l = 0
    nc = 0
    num_filter_fates = 0
    num_filter_hydroc = 0
    nlevsoil = 0
    # B001 <- L3592-L3592
    if (not _elm_varctl.use_fates_planthydro):
        return this, soilstate_inst
    # B002 <- L3594-L3594
    nc = _f_int(bounds_clump.clump_index)
    # B003 <- L3598-L3598
    num_filter_hydroc = 0
    # B004 <- L3599-L3604
    for s in range(1, num_filterc + 1):
        l = _columntype.col_pp.landunit[filterc[s - 1] - 1]
        if (_lan.lun_pp.itype[l - 1] == _land.ISTSOIL):
            num_filter_hydroc = (num_filter_hydroc + 1)
    # B005 <- L3606-L3606
    num_filter_fates = 0
    # B006 <- L3607-L3612
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        if _columntype.col_pp.active[c - 1]:
            num_filter_fates = (num_filter_fates + 1)
    # B007 <- L3614-L3620
    if (num_filter_fates != num_filter_hydroc):
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B008 <- L3622-L3636
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        nlevsoil = _f_int(this.fates[nc - 1].bc_in[s - 1].nlevsoil)
        _col.col_wf.qflx_rootsoi[c - 1, 0:nlevsoil] = this.fates[nc - 1].bc_out[s - 1].qflx_soil2root_sisl[0:nlevsoil]
    return this, soilstate_inst

def wrap_hydraulics_drive(this, bounds_clump, fn, filterp, soilstate_inst, solarabs_inst, energyflux_inst):
    """L3642-L3750 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    s = 0
    c = 0
    j = 0
    f = 0
    ifp = 0
    p = 0
    nc = 0
    dtime = 0.0
    nlevsoil = 0
    # B001 <- L3671-L3671
    if (not _elm_varctl.use_fates_planthydro):
        return this, soilstate_inst, energyflux_inst
    # B002 <- L3673-L3673
    nc = _f_int(bounds_clump.clump_index)
    # B003 <- L3674-L3674
    dtime = np.float64(_elm_time_manager.get_step_size())
    # B004 <- L3679-L3703
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        nlevsoil = _f_int(this.fates[nc - 1].bc_in[s - 1].nlevsoil)
        this.fates[nc - 1].bc_in[s - 1].smpmin_si = soilstate_inst.smpmin_col[c - 1]
        this.fates[nc - 1].bc_in[s - 1].watsat_sisl[0:nlevsoil] = soilstate_inst.watsat_col[c - 1, 0:nlevsoil]
        this.fates[nc - 1].bc_in[s - 1].watres_sisl[0:nlevsoil] = soilstate_inst.watmin_col[c - 1, 0:nlevsoil]
        this.fates[nc - 1].bc_in[s - 1].sucsat_sisl[0:nlevsoil] = soilstate_inst.sucsat_col[c - 1, 0:nlevsoil]
        this.fates[nc - 1].bc_in[s - 1].bsw_sisl[0:nlevsoil] = soilstate_inst.bsw_col[c - 1, 0:nlevsoil]
        this.fates[nc - 1].bc_in[s - 1].h2o_liq_sisl[0:nlevsoil] = _col.col_ws.h2osoi_liq[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(nlevsoil) - (- _elm_varpar.nlevsno + 1) + 1]
        this.fates[nc - 1].bc_in[s - 1].eff_porosity_sl[0:nlevsoil] = soilstate_inst.eff_porosity_col[c - 1, 0:nlevsoil]
        for ifp in range(1, this.fates[nc - 1].sites[s - 1].youngest_patch.patchno + 1):
            p = (ifp + _columntype.col_pp.pfti[c - 1])
            this.fates[nc - 1].bc_in[s - 1].swrad_net_pa[ifp - 1] = solarabs_inst.fsa_patch[p - 1]
            this.fates[nc - 1].bc_in[s - 1].lwrad_net_pa[ifp - 1] = energyflux_inst.eflx_lwrad_net_patch[p - 1]
    # B005 <- L3709-L3715
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _veg.veg_pp.column[p - 1]
        s = _f_int(this.f2hmap[nc - 1].hsites[c - 1])
        ifp = (p - _columntype.col_pp.pfti[c - 1])
        this.fates[nc - 1].bc_in[s - 1].qflx_transp_pa[ifp - 1] = _vege.veg_wf.qflx_tran_veg[p - 1]
    # B006 <- L3721-L3725 AGENT_QUEUE: call to external subroutine 'hydraulics_drive'
    raise NotImplementedError("call to external subroutine 'hydraulics_drive'")  # B006
    # B007 <- L3730-L3735
    for s in range(1, this.fates[nc - 1].nsites + 1):
        c = _f_int(this.f2hmap[nc - 1].fcolumn[s - 1])
        _col.col_ws.total_plant_stored_h2o[c - 1] = this.fates[nc - 1].bc_out[s - 1].plant_stored_h2o_si
    # B008 <- L3742-L3746 AGENT_QUEUE: type-bound call fates_hist%update_history_hydraulics with arguments
    raise NotImplementedError('type-bound call fates_hist%update_history_hydraulics with arguments')  # B008
    # B009 <- L3749-L3749
    return this, soilstate_inst, energyflux_inst

def hlm_bounds_to_fates_bounds(hlm, fates):
    """L3754-L3861 subroutine (machine-translated)."""
    # B001 <- L3774-L3774
    fates.cohort_begin = hlm.begcohort
    # B002 <- L3775-L3775
    fates.cohort_end = hlm.endcohort
    # B003 <- L3777-L3777
    fates.column_begin = hlm.begc
    # B004 <- L3778-L3778
    fates.column_end = hlm.endc
    # B005 <- L3780-L3780
    fates.soil_begin = 1
    # B006 <- L3781-L3781
    fates.soil_end = _elm_varpar.nlevsoi
    # B007 <- L3783-L3783
    fates.sizepft_class_begin = 1
    # B008 <- L3784-L3784
    fates.sizepft_class_end = (_fatesinterfacetypesmod.nlevsclass * _fatesinterfacetypesmod.numpft)
    # B009 <- L3786-L3786
    fates.size_class_begin = 1
    # B010 <- L3787-L3787
    fates.size_class_end = _fatesinterfacetypesmod.nlevsclass
    # B011 <- L3789-L3789
    fates.pft_class_begin = 1
    # B012 <- L3790-L3790
    fates.pft_class_end = _fatesinterfacetypesmod.numpft
    # B013 <- L3792-L3792
    fates.age_class_begin = 1
    # B014 <- L3793-L3793
    fates.age_class_end = _fatesinterfacetypesmod.nlevage
    # B015 <- L3795-L3795
    fates.sizeage_class_begin = 1
    # B016 <- L3796-L3796
    fates.sizeage_class_end = (_fatesinterfacetypesmod.nlevsclass * _fatesinterfacetypesmod.nlevage)
    # B017 <- L3798-L3798
    fates.fuel_begin = 1
    # B018 <- L3799-L3799
    fates.fuel_end = _fatesfuelclassesmod.num_fuel_classes
    # B019 <- L3801-L3801
    fates.cdpf_begin = 1
    # B020 <- L3802-L3802
    fates.cdpf_end = ((_fatesinterfacetypesmod.nlevdamage * _fatesinterfacetypesmod.numpft) * _fatesinterfacetypesmod.nlevsclass)
    # B021 <- L3804-L3804
    fates.cdsc_begin = 1
    # B022 <- L3805-L3805
    fates.cdsc_end = (_fatesinterfacetypesmod.nlevdamage * _fatesinterfacetypesmod.nlevsclass)
    # B023 <- L3807-L3807
    fates.cdam_begin = 1
    # B024 <- L3808-L3808
    fates.cdam_end = _fatesinterfacetypesmod.nlevdamage
    # B025 <- L3810-L3810
    fates.cwdsc_begin = 1
    # B026 <- L3811-L3811
    fates.cwdsc_end = _fateslittermod.ncwd
    # B027 <- L3813-L3813
    fates.can_begin = 1
    # B028 <- L3814-L3814
    fates.can_end = _edparamsmod.nclmax
    # B029 <- L3816-L3816
    fates.cnlf_begin = 1
    # B030 <- L3817-L3817
    fates.cnlf_end = (_edparamsmod.nlevleaf * _edparamsmod.nclmax)
    # B031 <- L3819-L3819
    fates.cnlfpft_begin = 1
    # B032 <- L3820-L3820
    fates.cnlfpft_end = ((_edparamsmod.nlevleaf * _edparamsmod.nclmax) * _fatesinterfacetypesmod.numpft)
    # B033 <- L3822-L3822
    fates.height_begin = 1
    # B034 <- L3823-L3823
    fates.height_end = _fatesinterfacetypesmod.nlevheight
    # B035 <- L3825-L3825
    fates.agepft_class_begin = 1
    # B036 <- L3826-L3826
    fates.agepft_class_end = (_fatesinterfacetypesmod.nlevage * _fatesinterfacetypesmod.numpft)
    # B037 <- L3828-L3828
    fates.sizeagepft_class_begin = 1
    # B038 <- L3829-L3829
    fates.sizeagepft_class_end = ((_fatesinterfacetypesmod.nlevsclass * _fatesinterfacetypesmod.nlevage) * _fatesinterfacetypesmod.numpft)
    # B039 <- L3831-L3831
    fates.elem_begin = 1
    # B040 <- L3832-L3832
    fates.elem_end = _prtgenericmod.num_elements
    # B041 <- L3834-L3834
    fates.elpft_begin = 1
    # B042 <- L3835-L3835
    fates.elpft_end = (_prtgenericmod.num_elements * _fatesinterfacetypesmod.numpft)
    # B043 <- L3837-L3837
    fates.elcwd_begin = 1
    # B044 <- L3838-L3838
    fates.elcwd_end = (_prtgenericmod.num_elements * _fateslittermod.ncwd)
    # B045 <- L3840-L3840
    fates.elage_begin = 1
    # B046 <- L3841-L3841
    fates.elage_end = (_prtgenericmod.num_elements * _fatesinterfacetypesmod.nlevage)
    # B047 <- L3843-L3843
    fates.coagepf_class_begin = 1
    # B048 <- L3844-L3844
    fates.coagepf_class_end = (_fatesinterfacetypesmod.nlevcoage * _fatesinterfacetypesmod.numpft)
    # B049 <- L3846-L3846
    fates.coage_class_begin = 1
    # B050 <- L3847-L3847
    fates.coage_class_end = _fatesinterfacetypesmod.nlevcoage
    # B051 <- L3849-L3849
    fates.agefuel_begin = 1
    # B052 <- L3850-L3850
    fates.agefuel_end = (_fatesinterfacetypesmod.nlevage * _fatesfuelclassesmod.num_fuel_classes)
    # B053 <- L3852-L3852
    fates.landuse_begin = 1
    # B054 <- L3853-L3853
    fates.landuse_end = _fatesconstantsmod.n_landuse_cats
    # B055 <- L3855-L3855
    fates.lulu_begin = 1
    # B056 <- L3856-L3856
    fates.lulu_end = (_fatesconstantsmod.n_landuse_cats * _fatesconstantsmod.n_landuse_cats)
    # B057 <- L3858-L3858
    fates.lupft_begin = 1
    # B058 <- L3859-L3859
    fates.lupft_end = (_fatesconstantsmod.n_landuse_cats * _fatesinterfacetypesmod.numpft)
    return fates

def getandsettime():
    """L3865-L3918 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    yr = 0
    mon = 0
    day = 0
    sec = 0
    current_year = 0
    current_month = 0
    current_day = 0
    current_tod = 0
    current_date = 0
    jan01_curr_year = 0
    reference_date = 0
    days_per_year = 0
    model_day = 0.0
    day_of_year = 0.0
    # B001 <- L3894-L3894
    raise NotImplementedError('get_curr_date: procedure of a stubbed module, not ported')
    # B002 <- L3895-L3895
    current_date = (((current_year * I_10000) + (current_month * I_100)) + current_day)
    # B003 <- L3896-L3896
    jan01_curr_year = (((current_year * I_10000) + I_100) + 1)
    # B004 <- L3899-L3899
    raise NotImplementedError('get_ref_date: procedure of a stubbed module, not ported')
    # B005 <- L3900-L3900
    reference_date = (((yr * I_10000) + (mon * I_100)) + day)
    # B006 <- L3903-L3903
    days_per_year = _elm_time_manager.get_days_per_year()
    # B007 <- L3906-L3906
    raise NotImplementedError('timemgr_datediff: procedure of a stubbed module, not ported')
    # B008 <- L3909-L3909
    raise NotImplementedError('timemgr_datediff: procedure of a stubbed module, not ported')
    # B009 <- L3912-L3916 AGENT_QUEUE: call to external subroutine 'setfatestime'
    raise NotImplementedError("call to external subroutine 'setfatestime'")  # B009
    return

def getlandusepftdata(bounds, landuse_pft_file, landuse_pft_map, landuse_bareground):
    """L3922-L4023 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    dim_landuse_pft = 14
    # AGENT_QUEUE: local parameter landuse_pft_map_varnames (no expression rule for Intrinsic_Type_Spec: CHARACTER(LEN = 10)): [CHARACTER(LEN = 10) :: 'frac_primr', 'frac_secnd', 'frac_range', 'frac_pastr']
    raise NotImplementedError("local parameter landuse_pft_map_varnames (no expression rule for Intrinsic_Type_Spec: CHARACTER(LEN = 10)): [CHARACTER(LEN = 10) :: 'frac_primr', 'frac_secnd', 'frac_range', 'frac_pastr']")
    subname = GETLANDUSEPFTDATA__SUBNAME
    varnum = 0
    dimid = 0
    dimlen = 0
    ier = 0
    locfn = ''
    ncid = _new_derived()
    arraylocal = None
    arraylocal_bareground = None
    readvar = False
    # B001 <- L3965-L3971
    if _spmdmod.masterproc:
        pass  # write(iulog,...) log — no dataflow
        if (_fstr_eq(landuse_pft_file, ' ')):
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B002 <- L3974-L3974
    landuse_pft_map = np.zeros(((bounds.endg) - (bounds.begg) + 1, dim_landuse_pft, NUM_LANDUSE_PFT_VARS), dtype=np.float64)
    # B003 <- L3975-L3977
    if (ier != 0):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B004 <- L3978-L3978
    landuse_pft_map[...] = _fatesconstantsmod.fates_unset_r8
    # B005 <- L3980-L3980
    landuse_bareground = np.zeros(((bounds.endg) - (bounds.begg) + 1,), dtype=np.float64)
    # B006 <- L3981-L3983
    if (ier != 0):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B007 <- L3984-L3984
    landuse_bareground[...] = _fatesconstantsmod.fates_unset_r8
    # B008 <- L3988-L3988
    raise NotImplementedError('getfil: procedure of a stubbed module, not ported')
    # B009 <- L3989-L3989
    pass  # ncd_pio_openfile (infra stub)
    # B010 <- L3992-L3992
    pass  # ncd_inqdlen (infra stub)
    # B011 <- L3993-L3996
    if (dimlen != dim_landuse_pft):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B012 <- L3999-L3999
    arraylocal = np.zeros(((bounds.endg) - (bounds.begg) + 1, dim_landuse_pft), dtype=np.float64)
    # B013 <- L4000-L4000
    arraylocal_bareground = np.zeros(((bounds.endg) - (bounds.begg) + 1,), dtype=np.float64)
    # B014 <- L4003-L4010
    for varnum in range(1, NUM_LANDUSE_PFT_VARS + 1):
        pass  # ncd_io (infra stub)
        if (not readvar):
            raise RuntimeError('endrun')  # endrun (infra stub)
        landuse_pft_map[(bounds.begg) - (bounds.begg):(bounds.endg) - (bounds.begg) + 1, :, varnum - 1] = arraylocal[(bounds.begg) - (bounds.begg):(bounds.endg) - (bounds.begg) + 1, :]
    # B015 <- L4013-L4014
    pass  # ncd_io (infra stub)
    # B016 <- L4015-L4015
    if (not readvar):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B017 <- L4016-L4016
    landuse_bareground[(bounds.begg) - (bounds.begg):(bounds.endg) - (bounds.begg) + 1] = arraylocal_bareground[(bounds.begg) - (bounds.begg):(bounds.endg) - (bounds.begg) + 1]
    # B018 <- L4019-L4019
    arraylocal = None
    # B019 <- L4020-L4020
    arraylocal_bareground = None
    # B020 <- L4021-L4021
    pass  # ncd_pio_closefile (infra stub)
    return landuse_pft_map, landuse_bareground


# Flattened adapters for the differential gate (recast.transform.numpy.flat).
class _Record:
    def __init__(self, **fields):
        self.__dict__.update(fields)

    def __getattr__(self, name):
        # A component the flat plan left to the module (a character
        # component, private state): the body reads it, and that is
        # a refusal with a name, not an AttributeError.
        raise AttributeError(
            f'{name}: component not carried by the flat plan (left to the module)'
        )

import spmdmod_numpy as _spmdmod

def getlandusepftdata_flat(landuse_pft_file, landuse_pft_map, landuse_bareground, np_, bounds__begg, bounds__endg, spmdmod__masterproc):
    bounds = _Record(begg=bounds__begg, endg=bounds__endg)
    _spmdmod.masterproc = spmdmod__masterproc
    _out = getlandusepftdata(bounds=bounds, landuse_pft_file=landuse_pft_file, landuse_pft_map=landuse_pft_map, landuse_bareground=landuse_bareground)
    landuse_pft_map_, landuse_bareground_, = _out
    return landuse_pft_map_, landuse_bareground_

_SIGNATURES.update({
    'getlandusepftdata_flat': {'kind': 'subroutine', 'args': [{'name': 'landuse_pft_file', 'dtype': 'str', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'landuse_pft_map', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': 'np_'}]}, {'name': 'landuse_bareground', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'spmdmod__masterproc', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
})
