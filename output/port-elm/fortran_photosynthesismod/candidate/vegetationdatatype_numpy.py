"""Machine-translated from VegetationDataType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call veg_es_init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from vegetationdatatype_constants import *  # noqa: F401,F403
from vegetationdatatype_use_constants import *  # noqa: F401,F403
import accumulmod_numpy as _accumulmod
import columndatatype_numpy as _col
import elm_time_manager_numpy as _elm_time_manager
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gri
import landunittype_numpy as _land
import pftvarcon_numpy as _pftvarcon
import speciesmod_numpy as _speciesmod
import spmdmod_numpy as _spmdmod
import vegetationpropertiestype_numpy as _vege
import vegetationtype_numpy as _veg

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'veg_es_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_es_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_es_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init_acc_buffer_veg_es': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'init_acc_vars_veg_es': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'update_acc_vars_veg_es': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ws_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ws_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ws_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cs_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'ratio', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cs_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'c12_veg_cs', 'dtype': 'UNKNOWN(TYPE(VEGETATION_CARBON_STATE))', 'intent': 'IN', 'optional': True}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cs_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_cs', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_STATE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cs_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cs_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'veg_cs', 'dtype': 'UNKNOWN(TYPE(VEGETATION_CARBON_STATE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_ns', 'dtype': 'UNKNOWN(TYPE(COLUMN_NITROGEN_STATE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_veg', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_veg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_veg', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ns_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'veg_cs', 'dtype': 'UNKNOWN(TYPE(VEGETATION_CARBON_STATE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_ps', 'dtype': 'UNKNOWN(TYPE(COLUMN_PHOSPHORUS_STATE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ps_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ef_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ef_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_ef_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_wf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_wf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_wf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'isotope', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'col_cf_input', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_FLUX))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_summary_rr': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_cf_input', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_FLUX))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_summary_for_ch4': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'veg_cf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_cf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_nf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_nf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_nf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_nf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_nf', 'dtype': 'UNKNOWN(TYPE(COLUMN_NITROGEN_FLUX))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_nf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_pf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_pf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_pf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_pf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'num_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'col_pf', 'dtype': 'UNKNOWN(TYPE(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'veg_pf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(VEGETATION_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}}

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

def _make_vegetation_properties_type():
    """factory for type(vegetation_properties_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.noveg = None
    o.smpso = None
    o.smpsc = None
    o.fnitr = None
    o.foln = None
    o.dleaf = None
    o.c3psn = None
    o.xl = None
    o.rhol = None
    o.rhos = None
    o.taul = None
    o.taus = None
    o.z0mr = None
    o.displar = None
    o.roota_par = None
    o.rootb_par = None
    o.rootprof_beta = None
    o.dwood = None
    o.slatop = None
    o.root_radius = None
    o.root_density = None
    o.dsladlai = None
    o.leafcn = None
    o.flnr = None
    o.woody = None
    o.lflitcn = None
    o.frootcn = None
    o.livewdcn = None
    o.deadwdcn = None
    o.graincn = None
    o.froot_leaf = None
    o.stem_leaf = None
    o.croot_stem = None
    o.flivewd = None
    o.fcur = None
    o.lf_flab = None
    o.lf_fcel = None
    o.lf_flig = None
    o.fr_flab = None
    o.fr_fcel = None
    o.fr_flig = None
    o.leaf_long = None
    o.froot_long = None
    o.evergreen = None
    o.stress_decid = None
    o.season_decid = None
    o.cc_leaf = None
    o.cc_lstem = None
    o.cc_dstem = None
    o.cc_other = None
    o.fm_leaf = None
    o.fm_lstem = None
    o.fm_dstem = None
    o.fm_other = None
    o.fm_root = None
    o.fm_lroot = None
    o.fm_droot = None
    o.manunitro = None
    o.fleafcn = None
    o.ffrootcn = None
    o.fstemcn = None
    o.presharv = None
    o.convfact = None
    o.fyield = None
    o.leafcp = None
    o.lflitcp = None
    o.frootcp = None
    o.livewdcp = None
    o.deadwdcp = None
    o.graincp = None
    o.vmax_plant_nh4 = None
    o.vmax_plant_no3 = None
    o.vmax_plant_p = None
    o.vmax_minsurf_p_vr = None
    o.km_plant_nh4 = None
    o.km_plant_no3 = None
    o.km_plant_p = None
    o.km_minsurf_p_vr = None
    o.km_decomp_nh4 = 0.0
    o.km_decomp_no3 = 0.0
    o.km_decomp_p = 0.0
    o.km_nit = 0.0
    o.km_den = 0.0
    o.decompmicc_patch_vr = None
    o.vmax_nfix = None
    o.km_nfix = None
    o.vmax_ptase = None
    o.km_ptase = 0.0
    o.lamda_ptase = 0.0
    o.i_vc = None
    o.s_vc = None
    o.nsc_rtime = None
    o.pinit_beta1 = None
    o.pinit_beta2 = None
    o.alpha_nfix = None
    o.alpha_ptase = None
    o.ccost_nfix = None
    o.ccost_ptase = None
    o.fnr = None
    o.act25 = None
    o.kcha = None
    o.koha = None
    o.cpha = None
    o.vcmaxha = None
    o.jmaxha = None
    o.tpuha = None
    o.lmrha = None
    o.vcmaxhd = None
    o.jmaxhd = None
    o.tpuhd = None
    o.lmrhd = None
    o.lmrse = None
    o.qe = None
    o.theta_cj = None
    o.bbbopt = None
    o.mbbopt = None
    o.nstor = None
    o.br_xr = None
    o.tc_stress = 0.0
    o.climatezone = None
    o.nonvascular = None
    o.graminoid = None
    o.iscft = None
    o.needleleaf = None
    o.nfixer = None
    o.bendresist = None
    o.vegshape = None
    o.stocking = None
    o.taper = None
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

veg_es = _make_vegetation_energy_state()  # module state (UNKNOWN(TYPE(VEGETATION_ENERGY_STATE))), set by init
veg_ws = _make_vegetation_water_state()  # module state (UNKNOWN(TYPE(VEGETATION_WATER_STATE))), set by init
veg_cs = _make_vegetation_carbon_state()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_STATE))), set by init
c13_veg_cs = _make_vegetation_carbon_state()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_STATE))), set by init
c14_veg_cs = _make_vegetation_carbon_state()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_STATE))), set by init
veg_ns = _make_vegetation_nitrogen_state()  # module state (UNKNOWN(TYPE(VEGETATION_NITROGEN_STATE))), set by init
veg_ps = _make_vegetation_phosphorus_state()  # module state (UNKNOWN(TYPE(VEGETATION_PHOSPHORUS_STATE))), set by init
veg_ef = _make_vegetation_energy_flux()  # module state (UNKNOWN(TYPE(VEGETATION_ENERGY_FLUX))), set by init
veg_wf = _make_vegetation_water_flux()  # module state (UNKNOWN(TYPE(VEGETATION_WATER_FLUX))), set by init
veg_cf = _make_vegetation_carbon_flux()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_FLUX))), set by init
c13_veg_cf = _make_vegetation_carbon_flux()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_FLUX))), set by init
c14_veg_cf = _make_vegetation_carbon_flux()  # module state (UNKNOWN(TYPE(VEGETATION_CARBON_FLUX))), set by init
veg_nf = _make_vegetation_nitrogen_flux()  # module state (UNKNOWN(TYPE(VEGETATION_NITROGEN_FLUX))), set by init
veg_pf = _make_vegetation_phosphorus_flux()  # module state (UNKNOWN(TYPE(VEGETATION_PHOSPHORUS_FLUX))), set by init

def veg_es_init(this, begp, endp):
    """L1064-L1281 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    j = 0
    # B001 <- L1080-L1080
    this.t_veg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L1080-L1080
    this.t_veg[:] = SPVAL
    # B003 <- L1081-L1081
    this.t_ref2m = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L1081-L1081
    this.t_ref2m[:] = SPVAL
    # B005 <- L1082-L1082
    this.t_ref2m_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L1082-L1082
    this.t_ref2m_r[:] = SPVAL
    # B007 <- L1083-L1083
    this.t_ref2m_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L1083-L1083
    this.t_ref2m_u[:] = SPVAL
    # B009 <- L1084-L1084
    this.t_a10 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L1084-L1084
    this.t_a10[:] = SPVAL
    # B011 <- L1085-L1085
    this.t_a10min = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L1085-L1085
    this.t_a10min[:] = SPVAL
    # B013 <- L1086-L1086
    this.t_a5min = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L1086-L1086
    this.t_a5min[:] = SPVAL
    # B015 <- L1087-L1087
    this.t_ref2m_min = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L1087-L1087
    this.t_ref2m_min[:] = SPVAL
    # B017 <- L1088-L1088
    this.t_ref2m_min_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L1088-L1088
    this.t_ref2m_min_r[:] = SPVAL
    # B019 <- L1089-L1089
    this.t_ref2m_min_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L1089-L1089
    this.t_ref2m_min_u[:] = SPVAL
    # B021 <- L1090-L1090
    this.t_ref2m_max = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L1090-L1090
    this.t_ref2m_max[:] = SPVAL
    # B023 <- L1091-L1091
    this.t_ref2m_max_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L1091-L1091
    this.t_ref2m_max_r[:] = SPVAL
    # B025 <- L1092-L1092
    this.t_ref2m_max_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L1092-L1092
    this.t_ref2m_max_u[:] = SPVAL
    # B027 <- L1093-L1093
    this.t_ref2m_min_inst = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L1093-L1093
    this.t_ref2m_min_inst[:] = SPVAL
    # B029 <- L1094-L1094
    this.t_ref2m_min_inst_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L1094-L1094
    this.t_ref2m_min_inst_r[:] = SPVAL
    # B031 <- L1095-L1095
    this.t_ref2m_min_inst_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L1095-L1095
    this.t_ref2m_min_inst_u[:] = SPVAL
    # B033 <- L1096-L1096
    this.t_ref2m_max_inst = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L1096-L1096
    this.t_ref2m_max_inst[:] = SPVAL
    # B035 <- L1097-L1097
    this.t_ref2m_max_inst_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L1097-L1097
    this.t_ref2m_max_inst_r[:] = SPVAL
    # B037 <- L1098-L1098
    this.t_ref2m_max_inst_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L1098-L1098
    this.t_ref2m_max_inst_u[:] = SPVAL
    # B039 <- L1099-L1099
    this.t_veg24 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L1099-L1099
    this.t_veg24[:] = SPVAL
    # B041 <- L1100-L1100
    this.t_veg240 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L1100-L1100
    this.t_veg240[:] = SPVAL
    # B043 <- L1101-L1101
    this.gdd0 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L1101-L1101
    this.gdd0[:] = SPVAL
    # B045 <- L1102-L1102
    this.gdd8 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L1102-L1102
    this.gdd8[:] = SPVAL
    # B047 <- L1103-L1103
    this.gdd10 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L1103-L1103
    this.gdd10[:] = SPVAL
    # B049 <- L1104-L1104
    this.gdd020 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L1104-L1104
    this.gdd020[:] = SPVAL
    # B051 <- L1105-L1105
    this.gdd820 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L1105-L1105
    this.gdd820[:] = SPVAL
    # B053 <- L1106-L1106
    this.gdd1020 = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L1106-L1106
    this.gdd1020[:] = SPVAL
    # B055 <- L1107-L1107
    this.thm = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L1107-L1107
    this.thm[:] = SPVAL
    # B057 <- L1108-L1108
    this.emv = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L1108-L1108
    this.emv[:] = SPVAL
    # B059 <- L1113-L1113
    this.t_veg[begp - 1:endp] = SPVAL
    # B060 <- L1114-L1116
    pass  # hist_addfld1d (infra stub)
    # B061 <- L1118-L1118
    this.t_ref2m[begp - 1:endp] = SPVAL
    # B062 <- L1119-L1121
    pass  # hist_addfld1d (infra stub)
    # B063 <- L1123-L1123
    this.t_ref2m_r[begp - 1:endp] = SPVAL
    # B064 <- L1124-L1126
    pass  # hist_addfld1d (infra stub)
    # B065 <- L1128-L1128
    this.t_ref2m_u[begp - 1:endp] = SPVAL
    # B066 <- L1129-L1131
    pass  # hist_addfld1d (infra stub)
    # B067 <- L1133-L1133
    this.t_a10[begp - 1:endp] = SPVAL
    # B068 <- L1134-L1136
    pass  # hist_addfld1d (infra stub)
    # B069 <- L1138-L1143
    if (_elm_varctl.use_cn and _elm_varpar.crop_prog):
        this.t_a10min[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B070 <- L1145-L1150
    if (_elm_varctl.use_cn and _elm_varpar.crop_prog):
        this.t_a5min[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B071 <- L1152-L1152
    this.t_ref2m_min[begp - 1:endp] = SPVAL
    # B072 <- L1153-L1155
    pass  # hist_addfld1d (infra stub)
    # B073 <- L1157-L1157
    this.t_ref2m_max[begp - 1:endp] = SPVAL
    # B074 <- L1158-L1160
    pass  # hist_addfld1d (infra stub)
    # B075 <- L1162-L1162
    this.t_ref2m_min_r[begp - 1:endp] = SPVAL
    # B076 <- L1163-L1165
    pass  # hist_addfld1d (infra stub)
    # B077 <- L1167-L1167
    this.t_ref2m_max_r[begp - 1:endp] = SPVAL
    # B078 <- L1168-L1170
    pass  # hist_addfld1d (infra stub)
    # B079 <- L1172-L1172
    this.t_ref2m_min_u[begp - 1:endp] = SPVAL
    # B080 <- L1173-L1175
    pass  # hist_addfld1d (infra stub)
    # B081 <- L1177-L1177
    this.t_ref2m_max_u[begp - 1:endp] = SPVAL
    # B082 <- L1178-L1180
    pass  # hist_addfld1d (infra stub)
    # B083 <- L1182-L1182
    this.t_veg24[begp - 1:endp] = SPVAL
    # B084 <- L1183-L1185
    pass  # hist_addfld1d (infra stub)
    # B085 <- L1187-L1187
    this.t_veg240[begp - 1:endp] = SPVAL
    # B086 <- L1188-L1190
    pass  # hist_addfld1d (infra stub)
    # B087 <- L1192-L1222
    if _elm_varpar.crop_prog:
        this.gdd0[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gdd8[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gdd10[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gdd020[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gdd820[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gdd1020[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B088 <- L1224-L1229
    if _elm_varctl.use_cn:
        this.emv[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B089 <- L1237-L1279
    for p in range(begp, endp + 1):
        c = _veg.veg_pp.column[p - 1]
        l = _veg.veg_pp.landunit[p - 1]
        if _elm_varctl.use_vancouver:
            this.t_veg[p - 1] = F32_297P56
        elif _elm_varctl.use_mexicocity:
            this.t_veg[p - 1] = F32_289P46
        else:
            this.t_veg[p - 1] = F_283P
        if _elm_varctl.use_vancouver:
            this.t_ref2m[p - 1] = F32_297P56
        elif _elm_varctl.use_mexicocity:
            this.t_ref2m[p - 1] = F32_289P46
        else:
            this.t_ref2m[p - 1] = F_283P
        if _land.lun_pp.urbpoi[l - 1]:
            if _elm_varctl.use_vancouver:
                this.t_ref2m_u[p - 1] = F32_297P56
            elif _elm_varctl.use_mexicocity:
                this.t_ref2m_u[p - 1] = F32_289P46
            else:
                this.t_ref2m_u[p - 1] = F_283P
        else:
            if (not _land.lun_pp.ifspecial[l - 1]):
                if _elm_varctl.use_vancouver:
                    this.t_ref2m_r[p - 1] = F32_297P56
                elif _elm_varctl.use_mexicocity:
                    this.t_ref2m_r[p - 1] = F32_289P46
                else:
                    this.t_ref2m_r[p - 1] = F_283P
            else:
                this.t_ref2m_r[p - 1] = SPVAL
    return

def veg_es_restart(this, bounds, ncid, flag):
    """L1284-L1391 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L1301-L1304
    pass  # restartvar (infra stub)
    # B002 <- L1306-L1309
    pass  # restartvar (infra stub)
    # B003 <- L1311-L1314
    pass  # restartvar (infra stub)
    # B004 <- L1316-L1318
    pass  # restartvar (infra stub)
    # B005 <- L1320-L1323
    pass  # restartvar (infra stub)
    # B006 <- L1325-L1328
    pass  # restartvar (infra stub)
    # B007 <- L1330-L1332
    pass  # restartvar (infra stub)
    # B008 <- L1334-L1337
    pass  # restartvar (infra stub)
    # B009 <- L1339-L1342
    pass  # restartvar (infra stub)
    # B010 <- L1344-L1346
    pass  # restartvar (infra stub)
    # B011 <- L1348-L1351
    pass  # restartvar (infra stub)
    # B012 <- L1353-L1356
    pass  # restartvar (infra stub)
    # B013 <- L1358-L1360
    pass  # restartvar (infra stub)
    # B014 <- L1362-L1365
    pass  # restartvar (infra stub)
    # B015 <- L1367-L1370
    pass  # restartvar (infra stub)
    # B016 <- L1372-L1374
    pass  # restartvar (infra stub)
    # B017 <- L1376-L1388
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    return ncid

def veg_es_clean(this):
    """L1394-L1399 subroutine (machine-translated)."""
    return

def init_acc_buffer_veg_es(this, bounds):
    """L1402-L1474 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    not_used = _f_huge(1)
    dtime = 0.0
    # B001 <- L1422-L1422
    dtime = _elm_time_manager.get_step_size()
    # B002 <- L1425-L1427
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B003 <- L1429-L1431
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B004 <- L1433-L1435
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B005 <- L1437-L1439
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B006 <- L1441-L1441
    this.t_veg24[bounds.begp - 1:bounds.endp] = SPVAL
    # B007 <- L1442-L1444
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B008 <- L1446-L1446
    this.t_veg240[bounds.begp - 1:bounds.endp] = SPVAL
    # B009 <- L1447-L1449
    raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    # B010 <- L1451-L1472
    if _elm_varpar.crop_prog:
        raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('init_accum_field: procedure of a stubbed module, not ported')
    return

def init_acc_vars_veg_es(this, bounds):
    """L1477-L1564 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    begp = 0
    endp = 0
    nstep = 0
    ier = 0
    rbufslp = None
    # B001 <- L1501-L1501
    begp = _f_int(bounds.begp)
    # B002 <- L1501-L1501
    endp = _f_int(bounds.endp)
    # B003 <- L1504-L1504
    rbufslp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L1505-L1509
    if (ier != 0):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B005 <- L1512-L1512
    nstep = _elm_time_manager.get_nstep()
    # B006 <- L1514-L1514
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    # B007 <- L1515-L1515
    this.t_a10[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B008 <- L1517-L1517
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    # B009 <- L1518-L1518
    this.t_veg24[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B010 <- L1520-L1520
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    # B011 <- L1521-L1521
    this.t_veg240[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B012 <- L1523-L1539
    if _elm_varpar.crop_prog:
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        this.t_a10min[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        this.t_a5min[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        this.gdd0[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        this.gdd8[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        this.gdd10[begp - 1:endp] = rbufslp[(begp) - (begp):(endp) - (begp) + 1]
    # B013 <- L1544-L1560
    if (_elm_varctl.nsrest == _elm_varctl.NSRSTARTUP):
        this.t_ref2m_max[begp - 1:endp] = SPVAL
        this.t_ref2m_max_r[begp - 1:endp] = SPVAL
        this.t_ref2m_max_u[begp - 1:endp] = SPVAL
        this.t_ref2m_min[begp - 1:endp] = SPVAL
        this.t_ref2m_min_r[begp - 1:endp] = SPVAL
        this.t_ref2m_min_u[begp - 1:endp] = SPVAL
        this.t_ref2m_max_inst[begp - 1:endp] = (-SPVAL)
        this.t_ref2m_max_inst_r[begp - 1:endp] = (-SPVAL)
        this.t_ref2m_max_inst_u[begp - 1:endp] = (-SPVAL)
        this.t_ref2m_min_inst[begp - 1:endp] = SPVAL
        this.t_ref2m_min_inst_r[begp - 1:endp] = SPVAL
        this.t_ref2m_min_inst_u[begp - 1:endp] = SPVAL
    # B014 <- L1562-L1562
    rbufslp = None
    return

def update_acc_vars_veg_es(this, bounds):
    """L1567-L1795 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    m = 0
    g = 0
    l = 0
    c = 0
    p = 0
    ier = 0
    dtime = 0
    nstep = 0
    year = 0
    month = 0
    day = 0
    secs = 0
    end_cd = False
    begp = 0
    endp = 0
    rbufslp = None
    # B001 <- L1593-L1793
    ivt = _veg.veg_pp.itype
    begp = _f_int(bounds.begp)
    endp = _f_int(bounds.endp)
    dtime = _elm_time_manager.get_step_size()
    nstep = _elm_time_manager.get_nstep()
    raise NotImplementedError('get_curr_date: procedure of a stubbed module, not ported')
    rbufslp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    if (ier != 0):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    for p in range(begp, endp + 1):
        rbufslp[(p) - (begp)] = this.t_veg[p - 1]
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    end_cd = _elm_time_manager.is_end_curr_day()
    for p in range(begp, endp + 1):
        if (rbufslp[(p) - (begp)] != SPVAL):
            this.t_ref2m_max_inst[p - 1] = _f_max(rbufslp[(p) - (begp)], this.t_ref2m_max_inst[p - 1])
            this.t_ref2m_min_inst[p - 1] = _f_min(rbufslp[(p) - (begp)], this.t_ref2m_min_inst[p - 1])
        if end_cd:
            this.t_ref2m_max[p - 1] = this.t_ref2m_max_inst[p - 1]
            this.t_ref2m_min[p - 1] = this.t_ref2m_min_inst[p - 1]
            this.t_ref2m_max_inst[p - 1] = (-SPVAL)
            this.t_ref2m_min_inst[p - 1] = SPVAL
        elif (secs == _f_int(dtime)):
            this.t_ref2m_max[p - 1] = SPVAL
            this.t_ref2m_min[p - 1] = SPVAL
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (rbufslp[(p) - (begp)] != SPVAL):
            this.t_ref2m_max_inst_u[p - 1] = _f_max(rbufslp[(p) - (begp)], this.t_ref2m_max_inst_u[p - 1])
            this.t_ref2m_min_inst_u[p - 1] = _f_min(rbufslp[(p) - (begp)], this.t_ref2m_min_inst_u[p - 1])
        if end_cd:
            if _land.lun_pp.urbpoi[l - 1]:
                this.t_ref2m_max_u[p - 1] = this.t_ref2m_max_inst_u[p - 1]
                this.t_ref2m_min_u[p - 1] = this.t_ref2m_min_inst_u[p - 1]
                this.t_ref2m_max_inst_u[p - 1] = (-SPVAL)
                this.t_ref2m_min_inst_u[p - 1] = SPVAL
        elif (secs == _f_int(dtime)):
            this.t_ref2m_max_u[p - 1] = SPVAL
            this.t_ref2m_min_u[p - 1] = SPVAL
    raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
    raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (rbufslp[(p) - (begp)] != SPVAL):
            this.t_ref2m_max_inst_r[p - 1] = _f_max(rbufslp[(p) - (begp)], this.t_ref2m_max_inst_r[p - 1])
            this.t_ref2m_min_inst_r[p - 1] = _f_min(rbufslp[(p) - (begp)], this.t_ref2m_min_inst_r[p - 1])
        if end_cd:
            if (not (_land.lun_pp.ifspecial[l - 1])):
                this.t_ref2m_max_r[p - 1] = this.t_ref2m_max_inst_r[p - 1]
                this.t_ref2m_min_r[p - 1] = this.t_ref2m_min_inst_r[p - 1]
                this.t_ref2m_max_inst_r[p - 1] = (-SPVAL)
                this.t_ref2m_min_inst_r[p - 1] = SPVAL
        elif (secs == _f_int(dtime)):
            this.t_ref2m_max_r[p - 1] = SPVAL
            this.t_ref2m_min_r[p - 1] = SPVAL
    if _elm_varpar.crop_prog:
        for p in range(begp, endp + 1):
            rbufslp[(p) - (begp)] = _f_min(this.t_ref2m_min[p - 1], this.t_ref2m_min_inst[p - 1])
            if (rbufslp[(p) - (begp)] > F_1PE30):
                rbufslp[(p) - (begp)] = SHR_CONST_TKFRZ
        raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        for p in range(begp, endp + 1):
            rbufslp[(p) - (begp)] = _f_min(this.t_ref2m_min[p - 1], this.t_ref2m_min_inst[p - 1])
            if (rbufslp[(p) - (begp)] > F_1PE30):
                rbufslp[(p) - (begp)] = SHR_CONST_TKFRZ
        raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        for p in range(begp, endp + 1):
            g = _veg.veg_pp.gridcell[p - 1]
            if ((ivt[p - 1] == _pftvarcon.nwcereal) or (ivt[p - 1] == _pftvarcon.nwcerealirrig)):
                if (((month == I_9) and (day == 1)) and (secs == _f_int(dtime))):
                    rbufslp[(p) - (begp)] = _accumulmod.accumresetval
                elif ((((month > I_8) or ((month < I_7) and (_gri.grc_pp.latdeg[g - 1] >= 0.0)))) or (((((month > I_3) and (month < I_10))) and (_gri.grc_pp.latdeg[g - 1] < 0.0)))):
                    rbufslp[(p) - (begp)] = ((_f_max(0.0, _f_min(F_26P, (this.t_ref2m[p - 1] - SHR_CONST_TKFRZ))) * dtime) / SHR_CONST_CDAY)
                else:
                    rbufslp[(p) - (begp)] = 0.0
            else:
                if (((month == 1) and (day == 1)) and (secs == _f_int(dtime))):
                    rbufslp[(p) - (begp)] = _accumulmod.accumresetval
                elif (((((month > I_3) and (month < I_10)) and (_gri.grc_pp.latdeg[g - 1] >= 0.0))) or (((((month > I_9) or (month < I_4))) and (_gri.grc_pp.latdeg[g - 1] < 0.0)))):
                    rbufslp[(p) - (begp)] = ((_f_max(0.0, _f_min(F_26P, (this.t_ref2m[p - 1] - SHR_CONST_TKFRZ))) * dtime) / SHR_CONST_CDAY)
                else:
                    rbufslp[(p) - (begp)] = 0.0
        raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        for p in range(begp, endp + 1):
            g = _veg.veg_pp.gridcell[p - 1]
            if (((month == 1) and (day == 1)) and (secs == _f_int(dtime))):
                rbufslp[(p) - (begp)] = _accumulmod.accumresetval
            elif (((((month > I_3) and (month < I_10)) and (_gri.grc_pp.latdeg[g - 1] >= 0.0))) or (((((month > I_9) or (month < I_4))) and (_gri.grc_pp.latdeg[g - 1] < 0.0)))):
                rbufslp[(p) - (begp)] = ((_f_max(0.0, _f_min(F_30P, (this.t_ref2m[p - 1] - ((SHR_CONST_TKFRZ + F_8P))))) * dtime) / SHR_CONST_CDAY)
            else:
                rbufslp[(p) - (begp)] = 0.0
        raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
        for p in range(begp, endp + 1):
            g = _veg.veg_pp.gridcell[p - 1]
            if (((month == 1) and (day == 1)) and (secs == _f_int(dtime))):
                rbufslp[(p) - (begp)] = _accumulmod.accumresetval
            elif (((((month > I_3) and (month < I_10)) and (_gri.grc_pp.latdeg[g - 1] >= 0.0))) or (((((month > I_9) or (month < I_4))) and (_gri.grc_pp.latdeg[g - 1] < 0.0)))):
                rbufslp[(p) - (begp)] = ((_f_max(0.0, _f_min(F_30P, (this.t_ref2m[p - 1] - ((SHR_CONST_TKFRZ + F_10P))))) * dtime) / SHR_CONST_CDAY)
            else:
                rbufslp[(p) - (begp)] = 0.0
        raise NotImplementedError('update_accum_field: procedure of a stubbed module, not ported')
        raise NotImplementedError('extract_accum_field: procedure of a stubbed module, not ported')
    rbufslp = None
    return

def veg_ws_init(this, begp, endp):
    """L1800-L1881 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    # B001 <- L1813-L1813
    this.h2ocan = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L1813-L1813
    this.h2ocan[:] = SPVAL
    # B003 <- L1814-L1814
    this.q_ref2m = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L1814-L1814
    this.q_ref2m[:] = SPVAL
    # B005 <- L1815-L1815
    this.rh_ref2m = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L1815-L1815
    this.rh_ref2m[:] = SPVAL
    # B007 <- L1816-L1816
    this.rh_ref2m_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L1816-L1816
    this.rh_ref2m_r[:] = SPVAL
    # B009 <- L1817-L1817
    this.rh_ref2m_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L1817-L1817
    this.rh_ref2m_u[:] = SPVAL
    # B011 <- L1818-L1818
    this.rh_af = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L1818-L1818
    this.rh_af[:] = SPVAL
    # B013 <- L1819-L1819
    this.fwet = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L1819-L1819
    this.fwet[:] = SPVAL
    # B015 <- L1820-L1820
    this.fdry = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L1820-L1820
    this.fdry[:] = SPVAL
    # B017 <- L1821-L1821
    this.begwb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L1821-L1821
    this.begwb[:] = SPVAL
    # B019 <- L1822-L1822
    this.endwb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L1822-L1822
    this.endwb[:] = SPVAL
    # B021 <- L1823-L1823
    this.errh2o = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L1823-L1823
    this.errh2o[:] = SPVAL
    # B023 <- L1828-L1828
    this.h2ocan[begp - 1:endp] = SPVAL
    # B024 <- L1829-L1831
    pass  # hist_addfld1d (infra stub)
    # B025 <- L1833-L1833
    this.q_ref2m[begp - 1:endp] = SPVAL
    # B026 <- L1834-L1836
    pass  # hist_addfld1d (infra stub)
    # B027 <- L1838-L1838
    this.rh_ref2m[begp - 1:endp] = SPVAL
    # B028 <- L1839-L1841
    pass  # hist_addfld1d (infra stub)
    # B029 <- L1843-L1843
    this.rh_ref2m_r[begp - 1:endp] = SPVAL
    # B030 <- L1844-L1846
    pass  # hist_addfld1d (infra stub)
    # B031 <- L1848-L1848
    this.rh_ref2m_u[begp - 1:endp] = SPVAL
    # B032 <- L1849-L1851
    pass  # hist_addfld1d (infra stub)
    # B033 <- L1853-L1853
    this.rh_af[begp - 1:endp] = SPVAL
    # B034 <- L1854-L1856
    pass  # hist_addfld1d (infra stub)
    # B035 <- L1858-L1863
    if _elm_varctl.use_cn:
        this.fwet[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B036 <- L1865-L1870
    if _elm_varctl.use_cn:
        this.fdry[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B037 <- L1875-L1879
    for p in range(begp, endp + 1):
        this.h2ocan[p - 1] = 0.0
        this.fwet[p - 1] = 0.0
        this.fdry[p - 1] = 0.0
    return

def veg_ws_restart(this, bounds, ncid, flag):
    """L1884-L1911 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L1901-L1904
    pass  # restartvar (infra stub)
    # B002 <- L1906-L1909
    pass  # restartvar (infra stub)
    return ncid

def veg_ws_clean(this):
    """L1914-L1920 subroutine (machine-translated)."""
    return

def veg_cs_init(this, begp, endp, carbon_type, ratio):
    """L1925-L2632 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    i = 0
    j = 0
    k = 0
    fp = 0
    num_special_veg = 0
    special_veg = np.zeros((endp - begp + 1,), dtype=np.int32)
    value_veg = 0.0
    # B001 <- L1944-L1978
    if (not _elm_varctl.use_fates):
        this.leafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc[:] = SPVAL
        this.leafc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_storage[:] = SPVAL
        this.leafc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_xfer[:] = SPVAL
        this.frootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc[:] = SPVAL
        this.frootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_storage[:] = SPVAL
        this.frootc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_xfer[:] = SPVAL
        this.livestemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc[:] = SPVAL
        this.livestemc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_storage[:] = SPVAL
        this.livestemc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_xfer[:] = SPVAL
        this.deadstemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadstemc[:] = SPVAL
        this.deadstemc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadstemc_storage[:] = SPVAL
        this.deadstemc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadstemc_xfer[:] = SPVAL
        this.livecrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc[:] = SPVAL
        this.livecrootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc_storage[:] = SPVAL
        this.livecrootc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc_xfer[:] = SPVAL
        this.deadcrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadcrootc[:] = SPVAL
        this.deadcrootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadcrootc_storage[:] = SPVAL
        this.deadcrootc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadcrootc_xfer[:] = SPVAL
        this.gresp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gresp_storage[:] = SPVAL
        this.gresp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gresp_xfer[:] = SPVAL
        this.cpool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool[:] = SPVAL
        this.xsmrpool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xsmrpool[:] = SPVAL
        this.ctrunc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.ctrunc[:] = SPVAL
        this.dispvegc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.dispvegc[:] = SPVAL
        this.storvegc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.storvegc[:] = SPVAL
        this.totvegc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.totvegc[:] = SPVAL
        this.totpftc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.totpftc[:] = SPVAL
        this.leafcmax = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafcmax[:] = SPVAL
        this.grainc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc[:] = SPVAL
        this.grainc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc_storage[:] = SPVAL
        this.grainc_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc_xfer[:] = SPVAL
        this.woodc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.woodc[:] = SPVAL
        this.totvegc_abg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.totvegc_abg[:] = SPVAL
    # B002 <- L1980-L1980
    this.begcb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B003 <- L1980-L1980
    this.begcb[:] = SPVAL
    # B004 <- L1981-L1981
    this.endcb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B005 <- L1981-L1981
    this.endcb[:] = SPVAL
    # B006 <- L1982-L1982
    this.errcb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B007 <- L1982-L1982
    this.errcb[:] = SPVAL
    # B008 <- L1983-L1983
    this.cropseedc_deficit = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B009 <- L1983-L1983
    this.cropseedc_deficit[:] = SPVAL
    # B010 <- L1984-L1984
    this.species = _new_derived()
    # B011 <- L1989-L2451
    if _elm_varctl.use_fates:
        pass
    elif (_fstr_eq(carbon_type, 'c12')):
        this.leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xsmrpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if _elm_varpar.crop_prog:
            this.grainc[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.cropseedc_deficit[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.ctrunc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.woodc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dispvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totpftc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totvegc_abg[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c13')):
        this.leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xsmrpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ctrunc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dispvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totpftc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if _elm_varctl.use_crop:
            this.grainc[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.cropseedc_deficit[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c14')):
        this.leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xsmrpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ctrunc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dispvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totvegc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totpftc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if _elm_varctl.use_crop:
            this.grainc[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.cropseedc_deficit[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
    # B012 <- L2458-L2458
    this.species = _speciesmod.species_from_string(carbon_type)
    # B013 <- L2460-L2630
    if (not _elm_varctl.use_fates):
        for p in range(begp, endp + 1):
            this.leafcmax[p - 1] = 0.0
            l = _veg.veg_pp.landunit[p - 1]
            if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
                if (_veg.veg_pp.itype[p - 1] == _pftvarcon.noveg):
                    this.leafc[p - 1] = 0.0
                    this.leafc_storage[p - 1] = 0.0
                else:
                    if (_vege.veg_vp.evergreen[(_veg.veg_pp.itype[p - 1]) - (0)] == 1.0):
                        this.leafc[p - 1] = (1.0 * ratio)
                        this.leafc_storage[p - 1] = 0.0
                    elif _pftvarcon.iscft[(_veg.veg_pp.itype[p - 1]) - (0)]:
                        this.leafc[p - 1] = 0.0
                        this.leafc_storage[p - 1] = 0.0
                    else:
                        this.leafc[p - 1] = 0.0
                        this.leafc_storage[p - 1] = (1.0 * ratio)
                this.leafc_xfer[p - 1] = 0.0
                this.frootc[p - 1] = 0.0
                this.frootc_storage[p - 1] = 0.0
                this.frootc_xfer[p - 1] = 0.0
                this.livestemc[p - 1] = 0.0
                this.livestemc_storage[p - 1] = 0.0
                this.livestemc_xfer[p - 1] = 0.0
                if (_vege.veg_vp.woody[(_veg.veg_pp.itype[p - 1]) - (0)] >= 1.0):
                    this.deadstemc[p - 1] = (F_0P1 * ratio)
                else:
                    this.deadstemc[p - 1] = 0.0
                this.deadstemc_storage[p - 1] = 0.0
                this.deadstemc_xfer[p - 1] = 0.0
                if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
                    if (_veg.veg_pp.itype[p - 1] != _pftvarcon.noveg):
                        if (_vege.veg_vp.evergreen[(_veg.veg_pp.itype[p - 1]) - (0)] == 1.0):
                            this.leafc[p - 1] = (F_20P * ratio)
                            this.leafc_storage[p - 1] = 0.0
                            this.frootc[p - 1] = (F_20P * ratio)
                            this.frootc_storage[p - 1] = 0.0
                        else:
                            this.leafc[p - 1] = 0.0
                            this.leafc_storage[p - 1] = (F_20P * ratio)
                            this.frootc[p - 1] = 0.0
                            this.frootc_storage[p - 1] = (F_20P * ratio)
                this.livecrootc[p - 1] = 0.0
                this.livecrootc_storage[p - 1] = 0.0
                this.livecrootc_xfer[p - 1] = 0.0
                this.deadcrootc[p - 1] = 0.0
                this.deadcrootc_storage[p - 1] = 0.0
                this.deadcrootc_xfer[p - 1] = 0.0
                this.gresp_storage[p - 1] = 0.0
                this.gresp_xfer[p - 1] = 0.0
                this.cpool[p - 1] = 0.0
                this.xsmrpool[p - 1] = 0.0
                this.ctrunc[p - 1] = 0.0
                this.dispvegc[p - 1] = 0.0
                this.storvegc[p - 1] = 0.0
                this.totpftc[p - 1] = 0.0
                this.woodc[p - 1] = 0.0
                if _elm_varpar.crop_prog:
                    this.grainc[p - 1] = 0.0
                    this.grainc_storage[p - 1] = 0.0
                    this.grainc_xfer[p - 1] = 0.0
                this.cropseedc_deficit[p - 1] = 0.0
                this.totvegc[p - 1] = ((((((((((((((((((((this.leafc[p - 1] + this.leafc_storage[p - 1]) + this.leafc_xfer[p - 1]) + this.frootc[p - 1]) + this.frootc_storage[p - 1]) + this.frootc_xfer[p - 1]) + this.livestemc[p - 1]) + this.livestemc_storage[p - 1]) + this.livestemc_xfer[p - 1]) + this.deadstemc[p - 1]) + this.deadstemc_storage[p - 1]) + this.deadstemc_xfer[p - 1]) + this.livecrootc[p - 1]) + this.livecrootc_storage[p - 1]) + this.livecrootc_xfer[p - 1]) + this.deadcrootc[p - 1]) + this.deadcrootc_storage[p - 1]) + this.deadcrootc_xfer[p - 1]) + this.gresp_storage[p - 1]) + this.gresp_xfer[p - 1]) + this.cpool[p - 1])
                if _elm_varpar.crop_prog:
                    this.totvegc[p - 1] = (((this.totvegc[p - 1] + this.grainc[p - 1]) + this.grainc_storage[p - 1]) + this.grainc_xfer[p - 1])
        num_special_veg = 0
        for p in range(begp, endp + 1):
            l = _veg.veg_pp.landunit[p - 1]
            if _land.lun_pp.ifspecial[l - 1]:
                num_special_veg = (num_special_veg + 1)
                special_veg[num_special_veg - 1] = p
        value_veg = 0.0
        for fp in range(1, num_special_veg + 1):
            p = special_veg[fp - 1]
            this.leafc[p - 1] = value_veg
            this.leafc_storage[p - 1] = value_veg
            this.leafc_xfer[p - 1] = value_veg
            this.frootc[p - 1] = value_veg
            this.frootc_storage[p - 1] = value_veg
            this.frootc_xfer[p - 1] = value_veg
            this.livestemc[p - 1] = value_veg
            this.livestemc_storage[p - 1] = value_veg
            this.livestemc_xfer[p - 1] = value_veg
            this.deadstemc[p - 1] = value_veg
            this.deadstemc_storage[p - 1] = value_veg
            this.deadstemc_xfer[p - 1] = value_veg
            this.livecrootc[p - 1] = value_veg
            this.livecrootc_storage[p - 1] = value_veg
            this.livecrootc_xfer[p - 1] = value_veg
            this.deadcrootc[p - 1] = value_veg
            this.deadcrootc_storage[p - 1] = value_veg
            this.deadcrootc_xfer[p - 1] = value_veg
            this.gresp_storage[p - 1] = value_veg
            this.gresp_xfer[p - 1] = value_veg
            this.cpool[p - 1] = value_veg
            this.xsmrpool[p - 1] = value_veg
            this.ctrunc[p - 1] = value_veg
            this.dispvegc[p - 1] = value_veg
            this.storvegc[p - 1] = value_veg
            this.totvegc[p - 1] = value_veg
            this.totpftc[p - 1] = value_veg
            this.woodc[p - 1] = value_veg
            this.totvegc_abg[p - 1] = value_veg
            if _elm_varpar.crop_prog:
                this.grainc[p - 1] = value_veg
                this.grainc_storage[p - 1] = value_veg
                this.grainc_xfer[p - 1] = value_veg
                this.cropseedc_deficit[p - 1] = value_veg
    return

def veg_cs_restart(this, bounds, ncid, flag, carbon_type, cnstate_vars, c12_veg_cs=None):
    """L2635-L3535 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    varname = ''
    i = 0
    l = 0
    c = 0
    p = 0
    c3_del13c = 0.0
    c4_del13c = 0.0
    c3_r1 = 0.0
    c4_r1 = 0.0
    c3_r2 = 0.0
    c4_r2 = 0.0
    m_veg = 0.0
    idata = 0
    exit_spinup = False  # declared initializer
    enter_spinup = False  # declared initializer
    restart_file_spinup_state = 0
    decomp_cascade_state = 0
    restart_file_decomp_cascade_state = 0
    # B001 <- L2669-L2674
    if ((_fstr_eq(carbon_type, 'c13')) or (_fstr_eq(carbon_type, 'c14'))):
        if (not (c12_veg_cs is not None)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B002 <- L2676-L3472
    if (not _elm_varctl.use_fates):
        if (_fstr_eq(carbon_type, 'c12')):
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
            if _elm_varpar.crop_prog:
                pass  # restartvar (infra stub)
                pass  # restartvar (infra stub)
                pass  # restartvar (infra stub)
                pass  # restartvar (infra stub)
        if (_fstr_eq(carbon_type, 'c13')):
            if ((not _elm_time_manager.is_restart()) and (_elm_time_manager.get_nstep() == 1)):
                c3_del13c = (-F_28P)
                c4_del13c = (-F_13P)
                c3_r1 = (SHR_CONST_PDB + ((((c3_del13c * SHR_CONST_PDB)) / F_1000P)))
                c3_r2 = (c3_r1 / ((1.0 + c3_r1)))
                c4_r1 = (SHR_CONST_PDB + ((((c4_del13c * SHR_CONST_PDB)) / F_1000P)))
                c4_r2 = (c4_r1 / ((1.0 + c4_r1)))
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.grainc[i - 1] = (c12_veg_cs.grainc[i - 1] * c3_r2)
                        this.grainc_storage[i - 1] = (c12_veg_cs.grainc_storage[i - 1] * c3_r2)
                        this.grainc_xfer[i - 1] = (c12_veg_cs.grainc_xfer[i - 1] * c3_r2)
                        this.dispvegc[i - 1] = (c12_veg_cs.dispvegc[i - 1] * c3_r2)
                        this.storvegc[i - 1] = (c12_veg_cs.storvegc[i - 1] * c3_r2)
                        this.totvegc[i - 1] = (c12_veg_cs.totvegc[i - 1] * c3_r2)
                        this.totpftc[i - 1] = (c12_veg_cs.totpftc[i - 1] * c3_r2)
                        this.woodc[i - 1] = (c12_veg_cs.woodc[i - 1] * c3_r2)
                    else:
                        this.grainc[i - 1] = (c12_veg_cs.grainc[i - 1] * c4_r2)
                        this.grainc_storage[i - 1] = (c12_veg_cs.grainc_storage[i - 1] * c4_r2)
                        this.grainc_xfer[i - 1] = (c12_veg_cs.grainc_xfer[i - 1] * c4_r2)
                        this.dispvegc[i - 1] = (c12_veg_cs.dispvegc[i - 1] * c4_r2)
                        this.storvegc[i - 1] = (c12_veg_cs.storvegc[i - 1] * c4_r2)
                        this.totvegc[i - 1] = (c12_veg_cs.totvegc[i - 1] * c4_r2)
                        this.totpftc[i - 1] = (c12_veg_cs.totpftc[i - 1] * c4_r2)
                        this.woodc[i - 1] = (c12_veg_cs.woodc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.leafc[i - 1] = (c12_veg_cs.leafc[i - 1] * c3_r2)
                    else:
                        this.leafc[i - 1] = (c12_veg_cs.leafc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.leafc_storage[i - 1] = (c12_veg_cs.leafc_storage[i - 1] * c3_r2)
                    else:
                        this.leafc_storage[i - 1] = (c12_veg_cs.leafc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.leafc_xfer[i - 1] = (c12_veg_cs.leafc_xfer[i - 1] * c3_r2)
                    else:
                        this.leafc_xfer[i - 1] = (c12_veg_cs.leafc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.frootc[i - 1] = (c12_veg_cs.frootc[i - 1] * c3_r2)
                    else:
                        this.frootc[i - 1] = (c12_veg_cs.frootc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.frootc_storage[i - 1] = (c12_veg_cs.frootc_storage[i - 1] * c3_r2)
                    else:
                        this.frootc_storage[i - 1] = (c12_veg_cs.frootc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.frootc_xfer[i - 1] = (c12_veg_cs.frootc_xfer[i - 1] * c3_r2)
                    else:
                        this.frootc_xfer[i - 1] = (c12_veg_cs.frootc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livestemc[i - 1] = (c12_veg_cs.livestemc[i - 1] * c3_r2)
                    else:
                        this.livestemc[i - 1] = (c12_veg_cs.livestemc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livestemc_storage[i - 1] = (c12_veg_cs.livestemc_storage[i - 1] * c3_r2)
                    else:
                        this.livestemc_storage[i - 1] = (c12_veg_cs.livestemc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livestemc_xfer[i - 1] = (c12_veg_cs.livestemc_xfer[i - 1] * c3_r2)
                    else:
                        this.livestemc_xfer[i - 1] = (c12_veg_cs.livestemc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadstemc[i - 1] = (c12_veg_cs.deadstemc[i - 1] * c3_r2)
                    else:
                        this.deadstemc[i - 1] = (c12_veg_cs.deadstemc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadstemc_storage[i - 1] = (c12_veg_cs.deadstemc_storage[i - 1] * c3_r2)
                    else:
                        this.deadstemc_storage[i - 1] = (c12_veg_cs.deadstemc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadstemc_xfer[i - 1] = (c12_veg_cs.deadstemc_xfer[i - 1] * c3_r2)
                    else:
                        this.deadstemc_xfer[i - 1] = (c12_veg_cs.deadstemc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livecrootc[i - 1] = (c12_veg_cs.livecrootc[i - 1] * c3_r2)
                    else:
                        this.livecrootc[i - 1] = (c12_veg_cs.livecrootc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livecrootc_storage[i - 1] = (c12_veg_cs.livecrootc_storage[i - 1] * c3_r2)
                    else:
                        this.livecrootc_storage[i - 1] = (c12_veg_cs.livecrootc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.livecrootc_xfer[i - 1] = (c12_veg_cs.livecrootc_xfer[i - 1] * c3_r2)
                    else:
                        this.livecrootc_xfer[i - 1] = (c12_veg_cs.livecrootc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadcrootc[i - 1] = (c12_veg_cs.deadcrootc[i - 1] * c3_r2)
                    else:
                        this.deadcrootc[i - 1] = (c12_veg_cs.deadcrootc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadcrootc_storage[i - 1] = (c12_veg_cs.deadcrootc_storage[i - 1] * c3_r2)
                    else:
                        this.deadcrootc_storage[i - 1] = (c12_veg_cs.deadcrootc_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.deadcrootc_xfer[i - 1] = (c12_veg_cs.deadcrootc_xfer[i - 1] * c3_r2)
                    else:
                        this.deadcrootc_xfer[i - 1] = (c12_veg_cs.deadcrootc_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.gresp_storage[i - 1] = (c12_veg_cs.gresp_storage[i - 1] * c3_r2)
                    else:
                        this.gresp_storage[i - 1] = (c12_veg_cs.gresp_storage[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.gresp_xfer[i - 1] = (c12_veg_cs.gresp_xfer[i - 1] * c3_r2)
                    else:
                        this.gresp_xfer[i - 1] = (c12_veg_cs.gresp_xfer[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.cpool[i - 1] = (c12_veg_cs.cpool[i - 1] * c3_r2)
                    else:
                        this.cpool[i - 1] = (c12_veg_cs.cpool[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.xsmrpool[i - 1] = (c12_veg_cs.xsmrpool[i - 1] * c3_r2)
                    else:
                        this.xsmrpool[i - 1] = (c12_veg_cs.xsmrpool[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.ctrunc[i - 1] = (c12_veg_cs.ctrunc[i - 1] * c3_r2)
                    else:
                        this.ctrunc[i - 1] = (c12_veg_cs.ctrunc[i - 1] * c4_r2)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if (_vege.veg_vp.c3psn[(_veg.veg_pp.itype[i - 1]) - (0)] == 1.0):
                        this.totvegc[i - 1] = (c12_veg_cs.totvegc[i - 1] * c3_r2)
                    else:
                        this.totvegc[i - 1] = (c12_veg_cs.totvegc[i - 1] * c4_r2)
        if (_fstr_eq(carbon_type, 'c14')):
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.leafc[i - 1] != SPVAL) and (not np.isnan(this.leafc[i - 1]))):
                        this.leafc[i - 1] = (c12_veg_cs.leafc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.leafc_storage[i - 1] != SPVAL) and (not np.isnan(this.leafc_storage[i - 1]))):
                        this.leafc_storage[i - 1] = (c12_veg_cs.leafc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.leafc_xfer[i - 1] != SPVAL) and (not np.isnan(this.leafc_xfer[i - 1]))):
                        this.leafc_xfer[i - 1] = (c12_veg_cs.leafc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.frootc[i - 1] != SPVAL) and (not np.isnan(this.frootc[i - 1]))):
                        this.frootc[i - 1] = (c12_veg_cs.frootc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.frootc_storage[i - 1] != SPVAL) and (not np.isnan(this.frootc_storage[i - 1]))):
                        this.frootc_storage[i - 1] = (c12_veg_cs.frootc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.frootc_xfer[i - 1] != SPVAL) and (not np.isnan(this.frootc_xfer[i - 1]))):
                        this.frootc_xfer[i - 1] = (c12_veg_cs.frootc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livestemc[i - 1] != SPVAL) and (not np.isnan(this.livestemc[i - 1]))):
                        this.livestemc[i - 1] = (c12_veg_cs.livestemc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livestemc_storage[i - 1] != SPVAL) and (not np.isnan(this.livestemc_storage[i - 1]))):
                        this.livestemc_storage[i - 1] = (c12_veg_cs.livestemc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livestemc_xfer[i - 1] != SPVAL) and (not np.isnan(this.livestemc_xfer[i - 1]))):
                        this.livestemc_xfer[i - 1] = (c12_veg_cs.livestemc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadstemc[i - 1] != SPVAL) and (not np.isnan(this.deadstemc[i - 1]))):
                        this.deadstemc[i - 1] = (c12_veg_cs.deadstemc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadstemc_storage[i - 1] != SPVAL) and (not np.isnan(this.deadstemc_storage[i - 1]))):
                        this.deadstemc_storage[i - 1] = (c12_veg_cs.deadstemc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadstemc_xfer[i - 1] != SPVAL) and (not np.isnan(this.deadstemc_xfer[i - 1]))):
                        this.deadstemc_xfer[i - 1] = (c12_veg_cs.deadstemc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livecrootc[i - 1] != SPVAL) and (not np.isnan(this.livecrootc[i - 1]))):
                        this.livecrootc[i - 1] = (c12_veg_cs.livecrootc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livecrootc_storage[i - 1] != SPVAL) and (not np.isnan(this.livecrootc_storage[i - 1]))):
                        this.livecrootc_storage[i - 1] = (c12_veg_cs.livecrootc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.livecrootc_xfer[i - 1] != SPVAL) and (not np.isnan(this.livecrootc_xfer[i - 1]))):
                        this.livecrootc_xfer[i - 1] = (c12_veg_cs.livecrootc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadcrootc[i - 1] != SPVAL) and (not np.isnan(this.deadcrootc[i - 1]))):
                        this.deadcrootc[i - 1] = (c12_veg_cs.deadcrootc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadcrootc_storage[i - 1] != SPVAL) and (not np.isnan(this.deadcrootc_storage[i - 1]))):
                        this.deadcrootc_storage[i - 1] = (c12_veg_cs.deadcrootc_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.deadcrootc_xfer[i - 1] != SPVAL) and (not np.isnan(this.deadcrootc_xfer[i - 1]))):
                        this.deadcrootc_xfer[i - 1] = (c12_veg_cs.deadcrootc_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.gresp_storage[i - 1] != SPVAL) and (not np.isnan(this.gresp_storage[i - 1]))):
                        this.gresp_storage[i - 1] = (c12_veg_cs.gresp_storage[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.gresp_xfer[i - 1] != SPVAL) and (not np.isnan(this.gresp_xfer[i - 1]))):
                        this.gresp_xfer[i - 1] = (c12_veg_cs.gresp_xfer[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.cpool[i - 1] != SPVAL) and (not np.isnan(this.cpool[i - 1]))):
                        this.cpool[i - 1] = (c12_veg_cs.cpool[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.xsmrpool[i - 1] != SPVAL) and (not np.isnan(this.xsmrpool[i - 1]))):
                        this.xsmrpool[i - 1] = (c12_veg_cs.xsmrpool[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.ctrunc[i - 1] != SPVAL) and (not np.isnan(this.ctrunc[i - 1]))):
                        this.ctrunc[i - 1] = (c12_veg_cs.ctrunc[i - 1] * _elm_varcon.c14ratio)
            pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begp, bounds.endp + 1):
                    if ((this.totvegc[i - 1] != SPVAL) and (not np.isnan(this.totvegc[i - 1]))):
                        this.totvegc[i - 1] = (c12_veg_cs.totvegc[i - 1] * _elm_varcon.c14ratio)
    # B003 <- L3479-L3533
    if ((_fstr_eq(carbon_type, 'c12')) or (_fstr_eq(carbon_type, 'c14'))):
        if (_fstr_eq(flag, 'read')):
            pass  # restartvar (infra stub)
            if readvar:
                restart_file_spinup_state = idata
            else:
                restart_file_spinup_state = _elm_varctl.spinup_state
                if _spmdmod.masterproc:
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
        if ((_fstr_eq(flag, 'read')) and (_elm_varctl.spinup_state != restart_file_spinup_state)):
            if ((_elm_varctl.spinup_state == 0) and (restart_file_spinup_state == 1)):
                if _spmdmod.masterproc:
                    pass  # write(iulog,...) log — no dataflow
                exit_spinup = True
            elif ((_elm_varctl.spinup_state == 1) and (restart_file_spinup_state == 0)):
                if _spmdmod.masterproc:
                    pass  # write(iulog,...) log — no dataflow
                enter_spinup = True
            else:
                raise RuntimeError('endrun')  # endrun (infra stub)
            if (_elm_time_manager.get_nstep() >= 2):
                raise RuntimeError('endrun')  # endrun (infra stub)
            for i in range(bounds.begp, bounds.endp + 1):
                if exit_spinup:
                    m_veg = _elm_varctl.spinup_mortality_factor
                elif enter_spinup:
                    m_veg = (1.0 / _elm_varctl.spinup_mortality_factor)
                this.deadstemc[i - 1] = (this.deadstemc[i - 1] * m_veg)
                this.deadcrootc[i - 1] = (this.deadcrootc[i - 1] * m_veg)
    return ncid

def veg_cs_summary(this, bounds, num_soilc, filter_soilc, num_soilp, filter_soilp, col_cs):
    """L3538-L3661 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    p = 0
    fp = 0
    maxdepth = 0.0
    # B001 <- L3558-L3659 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_cs

def veg_cs_zerodwt(this, bounds):
    """L3664-L3683 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    # B001 <- L3677-L3681
    for p in range(bounds.begp, bounds.endp + 1):
        this.dispvegc[p - 1] = 0.0
        this.storvegc[p - 1] = 0.0
        this.totpftc[p - 1] = 0.0
    return

def veg_cs_clean(this):
    """L3685-L3691 subroutine (machine-translated)."""
    return

def veg_ns_init(this, begp, endp, veg_cs):
    """L3696-L4019 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fp = 0
    l = 0
    c = 0
    p = 0
    num_special_veg = 0
    special_veg = np.zeros((endp - begp + 1,), dtype=np.int32)
    # B001 <- L3712-L3712
    this.leafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L3712-L3712
    this.leafn[:] = SPVAL
    # B003 <- L3713-L3713
    this.leafn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L3713-L3713
    this.leafn_storage[:] = SPVAL
    # B005 <- L3714-L3714
    this.leafn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L3714-L3714
    this.leafn_xfer[:] = SPVAL
    # B007 <- L3715-L3715
    this.frootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L3715-L3715
    this.frootn[:] = SPVAL
    # B009 <- L3716-L3716
    this.frootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L3716-L3716
    this.frootn_storage[:] = SPVAL
    # B011 <- L3717-L3717
    this.frootn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L3717-L3717
    this.frootn_xfer[:] = SPVAL
    # B013 <- L3718-L3718
    this.livestemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L3718-L3718
    this.livestemn[:] = SPVAL
    # B015 <- L3719-L3719
    this.livestemn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L3719-L3719
    this.livestemn_storage[:] = SPVAL
    # B017 <- L3720-L3720
    this.livestemn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L3720-L3720
    this.livestemn_xfer[:] = SPVAL
    # B019 <- L3721-L3721
    this.deadstemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L3721-L3721
    this.deadstemn[:] = SPVAL
    # B021 <- L3722-L3722
    this.deadstemn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L3722-L3722
    this.deadstemn_storage[:] = SPVAL
    # B023 <- L3723-L3723
    this.deadstemn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L3723-L3723
    this.deadstemn_xfer[:] = SPVAL
    # B025 <- L3724-L3724
    this.livecrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L3724-L3724
    this.livecrootn[:] = SPVAL
    # B027 <- L3725-L3725
    this.livecrootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L3725-L3725
    this.livecrootn_storage[:] = SPVAL
    # B029 <- L3726-L3726
    this.livecrootn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L3726-L3726
    this.livecrootn_xfer[:] = SPVAL
    # B031 <- L3727-L3727
    this.deadcrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L3727-L3727
    this.deadcrootn[:] = SPVAL
    # B033 <- L3728-L3728
    this.deadcrootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L3728-L3728
    this.deadcrootn_storage[:] = SPVAL
    # B035 <- L3729-L3729
    this.deadcrootn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L3729-L3729
    this.deadcrootn_xfer[:] = SPVAL
    # B037 <- L3730-L3730
    this.retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L3730-L3730
    this.retransn[:] = SPVAL
    # B039 <- L3731-L3731
    this.npool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L3731-L3731
    this.npool[:] = SPVAL
    # B041 <- L3732-L3732
    this.ntrunc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L3732-L3732
    this.ntrunc[:] = SPVAL
    # B043 <- L3733-L3733
    this.plant_n_buffer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L3733-L3733
    this.plant_n_buffer[:] = SPVAL
    # B045 <- L3734-L3734
    this.grainn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L3734-L3734
    this.grainn[:] = SPVAL
    # B047 <- L3735-L3735
    this.grainn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L3735-L3735
    this.grainn_storage[:] = SPVAL
    # B049 <- L3736-L3736
    this.grainn_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L3736-L3736
    this.grainn_xfer[:] = SPVAL
    # B051 <- L3737-L3737
    this.cropseedn_deficit = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L3737-L3737
    this.cropseedn_deficit[:] = SPVAL
    # B053 <- L3738-L3738
    this.dispvegn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L3738-L3738
    this.dispvegn[:] = SPVAL
    # B055 <- L3739-L3739
    this.storvegn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L3739-L3739
    this.storvegn[:] = SPVAL
    # B057 <- L3740-L3740
    this.totvegn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L3740-L3740
    this.totvegn[:] = SPVAL
    # B059 <- L3741-L3741
    this.totpftn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B060 <- L3741-L3741
    this.totpftn[:] = SPVAL
    # B061 <- L3742-L3742
    this.begnb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L3742-L3742
    this.begnb[:] = SPVAL
    # B063 <- L3743-L3743
    this.endnb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L3743-L3743
    this.endnb[:] = SPVAL
    # B065 <- L3744-L3744
    this.errnb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L3744-L3744
    this.errnb[:] = SPVAL
    # B067 <- L3745-L3745
    this.npimbalance = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L3745-L3745
    this.npimbalance[:] = SPVAL
    # B069 <- L3746-L3746
    this.pnup_pfrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L3746-L3746
    this.pnup_pfrootc[:] = SPVAL
    # B071 <- L3747-L3747
    this.ppup_pfrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B072 <- L3747-L3747
    this.ppup_pfrootc[:] = SPVAL
    # B073 <- L3748-L3748
    this.ptlai_pleafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L3748-L3748
    this.ptlai_pleafc[:] = SPVAL
    # B075 <- L3749-L3749
    this.ppsnsun_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B076 <- L3749-L3749
    this.ppsnsun_ptlai[:] = SPVAL
    # B077 <- L3750-L3750
    this.ppsnsun_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L3750-L3750
    this.ppsnsun_pleafn[:] = SPVAL
    # B079 <- L3751-L3751
    this.ppsnsun_pleafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B080 <- L3751-L3751
    this.ppsnsun_pleafp[:] = SPVAL
    # B081 <- L3752-L3752
    this.plmrsun_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B082 <- L3752-L3752
    this.plmrsun_ptlai[:] = SPVAL
    # B083 <- L3753-L3753
    this.plmrsun_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B084 <- L3753-L3753
    this.plmrsun_pleafn[:] = SPVAL
    # B085 <- L3754-L3754
    this.plaisun_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B086 <- L3754-L3754
    this.plaisun_ptlai[:] = SPVAL
    # B087 <- L3755-L3755
    this.ppsnsha_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B088 <- L3755-L3755
    this.ppsnsha_ptlai[:] = SPVAL
    # B089 <- L3756-L3756
    this.ppsnsha_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B090 <- L3756-L3756
    this.ppsnsha_pleafn[:] = SPVAL
    # B091 <- L3757-L3757
    this.ppsnsha_pleafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B092 <- L3757-L3757
    this.ppsnsha_pleafp[:] = SPVAL
    # B093 <- L3758-L3758
    this.plmrsha_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B094 <- L3758-L3758
    this.plmrsha_ptlai[:] = SPVAL
    # B095 <- L3759-L3759
    this.plmrsha_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B096 <- L3759-L3759
    this.plmrsha_pleafn[:] = SPVAL
    # B097 <- L3760-L3760
    this.plaisha_ptlai = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B098 <- L3760-L3760
    this.plaisha_ptlai[:] = SPVAL
    # B099 <- L3761-L3761
    this.benefit_pgpp_pleafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B100 <- L3761-L3761
    this.benefit_pgpp_pleafc[:] = SPVAL
    # B101 <- L3762-L3762
    this.benefit_pgpp_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B102 <- L3762-L3762
    this.benefit_pgpp_pleafn[:] = SPVAL
    # B103 <- L3763-L3763
    this.benefit_pgpp_pleafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B104 <- L3763-L3763
    this.benefit_pgpp_pleafp[:] = SPVAL
    # B105 <- L3764-L3764
    this.cost_pgpp_pfrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B106 <- L3764-L3764
    this.cost_pgpp_pfrootc[:] = SPVAL
    # B107 <- L3765-L3765
    this.cost_plmr_pleafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B108 <- L3765-L3765
    this.cost_plmr_pleafc[:] = SPVAL
    # B109 <- L3766-L3766
    this.cost_plmr_pleafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B110 <- L3766-L3766
    this.cost_plmr_pleafn[:] = SPVAL
    # B111 <- L3767-L3767
    this.ppsn_ptlai_z = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B112 <- L3767-L3767
    this.ppsn_ptlai_z[:, :] = SPVAL
    # B113 <- L3768-L3768
    this.ppsn_pleafn_z = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B114 <- L3768-L3768
    this.ppsn_pleafn_z[:, :] = SPVAL
    # B115 <- L3769-L3769
    this.ppsn_pleafp_z = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B116 <- L3769-L3769
    this.ppsn_pleafp_z[:, :] = SPVAL
    # B117 <- L3770-L3770
    this.ppsn_ptlai_z_vcmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B118 <- L3770-L3770
    this.ppsn_ptlai_z_vcmax[:, :] = SPVAL
    # B119 <- L3771-L3771
    this.ppsn_pleafn_z_vcmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B120 <- L3771-L3771
    this.ppsn_pleafn_z_vcmax[:, :] = SPVAL
    # B121 <- L3772-L3772
    this.ppsn_pleafp_z_vcmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B122 <- L3772-L3772
    this.ppsn_pleafp_z_vcmax[:, :] = SPVAL
    # B123 <- L3773-L3773
    this.ppsn_ptlai_z_jmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B124 <- L3773-L3773
    this.ppsn_ptlai_z_jmax[:, :] = SPVAL
    # B125 <- L3774-L3774
    this.ppsn_pleafn_z_jmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B126 <- L3774-L3774
    this.ppsn_pleafn_z_jmax[:, :] = SPVAL
    # B127 <- L3775-L3775
    this.ppsn_pleafp_z_jmax = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B128 <- L3775-L3775
    this.ppsn_pleafp_z_jmax[:, :] = SPVAL
    # B129 <- L3776-L3776
    this.ppsn_ptlai_z_tpu = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B130 <- L3776-L3776
    this.ppsn_ptlai_z_tpu[:, :] = SPVAL
    # B131 <- L3777-L3777
    this.ppsn_pleafn_z_tpu = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B132 <- L3777-L3777
    this.ppsn_pleafn_z_tpu[:, :] = SPVAL
    # B133 <- L3778-L3778
    this.ppsn_pleafp_z_tpu = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B134 <- L3778-L3778
    this.ppsn_pleafp_z_tpu[:, :] = SPVAL
    # B135 <- L3779-L3779
    this.plmr_ptlai_z = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B136 <- L3779-L3779
    this.plmr_ptlai_z[:, :] = SPVAL
    # B137 <- L3780-L3780
    this.plmr_pleafn_z = np.zeros(((endp) - (begp) + 1, NLEVCAN), dtype=np.float64)
    # B138 <- L3780-L3780
    this.plmr_pleafn_z[:, :] = SPVAL
    # B139 <- L3785-L3795
    if _elm_varpar.crop_prog:
        this.grainn[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cropseedn_deficit[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B140 <- L3797-L3797
    this.leafn[begp - 1:endp] = SPVAL
    # B141 <- L3798-L3800
    pass  # hist_addfld1d (infra stub)
    # B142 <- L3802-L3802
    this.leafn_storage[begp - 1:endp] = SPVAL
    # B143 <- L3803-L3805
    pass  # hist_addfld1d (infra stub)
    # B144 <- L3807-L3807
    this.leafn_xfer[begp - 1:endp] = SPVAL
    # B145 <- L3808-L3810
    pass  # hist_addfld1d (infra stub)
    # B146 <- L3812-L3812
    this.frootn[begp - 1:endp] = SPVAL
    # B147 <- L3813-L3815
    pass  # hist_addfld1d (infra stub)
    # B148 <- L3817-L3817
    this.frootn_storage[begp - 1:endp] = SPVAL
    # B149 <- L3818-L3820
    pass  # hist_addfld1d (infra stub)
    # B150 <- L3822-L3822
    this.frootn_xfer[begp - 1:endp] = SPVAL
    # B151 <- L3823-L3825
    pass  # hist_addfld1d (infra stub)
    # B152 <- L3827-L3827
    this.livestemn[begp - 1:endp] = SPVAL
    # B153 <- L3828-L3830
    pass  # hist_addfld1d (infra stub)
    # B154 <- L3832-L3832
    this.livestemn_storage[begp - 1:endp] = SPVAL
    # B155 <- L3833-L3835
    pass  # hist_addfld1d (infra stub)
    # B156 <- L3837-L3837
    this.livestemn_xfer[begp - 1:endp] = SPVAL
    # B157 <- L3838-L3840
    pass  # hist_addfld1d (infra stub)
    # B158 <- L3842-L3842
    this.deadstemn[begp - 1:endp] = SPVAL
    # B159 <- L3843-L3845
    pass  # hist_addfld1d (infra stub)
    # B160 <- L3847-L3847
    this.deadstemn_storage[begp - 1:endp] = SPVAL
    # B161 <- L3848-L3850
    pass  # hist_addfld1d (infra stub)
    # B162 <- L3852-L3852
    this.deadstemn_xfer[begp - 1:endp] = SPVAL
    # B163 <- L3853-L3855
    pass  # hist_addfld1d (infra stub)
    # B164 <- L3857-L3857
    this.livecrootn[begp - 1:endp] = SPVAL
    # B165 <- L3858-L3860
    pass  # hist_addfld1d (infra stub)
    # B166 <- L3862-L3862
    this.livecrootn_storage[begp - 1:endp] = SPVAL
    # B167 <- L3863-L3865
    pass  # hist_addfld1d (infra stub)
    # B168 <- L3867-L3867
    this.livecrootn_xfer[begp - 1:endp] = SPVAL
    # B169 <- L3868-L3870
    pass  # hist_addfld1d (infra stub)
    # B170 <- L3872-L3872
    this.deadcrootn[begp - 1:endp] = SPVAL
    # B171 <- L3873-L3875
    pass  # hist_addfld1d (infra stub)
    # B172 <- L3877-L3877
    this.deadcrootn_storage[begp - 1:endp] = SPVAL
    # B173 <- L3878-L3880
    pass  # hist_addfld1d (infra stub)
    # B174 <- L3882-L3882
    this.deadcrootn_xfer[begp - 1:endp] = SPVAL
    # B175 <- L3883-L3885
    pass  # hist_addfld1d (infra stub)
    # B176 <- L3887-L3887
    this.retransn[begp - 1:endp] = SPVAL
    # B177 <- L3888-L3890
    pass  # hist_addfld1d (infra stub)
    # B178 <- L3892-L3892
    this.npool[begp - 1:endp] = SPVAL
    # B179 <- L3893-L3895
    pass  # hist_addfld1d (infra stub)
    # B180 <- L3897-L3897
    this.ntrunc[begp - 1:endp] = SPVAL
    # B181 <- L3898-L3900
    pass  # hist_addfld1d (infra stub)
    # B182 <- L3902-L3902
    this.dispvegn[begp - 1:endp] = SPVAL
    # B183 <- L3903-L3905
    pass  # hist_addfld1d (infra stub)
    # B184 <- L3907-L3907
    this.storvegn[begp - 1:endp] = SPVAL
    # B185 <- L3908-L3910
    pass  # hist_addfld1d (infra stub)
    # B186 <- L3912-L3912
    this.totvegn[begp - 1:endp] = SPVAL
    # B187 <- L3913-L3915
    pass  # hist_addfld1d (infra stub)
    # B188 <- L3917-L3917
    this.totpftn[begp - 1:endp] = SPVAL
    # B189 <- L3918-L3920
    pass  # hist_addfld1d (infra stub)
    # B190 <- L3922-L3922
    this.npimbalance[begp - 1:endp] = SPVAL
    # B191 <- L3923-L3925
    pass  # hist_addfld1d (infra stub)
    # B192 <- L3928-L3928
    this.plant_n_buffer[begp - 1:endp] = SPVAL
    # B193 <- L3929-L3931
    pass  # hist_addfld1d (infra stub)
    # B194 <- L3938-L4006
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
            if (_veg.veg_pp.itype[p - 1] == _pftvarcon.noveg):
                this.leafn[p - 1] = 0.0
                this.leafn_storage[p - 1] = 0.0
            else:
                this.leafn[p - 1] = (veg_cs.leafc[p - 1] / _vege.veg_vp.leafcn[(_veg.veg_pp.itype[p - 1]) - (0)])
                this.leafn_storage[p - 1] = (veg_cs.leafc_storage[p - 1] / _vege.veg_vp.leafcn[(_veg.veg_pp.itype[p - 1]) - (0)])
            this.leafn_xfer[p - 1] = 0.0
            if _elm_varpar.crop_prog:
                this.grainn[p - 1] = 0.0
                this.grainn_storage[p - 1] = 0.0
                this.grainn_xfer[p - 1] = 0.0
            this.cropseedn_deficit[p - 1] = 0.0
            this.frootn[p - 1] = 0.0
            this.frootn_storage[p - 1] = 0.0
            this.frootn_xfer[p - 1] = 0.0
            this.livestemn[p - 1] = 0.0
            this.livestemn_storage[p - 1] = 0.0
            this.livestemn_xfer[p - 1] = 0.0
            if (_vege.veg_vp.woody[(_veg.veg_pp.itype[p - 1]) - (0)] >= 1.0):
                this.deadstemn[p - 1] = (veg_cs.deadstemc[p - 1] / _vege.veg_vp.deadwdcn[(_veg.veg_pp.itype[p - 1]) - (0)])
            else:
                this.deadstemn[p - 1] = 0.0
            if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
                if (_veg.veg_pp.itype[p - 1] != _pftvarcon.noveg):
                    this.frootn[p - 1] = (veg_cs.frootc[p - 1] / _vege.veg_vp.frootcn[(_veg.veg_pp.itype[p - 1]) - (0)])
                    this.frootn_storage[p - 1] = (veg_cs.frootc_storage[p - 1] / _vege.veg_vp.frootcn[(_veg.veg_pp.itype[p - 1]) - (0)])
            this.deadstemn_storage[p - 1] = 0.0
            this.deadstemn_xfer[p - 1] = 0.0
            this.livecrootn[p - 1] = 0.0
            this.livecrootn_storage[p - 1] = 0.0
            this.livecrootn_xfer[p - 1] = 0.0
            this.deadcrootn[p - 1] = 0.0
            this.deadcrootn_storage[p - 1] = 0.0
            this.deadcrootn_xfer[p - 1] = 0.0
            this.retransn[p - 1] = 0.0
            this.npool[p - 1] = 0.0
            if (_pftvarcon.nstor[(_veg.veg_pp.itype[p - 1]) - (0)] > F_1EM6):
                this.npool[p - 1] = F_10P0
            this.ntrunc[p - 1] = 0.0
            this.dispvegn[p - 1] = 0.0
            this.storvegn[p - 1] = 0.0
            this.totvegn[p - 1] = 0.0
            this.totpftn[p - 1] = 0.0
            this.plant_n_buffer[p - 1] = 1.0
        this.npimbalance[p - 1] = 0.0
        this.pnup_pfrootc[p - 1] = 0.0
        this.benefit_pgpp_pleafc[p - 1] = 0.0
    # B195 <- L4009-L4009
    num_special_veg = 0
    # B196 <- L4010-L4016
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_veg = (num_special_veg + 1)
            special_veg[num_special_veg - 1] = p
    # B197 <- L4017-L4017 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B197
    return

def veg_ns_restart(this, bounds, ncid, flag):
    """L4022-L4216 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    i = 0
    readvar = False
    idata = 0
    exit_spinup = False  # declared initializer
    enter_spinup = False  # declared initializer
    m_veg = 0.0
    varname = ''
    restart_file_spinup_state = 0
    # B001 <- L4045-L4047
    pass  # restartvar (infra stub)
    # B002 <- L4049-L4051
    pass  # restartvar (infra stub)
    # B003 <- L4053-L4055
    pass  # restartvar (infra stub)
    # B004 <- L4057-L4059
    pass  # restartvar (infra stub)
    # B005 <- L4061-L4063
    pass  # restartvar (infra stub)
    # B006 <- L4065-L4067
    pass  # restartvar (infra stub)
    # B007 <- L4069-L4071
    pass  # restartvar (infra stub)
    # B008 <- L4073-L4075
    pass  # restartvar (infra stub)
    # B009 <- L4077-L4079
    pass  # restartvar (infra stub)
    # B010 <- L4081-L4083
    pass  # restartvar (infra stub)
    # B011 <- L4085-L4087
    pass  # restartvar (infra stub)
    # B012 <- L4089-L4091
    pass  # restartvar (infra stub)
    # B013 <- L4093-L4095
    pass  # restartvar (infra stub)
    # B014 <- L4097-L4099
    pass  # restartvar (infra stub)
    # B015 <- L4101-L4103
    pass  # restartvar (infra stub)
    # B016 <- L4105-L4107
    pass  # restartvar (infra stub)
    # B017 <- L4109-L4111
    pass  # restartvar (infra stub)
    # B018 <- L4113-L4115
    pass  # restartvar (infra stub)
    # B019 <- L4117-L4119
    pass  # restartvar (infra stub)
    # B020 <- L4121-L4123
    pass  # restartvar (infra stub)
    # B021 <- L4125-L4127
    pass  # restartvar (infra stub)
    # B022 <- L4129-L4145
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B023 <- L4147-L4149
    pass  # restartvar (infra stub)
    # B024 <- L4150-L4152
    pass  # restartvar (infra stub)
    # B025 <- L4153-L4155
    pass  # restartvar (infra stub)
    # B026 <- L4162-L4179
    if (_fstr_eq(flag, 'read')):
        pass  # restartvar (infra stub)
        if readvar:
            restart_file_spinup_state = idata
        else:
            restart_file_spinup_state = _elm_varctl.spinup_state
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
                pass  # write(iulog,...) log — no dataflow
    # B027 <- L4189-L4214
    if ((_fstr_eq(flag, 'read')) and (_elm_varctl.spinup_state != restart_file_spinup_state)):
        if ((_elm_varctl.spinup_state == 0) and (restart_file_spinup_state == 1)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            exit_spinup = True
        elif ((_elm_varctl.spinup_state == 1) and (restart_file_spinup_state == 0)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            enter_spinup = True
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
        if (_elm_time_manager.get_nstep() >= 2):
            raise RuntimeError('endrun')  # endrun (infra stub)
        for i in range(bounds.begp, bounds.endp + 1):
            if exit_spinup:
                m_veg = _elm_varctl.spinup_mortality_factor
            elif enter_spinup:
                m_veg = (1.0 / _elm_varctl.spinup_mortality_factor)
            this.deadstemn[i - 1] = (this.deadstemn[i - 1] * m_veg)
            this.deadcrootn[i - 1] = (this.deadcrootn[i - 1] * m_veg)
    return ncid

def veg_ns_summary(this, bounds, num_soilc, filter_soilc, num_soilp, filter_soilp, col_ns):
    """L4220-L4320 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    p = 0
    fp = 0
    # B001 <- L4239-L4318 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_ns

def veg_ns_setvalues(this, num_veg, filter_veg, value_veg):
    """L4323-L4378 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    # B001 <- L4338-L4366
    for fi in range(1, num_veg + 1):
        i = filter_veg[fi - 1]
        this.leafn[i - 1] = value_veg
        this.leafn_storage[i - 1] = value_veg
        this.leafn_xfer[i - 1] = value_veg
        this.frootn[i - 1] = value_veg
        this.frootn_storage[i - 1] = value_veg
        this.frootn_xfer[i - 1] = value_veg
        this.livestemn[i - 1] = value_veg
        this.livestemn_storage[i - 1] = value_veg
        this.livestemn_xfer[i - 1] = value_veg
        this.deadstemn[i - 1] = value_veg
        this.deadstemn_storage[i - 1] = value_veg
        this.deadstemn_xfer[i - 1] = value_veg
        this.livecrootn[i - 1] = value_veg
        this.livecrootn_storage[i - 1] = value_veg
        this.livecrootn_xfer[i - 1] = value_veg
        this.deadcrootn[i - 1] = value_veg
        this.deadcrootn_storage[i - 1] = value_veg
        this.deadcrootn_xfer[i - 1] = value_veg
        this.retransn[i - 1] = value_veg
        this.npool[i - 1] = value_veg
        this.ntrunc[i - 1] = value_veg
        this.dispvegn[i - 1] = value_veg
        this.storvegn[i - 1] = value_veg
        this.totvegn[i - 1] = value_veg
        this.totpftn[i - 1] = value_veg
    # B002 <- L4368-L4376
    if _elm_varpar.crop_prog:
        for fi in range(1, num_veg + 1):
            i = filter_veg[fi - 1]
            this.grainn[i - 1] = value_veg
            this.grainn_storage[i - 1] = value_veg
            this.grainn_xfer[i - 1] = value_veg
            this.cropseedn_deficit[i - 1] = value_veg
    return

def veg_ns_zerodwt(this, bounds):
    """L4381-L4401 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    # B001 <- L4394-L4399
    for p in range(bounds.begp, bounds.endp + 1):
        this.dispvegn[p - 1] = 0.0
        this.storvegn[p - 1] = 0.0
        this.totvegn[p - 1] = 0.0
        this.totpftn[p - 1] = 0.0
    return

def veg_ns_clean(this):
    """L4404-L4410 subroutine (machine-translated)."""
    return

def veg_ps_init(this, begp, endp, veg_cs):
    """L4415-L4691 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fp = 0
    l = 0
    c = 0
    p = 0
    num_special_patch = 0
    special_patch = np.zeros((endp - begp + 1,), dtype=np.int32)
    # B001 <- L4431-L4431
    this.grainp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L4431-L4431
    this.grainp[:] = SPVAL
    # B003 <- L4432-L4432
    this.grainp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L4432-L4432
    this.grainp_storage[:] = SPVAL
    # B005 <- L4433-L4433
    this.grainp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L4433-L4433
    this.grainp_xfer[:] = SPVAL
    # B007 <- L4434-L4434
    this.leafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L4434-L4434
    this.leafp[:] = SPVAL
    # B009 <- L4435-L4435
    this.leafp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L4435-L4435
    this.leafp_storage[:] = SPVAL
    # B011 <- L4436-L4436
    this.leafp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L4436-L4436
    this.leafp_xfer[:] = SPVAL
    # B013 <- L4437-L4437
    this.frootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L4437-L4437
    this.frootp[:] = SPVAL
    # B015 <- L4438-L4438
    this.frootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L4438-L4438
    this.frootp_storage[:] = SPVAL
    # B017 <- L4439-L4439
    this.frootp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L4439-L4439
    this.frootp_xfer[:] = SPVAL
    # B019 <- L4440-L4440
    this.livestemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L4440-L4440
    this.livestemp[:] = SPVAL
    # B021 <- L4441-L4441
    this.livestemp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L4441-L4441
    this.livestemp_storage[:] = SPVAL
    # B023 <- L4442-L4442
    this.livestemp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L4442-L4442
    this.livestemp_xfer[:] = SPVAL
    # B025 <- L4443-L4443
    this.deadstemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L4443-L4443
    this.deadstemp[:] = SPVAL
    # B027 <- L4444-L4444
    this.deadstemp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L4444-L4444
    this.deadstemp_storage[:] = SPVAL
    # B029 <- L4445-L4445
    this.deadstemp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L4445-L4445
    this.deadstemp_xfer[:] = SPVAL
    # B031 <- L4446-L4446
    this.livecrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L4446-L4446
    this.livecrootp[:] = SPVAL
    # B033 <- L4447-L4447
    this.livecrootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L4447-L4447
    this.livecrootp_storage[:] = SPVAL
    # B035 <- L4448-L4448
    this.livecrootp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L4448-L4448
    this.livecrootp_xfer[:] = SPVAL
    # B037 <- L4449-L4449
    this.deadcrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L4449-L4449
    this.deadcrootp[:] = SPVAL
    # B039 <- L4450-L4450
    this.deadcrootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L4450-L4450
    this.deadcrootp_storage[:] = SPVAL
    # B041 <- L4451-L4451
    this.deadcrootp_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L4451-L4451
    this.deadcrootp_xfer[:] = SPVAL
    # B043 <- L4452-L4452
    this.retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L4452-L4452
    this.retransp[:] = SPVAL
    # B045 <- L4453-L4453
    this.ppool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L4453-L4453
    this.ppool[:] = SPVAL
    # B047 <- L4454-L4454
    this.ptrunc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L4454-L4454
    this.ptrunc[:] = SPVAL
    # B049 <- L4455-L4455
    this.dispvegp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L4455-L4455
    this.dispvegp[:] = SPVAL
    # B051 <- L4456-L4456
    this.storvegp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L4456-L4456
    this.storvegp[:] = SPVAL
    # B053 <- L4457-L4457
    this.totvegp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L4457-L4457
    this.totvegp[:] = SPVAL
    # B055 <- L4458-L4458
    this.totpftp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L4458-L4458
    this.totpftp[:] = SPVAL
    # B057 <- L4459-L4459
    this.plant_p_buffer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L4459-L4459
    this.plant_p_buffer[:] = SPVAL
    # B059 <- L4460-L4460
    this.cropseedp_deficit = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B060 <- L4460-L4460
    this.cropseedp_deficit[:] = SPVAL
    # B061 <- L4461-L4461
    this.begpb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L4461-L4461
    this.begpb[:] = SPVAL
    # B063 <- L4462-L4462
    this.endpb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L4462-L4462
    this.endpb[:] = SPVAL
    # B065 <- L4463-L4463
    this.errpb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L4463-L4463
    this.errpb[:] = SPVAL
    # B067 <- L4468-L4478
    if _elm_varpar.crop_prog:
        this.grainp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cropseedp_deficit[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B068 <- L4480-L4480
    this.leafp[begp - 1:endp] = SPVAL
    # B069 <- L4481-L4483
    pass  # hist_addfld1d (infra stub)
    # B070 <- L4485-L4485
    this.leafp_storage[begp - 1:endp] = SPVAL
    # B071 <- L4486-L4488
    pass  # hist_addfld1d (infra stub)
    # B072 <- L4490-L4490
    this.leafp_xfer[begp - 1:endp] = SPVAL
    # B073 <- L4491-L4493
    pass  # hist_addfld1d (infra stub)
    # B074 <- L4495-L4495
    this.frootp[begp - 1:endp] = SPVAL
    # B075 <- L4496-L4498
    pass  # hist_addfld1d (infra stub)
    # B076 <- L4500-L4500
    this.frootp_storage[begp - 1:endp] = SPVAL
    # B077 <- L4501-L4503
    pass  # hist_addfld1d (infra stub)
    # B078 <- L4505-L4505
    this.frootp_xfer[begp - 1:endp] = SPVAL
    # B079 <- L4506-L4508
    pass  # hist_addfld1d (infra stub)
    # B080 <- L4510-L4510
    this.livestemp[begp - 1:endp] = SPVAL
    # B081 <- L4511-L4513
    pass  # hist_addfld1d (infra stub)
    # B082 <- L4515-L4515
    this.livestemp_storage[begp - 1:endp] = SPVAL
    # B083 <- L4516-L4518
    pass  # hist_addfld1d (infra stub)
    # B084 <- L4520-L4520
    this.livestemp_xfer[begp - 1:endp] = SPVAL
    # B085 <- L4521-L4523
    pass  # hist_addfld1d (infra stub)
    # B086 <- L4525-L4525
    this.deadstemp[begp - 1:endp] = SPVAL
    # B087 <- L4526-L4528
    pass  # hist_addfld1d (infra stub)
    # B088 <- L4530-L4530
    this.deadstemp_storage[begp - 1:endp] = SPVAL
    # B089 <- L4531-L4533
    pass  # hist_addfld1d (infra stub)
    # B090 <- L4535-L4535
    this.deadstemp_xfer[begp - 1:endp] = SPVAL
    # B091 <- L4536-L4538
    pass  # hist_addfld1d (infra stub)
    # B092 <- L4540-L4540
    this.livecrootp[begp - 1:endp] = SPVAL
    # B093 <- L4541-L4543
    pass  # hist_addfld1d (infra stub)
    # B094 <- L4545-L4545
    this.livecrootp_storage[begp - 1:endp] = SPVAL
    # B095 <- L4546-L4548
    pass  # hist_addfld1d (infra stub)
    # B096 <- L4550-L4550
    this.livecrootp_xfer[begp - 1:endp] = SPVAL
    # B097 <- L4551-L4553
    pass  # hist_addfld1d (infra stub)
    # B098 <- L4555-L4555
    this.deadcrootp[begp - 1:endp] = SPVAL
    # B099 <- L4556-L4558
    pass  # hist_addfld1d (infra stub)
    # B100 <- L4560-L4560
    this.deadcrootp_storage[begp - 1:endp] = SPVAL
    # B101 <- L4561-L4563
    pass  # hist_addfld1d (infra stub)
    # B102 <- L4565-L4565
    this.deadcrootp_xfer[begp - 1:endp] = SPVAL
    # B103 <- L4566-L4568
    pass  # hist_addfld1d (infra stub)
    # B104 <- L4570-L4570
    this.retransp[begp - 1:endp] = SPVAL
    # B105 <- L4571-L4573
    pass  # hist_addfld1d (infra stub)
    # B106 <- L4575-L4575
    this.ppool[begp - 1:endp] = SPVAL
    # B107 <- L4576-L4578
    pass  # hist_addfld1d (infra stub)
    # B108 <- L4580-L4580
    this.ptrunc[begp - 1:endp] = SPVAL
    # B109 <- L4581-L4583
    pass  # hist_addfld1d (infra stub)
    # B110 <- L4585-L4585
    this.dispvegp[begp - 1:endp] = SPVAL
    # B111 <- L4586-L4588
    pass  # hist_addfld1d (infra stub)
    # B112 <- L4590-L4590
    this.storvegp[begp - 1:endp] = SPVAL
    # B113 <- L4591-L4593
    pass  # hist_addfld1d (infra stub)
    # B114 <- L4595-L4595
    this.totvegp[begp - 1:endp] = SPVAL
    # B115 <- L4596-L4598
    pass  # hist_addfld1d (infra stub)
    # B116 <- L4600-L4600
    this.totpftp[begp - 1:endp] = SPVAL
    # B117 <- L4601-L4603
    pass  # hist_addfld1d (infra stub)
    # B118 <- L4605-L4605
    this.plant_p_buffer[begp - 1:endp] = SPVAL
    # B119 <- L4606-L4608
    pass  # hist_addfld1d (infra stub)
    # B120 <- L4614-L4614
    num_special_patch = 0
    # B121 <- L4615-L4621
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_patch = (num_special_patch + 1)
            special_patch[num_special_patch - 1] = p
    # B122 <- L4623-L4687
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
            if (_veg.veg_pp.itype[p - 1] == _pftvarcon.noveg):
                this.leafp[p - 1] = 0.0
                this.leafp_storage[p - 1] = 0.0
            else:
                this.leafp[p - 1] = (veg_cs.leafc[p - 1] / _vege.veg_vp.leafcp[(_veg.veg_pp.itype[p - 1]) - (0)])
                this.leafp_storage[p - 1] = (veg_cs.leafc_storage[p - 1] / _vege.veg_vp.leafcp[(_veg.veg_pp.itype[p - 1]) - (0)])
            this.leafp_xfer[p - 1] = 0.0
            if _elm_varpar.crop_prog:
                this.grainp[p - 1] = 0.0
                this.grainp_storage[p - 1] = 0.0
                this.grainp_xfer[p - 1] = 0.0
            this.cropseedp_deficit[p - 1] = 0.0
            this.frootp[p - 1] = 0.0
            this.frootp_storage[p - 1] = 0.0
            this.frootp_xfer[p - 1] = 0.0
            this.livestemp[p - 1] = 0.0
            this.livestemp_storage[p - 1] = 0.0
            this.livestemp_xfer[p - 1] = 0.0
            if (_vege.veg_vp.woody[(_veg.veg_pp.itype[p - 1]) - (0)] >= 1.0):
                this.deadstemp[p - 1] = (veg_cs.deadstemc[p - 1] / _vege.veg_vp.deadwdcp[(_veg.veg_pp.itype[p - 1]) - (0)])
            else:
                this.deadstemp[p - 1] = 0.0
            if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
                if (_veg.veg_pp.itype[p - 1] != _pftvarcon.noveg):
                    this.frootp[p - 1] = (veg_cs.frootc[p - 1] / _vege.veg_vp.frootcp[(_veg.veg_pp.itype[p - 1]) - (0)])
                    this.frootp_storage[p - 1] = (veg_cs.frootc_storage[p - 1] / _vege.veg_vp.frootcp[(_veg.veg_pp.itype[p - 1]) - (0)])
            this.deadstemp_storage[p - 1] = 0.0
            this.deadstemp_xfer[p - 1] = 0.0
            this.livecrootp[p - 1] = 0.0
            this.livecrootp_storage[p - 1] = 0.0
            this.livecrootp_xfer[p - 1] = 0.0
            this.deadcrootp[p - 1] = 0.0
            this.deadcrootp_storage[p - 1] = 0.0
            this.deadcrootp_xfer[p - 1] = 0.0
            this.retransp[p - 1] = 0.0
            this.ppool[p - 1] = 0.0
            if (_pftvarcon.nstor[(_veg.veg_pp.itype[p - 1]) - (0)] > F_1EM6):
                this.ppool[p - 1] = 1.0
            this.ptrunc[p - 1] = 0.0
            this.dispvegp[p - 1] = 0.0
            this.storvegp[p - 1] = 0.0
            this.totvegp[p - 1] = 0.0
            this.totpftp[p - 1] = 0.0
        this.plant_p_buffer[p - 1] = F_1PEM4
    # B123 <- L4689-L4689 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B123
    return

def veg_ps_restart(this, bounds, ncid, flag):
    """L4694-L4892 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    i = 0
    j = 0
    k = 0
    l = 0
    c = 0
    a = 0
    b = 0
    d = 0
    readvar = False
    idata = 0
    exit_spinup = False  # declared initializer
    enter_spinup = False  # declared initializer
    m = 0.0
    m_veg = 0.0
    ptr2d = None
    ptr1d = None
    varname = ''
    itemp = 0
    iptemp = None
    restart_file_spinup_state = 0
    decomp_cascade_state = 0
    restart_file_decomp_cascade_state = 0
    smax_c = 0.0
    ks_sorption_c = 0.0
    rootfr = np.zeros((_elm_varpar.nlevdecomp,), dtype=np.float64)
    pinit_prof = np.zeros((_elm_varpar.nlevdecomp,), dtype=np.float64)
    rootfr_tot = 0.0
    # B001 <- L4726-L4728
    pass  # restartvar (infra stub)
    # B002 <- L4730-L4732
    pass  # restartvar (infra stub)
    # B003 <- L4734-L4736
    pass  # restartvar (infra stub)
    # B004 <- L4738-L4740
    pass  # restartvar (infra stub)
    # B005 <- L4742-L4744
    pass  # restartvar (infra stub)
    # B006 <- L4746-L4748
    pass  # restartvar (infra stub)
    # B007 <- L4750-L4752
    pass  # restartvar (infra stub)
    # B008 <- L4754-L4756
    pass  # restartvar (infra stub)
    # B009 <- L4758-L4760
    pass  # restartvar (infra stub)
    # B010 <- L4762-L4764
    pass  # restartvar (infra stub)
    # B011 <- L4766-L4768
    pass  # restartvar (infra stub)
    # B012 <- L4770-L4772
    pass  # restartvar (infra stub)
    # B013 <- L4774-L4776
    pass  # restartvar (infra stub)
    # B014 <- L4778-L4780
    pass  # restartvar (infra stub)
    # B015 <- L4782-L4784
    pass  # restartvar (infra stub)
    # B016 <- L4786-L4788
    pass  # restartvar (infra stub)
    # B017 <- L4790-L4792
    pass  # restartvar (infra stub)
    # B018 <- L4794-L4796
    pass  # restartvar (infra stub)
    # B019 <- L4798-L4800
    pass  # restartvar (infra stub)
    # B020 <- L4802-L4804
    pass  # restartvar (infra stub)
    # B021 <- L4806-L4808
    pass  # restartvar (infra stub)
    # B022 <- L4810-L4812
    pass  # restartvar (infra stub)
    # B023 <- L4814-L4830
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B024 <- L4839-L4856
    if (_fstr_eq(flag, 'read')):
        pass  # restartvar (infra stub)
        if readvar:
            restart_file_spinup_state = idata
        else:
            restart_file_spinup_state = _elm_varctl.spinup_state
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
                pass  # write(iulog,...) log — no dataflow
    # B025 <- L4857-L4890
    if ((_fstr_eq(flag, 'read')) and (_elm_varctl.spinup_state != restart_file_spinup_state)):
        if ((_elm_varctl.spinup_state == 0) and (restart_file_spinup_state == 1)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            exit_spinup = True
        elif ((_elm_varctl.spinup_state == 1) and (restart_file_spinup_state == 0)):
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            enter_spinup = True
        else:
            raise RuntimeError('endrun')  # endrun (infra stub)
        if (_elm_time_manager.get_nstep() >= 2):
            raise RuntimeError('endrun')  # endrun (infra stub)
        for i in range(bounds.begp, bounds.endp + 1):
            if exit_spinup:
                m_veg = _elm_varctl.spinup_mortality_factor
            elif enter_spinup:
                m_veg = (1.0 / _elm_varctl.spinup_mortality_factor)
            this.deadstemp[i - 1] = (this.deadstemp[i - 1] * m_veg)
            this.deadcrootp[i - 1] = (this.deadcrootp[i - 1] * m_veg)
            if ((_fstr_eq(_elm_varctl.nu_com, 'RD')) and exit_spinup):
                if (this.ppool[i - 1] < this.leafp[i - 1]):
                    this.ppool[i - 1] = this.leafp[i - 1]
                elif (this.ppool[i - 1] < this.leafp_storage[i - 1]):
                    this.ppool[i - 1] = this.leafp_storage[i - 1]
    return ncid

def veg_ps_setvalues(this, num_patch, filter_patch, value_patch):
    """L4895-L4950 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    # B001 <- L4910-L4938
    for fi in range(1, num_patch + 1):
        i = filter_patch[fi - 1]
        this.leafp[i - 1] = value_patch
        this.leafp_storage[i - 1] = value_patch
        this.leafp_xfer[i - 1] = value_patch
        this.frootp[i - 1] = value_patch
        this.frootp_storage[i - 1] = value_patch
        this.frootp_xfer[i - 1] = value_patch
        this.livestemp[i - 1] = value_patch
        this.livestemp_storage[i - 1] = value_patch
        this.livestemp_xfer[i - 1] = value_patch
        this.deadstemp[i - 1] = value_patch
        this.deadstemp_storage[i - 1] = value_patch
        this.deadstemp_xfer[i - 1] = value_patch
        this.livecrootp[i - 1] = value_patch
        this.livecrootp_storage[i - 1] = value_patch
        this.livecrootp_xfer[i - 1] = value_patch
        this.deadcrootp[i - 1] = value_patch
        this.deadcrootp_storage[i - 1] = value_patch
        this.deadcrootp_xfer[i - 1] = value_patch
        this.retransp[i - 1] = value_patch
        this.ppool[i - 1] = value_patch
        this.ptrunc[i - 1] = value_patch
        this.dispvegp[i - 1] = value_patch
        this.storvegp[i - 1] = value_patch
        this.totvegp[i - 1] = value_patch
        this.totpftp[i - 1] = value_patch
    # B002 <- L4940-L4948
    if _elm_varpar.crop_prog:
        for fi in range(1, num_patch + 1):
            i = filter_patch[fi - 1]
            this.grainp[i - 1] = value_patch
            this.grainp_storage[i - 1] = value_patch
            this.grainp_xfer[i - 1] = value_patch
            this.cropseedp_deficit[i - 1] = value_patch
    return

def veg_ps_zerodwt(this, bounds):
    """L4953-L4973 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    # B001 <- L4966-L4971
    for p in range(bounds.begp, bounds.endp + 1):
        this.dispvegp[p - 1] = 0.0
        this.storvegp[p - 1] = 0.0
        this.totvegp[p - 1] = 0.0
        this.totpftp[p - 1] = 0.0
    return

def veg_ps_summary(this, bounds, num_soilc, filter_soilc, num_soilp, filter_soilp, col_ps):
    """L4976-L5066 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    fp = 0
    # B001 <- L4991-L5064 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_ps

def veg_ps_clean(this):
    """L5069-L5075 subroutine (machine-translated)."""
    return

def veg_ef_init(this, begp, endp):
    """L5080-L5381 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    l = 0
    c = 0
    p = 0
    # B001 <- L5093-L5093
    this.eflx_sh_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L5093-L5093
    this.eflx_sh_grnd[:] = SPVAL
    # B003 <- L5094-L5094
    this.eflx_sh_veg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L5094-L5094
    this.eflx_sh_veg[:] = SPVAL
    # B005 <- L5095-L5095
    this.eflx_sh_snow = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L5095-L5095
    this.eflx_sh_snow[:] = SPVAL
    # B007 <- L5096-L5096
    this.eflx_sh_soil = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L5096-L5096
    this.eflx_sh_soil[:] = SPVAL
    # B009 <- L5097-L5097
    this.eflx_sh_h2osfc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L5097-L5097
    this.eflx_sh_h2osfc[:] = SPVAL
    # B011 <- L5098-L5098
    this.eflx_sh_tot = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L5098-L5098
    this.eflx_sh_tot[:] = SPVAL
    # B013 <- L5099-L5099
    this.eflx_sh_tot_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L5099-L5099
    this.eflx_sh_tot_u[:] = SPVAL
    # B015 <- L5100-L5100
    this.eflx_sh_tot_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L5100-L5100
    this.eflx_sh_tot_r[:] = SPVAL
    # B017 <- L5101-L5101
    this.eflx_lh_tot = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L5101-L5101
    this.eflx_lh_tot[:] = SPVAL
    # B019 <- L5102-L5102
    this.eflx_lh_tot_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L5102-L5102
    this.eflx_lh_tot_u[:] = SPVAL
    # B021 <- L5103-L5103
    this.eflx_lh_tot_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L5103-L5103
    this.eflx_lh_tot_r[:] = SPVAL
    # B023 <- L5104-L5104
    this.eflx_lh_vegt = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L5104-L5104
    this.eflx_lh_vegt[:] = SPVAL
    # B025 <- L5105-L5105
    this.eflx_lh_vege = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L5105-L5105
    this.eflx_lh_vege[:] = SPVAL
    # B027 <- L5106-L5106
    this.eflx_lh_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L5106-L5106
    this.eflx_lh_grnd[:] = SPVAL
    # B029 <- L5107-L5107
    this.eflx_soil_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L5107-L5107
    this.eflx_soil_grnd[:] = SPVAL
    # B031 <- L5108-L5108
    this.eflx_soil_grnd_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L5108-L5108
    this.eflx_soil_grnd_u[:] = SPVAL
    # B033 <- L5109-L5109
    this.eflx_soil_grnd_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L5109-L5109
    this.eflx_soil_grnd_r[:] = SPVAL
    # B035 <- L5110-L5110
    this.eflx_lwrad_net = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L5110-L5110
    this.eflx_lwrad_net[:] = SPVAL
    # B037 <- L5111-L5111
    this.eflx_lwrad_net_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L5111-L5111
    this.eflx_lwrad_net_r[:] = SPVAL
    # B039 <- L5112-L5112
    this.eflx_lwrad_net_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L5112-L5112
    this.eflx_lwrad_net_u[:] = SPVAL
    # B041 <- L5113-L5113
    this.eflx_lwrad_out = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L5113-L5113
    this.eflx_lwrad_out[:] = SPVAL
    # B043 <- L5114-L5114
    this.eflx_lwrad_out_r = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L5114-L5114
    this.eflx_lwrad_out_r[:] = SPVAL
    # B045 <- L5115-L5115
    this.eflx_lwrad_out_u = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L5115-L5115
    this.eflx_lwrad_out_u[:] = SPVAL
    # B047 <- L5116-L5116
    this.eflx_gnet = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L5116-L5116
    this.eflx_gnet[:] = SPVAL
    # B049 <- L5117-L5117
    this.eflx_grnd_lake = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L5117-L5117
    this.eflx_grnd_lake[:] = SPVAL
    # B051 <- L5118-L5118
    this.eflx_anthro = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L5118-L5118
    this.eflx_anthro[:] = SPVAL
    # B053 <- L5119-L5119
    this.eflx_traffic = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L5119-L5119
    this.eflx_traffic[:] = SPVAL
    # B055 <- L5120-L5120
    this.eflx_wasteheat = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L5120-L5120
    this.eflx_wasteheat[:] = SPVAL
    # B057 <- L5121-L5121
    this.eflx_heat_from_ac = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L5121-L5121
    this.eflx_heat_from_ac[:] = SPVAL
    # B059 <- L5122-L5122
    this.dlrad = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B060 <- L5122-L5122
    this.dlrad[:] = SPVAL
    # B061 <- L5123-L5123
    this.ulrad = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L5123-L5123
    this.ulrad[:] = SPVAL
    # B063 <- L5124-L5124
    this.taux = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L5124-L5124
    this.taux[:] = SPVAL
    # B065 <- L5125-L5125
    this.tauy = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L5125-L5125
    this.tauy[:] = SPVAL
    # B067 <- L5126-L5126
    this.dgnetdt = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L5126-L5126
    this.dgnetdt[:] = SPVAL
    # B069 <- L5127-L5127
    this.netrad = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L5127-L5127
    this.netrad[:] = SPVAL
    # B071 <- L5128-L5128
    this.cgrnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B072 <- L5128-L5128
    this.cgrnd[:] = SPVAL
    # B073 <- L5129-L5129
    this.cgrndl = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L5129-L5129
    this.cgrndl[:] = SPVAL
    # B075 <- L5130-L5130
    this.cgrnds = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B076 <- L5130-L5130
    this.cgrnds[:] = SPVAL
    # B077 <- L5131-L5131
    this.errsoi = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L5131-L5131
    this.errsoi[:] = SPVAL
    # B079 <- L5132-L5132
    this.errseb = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B080 <- L5132-L5132
    this.errseb[:] = SPVAL
    # B081 <- L5133-L5133
    this.errsol = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B082 <- L5133-L5133
    this.errsol[:] = SPVAL
    # B083 <- L5134-L5134
    this.errlon = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B084 <- L5134-L5134
    this.errlon[:] = SPVAL
    # B085 <- L5140-L5140
    this.eflx_lwrad_net[begp - 1:endp] = SPVAL
    # B086 <- L5141-L5143
    pass  # hist_addfld1d (infra stub)
    # B087 <- L5145-L5145
    this.eflx_lwrad_net_r[begp - 1:endp] = SPVAL
    # B088 <- L5146-L5148
    pass  # hist_addfld1d (infra stub)
    # B089 <- L5150-L5150
    this.eflx_lwrad_out[begp - 1:endp] = SPVAL
    # B090 <- L5151-L5153
    pass  # hist_addfld1d (infra stub)
    # B091 <- L5155-L5155
    this.eflx_lwrad_out[begp - 1:endp] = SPVAL
    # B092 <- L5156-L5158
    pass  # hist_addfld1d (infra stub)
    # B093 <- L5160-L5160
    this.eflx_lwrad_out_r[begp - 1:endp] = SPVAL
    # B094 <- L5161-L5163
    pass  # hist_addfld1d (infra stub)
    # B095 <- L5165-L5165
    this.eflx_lh_vegt[begp - 1:endp] = SPVAL
    # B096 <- L5166-L5168
    pass  # hist_addfld1d (infra stub)
    # B097 <- L5170-L5170
    this.eflx_lh_vege[begp - 1:endp] = SPVAL
    # B098 <- L5171-L5173
    pass  # hist_addfld1d (infra stub)
    # B099 <- L5175-L5175
    this.eflx_lh_grnd[begp - 1:endp] = SPVAL
    # B100 <- L5176-L5178
    pass  # hist_addfld1d (infra stub)
    # B101 <- L5180-L5180
    this.eflx_sh_tot[begp - 1:endp] = SPVAL
    # B102 <- L5181-L5183
    pass  # hist_addfld1d (infra stub)
    # B103 <- L5185-L5185
    this.eflx_sh_tot_r[begp - 1:endp] = SPVAL
    # B104 <- L5186-L5188
    pass  # hist_addfld1d (infra stub)
    # B105 <- L5190-L5190
    this.eflx_sh_tot[begp - 1:endp] = SPVAL
    # B106 <- L5191-L5194
    pass  # hist_addfld1d (infra stub)
    # B107 <- L5196-L5196
    this.eflx_lh_tot[begp - 1:endp] = SPVAL
    # B108 <- L5197-L5200
    pass  # hist_addfld1d (infra stub)
    # B109 <- L5202-L5202
    this.eflx_lh_tot[begp - 1:endp] = SPVAL
    # B110 <- L5203-L5205
    pass  # hist_addfld1d (infra stub)
    # B111 <- L5207-L5207
    this.eflx_lh_tot_r[begp - 1:endp] = SPVAL
    # B112 <- L5208-L5210
    pass  # hist_addfld1d (infra stub)
    # B113 <- L5212-L5212
    this.eflx_soil_grnd[begp - 1:endp] = SPVAL
    # B114 <- L5213-L5216
    pass  # hist_addfld1d (infra stub)
    # B115 <- L5218-L5218
    this.eflx_sh_veg[begp - 1:endp] = SPVAL
    # B116 <- L5219-L5221
    pass  # hist_addfld1d (infra stub)
    # B117 <- L5223-L5223
    this.eflx_sh_grnd[begp - 1:endp] = SPVAL
    # B118 <- L5224-L5226
    pass  # hist_addfld1d (infra stub)
    # B119 <- L5228-L5228
    this.eflx_soil_grnd[begp - 1:endp] = SPVAL
    # B120 <- L5229-L5231
    pass  # hist_addfld1d (infra stub)
    # B121 <- L5233-L5233
    this.eflx_soil_grnd_r[begp - 1:endp] = SPVAL
    # B122 <- L5234-L5236
    pass  # hist_addfld1d (infra stub)
    # B123 <- L5238-L5238
    this.eflx_lwrad_net_u[begp - 1:endp] = SPVAL
    # B124 <- L5239-L5241
    pass  # hist_addfld1d (infra stub)
    # B125 <- L5243-L5243
    this.eflx_soil_grnd[begp - 1:endp] = SPVAL
    # B126 <- L5244-L5246
    pass  # hist_addfld1d (infra stub)
    # B127 <- L5248-L5248
    this.eflx_lwrad_out_u[begp - 1:endp] = SPVAL
    # B128 <- L5249-L5251
    pass  # hist_addfld1d (infra stub)
    # B129 <- L5253-L5253
    this.eflx_sh_tot_u[begp - 1:endp] = SPVAL
    # B130 <- L5254-L5256
    pass  # hist_addfld1d (infra stub)
    # B131 <- L5258-L5258
    this.eflx_lh_tot_u[begp - 1:endp] = SPVAL
    # B132 <- L5259-L5261
    pass  # hist_addfld1d (infra stub)
    # B133 <- L5263-L5263
    this.eflx_soil_grnd_u[begp - 1:endp] = SPVAL
    # B134 <- L5264-L5266
    pass  # hist_addfld1d (infra stub)
    # B135 <- L5268-L5268
    this.netrad[begp - 1:endp] = SPVAL
    # B136 <- L5269-L5272
    pass  # hist_addfld1d (infra stub)
    # B137 <- L5274-L5304
    if _elm_varctl.use_cn:
        this.dlrad[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ulrad[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cgrnd[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cgrndl[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cgrnds[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.eflx_gnet[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B138 <- L5306-L5306
    this.eflx_grnd_lake[begp - 1:endp] = SPVAL
    # B139 <- L5307-L5309
    pass  # hist_addfld1d (infra stub)
    # B140 <- L5311-L5311
    this.dgnetdt[begp - 1:endp] = SPVAL
    # B141 <- L5312-L5314
    pass  # hist_addfld1d (infra stub)
    # B142 <- L5316-L5316
    this.eflx_traffic[begp - 1:endp] = SPVAL
    # B143 <- L5317-L5320
    pass  # hist_addfld1d (infra stub)
    # B144 <- L5322-L5322
    this.eflx_wasteheat[begp - 1:endp] = SPVAL
    # B145 <- L5323-L5325
    pass  # hist_addfld1d (infra stub)
    # B146 <- L5327-L5327
    this.eflx_heat_from_ac[begp - 1:endp] = SPVAL
    # B147 <- L5328-L5330
    pass  # hist_addfld1d (infra stub)
    # B148 <- L5332-L5332
    this.eflx_anthro[begp - 1:endp] = SPVAL
    # B149 <- L5333-L5336
    pass  # hist_addfld1d (infra stub)
    # B150 <- L5338-L5338
    this.taux[begp - 1:endp] = SPVAL
    # B151 <- L5339-L5341
    pass  # hist_addfld1d (infra stub)
    # B152 <- L5343-L5343
    this.tauy[begp - 1:endp] = SPVAL
    # B153 <- L5344-L5346
    pass  # hist_addfld1d (infra stub)
    # B154 <- L5348-L5348
    this.errseb[begp - 1:endp] = SPVAL
    # B155 <- L5349-L5351
    pass  # hist_addfld1d (infra stub)
    # B156 <- L5353-L5353
    this.errsol[begp - 1:endp] = SPVAL
    # B157 <- L5354-L5356
    pass  # hist_addfld1d (infra stub)
    # B158 <- L5362-L5379
    for p in range(begp, endp + 1):
        c = _veg.veg_pp.column[p - 1]
        l = _veg.veg_pp.landunit[p - 1]
        if (not _land.lun_pp.urbpoi[l - 1]):
            this.eflx_lwrad_net_u[p - 1] = SPVAL
            this.eflx_lwrad_out_u[p - 1] = SPVAL
            this.eflx_lh_tot_u[p - 1] = SPVAL
            this.eflx_sh_tot_u[p - 1] = SPVAL
            this.eflx_soil_grnd_u[p - 1] = SPVAL
            this.eflx_wasteheat[p - 1] = 0.0
            this.eflx_heat_from_ac[p - 1] = 0.0
            this.eflx_traffic[p - 1] = 0.0
            this.eflx_anthro[p - 1] = 0.0
        this.eflx_lwrad_out[p - 1] = (_elm_varcon.sb * (((_col.col_es.t_grnd[c - 1]) * (_col.col_es.t_grnd[c - 1])) * ((_col.col_es.t_grnd[c - 1]) * (_col.col_es.t_grnd[c - 1]))))
    return

def veg_ef_restart(this, bounds, ncid, flag):
    """L5384-L5406 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L5401-L5404
    pass  # restartvar (infra stub)
    return ncid

def veg_ef_clean(this):
    """L5409-L5415 subroutine (machine-translated)."""
    return

def veg_wf_init(this, begp, endp):
    """L5420-L5600 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    l = 0
    # B001 <- L5433-L5433
    this.qflx_prec_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L5433-L5433
    this.qflx_prec_grnd[:] = SPVAL
    # B003 <- L5434-L5434
    this.qflx_rain_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L5434-L5434
    this.qflx_rain_grnd[:] = SPVAL
    # B005 <- L5435-L5435
    this.qflx_snow_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L5435-L5435
    this.qflx_snow_grnd[:] = SPVAL
    # B007 <- L5436-L5436
    this.qflx_sub_snow = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L5436-L5436
    this.qflx_sub_snow[:] = 0.0
    # B009 <- L5437-L5437
    this.qflx_evap_soi = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L5437-L5437
    this.qflx_evap_soi[:] = SPVAL
    # B011 <- L5438-L5438
    this.qflx_evap_veg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L5438-L5438
    this.qflx_evap_veg[:] = SPVAL
    # B013 <- L5439-L5439
    this.qflx_evap_can = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L5439-L5439
    this.qflx_evap_can[:] = SPVAL
    # B015 <- L5440-L5440
    this.qflx_evap_tot = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L5440-L5440
    this.qflx_evap_tot[:] = SPVAL
    # B017 <- L5441-L5441
    this.qflx_evap_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L5441-L5441
    this.qflx_evap_grnd[:] = SPVAL
    # B019 <- L5442-L5442
    this.qflx_snwcp_liq = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L5442-L5442
    this.qflx_snwcp_liq[:] = SPVAL
    # B021 <- L5443-L5443
    this.qflx_snwcp_ice = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L5443-L5443
    this.qflx_snwcp_ice[:] = SPVAL
    # B023 <- L5444-L5444
    this.qflx_tran_veg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L5444-L5444
    this.qflx_tran_veg[:] = SPVAL
    # B025 <- L5445-L5445
    this.qflx_dew_snow = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L5445-L5445
    this.qflx_dew_snow[:] = SPVAL
    # B027 <- L5446-L5446
    this.qflx_dew_grnd = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L5446-L5446
    this.qflx_dew_grnd[:] = SPVAL
    # B029 <- L5447-L5447
    this.qflx_prec_intr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L5447-L5447
    this.qflx_prec_intr[:] = SPVAL
    # B031 <- L5448-L5448
    this.qflx_dirct_rain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L5448-L5448
    this.qflx_dirct_rain[:] = SPVAL
    # B033 <- L5449-L5449
    this.qflx_leafdrip = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L5449-L5449
    this.qflx_leafdrip[:] = SPVAL
    # B035 <- L5450-L5450
    this.qflx_ev_snow = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L5450-L5450
    this.qflx_ev_snow[:] = SPVAL
    # B037 <- L5451-L5451
    this.qflx_ev_soil = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L5451-L5451
    this.qflx_ev_soil[:] = SPVAL
    # B039 <- L5452-L5452
    this.qflx_ev_h2osfc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L5452-L5452
    this.qflx_ev_h2osfc[:] = SPVAL
    # B041 <- L5453-L5453
    this.qflx_rootsoi_frac = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B042 <- L5453-L5453
    this.qflx_rootsoi_frac[:, :] = SPVAL
    # B043 <- L5455-L5455
    this.irrig_rate = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L5455-L5455
    this.irrig_rate[:] = SPVAL
    # B045 <- L5456-L5456
    this.qflx_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L5456-L5456
    this.qflx_irrig_patch[:] = SPVAL
    # B047 <- L5457-L5457
    this.qflx_real_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L5457-L5457
    this.qflx_real_irrig_patch[:] = SPVAL
    # B049 <- L5458-L5458
    this.qflx_grnd_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L5458-L5458
    this.qflx_grnd_irrig_patch[:] = SPVAL
    # B051 <- L5459-L5459
    this.qflx_surf_irrig_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L5459-L5459
    this.qflx_surf_irrig_patch[:] = SPVAL
    # B053 <- L5460-L5460
    this.qflx_supply_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L5460-L5460
    this.qflx_supply_patch[:] = SPVAL
    # B055 <- L5461-L5461
    this.qflx_over_supply_patch = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L5461-L5461
    this.qflx_over_supply_patch[:] = SPVAL
    # B057 <- L5462-L5462
    this.n_irrig_steps_left = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L5462-L5462
    this.n_irrig_steps_left[:] = 0
    # B059 <- L5467-L5467
    this.qflx_irrig_patch[begp - 1:endp] = SPVAL
    # B060 <- L5468-L5470
    pass  # hist_addfld1d (infra stub)
    # B061 <- L5472-L5472
    this.qflx_real_irrig_patch[begp - 1:endp] = SPVAL
    # B062 <- L5473-L5475
    pass  # hist_addfld1d (infra stub)
    # B063 <- L5477-L5477
    this.qflx_surf_irrig_patch[begp - 1:endp] = SPVAL
    # B064 <- L5478-L5480
    pass  # hist_addfld1d (infra stub)
    # B065 <- L5482-L5482
    this.qflx_grnd_irrig_patch[begp - 1:endp] = SPVAL
    # B066 <- L5483-L5485
    pass  # hist_addfld1d (infra stub)
    # B067 <- L5487-L5487
    this.qflx_prec_intr[begp - 1:endp] = SPVAL
    # B068 <- L5488-L5490
    pass  # hist_addfld1d (infra stub)
    # B069 <- L5492-L5492
    this.qflx_dirct_rain[begp - 1:endp] = SPVAL
    # B070 <- L5493-L5495
    pass  # hist_addfld1d (infra stub)
    # B071 <- L5497-L5497
    this.qflx_leafdrip[begp - 1:endp] = SPVAL
    # B072 <- L5498-L5500
    pass  # hist_addfld1d (infra stub)
    # B073 <- L5502-L5502
    this.qflx_prec_grnd[begp - 1:endp] = SPVAL
    # B074 <- L5503-L5505
    pass  # hist_addfld1d (infra stub)
    # B075 <- L5507-L5507
    this.qflx_evap_soi[begp - 1:endp] = SPVAL
    # B076 <- L5508-L5510
    pass  # hist_addfld1d (infra stub)
    # B077 <- L5512-L5512
    this.qflx_evap_can[begp - 1:endp] = SPVAL
    # B078 <- L5513-L5515
    pass  # hist_addfld1d (infra stub)
    # B079 <- L5517-L5517
    this.qflx_tran_veg[begp - 1:endp] = SPVAL
    # B080 <- L5518-L5520
    pass  # hist_addfld1d (infra stub)
    # B081 <- L5522-L5522
    this.qflx_snwcp_liq[begp - 1:endp] = SPVAL
    # B082 <- L5523-L5525
    pass  # hist_addfld1d (infra stub)
    # B083 <- L5528-L5528
    this.qflx_rain_grnd[begp - 1:endp] = SPVAL
    # B084 <- L5529-L5531
    pass  # hist_addfld1d (infra stub)
    # B085 <- L5536-L5536
    this.qflx_snow_grnd[begp - 1:endp] = SPVAL
    # B086 <- L5537-L5539
    pass  # hist_addfld1d (infra stub)
    # B087 <- L5542-L5547
    if _elm_varctl.use_cn:
        this.qflx_evap_grnd[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B088 <- L5549-L5554
    if _elm_varctl.use_cn:
        this.qflx_evap_veg[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B089 <- L5556-L5561
    if _elm_varctl.use_cn:
        this.qflx_evap_tot[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B090 <- L5563-L5568
    if _elm_varctl.use_cn:
        this.qflx_dew_grnd[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B091 <- L5571-L5571
    this.qflx_sub_snow[begp - 1:endp] = SPVAL
    # B092 <- L5572-L5574
    pass  # hist_addfld1d (infra stub)
    # B093 <- L5577-L5582
    if _elm_varctl.use_cn:
        this.qflx_dew_snow[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B094 <- L5587-L5587
    this.qflx_evap_grnd[begp - 1:endp] = 0.0
    # B095 <- L5588-L5588
    this.qflx_dew_grnd[begp - 1:endp] = 0.0
    # B096 <- L5589-L5589
    this.qflx_dew_snow[begp - 1:endp] = 0.0
    # B097 <- L5591-L5598
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _veg.veg_pp.is_on_soil_col[p - 1]:
            this.n_irrig_steps_left[p - 1] = 0
            this.irrig_rate[p - 1] = 0.0
    return

def veg_wf_restart(this, bounds, ncid, flag):
    """L5603-L5667 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    dimlen = 0
    nump_global = 0
    err_code = 0
    do_io = False
    # B001 <- L5623-L5623
    raise NotImplementedError('get_proc_global: procedure of a stubbed module, not ported')
    # B002 <- L5625-L5625
    do_io = True
    # B003 <- L5626-L5626
    readvar = False
    # B004 <- L5627-L5635
    if (_fstr_eq(flag, 'read')):
        pass  # ncd_inqvdlen (infra stub)
        if (dimlen != nump_global):
            do_io = False
    # B005 <- L5636-L5641
    if do_io:
        pass  # restartvar (infra stub)
    # B006 <- L5642-L5644
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.n_irrig_steps_left = 0
    # B007 <- L5646-L5646
    do_io = True
    # B008 <- L5647-L5647
    readvar = False
    # B009 <- L5648-L5656
    if (_fstr_eq(flag, 'read')):
        pass  # ncd_inqvdlen (infra stub)
        if (dimlen != nump_global):
            do_io = False
    # B010 <- L5657-L5662
    if do_io:
        pass  # restartvar (infra stub)
    # B011 <- L5663-L5665
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.irrig_rate = 0.0
    return ncid

def veg_wf_clean(this):
    """L5671-L5677 subroutine (machine-translated)."""
    return

def veg_cf_init(this, begp, endp, carbon_type):
    """L5682-L7987 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    j = 0
    num_special_patch = 0
    special_patch = np.zeros((endp - begp + 1,), dtype=np.int32)
    # B001 <- L5698-L5901
    if (not _elm_varctl.use_fates):
        this.m_leafc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_to_litter[:] = SPVAL
        this.m_leafc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_storage_to_litter[:] = SPVAL
        this.m_leafc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_xfer_to_litter[:] = SPVAL
        this.m_frootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_to_litter[:] = SPVAL
        this.m_frootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_storage_to_litter[:] = SPVAL
        this.m_frootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_xfer_to_litter[:] = SPVAL
        this.m_livestemc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_to_litter[:] = SPVAL
        this.m_livestemc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_storage_to_litter[:] = SPVAL
        this.m_livestemc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_xfer_to_litter[:] = SPVAL
        this.m_deadstemc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_to_litter[:] = SPVAL
        this.m_deadstemc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_storage_to_litter[:] = SPVAL
        this.m_deadstemc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_xfer_to_litter[:] = SPVAL
        this.m_livecrootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_to_litter[:] = SPVAL
        this.m_livecrootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_storage_to_litter[:] = SPVAL
        this.m_livecrootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_xfer_to_litter[:] = SPVAL
        this.m_deadcrootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_to_litter[:] = SPVAL
        this.m_deadcrootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_storage_to_litter[:] = SPVAL
        this.m_deadcrootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_xfer_to_litter[:] = SPVAL
        this.m_gresp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_storage_to_litter[:] = SPVAL
        this.m_gresp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_xfer_to_litter[:] = SPVAL
        this.m_cpool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_cpool_to_litter[:] = SPVAL
        this.hrv_leafc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_leafc_to_litter[:] = SPVAL
        this.hrv_leafc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_leafc_storage_to_litter[:] = SPVAL
        this.hrv_leafc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_leafc_xfer_to_litter[:] = SPVAL
        this.hrv_frootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_frootc_to_litter[:] = SPVAL
        this.hrv_frootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_frootc_storage_to_litter[:] = SPVAL
        this.hrv_frootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_frootc_xfer_to_litter[:] = SPVAL
        this.hrv_livestemc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livestemc_to_litter[:] = SPVAL
        this.hrv_livestemc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livestemc_storage_to_litter[:] = SPVAL
        this.hrv_livestemc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livestemc_xfer_to_litter[:] = SPVAL
        this.hrv_deadstemc_to_prod10c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadstemc_to_prod10c[:] = SPVAL
        this.hrv_deadstemc_to_prod100c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadstemc_to_prod100c[:] = SPVAL
        this.hrv_deadstemc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadstemc_storage_to_litter[:] = SPVAL
        this.hrv_deadstemc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadstemc_xfer_to_litter[:] = SPVAL
        this.hrv_livecrootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livecrootc_to_litter[:] = SPVAL
        this.hrv_livecrootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livecrootc_storage_to_litter[:] = SPVAL
        this.hrv_livecrootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livecrootc_xfer_to_litter[:] = SPVAL
        this.hrv_deadcrootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadcrootc_to_litter[:] = SPVAL
        this.hrv_deadcrootc_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadcrootc_storage_to_litter[:] = SPVAL
        this.hrv_deadcrootc_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_deadcrootc_xfer_to_litter[:] = SPVAL
        this.hrv_gresp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_gresp_storage_to_litter[:] = SPVAL
        this.hrv_gresp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_gresp_xfer_to_litter[:] = SPVAL
        this.hrv_xsmrpool_to_atm = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_xsmrpool_to_atm[:] = SPVAL
        this.hrv_cpool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_cpool_to_litter[:] = SPVAL
        this.hrv_leafc_to_prod1c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_leafc_to_prod1c[:] = SPVAL
        this.hrv_livestemc_to_prod1c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_livestemc_to_prod1c[:] = SPVAL
        this.hrv_grainc_to_prod1c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_grainc_to_prod1c[:] = SPVAL
        this.hrv_cropc_to_prod1c = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.hrv_cropc_to_prod1c[:] = SPVAL
        this.m_leafc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_to_fire[:] = SPVAL
        this.m_leafc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_storage_to_fire[:] = SPVAL
        this.m_leafc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_xfer_to_fire[:] = SPVAL
        this.m_livestemc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_to_fire[:] = SPVAL
        this.m_livestemc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_storage_to_fire[:] = SPVAL
        this.m_livestemc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_xfer_to_fire[:] = SPVAL
        this.m_deadstemc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_to_fire[:] = SPVAL
        this.m_deadstemc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_storage_to_fire[:] = SPVAL
        this.m_deadstemc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_xfer_to_fire[:] = SPVAL
        this.m_frootc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_to_fire[:] = SPVAL
        this.m_frootc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_storage_to_fire[:] = SPVAL
        this.m_frootc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_xfer_to_fire[:] = SPVAL
        this.m_livecrootc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_to_fire[:] = SPVAL
        this.m_livecrootc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_storage_to_fire[:] = SPVAL
        this.m_livecrootc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_xfer_to_fire[:] = SPVAL
        this.m_deadcrootc_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_to_fire[:] = SPVAL
        this.m_deadcrootc_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_storage_to_fire[:] = SPVAL
        this.m_deadcrootc_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_xfer_to_fire[:] = SPVAL
        this.m_gresp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_storage_to_fire[:] = SPVAL
        this.m_gresp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_xfer_to_fire[:] = SPVAL
        this.m_cpool_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_cpool_to_fire[:] = SPVAL
        this.m_leafc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_to_litter_fire[:] = SPVAL
        this.m_leafc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_storage_to_litter_fire[:] = SPVAL
        this.m_leafc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_leafc_xfer_to_litter_fire[:] = SPVAL
        this.m_livestemc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_to_litter_fire[:] = SPVAL
        this.m_livestemc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_storage_to_litter_fire[:] = SPVAL
        this.m_livestemc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_xfer_to_litter_fire[:] = SPVAL
        this.m_livestemc_to_deadstemc_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livestemc_to_deadstemc_fire[:] = SPVAL
        this.m_deadstemc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_to_litter_fire[:] = SPVAL
        this.m_deadstemc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_storage_to_litter_fire[:] = SPVAL
        this.m_deadstemc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadstemc_xfer_to_litter_fire[:] = SPVAL
        this.m_frootc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_to_litter_fire[:] = SPVAL
        this.m_frootc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_storage_to_litter_fire[:] = SPVAL
        this.m_frootc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_frootc_xfer_to_litter_fire[:] = SPVAL
        this.m_livecrootc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_to_litter_fire[:] = SPVAL
        this.m_livecrootc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_storage_to_litter_fire[:] = SPVAL
        this.m_livecrootc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_xfer_to_litter_fire[:] = SPVAL
        this.m_livecrootc_to_deadcrootc_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_livecrootc_to_deadcrootc_fire[:] = SPVAL
        this.m_deadcrootc_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_to_litter_fire[:] = SPVAL
        this.m_deadcrootc_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_storage_to_litter_fire[:] = SPVAL
        this.m_deadcrootc_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_deadcrootc_xfer_to_litter_fire[:] = SPVAL
        this.m_gresp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_storage_to_litter_fire[:] = SPVAL
        this.m_gresp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_gresp_xfer_to_litter_fire[:] = SPVAL
        this.m_cpool_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.m_cpool_to_litter_fire[:] = SPVAL
        this.grainc_xfer_to_grainc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc_xfer_to_grainc[:] = SPVAL
        this.leafc_xfer_to_leafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_xfer_to_leafc[:] = SPVAL
        this.frootc_xfer_to_frootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_xfer_to_frootc[:] = SPVAL
        this.livestemc_xfer_to_livestemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_xfer_to_livestemc[:] = SPVAL
        this.deadstemc_xfer_to_deadstemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadstemc_xfer_to_deadstemc[:] = SPVAL
        this.livecrootc_xfer_to_livecrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc_xfer_to_livecrootc[:] = SPVAL
        this.deadcrootc_xfer_to_deadcrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadcrootc_xfer_to_deadcrootc[:] = SPVAL
        this.leafc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_to_litter[:] = SPVAL
        this.frootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_to_litter[:] = SPVAL
        this.livestemc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_to_litter[:] = SPVAL
        this.grainc_to_food = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc_to_food[:] = SPVAL
        this.leaf_mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leaf_mr[:] = SPVAL
        this.froot_mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.froot_mr[:] = SPVAL
        this.livestem_mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestem_mr[:] = SPVAL
        this.livecroot_mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecroot_mr[:] = SPVAL
        this.grain_mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grain_mr[:] = SPVAL
        this.leaf_curmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leaf_curmr[:] = SPVAL
        this.froot_curmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.froot_curmr[:] = SPVAL
        this.livestem_curmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestem_curmr[:] = SPVAL
        this.livecroot_curmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecroot_curmr[:] = SPVAL
        this.grain_curmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grain_curmr[:] = SPVAL
        this.leaf_xsmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leaf_xsmr[:] = SPVAL
        this.froot_xsmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.froot_xsmr[:] = SPVAL
        this.livestem_xsmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestem_xsmr[:] = SPVAL
        this.livecroot_xsmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecroot_xsmr[:] = SPVAL
        this.grain_xsmr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grain_xsmr[:] = SPVAL
        this.xr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xr[:] = SPVAL
        this.psnsun_to_cpool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.psnsun_to_cpool[:] = SPVAL
        this.psnshade_to_cpool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.psnshade_to_cpool[:] = SPVAL
        this.cpool_to_xsmrpool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_xsmrpool[:] = SPVAL
        this.cpool_to_grainc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_grainc[:] = SPVAL
        this.cpool_to_grainc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_grainc_storage[:] = SPVAL
        this.cpool_to_leafc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_leafc[:] = SPVAL
        this.cpool_to_leafc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_leafc_storage[:] = SPVAL
        this.cpool_to_frootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_frootc[:] = SPVAL
        this.cpool_to_frootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_frootc_storage[:] = SPVAL
        this.cpool_to_livestemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_livestemc[:] = SPVAL
        this.cpool_to_livestemc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_livestemc_storage[:] = SPVAL
        this.cpool_to_deadstemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_deadstemc[:] = SPVAL
        this.cpool_to_deadstemc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_deadstemc_storage[:] = SPVAL
        this.cpool_to_livecrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_livecrootc[:] = SPVAL
        this.cpool_to_livecrootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_livecrootc_storage[:] = SPVAL
        this.cpool_to_deadcrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_deadcrootc[:] = SPVAL
        this.cpool_to_deadcrootc_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_deadcrootc_storage[:] = SPVAL
        this.cpool_to_gresp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_to_gresp_storage[:] = SPVAL
        this.xsmrpool_to_atm = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xsmrpool_to_atm[:] = SPVAL
        this.cpool_leaf_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_leaf_gr[:] = SPVAL
        this.cpool_leaf_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_leaf_storage_gr[:] = SPVAL
        this.transfer_leaf_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_leaf_gr[:] = SPVAL
        this.cpool_froot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_froot_gr[:] = SPVAL
        this.cpool_froot_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_froot_storage_gr[:] = SPVAL
        this.transfer_froot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_froot_gr[:] = SPVAL
        this.cpool_livestem_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_livestem_gr[:] = SPVAL
        this.cpool_livestem_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_livestem_storage_gr[:] = SPVAL
        this.transfer_livestem_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_livestem_gr[:] = SPVAL
        this.cpool_deadstem_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_deadstem_gr[:] = SPVAL
        this.cpool_deadstem_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_deadstem_storage_gr[:] = SPVAL
        this.transfer_deadstem_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_deadstem_gr[:] = SPVAL
        this.cpool_livecroot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_livecroot_gr[:] = SPVAL
        this.cpool_livecroot_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_livecroot_storage_gr[:] = SPVAL
        this.transfer_livecroot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_livecroot_gr[:] = SPVAL
        this.cpool_deadcroot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_deadcroot_gr[:] = SPVAL
        this.cpool_deadcroot_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_deadcroot_storage_gr[:] = SPVAL
        this.transfer_deadcroot_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_deadcroot_gr[:] = SPVAL
        this.cpool_grain_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_grain_gr[:] = SPVAL
        this.cpool_grain_storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cpool_grain_storage_gr[:] = SPVAL
        this.transfer_grain_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_grain_gr[:] = SPVAL
        this.grainc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.grainc_storage_to_xfer[:] = SPVAL
        this.leafc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_storage_to_xfer[:] = SPVAL
        this.frootc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_storage_to_xfer[:] = SPVAL
        this.livestemc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_storage_to_xfer[:] = SPVAL
        this.deadstemc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadstemc_storage_to_xfer[:] = SPVAL
        this.livecrootc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc_storage_to_xfer[:] = SPVAL
        this.deadcrootc_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.deadcrootc_storage_to_xfer[:] = SPVAL
        this.gresp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gresp_storage_to_xfer[:] = SPVAL
        this.livestemc_to_deadstemc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livestemc_to_deadstemc[:] = SPVAL
        this.livecrootc_to_deadcrootc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.livecrootc_to_deadcrootc[:] = SPVAL
        this.gpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gpp[:] = SPVAL
        this.gpp_before_downreg = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gpp_before_downreg[:] = SPVAL
        this.mr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.mr[:] = SPVAL
        this.current_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.current_gr[:] = SPVAL
        this.transfer_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.transfer_gr[:] = SPVAL
        this.storage_gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.storage_gr[:] = SPVAL
        this.gr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.gr[:] = SPVAL
        this.ar = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.ar[:] = SPVAL
        this.rr = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.rr[:] = SPVAL
        this.npp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.npp[:] = SPVAL
        this.agnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.agnpp[:] = SPVAL
        this.bgnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.bgnpp[:] = SPVAL
        this.litfall = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.litfall[:] = SPVAL
        this.vegfire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.vegfire[:] = SPVAL
        this.wood_harvestc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.wood_harvestc[:] = SPVAL
        this.cinputs = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.cinputs[:] = SPVAL
        this.coutputs = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.coutputs[:] = SPVAL
        this.plant_calloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.plant_calloc[:] = SPVAL
        this.excess_cflux = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.excess_cflux[:] = SPVAL
        this.prev_leafc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.prev_leafc_to_litter[:] = SPVAL
        this.prev_frootc_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.prev_frootc_to_litter[:] = SPVAL
        this.availc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.availc[:] = SPVAL
        this.xsmrpool_recover = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xsmrpool_recover[:] = SPVAL
        this.xsmrpool_c13ratio = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xsmrpool_c13ratio[:] = SPVAL
        this.xsmrpool_turnover = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.xsmrpool_turnover[:] = SPVAL
        this.frootc_alloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_alloc[:] = SPVAL
        this.frootc_loss = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.frootc_loss[:] = SPVAL
        this.leafc_alloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_alloc[:] = SPVAL
        this.leafc_loss = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.leafc_loss[:] = SPVAL
        this.woodc_alloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.woodc_alloc[:] = SPVAL
        this.woodc_loss = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.woodc_loss[:] = SPVAL
        this.fire_closs = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.fire_closs[:] = SPVAL
        this.crop_seedc_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
        this.crop_seedc_to_leaf[:] = SPVAL
    # B002 <- L5903-L5903
    this.dwt_seedc_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B003 <- L5903-L5903
    this.dwt_seedc_to_leaf[:] = SPVAL
    # B004 <- L5904-L5904
    this.dwt_seedc_to_deadstem = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B005 <- L5904-L5904
    this.dwt_seedc_to_deadstem[:] = SPVAL
    # B006 <- L5905-L5905
    this.dwt_conv_cflux = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B007 <- L5905-L5905
    this.dwt_conv_cflux[:] = SPVAL
    # B008 <- L5906-L5906
    this.dwt_prod10c_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B009 <- L5906-L5906
    this.dwt_prod10c_gain[:] = SPVAL
    # B010 <- L5907-L5907
    this.dwt_prod100c_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B011 <- L5907-L5907
    this.dwt_prod100c_gain[:] = SPVAL
    # B012 <- L5908-L5908
    this.dwt_crop_productc_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B013 <- L5908-L5908
    this.dwt_crop_productc_gain[:] = SPVAL
    # B014 <- L5909-L5909
    this.tempsum_npp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B015 <- L5909-L5909
    this.tempsum_npp[:] = SPVAL
    # B016 <- L5910-L5910
    this.annsum_npp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B017 <- L5910-L5910
    this.annsum_npp[:] = SPVAL
    # B018 <- L5911-L5911
    this.annavg_agnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B019 <- L5911-L5911
    this.annavg_agnpp[:] = SPVAL
    # B020 <- L5912-L5912
    this.annavg_bgnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B021 <- L5912-L5912
    this.annavg_bgnpp[:] = SPVAL
    # B022 <- L5913-L5913
    this.tempavg_agnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B023 <- L5913-L5913
    this.tempavg_agnpp[:] = SPVAL
    # B024 <- L5914-L5914
    this.tempavg_bgnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B025 <- L5914-L5914
    this.tempavg_bgnpp[:] = SPVAL
    # B026 <- L5915-L5915
    this.agwdnpp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B027 <- L5915-L5915
    this.agwdnpp[:] = SPVAL
    # B028 <- L5916-L5916
    this.allocation_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B029 <- L5916-L5916
    this.allocation_leaf[:] = SPVAL
    # B030 <- L5917-L5917
    this.allocation_stem = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B031 <- L5917-L5917
    this.allocation_stem[:] = SPVAL
    # B032 <- L5918-L5918
    this.allocation_froot = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B033 <- L5918-L5918
    this.allocation_froot[:] = SPVAL
    # B034 <- L5923-L7935
    if _elm_varctl.use_fates:
        pass
    elif (_fstr_eq(carbon_type, 'c12')):
        if _elm_varpar.crop_prog:
            this.grainc_to_food[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.woodc_alloc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.woodc_loss[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_loss[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_alloc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_loss[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_alloc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_cpool_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_deadstemc_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_deadcrootc_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_cpool_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_cpool_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leaf_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.froot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestem_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecroot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnsun_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnshade_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gpp_before_downreg[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.current_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ar[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.rr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.npp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.agnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.bgnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.agwdnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfall[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.vegfire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.wood_harvestc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.availc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.plant_calloc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.excess_cflux[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prev_leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prev_frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xsmrpool_recover[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (not _fstr_eq(_elm_varctl.nu_com, 'RD')):
            this.allocation_leaf[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.allocation_stem[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.allocation_froot[begp - 1:endp] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.crop_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_deadstem[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.annsum_npp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c13')):
        this.m_leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leaf_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.froot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestem_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecroot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnsun_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnshade_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.current_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ar[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.rr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.npp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.agnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.bgnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfall[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.vegfire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.crop_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_deadstem[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.xsmrpool_c13ratio[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c14')):
        this.m_leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_leafc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_frootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livestemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadstemc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_livecrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_deadcrootc_to_litter_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_storage_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.m_gresp_xfer_to_fire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_xfer_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_xfer_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_xfer_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_xfer_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_xfer_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_xfer_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_to_litter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leaf_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.froot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestem_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecroot_mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnsun_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.psnshade_to_cpool[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_leafc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_frootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livestemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadstemc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_livecrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_deadcrootc_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_to_gresp_storage[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_leaf_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_leaf_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_froot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_froot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livestem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livestem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadstem_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadstem_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_livecroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_livecroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.cpool_deadcroot_storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_deadcroot_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.leafc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.frootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadstemc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.deadcrootc_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gresp_storage_to_xfer[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livestemc_to_deadstemc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.livecrootc_to_deadcrootc[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.mr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.current_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.transfer_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.storage_gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.gr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ar[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.rr[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.npp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.agnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.bgnpp[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfall[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.vegfire[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.crop_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_leaf[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_seedc_to_deadstem[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B035 <- L7940-L7972
    if (not _elm_varctl.use_fates):
        for p in range(begp, endp + 1):
            l = _veg.veg_pp.landunit[p - 1]
            this.gpp[p - 1] = 0.0
            this.gpp_before_downreg[p - 1] = 0.0
            if _land.lun_pp.ifspecial[l - 1]:
                this.tempsum_npp[p - 1] = SPVAL
                this.annsum_npp[p - 1] = SPVAL
                this.availc[p - 1] = SPVAL
                this.xsmrpool_recover[p - 1] = SPVAL
                this.excess_cflux[p - 1] = SPVAL
                this.plant_calloc[p - 1] = SPVAL
                this.prev_leafc_to_litter[p - 1] = SPVAL
                this.prev_frootc_to_litter[p - 1] = SPVAL
                if _elm_varctl.use_c13:
                    this.xsmrpool_c13ratio[p - 1] = SPVAL
            if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
                this.tempsum_npp[p - 1] = 0.0
                this.annsum_npp[p - 1] = 0.0
                this.availc[p - 1] = 0.0
                this.xsmrpool_recover[p - 1] = 0.0
                this.excess_cflux[p - 1] = 0.0
                this.prev_leafc_to_litter[p - 1] = 0.0
                this.prev_frootc_to_litter[p - 1] = 0.0
                this.plant_calloc[p - 1] = 0.0
    # B036 <- L7975-L7975
    num_special_patch = 0
    # B037 <- L7976-L7983
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_patch = (num_special_patch + 1)
            special_patch[num_special_patch - 1] = p
    # B038 <- L7985-L7985 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B038
    return

def veg_cf_restart(this, bounds, ncid, flag):
    """L7990-L8125 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    j = 0
    c = 0
    readvar = False
    # B001 <- L8009-L8009
    if _elm_varctl.use_fates:
        return ncid
    # B002 <- L8011-L8056
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B003 <- L8058-L8078
    if (_elm_varctl.use_lch4 or _elm_varctl.use_betr):
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B004 <- L8080-L8083
    pass  # restartvar (infra stub)
    # B005 <- L8085-L8088
    pass  # restartvar (infra stub)
    # B006 <- L8090-L8093
    pass  # restartvar (infra stub)
    # B007 <- L8095-L8098
    pass  # restartvar (infra stub)
    # B008 <- L8100-L8103
    pass  # restartvar (infra stub)
    # B009 <- L8105-L8108
    pass  # restartvar (infra stub)
    # B010 <- L8110-L8113
    pass  # restartvar (infra stub)
    # B011 <- L8115-L8118
    pass  # restartvar (infra stub)
    # B012 <- L8120-L8123
    pass  # restartvar (infra stub)
    return ncid

def veg_cf_summary(this, bounds, num_soilp, filter_soilp, num_soilc, filter_soilc, isotope, col_cf_input):
    """L8129-L8513 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    j = 0
    k = 0
    l = 0
    fp = 0
    # B001 <- L8150-L8511 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_cf_input

def veg_cf_summary_rr(this, bounds, num_soilp, filter_soilp, num_soilc, filter_soilc, col_cf_input):
    """L8516-L8559 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fp = 0
    p = 0
    # B001 <- L8535-L8557 AGENT_QUEUE: call to external subroutine 'p2c_1d_filter'
    raise NotImplementedError("call to external subroutine 'p2c_1d_filter'")  # B001
    return col_cf_input

def veg_cf_summary_for_ch4(this, bounds, num_soilp, filter_soilp):
    """L8562-L8622 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fp = 0
    p = 0
    # B001 <- L8579-L8620
    for fp in range(1, num_soilp + 1):
        p = filter_soilp[fp - 1]
        this.agnpp[p - 1] = (((((this.cpool_to_leafc[p - 1] + this.leafc_xfer_to_leafc[p - 1]) + this.cpool_to_livestemc[p - 1]) + this.livestemc_xfer_to_livestemc[p - 1]) + this.cpool_to_deadstemc[p - 1]) + this.deadstemc_xfer_to_deadstemc[p - 1])
        if (_elm_varpar.crop_prog and _pftvarcon.iscft[(_veg.veg_pp.itype[p - 1]) - (0)]):
            this.agnpp[p - 1] = ((this.agnpp[p - 1] + this.cpool_to_grainc[p - 1]) + this.grainc_xfer_to_grainc[p - 1])
        this.bgnpp[p - 1] = (((((this.cpool_to_frootc[p - 1] + this.frootc_xfer_to_frootc[p - 1]) + this.cpool_to_livecrootc[p - 1]) + this.livecrootc_xfer_to_livecrootc[p - 1]) + this.cpool_to_deadcrootc[p - 1]) + this.deadcrootc_xfer_to_deadcrootc[p - 1])
        this.agwdnpp[p - 1] = (((this.cpool_to_livestemc[p - 1] + this.livestemc_xfer_to_livestemc[p - 1]) + this.cpool_to_deadstemc[p - 1]) + this.deadstemc_xfer_to_deadstemc[p - 1])
    return

def veg_cf_setvalues(this, num_patch, filter_patch, value_patch):
    """L8625-L8783 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    # B001 <- L8640-L8734
    if (not _elm_varctl.use_fates):
        for fi in range(1, num_patch + 1):
            i = filter_patch[fi - 1]
            this.leafc_xfer_to_leafc[i - 1] = value_patch
            this.frootc_xfer_to_frootc[i - 1] = value_patch
            this.livestemc_xfer_to_livestemc[i - 1] = value_patch
            this.deadstemc_xfer_to_deadstemc[i - 1] = value_patch
            this.livecrootc_xfer_to_livecrootc[i - 1] = value_patch
            this.deadcrootc_xfer_to_deadcrootc[i - 1] = value_patch
            this.leafc_to_litter[i - 1] = value_patch
            this.frootc_to_litter[i - 1] = value_patch
            this.leaf_mr[i - 1] = value_patch
            this.froot_mr[i - 1] = value_patch
            this.livestem_mr[i - 1] = value_patch
            this.livecroot_mr[i - 1] = value_patch
            this.grain_mr[i - 1] = value_patch
            this.leaf_curmr[i - 1] = value_patch
            this.froot_curmr[i - 1] = value_patch
            this.livestem_curmr[i - 1] = value_patch
            this.livecroot_curmr[i - 1] = value_patch
            this.grain_curmr[i - 1] = value_patch
            this.leaf_xsmr[i - 1] = value_patch
            this.froot_xsmr[i - 1] = value_patch
            this.livestem_xsmr[i - 1] = value_patch
            this.livecroot_xsmr[i - 1] = value_patch
            this.grain_xsmr[i - 1] = value_patch
            this.xr[i - 1] = value_patch
            this.psnsun_to_cpool[i - 1] = value_patch
            this.psnshade_to_cpool[i - 1] = value_patch
            this.cpool_to_xsmrpool[i - 1] = value_patch
            this.cpool_to_leafc[i - 1] = value_patch
            this.cpool_to_leafc_storage[i - 1] = value_patch
            this.cpool_to_frootc[i - 1] = value_patch
            this.cpool_to_frootc_storage[i - 1] = value_patch
            this.cpool_to_livestemc[i - 1] = value_patch
            this.cpool_to_livestemc_storage[i - 1] = value_patch
            this.cpool_to_deadstemc[i - 1] = value_patch
            this.cpool_to_deadstemc_storage[i - 1] = value_patch
            this.cpool_to_livecrootc[i - 1] = value_patch
            this.cpool_to_livecrootc_storage[i - 1] = value_patch
            this.cpool_to_deadcrootc[i - 1] = value_patch
            this.cpool_to_deadcrootc_storage[i - 1] = value_patch
            this.cpool_to_gresp_storage[i - 1] = value_patch
            this.cpool_livestem_gr[i - 1] = value_patch
            this.cpool_livestem_storage_gr[i - 1] = value_patch
            this.transfer_livestem_gr[i - 1] = value_patch
            this.cpool_deadstem_gr[i - 1] = value_patch
            this.cpool_deadstem_storage_gr[i - 1] = value_patch
            this.transfer_deadstem_gr[i - 1] = value_patch
            this.cpool_livecroot_gr[i - 1] = value_patch
            this.cpool_livecroot_storage_gr[i - 1] = value_patch
            this.transfer_livecroot_gr[i - 1] = value_patch
            this.cpool_deadcroot_gr[i - 1] = value_patch
            this.cpool_deadcroot_storage_gr[i - 1] = value_patch
            this.transfer_deadcroot_gr[i - 1] = value_patch
            this.leafc_storage_to_xfer[i - 1] = value_patch
            this.frootc_storage_to_xfer[i - 1] = value_patch
            this.livestemc_storage_to_xfer[i - 1] = value_patch
            this.deadstemc_storage_to_xfer[i - 1] = value_patch
            this.livecrootc_storage_to_xfer[i - 1] = value_patch
            this.deadcrootc_storage_to_xfer[i - 1] = value_patch
            this.gresp_storage_to_xfer[i - 1] = value_patch
            this.livestemc_to_deadstemc[i - 1] = value_patch
            this.livecrootc_to_deadcrootc[i - 1] = value_patch
            this.gpp[i - 1] = value_patch
            this.gpp_before_downreg[i - 1] = value_patch
            this.mr[i - 1] = value_patch
            this.current_gr[i - 1] = value_patch
            this.transfer_gr[i - 1] = value_patch
            this.storage_gr[i - 1] = value_patch
            this.gr[i - 1] = value_patch
            this.ar[i - 1] = value_patch
            this.rr[i - 1] = value_patch
            this.npp[i - 1] = value_patch
            this.agnpp[i - 1] = value_patch
            this.bgnpp[i - 1] = value_patch
            this.agwdnpp[i - 1] = value_patch
            this.litfall[i - 1] = value_patch
            this.vegfire[i - 1] = value_patch
            this.wood_harvestc[i - 1] = value_patch
            this.cinputs[i - 1] = value_patch
            this.coutputs[i - 1] = value_patch
            this.fire_closs[i - 1] = value_patch
            this.frootc_alloc[i - 1] = value_patch
            this.frootc_loss[i - 1] = value_patch
            this.leafc_alloc[i - 1] = value_patch
            this.leafc_loss[i - 1] = value_patch
            this.woodc_alloc[i - 1] = value_patch
            this.woodc_loss[i - 1] = value_patch
            this.xsmrpool_turnover[i - 1] = value_patch
    # B002 <- L8736-L8751
    if _elm_varpar.crop_prog:
        for fi in range(1, num_patch + 1):
            i = filter_patch[fi - 1]
            this.xsmrpool_to_atm[i - 1] = value_patch
            this.livestemc_to_litter[i - 1] = value_patch
            this.grainc_to_food[i - 1] = value_patch
            this.grainc_xfer_to_grainc[i - 1] = value_patch
            this.cpool_to_grainc[i - 1] = value_patch
            this.cpool_to_grainc_storage[i - 1] = value_patch
            this.cpool_grain_gr[i - 1] = value_patch
            this.cpool_grain_storage_gr[i - 1] = value_patch
            this.transfer_grain_gr[i - 1] = value_patch
            this.grainc_storage_to_xfer[i - 1] = value_patch
            this.crop_seedc_to_leaf[i - 1] = value_patch
    # B003 <- L8753-L8782
    for fi in range(1, num_patch + 1):
        i = filter_patch[fi - 1]
        this.hrv_leafc_to_litter[i - 1] = value_patch
        this.hrv_leafc_storage_to_litter[i - 1] = value_patch
        this.hrv_leafc_xfer_to_litter[i - 1] = value_patch
        this.hrv_frootc_to_litter[i - 1] = value_patch
        this.hrv_frootc_storage_to_litter[i - 1] = value_patch
        this.hrv_frootc_xfer_to_litter[i - 1] = value_patch
        this.hrv_livestemc_to_litter[i - 1] = value_patch
        this.hrv_livestemc_storage_to_litter[i - 1] = value_patch
        this.hrv_livestemc_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadstemc_to_prod10c[i - 1] = value_patch
        this.hrv_deadstemc_to_prod100c[i - 1] = value_patch
        this.hrv_leafc_to_prod1c[i - 1] = value_patch
        this.hrv_livestemc_to_prod1c[i - 1] = value_patch
        this.hrv_grainc_to_prod1c[i - 1] = value_patch
        this.hrv_cropc_to_prod1c[i - 1] = value_patch
        this.hrv_deadstemc_storage_to_litter[i - 1] = value_patch
        this.hrv_deadstemc_xfer_to_litter[i - 1] = value_patch
        this.hrv_livecrootc_to_litter[i - 1] = value_patch
        this.hrv_livecrootc_storage_to_litter[i - 1] = value_patch
        this.hrv_livecrootc_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadcrootc_to_litter[i - 1] = value_patch
        this.hrv_deadcrootc_storage_to_litter[i - 1] = value_patch
        this.hrv_deadcrootc_xfer_to_litter[i - 1] = value_patch
        this.hrv_gresp_storage_to_litter[i - 1] = value_patch
        this.hrv_gresp_xfer_to_litter[i - 1] = value_patch
        this.hrv_xsmrpool_to_atm[i - 1] = value_patch
        this.hrv_cpool_to_litter[i - 1] = value_patch
    return

def veg_cf_clean(this):
    """L8786-L8792 subroutine (machine-translated)."""
    return

def veg_nf_init(this, begp, endp):
    """L8797-L9521 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    fp = 0
    num_special_patch = 0
    special_patch = np.zeros((endp - begp + 1,), dtype=np.int32)
    # B001 <- L8813-L8813
    this.m_leafn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L8813-L8813
    this.m_leafn_to_litter[:] = SPVAL
    # B003 <- L8814-L8814
    this.m_frootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L8814-L8814
    this.m_frootn_to_litter[:] = SPVAL
    # B005 <- L8815-L8815
    this.m_leafn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L8815-L8815
    this.m_leafn_storage_to_litter[:] = SPVAL
    # B007 <- L8816-L8816
    this.m_frootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L8816-L8816
    this.m_frootn_storage_to_litter[:] = SPVAL
    # B009 <- L8817-L8817
    this.m_livestemn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L8817-L8817
    this.m_livestemn_storage_to_litter[:] = SPVAL
    # B011 <- L8818-L8818
    this.m_deadstemn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L8818-L8818
    this.m_deadstemn_storage_to_litter[:] = SPVAL
    # B013 <- L8819-L8819
    this.m_livecrootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L8819-L8819
    this.m_livecrootn_storage_to_litter[:] = SPVAL
    # B015 <- L8820-L8820
    this.m_deadcrootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L8820-L8820
    this.m_deadcrootn_storage_to_litter[:] = SPVAL
    # B017 <- L8821-L8821
    this.m_leafn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L8821-L8821
    this.m_leafn_xfer_to_litter[:] = SPVAL
    # B019 <- L8822-L8822
    this.m_frootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L8822-L8822
    this.m_frootn_xfer_to_litter[:] = SPVAL
    # B021 <- L8823-L8823
    this.m_livestemn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L8823-L8823
    this.m_livestemn_xfer_to_litter[:] = SPVAL
    # B023 <- L8824-L8824
    this.m_deadstemn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L8824-L8824
    this.m_deadstemn_xfer_to_litter[:] = SPVAL
    # B025 <- L8825-L8825
    this.m_livecrootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L8825-L8825
    this.m_livecrootn_xfer_to_litter[:] = SPVAL
    # B027 <- L8826-L8826
    this.m_deadcrootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L8826-L8826
    this.m_deadcrootn_xfer_to_litter[:] = SPVAL
    # B029 <- L8827-L8827
    this.m_livestemn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L8827-L8827
    this.m_livestemn_to_litter[:] = SPVAL
    # B031 <- L8828-L8828
    this.m_deadstemn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L8828-L8828
    this.m_deadstemn_to_litter[:] = SPVAL
    # B033 <- L8829-L8829
    this.m_livecrootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L8829-L8829
    this.m_livecrootn_to_litter[:] = SPVAL
    # B035 <- L8830-L8830
    this.m_deadcrootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L8830-L8830
    this.m_deadcrootn_to_litter[:] = SPVAL
    # B037 <- L8831-L8831
    this.m_retransn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L8831-L8831
    this.m_retransn_to_litter[:] = SPVAL
    # B039 <- L8832-L8832
    this.m_npool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L8832-L8832
    this.m_npool_to_litter[:] = SPVAL
    # B041 <- L8833-L8833
    this.hrv_leafn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L8833-L8833
    this.hrv_leafn_to_litter[:] = SPVAL
    # B043 <- L8834-L8834
    this.hrv_frootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L8834-L8834
    this.hrv_frootn_to_litter[:] = SPVAL
    # B045 <- L8835-L8835
    this.hrv_leafn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L8835-L8835
    this.hrv_leafn_storage_to_litter[:] = SPVAL
    # B047 <- L8836-L8836
    this.hrv_frootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L8836-L8836
    this.hrv_frootn_storage_to_litter[:] = SPVAL
    # B049 <- L8837-L8837
    this.hrv_livestemn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L8837-L8837
    this.hrv_livestemn_storage_to_litter[:] = SPVAL
    # B051 <- L8838-L8838
    this.hrv_deadstemn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L8838-L8838
    this.hrv_deadstemn_storage_to_litter[:] = SPVAL
    # B053 <- L8839-L8839
    this.hrv_livecrootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L8839-L8839
    this.hrv_livecrootn_storage_to_litter[:] = SPVAL
    # B055 <- L8840-L8840
    this.hrv_deadcrootn_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L8840-L8840
    this.hrv_deadcrootn_storage_to_litter[:] = SPVAL
    # B057 <- L8841-L8841
    this.hrv_leafn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L8841-L8841
    this.hrv_leafn_xfer_to_litter[:] = SPVAL
    # B059 <- L8842-L8842
    this.hrv_frootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B060 <- L8842-L8842
    this.hrv_frootn_xfer_to_litter[:] = SPVAL
    # B061 <- L8843-L8843
    this.hrv_livestemn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L8843-L8843
    this.hrv_livestemn_xfer_to_litter[:] = SPVAL
    # B063 <- L8844-L8844
    this.hrv_deadstemn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L8844-L8844
    this.hrv_deadstemn_xfer_to_litter[:] = SPVAL
    # B065 <- L8845-L8845
    this.hrv_livecrootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L8845-L8845
    this.hrv_livecrootn_xfer_to_litter[:] = SPVAL
    # B067 <- L8846-L8846
    this.hrv_deadcrootn_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L8846-L8846
    this.hrv_deadcrootn_xfer_to_litter[:] = SPVAL
    # B069 <- L8847-L8847
    this.hrv_livestemn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L8847-L8847
    this.hrv_livestemn_to_litter[:] = SPVAL
    # B071 <- L8848-L8848
    this.hrv_deadstemn_to_prod10n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B072 <- L8848-L8848
    this.hrv_deadstemn_to_prod10n[:] = SPVAL
    # B073 <- L8849-L8849
    this.hrv_deadstemn_to_prod100n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L8849-L8849
    this.hrv_deadstemn_to_prod100n[:] = SPVAL
    # B075 <- L8850-L8850
    this.hrv_leafn_to_prod1n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B076 <- L8850-L8850
    this.hrv_leafn_to_prod1n[:] = SPVAL
    # B077 <- L8851-L8851
    this.hrv_livestemn_to_prod1n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L8851-L8851
    this.hrv_livestemn_to_prod1n[:] = SPVAL
    # B079 <- L8852-L8852
    this.hrv_grainn_to_prod1n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B080 <- L8852-L8852
    this.hrv_grainn_to_prod1n[:] = SPVAL
    # B081 <- L8853-L8853
    this.hrv_cropn_to_prod1n = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B082 <- L8853-L8853
    this.hrv_cropn_to_prod1n[:] = SPVAL
    # B083 <- L8854-L8854
    this.hrv_livecrootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B084 <- L8854-L8854
    this.hrv_livecrootn_to_litter[:] = SPVAL
    # B085 <- L8855-L8855
    this.hrv_deadcrootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B086 <- L8855-L8855
    this.hrv_deadcrootn_to_litter[:] = SPVAL
    # B087 <- L8856-L8856
    this.hrv_retransn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B088 <- L8856-L8856
    this.hrv_retransn_to_litter[:] = SPVAL
    # B089 <- L8857-L8857
    this.hrv_npool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B090 <- L8857-L8857
    this.hrv_npool_to_litter[:] = SPVAL
    # B091 <- L8858-L8858
    this.m_leafn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B092 <- L8858-L8858
    this.m_leafn_to_fire[:] = SPVAL
    # B093 <- L8859-L8859
    this.m_leafn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B094 <- L8859-L8859
    this.m_leafn_storage_to_fire[:] = SPVAL
    # B095 <- L8860-L8860
    this.m_leafn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B096 <- L8860-L8860
    this.m_leafn_xfer_to_fire[:] = SPVAL
    # B097 <- L8861-L8861
    this.m_livestemn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B098 <- L8861-L8861
    this.m_livestemn_to_fire[:] = SPVAL
    # B099 <- L8862-L8862
    this.m_livestemn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B100 <- L8862-L8862
    this.m_livestemn_storage_to_fire[:] = SPVAL
    # B101 <- L8863-L8863
    this.m_livestemn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B102 <- L8863-L8863
    this.m_livestemn_xfer_to_fire[:] = SPVAL
    # B103 <- L8864-L8864
    this.m_deadstemn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B104 <- L8864-L8864
    this.m_deadstemn_to_fire[:] = SPVAL
    # B105 <- L8865-L8865
    this.m_deadstemn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B106 <- L8865-L8865
    this.m_deadstemn_storage_to_fire[:] = SPVAL
    # B107 <- L8866-L8866
    this.m_deadstemn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B108 <- L8866-L8866
    this.m_deadstemn_xfer_to_fire[:] = SPVAL
    # B109 <- L8867-L8867
    this.m_frootn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B110 <- L8867-L8867
    this.m_frootn_to_fire[:] = SPVAL
    # B111 <- L8868-L8868
    this.m_frootn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B112 <- L8868-L8868
    this.m_frootn_storage_to_fire[:] = SPVAL
    # B113 <- L8869-L8869
    this.m_frootn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B114 <- L8869-L8869
    this.m_frootn_xfer_to_fire[:] = SPVAL
    # B115 <- L8870-L8870
    this.m_livecrootn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B116 <- L8870-L8870
    this.m_livecrootn_to_fire[:] = SPVAL
    # B117 <- L8871-L8871
    this.m_livecrootn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B118 <- L8871-L8871
    this.m_livecrootn_storage_to_fire[:] = SPVAL
    # B119 <- L8872-L8872
    this.m_livecrootn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B120 <- L8872-L8872
    this.m_livecrootn_xfer_to_fire[:] = SPVAL
    # B121 <- L8873-L8873
    this.m_deadcrootn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B122 <- L8873-L8873
    this.m_deadcrootn_to_fire[:] = SPVAL
    # B123 <- L8874-L8874
    this.m_deadcrootn_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B124 <- L8874-L8874
    this.m_deadcrootn_storage_to_fire[:] = SPVAL
    # B125 <- L8875-L8875
    this.m_deadcrootn_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B126 <- L8875-L8875
    this.m_deadcrootn_xfer_to_fire[:] = SPVAL
    # B127 <- L8876-L8876
    this.m_retransn_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B128 <- L8876-L8876
    this.m_retransn_to_fire[:] = SPVAL
    # B129 <- L8877-L8877
    this.m_npool_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B130 <- L8877-L8877
    this.m_npool_to_fire[:] = SPVAL
    # B131 <- L8878-L8878
    this.m_leafn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B132 <- L8878-L8878
    this.m_leafn_to_litter_fire[:] = SPVAL
    # B133 <- L8879-L8879
    this.m_leafn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B134 <- L8879-L8879
    this.m_leafn_storage_to_litter_fire[:] = SPVAL
    # B135 <- L8880-L8880
    this.m_leafn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B136 <- L8880-L8880
    this.m_leafn_xfer_to_litter_fire[:] = SPVAL
    # B137 <- L8881-L8881
    this.m_livestemn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B138 <- L8881-L8881
    this.m_livestemn_to_litter_fire[:] = SPVAL
    # B139 <- L8882-L8882
    this.m_livestemn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B140 <- L8882-L8882
    this.m_livestemn_storage_to_litter_fire[:] = SPVAL
    # B141 <- L8883-L8883
    this.m_livestemn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B142 <- L8883-L8883
    this.m_livestemn_xfer_to_litter_fire[:] = SPVAL
    # B143 <- L8884-L8884
    this.m_livestemn_to_deadstemn_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B144 <- L8884-L8884
    this.m_livestemn_to_deadstemn_fire[:] = SPVAL
    # B145 <- L8885-L8885
    this.m_deadstemn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B146 <- L8885-L8885
    this.m_deadstemn_to_litter_fire[:] = SPVAL
    # B147 <- L8886-L8886
    this.m_deadstemn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B148 <- L8886-L8886
    this.m_deadstemn_storage_to_litter_fire[:] = SPVAL
    # B149 <- L8887-L8887
    this.m_deadstemn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B150 <- L8887-L8887
    this.m_deadstemn_xfer_to_litter_fire[:] = SPVAL
    # B151 <- L8888-L8888
    this.m_frootn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B152 <- L8888-L8888
    this.m_frootn_to_litter_fire[:] = SPVAL
    # B153 <- L8889-L8889
    this.m_frootn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B154 <- L8889-L8889
    this.m_frootn_storage_to_litter_fire[:] = SPVAL
    # B155 <- L8890-L8890
    this.m_frootn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B156 <- L8890-L8890
    this.m_frootn_xfer_to_litter_fire[:] = SPVAL
    # B157 <- L8891-L8891
    this.m_livecrootn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B158 <- L8891-L8891
    this.m_livecrootn_to_litter_fire[:] = SPVAL
    # B159 <- L8892-L8892
    this.m_livecrootn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B160 <- L8892-L8892
    this.m_livecrootn_storage_to_litter_fire[:] = SPVAL
    # B161 <- L8893-L8893
    this.m_livecrootn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B162 <- L8893-L8893
    this.m_livecrootn_xfer_to_litter_fire[:] = SPVAL
    # B163 <- L8894-L8894
    this.m_livecrootn_to_deadcrootn_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B164 <- L8894-L8894
    this.m_livecrootn_to_deadcrootn_fire[:] = SPVAL
    # B165 <- L8895-L8895
    this.m_deadcrootn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B166 <- L8895-L8895
    this.m_deadcrootn_to_litter_fire[:] = SPVAL
    # B167 <- L8896-L8896
    this.m_deadcrootn_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B168 <- L8896-L8896
    this.m_deadcrootn_storage_to_litter_fire[:] = SPVAL
    # B169 <- L8897-L8897
    this.m_deadcrootn_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B170 <- L8897-L8897
    this.m_deadcrootn_xfer_to_litter_fire[:] = SPVAL
    # B171 <- L8898-L8898
    this.m_retransn_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B172 <- L8898-L8898
    this.m_retransn_to_litter_fire[:] = SPVAL
    # B173 <- L8899-L8899
    this.m_npool_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B174 <- L8899-L8899
    this.m_npool_to_litter_fire[:] = SPVAL
    # B175 <- L8900-L8900
    this.leafn_xfer_to_leafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B176 <- L8900-L8900
    this.leafn_xfer_to_leafn[:] = SPVAL
    # B177 <- L8901-L8901
    this.frootn_xfer_to_frootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B178 <- L8901-L8901
    this.frootn_xfer_to_frootn[:] = SPVAL
    # B179 <- L8902-L8902
    this.livestemn_xfer_to_livestemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B180 <- L8902-L8902
    this.livestemn_xfer_to_livestemn[:] = SPVAL
    # B181 <- L8903-L8903
    this.deadstemn_xfer_to_deadstemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B182 <- L8903-L8903
    this.deadstemn_xfer_to_deadstemn[:] = SPVAL
    # B183 <- L8904-L8904
    this.livecrootn_xfer_to_livecrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B184 <- L8904-L8904
    this.livecrootn_xfer_to_livecrootn[:] = SPVAL
    # B185 <- L8905-L8905
    this.deadcrootn_xfer_to_deadcrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B186 <- L8905-L8905
    this.deadcrootn_xfer_to_deadcrootn[:] = SPVAL
    # B187 <- L8906-L8906
    this.leafn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B188 <- L8906-L8906
    this.leafn_to_litter[:] = SPVAL
    # B189 <- L8907-L8907
    this.leafn_to_retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B190 <- L8907-L8907
    this.leafn_to_retransn[:] = SPVAL
    # B191 <- L8908-L8908
    this.frootn_to_retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B192 <- L8908-L8908
    this.frootn_to_retransn[:] = SPVAL
    # B193 <- L8909-L8909
    this.frootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B194 <- L8909-L8909
    this.frootn_to_litter[:] = SPVAL
    # B195 <- L8910-L8910
    this.retransn_to_npool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B196 <- L8910-L8910
    this.retransn_to_npool[:] = SPVAL
    # B197 <- L8911-L8911
    this.sminn_to_npool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B198 <- L8911-L8911
    this.sminn_to_npool[:] = SPVAL
    # B199 <- L8912-L8912
    this.npool_to_leafn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B200 <- L8912-L8912
    this.npool_to_leafn[:] = SPVAL
    # B201 <- L8913-L8913
    this.npool_to_leafn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B202 <- L8913-L8913
    this.npool_to_leafn_storage[:] = SPVAL
    # B203 <- L8914-L8914
    this.npool_to_frootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B204 <- L8914-L8914
    this.npool_to_frootn[:] = SPVAL
    # B205 <- L8915-L8915
    this.npool_to_frootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B206 <- L8915-L8915
    this.npool_to_frootn_storage[:] = SPVAL
    # B207 <- L8916-L8916
    this.npool_to_livestemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B208 <- L8916-L8916
    this.npool_to_livestemn[:] = SPVAL
    # B209 <- L8917-L8917
    this.npool_to_livestemn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B210 <- L8917-L8917
    this.npool_to_livestemn_storage[:] = SPVAL
    # B211 <- L8918-L8918
    this.npool_to_deadstemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B212 <- L8918-L8918
    this.npool_to_deadstemn[:] = SPVAL
    # B213 <- L8919-L8919
    this.npool_to_deadstemn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B214 <- L8919-L8919
    this.npool_to_deadstemn_storage[:] = SPVAL
    # B215 <- L8920-L8920
    this.npool_to_livecrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B216 <- L8920-L8920
    this.npool_to_livecrootn[:] = SPVAL
    # B217 <- L8921-L8921
    this.npool_to_livecrootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B218 <- L8921-L8921
    this.npool_to_livecrootn_storage[:] = SPVAL
    # B219 <- L8922-L8922
    this.npool_to_deadcrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B220 <- L8922-L8922
    this.npool_to_deadcrootn[:] = SPVAL
    # B221 <- L8923-L8923
    this.npool_to_deadcrootn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B222 <- L8923-L8923
    this.npool_to_deadcrootn_storage[:] = SPVAL
    # B223 <- L8924-L8924
    this.leafn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B224 <- L8924-L8924
    this.leafn_storage_to_xfer[:] = SPVAL
    # B225 <- L8925-L8925
    this.frootn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B226 <- L8925-L8925
    this.frootn_storage_to_xfer[:] = SPVAL
    # B227 <- L8926-L8926
    this.livestemn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B228 <- L8926-L8926
    this.livestemn_storage_to_xfer[:] = SPVAL
    # B229 <- L8927-L8927
    this.deadstemn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B230 <- L8927-L8927
    this.deadstemn_storage_to_xfer[:] = SPVAL
    # B231 <- L8928-L8928
    this.livecrootn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B232 <- L8928-L8928
    this.livecrootn_storage_to_xfer[:] = SPVAL
    # B233 <- L8929-L8929
    this.deadcrootn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B234 <- L8929-L8929
    this.deadcrootn_storage_to_xfer[:] = SPVAL
    # B235 <- L8930-L8930
    this.livestemn_to_deadstemn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B236 <- L8930-L8930
    this.livestemn_to_deadstemn[:] = SPVAL
    # B237 <- L8931-L8931
    this.livestemn_to_retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B238 <- L8931-L8931
    this.livestemn_to_retransn[:] = SPVAL
    # B239 <- L8932-L8932
    this.livecrootn_to_deadcrootn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B240 <- L8932-L8932
    this.livecrootn_to_deadcrootn[:] = SPVAL
    # B241 <- L8933-L8933
    this.livecrootn_to_retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B242 <- L8933-L8933
    this.livecrootn_to_retransn[:] = SPVAL
    # B243 <- L8934-L8934
    this.ndeploy = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B244 <- L8934-L8934
    this.ndeploy[:] = SPVAL
    # B245 <- L8935-L8935
    this.wood_harvestn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B246 <- L8935-L8935
    this.wood_harvestn[:] = SPVAL
    # B247 <- L8936-L8936
    this.fire_nloss = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B248 <- L8936-L8936
    this.fire_nloss[:] = SPVAL
    # B249 <- L8937-L8937
    this.npool_to_grainn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B250 <- L8937-L8937
    this.npool_to_grainn[:] = SPVAL
    # B251 <- L8938-L8938
    this.npool_to_grainn_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B252 <- L8938-L8938
    this.npool_to_grainn_storage[:] = SPVAL
    # B253 <- L8939-L8939
    this.livestemn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B254 <- L8939-L8939
    this.livestemn_to_litter[:] = SPVAL
    # B255 <- L8940-L8940
    this.grainn_to_food = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B256 <- L8940-L8940
    this.grainn_to_food[:] = SPVAL
    # B257 <- L8941-L8941
    this.grainn_xfer_to_grainn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B258 <- L8941-L8941
    this.grainn_xfer_to_grainn[:] = SPVAL
    # B259 <- L8942-L8942
    this.grainn_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B260 <- L8942-L8942
    this.grainn_storage_to_xfer[:] = SPVAL
    # B261 <- L8943-L8943
    this.synthfert = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B262 <- L8943-L8943
    this.synthfert[:] = SPVAL
    # B263 <- L8944-L8944
    this.manure = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B264 <- L8944-L8944
    this.manure[:] = SPVAL
    # B265 <- L8945-L8945
    this.nfertilization = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B266 <- L8945-L8945
    this.nfertilization[:] = SPVAL
    # B267 <- L8946-L8946
    this.fert_counter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B268 <- L8946-L8946
    this.fert_counter[:] = SPVAL
    # B269 <- L8947-L8947
    this.soyfixn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B270 <- L8947-L8947
    this.soyfixn[:] = SPVAL
    # B271 <- L8948-L8948
    this.nfix_to_plantn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B272 <- L8948-L8948
    this.nfix_to_plantn[:] = SPVAL
    # B273 <- L8949-L8949
    this.crop_seedn_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B274 <- L8949-L8949
    this.crop_seedn_to_leaf[:] = SPVAL
    # B275 <- L8950-L8950
    this.dwt_seedn_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B276 <- L8950-L8950
    this.dwt_seedn_to_leaf[:] = SPVAL
    # B277 <- L8951-L8951
    this.dwt_seedn_to_deadstem = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B278 <- L8951-L8951
    this.dwt_seedn_to_deadstem[:] = SPVAL
    # B279 <- L8952-L8952
    this.dwt_conv_nflux = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B280 <- L8952-L8952
    this.dwt_conv_nflux[:] = SPVAL
    # B281 <- L8953-L8953
    this.dwt_prod10n_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B282 <- L8953-L8953
    this.dwt_prod10n_gain[:] = SPVAL
    # B283 <- L8954-L8954
    this.dwt_prod100n_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B284 <- L8954-L8954
    this.dwt_prod100n_gain[:] = SPVAL
    # B285 <- L8955-L8955
    this.dwt_crop_productn_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B286 <- L8955-L8955
    this.dwt_crop_productn_gain[:] = SPVAL
    # B287 <- L8956-L8956
    this.dwt_seedn_to_npool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B288 <- L8956-L8956
    this.dwt_seedn_to_npool[:] = SPVAL
    # B289 <- L8957-L8957
    this.plant_ndemand = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B290 <- L8957-L8957
    this.plant_ndemand[:] = SPVAL
    # B291 <- L8958-L8958
    this.smin_no3_to_plant_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B292 <- L8958-L8958
    this.smin_no3_to_plant_vr[:, :] = SPVAL
    # B293 <- L8959-L8959
    this.smin_nh4_to_plant_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B294 <- L8959-L8959
    this.smin_nh4_to_plant_vr[:, :] = SPVAL
    # B295 <- L8960-L8960
    this.avail_retransn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B296 <- L8960-L8960
    this.avail_retransn[:] = SPVAL
    # B297 <- L8961-L8961
    this.plant_nalloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B298 <- L8961-L8961
    this.plant_nalloc[:] = SPVAL
    # B299 <- L8962-L8962
    this.smin_no3_to_plant = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B300 <- L8962-L8962
    this.smin_no3_to_plant[:] = SPVAL
    # B301 <- L8963-L8963
    this.smin_nh4_to_plant = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B302 <- L8963-L8963
    this.smin_nh4_to_plant[:] = SPVAL
    # B303 <- L8964-L8964
    this.sminn_to_plant = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B304 <- L8964-L8964
    this.sminn_to_plant[:] = SPVAL
    # B305 <- L8965-L8965
    this.plant_nh4demand_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B306 <- L8965-L8965
    this.plant_nh4demand_vr[:, :] = SPVAL
    # B307 <- L8966-L8966
    this.plant_no3demand_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B308 <- L8966-L8966
    this.plant_no3demand_vr[:, :] = SPVAL
    # B309 <- L8967-L8967
    this.plant_ndemand_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B310 <- L8967-L8967
    this.plant_ndemand_vr[:, :] = SPVAL
    # B311 <- L8968-L8968
    this.prev_leafn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B312 <- L8968-L8968
    this.prev_leafn_to_litter[:] = SPVAL
    # B313 <- L8969-L8969
    this.prev_frootn_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B314 <- L8969-L8969
    this.prev_frootn_to_litter[:] = SPVAL
    # B315 <- L8970-L8970
    this.supplement_to_plantn = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B316 <- L8970-L8970
    this.supplement_to_plantn[:] = 0.0
    # B317 <- L8971-L8971
    this.gap_nloss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B318 <- L8971-L8971
    this.gap_nloss_litter[:] = SPVAL
    # B319 <- L8972-L8972
    this.fire_nloss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B320 <- L8972-L8972
    this.fire_nloss_litter[:] = SPVAL
    # B321 <- L8973-L8973
    this.hrv_nloss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B322 <- L8973-L8973
    this.hrv_nloss_litter[:] = SPVAL
    # B323 <- L8974-L8974
    this.sen_nloss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B324 <- L8974-L8974
    this.sen_nloss_litter[:] = SPVAL
    # B325 <- L8981-L8981
    this.m_leafn_to_litter[begp - 1:endp] = SPVAL
    # B326 <- L8982-L8984
    pass  # hist_addfld1d (infra stub)
    # B327 <- L8986-L8986
    this.m_frootn_to_litter[begp - 1:endp] = SPVAL
    # B328 <- L8987-L8989
    pass  # hist_addfld1d (infra stub)
    # B329 <- L8991-L8991
    this.m_leafn_storage_to_litter[begp - 1:endp] = SPVAL
    # B330 <- L8992-L8994
    pass  # hist_addfld1d (infra stub)
    # B331 <- L8996-L8996
    this.m_frootn_storage_to_litter[begp - 1:endp] = SPVAL
    # B332 <- L8997-L8999
    pass  # hist_addfld1d (infra stub)
    # B333 <- L9001-L9001
    this.m_livestemn_storage_to_litter[begp - 1:endp] = SPVAL
    # B334 <- L9002-L9004
    pass  # hist_addfld1d (infra stub)
    # B335 <- L9006-L9006
    this.m_deadstemn_storage_to_litter[begp - 1:endp] = SPVAL
    # B336 <- L9007-L9009
    pass  # hist_addfld1d (infra stub)
    # B337 <- L9011-L9011
    this.m_livecrootn_storage_to_litter[begp - 1:endp] = SPVAL
    # B338 <- L9012-L9014
    pass  # hist_addfld1d (infra stub)
    # B339 <- L9016-L9016
    this.m_deadcrootn_storage_to_litter[begp - 1:endp] = SPVAL
    # B340 <- L9017-L9019
    pass  # hist_addfld1d (infra stub)
    # B341 <- L9021-L9021
    this.m_leafn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B342 <- L9022-L9024
    pass  # hist_addfld1d (infra stub)
    # B343 <- L9026-L9026
    this.m_frootn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B344 <- L9027-L9029
    pass  # hist_addfld1d (infra stub)
    # B345 <- L9031-L9031
    this.m_livestemn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B346 <- L9032-L9034
    pass  # hist_addfld1d (infra stub)
    # B347 <- L9036-L9036
    this.m_deadstemn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B348 <- L9037-L9039
    pass  # hist_addfld1d (infra stub)
    # B349 <- L9041-L9041
    this.m_livecrootn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B350 <- L9042-L9044
    pass  # hist_addfld1d (infra stub)
    # B351 <- L9046-L9046
    this.m_deadcrootn_xfer_to_litter[begp - 1:endp] = SPVAL
    # B352 <- L9047-L9049
    pass  # hist_addfld1d (infra stub)
    # B353 <- L9051-L9051
    this.m_livestemn_to_litter[begp - 1:endp] = SPVAL
    # B354 <- L9052-L9054
    pass  # hist_addfld1d (infra stub)
    # B355 <- L9056-L9056
    this.m_deadstemn_to_litter[begp - 1:endp] = SPVAL
    # B356 <- L9057-L9059
    pass  # hist_addfld1d (infra stub)
    # B357 <- L9061-L9061
    this.m_livecrootn_to_litter[begp - 1:endp] = SPVAL
    # B358 <- L9062-L9064
    pass  # hist_addfld1d (infra stub)
    # B359 <- L9066-L9066
    this.m_deadcrootn_to_litter[begp - 1:endp] = SPVAL
    # B360 <- L9067-L9069
    pass  # hist_addfld1d (infra stub)
    # B361 <- L9071-L9071
    this.m_retransn_to_litter[begp - 1:endp] = SPVAL
    # B362 <- L9072-L9074
    pass  # hist_addfld1d (infra stub)
    # B363 <- L9076-L9076
    this.m_npool_to_litter_fire[begp - 1:endp] = SPVAL
    # B364 <- L9077-L9079
    pass  # hist_addfld1d (infra stub)
    # B365 <- L9081-L9081
    this.m_npool_to_litter[begp - 1:endp] = SPVAL
    # B366 <- L9082-L9084
    pass  # hist_addfld1d (infra stub)
    # B367 <- L9086-L9086
    this.m_leafn_to_fire[begp - 1:endp] = SPVAL
    # B368 <- L9087-L9089
    pass  # hist_addfld1d (infra stub)
    # B369 <- L9091-L9091
    this.m_frootn_to_fire[begp - 1:endp] = SPVAL
    # B370 <- L9092-L9094
    pass  # hist_addfld1d (infra stub)
    # B371 <- L9096-L9096
    this.m_leafn_storage_to_fire[begp - 1:endp] = SPVAL
    # B372 <- L9097-L9099
    pass  # hist_addfld1d (infra stub)
    # B373 <- L9101-L9101
    this.m_frootn_storage_to_fire[begp - 1:endp] = SPVAL
    # B374 <- L9102-L9104
    pass  # hist_addfld1d (infra stub)
    # B375 <- L9106-L9106
    this.m_livestemn_storage_to_fire[begp - 1:endp] = SPVAL
    # B376 <- L9107-L9109
    pass  # hist_addfld1d (infra stub)
    # B377 <- L9111-L9111
    this.m_deadstemn_storage_to_fire[begp - 1:endp] = SPVAL
    # B378 <- L9112-L9114
    pass  # hist_addfld1d (infra stub)
    # B379 <- L9116-L9116
    this.m_livecrootn_storage_to_fire[begp - 1:endp] = SPVAL
    # B380 <- L9117-L9119
    pass  # hist_addfld1d (infra stub)
    # B381 <- L9121-L9121
    this.m_deadcrootn_storage_to_fire[begp - 1:endp] = SPVAL
    # B382 <- L9122-L9124
    pass  # hist_addfld1d (infra stub)
    # B383 <- L9126-L9126
    this.m_leafn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B384 <- L9127-L9129
    pass  # hist_addfld1d (infra stub)
    # B385 <- L9131-L9131
    this.m_frootn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B386 <- L9132-L9134
    pass  # hist_addfld1d (infra stub)
    # B387 <- L9136-L9136
    this.m_livestemn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B388 <- L9137-L9139
    pass  # hist_addfld1d (infra stub)
    # B389 <- L9141-L9141
    this.m_deadstemn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B390 <- L9142-L9144
    pass  # hist_addfld1d (infra stub)
    # B391 <- L9146-L9146
    this.m_livecrootn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B392 <- L9147-L9149
    pass  # hist_addfld1d (infra stub)
    # B393 <- L9151-L9151
    this.m_deadcrootn_xfer_to_fire[begp - 1:endp] = SPVAL
    # B394 <- L9152-L9154
    pass  # hist_addfld1d (infra stub)
    # B395 <- L9156-L9156
    this.m_livestemn_to_fire[begp - 1:endp] = SPVAL
    # B396 <- L9157-L9159
    pass  # hist_addfld1d (infra stub)
    # B397 <- L9161-L9161
    this.m_deadstemn_to_fire[begp - 1:endp] = SPVAL
    # B398 <- L9162-L9164
    pass  # hist_addfld1d (infra stub)
    # B399 <- L9166-L9166
    this.m_deadstemn_to_litter_fire[begp - 1:endp] = SPVAL
    # B400 <- L9167-L9169
    pass  # hist_addfld1d (infra stub)
    # B401 <- L9171-L9171
    this.m_livecrootn_to_fire[begp - 1:endp] = SPVAL
    # B402 <- L9172-L9174
    pass  # hist_addfld1d (infra stub)
    # B403 <- L9176-L9176
    this.m_deadcrootn_to_fire[begp - 1:endp] = SPVAL
    # B404 <- L9177-L9179
    pass  # hist_addfld1d (infra stub)
    # B405 <- L9181-L9181
    this.m_deadcrootn_to_litter_fire[begp - 1:endp] = SPVAL
    # B406 <- L9182-L9184
    pass  # hist_addfld1d (infra stub)
    # B407 <- L9186-L9186
    this.m_retransn_to_fire[begp - 1:endp] = SPVAL
    # B408 <- L9187-L9189
    pass  # hist_addfld1d (infra stub)
    # B409 <- L9191-L9191
    this.m_npool_to_fire[begp - 1:endp] = SPVAL
    # B410 <- L9192-L9194
    pass  # hist_addfld1d (infra stub)
    # B411 <- L9196-L9196
    this.leafn_xfer_to_leafn[begp - 1:endp] = SPVAL
    # B412 <- L9197-L9199
    pass  # hist_addfld1d (infra stub)
    # B413 <- L9201-L9201
    this.frootn_xfer_to_frootn[begp - 1:endp] = SPVAL
    # B414 <- L9202-L9204
    pass  # hist_addfld1d (infra stub)
    # B415 <- L9206-L9206
    this.livestemn_xfer_to_livestemn[begp - 1:endp] = SPVAL
    # B416 <- L9207-L9209
    pass  # hist_addfld1d (infra stub)
    # B417 <- L9211-L9211
    this.deadstemn_xfer_to_deadstemn[begp - 1:endp] = SPVAL
    # B418 <- L9212-L9214
    pass  # hist_addfld1d (infra stub)
    # B419 <- L9216-L9216
    this.livecrootn_xfer_to_livecrootn[begp - 1:endp] = SPVAL
    # B420 <- L9217-L9219
    pass  # hist_addfld1d (infra stub)
    # B421 <- L9221-L9221
    this.deadcrootn_xfer_to_deadcrootn[begp - 1:endp] = SPVAL
    # B422 <- L9222-L9224
    pass  # hist_addfld1d (infra stub)
    # B423 <- L9226-L9226
    this.leafn_to_litter[begp - 1:endp] = SPVAL
    # B424 <- L9227-L9229
    pass  # hist_addfld1d (infra stub)
    # B425 <- L9231-L9231
    this.leafn_to_retransn[begp - 1:endp] = SPVAL
    # B426 <- L9232-L9234
    pass  # hist_addfld1d (infra stub)
    # B427 <- L9236-L9236
    this.frootn_to_litter[begp - 1:endp] = SPVAL
    # B428 <- L9237-L9239
    pass  # hist_addfld1d (infra stub)
    # B429 <- L9241-L9241
    this.retransn_to_npool[begp - 1:endp] = SPVAL
    # B430 <- L9242-L9244
    pass  # hist_addfld1d (infra stub)
    # B431 <- L9246-L9246
    this.sminn_to_npool[begp - 1:endp] = SPVAL
    # B432 <- L9247-L9249
    pass  # hist_addfld1d (infra stub)
    # B433 <- L9251-L9251
    this.npool_to_leafn[begp - 1:endp] = SPVAL
    # B434 <- L9252-L9254
    pass  # hist_addfld1d (infra stub)
    # B435 <- L9256-L9256
    this.npool_to_leafn_storage[begp - 1:endp] = SPVAL
    # B436 <- L9257-L9259
    pass  # hist_addfld1d (infra stub)
    # B437 <- L9261-L9261
    this.npool_to_frootn[begp - 1:endp] = SPVAL
    # B438 <- L9262-L9264
    pass  # hist_addfld1d (infra stub)
    # B439 <- L9266-L9266
    this.npool_to_frootn_storage[begp - 1:endp] = SPVAL
    # B440 <- L9267-L9269
    pass  # hist_addfld1d (infra stub)
    # B441 <- L9271-L9271
    this.npool_to_livestemn[begp - 1:endp] = SPVAL
    # B442 <- L9272-L9274
    pass  # hist_addfld1d (infra stub)
    # B443 <- L9276-L9276
    this.npool_to_livestemn_storage[begp - 1:endp] = SPVAL
    # B444 <- L9277-L9279
    pass  # hist_addfld1d (infra stub)
    # B445 <- L9281-L9281
    this.npool_to_deadstemn[begp - 1:endp] = SPVAL
    # B446 <- L9282-L9284
    pass  # hist_addfld1d (infra stub)
    # B447 <- L9286-L9286
    this.npool_to_deadstemn_storage[begp - 1:endp] = SPVAL
    # B448 <- L9287-L9289
    pass  # hist_addfld1d (infra stub)
    # B449 <- L9291-L9291
    this.npool_to_livecrootn[begp - 1:endp] = SPVAL
    # B450 <- L9292-L9294
    pass  # hist_addfld1d (infra stub)
    # B451 <- L9296-L9296
    this.npool_to_livecrootn_storage[begp - 1:endp] = SPVAL
    # B452 <- L9297-L9299
    pass  # hist_addfld1d (infra stub)
    # B453 <- L9301-L9301
    this.npool_to_deadcrootn[begp - 1:endp] = SPVAL
    # B454 <- L9302-L9304
    pass  # hist_addfld1d (infra stub)
    # B455 <- L9306-L9306
    this.npool_to_deadcrootn_storage[begp - 1:endp] = SPVAL
    # B456 <- L9307-L9309
    pass  # hist_addfld1d (infra stub)
    # B457 <- L9311-L9311
    this.leafn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B458 <- L9312-L9314
    pass  # hist_addfld1d (infra stub)
    # B459 <- L9316-L9316
    this.frootn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B460 <- L9317-L9319
    pass  # hist_addfld1d (infra stub)
    # B461 <- L9321-L9321
    this.livestemn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B462 <- L9322-L9324
    pass  # hist_addfld1d (infra stub)
    # B463 <- L9326-L9326
    this.deadstemn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B464 <- L9327-L9329
    pass  # hist_addfld1d (infra stub)
    # B465 <- L9331-L9331
    this.livecrootn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B466 <- L9332-L9334
    pass  # hist_addfld1d (infra stub)
    # B467 <- L9336-L9336
    this.deadcrootn_storage_to_xfer[begp - 1:endp] = SPVAL
    # B468 <- L9337-L9339
    pass  # hist_addfld1d (infra stub)
    # B469 <- L9341-L9341
    this.livestemn_to_deadstemn[begp - 1:endp] = SPVAL
    # B470 <- L9342-L9344
    pass  # hist_addfld1d (infra stub)
    # B471 <- L9346-L9346
    this.livestemn_to_retransn[begp - 1:endp] = SPVAL
    # B472 <- L9347-L9349
    pass  # hist_addfld1d (infra stub)
    # B473 <- L9351-L9351
    this.livecrootn_to_deadcrootn[begp - 1:endp] = SPVAL
    # B474 <- L9352-L9354
    pass  # hist_addfld1d (infra stub)
    # B475 <- L9356-L9356
    this.livecrootn_to_retransn[begp - 1:endp] = SPVAL
    # B476 <- L9357-L9359
    pass  # hist_addfld1d (infra stub)
    # B477 <- L9361-L9361
    this.ndeploy[begp - 1:endp] = SPVAL
    # B478 <- L9362-L9364
    pass  # hist_addfld1d (infra stub)
    # B479 <- L9366-L9366
    this.wood_harvestn[begp - 1:endp] = SPVAL
    # B480 <- L9367-L9369
    pass  # hist_addfld1d (infra stub)
    # B481 <- L9371-L9371
    this.fire_nloss[begp - 1:endp] = SPVAL
    # B482 <- L9372-L9374
    pass  # hist_addfld1d (infra stub)
    # B483 <- L9376-L9401
    if _elm_varpar.crop_prog:
        this.synthfert[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nfertilization[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.soyfixn[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_counter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B484 <- L9403-L9403
    this.crop_seedn_to_leaf[begp - 1:endp] = SPVAL
    # B485 <- L9404-L9406
    pass  # hist_addfld1d (infra stub)
    # B486 <- L9408-L9408
    this.dwt_seedn_to_leaf[begp - 1:endp] = SPVAL
    # B487 <- L9409-L9413
    pass  # hist_addfld1d (infra stub)
    # B488 <- L9415-L9415
    this.dwt_seedn_to_deadstem[begp - 1:endp] = SPVAL
    # B489 <- L9416-L9420
    pass  # hist_addfld1d (infra stub)
    # B490 <- L9422-L9422
    this.dwt_conv_nflux[begp - 1:endp] = SPVAL
    # B491 <- L9423-L9428
    pass  # hist_addfld1d (infra stub)
    # B492 <- L9430-L9430
    this.dwt_seedn_to_npool[begp - 1:endp] = SPVAL
    # B493 <- L9431-L9433
    pass  # hist_addfld1d (infra stub)
    # B494 <- L9435-L9435
    this.plant_ndemand[begp - 1:endp] = SPVAL
    # B495 <- L9436-L9438
    pass  # hist_addfld1d (infra stub)
    # B496 <- L9440-L9440
    this.avail_retransn[begp - 1:endp] = SPVAL
    # B497 <- L9441-L9443
    pass  # hist_addfld1d (infra stub)
    # B498 <- L9445-L9445
    this.plant_nalloc[begp - 1:endp] = SPVAL
    # B499 <- L9446-L9448
    pass  # hist_addfld1d (infra stub)
    # B500 <- L9450-L9450
    this.gap_nloss_litter[begp - 1:endp] = SPVAL
    # B501 <- L9451-L9453
    pass  # hist_addfld1d (infra stub)
    # B502 <- L9455-L9455
    this.fire_nloss_litter[begp - 1:endp] = SPVAL
    # B503 <- L9456-L9458
    pass  # hist_addfld1d (infra stub)
    # B504 <- L9460-L9460
    this.hrv_nloss_litter[begp - 1:endp] = SPVAL
    # B505 <- L9461-L9463
    pass  # hist_addfld1d (infra stub)
    # B506 <- L9465-L9465
    this.sen_nloss_litter[begp - 1:endp] = SPVAL
    # B507 <- L9466-L9468
    pass  # hist_addfld1d (infra stub)
    # B508 <- L9471-L9471
    this.dwt_prod10n_gain[begp - 1:endp] = SPVAL
    # B509 <- L9472-L9474
    pass  # hist_addfld1d (infra stub)
    # B510 <- L9476-L9476
    this.dwt_prod100n_gain[begp - 1:endp] = SPVAL
    # B511 <- L9477-L9479
    pass  # hist_addfld1d (infra stub)
    # B512 <- L9485-L9485
    num_special_patch = 0
    # B513 <- L9486-L9492
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_patch = (num_special_patch + 1)
            special_patch[num_special_patch - 1] = p
    # B514 <- L9494-L9517
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        this.prev_leafn_to_litter[p - 1] = 0.0
        this.prev_frootn_to_litter[p - 1] = 0.0
        if _elm_varpar.crop_prog:
            this.fert_counter[p - 1] = SPVAL
            this.synthfert[p - 1] = 0.0
            this.manure[p - 1] = 0.0
            this.nfertilization[p - 1] = 0.0
            this.soyfixn[p - 1] = 0.0
        if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
            this.fert_counter[p - 1] = 0.0
        if _land.lun_pp.ifspecial[l - 1]:
            this.plant_ndemand[p - 1] = SPVAL
            this.avail_retransn[p - 1] = SPVAL
            this.plant_nalloc[p - 1] = SPVAL
    # B515 <- L9519-L9519 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B515
    return

def veg_nf_restart(this, bounds, ncid, flag):
    """L9524-L9605 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L9538-L9588
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B002 <- L9590-L9593
    pass  # restartvar (infra stub)
    # B003 <- L9595-L9598
    pass  # restartvar (infra stub)
    # B004 <- L9600-L9603
    pass  # restartvar (infra stub)
    return ncid

def veg_nf_setvalues(this, num_patch, filter_patch, value_patch):
    """L9608-L9712 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    # B001 <- L9623-L9697
    for fi in range(1, num_patch + 1):
        i = filter_patch[fi - 1]
        this.hrv_leafn_to_litter[i - 1] = value_patch
        this.hrv_frootn_to_litter[i - 1] = value_patch
        this.hrv_leafn_storage_to_litter[i - 1] = value_patch
        this.hrv_frootn_storage_to_litter[i - 1] = value_patch
        this.hrv_livestemn_storage_to_litter[i - 1] = value_patch
        this.hrv_deadstemn_storage_to_litter[i - 1] = value_patch
        this.hrv_livecrootn_storage_to_litter[i - 1] = value_patch
        this.hrv_deadcrootn_storage_to_litter[i - 1] = value_patch
        this.hrv_leafn_xfer_to_litter[i - 1] = value_patch
        this.hrv_frootn_xfer_to_litter[i - 1] = value_patch
        this.hrv_livestemn_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadstemn_xfer_to_litter[i - 1] = value_patch
        this.hrv_livecrootn_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadcrootn_xfer_to_litter[i - 1] = value_patch
        this.hrv_livestemn_to_litter[i - 1] = value_patch
        this.hrv_deadstemn_to_prod10n[i - 1] = value_patch
        this.hrv_deadstemn_to_prod100n[i - 1] = value_patch
        this.hrv_leafn_to_prod1n[i - 1] = value_patch
        this.hrv_livestemn_to_prod1n[i - 1] = value_patch
        this.hrv_grainn_to_prod1n[i - 1] = value_patch
        this.hrv_cropn_to_prod1n[i - 1] = value_patch
        this.hrv_livecrootn_to_litter[i - 1] = value_patch
        this.hrv_deadcrootn_to_litter[i - 1] = value_patch
        this.hrv_retransn_to_litter[i - 1] = value_patch
        this.hrv_npool_to_litter[i - 1] = value_patch
        this.leafn_xfer_to_leafn[i - 1] = value_patch
        this.frootn_xfer_to_frootn[i - 1] = value_patch
        this.livestemn_xfer_to_livestemn[i - 1] = value_patch
        this.deadstemn_xfer_to_deadstemn[i - 1] = value_patch
        this.livecrootn_xfer_to_livecrootn[i - 1] = value_patch
        this.deadcrootn_xfer_to_deadcrootn[i - 1] = value_patch
        this.leafn_to_litter[i - 1] = value_patch
        this.leafn_to_retransn[i - 1] = value_patch
        this.frootn_to_litter[i - 1] = value_patch
        this.retransn_to_npool[i - 1] = value_patch
        this.sminn_to_npool[i - 1] = value_patch
        this.npool_to_leafn[i - 1] = value_patch
        this.npool_to_leafn_storage[i - 1] = value_patch
        this.npool_to_frootn[i - 1] = value_patch
        this.npool_to_frootn_storage[i - 1] = value_patch
        this.npool_to_livestemn[i - 1] = value_patch
        this.npool_to_livestemn_storage[i - 1] = value_patch
        this.npool_to_deadstemn[i - 1] = value_patch
        this.npool_to_deadstemn_storage[i - 1] = value_patch
        this.npool_to_livecrootn[i - 1] = value_patch
        this.npool_to_livecrootn_storage[i - 1] = value_patch
        this.npool_to_deadcrootn[i - 1] = value_patch
        this.npool_to_deadcrootn_storage[i - 1] = value_patch
        this.leafn_storage_to_xfer[i - 1] = value_patch
        this.frootn_storage_to_xfer[i - 1] = value_patch
        this.livestemn_storage_to_xfer[i - 1] = value_patch
        this.deadstemn_storage_to_xfer[i - 1] = value_patch
        this.livecrootn_storage_to_xfer[i - 1] = value_patch
        this.deadcrootn_storage_to_xfer[i - 1] = value_patch
        this.livestemn_to_deadstemn[i - 1] = value_patch
        this.livestemn_to_retransn[i - 1] = value_patch
        this.livecrootn_to_deadcrootn[i - 1] = value_patch
        this.livecrootn_to_retransn[i - 1] = value_patch
        this.ndeploy[i - 1] = value_patch
        this.wood_harvestn[i - 1] = value_patch
        this.fire_nloss[i - 1] = value_patch
        this.nfix_to_plantn[i - 1] = value_patch
        this.gap_nloss_litter[i - 1] = value_patch
        this.fire_nloss_litter[i - 1] = value_patch
        this.hrv_nloss_litter[i - 1] = value_patch
        this.sen_nloss_litter[i - 1] = value_patch
        this.crop_seedn_to_leaf[i - 1] = value_patch
        this.livestemn_to_litter[i - 1] = value_patch
    # B002 <- L9699-L9710
    if _elm_varpar.crop_prog:
        for fi in range(1, num_patch + 1):
            i = filter_patch[fi - 1]
            this.grainn_to_food[i - 1] = value_patch
            this.grainn_xfer_to_grainn[i - 1] = value_patch
            this.npool_to_grainn[i - 1] = value_patch
            this.npool_to_grainn_storage[i - 1] = value_patch
            this.grainn_storage_to_xfer[i - 1] = value_patch
            this.soyfixn[i - 1] = value_patch
            this.frootn_to_retransn[i - 1] = value_patch
    return

def veg_nf_summary(this, bounds, num_soilc, filter_soilc, num_soilp, filter_soilp, col_nf):
    """L9715-L9882 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    p = 0
    fp = 0
    # B001 <- L9734-L9880 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_nf

def veg_nf_clean(this):
    """L9885-L9891 subroutine (machine-translated)."""
    return

def veg_pf_init(this, begp, endp):
    """L9896-L10595 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    c = 0
    l = 0
    fp = 0
    num_special_patch = 0
    special_patch = np.zeros((endp - begp + 1,), dtype=np.int32)
    # B001 <- L9912-L9912
    this.m_leafp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B002 <- L9912-L9912
    this.m_leafp_to_litter[:] = SPVAL
    # B003 <- L9913-L9913
    this.m_frootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B004 <- L9913-L9913
    this.m_frootp_to_litter[:] = SPVAL
    # B005 <- L9914-L9914
    this.m_leafp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B006 <- L9914-L9914
    this.m_leafp_storage_to_litter[:] = SPVAL
    # B007 <- L9915-L9915
    this.m_frootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B008 <- L9915-L9915
    this.m_frootp_storage_to_litter[:] = SPVAL
    # B009 <- L9916-L9916
    this.m_livestemp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B010 <- L9916-L9916
    this.m_livestemp_storage_to_litter[:] = SPVAL
    # B011 <- L9917-L9917
    this.m_deadstemp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B012 <- L9917-L9917
    this.m_deadstemp_storage_to_litter[:] = SPVAL
    # B013 <- L9918-L9918
    this.m_livecrootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B014 <- L9918-L9918
    this.m_livecrootp_storage_to_litter[:] = SPVAL
    # B015 <- L9919-L9919
    this.m_deadcrootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B016 <- L9919-L9919
    this.m_deadcrootp_storage_to_litter[:] = SPVAL
    # B017 <- L9920-L9920
    this.m_leafp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B018 <- L9920-L9920
    this.m_leafp_xfer_to_litter[:] = SPVAL
    # B019 <- L9921-L9921
    this.m_frootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B020 <- L9921-L9921
    this.m_frootp_xfer_to_litter[:] = SPVAL
    # B021 <- L9922-L9922
    this.m_livestemp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B022 <- L9922-L9922
    this.m_livestemp_xfer_to_litter[:] = SPVAL
    # B023 <- L9923-L9923
    this.m_deadstemp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B024 <- L9923-L9923
    this.m_deadstemp_xfer_to_litter[:] = SPVAL
    # B025 <- L9924-L9924
    this.m_livecrootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B026 <- L9924-L9924
    this.m_livecrootp_xfer_to_litter[:] = SPVAL
    # B027 <- L9925-L9925
    this.m_deadcrootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B028 <- L9925-L9925
    this.m_deadcrootp_xfer_to_litter[:] = SPVAL
    # B029 <- L9926-L9926
    this.m_livestemp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B030 <- L9926-L9926
    this.m_livestemp_to_litter[:] = SPVAL
    # B031 <- L9927-L9927
    this.m_deadstemp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B032 <- L9927-L9927
    this.m_deadstemp_to_litter[:] = SPVAL
    # B033 <- L9928-L9928
    this.m_livecrootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B034 <- L9928-L9928
    this.m_livecrootp_to_litter[:] = SPVAL
    # B035 <- L9929-L9929
    this.m_deadcrootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B036 <- L9929-L9929
    this.m_deadcrootp_to_litter[:] = SPVAL
    # B037 <- L9930-L9930
    this.m_retransp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B038 <- L9930-L9930
    this.m_retransp_to_litter[:] = SPVAL
    # B039 <- L9931-L9931
    this.m_ppool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B040 <- L9931-L9931
    this.m_ppool_to_litter[:] = SPVAL
    # B041 <- L9932-L9932
    this.hrv_leafp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B042 <- L9932-L9932
    this.hrv_leafp_to_litter[:] = SPVAL
    # B043 <- L9933-L9933
    this.hrv_frootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B044 <- L9933-L9933
    this.hrv_frootp_to_litter[:] = SPVAL
    # B045 <- L9934-L9934
    this.hrv_leafp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B046 <- L9934-L9934
    this.hrv_leafp_storage_to_litter[:] = SPVAL
    # B047 <- L9935-L9935
    this.hrv_frootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B048 <- L9935-L9935
    this.hrv_frootp_storage_to_litter[:] = SPVAL
    # B049 <- L9936-L9936
    this.hrv_livestemp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B050 <- L9936-L9936
    this.hrv_livestemp_storage_to_litter[:] = SPVAL
    # B051 <- L9937-L9937
    this.hrv_deadstemp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B052 <- L9937-L9937
    this.hrv_deadstemp_storage_to_litter[:] = SPVAL
    # B053 <- L9938-L9938
    this.hrv_livecrootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B054 <- L9938-L9938
    this.hrv_livecrootp_storage_to_litter[:] = SPVAL
    # B055 <- L9939-L9939
    this.hrv_deadcrootp_storage_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B056 <- L9939-L9939
    this.hrv_deadcrootp_storage_to_litter[:] = SPVAL
    # B057 <- L9940-L9940
    this.hrv_leafp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B058 <- L9940-L9940
    this.hrv_leafp_xfer_to_litter[:] = SPVAL
    # B059 <- L9941-L9941
    this.hrv_frootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B060 <- L9941-L9941
    this.hrv_frootp_xfer_to_litter[:] = SPVAL
    # B061 <- L9942-L9942
    this.hrv_livestemp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B062 <- L9942-L9942
    this.hrv_livestemp_xfer_to_litter[:] = SPVAL
    # B063 <- L9943-L9943
    this.hrv_deadstemp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B064 <- L9943-L9943
    this.hrv_deadstemp_xfer_to_litter[:] = SPVAL
    # B065 <- L9944-L9944
    this.hrv_livecrootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B066 <- L9944-L9944
    this.hrv_livecrootp_xfer_to_litter[:] = SPVAL
    # B067 <- L9945-L9945
    this.hrv_deadcrootp_xfer_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B068 <- L9945-L9945
    this.hrv_deadcrootp_xfer_to_litter[:] = SPVAL
    # B069 <- L9946-L9946
    this.hrv_livestemp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B070 <- L9946-L9946
    this.hrv_livestemp_to_litter[:] = SPVAL
    # B071 <- L9947-L9947
    this.hrv_deadstemp_to_prod10p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B072 <- L9947-L9947
    this.hrv_deadstemp_to_prod10p[:] = SPVAL
    # B073 <- L9948-L9948
    this.hrv_deadstemp_to_prod100p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B074 <- L9948-L9948
    this.hrv_deadstemp_to_prod100p[:] = SPVAL
    # B075 <- L9949-L9949
    this.hrv_leafp_to_prod1p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B076 <- L9949-L9949
    this.hrv_leafp_to_prod1p[:] = SPVAL
    # B077 <- L9950-L9950
    this.hrv_livestemp_to_prod1p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B078 <- L9950-L9950
    this.hrv_livestemp_to_prod1p[:] = SPVAL
    # B079 <- L9951-L9951
    this.hrv_grainp_to_prod1p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B080 <- L9951-L9951
    this.hrv_grainp_to_prod1p[:] = SPVAL
    # B081 <- L9952-L9952
    this.hrv_cropp_to_prod1p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B082 <- L9952-L9952
    this.hrv_cropp_to_prod1p[:] = SPVAL
    # B083 <- L9953-L9953
    this.hrv_livecrootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B084 <- L9953-L9953
    this.hrv_livecrootp_to_litter[:] = SPVAL
    # B085 <- L9954-L9954
    this.hrv_deadcrootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B086 <- L9954-L9954
    this.hrv_deadcrootp_to_litter[:] = SPVAL
    # B087 <- L9955-L9955
    this.hrv_retransp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B088 <- L9955-L9955
    this.hrv_retransp_to_litter[:] = SPVAL
    # B089 <- L9956-L9956
    this.hrv_ppool_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B090 <- L9956-L9956
    this.hrv_ppool_to_litter[:] = SPVAL
    # B091 <- L9957-L9957
    this.m_leafp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B092 <- L9957-L9957
    this.m_leafp_to_fire[:] = SPVAL
    # B093 <- L9958-L9958
    this.m_leafp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B094 <- L9958-L9958
    this.m_leafp_storage_to_fire[:] = SPVAL
    # B095 <- L9959-L9959
    this.m_leafp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B096 <- L9959-L9959
    this.m_leafp_xfer_to_fire[:] = SPVAL
    # B097 <- L9960-L9960
    this.m_livestemp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B098 <- L9960-L9960
    this.m_livestemp_to_fire[:] = SPVAL
    # B099 <- L9961-L9961
    this.m_livestemp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B100 <- L9961-L9961
    this.m_livestemp_storage_to_fire[:] = SPVAL
    # B101 <- L9962-L9962
    this.m_livestemp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B102 <- L9962-L9962
    this.m_livestemp_xfer_to_fire[:] = SPVAL
    # B103 <- L9963-L9963
    this.m_deadstemp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B104 <- L9963-L9963
    this.m_deadstemp_to_fire[:] = SPVAL
    # B105 <- L9964-L9964
    this.m_deadstemp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B106 <- L9964-L9964
    this.m_deadstemp_storage_to_fire[:] = SPVAL
    # B107 <- L9965-L9965
    this.m_deadstemp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B108 <- L9965-L9965
    this.m_deadstemp_xfer_to_fire[:] = SPVAL
    # B109 <- L9966-L9966
    this.m_frootp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B110 <- L9966-L9966
    this.m_frootp_to_fire[:] = SPVAL
    # B111 <- L9967-L9967
    this.m_frootp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B112 <- L9967-L9967
    this.m_frootp_storage_to_fire[:] = SPVAL
    # B113 <- L9968-L9968
    this.m_frootp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B114 <- L9968-L9968
    this.m_frootp_xfer_to_fire[:] = SPVAL
    # B115 <- L9969-L9969
    this.m_livecrootp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B116 <- L9969-L9969
    this.m_livecrootp_to_fire[:] = SPVAL
    # B117 <- L9970-L9970
    this.m_livecrootp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B118 <- L9970-L9970
    this.m_livecrootp_storage_to_fire[:] = SPVAL
    # B119 <- L9971-L9971
    this.m_livecrootp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B120 <- L9971-L9971
    this.m_livecrootp_xfer_to_fire[:] = SPVAL
    # B121 <- L9972-L9972
    this.m_deadcrootp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B122 <- L9972-L9972
    this.m_deadcrootp_to_fire[:] = SPVAL
    # B123 <- L9973-L9973
    this.m_deadcrootp_storage_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B124 <- L9973-L9973
    this.m_deadcrootp_storage_to_fire[:] = SPVAL
    # B125 <- L9974-L9974
    this.m_deadcrootp_xfer_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B126 <- L9974-L9974
    this.m_deadcrootp_xfer_to_fire[:] = SPVAL
    # B127 <- L9975-L9975
    this.m_retransp_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B128 <- L9975-L9975
    this.m_retransp_to_fire[:] = SPVAL
    # B129 <- L9976-L9976
    this.m_ppool_to_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B130 <- L9976-L9976
    this.m_ppool_to_fire[:] = SPVAL
    # B131 <- L9977-L9977
    this.m_leafp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B132 <- L9977-L9977
    this.m_leafp_to_litter_fire[:] = SPVAL
    # B133 <- L9978-L9978
    this.m_leafp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B134 <- L9978-L9978
    this.m_leafp_storage_to_litter_fire[:] = SPVAL
    # B135 <- L9979-L9979
    this.m_leafp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B136 <- L9979-L9979
    this.m_leafp_xfer_to_litter_fire[:] = SPVAL
    # B137 <- L9980-L9980
    this.m_livestemp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B138 <- L9980-L9980
    this.m_livestemp_to_litter_fire[:] = SPVAL
    # B139 <- L9981-L9981
    this.m_livestemp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B140 <- L9981-L9981
    this.m_livestemp_storage_to_litter_fire[:] = SPVAL
    # B141 <- L9982-L9982
    this.m_livestemp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B142 <- L9982-L9982
    this.m_livestemp_xfer_to_litter_fire[:] = SPVAL
    # B143 <- L9983-L9983
    this.m_livestemp_to_deadstemp_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B144 <- L9983-L9983
    this.m_livestemp_to_deadstemp_fire[:] = SPVAL
    # B145 <- L9984-L9984
    this.m_deadstemp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B146 <- L9984-L9984
    this.m_deadstemp_to_litter_fire[:] = SPVAL
    # B147 <- L9985-L9985
    this.m_deadstemp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B148 <- L9985-L9985
    this.m_deadstemp_storage_to_litter_fire[:] = SPVAL
    # B149 <- L9986-L9986
    this.m_deadstemp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B150 <- L9986-L9986
    this.m_deadstemp_xfer_to_litter_fire[:] = SPVAL
    # B151 <- L9987-L9987
    this.m_frootp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B152 <- L9987-L9987
    this.m_frootp_to_litter_fire[:] = SPVAL
    # B153 <- L9988-L9988
    this.m_frootp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B154 <- L9988-L9988
    this.m_frootp_storage_to_litter_fire[:] = SPVAL
    # B155 <- L9989-L9989
    this.m_frootp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B156 <- L9989-L9989
    this.m_frootp_xfer_to_litter_fire[:] = SPVAL
    # B157 <- L9990-L9990
    this.m_livecrootp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B158 <- L9990-L9990
    this.m_livecrootp_to_litter_fire[:] = SPVAL
    # B159 <- L9991-L9991
    this.m_livecrootp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B160 <- L9991-L9991
    this.m_livecrootp_storage_to_litter_fire[:] = SPVAL
    # B161 <- L9992-L9992
    this.m_livecrootp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B162 <- L9992-L9992
    this.m_livecrootp_xfer_to_litter_fire[:] = SPVAL
    # B163 <- L9993-L9993
    this.m_livecrootp_to_deadcrootp_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B164 <- L9993-L9993
    this.m_livecrootp_to_deadcrootp_fire[:] = SPVAL
    # B165 <- L9994-L9994
    this.m_deadcrootp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B166 <- L9994-L9994
    this.m_deadcrootp_to_litter_fire[:] = SPVAL
    # B167 <- L9995-L9995
    this.m_deadcrootp_storage_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B168 <- L9995-L9995
    this.m_deadcrootp_storage_to_litter_fire[:] = SPVAL
    # B169 <- L9996-L9996
    this.m_deadcrootp_xfer_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B170 <- L9996-L9996
    this.m_deadcrootp_xfer_to_litter_fire[:] = SPVAL
    # B171 <- L9997-L9997
    this.m_retransp_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B172 <- L9997-L9997
    this.m_retransp_to_litter_fire[:] = SPVAL
    # B173 <- L9998-L9998
    this.m_ppool_to_litter_fire = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B174 <- L9998-L9998
    this.m_ppool_to_litter_fire[:] = SPVAL
    # B175 <- L9999-L9999
    this.leafp_xfer_to_leafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B176 <- L9999-L9999
    this.leafp_xfer_to_leafp[:] = SPVAL
    # B177 <- L10000-L10000
    this.frootp_xfer_to_frootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B178 <- L10000-L10000
    this.frootp_xfer_to_frootp[:] = SPVAL
    # B179 <- L10001-L10001
    this.livestemp_xfer_to_livestemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B180 <- L10001-L10001
    this.livestemp_xfer_to_livestemp[:] = SPVAL
    # B181 <- L10002-L10002
    this.deadstemp_xfer_to_deadstemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B182 <- L10002-L10002
    this.deadstemp_xfer_to_deadstemp[:] = SPVAL
    # B183 <- L10003-L10003
    this.livecrootp_xfer_to_livecrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B184 <- L10003-L10003
    this.livecrootp_xfer_to_livecrootp[:] = SPVAL
    # B185 <- L10004-L10004
    this.deadcrootp_xfer_to_deadcrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B186 <- L10004-L10004
    this.deadcrootp_xfer_to_deadcrootp[:] = SPVAL
    # B187 <- L10005-L10005
    this.leafp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B188 <- L10005-L10005
    this.leafp_to_litter[:] = SPVAL
    # B189 <- L10006-L10006
    this.leafp_to_retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B190 <- L10006-L10006
    this.leafp_to_retransp[:] = SPVAL
    # B191 <- L10007-L10007
    this.frootp_to_retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B192 <- L10007-L10007
    this.frootp_to_retransp[:] = SPVAL
    # B193 <- L10008-L10008
    this.frootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B194 <- L10008-L10008
    this.frootp_to_litter[:] = SPVAL
    # B195 <- L10009-L10009
    this.retransp_to_ppool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B196 <- L10009-L10009
    this.retransp_to_ppool[:] = SPVAL
    # B197 <- L10010-L10010
    this.sminp_to_ppool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B198 <- L10010-L10010
    this.sminp_to_ppool[:] = SPVAL
    # B199 <- L10011-L10011
    this.biochem_pmin_to_plant = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B200 <- L10011-L10011
    this.biochem_pmin_to_plant[:] = SPVAL
    # B201 <- L10012-L10012
    this.ppool_to_leafp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B202 <- L10012-L10012
    this.ppool_to_leafp[:] = SPVAL
    # B203 <- L10013-L10013
    this.ppool_to_leafp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B204 <- L10013-L10013
    this.ppool_to_leafp_storage[:] = SPVAL
    # B205 <- L10014-L10014
    this.ppool_to_frootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B206 <- L10014-L10014
    this.ppool_to_frootp[:] = SPVAL
    # B207 <- L10015-L10015
    this.ppool_to_frootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B208 <- L10015-L10015
    this.ppool_to_frootp_storage[:] = SPVAL
    # B209 <- L10016-L10016
    this.ppool_to_livestemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B210 <- L10016-L10016
    this.ppool_to_livestemp[:] = SPVAL
    # B211 <- L10017-L10017
    this.ppool_to_livestemp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B212 <- L10017-L10017
    this.ppool_to_livestemp_storage[:] = SPVAL
    # B213 <- L10018-L10018
    this.ppool_to_deadstemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B214 <- L10018-L10018
    this.ppool_to_deadstemp[:] = SPVAL
    # B215 <- L10019-L10019
    this.ppool_to_deadstemp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B216 <- L10019-L10019
    this.ppool_to_deadstemp_storage[:] = SPVAL
    # B217 <- L10020-L10020
    this.ppool_to_livecrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B218 <- L10020-L10020
    this.ppool_to_livecrootp[:] = SPVAL
    # B219 <- L10021-L10021
    this.ppool_to_livecrootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B220 <- L10021-L10021
    this.ppool_to_livecrootp_storage[:] = SPVAL
    # B221 <- L10022-L10022
    this.ppool_to_deadcrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B222 <- L10022-L10022
    this.ppool_to_deadcrootp[:] = SPVAL
    # B223 <- L10023-L10023
    this.ppool_to_deadcrootp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B224 <- L10023-L10023
    this.ppool_to_deadcrootp_storage[:] = SPVAL
    # B225 <- L10024-L10024
    this.leafp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B226 <- L10024-L10024
    this.leafp_storage_to_xfer[:] = SPVAL
    # B227 <- L10025-L10025
    this.frootp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B228 <- L10025-L10025
    this.frootp_storage_to_xfer[:] = SPVAL
    # B229 <- L10026-L10026
    this.livestemp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B230 <- L10026-L10026
    this.livestemp_storage_to_xfer[:] = SPVAL
    # B231 <- L10027-L10027
    this.deadstemp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B232 <- L10027-L10027
    this.deadstemp_storage_to_xfer[:] = SPVAL
    # B233 <- L10028-L10028
    this.livecrootp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B234 <- L10028-L10028
    this.livecrootp_storage_to_xfer[:] = SPVAL
    # B235 <- L10029-L10029
    this.deadcrootp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B236 <- L10029-L10029
    this.deadcrootp_storage_to_xfer[:] = SPVAL
    # B237 <- L10030-L10030
    this.livestemp_to_deadstemp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B238 <- L10030-L10030
    this.livestemp_to_deadstemp[:] = SPVAL
    # B239 <- L10031-L10031
    this.livestemp_to_retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B240 <- L10031-L10031
    this.livestemp_to_retransp[:] = SPVAL
    # B241 <- L10032-L10032
    this.livecrootp_to_deadcrootp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B242 <- L10032-L10032
    this.livecrootp_to_deadcrootp[:] = SPVAL
    # B243 <- L10033-L10033
    this.livecrootp_to_retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B244 <- L10033-L10033
    this.livecrootp_to_retransp[:] = SPVAL
    # B245 <- L10034-L10034
    this.pdeploy = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B246 <- L10034-L10034
    this.pdeploy[:] = SPVAL
    # B247 <- L10035-L10035
    this.wood_harvestp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B248 <- L10035-L10035
    this.wood_harvestp[:] = SPVAL
    # B249 <- L10036-L10036
    this.fire_ploss = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B250 <- L10036-L10036
    this.fire_ploss[:] = SPVAL
    # B251 <- L10037-L10037
    this.ppool_to_grainp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B252 <- L10037-L10037
    this.ppool_to_grainp[:] = SPVAL
    # B253 <- L10038-L10038
    this.ppool_to_grainp_storage = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B254 <- L10038-L10038
    this.ppool_to_grainp_storage[:] = SPVAL
    # B255 <- L10039-L10039
    this.livestemp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B256 <- L10039-L10039
    this.livestemp_to_litter[:] = SPVAL
    # B257 <- L10040-L10040
    this.grainp_to_food = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B258 <- L10040-L10040
    this.grainp_to_food[:] = SPVAL
    # B259 <- L10041-L10041
    this.grainp_xfer_to_grainp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B260 <- L10041-L10041
    this.grainp_xfer_to_grainp[:] = SPVAL
    # B261 <- L10042-L10042
    this.grainp_storage_to_xfer = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B262 <- L10042-L10042
    this.grainp_storage_to_xfer[:] = SPVAL
    # B263 <- L10043-L10043
    this.fert_p = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B264 <- L10043-L10043
    this.fert_p[:] = 0.0
    # B265 <- L10044-L10044
    this.fert_p_counter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B266 <- L10044-L10044
    this.fert_p_counter[:] = SPVAL
    # B267 <- L10045-L10045
    this.crop_seedp_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B268 <- L10045-L10045
    this.crop_seedp_to_leaf[:] = SPVAL
    # B269 <- L10046-L10046
    this.dwt_seedp_to_leaf = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B270 <- L10046-L10046
    this.dwt_seedp_to_leaf[:] = SPVAL
    # B271 <- L10047-L10047
    this.dwt_seedp_to_deadstem = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B272 <- L10047-L10047
    this.dwt_seedp_to_deadstem[:] = SPVAL
    # B273 <- L10048-L10048
    this.dwt_conv_pflux = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B274 <- L10048-L10048
    this.dwt_conv_pflux[:] = SPVAL
    # B275 <- L10049-L10049
    this.dwt_prod10p_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B276 <- L10049-L10049
    this.dwt_prod10p_gain[:] = SPVAL
    # B277 <- L10050-L10050
    this.dwt_prod100p_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B278 <- L10050-L10050
    this.dwt_prod100p_gain[:] = SPVAL
    # B279 <- L10051-L10051
    this.dwt_crop_productp_gain = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B280 <- L10051-L10051
    this.dwt_crop_productp_gain[:] = SPVAL
    # B281 <- L10052-L10052
    this.dwt_seedp_to_ppool = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B282 <- L10052-L10052
    this.dwt_seedp_to_ppool[:] = SPVAL
    # B283 <- L10053-L10053
    this.plant_pdemand = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B284 <- L10053-L10053
    this.plant_pdemand[:] = SPVAL
    # B285 <- L10054-L10054
    this.avail_retransp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B286 <- L10054-L10054
    this.avail_retransp[:] = SPVAL
    # B287 <- L10055-L10055
    this.plant_palloc = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B288 <- L10055-L10055
    this.plant_palloc[:] = SPVAL
    # B289 <- L10056-L10056
    this.sminp_to_plant = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B290 <- L10056-L10056
    this.sminp_to_plant[:] = SPVAL
    # B291 <- L10057-L10057
    this.sminp_to_plant_trans = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B292 <- L10057-L10057
    this.sminp_to_plant_trans[:] = SPVAL
    # B293 <- L10058-L10058
    this.plant_pdemand_vr = np.zeros(((endp) - (begp) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B294 <- L10058-L10058
    this.plant_pdemand_vr[:, :] = SPVAL
    # B295 <- L10059-L10059
    this.prev_leafp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B296 <- L10059-L10059
    this.prev_leafp_to_litter[:] = SPVAL
    # B297 <- L10060-L10060
    this.prev_frootp_to_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B298 <- L10060-L10060
    this.prev_frootp_to_litter[:] = SPVAL
    # B299 <- L10061-L10061
    this.supplement_to_plantp = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B300 <- L10061-L10061
    this.supplement_to_plantp[:] = 0.0
    # B301 <- L10062-L10062
    this.gap_ploss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B302 <- L10062-L10062
    this.gap_ploss_litter[:] = SPVAL
    # B303 <- L10063-L10063
    this.fire_ploss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B304 <- L10063-L10063
    this.fire_ploss_litter[:] = SPVAL
    # B305 <- L10064-L10064
    this.hrv_ploss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B306 <- L10064-L10064
    this.hrv_ploss_litter[:] = SPVAL
    # B307 <- L10065-L10065
    this.sen_ploss_litter = np.zeros(((endp) - (begp) + 1,), dtype=np.float64)
    # B308 <- L10065-L10065
    this.sen_ploss_litter[:] = SPVAL
    # B309 <- L10071-L10071
    this.m_leafp_to_litter[begp - 1:endp] = SPVAL
    # B310 <- L10072-L10074
    pass  # hist_addfld1d (infra stub)
    # B311 <- L10076-L10076
    this.m_frootp_to_litter[begp - 1:endp] = SPVAL
    # B312 <- L10077-L10079
    pass  # hist_addfld1d (infra stub)
    # B313 <- L10081-L10081
    this.m_leafp_storage_to_litter[begp - 1:endp] = SPVAL
    # B314 <- L10082-L10084
    pass  # hist_addfld1d (infra stub)
    # B315 <- L10086-L10086
    this.m_frootp_storage_to_litter[begp - 1:endp] = SPVAL
    # B316 <- L10087-L10089
    pass  # hist_addfld1d (infra stub)
    # B317 <- L10091-L10091
    this.m_livestemp_storage_to_litter[begp - 1:endp] = SPVAL
    # B318 <- L10092-L10094
    pass  # hist_addfld1d (infra stub)
    # B319 <- L10096-L10096
    this.m_deadstemp_storage_to_litter[begp - 1:endp] = SPVAL
    # B320 <- L10097-L10099
    pass  # hist_addfld1d (infra stub)
    # B321 <- L10101-L10101
    this.m_livecrootp_storage_to_litter[begp - 1:endp] = SPVAL
    # B322 <- L10102-L10104
    pass  # hist_addfld1d (infra stub)
    # B323 <- L10106-L10106
    this.m_deadcrootp_storage_to_litter[begp - 1:endp] = SPVAL
    # B324 <- L10107-L10109
    pass  # hist_addfld1d (infra stub)
    # B325 <- L10111-L10111
    this.m_leafp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B326 <- L10112-L10114
    pass  # hist_addfld1d (infra stub)
    # B327 <- L10116-L10116
    this.m_frootp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B328 <- L10117-L10119
    pass  # hist_addfld1d (infra stub)
    # B329 <- L10121-L10121
    this.m_livestemp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B330 <- L10122-L10124
    pass  # hist_addfld1d (infra stub)
    # B331 <- L10126-L10126
    this.m_deadstemp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B332 <- L10127-L10129
    pass  # hist_addfld1d (infra stub)
    # B333 <- L10131-L10131
    this.m_livecrootp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B334 <- L10132-L10134
    pass  # hist_addfld1d (infra stub)
    # B335 <- L10136-L10136
    this.m_deadcrootp_xfer_to_litter[begp - 1:endp] = SPVAL
    # B336 <- L10137-L10139
    pass  # hist_addfld1d (infra stub)
    # B337 <- L10141-L10141
    this.m_livestemp_to_litter[begp - 1:endp] = SPVAL
    # B338 <- L10142-L10144
    pass  # hist_addfld1d (infra stub)
    # B339 <- L10146-L10146
    this.m_deadstemp_to_litter[begp - 1:endp] = SPVAL
    # B340 <- L10147-L10149
    pass  # hist_addfld1d (infra stub)
    # B341 <- L10151-L10151
    this.m_livecrootp_to_litter[begp - 1:endp] = SPVAL
    # B342 <- L10152-L10154
    pass  # hist_addfld1d (infra stub)
    # B343 <- L10156-L10156
    this.m_deadcrootp_to_litter[begp - 1:endp] = SPVAL
    # B344 <- L10157-L10159
    pass  # hist_addfld1d (infra stub)
    # B345 <- L10161-L10161
    this.m_retransp_to_litter[begp - 1:endp] = SPVAL
    # B346 <- L10162-L10164
    pass  # hist_addfld1d (infra stub)
    # B347 <- L10166-L10166
    this.m_ppool_to_litter_fire[begp - 1:endp] = SPVAL
    # B348 <- L10167-L10169
    pass  # hist_addfld1d (infra stub)
    # B349 <- L10171-L10171
    this.m_ppool_to_litter[begp - 1:endp] = SPVAL
    # B350 <- L10172-L10174
    pass  # hist_addfld1d (infra stub)
    # B351 <- L10176-L10176
    this.m_leafp_to_fire[begp - 1:endp] = SPVAL
    # B352 <- L10177-L10179
    pass  # hist_addfld1d (infra stub)
    # B353 <- L10181-L10181
    this.m_frootp_to_fire[begp - 1:endp] = SPVAL
    # B354 <- L10182-L10184
    pass  # hist_addfld1d (infra stub)
    # B355 <- L10186-L10186
    this.m_leafp_storage_to_fire[begp - 1:endp] = SPVAL
    # B356 <- L10187-L10189
    pass  # hist_addfld1d (infra stub)
    # B357 <- L10191-L10191
    this.m_frootp_storage_to_fire[begp - 1:endp] = SPVAL
    # B358 <- L10192-L10194
    pass  # hist_addfld1d (infra stub)
    # B359 <- L10196-L10196
    this.m_livestemp_storage_to_fire[begp - 1:endp] = SPVAL
    # B360 <- L10197-L10199
    pass  # hist_addfld1d (infra stub)
    # B361 <- L10201-L10201
    this.m_deadstemp_storage_to_fire[begp - 1:endp] = SPVAL
    # B362 <- L10202-L10204
    pass  # hist_addfld1d (infra stub)
    # B363 <- L10206-L10206
    this.m_livecrootp_storage_to_fire[begp - 1:endp] = SPVAL
    # B364 <- L10207-L10209
    pass  # hist_addfld1d (infra stub)
    # B365 <- L10211-L10211
    this.m_deadcrootp_storage_to_fire[begp - 1:endp] = SPVAL
    # B366 <- L10212-L10214
    pass  # hist_addfld1d (infra stub)
    # B367 <- L10216-L10216
    this.m_leafp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B368 <- L10217-L10219
    pass  # hist_addfld1d (infra stub)
    # B369 <- L10221-L10221
    this.m_frootp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B370 <- L10222-L10224
    pass  # hist_addfld1d (infra stub)
    # B371 <- L10226-L10226
    this.m_livestemp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B372 <- L10227-L10229
    pass  # hist_addfld1d (infra stub)
    # B373 <- L10231-L10231
    this.m_deadstemp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B374 <- L10232-L10234
    pass  # hist_addfld1d (infra stub)
    # B375 <- L10236-L10236
    this.m_livecrootp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B376 <- L10237-L10239
    pass  # hist_addfld1d (infra stub)
    # B377 <- L10241-L10241
    this.m_deadcrootp_xfer_to_fire[begp - 1:endp] = SPVAL
    # B378 <- L10242-L10244
    pass  # hist_addfld1d (infra stub)
    # B379 <- L10246-L10246
    this.m_livestemp_to_fire[begp - 1:endp] = SPVAL
    # B380 <- L10247-L10249
    pass  # hist_addfld1d (infra stub)
    # B381 <- L10251-L10251
    this.m_deadstemp_to_fire[begp - 1:endp] = SPVAL
    # B382 <- L10252-L10254
    pass  # hist_addfld1d (infra stub)
    # B383 <- L10256-L10256
    this.m_deadstemp_to_litter_fire[begp - 1:endp] = SPVAL
    # B384 <- L10257-L10259
    pass  # hist_addfld1d (infra stub)
    # B385 <- L10261-L10261
    this.m_livecrootp_to_fire[begp - 1:endp] = SPVAL
    # B386 <- L10262-L10264
    pass  # hist_addfld1d (infra stub)
    # B387 <- L10266-L10266
    this.m_deadcrootp_to_fire[begp - 1:endp] = SPVAL
    # B388 <- L10267-L10269
    pass  # hist_addfld1d (infra stub)
    # B389 <- L10271-L10271
    this.m_deadcrootp_to_litter_fire[begp - 1:endp] = SPVAL
    # B390 <- L10272-L10274
    pass  # hist_addfld1d (infra stub)
    # B391 <- L10276-L10276
    this.m_retransp_to_fire[begp - 1:endp] = SPVAL
    # B392 <- L10277-L10279
    pass  # hist_addfld1d (infra stub)
    # B393 <- L10281-L10281
    this.m_ppool_to_fire[begp - 1:endp] = SPVAL
    # B394 <- L10282-L10284
    pass  # hist_addfld1d (infra stub)
    # B395 <- L10286-L10286
    this.leafp_xfer_to_leafp[begp - 1:endp] = SPVAL
    # B396 <- L10287-L10289
    pass  # hist_addfld1d (infra stub)
    # B397 <- L10291-L10291
    this.frootp_xfer_to_frootp[begp - 1:endp] = SPVAL
    # B398 <- L10292-L10294
    pass  # hist_addfld1d (infra stub)
    # B399 <- L10296-L10296
    this.livestemp_xfer_to_livestemp[begp - 1:endp] = SPVAL
    # B400 <- L10297-L10299
    pass  # hist_addfld1d (infra stub)
    # B401 <- L10301-L10301
    this.deadstemp_xfer_to_deadstemp[begp - 1:endp] = SPVAL
    # B402 <- L10302-L10304
    pass  # hist_addfld1d (infra stub)
    # B403 <- L10306-L10306
    this.livecrootp_xfer_to_livecrootp[begp - 1:endp] = SPVAL
    # B404 <- L10307-L10309
    pass  # hist_addfld1d (infra stub)
    # B405 <- L10311-L10311
    this.deadcrootp_xfer_to_deadcrootp[begp - 1:endp] = SPVAL
    # B406 <- L10312-L10314
    pass  # hist_addfld1d (infra stub)
    # B407 <- L10316-L10316
    this.leafp_to_litter[begp - 1:endp] = SPVAL
    # B408 <- L10317-L10319
    pass  # hist_addfld1d (infra stub)
    # B409 <- L10321-L10321
    this.leafp_to_retransp[begp - 1:endp] = SPVAL
    # B410 <- L10322-L10324
    pass  # hist_addfld1d (infra stub)
    # B411 <- L10326-L10326
    this.frootp_to_litter[begp - 1:endp] = SPVAL
    # B412 <- L10327-L10329
    pass  # hist_addfld1d (infra stub)
    # B413 <- L10331-L10331
    this.retransp_to_ppool[begp - 1:endp] = SPVAL
    # B414 <- L10332-L10334
    pass  # hist_addfld1d (infra stub)
    # B415 <- L10336-L10336
    this.sminp_to_ppool[begp - 1:endp] = SPVAL
    # B416 <- L10337-L10339
    pass  # hist_addfld1d (infra stub)
    # B417 <- L10341-L10341
    this.ppool_to_leafp[begp - 1:endp] = SPVAL
    # B418 <- L10342-L10344
    pass  # hist_addfld1d (infra stub)
    # B419 <- L10346-L10346
    this.ppool_to_leafp_storage[begp - 1:endp] = SPVAL
    # B420 <- L10347-L10349
    pass  # hist_addfld1d (infra stub)
    # B421 <- L10351-L10351
    this.ppool_to_frootp[begp - 1:endp] = SPVAL
    # B422 <- L10352-L10354
    pass  # hist_addfld1d (infra stub)
    # B423 <- L10356-L10356
    this.ppool_to_frootp_storage[begp - 1:endp] = SPVAL
    # B424 <- L10357-L10359
    pass  # hist_addfld1d (infra stub)
    # B425 <- L10361-L10361
    this.ppool_to_livestemp[begp - 1:endp] = SPVAL
    # B426 <- L10362-L10364
    pass  # hist_addfld1d (infra stub)
    # B427 <- L10366-L10366
    this.ppool_to_livestemp_storage[begp - 1:endp] = SPVAL
    # B428 <- L10367-L10369
    pass  # hist_addfld1d (infra stub)
    # B429 <- L10371-L10371
    this.ppool_to_deadstemp[begp - 1:endp] = SPVAL
    # B430 <- L10372-L10374
    pass  # hist_addfld1d (infra stub)
    # B431 <- L10376-L10376
    this.ppool_to_deadstemp_storage[begp - 1:endp] = SPVAL
    # B432 <- L10377-L10379
    pass  # hist_addfld1d (infra stub)
    # B433 <- L10381-L10381
    this.ppool_to_livecrootp[begp - 1:endp] = SPVAL
    # B434 <- L10382-L10384
    pass  # hist_addfld1d (infra stub)
    # B435 <- L10386-L10386
    this.ppool_to_livecrootp_storage[begp - 1:endp] = SPVAL
    # B436 <- L10387-L10389
    pass  # hist_addfld1d (infra stub)
    # B437 <- L10391-L10391
    this.ppool_to_deadcrootp[begp - 1:endp] = SPVAL
    # B438 <- L10392-L10394
    pass  # hist_addfld1d (infra stub)
    # B439 <- L10396-L10396
    this.ppool_to_deadcrootp_storage[begp - 1:endp] = SPVAL
    # B440 <- L10397-L10399
    pass  # hist_addfld1d (infra stub)
    # B441 <- L10401-L10401
    this.leafp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B442 <- L10402-L10404
    pass  # hist_addfld1d (infra stub)
    # B443 <- L10406-L10406
    this.frootp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B444 <- L10407-L10409
    pass  # hist_addfld1d (infra stub)
    # B445 <- L10411-L10411
    this.livestemp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B446 <- L10412-L10414
    pass  # hist_addfld1d (infra stub)
    # B447 <- L10416-L10416
    this.deadstemp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B448 <- L10417-L10419
    pass  # hist_addfld1d (infra stub)
    # B449 <- L10421-L10421
    this.livecrootp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B450 <- L10422-L10424
    pass  # hist_addfld1d (infra stub)
    # B451 <- L10426-L10426
    this.deadcrootp_storage_to_xfer[begp - 1:endp] = SPVAL
    # B452 <- L10427-L10429
    pass  # hist_addfld1d (infra stub)
    # B453 <- L10431-L10431
    this.livestemp_to_deadstemp[begp - 1:endp] = SPVAL
    # B454 <- L10432-L10434
    pass  # hist_addfld1d (infra stub)
    # B455 <- L10436-L10436
    this.livestemp_to_retransp[begp - 1:endp] = SPVAL
    # B456 <- L10437-L10439
    pass  # hist_addfld1d (infra stub)
    # B457 <- L10441-L10441
    this.livecrootp_to_deadcrootp[begp - 1:endp] = SPVAL
    # B458 <- L10442-L10444
    pass  # hist_addfld1d (infra stub)
    # B459 <- L10446-L10446
    this.livecrootp_to_retransp[begp - 1:endp] = SPVAL
    # B460 <- L10447-L10449
    pass  # hist_addfld1d (infra stub)
    # B461 <- L10451-L10451
    this.pdeploy[begp - 1:endp] = SPVAL
    # B462 <- L10452-L10454
    pass  # hist_addfld1d (infra stub)
    # B463 <- L10456-L10456
    this.wood_harvestp[begp - 1:endp] = SPVAL
    # B464 <- L10457-L10459
    pass  # hist_addfld1d (infra stub)
    # B465 <- L10461-L10461
    this.fire_ploss[begp - 1:endp] = SPVAL
    # B466 <- L10462-L10464
    pass  # hist_addfld1d (infra stub)
    # B467 <- L10466-L10466
    this.gap_ploss_litter[begp - 1:endp] = SPVAL
    # B468 <- L10467-L10469
    pass  # hist_addfld1d (infra stub)
    # B469 <- L10471-L10471
    this.fire_ploss_litter[begp - 1:endp] = SPVAL
    # B470 <- L10472-L10474
    pass  # hist_addfld1d (infra stub)
    # B471 <- L10476-L10476
    this.hrv_ploss_litter[begp - 1:endp] = SPVAL
    # B472 <- L10477-L10479
    pass  # hist_addfld1d (infra stub)
    # B473 <- L10481-L10481
    this.sen_ploss_litter[begp - 1:endp] = SPVAL
    # B474 <- L10482-L10484
    pass  # hist_addfld1d (infra stub)
    # B475 <- L10486-L10492
    if _elm_varpar.crop_prog:
        this.fert_p[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B476 <- L10494-L10499
    if _elm_varpar.crop_prog:
        this.fert_p_counter[begp - 1:endp] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B477 <- L10501-L10501
    this.crop_seedp_to_leaf[begp - 1:endp] = SPVAL
    # B478 <- L10502-L10504
    pass  # hist_addfld1d (infra stub)
    # B479 <- L10506-L10506
    this.dwt_seedp_to_leaf[begp - 1:endp] = SPVAL
    # B480 <- L10507-L10511
    pass  # hist_addfld1d (infra stub)
    # B481 <- L10513-L10513
    this.dwt_seedp_to_deadstem[begp - 1:endp] = SPVAL
    # B482 <- L10514-L10518
    pass  # hist_addfld1d (infra stub)
    # B483 <- L10520-L10520
    this.dwt_conv_pflux[begp - 1:endp] = SPVAL
    # B484 <- L10521-L10526
    pass  # hist_addfld1d (infra stub)
    # B485 <- L10528-L10528
    this.dwt_prod10p_gain[begp - 1:endp] = SPVAL
    # B486 <- L10529-L10531
    pass  # hist_addfld1d (infra stub)
    # B487 <- L10533-L10533
    this.dwt_prod100p_gain[begp - 1:endp] = SPVAL
    # B488 <- L10534-L10536
    pass  # hist_addfld1d (infra stub)
    # B489 <- L10538-L10538
    this.dwt_seedp_to_ppool[begp - 1:endp] = SPVAL
    # B490 <- L10539-L10541
    pass  # hist_addfld1d (infra stub)
    # B491 <- L10543-L10543
    this.plant_pdemand[begp - 1:endp] = SPVAL
    # B492 <- L10544-L10546
    pass  # hist_addfld1d (infra stub)
    # B493 <- L10548-L10548
    this.avail_retransp[begp - 1:endp] = SPVAL
    # B494 <- L10549-L10551
    pass  # hist_addfld1d (infra stub)
    # B495 <- L10553-L10553
    this.plant_palloc[begp - 1:endp] = SPVAL
    # B496 <- L10554-L10556
    pass  # hist_addfld1d (infra stub)
    # B497 <- L10562-L10562
    num_special_patch = 0
    # B498 <- L10563-L10569
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_patch = (num_special_patch + 1)
            special_patch[num_special_patch - 1] = p
    # B499 <- L10570-L10591
    for p in range(begp, endp + 1):
        l = _veg.veg_pp.landunit[p - 1]
        this.prev_leafp_to_litter[p - 1] = 0.0
        this.prev_frootp_to_litter[p - 1] = 0.0
        if _elm_varpar.crop_prog:
            this.fert_p_counter[p - 1] = SPVAL
            this.fert_p[p - 1] = 0.0
        if (_veg.veg_pp.is_on_soil_col[p - 1] or _veg.veg_pp.is_on_crop_col[p - 1]):
            this.fert_p_counter[p - 1] = 0.0
        if _land.lun_pp.ifspecial[l - 1]:
            this.plant_pdemand[p - 1] = SPVAL
            this.avail_retransp[p - 1] = SPVAL
            this.plant_palloc[p - 1] = SPVAL
    # B500 <- L10593-L10593 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B500
    return

def veg_pf_restart(this, bounds, ncid, flag):
    """L10598-L10683 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    j = 0
    c = 0
    readvar = False
    # B001 <- L10614-L10624
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B002 <- L10626-L10631
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B003 <- L10633-L10638
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B004 <- L10640-L10645
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B005 <- L10647-L10652
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B006 <- L10654-L10659
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B007 <- L10661-L10666
    if _elm_varpar.crop_prog:
        pass  # restartvar (infra stub)
    # B008 <- L10668-L10671
    pass  # restartvar (infra stub)
    # B009 <- L10673-L10676
    pass  # restartvar (infra stub)
    # B010 <- L10678-L10681
    pass  # restartvar (infra stub)
    return ncid

def veg_pf_setvalues(this, num_patch, filter_patch, value_patch):
    """L10687-L10787 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    # B001 <- L10701-L10772
    for fi in range(1, num_patch + 1):
        i = filter_patch[fi - 1]
        this.hrv_leafp_to_litter[i - 1] = value_patch
        this.hrv_frootp_to_litter[i - 1] = value_patch
        this.hrv_leafp_storage_to_litter[i - 1] = value_patch
        this.hrv_frootp_storage_to_litter[i - 1] = value_patch
        this.hrv_livestemp_storage_to_litter[i - 1] = value_patch
        this.hrv_deadstemp_storage_to_litter[i - 1] = value_patch
        this.hrv_livecrootp_storage_to_litter[i - 1] = value_patch
        this.hrv_deadcrootp_storage_to_litter[i - 1] = value_patch
        this.hrv_leafp_xfer_to_litter[i - 1] = value_patch
        this.hrv_frootp_xfer_to_litter[i - 1] = value_patch
        this.hrv_livestemp_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadstemp_xfer_to_litter[i - 1] = value_patch
        this.hrv_livecrootp_xfer_to_litter[i - 1] = value_patch
        this.hrv_deadcrootp_xfer_to_litter[i - 1] = value_patch
        this.hrv_livestemp_to_litter[i - 1] = value_patch
        this.hrv_deadstemp_to_prod10p[i - 1] = value_patch
        this.hrv_deadstemp_to_prod100p[i - 1] = value_patch
        this.hrv_leafp_to_prod1p[i - 1] = value_patch
        this.hrv_livestemp_to_prod1p[i - 1] = value_patch
        this.hrv_grainp_to_prod1p[i - 1] = value_patch
        this.hrv_cropp_to_prod1p[i - 1] = value_patch
        this.hrv_livecrootp_to_litter[i - 1] = value_patch
        this.hrv_deadcrootp_to_litter[i - 1] = value_patch
        this.hrv_retransp_to_litter[i - 1] = value_patch
        this.hrv_ppool_to_litter[i - 1] = value_patch
        this.leafp_xfer_to_leafp[i - 1] = value_patch
        this.frootp_xfer_to_frootp[i - 1] = value_patch
        this.livestemp_xfer_to_livestemp[i - 1] = value_patch
        this.deadstemp_xfer_to_deadstemp[i - 1] = value_patch
        this.livecrootp_xfer_to_livecrootp[i - 1] = value_patch
        this.deadcrootp_xfer_to_deadcrootp[i - 1] = value_patch
        this.leafp_to_litter[i - 1] = value_patch
        this.leafp_to_retransp[i - 1] = value_patch
        this.frootp_to_litter[i - 1] = value_patch
        this.retransp_to_ppool[i - 1] = value_patch
        this.sminp_to_ppool[i - 1] = value_patch
        this.ppool_to_leafp[i - 1] = value_patch
        this.ppool_to_leafp_storage[i - 1] = value_patch
        this.ppool_to_frootp[i - 1] = value_patch
        this.ppool_to_frootp_storage[i - 1] = value_patch
        this.ppool_to_livestemp[i - 1] = value_patch
        this.ppool_to_livestemp_storage[i - 1] = value_patch
        this.ppool_to_deadstemp[i - 1] = value_patch
        this.ppool_to_deadstemp_storage[i - 1] = value_patch
        this.ppool_to_livecrootp[i - 1] = value_patch
        this.ppool_to_livecrootp_storage[i - 1] = value_patch
        this.ppool_to_deadcrootp[i - 1] = value_patch
        this.ppool_to_deadcrootp_storage[i - 1] = value_patch
        this.leafp_storage_to_xfer[i - 1] = value_patch
        this.frootp_storage_to_xfer[i - 1] = value_patch
        this.livestemp_storage_to_xfer[i - 1] = value_patch
        this.deadstemp_storage_to_xfer[i - 1] = value_patch
        this.livecrootp_storage_to_xfer[i - 1] = value_patch
        this.deadcrootp_storage_to_xfer[i - 1] = value_patch
        this.livestemp_to_deadstemp[i - 1] = value_patch
        this.livestemp_to_retransp[i - 1] = value_patch
        this.livecrootp_to_deadcrootp[i - 1] = value_patch
        this.livecrootp_to_retransp[i - 1] = value_patch
        this.pdeploy[i - 1] = value_patch
        this.wood_harvestp[i - 1] = value_patch
        this.fire_ploss[i - 1] = value_patch
        this.biochem_pmin_to_plant[i - 1] = value_patch
        this.gap_ploss_litter[i - 1] = value_patch
        this.fire_ploss_litter[i - 1] = value_patch
        this.hrv_ploss_litter[i - 1] = value_patch
        this.sen_ploss_litter[i - 1] = value_patch
        this.livestemp_to_litter[i - 1] = value_patch
    # B002 <- L10774-L10785
    if _elm_varpar.crop_prog:
        for fi in range(1, num_patch + 1):
            i = filter_patch[fi - 1]
            this.grainp_to_food[i - 1] = value_patch
            this.grainp_xfer_to_grainp[i - 1] = value_patch
            this.ppool_to_grainp[i - 1] = value_patch
            this.ppool_to_grainp_storage[i - 1] = value_patch
            this.grainp_storage_to_xfer[i - 1] = value_patch
            this.frootp_to_retransp[i - 1] = value_patch
            this.crop_seedp_to_leaf[i - 1] = value_patch
    return

def veg_pf_summary(this, bounds, num_soilc, filter_soilc, num_soilp, filter_soilp, col_pf):
    """L10790-L10953 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    p = 0
    fp = 0
    # B001 <- L10804-L10951 AGENT_QUEUE: call to external subroutine 'p2c'
    raise NotImplementedError("call to external subroutine 'p2c'")  # B001
    return col_pf

def veg_pf_clean(this):
    """L10956-L10962 subroutine (machine-translated)."""
    return
