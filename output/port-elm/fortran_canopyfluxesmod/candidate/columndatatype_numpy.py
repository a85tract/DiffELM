"""Machine-translated from ColumnDataType.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call col_es_init before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from columndatatype_constants import *  # noqa: F401,F403
from columndatatype_use_constants import *  # noqa: F401,F403
import ch4varcon_numpy as _ch4varcon
import cndecompcascadecontype_numpy as _cndecompcascadecontype
import column_varcon_numpy as _col
import columntype_numpy as _columntype
import elm_time_manager_numpy as _elm_time_manager
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import gridcelltype_numpy as _gri
import landunit_varcon_numpy as _lan
import landunittype_numpy as _land
import mathfuncmod_numpy as _mathfuncmod
import pftvarcon_numpy as _pftvarcon
import shr_infnan_mod_numpy as _shr_infnan_mod
import soilorder_varcon_numpy as _soilorder_varcon
import spmdmod_numpy as _spmdmod
import timeinfomod_numpy as _tim
import tracer_varcon_numpy as _tracer_varcon
import urbanparamstype_numpy as _urbanparamstype

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'col_es_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_es_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_es_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ws_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'h2osno_input', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'begc', 'ub': None}]}, {'name': 'snow_depth_input', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'begc', 'ub': None}]}, {'name': 'watsat_input', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'begc', 'ub': None}, {'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ws_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'watsat_input', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begc', 'ub': None}, {'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ws_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cs_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'ratio', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'c12_carbonstate_vars', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_STATE))', 'intent': 'IN', 'optional': True}], 'result': None, 'result_dtype': None}, 'col_cs_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'c12_carbonstate_vars', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_STATE))', 'intent': 'IN', 'optional': True}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cs_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cs_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cs_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ns_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'col_cs', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_STATE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ns_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ns_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_column', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ns_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ns_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ns_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ps_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'col_cs', 'dtype': 'UNKNOWN(TYPE(COLUMN_CARBON_STATE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ps_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ps_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_column', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ps_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ps_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_ps_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_STATE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ef_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ef_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_ef_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_ENERGY_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_wf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_wf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_wf_reset': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'numf', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_wf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_WATER_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'carbon_type', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'isotope', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_summary_for_ch4': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_column', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cf_zero_forfates_veg_rr': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cf_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_cf_summary_pf': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_cf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_CARBON_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_nf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_nf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_nf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_column', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_nf_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_nf_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_nf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_nf_summaryint': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_nf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_NITROGEN_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_pf_init': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'begc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'endc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_pf_restart': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}, {'name': 'flag', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_pf_setvalues': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'num_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}, {'name': 'value_column', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_pf_zerodwt': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'col_pf_zero_forfates_veg': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_pf_summary': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_pf_summaryint': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}, {'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'num_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filter_soilc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': None}]}], 'result': None, 'result_dtype': None}, 'col_pf_clean': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(COLUMN_PHOSPHORUS_FLUX))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}}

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

nfix_timeconst = np.float64('-1.2345')  # module state (float64), Fortran save-init
col_es = _make_column_energy_state()  # module state (UNKNOWN(TYPE(COLUMN_ENERGY_STATE))), set by init
col_ws = _make_column_water_state()  # module state (UNKNOWN(TYPE(COLUMN_WATER_STATE))), set by init
col_cs = _make_column_carbon_state()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_STATE))), set by init
c13_col_cs = _make_column_carbon_state()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_STATE))), set by init
c14_col_cs = _make_column_carbon_state()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_STATE))), set by init
col_ns = _make_column_nitrogen_state()  # module state (UNKNOWN(TYPE(COLUMN_NITROGEN_STATE))), set by init
col_ps = _make_column_phosphorus_state()  # module state (UNKNOWN(TYPE(COLUMN_PHOSPHORUS_STATE))), set by init
col_ef = _make_column_energy_flux()  # module state (UNKNOWN(TYPE(COLUMN_ENERGY_FLUX))), set by init
col_wf = _make_column_water_flux()  # module state (UNKNOWN(TYPE(COLUMN_WATER_FLUX))), set by init
col_cf = _make_column_carbon_flux()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_FLUX))), set by init
c13_col_cf = _make_column_carbon_flux()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_FLUX))), set by init
c14_col_cf = _make_column_carbon_flux()  # module state (UNKNOWN(TYPE(COLUMN_CARBON_FLUX))), set by init
col_nf = _make_column_nitrogen_flux()  # module state (UNKNOWN(TYPE(COLUMN_NITROGEN_FLUX))), set by init
col_pf = _make_column_phosphorus_flux()  # module state (UNKNOWN(TYPE(COLUMN_PHOSPHORUS_FLUX))), set by init

def col_es_init(this, begc, endc):
    """L1106-L1323 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    l = 0
    j = 0
    g = 0
    data2dptr = None
    data1dptr = None
    # B001 <- L1124-L1321
    snl = _columntype.col_pp.snl
    this.t_soisno = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    this.t_soisno[:, :] = SPVAL
    this.t_ssbef = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    this.t_ssbef[:, :] = SPVAL
    this.t_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_h2osfc[:] = SPVAL
    this.t_h2osfc_bef = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_h2osfc_bef[:] = SPVAL
    this.t_soi10cm = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_soi10cm[:] = SPVAL
    this.t_soi17cm = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_soi17cm[:] = SPVAL
    this.t_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_grnd[:] = SPVAL
    this.t_lake = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevlak), dtype=np.float64)
    this.t_lake[:, :] = SPVAL
    this.t_grnd_r = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_grnd_r[:] = SPVAL
    this.t_grnd_u = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_grnd_u[:] = SPVAL
    this.snot_top = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.snot_top[:] = SPVAL
    this.dtdz_top = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.dtdz_top[:] = SPVAL
    this.thv = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.thv[:] = SPVAL
    this.hc_soi = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.hc_soi[:] = SPVAL
    this.hc_soisno = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.hc_soisno[:] = SPVAL
    this.emg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.emg[:] = SPVAL
    this.fact = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    this.fact[:, :] = SPVAL
    this.c_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.c_h2osfc[:] = SPVAL
    this.t_nearsurf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    this.t_nearsurf[:] = SPVAL
    this.t_soisno[begc - 1:endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = SPVAL
    data2dptr = this.t_soisno[:, ((-_elm_varpar.nlevsno) + 1) - 1:0]  # ptr alias (view)
    pass  # hist_addfld2d (infra stub)
    this.t_soisno[begc - 1:endc, :] = SPVAL
    data2dptr = this.t_soisno[:, 0:_elm_varpar.nlevgrnd]  # ptr alias (view)
    pass  # hist_addfld2d (infra stub)
    this.t_soisno[begc - 1:endc, :] = SPVAL
    data2dptr = this.t_soisno[:, 0:_elm_varpar.nlevgrnd]  # ptr alias (view)
    pass  # hist_addfld2d (infra stub)
    this.t_h2osfc[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.t_soi10cm[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.t_grnd[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.t_lake[begc - 1:endc, :] = SPVAL
    pass  # hist_addfld2d (infra stub)
    this.t_grnd_r[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.t_grnd_u[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.snot_top[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.dtdz_top[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.hc_soi[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    this.hc_soisno[begc - 1:endc] = SPVAL
    pass  # hist_addfld1d (infra stub)
    if _elm_varctl.use_cn:
        this.emg[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (snl[c - 1] < 0):
            for j in range((snl[c - 1] + 1), 0 + 1):
                this.t_soisno[c - 1, j - 1] = F_250P
        if (not _land.lun_pp.lakpoi[l - 1]):
            if ((_land.lun_pp.itype[l - 1] == _lan.ISTICE) or (_land.lun_pp.itype[l - 1] == _lan.ISTICE_MEC)):
                this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_250P
            elif (_land.lun_pp.itype[l - 1] == _lan.ISTWET):
                this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_277P
            elif _land.lun_pp.urbpoi[l - 1]:
                if _elm_varctl.use_vancouver:
                    if ((_columntype.col_pp.itype[c - 1] == _col.icol_road_perv) or (_columntype.col_pp.itype[c - 1] == _col.icol_road_imperv)):
                        for j in range(1, _elm_varpar.nlevgrnd + 1):
                            this.t_soisno[c - 1, j - 1] = (F32_297P56 - (((j - 1)) * ((((F32_297P56 - F32_293P16)) / ((_elm_varpar.nlevgrnd - 1))))))
                    elif (((_columntype.col_pp.itype[c - 1] == _col.icol_sunwall) or (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall)) or (_columntype.col_pp.itype[c - 1] == _col.icol_roof)):
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevurb] = F32_297P56
                    else:
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_283P
                elif _elm_varctl.use_mexicocity:
                    if ((_columntype.col_pp.itype[c - 1] == _col.icol_road_perv) or (_columntype.col_pp.itype[c - 1] == _col.icol_road_imperv)):
                        for j in range(1, _elm_varpar.nlevgrnd + 1):
                            this.t_soisno[c - 1, j - 1] = (F32_289P46 - (((j - 1)) * ((((F32_289P46 - F32_295P16)) / ((_elm_varpar.nlevgrnd - 1))))))
                    elif (((_columntype.col_pp.itype[c - 1] == _col.icol_sunwall) or (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall)) or (_columntype.col_pp.itype[c - 1] == _col.icol_roof)):
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevurb] = F32_289P46
                    else:
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_283P
                else:
                    if ((_columntype.col_pp.itype[c - 1] == _col.icol_road_perv) or (_columntype.col_pp.itype[c - 1] == _col.icol_road_imperv)):
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_274P
                    elif (((_columntype.col_pp.itype[c - 1] == _col.icol_sunwall) or (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall)) or (_columntype.col_pp.itype[c - 1] == _col.icol_roof)):
                        this.t_soisno[c - 1, 0:_elm_varpar.nlevurb] = F_292P
            else:
                if _elm_varctl.use_arctic_init:
                    g = _land.lun_pp.gridcell[l - 1]
                    this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = (F_250P + (F_40P * math.cos(_gri.grc_pp.lat[g - 1])))
                else:
                    this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_274P
            this.t_grnd[c - 1] = this.t_soisno[c - 1, (snl[c - 1] + 1) - 1]
        if _land.lun_pp.lakpoi[l - 1]:
            this.t_soisno[c - 1, 0:_elm_varpar.nlevgrnd] = F_277P
            this.t_lake[c - 1, 0:_elm_varpar.nlevlak] = F_277P
            this.t_grnd[c - 1] = F_277P
        this.t_soi17cm[c - 1] = this.t_grnd[c - 1]
        if (_columntype.col_pp.itype[c - 1] == _col.icol_roof):
            this.emg[c - 1] = _urbanparamstype.urbanparams_vars.em_roof[l - 1]
        if (_columntype.col_pp.itype[c - 1] == _col.icol_sunwall):
            this.emg[c - 1] = _urbanparamstype.urbanparams_vars.em_wall[l - 1]
        if (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall):
            this.emg[c - 1] = _urbanparamstype.urbanparams_vars.em_wall[l - 1]
        if (_columntype.col_pp.itype[c - 1] == _col.icol_road_imperv):
            this.emg[c - 1] = _urbanparamstype.urbanparams_vars.em_improad[l - 1]
        if (_columntype.col_pp.itype[c - 1] == _col.icol_road_perv):
            this.emg[c - 1] = _urbanparamstype.urbanparams_vars.em_perroad[l - 1]
    this.t_h2osfc = F_274P
    return

def col_es_restart(this, bounds, ncid, flag):
    """L1326-L1376 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L1343-L1346
    pass  # restartvar (infra stub)
    # B002 <- L1348-L1351
    pass  # restartvar (infra stub)
    # B003 <- L1352-L1354
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.t_h2osfc[bounds.begc - 1:bounds.endc] = F_274P0
    # B004 <- L1356-L1359
    pass  # restartvar (infra stub)
    # B005 <- L1361-L1364
    pass  # restartvar (infra stub)
    # B006 <- L1366-L1369
    pass  # restartvar (infra stub)
    # B007 <- L1371-L1374
    pass  # restartvar (infra stub)
    return ncid

def col_es_clean(this):
    """L1379-L1385 subroutine (machine-translated)."""
    # B001 <- L1384-L1384
    pass  # deallocate of derived components
    return

def col_ws_init(this, begc, endc, h2osno_input, snow_depth_input, watsat_input):
    """L1390-L1874 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    data2dptr = None
    data1dptr = None
    snowbd = 0.0
    fmelt = 0.0
    c = 0
    l = 0
    j = 0
    nlevs = 0
    nlevbed = 0
    ncells = 0
    # B001 <- L1410-L1410
    this.h2osoi_liq = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B002 <- L1410-L1410
    this.h2osoi_liq[:, :] = SPVAL
    # B003 <- L1411-L1411
    this.h2osoi_ice = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B004 <- L1411-L1411
    this.h2osoi_ice[:, :] = SPVAL
    # B005 <- L1412-L1412
    this.h2osoi_vol = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B006 <- L1412-L1412
    this.h2osoi_vol[:, :] = SPVAL
    # B007 <- L1413-L1413
    this.h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L1413-L1413
    this.h2osfc[:] = SPVAL
    # B009 <- L1414-L1414
    this.h2ocan = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L1414-L1414
    this.h2ocan[:] = SPVAL
    # B011 <- L1415-L1415
    this.wslake_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L1415-L1415
    this.wslake_col[:] = SPVAL
    # B013 <- L1416-L1416
    this.total_plant_stored_h2o = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B014 <- L1416-L1416
    this.total_plant_stored_h2o[:] = SPVAL
    # B015 <- L1417-L1417
    this.h2osoi_liqvol = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B016 <- L1417-L1417
    this.h2osoi_liqvol[:, :] = SPVAL
    # B017 <- L1418-L1418
    this.h2osoi_icevol = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B018 <- L1418-L1418
    this.h2osoi_icevol[:, :] = SPVAL
    # B019 <- L1419-L1419
    this.h2osoi_liq_old = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B020 <- L1419-L1419
    this.h2osoi_liq_old[:, :] = SPVAL
    # B021 <- L1420-L1420
    this.h2osoi_ice_old = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B022 <- L1420-L1420
    this.h2osoi_ice_old[:, :] = SPVAL
    # B023 <- L1421-L1421
    this.bw = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B024 <- L1421-L1421
    this.bw[:, :] = SPVAL
    # B025 <- L1422-L1422
    this.smp_l = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B026 <- L1422-L1422
    this.smp_l[:, :] = SPVAL
    # B027 <- L1423-L1423
    this.soilp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B028 <- L1423-L1423
    this.soilp[:, :] = 0.0
    # B029 <- L1424-L1424
    this.swe_old = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B030 <- L1424-L1424
    this.swe_old[:, :] = SPVAL
    # B031 <- L1425-L1425
    this.snw_rds = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B032 <- L1425-L1425
    this.snw_rds[:, :] = SPVAL
    # B033 <- L1426-L1426
    this.air_vol = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B034 <- L1426-L1426
    this.air_vol[:, :] = SPVAL
    # B035 <- L1427-L1427
    this.qg_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L1427-L1427
    this.qg_snow[:] = SPVAL
    # B037 <- L1428-L1428
    this.qg_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L1428-L1428
    this.qg_soil[:] = SPVAL
    # B039 <- L1429-L1429
    this.qg_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L1429-L1429
    this.qg_h2osfc[:] = SPVAL
    # B041 <- L1430-L1430
    this.qg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L1430-L1430
    this.qg[:] = SPVAL
    # B043 <- L1431-L1431
    this.dqgdt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L1431-L1431
    this.dqgdt[:] = SPVAL
    # B045 <- L1432-L1432
    this.h2osoi_liqice_10cm = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L1432-L1432
    this.h2osoi_liqice_10cm[:] = SPVAL
    # B047 <- L1433-L1433
    this.h2osno = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L1433-L1433
    this.h2osno[:] = SPVAL
    # B049 <- L1434-L1434
    this.h2osno_old = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L1434-L1434
    this.h2osno_old[:] = SPVAL
    # B051 <- L1435-L1435
    this.h2osno_top = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L1435-L1435
    this.h2osno_top[:] = SPVAL
    # B053 <- L1436-L1436
    this.sno_liq_top = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L1436-L1436
    this.sno_liq_top[:] = SPVAL
    # B055 <- L1437-L1437
    this.snowice = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L1437-L1437
    this.snowice[:] = SPVAL
    # B057 <- L1438-L1438
    this.snowliq = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L1438-L1438
    this.snowliq[:] = SPVAL
    # B059 <- L1439-L1439
    this.int_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L1439-L1439
    this.int_snow[:] = SPVAL
    # B061 <- L1440-L1440
    this.snow_depth = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L1440-L1440
    this.snow_depth[:] = SPVAL
    # B063 <- L1441-L1441
    this.snowdp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L1441-L1441
    this.snowdp[:] = SPVAL
    # B065 <- L1442-L1442
    this.snow_persistence = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L1442-L1442
    this.snow_persistence[:] = SPVAL
    # B067 <- L1443-L1445
    if _elm_varctl.use_fan:
        this.h2osoi_tend_tsl_col = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
        this.h2osoi_tend_tsl_col[:] = SPVAL
    # B068 <- L1446-L1446
    this.snw_rds_top = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B069 <- L1446-L1446
    this.snw_rds_top[:] = SPVAL
    # B070 <- L1447-L1447
    this.do_capsnow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B071 <- L1448-L1448
    this.frac_sno = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L1448-L1448
    this.frac_sno[:] = SPVAL
    # B073 <- L1449-L1449
    this.frac_sno_eff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B074 <- L1449-L1449
    this.frac_sno_eff[:] = SPVAL
    # B075 <- L1450-L1450
    this.frac_iceold = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B076 <- L1450-L1450
    this.frac_iceold[:, :] = SPVAL
    # B077 <- L1451-L1451
    this.frac_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B078 <- L1451-L1451
    this.frac_h2osfc[:] = SPVAL
    # B079 <- L1452-L1452
    this.frac_h2osfc_act = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B080 <- L1452-L1452
    this.frac_h2osfc_act[:] = SPVAL
    # B081 <- L1453-L1453
    this.wf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B082 <- L1453-L1453
    this.wf[:] = SPVAL
    # B083 <- L1454-L1454
    this.wf2 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L1454-L1454
    this.wf2[:] = SPVAL
    # B085 <- L1455-L1455
    this.finundated = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L1455-L1455
    this.finundated[:] = SPVAL
    # B087 <- L1456-L1456
    this.begwb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L1456-L1456
    this.begwb[:] = SPVAL
    # B089 <- L1457-L1457
    this.endwb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L1457-L1457
    this.endwb[:] = SPVAL
    # B091 <- L1458-L1458
    this.errh2o = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L1458-L1458
    this.errh2o[:] = SPVAL
    # B093 <- L1459-L1459
    this.errh2osno = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L1459-L1459
    this.errh2osno[:] = SPVAL
    # B095 <- L1460-L1460
    this.h2osoi_liq_depth_intg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B096 <- L1460-L1460
    this.h2osoi_liq_depth_intg[:] = SPVAL
    # B097 <- L1461-L1461
    this.h2osoi_ice_depth_intg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L1461-L1461
    this.h2osoi_ice_depth_intg[:] = SPVAL
    # B099 <- L1462-L1462
    ncells = ((((endc - begc) + 1)) * _elm_varpar.nlevgrnd)
    # B100 <- L1463-L1463
    this.vsfm_fliq_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B101 <- L1463-L1463
    this.vsfm_fliq_col_1d[:] = SPVAL
    # B102 <- L1464-L1464
    this.vsfm_sat_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B103 <- L1464-L1464
    this.vsfm_sat_col_1d[:] = SPVAL
    # B104 <- L1465-L1465
    this.vsfm_mass_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B105 <- L1465-L1465
    this.vsfm_mass_col_1d[:] = SPVAL
    # B106 <- L1466-L1466
    this.vsfm_smpl_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B107 <- L1466-L1466
    this.vsfm_smpl_col_1d[:] = SPVAL
    # B108 <- L1467-L1467
    this.vsfm_soilp_col_1d = np.zeros((ncells,), dtype=np.float64)
    # B109 <- L1467-L1467
    this.vsfm_soilp_col_1d[:] = SPVAL
    # B110 <- L1468-L1468
    this.h2orof = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B111 <- L1468-L1468
    this.h2orof[:] = SPVAL
    # B112 <- L1469-L1469
    this.frac_h2orof = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B113 <- L1469-L1469
    this.frac_h2orof[:] = SPVAL
    # B114 <- L1470-L1470
    this.frac_h2oocn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B115 <- L1470-L1470
    this.frac_h2oocn[:] = _shr_infnan_mod.shr_infnan_nan
    # B116 <- L1471-L1479
    if _elm_varctl.use_polygonal_tundra:
        this.iwp_microrel = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
        this.iwp_microrel[:] = SPVAL
        this.iwp_exclvol = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
        this.iwp_exclvol[:] = SPVAL
        this.iwp_ddep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
        this.iwp_ddep[:] = SPVAL
        this.iwp_subsidence = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
        this.iwp_subsidence[:] = SPVAL
        this.frac_melted = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
        this.frac_melted[:, :] = SPVAL
        this.excess_ice = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
        this.excess_ice[:, :] = SPVAL
    # B117 <- L1484-L1484
    data2dptr = this.h2osoi_liq[:, ((-_elm_varpar.nlevsno) + 1) - 1:0]  # ptr alias (view)
    # B118 <- L1485-L1487
    pass  # hist_addfld2d (infra stub)
    # B119 <- L1489-L1489
    data2dptr = this.h2osoi_ice[:, ((-_elm_varpar.nlevsno) + 1) - 1:0]  # ptr alias (view)
    # B120 <- L1490-L1492
    pass  # hist_addfld2d (infra stub)
    # B121 <- L1494-L1494
    this.h2osoi_liq[begc - 1:endc, :] = SPVAL
    # B122 <- L1496-L1498
    pass  # hist_addfld2d (infra stub)
    # B123 <- L1500-L1500
    this.h2osoi_liq[begc - 1:endc, :] = SPVAL
    # B124 <- L1501-L1503
    pass  # hist_addfld2d (infra stub)
    # B125 <- L1505-L1505
    this.h2osoi_ice[begc - 1:endc, :] = SPVAL
    # B126 <- L1506-L1508
    pass  # hist_addfld2d (infra stub)
    # B127 <- L1510-L1510
    this.h2osoi_ice[begc - 1:endc, :] = SPVAL
    # B128 <- L1511-L1513
    pass  # hist_addfld2d (infra stub)
    # B129 <- L1515-L1538
    if _elm_varctl.use_polygonal_tundra:
        this.iwp_subsidence[begc - 1:endc] = SPVAL
        this.iwp_ddep[begc - 1:endc] = SPVAL
        this.iwp_exclvol[begc - 1:endc] = SPVAL
        this.iwp_microrel[begc - 1:endc] = SPVAL
        this.frac_melted[begc - 1:endc, :] = SPVAL
        this.excess_ice[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld2d (infra stub)
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld2d (infra stub)
    # B130 <- L1541-L1541
    this.h2osfc[begc - 1:endc] = SPVAL
    # B131 <- L1542-L1544
    pass  # hist_addfld1d (infra stub)
    # B132 <- L1546-L1546
    this.h2osoi_vol[begc - 1:endc, :] = SPVAL
    # B133 <- L1547-L1549
    pass  # hist_addfld2d (infra stub)
    # B134 <- L1551-L1551
    this.bw[begc - 1:endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = SPVAL
    # B135 <- L1552-L1552
    data2dptr = this.bw[:, ((-_elm_varpar.nlevsno) + 1) - 1:0]  # ptr alias (view)
    # B136 <- L1553-L1555
    pass  # hist_addfld2d (infra stub)
    # B137 <- L1557-L1557
    this.snw_rds[begc - 1:endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = SPVAL
    # B138 <- L1558-L1558
    data2dptr = this.snw_rds[:, ((-_elm_varpar.nlevsno) + 1) - 1:0]  # ptr alias (view)
    # B139 <- L1559-L1561
    pass  # hist_addfld2d (infra stub)
    # B140 <- L1563-L1563
    this.snw_rds_top[begc - 1:endc] = SPVAL
    # B141 <- L1564-L1566
    pass  # hist_addfld1d (infra stub)
    # B142 <- L1568-L1568
    this.sno_liq_top[begc - 1:endc] = SPVAL
    # B143 <- L1569-L1571
    pass  # hist_addfld1d (infra stub)
    # B144 <- L1573-L1573
    this.h2osoi_liqice_10cm[begc - 1:endc] = SPVAL
    # B145 <- L1574-L1577
    pass  # hist_addfld1d (infra stub)
    # B146 <- L1579-L1581
    pass  # hist_addfld1d (infra stub)
    # B147 <- L1583-L1583
    this.h2osno_top[begc - 1:endc] = SPVAL
    # B148 <- L1584-L1586
    pass  # hist_addfld1d (infra stub)
    # B149 <- L1588-L1588
    this.snowice[begc - 1:endc] = SPVAL
    # B150 <- L1589-L1591
    pass  # hist_addfld1d (infra stub)
    # B151 <- L1593-L1593
    this.snowliq[begc - 1:endc] = SPVAL
    # B152 <- L1594-L1596
    pass  # hist_addfld1d (infra stub)
    # B153 <- L1598-L1598
    this.int_snow[begc - 1:endc] = SPVAL
    # B154 <- L1599-L1601
    pass  # hist_addfld1d (infra stub)
    # B155 <- L1603-L1603
    this.snow_depth[begc - 1:endc] = SPVAL
    # B156 <- L1604-L1606
    pass  # hist_addfld1d (infra stub)
    # B157 <- L1608-L1608
    this.snowdp[begc - 1:endc] = SPVAL
    # B158 <- L1609-L1611
    pass  # hist_addfld1d (infra stub)
    # B159 <- L1613-L1618
    if _elm_varctl.create_glacier_mec_landunit:
        this.snow_persistence[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B160 <- L1620-L1627
    if _elm_varctl.use_fan:
        this.h2osoi_tend_tsl_col[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B161 <- L1629-L1629
    this.frac_sno[begc - 1:endc] = SPVAL
    # B162 <- L1630-L1632
    pass  # hist_addfld1d (infra stub)
    # B163 <- L1634-L1634
    this.frac_sno_eff[begc - 1:endc] = SPVAL
    # B164 <- L1635-L1637
    pass  # hist_addfld1d (infra stub)
    # B165 <- L1639-L1644
    if _elm_varctl.use_cn:
        this.frac_iceold[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld2d (infra stub)
    # B166 <- L1646-L1646
    this.frac_h2osfc[begc - 1:endc] = SPVAL
    # B167 <- L1647-L1649
    pass  # hist_addfld1d (infra stub)
    # B168 <- L1651-L1651
    this.frac_h2osfc_act[begc - 1:endc] = SPVAL
    # B169 <- L1653-L1658
    if _elm_varctl.use_cn:
        this.wf[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B170 <- L1660-L1660
    this.errh2o[begc - 1:endc] = SPVAL
    # B171 <- L1661-L1663
    pass  # hist_addfld1d (infra stub)
    # B172 <- L1665-L1665
    this.errh2osno[begc - 1:endc] = SPVAL
    # B173 <- L1666-L1668
    pass  # hist_addfld1d (infra stub)
    # B174 <- L1671-L1671
    this.wslake_col[begc - 1:endc] = SPVAL
    # B175 <- L1672-L1676
    if _elm_varctl.use_lake_wat_storage:
        pass  # hist_addfld1d (infra stub)
    # B176 <- L1683-L1683
    this.wslake_col[begc - 1:endc] = 0.0
    # B177 <- L1685-L1872
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        this.h2osno[c - 1] = h2osno_input[(c) - (begc)]
        this.int_snow[c - 1] = h2osno_input[(c) - (begc)]
        this.snow_depth[c - 1] = snow_depth_input[(c) - (begc)]
        this.snow_persistence[c - 1] = 0.0
        this.wf[c - 1] = SPVAL
        this.wf2[c - 1] = SPVAL
        this.total_plant_stored_h2o[c - 1] = 0.0
        this.h2osfc[c - 1] = 0.0
        this.h2ocan[c - 1] = 0.0
        this.frac_h2osfc[c - 1] = 0.0
        this.frac_h2osfc_act[c - 1] = 0.0
        this.h2orof[c - 1] = 0.0
        this.frac_h2orof[c - 1] = 0.0
        this.frac_h2oocn[c - 1] = 0.0
        if _land.lun_pp.urbpoi[l - 1]:
            this.frac_sno[c - 1] = _f_min((this.snow_depth[c - 1] / F_0P05), 1.0)
        else:
            this.frac_sno[c - 1] = 0.0
            if (this.snow_depth[c - 1] > 0.0):
                snowbd = _f_min(F_400P, (this.h2osno[c - 1] / this.snow_depth[c - 1]))
                fmelt = (((snowbd / F32_100P)) ** 1.0)
                this.frac_sno[c - 1] = math.tanh((this.snow_depth[c - 1] / (((F32_2P5 * _elm_varcon.zlnd) * fmelt))))
        if (_columntype.col_pp.snl[c - 1] < 0):
            this.snw_rds[c - 1, (_columntype.col_pp.snl[c - 1] + 1) - 1:0] = SNW_RDS_MIN
            this.snw_rds[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:_columntype.col_pp.snl[c - 1]] = 0.0
            this.snw_rds_top[c - 1] = SNW_RDS_MIN
        elif (this.h2osno[c - 1] > 0.0):
            this.snw_rds[c - 1, 0 - 1] = SNW_RDS_MIN
            this.snw_rds[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:(-1)] = 0.0
            this.snw_rds_top[c - 1] = SPVAL
            this.sno_liq_top[c - 1] = SPVAL
        else:
            this.snw_rds[c - 1, :] = 0.0
            this.snw_rds_top[c - 1] = SPVAL
            this.sno_liq_top[c - 1] = SPVAL
        this.h2osoi_vol[c - 1, 0:] = SPVAL
        this.h2osoi_liq[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:] = SPVAL
        this.h2osoi_ice[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:] = SPVAL
        if (not _land.lun_pp.lakpoi[l - 1]):
            nlevbed = _columntype.col_pp.nlevbed[c - 1]
            if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
                nlevs = _elm_varpar.nlevgrnd
                for j in range(1, nlevs + 1):
                    if (j > nlevbed):
                        this.h2osoi_vol[c - 1, j - 1] = 0.0
                    else:
                        if (_elm_varctl.use_fates or _elm_varctl.use_hydrstress):
                            this.h2osoi_vol[c - 1, j - 1] = (F_0P70 * watsat_input[(c) - (begc), j - 1])
                        elif _elm_varctl.use_arctic_init:
                            this.h2osoi_vol[c - 1, j - 1] = watsat_input[(c) - (begc), j - 1]
                        else:
                            this.h2osoi_vol[c - 1, j - 1] = F_0P15
                        if _elm_varctl.use_polygonal_tundra:
                            this.frac_melted[c - 1, j - 1] = 0.0
            elif _land.lun_pp.urbpoi[l - 1]:
                if (_columntype.col_pp.itype[c - 1] == _col.icol_road_perv):
                    nlevs = _elm_varpar.nlevgrnd
                    for j in range(1, nlevs + 1):
                        if (j <= nlevbed):
                            this.h2osoi_vol[c - 1, j - 1] = F_0P3
                        else:
                            this.h2osoi_vol[c - 1, j - 1] = 0.0
                elif (_columntype.col_pp.itype[c - 1] == _col.icol_road_imperv):
                    nlevs = _elm_varpar.nlevgrnd
                    for j in range(1, nlevs + 1):
                        this.h2osoi_vol[c - 1, j - 1] = 0.0
                else:
                    nlevs = _elm_varpar.nlevurb
                    for j in range(1, nlevs + 1):
                        this.h2osoi_vol[c - 1, j - 1] = 0.0
            elif (_land.lun_pp.itype[l - 1] == _lan.ISTWET):
                nlevs = _elm_varpar.nlevgrnd
                for j in range(1, nlevs + 1):
                    if (j > nlevbed):
                        this.h2osoi_vol[c - 1, j - 1] = 0.0
                    else:
                        this.h2osoi_vol[c - 1, j - 1] = 1.0
            elif ((_land.lun_pp.itype[l - 1] == _lan.ISTICE) or (_land.lun_pp.itype[l - 1] == _lan.ISTICE_MEC)):
                nlevs = _elm_varpar.nlevgrnd
                for j in range(1, nlevs + 1):
                    this.h2osoi_vol[c - 1, j - 1] = 1.0
            for j in range(1, nlevs + 1):
                this.h2osoi_vol[c - 1, j - 1] = _f_min(this.h2osoi_vol[c - 1, j - 1], watsat_input[(c) - (begc), j - 1])
                if (col_es.t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= SHR_CONST_TKFRZ):
                    this.h2osoi_ice[c - 1, j - 1] = ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denice) * this.h2osoi_vol[c - 1, j - 1])
                    this.h2osoi_liq[c - 1, j - 1] = 0.0
                else:
                    this.h2osoi_ice[c - 1, j - 1] = 0.0
                    this.h2osoi_liq[c - 1, j - 1] = ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denh2o) * this.h2osoi_vol[c - 1, j - 1])
            for j in range(((-_elm_varpar.nlevsno) + 1), 0 + 1):
                if (j > _columntype.col_pp.snl[c - 1]):
                    if _elm_varctl.use_extrasnowlayers:
                        if ((_land.lun_pp.itype[l - 1] == _lan.ISTICE) or (_land.lun_pp.itype[l - 1] == _lan.ISTICE_MEC)):
                            this.h2osoi_ice[c - 1, j - 1] = (_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.bdfirn)
                            this.h2osoi_liq[c - 1, j - 1] = 0.0
                        else:
                            this.h2osoi_ice[c - 1, j - 1] = (_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.bdsno)
                            this.h2osoi_liq[c - 1, j - 1] = 0.0
                    else:
                        this.h2osoi_ice[c - 1, j - 1] = (_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * F_250P)
                        this.h2osoi_liq[c - 1, j - 1] = 0.0
        if _land.lun_pp.lakpoi[l - 1]:
            for j in range(((-_elm_varpar.nlevsno) + 1), 0 + 1):
                if (j > _columntype.col_pp.snl[c - 1]):
                    this.h2osoi_ice[c - 1, j - 1] = (_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.bdsno)
                    this.h2osoi_liq[c - 1, j - 1] = 0.0
            for j in range(1, _elm_varpar.nlevgrnd + 1):
                if (j <= _elm_varpar.nlevsoi):
                    this.h2osoi_vol[c - 1, j - 1] = watsat_input[(c) - (begc), j - 1]
                    this.h2osoi_liq[c - 1, j - 1] = SPVAL
                    this.h2osoi_ice[c - 1, j - 1] = SPVAL
                else:
                    this.h2osoi_vol[c - 1, j - 1] = 0.0
        for j in range(1, _elm_varpar.nlevgrnd + 1):
            if (col_es.t_soisno[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] <= TFRZ):
                this.h2osoi_ice[c - 1, j - 1] = ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denice) * this.h2osoi_vol[c - 1, j - 1])
                this.h2osoi_liq[c - 1, j - 1] = 0.0
            else:
                this.h2osoi_ice[c - 1, j - 1] = 0.0
                this.h2osoi_liq[c - 1, j - 1] = ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denh2o) * this.h2osoi_vol[c - 1, j - 1])
        this.h2osoi_liq_old[c - 1, :] = this.h2osoi_liq[c - 1, :]
        this.h2osoi_ice_old[c - 1, :] = this.h2osoi_ice[c - 1, :]
        if _elm_varctl.use_polygonal_tundra:
            this.excess_ice[c - 1, :] = F_0P36
            this.iwp_subsidence[c - 1] = 0.0
            this.frac_melted[c - 1, :] = 0.0
    return

def col_ws_restart(this, bounds, ncid, flag, watsat_input):
    """L1877-L2111 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    c = 0
    l = 0
    j = 0
    nlevs = 0
    maxwatsat = 0.0
    excess = 0.0
    totwat = 0.0
    # B001 <- L1900-L1903
    pass  # restartvar (infra stub)
    # B002 <- L1904-L1906
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.h2osfc[bounds.begc - 1:bounds.endc] = 0.0
    # B003 <- L1908-L1913
    if _elm_varctl.do_budgets:
        pass  # restartvar (infra stub)
    # B004 <- L1915-L1918
    pass  # restartvar (infra stub)
    # B005 <- L1920-L1923
    pass  # restartvar (infra stub)
    # B006 <- L1925-L1950
    if _elm_varctl.use_polygonal_tundra:
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B007 <- L1952-L1955
    pass  # restartvar (infra stub)
    # B008 <- L1957-L1960
    pass  # restartvar (infra stub)
    # B009 <- L1962-L1965
    pass  # restartvar (infra stub)
    # B010 <- L1966-L1992
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        if _spmdmod.masterproc:
            pass  # write(iulog,...) log — no dataflow
        for c in range(bounds.begc, bounds.endc + 1):
            if (_columntype.col_pp.snl[c - 1] < 0):
                this.snw_rds[c - 1, (_columntype.col_pp.snl[c - 1] + 1) - 1:0] = SNW_RDS_MIN
                this.snw_rds[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:_columntype.col_pp.snl[c - 1]] = 0.0
                this.snw_rds_top[c - 1] = SNW_RDS_MIN
                this.sno_liq_top[c - 1] = (this.h2osoi_liq[c - 1, (_columntype.col_pp.snl[c - 1] + 1) - 1] / ((this.h2osoi_liq[c - 1, (_columntype.col_pp.snl[c - 1] + 1) - 1] + this.h2osoi_ice[c - 1, (_columntype.col_pp.snl[c - 1] + 1) - 1])))
            elif (this.h2osno[c - 1] > 0.0):
                this.snw_rds[c - 1, 0 - 1] = SNW_RDS_MIN
                this.snw_rds[c - 1, ((-_elm_varpar.nlevsno) + 1) - 1:(-1)] = 0.0
                this.snw_rds_top[c - 1] = SPVAL
                this.sno_liq_top[c - 1] = SPVAL
            else:
                this.snw_rds[c - 1, :] = 0.0
                this.snw_rds_top[c - 1] = SPVAL
                this.sno_liq_top[c - 1] = SPVAL
    # B011 <- L1994-L1997
    pass  # restartvar (infra stub)
    # B012 <- L1998-L2000
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.int_snow[:] = 0.0
    # B013 <- L2002-L2005
    pass  # restartvar (infra stub)
    # B014 <- L2007-L2010
    pass  # restartvar (infra stub)
    # B015 <- L2011-L2013
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.snow_persistence[:] = 0.0
    # B016 <- L2015-L2018
    pass  # restartvar (infra stub)
    # B017 <- L2020-L2023
    pass  # restartvar (infra stub)
    # B018 <- L2024-L2026
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.frac_sno_eff[bounds.begc - 1:bounds.endc] = 0.0
    # B019 <- L2028-L2031
    pass  # restartvar (infra stub)
    # B020 <- L2032-L2034
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.frac_h2osfc[bounds.begc - 1:bounds.endc] = 0.0
    # B021 <- L2036-L2041
    if _elm_varctl.use_cn:
        pass  # restartvar (infra stub)
    # B022 <- L2043-L2047
    if _elm_varctl.use_lake_wat_storage:
        pass  # restartvar (infra stub)
    # B023 <- L2050-L2067
    if (_fstr_eq(flag, 'read')):
        for c in range(bounds.begc, bounds.endc + 1):
            l = _columntype.col_pp.landunit[c - 1]
            if (((_columntype.col_pp.itype[c - 1] == _col.icol_sunwall) or (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall)) or (_columntype.col_pp.itype[c - 1] == _col.icol_roof)):
                nlevs = _elm_varpar.nlevurb
            else:
                nlevs = _elm_varpar.nlevgrnd
            if (_land.lun_pp.itype[l - 1] != _lan.ISTDLAK):
                for j in range(1, nlevs + 1):
                    this.h2osoi_vol[c - 1, j - 1] = ((this.h2osoi_liq[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denh2o))) + (this.h2osoi_ice[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denice))))
    # B024 <- L2070-L2109
    if (_fstr_eq(flag, 'read')):
        if (_elm_time_manager.is_first_step() and _elm_varctl.bound_h2osoi):
            for c in range(bounds.begc, bounds.endc + 1):
                l = _columntype.col_pp.landunit[c - 1]
                if (((_columntype.col_pp.itype[c - 1] == _col.icol_sunwall) or (_columntype.col_pp.itype[c - 1] == _col.icol_shadewall)) or (_columntype.col_pp.itype[c - 1] == _col.icol_roof)):
                    nlevs = _elm_varpar.nlevurb
                else:
                    nlevs = _elm_varpar.nlevgrnd
                for j in range(1, nlevs + 1):
                    l = _columntype.col_pp.landunit[c - 1]
                    if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
                        this.h2osoi_liq[c - 1, j - 1] = _f_max(0.0, this.h2osoi_liq[c - 1, j - 1])
                        this.h2osoi_ice[c - 1, j - 1] = _f_max(0.0, this.h2osoi_ice[c - 1, j - 1])
                        this.h2osoi_vol[c - 1, j - 1] = ((this.h2osoi_liq[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denh2o))) + (this.h2osoi_ice[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denice))))
                        if (j == 1):
                            maxwatsat = (((((watsat_input[(c) - (bounds.begc), j - 1] * _columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) * F_1000P0) + _elm_varcon.pondmx)) / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * F_1000P0)))
                        else:
                            maxwatsat = watsat_input[(c) - (bounds.begc), j - 1]
                        if (this.h2osoi_vol[c - 1, j - 1] > maxwatsat):
                            excess = ((((this.h2osoi_vol[c - 1, j - 1] - maxwatsat)) * _columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)]) * F_1000P0)
                            totwat = (this.h2osoi_liq[c - 1, j - 1] + this.h2osoi_ice[c - 1, j - 1])
                            this.h2osoi_liq[c - 1, j - 1] = (this.h2osoi_liq[c - 1, j - 1] - (((this.h2osoi_liq[c - 1, j - 1] / totwat)) * excess))
                            this.h2osoi_ice[c - 1, j - 1] = (this.h2osoi_ice[c - 1, j - 1] - (((this.h2osoi_ice[c - 1, j - 1] / totwat)) * excess))
                        this.h2osoi_liq[c - 1, j - 1] = _f_max(_elm_varcon.watmin, this.h2osoi_liq[c - 1, j - 1])
                        this.h2osoi_ice[c - 1, j - 1] = _f_max(_elm_varcon.watmin, this.h2osoi_ice[c - 1, j - 1])
                        this.h2osoi_vol[c - 1, j - 1] = ((this.h2osoi_liq[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denh2o))) + (this.h2osoi_ice[c - 1, j - 1] / ((_columntype.col_pp.dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)] * _elm_varcon.denice))))
    return ncid

def col_ws_clean(this):
    """L2115-L2121 subroutine (machine-translated)."""
    return

def col_cs_init(this, begc, endc, carbon_type, ratio, c12_carbonstate_vars=None):
    """L2126-L2621 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    l = 0
    j = 0
    k = 0
    fieldname = ''
    longname = ''
    data1dptr = None
    data2dptr = None
    fc = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    # B001 <- L2150-L2150
    this.rootc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B002 <- L2150-L2150
    this.rootc[:] = SPVAL
    # B003 <- L2151-L2151
    this.totvegc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B004 <- L2151-L2151
    this.totvegc[:] = SPVAL
    # B005 <- L2152-L2152
    this.leafc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L2152-L2152
    this.leafc[:] = SPVAL
    # B007 <- L2153-L2153
    this.deadstemc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L2153-L2153
    this.deadstemc[:] = SPVAL
    # B009 <- L2154-L2154
    this.fuelc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L2154-L2154
    this.fuelc[:] = SPVAL
    # B011 <- L2155-L2155
    this.fuelc_crop = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L2155-L2155
    this.fuelc_crop[:] = SPVAL
    # B013 <- L2156-L2156
    this.frootc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B014 <- L2156-L2156
    this.frootc[:] = SPVAL
    # B015 <- L2157-L2157
    this.seedc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L2157-L2157
    this.seedc[:] = SPVAL
    # B017 <- L2158-L2158
    this.prod1c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L2158-L2158
    this.prod1c[:] = SPVAL
    # B019 <- L2159-L2159
    this.prod10c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L2159-L2159
    this.prod10c[:] = SPVAL
    # B021 <- L2160-L2160
    this.prod100c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L2160-L2160
    this.prod100c[:] = SPVAL
    # B023 <- L2161-L2161
    this.totprodc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L2161-L2161
    this.totprodc[:] = SPVAL
    # B025 <- L2162-L2162
    this.dyn_cbal_adjustments = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L2162-L2162
    this.dyn_cbal_adjustments[:] = SPVAL
    # B027 <- L2163-L2163
    this.totpftc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L2163-L2163
    this.totpftc[:] = SPVAL
    # B029 <- L2164-L2164
    this.cwdc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L2164-L2164
    this.cwdc[:] = SPVAL
    # B031 <- L2165-L2165
    this.ctrunc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L2165-L2165
    this.ctrunc[:] = SPVAL
    # B033 <- L2166-L2166
    this.totabgc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L2166-L2166
    this.totabgc[:] = SPVAL
    # B035 <- L2167-L2167
    this.totecosysc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L2167-L2167
    this.totecosysc[:] = SPVAL
    # B037 <- L2168-L2168
    this.totcolc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L2168-L2168
    this.totcolc[:] = SPVAL
    # B039 <- L2169-L2169
    this.totblgc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L2169-L2169
    this.totblgc[:] = SPVAL
    # B041 <- L2170-L2170
    this.totvegc_abg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L2170-L2170
    this.totvegc_abg[:] = SPVAL
    # B043 <- L2171-L2171
    this.begcb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L2171-L2171
    this.begcb[:] = SPVAL
    # B045 <- L2172-L2172
    this.endcb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L2172-L2172
    this.endcb[:] = SPVAL
    # B047 <- L2173-L2173
    this.errcb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L2173-L2173
    this.errcb[:] = SPVAL
    # B049 <- L2174-L2174
    this.totpftc_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L2174-L2174
    this.totpftc_beg[:] = SPVAL
    # B051 <- L2175-L2175
    this.cwdc_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L2175-L2175
    this.cwdc_beg[:] = SPVAL
    # B053 <- L2176-L2176
    this.totlitc_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L2176-L2176
    this.totlitc_beg[:] = SPVAL
    # B055 <- L2177-L2177
    this.totsomc_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L2177-L2177
    this.totsomc_beg[:] = SPVAL
    # B057 <- L2178-L2178
    this.som1c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L2178-L2178
    this.som1c[:] = SPVAL
    # B059 <- L2179-L2179
    this.som2c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L2179-L2179
    this.som2c[:] = SPVAL
    # B061 <- L2180-L2180
    this.som3c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L2180-L2180
    this.som3c[:] = SPVAL
    # B063 <- L2181-L2181
    this.totpftc_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L2181-L2181
    this.totpftc_end[:] = SPVAL
    # B065 <- L2182-L2182
    this.cwdc_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L2182-L2182
    this.cwdc_end[:] = SPVAL
    # B067 <- L2183-L2183
    this.totlitc_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L2183-L2183
    this.totlitc_end[:] = SPVAL
    # B069 <- L2184-L2184
    this.totsomc_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L2184-L2184
    this.totsomc_end[:] = SPVAL
    # B071 <- L2185-L2185
    this.cropseedc_deficit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L2185-L2185
    this.cropseedc_deficit[:] = SPVAL
    # B073 <- L2186-L2186
    this.decomp_cpools_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B074 <- L2186-L2186
    this.decomp_cpools_vr[:, :, :] = SPVAL
    # B075 <- L2187-L2187
    this.ctrunc_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B076 <- L2187-L2187
    this.ctrunc_vr[:, :] = SPVAL
    # B077 <- L2188-L2188
    this.decomp_som2c_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B078 <- L2188-L2188
    this.decomp_som2c_vr[:, :] = SPVAL
    # B079 <- L2189-L2189
    this.decomp_cpools_1m = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B080 <- L2189-L2189
    this.decomp_cpools_1m[:, :] = SPVAL
    # B081 <- L2190-L2190
    this.decomp_cpools = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B082 <- L2190-L2190
    this.decomp_cpools[:, :] = SPVAL
    # B083 <- L2191-L2191
    this.totlitc_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L2191-L2191
    this.totlitc_1m[:] = SPVAL
    # B085 <- L2192-L2192
    this.totsomc_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L2192-L2192
    this.totsomc_1m[:] = SPVAL
    # B087 <- L2193-L2193
    this.totlitc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L2193-L2193
    this.totlitc[:] = SPVAL
    # B089 <- L2194-L2194
    this.totsomc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L2194-L2194
    this.totsomc[:] = SPVAL
    # B091 <- L2200-L2485
    if (_fstr_eq(carbon_type, 'c12')):
        this.decomp_cpools[begc - 1:endc, :] = SPVAL
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_fstr_eq(_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]), '')):
                break
            if (_cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1] and _elm_varctl.use_fates):
                continue
            if (_elm_varpar.nlevdecomp_full > 1):
                data2dptr = this.decomp_cpools_vr[:, :, l - 1]  # ptr alias (view)
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'C_vr')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' C (vertically resolved)')
                pass  # hist_addfld2d (infra stub)
            data1dptr = this.decomp_cpools[:, l - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'C')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' C')
            pass  # hist_addfld1d (infra stub)
            if (_elm_varpar.nlevdecomp_full > 1):
                data1dptr = this.decomp_cpools_1m[:, l - 1]  # ptr alias (view)
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'C_1m')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' C to 1 meter')
                pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            this.totlitc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.totsomc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.totlitc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
        this.totsomc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ctrunc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
        this.totecosysc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totcolc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (not _elm_varctl.use_fates):
            this.seedc[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.prod1c[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.totprodc[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.fuelc[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c13')):
        this.decomp_cpools_vr[begc - 1:endc, :, :] = SPVAL
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_elm_varpar.nlevdecomp_full > 1):
                data2dptr = this.decomp_cpools_vr[:, :, l - 1]  # ptr alias (view)
                fieldname = (('C13_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + 'C_vr')
                longname = (('C13 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + ' C (vertically resolved)')
                pass  # hist_addfld2d (infra stub)
            data1dptr = this.decomp_cpools[:, l - 1]  # ptr alias (view)
            fieldname = (('C13_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + 'C')
            longname = (('C13 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + ' C')
            pass  # hist_addfld1d (infra stub)
        this.totlitc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totsomc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            this.totlitc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.totsomc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.seedc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ctrunc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totecosysc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totcolc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod1c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totprodc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c14')):
        this.decomp_cpools_vr[begc - 1:endc, :, :] = SPVAL
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_elm_varpar.nlevdecomp_full > 1):
                data2dptr = this.decomp_cpools_vr[:, :, l - 1]  # ptr alias (view)
                fieldname = (('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + 'C_vr')
                longname = (('C14 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + ' C (vertically resolved)')
                pass  # hist_addfld2d (infra stub)
            data1dptr = this.decomp_cpools[:, l - 1]  # ptr alias (view)
            fieldname = (('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + 'C')
            longname = (('C14 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + ' C')
            pass  # hist_addfld1d (infra stub)
            if (_elm_varpar.nlevdecomp_full > 1):
                data1dptr = this.decomp_cpools_1m[:, l - 1]  # ptr alias (view)
                fieldname = (('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + 'C_1m')
                longname = (('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1])) + ' C to 1 meter')
                pass  # hist_addfld1d (infra stub)
        this.totlitc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totsomc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            this.totlitc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.totsomc_1m[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.seedc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.ctrunc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totecosysc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totcolc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod1c[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totprodc[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B092 <- L2491-L2558
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            if (not (c12_carbonstate_vars is not None)):
                for j in range(1, _elm_varpar.nlevdecomp + 1):
                    for k in range(1, _elm_varpar.ndecomp_pools + 1):
                        if (_elm_varcon.zsoi(j) < F32_0P3):
                            this.decomp_cpools_vr[c - 1, j - 1, k - 1] = _cndecompcascadecontype.decomp_cascade_con.initial_stock[k - 1]
                        else:
                            this.decomp_cpools_vr[c - 1, j - 1, k - 1] = 0.0
                    this.ctrunc_vr[c - 1, j - 1] = 0.0
                if (_elm_varpar.nlevdecomp > 1):
                    for j in range((_elm_varpar.nlevdecomp + 1), _elm_varpar.nlevdecomp_full + 1):
                        for k in range(1, _elm_varpar.ndecomp_pools + 1):
                            this.decomp_cpools_vr[c - 1, j - 1, k - 1] = 0.0
                        this.ctrunc_vr[c - 1, j - 1] = 0.0
                this.decomp_cpools[c - 1, 0:_elm_varpar.ndecomp_pools] = _cndecompcascadecontype.decomp_cascade_con.initial_stock[0:_elm_varpar.ndecomp_pools]
                this.decomp_cpools_1m[c - 1, 0:_elm_varpar.ndecomp_pools] = _cndecompcascadecontype.decomp_cascade_con.initial_stock[0:_elm_varpar.ndecomp_pools]
            else:
                for j in range(1, _elm_varpar.nlevdecomp + 1):
                    for k in range(1, _elm_varpar.ndecomp_pools + 1):
                        this.decomp_cpools_vr[c - 1, j - 1, k - 1] = (c12_carbonstate_vars.decomp_cpools_vr[c - 1, j - 1, k - 1] * ratio)
                    this.ctrunc_vr[c - 1, j - 1] = (c12_carbonstate_vars.ctrunc_vr[c - 1, j - 1] * ratio)
                if (_elm_varpar.nlevdecomp > 1):
                    for j in range((_elm_varpar.nlevdecomp + 1), _elm_varpar.nlevdecomp_full + 1):
                        for k in range(1, _elm_varpar.ndecomp_pools + 1):
                            this.decomp_cpools_vr[c - 1, j - 1, k - 1] = 0.0
                        this.ctrunc_vr[c - 1, j - 1] = 0.0
                this.cwdc[c - 1] = (c12_carbonstate_vars.cwdc[c - 1] * ratio)
                for k in range(1, _elm_varpar.ndecomp_pools + 1):
                    this.decomp_cpools[c - 1, k - 1] = (c12_carbonstate_vars.decomp_cpools[c - 1, k - 1] * ratio)
                    this.decomp_cpools_1m[c - 1, k - 1] = (c12_carbonstate_vars.decomp_cpools_1m[c - 1, k - 1] * ratio)
            this.cwdc[c - 1] = 0.0
            this.ctrunc[c - 1] = 0.0
            this.totlitc[c - 1] = 0.0
            this.totsomc[c - 1] = 0.0
            this.totlitc_1m[c - 1] = 0.0
            this.totsomc_1m[c - 1] = 0.0
            this.totecosysc[c - 1] = 0.0
            this.totcolc[c - 1] = 0.0
            this.cropseedc_deficit[c - 1] = 0.0
            this.seedc[c - 1] = 0.0
            this.prod10c[c - 1] = 0.0
            this.prod100c[c - 1] = 0.0
            this.prod1c[c - 1] = 0.0
            this.totprodc[c - 1] = 0.0
    # B093 <- L2562-L2562
    num_special_col = 0
    # B094 <- L2563-L2569
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
    # B095 <- L2570-L2595
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.seedc[c - 1] = 0.0
        this.prod1c[c - 1] = 0.0
        this.prod10c[c - 1] = 0.0
        this.prod100c[c - 1] = 0.0
        this.totprodc[c - 1] = 0.0
        this.totpftc[c - 1] = 0.0
        this.cwdc[c - 1] = 0.0
        this.ctrunc[c - 1] = 0.0
        this.totlitc[c - 1] = 0.0
        this.totsomc[c - 1] = 0.0
        this.totecosysc[c - 1] = 0.0
        this.totcolc[c - 1] = 0.0
        this.rootc[c - 1] = 0.0
        this.totvegc[c - 1] = 0.0
        this.leafc[c - 1] = 0.0
        this.deadstemc[c - 1] = 0.0
        this.fuelc[c - 1] = 0.0
        this.fuelc_crop[c - 1] = 0.0
        this.totlitc_1m[c - 1] = 0.0
        this.totsomc_1m[c - 1] = 0.0
        this.errcb[c - 1] = 0.0
        this.cropseedc_deficit[c - 1] = 0.0
    # B096 <- L2597-L2602
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fc in range(1, num_special_col + 1):
            c = special_col[fc - 1]
            this.ctrunc_vr[c - 1, j - 1] = 0.0
    # B097 <- L2604-L2610
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_special_col + 1):
            c = special_col[fc - 1]
            this.decomp_cpools[c - 1, k - 1] = 0.0
            this.decomp_cpools_1m[c - 1, k - 1] = 0.0
    # B098 <- L2612-L2619
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for fc in range(1, num_special_col + 1):
                c = special_col[fc - 1]
                this.decomp_cpools_vr[c - 1, j - 1, k - 1] = 0.0
    return

def col_cs_restart(this, bounds, ncid, flag, carbon_type, cnstate_vars, c12_carbonstate_vars=None):
    """L2624-L3071 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    ptr2d = None
    ptr1d = None
    varname = ''
    i = 0
    j = 0
    k = 0
    l = 0
    c = 0
    c3_del13c = 0.0
    c4_del13c = 0.0
    c3_r1 = 0.0
    c4_r1 = 0.0
    c3_r2 = 0.0
    c4_r2 = 0.0
    m = 0.0
    idata = 0
    exit_spinup = False  # declared initializer
    enter_spinup = False  # declared initializer
    restart_file_spinup_state = 0
    decomp_cascade_state = 0
    restart_file_decomp_cascade_state = 0
    # B001 <- L2662-L2667
    if _elm_varctl.do_budgets:
        pass  # restartvar (infra stub)
    # B002 <- L2669-L2674
    if ((_fstr_eq(carbon_type, 'c13')) or (_fstr_eq(carbon_type, 'c14'))):
        if (not (c12_carbonstate_vars is not None)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B003 <- L2676-L2752
    if (_fstr_eq(carbon_type, 'c12')):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'c')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.decomp_cpools_vr[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.decomp_cpools_vr[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                raise RuntimeError('endrun')  # endrun (infra stub)
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.ctrunc_vr  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.ctrunc_vr[:, 0]  # ptr alias (view)
            pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            raise RuntimeError('endrun')  # endrun (infra stub)
        if _tracer_varcon.is_active_betr_bgc:
            pass  # restartvar (infra stub)
            pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
    # B004 <- L2754-L2875
    if (_fstr_eq(carbon_type, 'c13')):
        c3_del13c = (-F_28P)
        c4_del13c = (-F_13P)
        c3_r1 = (SHR_CONST_PDB + ((((c3_del13c * SHR_CONST_PDB)) / F_1000P)))
        c3_r2 = (c3_r1 / ((1.0 + c3_r1)))
        c4_r1 = (SHR_CONST_PDB + ((((c4_del13c * SHR_CONST_PDB)) / F_1000P)))
        c4_r2 = (c4_r1 / ((1.0 + c4_r1)))
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'c_13')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.decomp_cpools_vr[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.decomp_cpools_vr[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begc, bounds.endc + 1):
                    for j in range(1, _elm_varpar.nlevdecomp + 1):
                        if ((c12_carbonstate_vars.decomp_cpools_vr[i - 1, j - 1, k - 1] != SPVAL) and (not np.isnan(this.decomp_cpools_vr[i - 1, j - 1, k - 1]))):
                            this.decomp_cpools_vr[i - 1, j - 1, k - 1] = (c12_carbonstate_vars.decomp_cpools_vr[i - 1, j - 1, k - 1] * _elm_varcon.c14ratio)
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.ctrunc_vr  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.ctrunc_vr[:, 0]  # ptr alias (view)
            pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.totlitc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.totlitc[i - 1]))):
                    this.totlitc[i - 1] = (c12_carbonstate_vars.totlitc[i - 1] * c3_r2)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.seedc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.seedc[i - 1]))):
                    this.seedc[i - 1] = (c12_carbonstate_vars.seedc[i - 1] * c3_r2)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.totcolc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.totcolc[i - 1]))):
                    this.totcolc[i - 1] = (c12_carbonstate_vars.totcolc[i - 1] * c3_r2)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod10c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod10c[i - 1]))):
                    this.prod10c[i - 1] = (c12_carbonstate_vars.prod10c[i - 1] * c3_r2)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod100c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod100c[i - 1]))):
                    this.prod100c[i - 1] = (c12_carbonstate_vars.prod100c[i - 1] * c3_r2)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod1c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod1c[i - 1]))):
                    this.prod1c[i - 1] = (c12_carbonstate_vars.prod1c[i - 1] * c3_r2)
    # B005 <- L2877-L2998
    if (_fstr_eq(carbon_type, 'c14')):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'c_14')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.decomp_cpools_vr[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.decomp_cpools_vr[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                pass  # write(iulog,...) log — no dataflow
                for i in range(bounds.begc, bounds.endc + 1):
                    for j in range(1, _elm_varpar.nlevdecomp + 1):
                        if ((c12_carbonstate_vars.decomp_cpools_vr[i - 1, j - 1, k - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.decomp_cpools_vr[i - 1, j - 1, k - 1]))):
                            this.decomp_cpools_vr[i - 1, j - 1, k - 1] = (c12_carbonstate_vars.decomp_cpools_vr[i - 1, j - 1, k - 1] * c3_r2)
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.ctrunc_vr  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.ctrunc_vr[:, 0]  # ptr alias (view)
            pass  # restartvar (infra stub)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.totlitc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.totlitc[i - 1]))):
                    this.totlitc[i - 1] = (c12_carbonstate_vars.totlitc[i - 1] * _elm_varcon.c14ratio)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.seedc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.seedc[i - 1]))):
                    this.seedc[i - 1] = (c12_carbonstate_vars.seedc[i - 1] * _elm_varcon.c14ratio)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.totcolc[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.totcolc[i - 1]))):
                    this.totcolc[i - 1] = (c12_carbonstate_vars.totcolc[i - 1] * _elm_varcon.c14ratio)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod10c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod10c[i - 1]))):
                    this.prod10c[i - 1] = (c12_carbonstate_vars.prod10c[i - 1] * _elm_varcon.c14ratio)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod100c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod100c[i - 1]))):
                    this.prod100c[i - 1] = (c12_carbonstate_vars.prod100c[i - 1] * _elm_varcon.c14ratio)
        pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            pass  # write(iulog,...) log — no dataflow
            for i in range(bounds.begc, bounds.endc + 1):
                if ((c12_carbonstate_vars.prod1c[i - 1] != SPVAL) and (not np.isnan(c12_carbonstate_vars.prod1c[i - 1]))):
                    this.prod1c[i - 1] = (c12_carbonstate_vars.prod1c[i - 1] * _elm_varcon.c14ratio)
    # B006 <- L3004-L3069
    if (((_fstr_eq(carbon_type, 'c12')) or (_fstr_eq(carbon_type, 'c13'))) or (_fstr_eq(carbon_type, 'c14'))):
        if (_fstr_eq(flag, 'write')):
            idata = _elm_varctl.spinup_state
        if (((_fstr_eq(carbon_type, 'c12')) or (((_fstr_eq(carbon_type, 'c13')) and (_fstr_eq(flag, 'read'))))) or (((_fstr_eq(carbon_type, 'c14')) and (_fstr_eq(flag, 'read'))))):
            pass  # restartvar (infra stub)
        if (_fstr_eq(flag, 'read')):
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
            for k in range(1, _elm_varpar.ndecomp_pools + 1):
                for c in range(bounds.begc, bounds.endc + 1):
                    for j in range(1, _elm_varpar.nlevdecomp + 1):
                        if exit_spinup:
                            m = _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1]
                            if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                                m = (m / cnstate_vars.scalaravg_col[c - 1, j - 1])
                        elif enter_spinup:
                            m = (1.0 / _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1])
                            if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                                m = (m * cnstate_vars.scalaravg_col[c - 1, j - 1])
                        this.decomp_cpools_vr[c - 1, j - 1, k - 1] = (this.decomp_cpools_vr[c - 1, j - 1, k - 1] * m)
    return ncid

def col_cs_summary(this, bounds, num_soilc, filter_soilc):
    """L3074-L3282 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nfixlags = 0.0
    dtime = 0.0
    c = 0
    p = 0
    j = 0
    k = 0
    l = 0
    fp = 0
    fc = 0
    maxdepth = 0.0
    nlev = 0
    # B001 <- L3093-L3093
    nlev = _elm_varpar.nlevdecomp
    # B002 <- L3094-L3094
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        nlev = _elm_varpar.nlevdecomp_full
    # B003 <- L3097-L3102
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.decomp_cpools[c - 1, l - 1] = 0.0
    # B004 <- L3104-L3113
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, nlev + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_cpools[c - 1, l - 1] = (this.decomp_cpools[c - 1, l - 1] + (this.decomp_cpools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B005 <- L3115-L3177
    if (_elm_varpar.nlevdecomp > 1):
        maxdepth = 1.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_cpools_1m[c - 1, l - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                if (_elm_varcon.zisoi(j) <= maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_cpools_1m[c - 1, l - 1] = (this.decomp_cpools_1m[c - 1, l - 1] + (this.decomp_cpools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                elif (_elm_varcon.zisoi((j - 1)) < maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_cpools_1m[c - 1, l - 1] = (this.decomp_cpools_1m[c - 1, l - 1] + (this.decomp_cpools_vr[c - 1, j - 1, l - 1] * ((maxdepth - _elm_varcon.zisoi((j - 1))))))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totlitc_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totlitc_1m[c - 1] = (this.totlitc_1m[c - 1] + this.decomp_cpools_1m[c - 1, l - 1])
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totsomc_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totsomc_1m[c - 1] = (this.totsomc_1m[c - 1] + this.decomp_cpools_1m[c - 1, l - 1])
    # B006 <- L3180-L3183
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totlitc[c - 1] = 0.0
    # B007 <- L3184-L3193
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totlitc[c - 1] = (this.totlitc[c - 1] + this.decomp_cpools[c - 1, l - 1])
    # B008 <- L3196-L3199
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totsomc[c - 1] = 0.0
    # B009 <- L3200-L3209
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totsomc[c - 1] = (this.totsomc[c - 1] + this.decomp_cpools[c - 1, l - 1])
    # B010 <- L3212-L3215
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.cwdc[c - 1] = 0.0
    # B011 <- L3216-L3225
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.cwdc[c - 1] = (this.cwdc[c - 1] + this.decomp_cpools[c - 1, l - 1])
    # B012 <- L3228-L3231
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.ctrunc[c - 1] = 0.0
    # B013 <- L3232-L3239
    for j in range(1, nlev + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.ctrunc[c - 1] = (this.ctrunc[c - 1] + (this.ctrunc_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B014 <- L3241-L3281
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totprodc[c - 1] = ((this.prod10c[c - 1] + this.prod100c[c - 1]) + this.prod1c[c - 1])
        this.totecosysc[c - 1] = ((((this.cwdc[c - 1] + this.totlitc[c - 1]) + this.totsomc[c - 1]) + this.totprodc[c - 1]) + this.totvegc[c - 1])
        this.totcolc[c - 1] = (((((this.totpftc[c - 1] + this.cwdc[c - 1]) + this.totlitc[c - 1]) + this.totsomc[c - 1]) + this.totprodc[c - 1]) + this.ctrunc[c - 1])
        if _elm_varctl.use_crop:
            this.totcolc[c - 1] = (this.totcolc[c - 1] + this.cropseedc_deficit[c - 1])
        this.totabgc[c - 1] = (((this.totprodc[c - 1] + this.seedc[c - 1]) + this.ctrunc[c - 1]) + this.totpftc[c - 1])
    return

def col_cs_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L3286-L3313 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L3302-L3302
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L3304-L3310
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totpftc[c - 1] = 0.0
        this.totvegc[c - 1] = 0.0
        this.totvegc_abg[c - 1] = 0.0
        this.cropseedc_deficit[c - 1] = 0.0
    # B003 <- L3312-L3312
    return 

def col_cs_clean(this):
    """L3316-L3322 subroutine (machine-translated)."""
    return

def col_ns_init(this, begc, endc, col_cs):
    """L3327-L3826 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    l = 0
    j = 0
    k = 0
    fc = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    fieldname = ''
    longname = ''
    vr_suffix = ''
    data1dptr = None
    data2dptr = None
    # B001 <- L3349-L3349
    this.decomp_npools_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B002 <- L3349-L3349
    this.decomp_npools_vr[:, :, :] = SPVAL
    # B003 <- L3350-L3350
    this.ntrunc_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B004 <- L3350-L3350
    this.ntrunc_vr[:, :] = SPVAL
    # B005 <- L3351-L3351
    this.sminn_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B006 <- L3351-L3351
    this.sminn_vr[:, :] = SPVAL
    # B007 <- L3352-L3352
    this.smin_no3_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B008 <- L3352-L3352
    this.smin_no3_vr[:, :] = SPVAL
    # B009 <- L3353-L3353
    this.smin_nh4_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B010 <- L3353-L3353
    this.smin_nh4_vr[:, :] = SPVAL
    # B011 <- L3354-L3354
    this.smin_nh4sorb_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B012 <- L3354-L3354
    this.smin_nh4sorb_vr[:, :] = SPVAL
    # B013 <- L3355-L3355
    this.decomp_npools = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B014 <- L3355-L3355
    this.decomp_npools[:, :] = SPVAL
    # B015 <- L3356-L3356
    this.decomp_npools_1m = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B016 <- L3356-L3356
    this.decomp_npools_1m[:, :] = SPVAL
    # B017 <- L3357-L3357
    this.smin_no3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L3357-L3357
    this.smin_no3[:] = SPVAL
    # B019 <- L3358-L3358
    this.smin_nh4 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L3358-L3358
    this.smin_nh4[:] = SPVAL
    # B021 <- L3359-L3359
    this.smin_nh4sorb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L3359-L3359
    this.smin_nh4sorb[:] = SPVAL
    # B023 <- L3360-L3360
    this.sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L3360-L3360
    this.sminn[:] = SPVAL
    # B025 <- L3361-L3361
    this.ntrunc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L3361-L3361
    this.ntrunc[:] = SPVAL
    # B027 <- L3362-L3362
    this.cwdn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L3362-L3362
    this.cwdn[:] = SPVAL
    # B029 <- L3363-L3363
    this.totlitn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L3363-L3363
    this.totlitn[:] = SPVAL
    # B031 <- L3364-L3364
    this.totsomn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L3364-L3364
    this.totsomn[:] = SPVAL
    # B033 <- L3365-L3365
    this.som1n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L3365-L3365
    this.som1n[:] = SPVAL
    # B035 <- L3366-L3366
    this.som2n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L3366-L3366
    this.som2n[:] = SPVAL
    # B037 <- L3367-L3367
    this.som3n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L3367-L3367
    this.som3n[:] = SPVAL
    # B039 <- L3368-L3368
    this.totlitn_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L3368-L3368
    this.totlitn_1m[:] = SPVAL
    # B041 <- L3369-L3369
    this.totsomn_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L3369-L3369
    this.totsomn_1m[:] = SPVAL
    # B043 <- L3370-L3370
    this.totecosysn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L3370-L3370
    this.totecosysn[:] = SPVAL
    # B045 <- L3371-L3371
    this.totcoln = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L3371-L3371
    this.totcoln[:] = SPVAL
    # B047 <- L3372-L3372
    this.totabgn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L3372-L3372
    this.totabgn[:] = SPVAL
    # B049 <- L3373-L3373
    this.totblgn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L3373-L3373
    this.totblgn[:] = SPVAL
    # B051 <- L3374-L3374
    this.totvegn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L3374-L3374
    this.totvegn[:] = SPVAL
    # B053 <- L3375-L3375
    this.totpftn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L3375-L3375
    this.totpftn[:] = SPVAL
    # B055 <- L3376-L3376
    this.plant_n_buffer = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L3376-L3376
    this.plant_n_buffer[:] = SPVAL
    # B057 <- L3377-L3377
    this.plant_nbuffer = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L3377-L3377
    this.plant_nbuffer[:] = SPVAL
    # B059 <- L3378-L3378
    this.seedn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L3378-L3378
    this.seedn[:] = SPVAL
    # B061 <- L3379-L3379
    this.cropseedn_deficit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L3379-L3379
    this.cropseedn_deficit[:] = SPVAL
    # B063 <- L3380-L3380
    this.prod1n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L3380-L3380
    this.prod1n[:] = SPVAL
    # B065 <- L3381-L3381
    this.prod10n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L3381-L3381
    this.prod10n[:] = SPVAL
    # B067 <- L3382-L3382
    this.prod100n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L3382-L3382
    this.prod100n[:] = SPVAL
    # B069 <- L3383-L3383
    this.totprodn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L3383-L3383
    this.totprodn[:] = SPVAL
    # B071 <- L3384-L3384
    this.dyn_nbal_adjustments = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L3384-L3384
    this.dyn_nbal_adjustments[:] = SPVAL
    # B073 <- L3385-L3385
    this.tan_g1 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B074 <- L3385-L3385
    this.tan_g1[:] = SPVAL
    # B075 <- L3386-L3386
    this.tan_g2 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B076 <- L3386-L3386
    this.tan_g2[:] = SPVAL
    # B077 <- L3387-L3387
    this.tan_g3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B078 <- L3387-L3387
    this.tan_g3[:] = SPVAL
    # B079 <- L3388-L3388
    this.tan_s0 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B080 <- L3388-L3388
    this.tan_s0[:] = SPVAL
    # B081 <- L3389-L3389
    this.tan_s1 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B082 <- L3389-L3389
    this.tan_s1[:] = SPVAL
    # B083 <- L3390-L3390
    this.tan_s2 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L3390-L3390
    this.tan_s2[:] = SPVAL
    # B085 <- L3391-L3391
    this.tan_s3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L3391-L3391
    this.tan_s3[:] = SPVAL
    # B087 <- L3392-L3392
    this.tan_f1 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L3392-L3392
    this.tan_f1[:] = SPVAL
    # B089 <- L3393-L3393
    this.tan_f2 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L3393-L3393
    this.tan_f2[:] = SPVAL
    # B091 <- L3394-L3394
    this.tan_f3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L3394-L3394
    this.tan_f3[:] = SPVAL
    # B093 <- L3395-L3395
    this.tan_f4 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L3395-L3395
    this.tan_f4[:] = SPVAL
    # B095 <- L3396-L3396
    this.fert_u1 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B096 <- L3396-L3396
    this.fert_u1[:] = SPVAL
    # B097 <- L3397-L3397
    this.fert_u2 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L3397-L3397
    this.fert_u2[:] = SPVAL
    # B099 <- L3398-L3398
    this.manure_u_grz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L3398-L3398
    this.manure_u_grz[:] = SPVAL
    # B101 <- L3399-L3399
    this.manure_a_grz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L3399-L3399
    this.manure_a_grz[:] = SPVAL
    # B103 <- L3400-L3400
    this.manure_r_grz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L3400-L3400
    this.manure_r_grz[:] = SPVAL
    # B105 <- L3401-L3401
    this.manure_u_app = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L3401-L3401
    this.manure_u_app[:] = SPVAL
    # B107 <- L3402-L3402
    this.manure_a_app = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L3402-L3402
    this.manure_a_app[:] = SPVAL
    # B109 <- L3403-L3403
    this.manure_r_app = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L3403-L3403
    this.manure_r_app[:] = SPVAL
    # B111 <- L3404-L3404
    this.manure_n_stored = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L3404-L3404
    this.manure_n_stored[:] = SPVAL
    # B113 <- L3405-L3405
    this.manure_tan_stored = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L3405-L3405
    this.manure_tan_stored[:] = SPVAL
    # B115 <- L3406-L3406
    this.fan_grz_fract = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L3406-L3406
    this.fan_grz_fract[:] = SPVAL
    # B117 <- L3407-L3407
    this.fan_totn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L3407-L3407
    this.fan_totn[:] = SPVAL
    # B119 <- L3408-L3408
    this.totpftn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B120 <- L3408-L3408
    this.totpftn_beg[:] = SPVAL
    # B121 <- L3409-L3409
    this.totpftn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B122 <- L3409-L3409
    this.totpftn_end[:] = SPVAL
    # B123 <- L3410-L3410
    this.cwdn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L3410-L3410
    this.cwdn_beg[:] = SPVAL
    # B125 <- L3411-L3411
    this.cwdn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L3411-L3411
    this.cwdn_end[:] = SPVAL
    # B127 <- L3412-L3412
    this.totlitn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B128 <- L3412-L3412
    this.totlitn_beg[:] = SPVAL
    # B129 <- L3413-L3413
    this.totlitn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B130 <- L3413-L3413
    this.totlitn_end[:] = SPVAL
    # B131 <- L3414-L3414
    this.totsomn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B132 <- L3414-L3414
    this.totsomn_beg[:] = SPVAL
    # B133 <- L3415-L3415
    this.totsomn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B134 <- L3415-L3415
    this.totsomn_end[:] = SPVAL
    # B135 <- L3416-L3416
    this.sminn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B136 <- L3416-L3416
    this.sminn_beg[:] = SPVAL
    # B137 <- L3417-L3417
    this.sminn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B138 <- L3417-L3417
    this.sminn_end[:] = SPVAL
    # B139 <- L3418-L3418
    this.smin_no3_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B140 <- L3418-L3418
    this.smin_no3_beg[:] = SPVAL
    # B141 <- L3419-L3419
    this.smin_no3_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B142 <- L3419-L3419
    this.smin_no3_end[:] = SPVAL
    # B143 <- L3420-L3420
    this.smin_nh4_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B144 <- L3420-L3420
    this.smin_nh4_beg[:] = SPVAL
    # B145 <- L3421-L3421
    this.smin_nh4_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B146 <- L3421-L3421
    this.smin_nh4_end[:] = SPVAL
    # B147 <- L3422-L3422
    this.totprodn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B148 <- L3422-L3422
    this.totprodn_beg[:] = SPVAL
    # B149 <- L3423-L3423
    this.totprodn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B150 <- L3423-L3423
    this.totprodn_end[:] = SPVAL
    # B151 <- L3424-L3424
    this.seedn_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B152 <- L3424-L3424
    this.seedn_beg[:] = SPVAL
    # B153 <- L3425-L3425
    this.seedn_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B154 <- L3425-L3425
    this.seedn_end[:] = SPVAL
    # B155 <- L3426-L3426
    this.ntrunc_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B156 <- L3426-L3426
    this.ntrunc_beg[:] = SPVAL
    # B157 <- L3427-L3427
    this.ntrunc_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B158 <- L3427-L3427
    this.ntrunc_end[:] = SPVAL
    # B159 <- L3428-L3428
    this.begnb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B160 <- L3428-L3428
    this.begnb[:] = SPVAL
    # B161 <- L3429-L3429
    this.endnb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B162 <- L3429-L3429
    this.endnb[:] = SPVAL
    # B163 <- L3430-L3430
    this.errnb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B164 <- L3430-L3430
    this.errnb[:] = SPVAL
    # B165 <- L3435-L3438
    if (_elm_varpar.nlevdecomp_full > 1):
        this.decomp_npools_vr[begc - 1:endc, :, :] = SPVAL
        this.decomp_npools_1m[begc - 1:endc, :] = SPVAL
    # B166 <- L3439-L3439
    this.decomp_npools[begc - 1:endc, :] = SPVAL
    # B167 <- L3440-L3468
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1] and _elm_varctl.use_fates):
            continue
        if (_elm_varpar.nlevdecomp_full > 1):
            data2dptr = this.decomp_npools_vr[:, :, l - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'N_vr')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' N (vertically resolved)')
            pass  # hist_addfld2d (infra stub)
        data1dptr = this.decomp_npools[:, l - 1]  # ptr alias (view)
        fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'N')
        longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' N')
        pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            data1dptr = this.decomp_npools_1m[:, l - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'N_1m')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' N to 1 meter')
            pass  # hist_addfld1d (infra stub)
    # B168 <- L3470-L3486
    if (_elm_varpar.nlevdecomp_full > 1):
        this.sminn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totlitn_1m[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totsomn_1m[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B169 <- L3488-L3488
    this.ntrunc[begc - 1:endc] = SPVAL
    # B170 <- L3489-L3491
    pass  # hist_addfld1d (infra stub)
    # B171 <- L3494-L3498
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B172 <- L3500-L3500
    this.smin_no3_vr[begc - 1:endc, :] = SPVAL
    # B173 <- L3501-L3503
    pass  # hist_addfld_decomp (infra stub)
    # B174 <- L3505-L3505
    this.smin_nh4_vr[begc - 1:endc, :] = SPVAL
    # B175 <- L3506-L3508
    pass  # hist_addfld_decomp (infra stub)
    # B176 <- L3511-L3516
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        this.smin_nh4sorb_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B177 <- L3518-L3536
    if (_elm_varpar.nlevdecomp_full > 1):
        this.smin_no3[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.smin_nh4[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
            this.smin_nh4sorb[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
    # B178 <- L3538-L3538
    this.sminn_vr[begc - 1:endc, :] = SPVAL
    # B179 <- L3539-L3541
    pass  # hist_addfld_decomp (infra stub)
    # B180 <- L3545-L3545
    this.totlitn[begc - 1:endc] = SPVAL
    # B181 <- L3546-L3548
    pass  # hist_addfld1d (infra stub)
    # B182 <- L3550-L3550
    this.totsomn[begc - 1:endc] = SPVAL
    # B183 <- L3551-L3553
    pass  # hist_addfld1d (infra stub)
    # B184 <- L3555-L3555
    this.totecosysn[begc - 1:endc] = SPVAL
    # B185 <- L3556-L3558
    pass  # hist_addfld1d (infra stub)
    # B186 <- L3560-L3560
    this.totcoln[begc - 1:endc] = SPVAL
    # B187 <- L3561-L3563
    pass  # hist_addfld1d (infra stub)
    # B188 <- L3565-L3565
    this.seedn[begc - 1:endc] = SPVAL
    # B189 <- L3566-L3568
    pass  # hist_addfld1d (infra stub)
    # B190 <- L3570-L3570
    this.prod10n[begc - 1:endc] = SPVAL
    # B191 <- L3571-L3573
    pass  # hist_addfld1d (infra stub)
    # B192 <- L3575-L3575
    this.prod100n[begc - 1:endc] = SPVAL
    # B193 <- L3576-L3578
    pass  # hist_addfld1d (infra stub)
    # B194 <- L3580-L3580
    this.prod1n[begc - 1:endc] = SPVAL
    # B195 <- L3581-L3583
    pass  # hist_addfld1d (infra stub)
    # B196 <- L3585-L3585
    this.totprodn[begc - 1:endc] = SPVAL
    # B197 <- L3586-L3588
    pass  # hist_addfld1d (infra stub)
    # B198 <- L3590-L3701
    if _elm_varctl.use_fan:
        this.tan_g1[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_g2[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_g3[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_f1[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_f2[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_f3[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_f4[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_u1[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_u2[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_s0[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_s1[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_s2[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.tan_s3[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_u_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_a_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_r_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_u_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_a_app[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_r_app[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_stored[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_tan_stored[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fan_grz_fract[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B199 <- L3703-L3703
    this.fan_totn[begc - 1:endc] = SPVAL
    # B200 <- L3704-L3706
    pass  # hist_addfld1d (infra stub)
    # B201 <- L3712-L3799
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.ntrunc[c - 1] = 0.0
            this.sminn[c - 1] = 0.0
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for k in range(1, _elm_varpar.ndecomp_pools + 1):
                    this.decomp_npools_vr[c - 1, j - 1, k - 1] = (col_cs.decomp_cpools_vr[c - 1, j - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cn_ratio[k - 1])
                this.sminn_vr[c - 1, j - 1] = 0.0
                this.ntrunc_vr[c - 1, j - 1] = 0.0
            if (_elm_varpar.nlevdecomp > 1):
                for j in range((_elm_varpar.nlevdecomp + 1), _elm_varpar.nlevdecomp_full + 1):
                    for k in range(1, _elm_varpar.ndecomp_pools + 1):
                        this.decomp_npools_vr[c - 1, j - 1, k - 1] = 0.0
                    this.sminn_vr[c - 1, j - 1] = 0.0
                    this.ntrunc_vr[c - 1, j - 1] = 0.0
            for k in range(1, _elm_varpar.ndecomp_pools + 1):
                this.decomp_npools[c - 1, k - 1] = (col_cs.decomp_cpools[c - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cn_ratio[k - 1])
                this.decomp_npools_1m[c - 1, k - 1] = (col_cs.decomp_cpools_1m[c - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cn_ratio[k - 1])
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                this.smin_nh4_vr[c - 1, j - 1] = 0.0
                this.smin_no3_vr[c - 1, j - 1] = 0.0
                if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
                    this.smin_nh4sorb_vr[c - 1, j - 1] = 0.0
            this.smin_nh4[c - 1] = 0.0
            this.smin_no3[c - 1] = 0.0
            if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
                this.smin_nh4sorb[c - 1] = 0.0
            this.totlitn[c - 1] = 0.0
            this.totsomn[c - 1] = 0.0
            this.totlitn_1m[c - 1] = 0.0
            this.totsomn_1m[c - 1] = 0.0
            this.totecosysn[c - 1] = 0.0
            this.totcoln[c - 1] = 0.0
            this.cwdn[c - 1] = 0.0
            this.seedn[c - 1] = 0.0
            this.prod1n[c - 1] = 0.0
            this.prod10n[c - 1] = 0.0
            this.prod100n[c - 1] = 0.0
            this.totprodn[c - 1] = 0.0
            this.cropseedn_deficit[c - 1] = 0.0
            this.fan_totn[c - 1] = 0.0
        if _elm_varctl.use_fan:
            this.tan_g1[c - 1] = 0.0
            this.tan_g2[c - 1] = 0.0
            this.tan_g3[c - 1] = 0.0
            this.tan_s0[c - 1] = 0.0
            this.tan_s1[c - 1] = 0.0
            this.tan_s2[c - 1] = 0.0
            this.tan_s3[c - 1] = 0.0
            this.tan_f1[c - 1] = 0.0
            this.tan_f2[c - 1] = 0.0
            this.tan_f3[c - 1] = 0.0
            this.tan_f4[c - 1] = 0.0
            this.fert_u2[c - 1] = 0.0
            this.fert_u1[c - 1] = 0.0
            this.manure_u_grz[c - 1] = 0.0
            this.manure_a_grz[c - 1] = 0.0
            this.manure_r_grz[c - 1] = 0.0
            this.manure_u_app[c - 1] = 0.0
            this.manure_a_app[c - 1] = 0.0
            this.manure_r_app[c - 1] = 0.0
            this.manure_tan_stored[c - 1] = 0.0
            this.fan_grz_fract[c - 1] = 0.0
            this.manure_n_stored[c - 1] = 0.0
        this.fan_totn[c - 1] = 0.0
    # B202 <- L3804-L3804
    num_special_col = 0
    # B203 <- L3805-L3811
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
    # B204 <- L3813-L3822
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.seedn[c - 1] = 0.0
        this.prod1n[c - 1] = 0.0
        this.prod10n[c - 1] = 0.0
        this.prod100n[c - 1] = 0.0
        this.totprodn[c - 1] = 0.0
        this.cropseedn_deficit[c - 1] = 0.0
    # B205 <- L3824-L3824 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B205
    return

def col_ns_restart(this, bounds, ncid, flag, cnstate_vars):
    """L3829-L4199 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    i = 0
    j = 0
    k = 0
    l = 0
    c = 0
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
    # B001 <- L3860-L3872
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.sminn_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.sminn_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B002 <- L3873-L3876
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B003 <- L3879-L3898
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'n')
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.decomp_npools_vr[:, :, k - 1]  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.decomp_npools_vr[:, 0, k - 1]  # ptr alias (view)
            pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B004 <- L3900-L3912
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.ntrunc_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.ntrunc_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B005 <- L3915-L3927
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.smin_no3_vr[:, :]  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.smin_no3_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B006 <- L3928-L3930
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B007 <- L3933-L3945
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.smin_nh4_vr[:, :]  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.smin_nh4_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B008 <- L3946-L3948
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B009 <- L3951-L3968
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.smin_nh4sorb_vr[:, :]  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.smin_nh4sorb_vr[:, 0]  # ptr alias (view)
            pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B010 <- L3973-L3973
    this.sminn[bounds.begc - 1:bounds.endc] = 0.0
    # B011 <- L3974-L3980
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for c in range(bounds.begc, bounds.endc + 1):
            this.sminn[c - 1] = (this.sminn[c - 1] + (this.sminn_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B012 <- L3982-L3984
    pass  # restartvar (infra stub)
    # B013 <- L3986-L3988
    pass  # restartvar (infra stub)
    # B014 <- L3990-L3992
    pass  # restartvar (infra stub)
    # B015 <- L3994-L3996
    pass  # restartvar (infra stub)
    # B016 <- L3998-L4000
    pass  # restartvar (infra stub)
    # B017 <- L4002-L4091
    if _elm_varctl.use_fan:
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
    # B018 <- L4092-L4094
    pass  # restartvar (infra stub)
    # B019 <- L4100-L4104
    if _elm_varctl.use_century_decomp:
        decomp_cascade_state = 1
    else:
        decomp_cascade_state = 0
    # B020 <- L4107-L4107
    decomp_cascade_state = (decomp_cascade_state + I_10)
    # B021 <- L4109-L4109
    if (_fstr_eq(flag, 'write')):
        itemp = decomp_cascade_state
    # B022 <- L4110-L4114
    pass  # restartvar (infra stub)
    # B023 <- L4115-L4141
    if (_fstr_eq(flag, 'read')):
        if (not readvar):
            restart_file_decomp_cascade_state = decomp_cascade_state
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
        else:
            restart_file_decomp_cascade_state = itemp
            if (decomp_cascade_state != restart_file_decomp_cascade_state):
                if _spmdmod.masterproc:
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    if (not _elm_varctl.override_bgc_restart_mismatch_dump):
                        raise RuntimeError('endrun')  # endrun (infra stub)
    # B024 <- L4148-L4165
    if (_fstr_eq(flag, 'read')):
        pass  # restartvar (infra stub)
        if readvar:
            restart_file_spinup_state = idata
        else:
            restart_file_spinup_state = _elm_varctl.spinup_state
            if _spmdmod.masterproc:
                pass  # write(iulog,...) log — no dataflow
                pass  # write(iulog,...) log — no dataflow
    # B025 <- L4167-L4197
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
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for c in range(bounds.begc, bounds.endc + 1):
                for j in range(1, _elm_varpar.nlevdecomp + 1):
                    if exit_spinup:
                        m = _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1]
                        if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                            m = (m / cnstate_vars.scalaravg_col[c - 1, j - 1])
                    elif enter_spinup:
                        m = (1.0 / _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1])
                        if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                            m = (m * cnstate_vars.scalaravg_col[c - 1, j - 1])
                    this.decomp_npools_vr[c - 1, j - 1, k - 1] = (this.decomp_npools_vr[c - 1, j - 1, k - 1] * m)
    return ncid

def col_ns_setvalues(this, num_column, filter_column, value_column):
    """L4202-L4295 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    # B001 <- L4218-L4261
    for fi in range(1, num_column + 1):
        i = filter_column[fi - 1]
        this.sminn[i - 1] = value_column
        this.ntrunc[i - 1] = value_column
        this.cwdn[i - 1] = value_column
        this.smin_no3[i - 1] = value_column
        this.smin_nh4[i - 1] = value_column
        if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
            this.smin_nh4sorb[i - 1] = value_column
        this.totlitn[i - 1] = value_column
        this.totsomn[i - 1] = value_column
        this.totecosysn[i - 1] = value_column
        this.totcoln[i - 1] = value_column
        this.totsomn_1m[i - 1] = value_column
        this.totlitn_1m[i - 1] = value_column
        if _elm_varctl.use_fan:
            this.tan_g1[i - 1] = value_column
            this.tan_g2[i - 1] = value_column
            this.tan_g3[i - 1] = value_column
            this.tan_s0[i - 1] = value_column
            this.tan_s1[i - 1] = value_column
            this.tan_s2[i - 1] = value_column
            this.tan_s3[i - 1] = value_column
            this.tan_f1[i - 1] = value_column
            this.tan_f2[i - 1] = value_column
            this.tan_f3[i - 1] = value_column
            this.tan_f4[i - 1] = value_column
            this.fert_u1[i - 1] = value_column
            this.fert_u2[i - 1] = value_column
            this.manure_u_grz[i - 1] = value_column
            this.manure_a_grz[i - 1] = value_column
            this.manure_r_grz[i - 1] = value_column
            this.manure_u_app[i - 1] = value_column
            this.manure_a_app[i - 1] = value_column
            this.manure_r_app[i - 1] = value_column
            this.manure_tan_stored[i - 1] = value_column
            this.manure_n_stored[i - 1] = value_column
            this.fan_grz_fract[i - 1] = value_column
        this.fan_totn[i - 1] = value_column
    # B002 <- L4263-L4274
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.sminn_vr[i - 1, j - 1] = value_column
            this.ntrunc_vr[i - 1, j - 1] = value_column
            this.smin_no3_vr[i - 1, j - 1] = value_column
            this.smin_nh4_vr[i - 1, j - 1] = value_column
            if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
                this.smin_nh4sorb_vr[i - 1, j - 1] = value_column
    # B003 <- L4277-L4283
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_npools[i - 1, k - 1] = value_column
            this.decomp_npools_1m[i - 1, k - 1] = value_column
    # B004 <- L4286-L4293
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.decomp_npools_vr[i - 1, j - 1, k - 1] = value_column
    return

def col_ns_summary(this, bounds, num_soilc, filter_soilc):
    """L4298-L4552 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    p = 0
    j = 0
    k = 0
    l = 0
    fp = 0
    fc = 0
    maxdepth = 0.0
    nlev = 0
    # B001 <- L4314-L4314
    nlev = _elm_varpar.nlevdecomp
    # B002 <- L4315-L4315
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        nlev = _elm_varpar.nlevdecomp_full
    # B003 <- L4317-L4324
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.smin_no3[c - 1] = 0.0
        this.smin_nh4[c - 1] = 0.0
        if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
            this.smin_nh4sorb[c - 1] = 0.0
    # B004 <- L4325-L4341
    for j in range(1, nlev + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.smin_no3[c - 1] = (this.smin_no3[c - 1] + (this.smin_no3_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.smin_nh4[c - 1] = (this.smin_nh4[c - 1] + (this.smin_nh4_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
                this.smin_nh4sorb[c - 1] = (this.smin_nh4sorb[c - 1] + (this.smin_nh4sorb_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B005 <- L4344-L4357
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.decomp_npools[c - 1, l - 1] = 0.0
        for j in range(1, nlev + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_npools[c - 1, l - 1] = (this.decomp_npools[c - 1, l - 1] + (this.decomp_npools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B006 <- L4360-L4423
    if (_elm_varpar.nlevdecomp > 1):
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_npools_1m[c - 1, l - 1] = 0.0
        maxdepth = 1.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                if (_elm_varcon.zisoi(j) <= maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_npools_1m[c - 1, l - 1] = (this.decomp_npools_1m[c - 1, l - 1] + (this.decomp_npools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                elif (_elm_varcon.zisoi((j - 1)) < maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_npools_1m[c - 1, l - 1] = (this.decomp_npools_1m[c - 1, l - 1] + (this.decomp_npools_vr[c - 1, j - 1, l - 1] * ((maxdepth - _elm_varcon.zisoi((j - 1))))))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totlitn_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totlitn_1m[c - 1] = (this.totlitn_1m[c - 1] + this.decomp_npools_1m[c - 1, l - 1])
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totsomn_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totsomn_1m[c - 1] = (this.totsomn_1m[c - 1] + this.decomp_npools_1m[c - 1, l - 1])
    # B007 <- L4426-L4429
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totlitn[c - 1] = 0.0
    # B008 <- L4430-L4439
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totlitn[c - 1] = (this.totlitn[c - 1] + this.decomp_npools[c - 1, l - 1])
    # B009 <- L4442-L4445
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totsomn[c - 1] = 0.0
    # B010 <- L4446-L4455
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totsomn[c - 1] = (this.totsomn[c - 1] + this.decomp_npools[c - 1, l - 1])
    # B011 <- L4458-L4461
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.cwdn[c - 1] = 0.0
    # B012 <- L4462-L4471
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.cwdn[c - 1] = (this.cwdn[c - 1] + this.decomp_npools[c - 1, l - 1])
    # B013 <- L4474-L4477
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.sminn[c - 1] = 0.0
    # B014 <- L4478-L4485
    for j in range(1, nlev + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.sminn[c - 1] = (this.sminn[c - 1] + (this.sminn_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B015 <- L4488-L4491
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.ntrunc[c - 1] = 0.0
    # B016 <- L4492-L4499
    for j in range(1, nlev + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.ntrunc[c - 1] = (this.ntrunc[c - 1] + (this.ntrunc_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B017 <- L4501-L4550
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totprodn[c - 1] = ((this.prod1n[c - 1] + this.prod10n[c - 1]) + this.prod100n[c - 1])
        this.totecosysn[c - 1] = (((((this.cwdn[c - 1] + this.totlitn[c - 1]) + this.totsomn[c - 1]) + this.sminn[c - 1]) + this.totprodn[c - 1]) + this.totvegn[c - 1])
        this.totcoln[c - 1] = ((((((((this.totpftn[c - 1] + this.cwdn[c - 1]) + this.totlitn[c - 1]) + this.totsomn[c - 1]) + this.sminn[c - 1]) + this.totprodn[c - 1]) + this.ntrunc[c - 1]) + this.plant_n_buffer[c - 1]) + this.fan_totn[c - 1])
        if _elm_varctl.use_crop:
            this.totcoln[c - 1] = (this.totcoln[c - 1] + this.cropseedn_deficit[c - 1])
        this.totabgn[c - 1] = ((((this.totpftn[c - 1] + this.totprodn[c - 1]) + this.seedn[c - 1]) + this.ntrunc[c - 1]) + this.plant_n_buffer[c - 1])
        this.totblgn[c - 1] = (((this.cwdn[c - 1] + this.totlitn[c - 1]) + this.totsomn[c - 1]) + this.sminn[c - 1])
    return

def col_ns_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L4556-L4583 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L4572-L4572
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L4574-L4580
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.plant_n_buffer[c - 1] = 0.0
        this.totvegn[c - 1] = 0.0
        this.totpftn[c - 1] = 0.0
        this.cropseedn_deficit[c - 1] = 0.0
    # B003 <- L4582-L4582
    return 

def col_ns_clean(this):
    """L4586-L4592 subroutine (machine-translated)."""
    return

def col_ps_init(this, begc, endc, col_cs):
    """L4597-L4941 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    l = 0
    c = 0
    j = 0
    k = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    vr_suffix = ''
    fieldname = ''
    longname = ''
    data1dptr = None
    data2dptr = None
    # B001 <- L4618-L4618
    this.ptrunc_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B002 <- L4618-L4618
    this.ptrunc_vr[:, :] = SPVAL
    # B003 <- L4619-L4619
    this.solutionp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B004 <- L4619-L4619
    this.solutionp_vr[:, :] = SPVAL
    # B005 <- L4620-L4620
    this.labilep_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B006 <- L4620-L4620
    this.labilep_vr[:, :] = SPVAL
    # B007 <- L4621-L4621
    this.secondp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B008 <- L4621-L4621
    this.secondp_vr[:, :] = SPVAL
    # B009 <- L4622-L4622
    this.occlp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B010 <- L4622-L4622
    this.occlp_vr[:, :] = SPVAL
    # B011 <- L4623-L4623
    this.primp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B012 <- L4623-L4623
    this.primp_vr[:, :] = SPVAL
    # B013 <- L4624-L4624
    this.sminp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B014 <- L4624-L4624
    this.sminp_vr[:, :] = SPVAL
    # B015 <- L4625-L4625
    this.solutionp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L4625-L4625
    this.solutionp[:] = SPVAL
    # B017 <- L4626-L4626
    this.labilep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L4626-L4626
    this.labilep[:] = SPVAL
    # B019 <- L4627-L4627
    this.secondp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L4627-L4627
    this.secondp[:] = SPVAL
    # B021 <- L4628-L4628
    this.occlp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L4628-L4628
    this.occlp[:] = SPVAL
    # B023 <- L4629-L4629
    this.primp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L4629-L4629
    this.primp[:] = SPVAL
    # B025 <- L4630-L4630
    this.cwdp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L4630-L4630
    this.cwdp[:] = SPVAL
    # B027 <- L4631-L4631
    this.sminp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L4631-L4631
    this.sminp[:] = SPVAL
    # B029 <- L4632-L4632
    this.ptrunc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L4632-L4632
    this.ptrunc[:] = SPVAL
    # B031 <- L4633-L4633
    this.seedp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L4633-L4633
    this.seedp[:] = SPVAL
    # B033 <- L4634-L4634
    this.prod1p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L4634-L4634
    this.prod1p[:] = SPVAL
    # B035 <- L4635-L4635
    this.prod10p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L4635-L4635
    this.prod10p[:] = SPVAL
    # B037 <- L4636-L4636
    this.prod100p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L4636-L4636
    this.prod100p[:] = SPVAL
    # B039 <- L4637-L4637
    this.totprodp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L4637-L4637
    this.totprodp[:] = SPVAL
    # B041 <- L4638-L4638
    this.dyn_pbal_adjustments = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L4638-L4638
    this.dyn_pbal_adjustments[:] = SPVAL
    # B043 <- L4639-L4639
    this.totlitp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L4639-L4639
    this.totlitp[:] = SPVAL
    # B045 <- L4640-L4640
    this.totsomp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L4640-L4640
    this.totsomp[:] = SPVAL
    # B047 <- L4641-L4641
    this.totlitp_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L4641-L4641
    this.totlitp_1m[:] = SPVAL
    # B049 <- L4642-L4642
    this.totsomp_1m = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L4642-L4642
    this.totsomp_1m[:] = SPVAL
    # B051 <- L4643-L4643
    this.totecosysp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L4643-L4643
    this.totecosysp[:] = SPVAL
    # B053 <- L4644-L4644
    this.totcolp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L4644-L4644
    this.totcolp[:] = SPVAL
    # B055 <- L4645-L4645
    this.decomp_ppools = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B056 <- L4645-L4645
    this.decomp_ppools[:, :] = SPVAL
    # B057 <- L4646-L4646
    this.decomp_ppools_1m = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B058 <- L4646-L4646
    this.decomp_ppools_1m[:, :] = SPVAL
    # B059 <- L4647-L4647
    this.totpftp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L4647-L4647
    this.totpftp[:] = SPVAL
    # B061 <- L4648-L4648
    this.totvegp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L4648-L4648
    this.totvegp[:] = SPVAL
    # B063 <- L4649-L4649
    this.decomp_ppools_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B064 <- L4649-L4649
    this.decomp_ppools_vr[:, :, :] = SPVAL
    # B065 <- L4650-L4650
    this.begpb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L4650-L4650
    this.begpb[:] = SPVAL
    # B067 <- L4651-L4651
    this.endpb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L4651-L4651
    this.endpb[:] = SPVAL
    # B069 <- L4652-L4652
    this.errpb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L4652-L4652
    this.errpb[:] = SPVAL
    # B071 <- L4653-L4653
    this.solutionp_vr_cur = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B072 <- L4653-L4653
    this.solutionp_vr_cur[:, :] = SPVAL
    # B073 <- L4654-L4654
    this.solutionp_vr_prev = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B074 <- L4654-L4654
    this.solutionp_vr_prev[:, :] = SPVAL
    # B075 <- L4655-L4655
    this.labilep_vr_cur = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B076 <- L4655-L4655
    this.labilep_vr_cur[:, :] = SPVAL
    # B077 <- L4656-L4656
    this.labilep_vr_prev = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B078 <- L4656-L4656
    this.labilep_vr_prev[:, :] = SPVAL
    # B079 <- L4657-L4657
    this.secondp_vr_cur = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B080 <- L4657-L4657
    this.secondp_vr_cur[:, :] = SPVAL
    # B081 <- L4658-L4658
    this.secondp_vr_prev = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B082 <- L4658-L4658
    this.secondp_vr_prev[:, :] = SPVAL
    # B083 <- L4659-L4659
    this.occlp_vr_cur = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B084 <- L4659-L4659
    this.occlp_vr_cur[:, :] = SPVAL
    # B085 <- L4660-L4660
    this.occlp_vr_prev = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B086 <- L4660-L4660
    this.occlp_vr_prev[:, :] = SPVAL
    # B087 <- L4661-L4661
    this.primp_vr_cur = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B088 <- L4661-L4661
    this.primp_vr_cur[:, :] = SPVAL
    # B089 <- L4662-L4662
    this.primp_vr_prev = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B090 <- L4662-L4662
    this.primp_vr_prev[:, :] = SPVAL
    # B091 <- L4663-L4663
    this.totpftp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L4663-L4663
    this.totpftp_beg[:] = SPVAL
    # B093 <- L4664-L4664
    this.solutionp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L4664-L4664
    this.solutionp_beg[:] = SPVAL
    # B095 <- L4665-L4665
    this.labilep_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B096 <- L4665-L4665
    this.labilep_beg[:] = SPVAL
    # B097 <- L4666-L4666
    this.secondp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L4666-L4666
    this.secondp_beg[:] = SPVAL
    # B099 <- L4667-L4667
    this.totlitp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L4667-L4667
    this.totlitp_beg[:] = SPVAL
    # B101 <- L4668-L4668
    this.cwdp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L4668-L4668
    this.cwdp_beg[:] = SPVAL
    # B103 <- L4669-L4669
    this.som1p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L4669-L4669
    this.som1p[:] = SPVAL
    # B105 <- L4670-L4670
    this.som2p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L4670-L4670
    this.som2p[:] = SPVAL
    # B107 <- L4671-L4671
    this.som3p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L4671-L4671
    this.som3p[:] = SPVAL
    # B109 <- L4672-L4672
    this.totsomp_beg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L4672-L4672
    this.totsomp_beg[:] = SPVAL
    # B111 <- L4673-L4673
    this.totlitp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L4673-L4673
    this.totlitp_end[:] = SPVAL
    # B113 <- L4674-L4674
    this.totpftp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L4674-L4674
    this.totpftp_end[:] = SPVAL
    # B115 <- L4675-L4675
    this.labilep_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L4675-L4675
    this.labilep_end[:] = SPVAL
    # B117 <- L4676-L4676
    this.secondp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L4676-L4676
    this.secondp_end[:] = SPVAL
    # B119 <- L4677-L4677
    this.solutionp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B120 <- L4677-L4677
    this.solutionp_end[:] = SPVAL
    # B121 <- L4678-L4678
    this.cwdp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B122 <- L4678-L4678
    this.cwdp_end[:] = SPVAL
    # B123 <- L4679-L4679
    this.totsomp_end = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L4679-L4679
    this.totsomp_end[:] = SPVAL
    # B125 <- L4680-L4680
    this.cropseedp_deficit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L4680-L4680
    this.cropseedp_deficit[:] = SPVAL
    # B127 <- L4685-L4688
    if (_elm_varpar.nlevdecomp_full > 1):
        this.decomp_ppools_vr[begc - 1:endc, :, :] = SPVAL
        this.decomp_ppools_1m[begc - 1:endc, :] = SPVAL
    # B128 <- L4689-L4689
    this.decomp_ppools[begc - 1:endc, :] = SPVAL
    # B129 <- L4690-L4719
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1] and _elm_varctl.use_fates):
            continue
        if (_elm_varpar.nlevdecomp_full > 1):
            data2dptr = this.decomp_ppools_vr[:, :, l - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'P_vr')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' P (vertically resolved)')
            pass  # hist_addfld2d (infra stub)
        data1dptr = this.decomp_ppools[:, l - 1]  # ptr alias (view)
        fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'P')
        longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' P')
        pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            data1dptr = this.decomp_ppools_1m[:, l - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + 'P_1m')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[l - 1]) + ' P to 1 meter')
            pass  # hist_addfld1d (infra stub)
    # B130 <- L4722-L4738
    if (_elm_varpar.nlevdecomp_full > 1):
        this.sminp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totlitp_1m[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totsomp_1m[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B131 <- L4740-L4740
    this.ptrunc[begc - 1:endc] = SPVAL
    # B132 <- L4741-L4743
    pass  # hist_addfld1d (infra stub)
    # B133 <- L4746-L4750
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B134 <- L4752-L4752
    this.solutionp_vr[begc - 1:endc, :] = SPVAL
    # B135 <- L4753-L4755
    pass  # hist_addfld_decomp (infra stub)
    # B136 <- L4757-L4757
    this.labilep_vr[begc - 1:endc, :] = SPVAL
    # B137 <- L4758-L4760
    pass  # hist_addfld_decomp (infra stub)
    # B138 <- L4762-L4762
    this.secondp_vr[begc - 1:endc, :] = SPVAL
    # B139 <- L4763-L4765
    pass  # hist_addfld_decomp (infra stub)
    # B140 <- L4767-L4767
    this.occlp_vr[begc - 1:endc, :] = SPVAL
    # B141 <- L4768-L4770
    pass  # hist_addfld_decomp (infra stub)
    # B142 <- L4772-L4772
    this.primp_vr[begc - 1:endc, :] = SPVAL
    # B143 <- L4773-L4775
    pass  # hist_addfld_decomp (infra stub)
    # B144 <- L4777-L4777
    this.sminp_vr[begc - 1:endc, :] = SPVAL
    # B145 <- L4778-L4780
    pass  # hist_addfld_decomp (infra stub)
    # B146 <- L4782-L4808
    if (_elm_varpar.nlevdecomp_full > 1):
        this.solutionp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.labilep[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.secondp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.occlp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.primp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B147 <- L4810-L4810
    this.totlitp[begc - 1:endc] = SPVAL
    # B148 <- L4811-L4813
    pass  # hist_addfld1d (infra stub)
    # B149 <- L4815-L4815
    this.totsomp[begc - 1:endc] = SPVAL
    # B150 <- L4816-L4818
    pass  # hist_addfld1d (infra stub)
    # B151 <- L4820-L4820
    this.totecosysp[begc - 1:endc] = SPVAL
    # B152 <- L4821-L4823
    pass  # hist_addfld1d (infra stub)
    # B153 <- L4825-L4825
    this.totcolp[begc - 1:endc] = SPVAL
    # B154 <- L4826-L4828
    pass  # hist_addfld1d (infra stub)
    # B155 <- L4830-L4830
    this.seedp[begc - 1:endc] = SPVAL
    # B156 <- L4831-L4833
    pass  # hist_addfld1d (infra stub)
    # B157 <- L4835-L4835
    this.prod10p[begc - 1:endc] = SPVAL
    # B158 <- L4836-L4838
    pass  # hist_addfld1d (infra stub)
    # B159 <- L4840-L4840
    this.prod100p[begc - 1:endc] = SPVAL
    # B160 <- L4841-L4843
    pass  # hist_addfld1d (infra stub)
    # B161 <- L4845-L4845
    this.prod1p[begc - 1:endc] = SPVAL
    # B162 <- L4846-L4848
    pass  # hist_addfld1d (infra stub)
    # B163 <- L4850-L4850
    this.totprodp[begc - 1:endc] = SPVAL
    # B164 <- L4851-L4853
    pass  # hist_addfld1d (infra stub)
    # B165 <- L4858-L4858
    num_special_col = 0
    # B166 <- L4859-L4865
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
    # B167 <- L4867-L4924
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.ptrunc[c - 1] = 0.0
            this.sminp[c - 1] = 0.0
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for k in range(1, _elm_varpar.ndecomp_pools + 1):
                    this.decomp_ppools_vr[c - 1, j - 1, k - 1] = (col_cs.decomp_cpools_vr[c - 1, j - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cp_ratio[k - 1])
                this.sminp_vr[c - 1, j - 1] = 0.0
                this.ptrunc_vr[c - 1, j - 1] = 0.0
            if (_elm_varpar.nlevdecomp > 1):
                for j in range((_elm_varpar.nlevdecomp + 1), _elm_varpar.nlevdecomp_full + 1):
                    for k in range(1, _elm_varpar.ndecomp_pools + 1):
                        this.decomp_ppools_vr[c - 1, j - 1, k - 1] = 0.0
                    this.sminp_vr[c - 1, j - 1] = 0.0
                    this.ptrunc_vr[c - 1, j - 1] = 0.0
            for k in range(1, _elm_varpar.ndecomp_pools + 1):
                this.decomp_ppools[c - 1, k - 1] = (col_cs.decomp_cpools[c - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cp_ratio[k - 1])
                this.decomp_ppools_1m[c - 1, k - 1] = (col_cs.decomp_cpools_1m[c - 1, k - 1] / _cndecompcascadecontype.decomp_cascade_con.initial_cp_ratio[k - 1])
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                this.solutionp_vr[c - 1, j - 1] = 0.0
                this.labilep_vr[c - 1, j - 1] = 0.0
                this.secondp_vr[c - 1, j - 1] = 0.0
                this.occlp_vr[c - 1, j - 1] = 0.0
                this.primp_vr[c - 1, j - 1] = 0.0
                this.sminp_vr[c - 1, j - 1] = 0.0
            this.solutionp[c - 1] = 0.0
            this.labilep[c - 1] = 0.0
            this.secondp[c - 1] = 0.0
            this.occlp[c - 1] = 0.0
            this.primp[c - 1] = 0.0
            this.totlitp[c - 1] = 0.0
            this.totsomp[c - 1] = 0.0
            this.totlitp_1m[c - 1] = 0.0
            this.totsomp_1m[c - 1] = 0.0
            this.totecosysp[c - 1] = 0.0
            this.totcolp[c - 1] = 0.0
            this.cwdp[c - 1] = 0.0
            this.seedp[c - 1] = 0.0
            this.prod1p[c - 1] = 0.0
            this.prod10p[c - 1] = 0.0
            this.prod100p[c - 1] = 0.0
            this.totprodp[c - 1] = 0.0
    # B168 <- L4929-L4937
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.seedp[c - 1] = 0.0
        this.prod1p[c - 1] = 0.0
        this.prod10p[c - 1] = 0.0
        this.prod100p[c - 1] = 0.0
        this.totprodp[c - 1] = 0.0
    # B169 <- L4939-L4939 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B169
    return

def col_ps_restart(this, bounds, ncid, flag, cnstate_vars):
    """L4944-L5270 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    i = 0
    j = 0
    k = 0
    l = 0
    c = 0
    a = 0.0
    b = 0.0
    d = 0.0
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
    pinit_prof = np.zeros((_elm_varpar.nlevdecomp,), dtype=np.float64)
    depth = 0.0
    pinit_prof_tot = 0.0
    tmp_scalar = 0.0
    j_depth = 0
    # B001 <- L4979-L5268
    isoilorder = cnstate_vars.isoilorder
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.solutionp_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr2d = this.labilep_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr2d = this.secondp_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr2d = this.occlp_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr2d = this.primp_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.solutionp_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr1d = this.labilep_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr1d = this.secondp_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr1d = this.occlp_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
        ptr1d = this.primp_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'p')
        if _elm_varctl.use_vertsoilc:
            ptr2d = this.decomp_ppools_vr[:, :, k - 1]  # ptr alias (view)
            pass  # restartvar (infra stub)
        else:
            ptr1d = this.decomp_ppools_vr[:, 0, k - 1]  # ptr alias (view)
            pass  # restartvar (infra stub)
        if ((_fstr_eq(flag, 'read')) and (not readvar)):
            raise RuntimeError('endrun')  # endrun (infra stub)
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.ptrunc_vr  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.ptrunc_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
    pass  # restartvar (infra stub)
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
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for c in range(bounds.begc, bounds.endc + 1):
                for j in range(1, _elm_varpar.nlevdecomp + 1):
                    if exit_spinup:
                        m = _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1]
                        if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                            m = (m / cnstate_vars.scalaravg_col[c - 1, j - 1])
                    elif enter_spinup:
                        m = (1.0 / _cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1])
                        if (_cndecompcascadecontype.decomp_cascade_con.spinup_factor[k - 1] > 1):
                            m = (m * cnstate_vars.scalaravg_col[c - 1, j - 1])
                    this.decomp_ppools_vr[c - 1, j - 1, k - 1] = (this.decomp_ppools_vr[c - 1, j - 1, k - 1] * m)
        if exit_spinup:
            if (not cnstate_vars.pdatasets_present):
                raise RuntimeError('endrun')  # endrun (infra stub)
            depth = 0.5
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                if (_elm_varcon.zisoi(j) <= depth):
                    j_depth = j
            else:
                j = (1) + max(0, ((_elm_varpar.nlevdecomp) - (1) + (1)) // (1)) * (1)
            for c in range(bounds.begc, bounds.endc + 1):
                if _elm_varctl.use_vertsoilc:
                    for j in range(1, j_depth + 1):
                        pinit_prof[j - 1] = math.exp((-((1.0 * _pftvarcon.pinit_beta1[(cnstate_vars.isoilorder[c - 1]) - (0)]) * _elm_varcon.zisoi(j))))
                    for j in range((j_depth + 1), _elm_varpar.nlevdecomp + 1):
                        pinit_prof[j - 1] = math.exp((-((1.0 * _pftvarcon.pinit_beta2[(cnstate_vars.isoilorder[c - 1]) - (0)]) * _elm_varcon.zisoi(j))))
                    pinit_prof_tot = 0.0
                    for j in range(1, j_depth + 1):
                        pinit_prof_tot = (pinit_prof_tot + (pinit_prof[j - 1] * _elm_varcon.dzsoi_decomp(j)))
                    for j in range(1, j_depth + 1):
                        pinit_prof[j - 1] = (pinit_prof[j - 1] / pinit_prof_tot)
                    tmp_scalar = (pinit_prof[j_depth - 1] / pinit_prof[(j_depth + 1) - 1])
                    for j in range((j_depth + 1), _elm_varpar.nlevdecomp + 1):
                        pinit_prof[j - 1] = (pinit_prof[j - 1] * tmp_scalar)
            for c in range(bounds.begc, bounds.endc + 1):
                if _elm_varctl.use_vertsoilc:
                    for j in range(1, _elm_varpar.nlevdecomp + 1):
                        if (((_fstr_eq(_elm_varctl.nu_com, 'ECA'))) or ((_fstr_eq(_elm_varctl.nu_com, 'MIC')))):
                            a = 1.0
                            b = ((_pftvarcon.vmax_minsurf_p_vr[j - 1, (cnstate_vars.isoilorder[c - 1]) - (0)] + _pftvarcon.km_minsurf_p_vr[j - 1, (cnstate_vars.isoilorder[c - 1]) - (0)]) - (cnstate_vars.labp_col[c - 1] * pinit_prof[j - 1]))
                            d = (-(((1.0 * cnstate_vars.labp_col[c - 1]) * pinit_prof[j - 1]) * _pftvarcon.km_minsurf_p_vr[j - 1, (cnstate_vars.isoilorder[c - 1]) - (0)]))
                            this.solutionp_vr[c - 1, j - 1] = ((((-b) + ((((b ** F_2P0) - ((F_4P0 * a) * d))) ** 0.5))) / ((F_2P0 * a)))
                            this.labilep_vr[c - 1, j - 1] = ((cnstate_vars.labp_col[c - 1] * pinit_prof[j - 1]) - this.solutionp_vr[c - 1, j - 1])
                            this.secondp_vr[c - 1, j - 1] = (cnstate_vars.secp_col[c - 1] * pinit_prof[j - 1])
                            this.occlp_vr[c - 1, j - 1] = (cnstate_vars.occp_col[c - 1] * pinit_prof[j - 1])
                            this.primp_vr[c - 1, j - 1] = (cnstate_vars.prip_col[c - 1] * pinit_prof[j - 1])
                        if (_fstr_eq(_elm_varctl.nu_com, 'RD')):
                            smax_c = _soilorder_varcon.smax(isoilorder[c - 1])
                            ks_sorption_c = _soilorder_varcon.ks_sorption(isoilorder[c - 1])
                            this.solutionp_vr[c - 1, j - 1] = ((((cnstate_vars.labp_col[c - 1] / 0.5) * ks_sorption_c)) / ((smax_c - (cnstate_vars.labp_col[c - 1] / 0.5))))
                            this.labilep_vr[c - 1, j - 1] = (cnstate_vars.labp_col[c - 1] / 0.5)
                            this.secondp_vr[c - 1, j - 1] = (cnstate_vars.secp_col[c - 1] / 0.5)
                            this.occlp_vr[c - 1, j - 1] = (cnstate_vars.occp_col[c - 1] / 0.5)
                            this.primp_vr[c - 1, j - 1] = (cnstate_vars.prip_col[c - 1] / 0.5)
                    else:
                        j = (1) + max(0, ((_elm_varpar.nlevdecomp) - (1) + (1)) // (1)) * (1)
                else:
                    if (((_fstr_eq(_elm_varctl.nu_com, 'ECA'))) or ((_fstr_eq(_elm_varctl.nu_com, 'MIC')))):
                        a = 1.0
                        b = ((_pftvarcon.vmax_minsurf_p_vr[0, (cnstate_vars.isoilorder[c - 1]) - (0)] + _pftvarcon.km_minsurf_p_vr[0, (cnstate_vars.isoilorder[c - 1]) - (0)]) - (cnstate_vars.labp_col[c - 1] / _elm_varcon.zisoi(_elm_varpar.nlevdecomp)))
                        d = (-(((1.0 * cnstate_vars.labp_col[c - 1]) / _elm_varcon.zisoi(_elm_varpar.nlevdecomp)) * _pftvarcon.km_minsurf_p_vr[j - 1, (cnstate_vars.isoilorder[c - 1]) - (0)]))
                        this.solutionp_vr[c - 1, 0] = (((((-b) + ((((b ** F_2P0) - ((F_4P0 * a) * d))) ** 0.5))) / ((F_2P0 * a))) * _elm_varcon.zisoi(_elm_varpar.nlevdecomp))
                        this.labilep_vr[c - 1, 0] = (cnstate_vars.labp_col[c - 1] - this.solutionp_vr[c - 1, 0])
                        this.secondp_vr[c - 1, 0] = cnstate_vars.secp_col[c - 1]
                        this.occlp_vr[c - 1, 0] = cnstate_vars.occp_col[c - 1]
                        this.primp_vr[c - 1, 0] = cnstate_vars.prip_col[c - 1]
                    elif (_fstr_eq(_elm_varctl.nu_com, 'RD')):
                        a = 1.0
                        b = ((_soilorder_varcon.smax(cnstate_vars.isoilorder[c - 1]) + _soilorder_varcon.ks_sorption(cnstate_vars.isoilorder[c - 1])) - (cnstate_vars.labp_col[c - 1] / 0.5))
                        d = (-(((1.0 * cnstate_vars.labp_col[c - 1]) / 0.5) * _soilorder_varcon.ks_sorption(cnstate_vars.isoilorder[c - 1])))
                        this.solutionp_vr[c - 1, 0] = (((((-b) + ((((b ** F_2P0) - ((F_4P0 * a) * d))) ** 0.5))) / ((F_2P0 * a))) * 0.5)
                        this.labilep_vr[c - 1, 0] = (cnstate_vars.labp_col[c - 1] - this.solutionp_vr[c - 1, 0])
                        this.secondp_vr[c - 1, 0] = cnstate_vars.secp_col[c - 1]
                        this.occlp_vr[c - 1, 0] = cnstate_vars.occp_col[c - 1]
                        this.primp_vr[c - 1, 0] = cnstate_vars.prip_col[c - 1]
    return ncid

def col_ps_setvalues(this, num_column, filter_column, value_column):
    """L5273-L5339 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    # B001 <- L5288-L5305
    for fi in range(1, num_column + 1):
        i = filter_column[fi - 1]
        this.sminp[i - 1] = value_column
        this.solutionp[i - 1] = value_column
        this.labilep[i - 1] = value_column
        this.secondp[i - 1] = value_column
        this.occlp[i - 1] = value_column
        this.primp[i - 1] = value_column
        this.ptrunc[i - 1] = value_column
        this.cwdp[i - 1] = value_column
        this.totlitp[i - 1] = value_column
        this.totsomp[i - 1] = value_column
        this.totecosysp[i - 1] = value_column
        this.totcolp[i - 1] = value_column
        this.totsomp_1m[i - 1] = value_column
        this.totlitp_1m[i - 1] = value_column
    # B002 <- L5307-L5318
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.sminp_vr[i - 1, j - 1] = value_column
            this.solutionp_vr[i - 1, j - 1] = value_column
            this.labilep_vr[i - 1, j - 1] = value_column
            this.secondp_vr[i - 1, j - 1] = value_column
            this.occlp_vr[i - 1, j - 1] = value_column
            this.primp_vr[i - 1, j - 1] = value_column
            this.ptrunc_vr[i - 1, j - 1] = value_column
    # B003 <- L5321-L5327
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_ppools[i - 1, k - 1] = value_column
            this.decomp_ppools_1m[i - 1, k - 1] = value_column
    # B004 <- L5330-L5337
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.decomp_ppools_vr[i - 1, j - 1, k - 1] = value_column
    return

def col_ps_summary(this, bounds, num_soilc, filter_soilc):
    """L5342-L5589 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    k = 0
    l = 0
    fc = 0
    maxdepth = 0.0
    # B001 <- L5355-L5362
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.solutionp[c - 1] = 0.0
        this.labilep[c - 1] = 0.0
        this.secondp[c - 1] = 0.0
        this.occlp[c - 1] = 0.0
        this.primp[c - 1] = 0.0
    # B002 <- L5364-L5383
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.solutionp[c - 1] = (this.solutionp[c - 1] + (this.solutionp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.labilep[c - 1] = (this.labilep[c - 1] + (this.labilep_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.secondp[c - 1] = (this.secondp[c - 1] + (this.secondp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.occlp[c - 1] = (this.occlp[c - 1] + (this.occlp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.primp[c - 1] = (this.primp[c - 1] + (this.primp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B003 <- L5386-L5399
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.decomp_ppools[c - 1, l - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_ppools[c - 1, l - 1] = (this.decomp_ppools[c - 1, l - 1] + (this.decomp_ppools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B004 <- L5402-L5464
    if (_elm_varpar.nlevdecomp > 1):
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_ppools_1m[c - 1, l - 1] = 0.0
        maxdepth = 1.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                if (_elm_varcon.zisoi(j) <= maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_ppools_1m[c - 1, l - 1] = (this.decomp_ppools_1m[c - 1, l - 1] + (this.decomp_ppools_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                elif (_elm_varcon.zisoi((j - 1)) < maxdepth):
                    for fc in range(1, num_soilc + 1):
                        c = filter_soilc[fc - 1]
                        this.decomp_ppools_1m[c - 1, l - 1] = (this.decomp_ppools_1m[c - 1, l - 1] + (this.decomp_ppools_vr[c - 1, j - 1, l - 1] * ((maxdepth - _elm_varcon.zisoi((j - 1))))))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totlitp_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totlitp_1m[c - 1] = (this.totlitp_1m[c - 1] + this.decomp_ppools_1m[c - 1, l - 1])
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.totsomp_1m[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.totsomp_1m[c - 1] = (this.totsomp_1m[c - 1] + this.decomp_ppools_1m[c - 1, l - 1])
    # B005 <- L5467-L5470
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totlitp[c - 1] = 0.0
    # B006 <- L5471-L5480
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_litter[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totlitp[c - 1] = (this.totlitp[c - 1] + this.decomp_ppools[c - 1, l - 1])
    # B007 <- L5483-L5486
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totsomp[c - 1] = 0.0
    # B008 <- L5487-L5496
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_soil[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.totsomp[c - 1] = (this.totsomp[c - 1] + this.decomp_ppools[c - 1, l - 1])
    # B009 <- L5499-L5502
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.cwdp[c - 1] = 0.0
    # B010 <- L5503-L5512
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_cwd[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.cwdp[c - 1] = (this.cwdp[c - 1] + this.decomp_ppools[c - 1, l - 1])
    # B011 <- L5515-L5518
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.sminp[c - 1] = 0.0
    # B012 <- L5519-L5526
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.sminp_vr[c - 1, j - 1] = ((this.solutionp_vr[c - 1, j - 1] + this.labilep_vr[c - 1, j - 1]) + this.secondp_vr[c - 1, j - 1])
    # B013 <- L5527-L5533
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.sminp[c - 1] = (this.sminp[c - 1] + (this.sminp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B014 <- L5536-L5539
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.ptrunc[c - 1] = 0.0
    # B015 <- L5540-L5547
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.ptrunc[c - 1] = (this.ptrunc[c - 1] + (this.ptrunc_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B016 <- L5549-L5587
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totprodp[c - 1] = ((this.prod1p[c - 1] + this.prod10p[c - 1]) + this.prod100p[c - 1])
        this.totecosysp[c - 1] = (((((((((this.cwdp[c - 1] + this.totlitp[c - 1]) + this.totsomp[c - 1]) + this.solutionp[c - 1]) + this.labilep[c - 1]) + this.secondp[c - 1]) + this.primp[c - 1]) + this.occlp[c - 1]) + this.totprodp[c - 1]) + this.totvegp[c - 1])
        this.totcolp[c - 1] = ((((((((this.totpftp[c - 1] + this.cwdp[c - 1]) + this.totlitp[c - 1]) + this.totsomp[c - 1]) + this.totprodp[c - 1]) + this.solutionp[c - 1]) + this.labilep[c - 1]) + this.secondp[c - 1]) + this.ptrunc[c - 1])
        if _elm_varctl.use_crop:
            this.totcolp[c - 1] = (this.totcolp[c - 1] + this.cropseedp_deficit[c - 1])
    return

def col_ps_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L5591-L5617 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L5607-L5607
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L5609-L5614
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.totpftp[c - 1] = 0.0
        this.totvegp[c - 1] = 0.0
        this.cropseedp_deficit[c - 1] = 0.0
    # B003 <- L5616-L5616
    return 

def col_ps_clean(this):
    """L5621-L5627 subroutine (machine-translated)."""
    return

def col_ef_init(this, begc, endc):
    """L5632-L5737 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    l = 0
    c = 0
    # B001 <- L5644-L5644
    this.eflx_h2osfc_to_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B002 <- L5644-L5644
    this.eflx_h2osfc_to_snow[:] = SPVAL
    # B003 <- L5645-L5645
    this.eflx_snomelt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B004 <- L5645-L5645
    this.eflx_snomelt[:] = SPVAL
    # B005 <- L5646-L5646
    this.eflx_snomelt_r = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L5646-L5646
    this.eflx_snomelt_r[:] = SPVAL
    # B007 <- L5647-L5647
    this.eflx_snomelt_u = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L5647-L5647
    this.eflx_snomelt_u[:] = SPVAL
    # B009 <- L5648-L5648
    this.eflx_bot = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L5648-L5648
    this.eflx_bot[:] = SPVAL
    # B011 <- L5649-L5649
    this.eflx_fgr12 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L5649-L5649
    this.eflx_fgr12[:] = SPVAL
    # B013 <- L5650-L5650
    this.eflx_fgr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B014 <- L5650-L5650
    this.eflx_fgr[:, :] = SPVAL
    # B015 <- L5651-L5651
    this.eflx_building_heat = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L5651-L5651
    this.eflx_building_heat[:] = SPVAL
    # B017 <- L5652-L5652
    this.eflx_urban_ac = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L5652-L5652
    this.eflx_urban_ac[:] = SPVAL
    # B019 <- L5653-L5653
    this.eflx_urban_heat = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L5653-L5653
    this.eflx_urban_heat[:] = SPVAL
    # B021 <- L5654-L5654
    this.eflx_hs_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L5654-L5654
    this.eflx_hs_h2osfc[:] = SPVAL
    # B023 <- L5655-L5655
    this.eflx_hs_top_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L5655-L5655
    this.eflx_hs_top_snow[:] = SPVAL
    # B025 <- L5656-L5656
    this.eflx_hs_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L5656-L5656
    this.eflx_hs_soil[:] = SPVAL
    # B027 <- L5657-L5657
    this.eflx_sabg_lyr = np.zeros(((endc) - (begc) + 1, (1) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B028 <- L5657-L5657
    this.eflx_sabg_lyr[:, :] = SPVAL
    # B029 <- L5658-L5658
    this.eflx_dhsdt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L5658-L5658
    this.eflx_dhsdt[:] = SPVAL
    # B031 <- L5659-L5659
    this.htvp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L5659-L5659
    this.htvp[:] = SPVAL
    # B033 <- L5660-L5660
    this.xmf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L5660-L5660
    this.xmf[:] = SPVAL
    # B035 <- L5661-L5661
    this.xmf_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L5661-L5661
    this.xmf_h2osfc[:] = SPVAL
    # B037 <- L5662-L5662
    this.imelt = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B038 <- L5662-L5662
    this.imelt[:, :] = _f_huge(1)
    # B039 <- L5663-L5663
    this.eflx_soil_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L5663-L5663
    this.eflx_soil_grnd[:] = SPVAL
    # B041 <- L5664-L5664
    this.eflx_rnet_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L5664-L5664
    this.eflx_rnet_soil[:] = SPVAL
    # B043 <- L5665-L5665
    this.eflx_fgr0_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L5665-L5665
    this.eflx_fgr0_soil[:] = SPVAL
    # B045 <- L5666-L5666
    this.eflx_fgr0_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L5666-L5666
    this.eflx_fgr0_snow[:] = SPVAL
    # B047 <- L5667-L5667
    this.eflx_fgr0_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L5667-L5667
    this.eflx_fgr0_h2osfc[:] = SPVAL
    # B049 <- L5668-L5668
    this.errsoi = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L5668-L5668
    this.errsoi[:] = SPVAL
    # B051 <- L5669-L5669
    this.errseb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L5669-L5669
    this.errseb[:] = SPVAL
    # B053 <- L5670-L5670
    this.errsol = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L5670-L5670
    this.errsol[:] = SPVAL
    # B055 <- L5671-L5671
    this.errlon = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L5671-L5671
    this.errlon[:] = SPVAL
    # B057 <- L5676-L5676
    this.eflx_snomelt[begc - 1:endc] = SPVAL
    # B058 <- L5677-L5679
    pass  # hist_addfld1d (infra stub)
    # B059 <- L5681-L5681
    this.eflx_snomelt_r[begc - 1:endc] = SPVAL
    # B060 <- L5682-L5684
    pass  # hist_addfld1d (infra stub)
    # B061 <- L5686-L5686
    this.eflx_snomelt_u[begc - 1:endc] = SPVAL
    # B062 <- L5687-L5689
    pass  # hist_addfld1d (infra stub)
    # B063 <- L5691-L5691
    this.eflx_building_heat[begc - 1:endc] = SPVAL
    # B064 <- L5692-L5694
    pass  # hist_addfld1d (infra stub)
    # B065 <- L5696-L5696
    this.eflx_urban_ac[begc - 1:endc] = SPVAL
    # B066 <- L5697-L5699
    pass  # hist_addfld1d (infra stub)
    # B067 <- L5701-L5701
    this.eflx_urban_heat[begc - 1:endc] = SPVAL
    # B068 <- L5702-L5704
    pass  # hist_addfld1d (infra stub)
    # B069 <- L5706-L5706
    this.eflx_fgr12[begc - 1:endc] = SPVAL
    # B070 <- L5707-L5709
    pass  # hist_addfld1d (infra stub)
    # B071 <- L5711-L5711
    this.eflx_fgr[begc - 1:endc, :] = SPVAL
    # B072 <- L5712-L5714
    pass  # hist_addfld2d (infra stub)
    # B073 <- L5716-L5716
    this.errsoi[begc - 1:endc] = SPVAL
    # B074 <- L5717-L5719
    pass  # hist_addfld1d (infra stub)
    # B075 <- L5724-L5735
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.urbpoi[l - 1]:
            this.eflx_building_heat[c - 1] = 0.0
            this.eflx_urban_ac[c - 1] = 0.0
            this.eflx_urban_heat[c - 1] = 0.0
        else:
            this.eflx_building_heat[c - 1] = 0.0
            this.eflx_urban_ac[c - 1] = 0.0
            this.eflx_urban_heat[c - 1] = 0.0
    return

def col_ef_restart(this, bounds, ncid, flag):
    """L5740-L5765 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L5757-L5759
    pass  # restartvar (infra stub)
    # B002 <- L5761-L5763
    pass  # restartvar (infra stub)
    return ncid

def col_ef_clean(this):
    """L5768-L5774 subroutine (machine-translated)."""
    return

def col_wf_init(this, begc, endc):
    """L5779-L6078 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    l = 0
    c = 0
    ncells = 0
    # B001 <- L5792-L5792
    this.qflx_prec_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B002 <- L5792-L5792
    this.qflx_prec_grnd[:] = SPVAL
    # B003 <- L5793-L5793
    this.qflx_rain_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B004 <- L5793-L5793
    this.qflx_rain_grnd[:] = SPVAL
    # B005 <- L5794-L5794
    this.qflx_snow_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L5794-L5794
    this.qflx_snow_grnd[:] = SPVAL
    # B007 <- L5795-L5795
    this.qflx_sub_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L5795-L5795
    this.qflx_sub_snow[:] = SPVAL
    # B009 <- L5796-L5796
    this.qflx_sub_snow_vol = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L5796-L5796
    this.qflx_sub_snow_vol[:] = SPVAL
    # B011 <- L5797-L5797
    this.qflx_evap_soi = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L5797-L5797
    this.qflx_evap_soi[:] = SPVAL
    # B013 <- L5798-L5798
    this.qflx_evap_veg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B014 <- L5798-L5798
    this.qflx_evap_veg[:] = SPVAL
    # B015 <- L5799-L5799
    this.qflx_evap_can = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L5799-L5799
    this.qflx_evap_can[:] = SPVAL
    # B017 <- L5800-L5800
    this.qflx_evap_tot = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L5800-L5800
    this.qflx_evap_tot[:] = SPVAL
    # B019 <- L5801-L5801
    this.qflx_evap_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L5801-L5801
    this.qflx_evap_grnd[:] = SPVAL
    # B021 <- L5802-L5802
    this.qflx_snwcp_liq = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L5802-L5802
    this.qflx_snwcp_liq[:] = SPVAL
    # B023 <- L5803-L5803
    this.qflx_snwcp_ice = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L5803-L5803
    this.qflx_snwcp_ice[:] = SPVAL
    # B025 <- L5804-L5804
    this.qflx_ice_runoff_xs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L5804-L5804
    this.qflx_ice_runoff_xs[:] = 0.0
    # B027 <- L5805-L5805
    this.qflx_tran_veg = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L5805-L5805
    this.qflx_tran_veg[:] = SPVAL
    # B029 <- L5806-L5806
    this.qflx_dew_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L5806-L5806
    this.qflx_dew_snow[:] = SPVAL
    # B031 <- L5807-L5807
    this.qflx_dew_grnd = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L5807-L5807
    this.qflx_dew_grnd[:] = SPVAL
    # B033 <- L5808-L5808
    this.qflx_prec_intr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L5808-L5808
    this.qflx_prec_intr[:] = SPVAL
    # B035 <- L5809-L5809
    this.qflx_dirct_rain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L5809-L5809
    this.qflx_dirct_rain[:] = SPVAL
    # B037 <- L5810-L5810
    this.qflx_leafdrip = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L5810-L5810
    this.qflx_leafdrip[:] = SPVAL
    # B039 <- L5811-L5811
    this.qflx_ev_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L5811-L5811
    this.qflx_ev_snow[:] = SPVAL
    # B041 <- L5812-L5812
    this.qflx_ev_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L5812-L5812
    this.qflx_ev_soil[:] = SPVAL
    # B043 <- L5813-L5813
    this.qflx_ev_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L5813-L5813
    this.qflx_ev_h2osfc[:] = SPVAL
    # B045 <- L5814-L5814
    this.qflx_gross_evap_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L5814-L5814
    this.qflx_gross_evap_soil[:] = SPVAL
    # B047 <- L5815-L5815
    this.qflx_gross_infl_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L5815-L5815
    this.qflx_gross_infl_soil[:] = SPVAL
    # B049 <- L5816-L5816
    this.qflx_adv = np.zeros(((endc) - (begc) + 1, (_elm_varpar.nlevgrnd) - (0) + 1), dtype=np.float64)
    # B050 <- L5816-L5816
    this.qflx_adv[:, :] = SPVAL
    # B051 <- L5817-L5817
    this.qflx_rootsoi = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B052 <- L5817-L5817
    this.qflx_rootsoi[:, :] = SPVAL
    # B053 <- L5818-L5818
    this.dwb = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L5818-L5818
    this.dwb[:] = SPVAL
    # B055 <- L5819-L5819
    this.qflx_infl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L5819-L5819
    this.qflx_infl[:] = SPVAL
    # B057 <- L5820-L5820
    this.qflx_surf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L5820-L5820
    this.qflx_surf[:] = SPVAL
    # B059 <- L5821-L5821
    this.qflx_drain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L5821-L5821
    this.qflx_drain[:] = SPVAL
    # B061 <- L5822-L5822
    this.qflx_totdrain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L5822-L5822
    this.qflx_totdrain[:] = SPVAL
    # B063 <- L5823-L5823
    this.qflx_top_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L5823-L5823
    this.qflx_top_soil[:] = SPVAL
    # B065 <- L5824-L5824
    this.qflx_h2osfc_to_ice = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L5824-L5824
    this.qflx_h2osfc_to_ice[:] = SPVAL
    # B067 <- L5825-L5825
    this.qflx_h2osfc_surf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L5825-L5825
    this.qflx_h2osfc_surf[:] = SPVAL
    # B069 <- L5826-L5826
    this.qflx_snow_h2osfc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L5826-L5826
    this.qflx_snow_h2osfc[:] = SPVAL
    # B071 <- L5827-L5827
    this.qflx_drain_perched = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L5827-L5827
    this.qflx_drain_perched[:] = SPVAL
    # B073 <- L5828-L5828
    this.qflx_deficit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B074 <- L5828-L5828
    this.qflx_deficit[:] = SPVAL
    # B075 <- L5829-L5829
    this.qflx_floodc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B076 <- L5829-L5829
    this.qflx_floodc[:] = SPVAL
    # B077 <- L5830-L5830
    this.qflx_sl_top_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B078 <- L5830-L5830
    this.qflx_sl_top_soil[:] = SPVAL
    # B079 <- L5831-L5831
    this.qflx_snomelt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B080 <- L5831-L5831
    this.qflx_snomelt[:] = SPVAL
    # B081 <- L5832-L5832
    this.qflx_snomelt_lyr = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B082 <- L5832-L5832
    this.qflx_snomelt_lyr[:, :] = SPVAL
    # B083 <- L5833-L5833
    this.qflx_snow_melt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L5833-L5833
    this.qflx_snow_melt[:] = SPVAL
    # B085 <- L5834-L5834
    this.qflx_qrgwl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L5834-L5834
    this.qflx_qrgwl[:] = SPVAL
    # B087 <- L5835-L5835
    this.qflx_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L5835-L5835
    this.qflx_runoff[:] = SPVAL
    # B089 <- L5836-L5836
    this.qflx_runoff_r = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L5836-L5836
    this.qflx_runoff_r[:] = SPVAL
    # B091 <- L5837-L5837
    this.qflx_runoff_u = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L5837-L5837
    this.qflx_runoff_u[:] = SPVAL
    # B093 <- L5838-L5838
    this.qflx_rsub_sat = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L5838-L5838
    this.qflx_rsub_sat[:] = SPVAL
    # B095 <- L5839-L5839
    this.qflx_snofrz_lyr = np.zeros(((endc) - (begc) + 1, (0) - (((-_elm_varpar.nlevsno) + 1)) + 1), dtype=np.float64)
    # B096 <- L5839-L5839
    this.qflx_snofrz_lyr[:, :] = SPVAL
    # B097 <- L5840-L5840
    this.qflx_snofrz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L5840-L5840
    this.qflx_snofrz[:] = SPVAL
    # B099 <- L5841-L5841
    this.qflx_glcice = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L5841-L5841
    this.qflx_glcice[:] = SPVAL
    # B101 <- L5842-L5842
    this.qflx_glcice_frz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L5842-L5842
    this.qflx_glcice_frz[:] = SPVAL
    # B103 <- L5843-L5843
    this.qflx_glcice_melt = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L5843-L5843
    this.qflx_glcice_melt[:] = SPVAL
    # B105 <- L5844-L5844
    this.qflx_glcice_diag = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L5844-L5844
    this.qflx_glcice_diag[:] = SPVAL
    # B107 <- L5845-L5845
    this.qflx_glcice_frz_diag = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L5845-L5845
    this.qflx_glcice_frz_diag[:] = SPVAL
    # B109 <- L5846-L5846
    this.qflx_glcice_melt_diag = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L5846-L5846
    this.qflx_glcice_melt_diag[:] = SPVAL
    # B111 <- L5847-L5847
    this.qflx_drain_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B112 <- L5847-L5847
    this.qflx_drain_vr[:, :] = SPVAL
    # B113 <- L5848-L5848
    this.qflx_h2osfc2topsoi = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L5848-L5848
    this.qflx_h2osfc2topsoi[:] = SPVAL
    # B115 <- L5849-L5849
    this.qflx_snow2topsoi = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L5849-L5849
    this.qflx_snow2topsoi[:] = SPVAL
    # B117 <- L5850-L5850
    this.qflx_lateral = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L5850-L5850
    this.qflx_lateral[:] = 0.0
    # B119 <- L5851-L5851
    this.qflx_lnd2ocn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B120 <- L5851-L5851
    this.qflx_lnd2ocn[:] = SPVAL
    # B121 <- L5852-L5852
    this.snow_sources = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B122 <- L5852-L5852
    this.snow_sources[:] = SPVAL
    # B123 <- L5853-L5853
    this.snow_sinks = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L5853-L5853
    this.snow_sinks[:] = SPVAL
    # B125 <- L5854-L5854
    this.qflx_irrig = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L5854-L5854
    this.qflx_irrig[:] = SPVAL
    # B127 <- L5855-L5855
    this.qflx_surf_irrig = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B128 <- L5855-L5855
    this.qflx_surf_irrig[:] = SPVAL
    # B129 <- L5856-L5856
    this.qflx_grnd_irrig = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B130 <- L5856-L5856
    this.qflx_grnd_irrig[:] = SPVAL
    # B131 <- L5857-L5857
    this.qflx_over_supply = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B132 <- L5857-L5857
    this.qflx_over_supply[:] = SPVAL
    # B133 <- L5858-L5858
    this.qflx_irr_demand = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B134 <- L5858-L5858
    this.qflx_irr_demand[:] = SPVAL
    # B135 <- L5859-L5859
    this.qflx_h2orof_drain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B136 <- L5859-L5859
    this.qflx_h2orof_drain[:] = SPVAL
    # B137 <- L5860-L5860
    this.qflx_h2oocn_drain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B138 <- L5860-L5860
    this.qflx_h2oocn_drain[:] = SPVAL
    # B139 <- L5861-L5861
    this.qflx_from_uphill = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B140 <- L5861-L5861
    this.qflx_from_uphill[:] = SPVAL
    # B141 <- L5862-L5862
    this.qflx_to_downhill = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B142 <- L5862-L5862
    this.qflx_to_downhill[:] = SPVAL
    # B143 <- L5865-L5865
    ncells = ((endc - begc) + 1)
    # B144 <- L5866-L5866
    this.mflx_infl_1d = np.zeros((ncells,), dtype=np.float64)
    # B145 <- L5866-L5866
    this.mflx_infl_1d[:] = SPVAL
    # B146 <- L5867-L5867
    this.mflx_dew_1d = np.zeros((ncells,), dtype=np.float64)
    # B147 <- L5867-L5867
    this.mflx_dew_1d[:] = SPVAL
    # B148 <- L5868-L5868
    this.mflx_snowlyr_1d = np.zeros((ncells,), dtype=np.float64)
    # B149 <- L5868-L5868
    this.mflx_snowlyr_1d[:] = SPVAL
    # B150 <- L5869-L5869
    this.mflx_sub_snow_1d = np.zeros((ncells,), dtype=np.float64)
    # B151 <- L5869-L5869
    this.mflx_sub_snow_1d[:] = SPVAL
    # B152 <- L5870-L5870
    this.mflx_neg_snow_1d = np.zeros((ncells,), dtype=np.float64)
    # B153 <- L5870-L5870
    this.mflx_neg_snow_1d[:] = SPVAL
    # B154 <- L5871-L5871
    ncells = ((((endc - begc) + 1)) * _elm_varpar.nlevgrnd)
    # B155 <- L5872-L5872
    this.mflx_et_1d = np.zeros((ncells,), dtype=np.float64)
    # B156 <- L5872-L5872
    this.mflx_et_1d[:] = SPVAL
    # B157 <- L5873-L5873
    this.mflx_drain_1d = np.zeros((ncells,), dtype=np.float64)
    # B158 <- L5873-L5873
    this.mflx_drain_1d[:] = SPVAL
    # B159 <- L5874-L5874
    this.mflx_drain_perched_1d = np.zeros((ncells,), dtype=np.float64)
    # B160 <- L5874-L5874
    this.mflx_drain_perched_1d[:] = SPVAL
    # B161 <- L5876-L5876
    this.mflx_snowlyr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B162 <- L5876-L5876
    this.mflx_snowlyr[:] = 0.0
    # B163 <- L5877-L5877
    this.mflx_infl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B164 <- L5877-L5877
    this.mflx_infl[:] = SPVAL
    # B165 <- L5878-L5878
    this.mflx_dew = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B166 <- L5878-L5878
    this.mflx_dew[:] = SPVAL
    # B167 <- L5879-L5879
    this.mflx_snowlyr_disp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B168 <- L5879-L5879
    this.mflx_snowlyr_disp[:] = SPVAL
    # B169 <- L5880-L5880
    this.mflx_sub_snow = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B170 <- L5880-L5880
    this.mflx_sub_snow[:] = SPVAL
    # B171 <- L5881-L5881
    this.mflx_et = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B172 <- L5881-L5881
    this.mflx_et[:, :] = SPVAL
    # B173 <- L5882-L5882
    this.mflx_drain = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B174 <- L5882-L5882
    this.mflx_drain[:, :] = SPVAL
    # B175 <- L5883-L5883
    this.mflx_recharge = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B176 <- L5883-L5883
    this.mflx_recharge[:] = SPVAL
    # B177 <- L5888-L5888
    this.qflx_snofrz_lyr[begc - 1:endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = SPVAL
    # B178 <- L5889-L5891
    pass  # hist_addfld2d (infra stub)
    # B179 <- L5893-L5893
    this.qflx_snwcp_ice[begc - 1:endc] = SPVAL
    # B180 <- L5894-L5896
    pass  # hist_addfld1d (infra stub)
    # B181 <- L5898-L5898
    this.dwb[begc - 1:endc] = SPVAL
    # B182 <- L5899-L5901
    pass  # hist_addfld1d (infra stub)
    # B183 <- L5903-L5903
    this.qflx_infl[begc - 1:endc] = SPVAL
    # B184 <- L5904-L5906
    pass  # hist_addfld1d (infra stub)
    # B185 <- L5908-L5908
    this.qflx_surf[begc - 1:endc] = SPVAL
    # B186 <- L5909-L5911
    pass  # hist_addfld1d (infra stub)
    # B187 <- L5913-L5913
    this.qflx_drain[begc - 1:endc] = SPVAL
    # B188 <- L5914-L5916
    pass  # hist_addfld1d (infra stub)
    # B189 <- L5918-L5927
    if _elm_varctl.use_ocn_lnd_one_way:
        pass  # hist_addfld1d (infra stub)
        this.qflx_lnd2ocn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B190 <- L5929-L5929
    this.qflx_irr_demand[begc - 1:endc] = SPVAL
    # B191 <- L5930-L5932
    pass  # hist_addfld1d (infra stub)
    # B192 <- L5934-L5934
    this.qflx_top_soil[begc - 1:endc] = SPVAL
    # B193 <- L5935-L5937
    pass  # hist_addfld1d (infra stub)
    # B194 <- L5939-L5939
    this.qflx_h2osfc_surf[begc - 1:endc] = SPVAL
    # B195 <- L5940-L5942
    pass  # hist_addfld1d (infra stub)
    # B196 <- L5944-L5944
    this.qflx_drain_perched[begc - 1:endc] = SPVAL
    # B197 <- L5945-L5947
    pass  # hist_addfld1d (infra stub)
    # B198 <- L5949-L5949
    this.qflx_snow_melt[begc - 1:endc] = SPVAL
    # B199 <- L5950-L5952
    pass  # hist_addfld1d (infra stub)
    # B200 <- L5954-L5954
    this.qflx_snomelt_lyr[begc - 1:endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = SPVAL
    # B201 <- L5955-L5957
    pass  # hist_addfld2d (infra stub)
    # B202 <- L5959-L5959
    this.qflx_qrgwl[begc - 1:endc] = SPVAL
    # B203 <- L5960-L5962
    pass  # hist_addfld1d (infra stub)
    # B204 <- L5964-L5964
    this.qflx_runoff[begc - 1:endc] = SPVAL
    # B205 <- L5965-L5968
    pass  # hist_addfld1d (infra stub)
    # B206 <- L5970-L5970
    this.qflx_runoff_r[begc - 1:endc] = SPVAL
    # B207 <- L5971-L5973
    pass  # hist_addfld1d (infra stub)
    # B208 <- L5975-L5975
    this.qflx_runoff_u[begc - 1:endc] = SPVAL
    # B209 <- L5976-L5978
    pass  # hist_addfld1d (infra stub)
    # B210 <- L5980-L5980
    this.qflx_rsub_sat[begc - 1:endc] = SPVAL
    # B211 <- L5981-L5983
    pass  # hist_addfld1d (infra stub)
    # B212 <- L5985-L5985
    this.qflx_snofrz[begc - 1:endc] = SPVAL
    # B213 <- L5986-L5988
    pass  # hist_addfld1d (infra stub)
    # B214 <- L5990-L5998
    if _elm_varctl.use_im2_hillslope_hydrology:
        pass  # hist_addfld1d (infra stub)
        pass  # hist_addfld1d (infra stub)
    # B215 <- L6000-L6030
    if _elm_varctl.create_glacier_mec_landunit:
        this.qflx_glcice[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.qflx_glcice_frz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.qflx_glcice_melt[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    else:
        this.qflx_glcice_diag[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.qflx_glcice_frz_diag[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.qflx_glcice_melt_diag[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B216 <- L6038-L6038
    this.snow_sources[begc - 1:endc] = SPVAL
    # B217 <- L6039-L6041
    pass  # hist_addfld1d (infra stub)
    # B218 <- L6043-L6043
    this.snow_sinks[begc - 1:endc] = SPVAL
    # B219 <- L6044-L6046
    pass  # hist_addfld1d (infra stub)
    # B220 <- L6051-L6051
    this.qflx_evap_grnd[begc - 1:endc] = 0.0
    # B221 <- L6052-L6052
    this.qflx_dew_grnd[begc - 1:endc] = 0.0
    # B222 <- L6053-L6053
    this.qflx_dew_snow[begc - 1:endc] = 0.0
    # B223 <- L6055-L6055
    this.qflx_h2osfc_surf[begc - 1:endc] = 0.0
    # B224 <- L6056-L6056
    this.qflx_snow_melt[begc - 1:endc] = 0.0
    # B225 <- L6058-L6058
    this.dwb[begc - 1:endc] = 0.0
    # B226 <- L6059-L6059
    this.qflx_surf_irrig[begc - 1:endc] = 0.0
    # B227 <- L6060-L6060
    this.qflx_grnd_irrig[begc - 1:endc] = 0.0
    # B228 <- L6061-L6061
    this.qflx_over_supply[begc - 1:endc] = 0.0
    # B229 <- L6062-L6062
    this.qflx_h2orof_drain[begc - 1:endc] = 0.0
    # B230 <- L6063-L6063
    this.qflx_h2oocn_drain[begc - 1:endc] = 0.0
    # B231 <- L6065-L6065
    this.qflx_from_uphill[begc - 1:endc] = 0.0
    # B232 <- L6066-L6066
    this.qflx_to_downhill[begc - 1:endc] = 0.0
    # B233 <- L6069-L6076
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.qflx_drain[c - 1] = 0.0
            this.qflx_surf[c - 1] = 0.0
            this.qflx_lnd2ocn[c - 1] = 0.0
    return

def col_wf_restart(this, bounds, ncid, flag):
    """L6081-L6121 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    # B001 <- L6098-L6101
    pass  # restartvar (infra stub)
    # B002 <- L6102-L6105
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.qflx_snofrz_lyr[bounds.begc - 1:bounds.endc, ((-_elm_varpar.nlevsno) + 1) - 1:0] = 0.0
    # B003 <- L6107-L6110
    pass  # restartvar (infra stub)
    # B004 <- L6111-L6114
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        this.qflx_snow_melt[bounds.begc - 1:bounds.endc] = 0.0
    # B005 <- L6116-L6119
    pass  # restartvar (infra stub)
    return ncid

def col_wf_reset(this, bounds, numf, filter):
    """L6124-L6145 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L6139-L6143
    for fc in range(1, numf + 1):
        c = filter[fc - 1]
        this.qflx_snow2topsoi[c - 1] = 0.0
        this.qflx_h2osfc2topsoi[c - 1] = 0.0
    return

def col_wf_clean(this):
    """L6148-L6154 subroutine (machine-translated)."""
    return

def col_cf_init(this, begc, endc, carbon_type):
    """L6159-L7285 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    k = 0
    l = 0
    ii = 0
    jj = 0
    vr_suffix = ''
    active = ''
    fieldname = ''
    longname = ''
    data1dptr = None
    data2dptr = None
    ctag = ''
    fc = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    # B001 <- L6184-L6184
    this.decomp_cpools_sourcesink = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B002 <- L6184-L6184
    this.decomp_cpools_sourcesink[:, :, :] = SPVAL
    # B003 <- L6185-L6185
    this.decomp_cascade_hr_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B004 <- L6185-L6185
    this.decomp_cascade_hr_vr[:, :, :] = SPVAL
    # B005 <- L6186-L6186
    this.decomp_cascade_ctransfer_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B006 <- L6186-L6186
    this.decomp_cascade_ctransfer_vr[:, :, :] = SPVAL
    # B007 <- L6187-L6187
    this.decomp_k = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B008 <- L6187-L6187
    this.decomp_k[:, :, :] = SPVAL
    # B009 <- L6188-L6188
    this.decomp_cpools_transport_tendency = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B010 <- L6188-L6188
    this.decomp_cpools_transport_tendency[:, :, :] = SPVAL
    # B011 <- L6189-L6189
    this.decomp_cpools_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B012 <- L6189-L6189
    this.decomp_cpools_yield_vr[:, :, :] = SPVAL
    # B013 <- L6190-L6190
    this.decomp_cascade_hr = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B014 <- L6190-L6190
    this.decomp_cascade_hr[:, :] = SPVAL
    # B015 <- L6191-L6191
    this.decomp_cascade_ctransfer = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B016 <- L6191-L6191
    this.decomp_cascade_ctransfer[:, :] = SPVAL
    # B017 <- L6192-L6192
    this.o_scalar = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B018 <- L6192-L6192
    this.o_scalar[:, :] = SPVAL
    # B019 <- L6193-L6193
    this.w_scalar = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B020 <- L6193-L6193
    this.w_scalar[:, :] = SPVAL
    # B021 <- L6194-L6194
    this.t_scalar = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B022 <- L6194-L6194
    this.t_scalar[:, :] = SPVAL
    # B023 <- L6195-L6195
    this.decomp_cpools_leached = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B024 <- L6195-L6195
    this.decomp_cpools_leached[:, :] = SPVAL
    # B025 <- L6196-L6196
    this.phr_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B026 <- L6196-L6196
    this.phr_vr[:, :] = SPVAL
    # B027 <- L6197-L6197
    this.fphr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevgrnd), dtype=np.float64)
    # B028 <- L6197-L6197
    this.fphr[:, :] = SPVAL
    # B029 <- L6198-L6198
    this.som_c_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L6198-L6198
    this.som_c_leached[:] = SPVAL
    # B031 <- L6199-L6199
    this.som_c_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L6199-L6199
    this.som_c_runoff[:] = SPVAL
    # B033 <- L6200-L6200
    this.phenology_c_to_litr_met_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B034 <- L6200-L6200
    this.phenology_c_to_litr_met_c[:, :] = SPVAL
    # B035 <- L6201-L6201
    this.phenology_c_to_litr_cel_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B036 <- L6201-L6201
    this.phenology_c_to_litr_cel_c[:, :] = SPVAL
    # B037 <- L6202-L6202
    this.phenology_c_to_litr_lig_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B038 <- L6202-L6202
    this.phenology_c_to_litr_lig_c[:, :] = SPVAL
    # B039 <- L6203-L6203
    this.gap_mortality_c_to_litr_met_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B040 <- L6203-L6203
    this.gap_mortality_c_to_litr_met_c[:, :] = SPVAL
    # B041 <- L6204-L6204
    this.gap_mortality_c_to_litr_cel_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B042 <- L6204-L6204
    this.gap_mortality_c_to_litr_cel_c[:, :] = SPVAL
    # B043 <- L6205-L6205
    this.gap_mortality_c_to_litr_lig_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B044 <- L6205-L6205
    this.gap_mortality_c_to_litr_lig_c[:, :] = SPVAL
    # B045 <- L6206-L6206
    this.gap_mortality_c_to_cwdc = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B046 <- L6206-L6206
    this.gap_mortality_c_to_cwdc[:, :] = SPVAL
    # B047 <- L6207-L6207
    this.m_decomp_cpools_to_fire_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B048 <- L6207-L6207
    this.m_decomp_cpools_to_fire_vr[:, :, :] = SPVAL
    # B049 <- L6208-L6208
    this.m_decomp_cpools_to_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B050 <- L6208-L6208
    this.m_decomp_cpools_to_fire[:, :] = SPVAL
    # B051 <- L6209-L6209
    this.decomp_cpools_erode = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B052 <- L6209-L6209
    this.decomp_cpools_erode[:, :] = SPVAL
    # B053 <- L6210-L6210
    this.decomp_cpools_deposit = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B054 <- L6210-L6210
    this.decomp_cpools_deposit[:, :] = SPVAL
    # B055 <- L6211-L6211
    this.decomp_cpools_yield = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B056 <- L6211-L6211
    this.decomp_cpools_yield[:, :] = SPVAL
    # B057 <- L6212-L6212
    this.m_c_to_litr_met_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B058 <- L6212-L6212
    this.m_c_to_litr_met_fire[:, :] = SPVAL
    # B059 <- L6213-L6213
    this.m_c_to_litr_cel_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B060 <- L6213-L6213
    this.m_c_to_litr_cel_fire[:, :] = SPVAL
    # B061 <- L6214-L6214
    this.m_c_to_litr_lig_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B062 <- L6214-L6214
    this.m_c_to_litr_lig_fire[:, :] = SPVAL
    # B063 <- L6215-L6215
    this.fire_mortality_c_to_cwdc = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B064 <- L6215-L6215
    this.fire_mortality_c_to_cwdc[:, :] = SPVAL
    # B065 <- L6216-L6216
    this.somc_fire = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L6216-L6216
    this.somc_fire[:] = SPVAL
    # B067 <- L6217-L6217
    this.somc_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L6217-L6217
    this.somc_erode[:] = SPVAL
    # B069 <- L6218-L6218
    this.somc_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L6218-L6218
    this.somc_deposit[:] = SPVAL
    # B071 <- L6219-L6219
    this.somc_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L6219-L6219
    this.somc_yield[:] = SPVAL
    # B073 <- L6220-L6220
    this.harvest_c_to_litr_met_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B074 <- L6220-L6220
    this.harvest_c_to_litr_met_c[:, :] = SPVAL
    # B075 <- L6221-L6221
    this.harvest_c_to_litr_cel_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B076 <- L6221-L6221
    this.harvest_c_to_litr_cel_c[:, :] = SPVAL
    # B077 <- L6222-L6222
    this.harvest_c_to_litr_lig_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B078 <- L6222-L6222
    this.harvest_c_to_litr_lig_c[:, :] = SPVAL
    # B079 <- L6223-L6223
    this.harvest_c_to_cwdc = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B080 <- L6223-L6223
    this.harvest_c_to_cwdc[:, :] = SPVAL
    # B081 <- L6224-L6224
    this.hrv_deadstemc_to_prod10c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B082 <- L6224-L6224
    this.hrv_deadstemc_to_prod10c[:] = SPVAL
    # B083 <- L6225-L6225
    this.hrv_deadstemc_to_prod100c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B084 <- L6225-L6225
    this.hrv_deadstemc_to_prod100c[:] = SPVAL
    # B085 <- L6226-L6226
    this.hrv_cropc_to_prod1c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L6226-L6226
    this.hrv_cropc_to_prod1c[:] = SPVAL
    # B087 <- L6227-L6227
    this.dwt_frootc_to_litr_met_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B088 <- L6227-L6227
    this.dwt_frootc_to_litr_met_c[:, :] = SPVAL
    # B089 <- L6228-L6228
    this.dwt_frootc_to_litr_cel_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B090 <- L6228-L6228
    this.dwt_frootc_to_litr_cel_c[:, :] = SPVAL
    # B091 <- L6229-L6229
    this.dwt_frootc_to_litr_lig_c = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B092 <- L6229-L6229
    this.dwt_frootc_to_litr_lig_c[:, :] = SPVAL
    # B093 <- L6230-L6230
    this.dwt_livecrootc_to_cwdc = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B094 <- L6230-L6230
    this.dwt_livecrootc_to_cwdc[:, :] = SPVAL
    # B095 <- L6231-L6231
    this.dwt_deadcrootc_to_cwdc = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B096 <- L6231-L6231
    this.dwt_deadcrootc_to_cwdc[:, :] = SPVAL
    # B097 <- L6232-L6232
    this.dwt_slash_cflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L6232-L6232
    this.dwt_slash_cflux[:] = SPVAL
    # B099 <- L6233-L6233
    this.dwt_conv_cflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L6233-L6233
    this.dwt_conv_cflux[:] = SPVAL
    # B101 <- L6234-L6234
    this.dwt_prod10c_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L6234-L6234
    this.dwt_prod10c_gain[:] = SPVAL
    # B103 <- L6235-L6235
    this.dwt_prod100c_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L6235-L6235
    this.dwt_prod100c_gain[:] = SPVAL
    # B105 <- L6236-L6236
    this.dwt_crop_productc_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L6236-L6236
    this.dwt_crop_productc_gain[:] = SPVAL
    # B107 <- L6237-L6237
    this.dwt_closs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L6237-L6237
    this.dwt_closs[:] = SPVAL
    # B109 <- L6238-L6238
    this.landuseflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L6238-L6238
    this.landuseflux[:] = SPVAL
    # B111 <- L6239-L6239
    this.landuptake = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L6239-L6239
    this.landuptake[:] = SPVAL
    # B113 <- L6240-L6240
    this.prod1c_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L6240-L6240
    this.prod1c_loss[:] = SPVAL
    # B115 <- L6241-L6241
    this.prod10c_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L6241-L6241
    this.prod10c_loss[:] = SPVAL
    # B117 <- L6242-L6242
    this.prod100c_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L6242-L6242
    this.prod100c_loss[:] = SPVAL
    # B119 <- L6243-L6243
    this.product_closs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B120 <- L6243-L6243
    this.product_closs[:] = SPVAL
    # B121 <- L6244-L6244
    this.hr_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B122 <- L6244-L6244
    this.hr_vr[:, :] = SPVAL
    # B123 <- L6245-L6245
    this.lithr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L6245-L6245
    this.lithr[:] = SPVAL
    # B125 <- L6246-L6246
    this.somhr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L6246-L6246
    this.somhr[:] = SPVAL
    # B127 <- L6247-L6247
    this.hr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B128 <- L6247-L6247
    this.hr[:] = SPVAL
    # B129 <- L6248-L6248
    this.sr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B130 <- L6248-L6248
    this.sr[:] = SPVAL
    # B131 <- L6249-L6249
    this.er = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B132 <- L6249-L6249
    this.er[:] = SPVAL
    # B133 <- L6250-L6250
    this.litfire = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B134 <- L6250-L6250
    this.litfire[:] = SPVAL
    # B135 <- L6251-L6251
    this.somfire = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B136 <- L6251-L6251
    this.somfire[:] = SPVAL
    # B137 <- L6252-L6252
    this.totfire = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B138 <- L6252-L6252
    this.totfire[:] = SPVAL
    # B139 <- L6253-L6253
    this.nep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B140 <- L6253-L6253
    this.nep[:] = SPVAL
    # B141 <- L6254-L6254
    this.nbp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B142 <- L6254-L6254
    this.nbp[:] = SPVAL
    # B143 <- L6255-L6255
    this.nee = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B144 <- L6255-L6255
    this.nee[:] = SPVAL
    # B145 <- L6256-L6256
    this.cinputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B146 <- L6256-L6256
    this.cinputs[:] = SPVAL
    # B147 <- L6257-L6257
    this.coutputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B148 <- L6257-L6257
    this.coutputs[:] = SPVAL
    # B149 <- L6258-L6258
    this.bgc_cpool_ext_inputs_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B150 <- L6258-L6258
    this.bgc_cpool_ext_inputs_vr[:, :, :] = SPVAL
    # B151 <- L6259-L6259
    this.bgc_cpool_ext_loss_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B152 <- L6259-L6259
    this.bgc_cpool_ext_loss_vr[:, :, :] = SPVAL
    # B153 <- L6260-L6260
    this.cwdc_hr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B154 <- L6260-L6260
    this.cwdc_hr[:] = SPVAL
    # B155 <- L6261-L6261
    this.cwdc_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B156 <- L6261-L6261
    this.cwdc_loss[:] = SPVAL
    # B157 <- L6262-L6262
    this.litterc_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B158 <- L6262-L6262
    this.litterc_loss[:] = SPVAL
    # B159 <- L6263-L6263
    this.rr = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B160 <- L6263-L6263
    this.rr[:] = SPVAL
    # B161 <- L6264-L6264
    this.rr_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B162 <- L6264-L6264
    this.rr_vr[:, :] = SPVAL
    # B163 <- L6265-L6265
    this.ar = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B164 <- L6265-L6265
    this.ar[:] = SPVAL
    # B165 <- L6266-L6266
    this.gpp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B166 <- L6266-L6266
    this.gpp[:] = SPVAL
    # B167 <- L6267-L6267
    this.npp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B168 <- L6267-L6267
    this.npp[:] = SPVAL
    # B169 <- L6268-L6268
    this.fire_closs_p2c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B170 <- L6268-L6268
    this.fire_closs_p2c[:] = SPVAL
    # B171 <- L6269-L6269
    this.fire_closs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B172 <- L6269-L6269
    this.fire_closs[:] = SPVAL
    # B173 <- L6270-L6270
    this.fire_decomp_closs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B174 <- L6270-L6270
    this.fire_decomp_closs[:] = SPVAL
    # B175 <- L6271-L6271
    this.litfall = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B176 <- L6271-L6271
    this.litfall[:] = SPVAL
    # B177 <- L6272-L6272
    this.vegfire = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B178 <- L6272-L6272
    this.vegfire[:] = SPVAL
    # B179 <- L6273-L6273
    this.wood_harvestc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B180 <- L6273-L6273
    this.wood_harvestc[:] = SPVAL
    # B181 <- L6274-L6274
    this.hrv_xsmrpool_to_atm = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B182 <- L6274-L6274
    this.hrv_xsmrpool_to_atm[:] = SPVAL
    # B183 <- L6275-L6275
    this.plant_to_litter_cflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B184 <- L6275-L6275
    this.plant_to_litter_cflux[:] = SPVAL
    # B185 <- L6276-L6276
    this.plant_to_cwd_cflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B186 <- L6276-L6276
    this.plant_to_cwd_cflux[:] = SPVAL
    # B187 <- L6277-L6277
    this.annsum_npp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B188 <- L6277-L6277
    this.annsum_npp[:] = SPVAL
    # B189 <- L6279-L6279
    this.plant_c_to_cwdc = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B190 <- L6279-L6279
    this.plant_c_to_cwdc[:] = SPVAL
    # B191 <- L6282-L6282
    this.plant_p_to_cwdp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B192 <- L6282-L6282
    this.plant_p_to_cwdp[:] = SPVAL
    # B193 <- L6284-L6284
    this.lag_npp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B194 <- L6284-L6284
    this.lag_npp[:] = SPVAL
    # B195 <- L6285-L6285
    this.externalc_to_decomp_cpools = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B196 <- L6285-L6285
    this.externalc_to_decomp_cpools[:, :, :] = SPVAL
    # B197 <- L6286-L6286
    this.externalc_to_decomp_delta = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B198 <- L6286-L6286
    this.externalc_to_decomp_delta[:] = SPVAL
    # B199 <- L6287-L6287
    this.f_co2_soil_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B200 <- L6287-L6287
    this.f_co2_soil_vr[:, :] = SPVAL
    # B201 <- L6288-L6288
    this.f_co2_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B202 <- L6288-L6288
    this.f_co2_soil[:] = SPVAL
    # B203 <- L6293-L6297
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B204 <- L6303-L7200
    if _elm_varctl.use_fates:
        if (_fstr_eq(carbon_type, 'c12')):
            this.som_c_leached[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            if (_elm_varpar.nlevdecomp_full > 1):
                this.hr_vr[begc - 1:endc, :] = SPVAL
                pass  # hist_addfld2d (infra stub)
            this.lithr[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.somhr[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.hr[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.hrv_deadstemc_to_prod10c[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.hrv_deadstemc_to_prod100c[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.nep[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.nbp[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.nee[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.product_closs[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c12')):
        if _elm_varctl.hist_wrtch4diag:
            this.fphr[begc - 1:endc, 0:_elm_varpar.nlevgrnd] = SPVAL
            pass  # hist_addfld_decomp (infra stub)
        if (not _elm_varctl.use_fates):
            this.cwdc_hr[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.cwdc_loss[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
        this.lithr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litterc_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somhr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somhr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somc_fire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somc_erode[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somc_deposit[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somc_yield[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.decomp_cpools_erode[begc - 1:endc, :] = SPVAL
        this.decomp_cpools_deposit[begc - 1:endc, :] = SPVAL
        this.decomp_cpools_yield[begc - 1:endc, :] = SPVAL
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[k - 1]:
                data1dptr = this.decomp_cpools_erode[:, k - 1]  # ptr alias (view)
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'C_ERO')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C detachment')
                pass  # hist_addfld1d (infra stub)
                data1dptr = this.decomp_cpools_deposit[:, k - 1]  # ptr alias (view)
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'C_DEP')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C hillslope redeposition')
                pass  # hist_addfld1d (infra stub)
                data1dptr = this.decomp_cpools_yield[:, k - 1]  # ptr alias (view)
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'C_YLD')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C erosional loss to inland waters')
                pass  # hist_addfld1d (infra stub)
        this.m_decomp_cpools_to_fire[begc - 1:endc, :] = SPVAL
        this.m_decomp_cpools_to_fire_vr[begc - 1:endc, :, :] = SPVAL
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_cndecompcascadecontype.decomp_cascade_con.is_litter[k - 1] or ((_cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1] and ((not _elm_varctl.use_fates))))):
                data1dptr = this.m_decomp_cpools_to_fire[:, k - 1]  # ptr alias (view)
                fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE')
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C fire loss')
                pass  # hist_addfld1d (infra stub)
                if (_elm_varpar.nlevdecomp_full > 1):
                    data2dptr = this.m_decomp_cpools_to_fire_vr[:, :, k - 1]  # ptr alias (view)
                    fieldname = ((('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE') + _f_trim(vr_suffix))
                    longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C fire loss')
                    pass  # hist_addfld_decomp (infra stub)
            data2dptr = this.decomp_k[:, :, k - 1]  # ptr alias (view)
            fieldname = ('K_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]))
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' potential loss coefficient')
            pass  # hist_addfld_decomp (infra stub)
        if (not _tracer_varcon.is_active_betr_bgc):
            this.decomp_cascade_hr[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_hr_vr[begc - 1:endc, :, :] = SPVAL
            this.decomp_cascade_ctransfer[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_ctransfer_vr[begc - 1:endc, :, :] = SPVAL
            for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                    data1dptr = this.decomp_cascade_hr[:, l - 1]  # ptr alias (view)
                    ii = 0
                    for jj in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                        if (_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[jj - 1] == _cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1]):
                            ii = (ii + 1)
                    if (ii == 1):
                        fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + '_HR')
                    else:
                        fieldname = ((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + '_HR_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]))
                    longname = ('Het. Resp. from ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                    pass  # hist_addfld1d (infra stub)
                if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                    data1dptr = this.decomp_cascade_ctransfer[:, l - 1]  # ptr alias (view)
                    fieldname = (((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'C_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'C')
                    longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' C to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' C')
                    pass  # hist_addfld1d (infra stub)
                if (_elm_varpar.nlevdecomp_full > 1):
                    if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                        data2dptr = this.decomp_cascade_hr_vr[:, :, l - 1]  # ptr alias (view)
                        ii = 0
                        for jj in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                            if (_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[jj - 1] == _cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1]):
                                ii = (ii + 1)
                        if (ii == 1):
                            fieldname = ((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + '_HR') + _f_trim(vr_suffix))
                        else:
                            fieldname = (((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + '_HR_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + _f_trim(vr_suffix))
                        longname = ('Het. Resp. from ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                        pass  # hist_addfld_decomp (infra stub)
                    if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                        data2dptr = this.decomp_cascade_ctransfer_vr[:, :, l - 1]  # ptr alias (view)
                        fieldname = ((((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'C_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'C') + _f_trim(vr_suffix))
                        longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' C to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' C')
                        pass  # hist_addfld_decomp (infra stub)
            this.decomp_cpools_leached[begc - 1:endc, :] = SPVAL
            this.decomp_cpools_transport_tendency[begc - 1:endc, :, :] = SPVAL
            for k in range(1, _elm_varpar.ndecomp_pools + 1):
                if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1]):
                    data1dptr = this.decomp_cpools_leached[:, k - 1]  # ptr alias (view)
                    fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_LEACHING')
                    longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C leaching loss')
                    pass  # hist_addfld1d (infra stub)
                    data2dptr = this.decomp_cpools_transport_tendency[:, :, k - 1]  # ptr alias (view)
                    fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'C_TNDNCY_VERT_TRANSPORT')
                    longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' C tendency due to vertical transport')
                    pass  # hist_addfld_decomp (infra stub)
        this.t_scalar[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.w_scalar[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.o_scalar[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.som_c_leached[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.lithr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somhr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            this.hr_vr[begc - 1:endc, :] = SPVAL
            pass  # hist_addfld2d (infra stub)
            this.f_co2_soil_vr[begc - 1:endc, :] = SPVAL
            pass  # hist_addfld2d (infra stub)
        this.hr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_co2_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.sr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.er[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nep[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nbp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nee[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_decomp_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_slash_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_crop_productc_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod1c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_frootc_to_litr_met_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_cel_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_lig_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_livecrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_deadcrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.product_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.landuseflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.landuptake[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.annsum_npp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        if (not _elm_varctl.use_fates):
            this.plant_c_to_cwdc[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
            this.plant_p_to_cwdp[begc - 1:endc] = SPVAL
            pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c13')):
        this.m_decomp_cpools_to_fire[begc - 1:endc, :] = SPVAL
        this.m_decomp_cpools_to_fire_vr[begc - 1:endc, :, :] = SPVAL
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_cndecompcascadecontype.decomp_cascade_con.is_litter[k - 1] or ((_cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1] and ((not _elm_varctl.use_fates))))):
                data1dptr = this.m_decomp_cpools_to_fire[:, k - 1]  # ptr alias (view)
                fieldname = (('C13_M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE')
                longname = (('C13 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1])) + ' C fire loss')
                pass  # hist_addfld1d (infra stub)
                if (_elm_varpar.nlevdecomp_full > 1):
                    data2dptr = this.m_decomp_cpools_to_fire_vr[:, :, k - 1]  # ptr alias (view)
                    fieldname = ((('C13_M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE') + _f_trim(vr_suffix))
                    longname = (('C13 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1])) + ' C fire loss')
                    pass  # hist_addfld_decomp (infra stub)
        if (not _tracer_varcon.is_active_betr_bgc):
            this.decomp_cascade_hr[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_hr_vr[begc - 1:endc, :, :] = SPVAL
            this.decomp_cascade_ctransfer[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_ctransfer_vr[begc - 1:endc, :, :] = SPVAL
            for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                    data2dptr = this.decomp_cascade_hr_vr[:, :, l - 1]  # ptr alias (view)
                    ii = 0
                    for jj in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                        if (_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[jj - 1] == _cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1]):
                            ii = (ii + 1)
                    if (ii == 1):
                        fieldname = ((('C13_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + '_HR') + _f_trim(vr_suffix))
                    else:
                        fieldname = (((('C13_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + '_HR_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + _f_trim(vr_suffix))
                    longname = ('C13 Het. Resp. from ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                    pass  # hist_addfld_decomp (infra stub)
                if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                    data2dptr = this.decomp_cascade_ctransfer_vr[:, :, l - 1]  # ptr alias (view)
                    fieldname = ((((('C13_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'C_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'C') + _f_trim(vr_suffix))
                    longname = (((('C13 decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' C to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' C')
                    pass  # hist_addfld_decomp (infra stub)
        this.lithr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somhr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.hr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.sr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.er[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nep[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nee[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_slash_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_crop_productc_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod1c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_frootc_to_litr_met_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_cel_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_lig_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_livecrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_deadcrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.product_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    elif (_fstr_eq(carbon_type, 'c14')):
        this.m_decomp_cpools_to_fire[begc - 1:endc, :] = SPVAL
        this.m_decomp_cpools_to_fire_vr[begc - 1:endc, :, :] = SPVAL
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if (_cndecompcascadecontype.decomp_cascade_con.is_litter[k - 1] or ((_cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1] and ((not _elm_varctl.use_fates))))):
                data1dptr = this.m_decomp_cpools_to_fire[:, k - 1]  # ptr alias (view)
                fieldname = (('C14_M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE')
                longname = (('C14 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1])) + ' C fire loss')
                pass  # hist_addfld1d (infra stub)
                if (_elm_varpar.nlevdecomp_full > 1):
                    data2dptr = this.m_decomp_cpools_to_fire_vr[:, :, k - 1]  # ptr alias (view)
                    fieldname = ((('C14_M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'C_TO_FIRE') + _f_trim(vr_suffix))
                    longname = (('C14 ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1])) + ' C fire loss')
                    pass  # hist_addfld_decomp (infra stub)
        if (not _tracer_varcon.is_active_betr_bgc):
            this.decomp_cascade_hr[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_hr_vr[begc - 1:endc, :, :] = SPVAL
            this.decomp_cascade_ctransfer[begc - 1:endc, :] = SPVAL
            this.decomp_cascade_ctransfer_vr[begc - 1:endc, :, :] = SPVAL
            for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                    data2dptr = this.decomp_cascade_hr_vr[:, :, l - 1]  # ptr alias (view)
                    ii = 0
                    for jj in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
                        if (_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[jj - 1] == _cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1]):
                            ii = (ii + 1)
                    if (ii == 1):
                        fieldname = ((('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + '_HR') + _f_trim(vr_suffix))
                    else:
                        fieldname = (((('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + '_HR_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + _f_trim(vr_suffix))
                    longname = ('C14 Het. Resp. from ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                    pass  # hist_addfld_decomp (infra stub)
                if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                    data2dptr = this.decomp_cascade_ctransfer_vr[:, :, l - 1]  # ptr alias (view)
                    fieldname = ((((('C14_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'C_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'C') + _f_trim(vr_suffix))
                    longname = (((('C14 decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' C to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' C')
                    pass  # hist_addfld_decomp (infra stub)
        this.lithr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somhr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.hr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.sr[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.er[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.litfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.somfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.totfire[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nep[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nee[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fire_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_slash_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_conv_cflux[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod10c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod10c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_prod100c_gain[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod100c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.prod1c_loss[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.dwt_frootc_to_litr_met_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_cel_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_frootc_to_litr_lig_c[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_livecrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_deadcrootc_to_cwdc[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.dwt_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.product_closs[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B205 <- L7203-L7203
    ctag = _elm_varctl.get_carbontag(carbon_type)
    # B206 <- L7204-L7220
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        this.bgc_cpool_ext_inputs_vr[begc - 1:endc, :, k - 1] = SPVAL
        data2dptr = this.bgc_cpool_ext_inputs_vr[:, :, k - 1]  # ptr alias (view)
        fieldname = (((('BGC_' + _f_trim(ctag)) + 'POOL_EINPUT_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + '_vr')
        longname = ((_f_trim(ctag) + ' input to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]))
        pass  # hist_addfld_decomp (infra stub)
        this.bgc_cpool_ext_loss_vr[begc - 1:endc, :, k - 1] = SPVAL
        data2dptr = this.bgc_cpool_ext_loss_vr[:, :, k - 1]  # ptr alias (view)
        fieldname = (((('BGC_' + _f_trim(ctag)) + 'POOL_ELOSS_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + '_vr')
        longname = ((_f_trim(ctag) + ' loss of ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]))
        pass  # hist_addfld_decomp (infra stub)
    # B207 <- L7226-L7263
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            this.annsum_npp[c - 1] = SPVAL
        this.fphr[c - 1, (_elm_varpar.nlevdecomp + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.fphr[c - 1, (_elm_varpar.nlevdecomp + 1) - 1:_elm_varpar.nlevgrnd] = 0.0
        elif (_columntype.col_pp.is_lake[c - 1] and _ch4varcon.allowlakeprod):
            this.fphr[c - 1, :] = SPVAL
        else:
            this.fphr[c - 1, :] = SPVAL
        if (_columntype.col_pp.is_soil[c - 1] or _columntype.col_pp.is_crop[c - 1]):
            this.dwt_conv_cflux[c - 1] = 0.0
            this.dwt_prod10c_gain[c - 1] = 0.0
            this.dwt_prod100c_gain[c - 1] = 0.0
            this.dwt_crop_productc_gain[c - 1] = 0.0
            this.prod1c_loss[c - 1] = 0.0
            this.prod10c_loss[c - 1] = 0.0
            this.prod100c_loss[c - 1] = 0.0
            this.dwt_slash_cflux[c - 1] = 0.0
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                this.dwt_frootc_to_litr_met_c[c - 1, j - 1] = 0.0
                this.dwt_frootc_to_litr_cel_c[c - 1, j - 1] = 0.0
                this.dwt_frootc_to_litr_lig_c[c - 1, j - 1] = 0.0
                this.dwt_livecrootc_to_cwdc[c - 1, j - 1] = 0.0
                this.dwt_deadcrootc_to_cwdc[c - 1, j - 1] = 0.0
            this.dwt_closs[c - 1] = 0.0
            this.annsum_npp[c - 1] = 0.0
    # B208 <- L7266-L7266
    num_special_col = 0
    # B209 <- L7267-L7273
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
    # B210 <- L7275-L7281
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.dwt_closs[c - 1] = 0.0
        this.landuseflux[c - 1] = 0.0
        this.landuptake[c - 1] = 0.0
    # B211 <- L7283-L7283 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B211
    return

def col_cf_restart(this, bounds, ncid, flag):
    """L7288-L7361 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    j = 0
    c = 0
    readvar = False
    k = 0
    ptr2d = None
    ptr1d = None
    varname = ''
    # B001 <- L7310-L7316
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.t_scalar  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B002 <- L7324-L7327
    pass  # restartvar (infra stub)
    # B003 <- L7329-L7332
    pass  # restartvar (infra stub)
    # B004 <- L7337-L7359
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'external_c')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.externalc_to_decomp_cpools[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.externalc_to_decomp_cpools[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                this.externalc_to_decomp_cpools[:, :, k - 1] = 0.0
    return ncid

def col_cf_summary(this, bounds, num_soilc, filter_soilc, isotope):
    """L7364-L7768 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    nfixlags = 0.0
    dtime = 0.0
    c = 0
    p = 0
    j = 0
    k = 0
    l = 0
    fc = 0
    maxdepth = 0.0
    nlev = 0
    # B001 <- L7384-L7766
    is_litter = _cndecompcascadecontype.decomp_cascade_con.is_litter
    is_soil = _cndecompcascadecontype.decomp_cascade_con.is_soil
    is_cwd = _cndecompcascadecontype.decomp_cascade_con.is_cwd
    if (_fstr_eq(_f_trim(isotope), 'bulk')):
        if ((nfix_timeconst > 0.0) and (nfix_timeconst < F_500P)):
            dtime = _elm_time_manager.get_step_size()
            nfixlags = (nfix_timeconst * SECSPDAY)
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                if (this.lag_npp[c - 1] != SPVAL):
                    this.lag_npp[c - 1] = ((this.lag_npp[c - 1] * math.exp((-(dtime / nfixlags)))) + (this.npp[c - 1] * ((1.0 - math.exp((-(dtime / nfixlags)))))))
                else:
                    this.lag_npp[c - 1] = this.npp[c - 1]
    nlev = _elm_varpar.nlevdecomp
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        nlev = _elm_varpar.nlevdecomp_full
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.cwdc_loss[c - 1] = 0.0
        this.som_c_leached[c - 1] = 0.0
        this.somc_erode[c - 1] = 0.0
        this.somc_deposit[c - 1] = 0.0
        this.somc_yield[c - 1] = 0.0
    if (((not _tracer_varcon.is_active_betr_bgc)) and ((not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))))):
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            for j in range(1, nlev + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cascade_ctransfer[c - 1, k - 1] = (this.decomp_cascade_ctransfer[c - 1, k - 1] + (this.decomp_cascade_ctransfer_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.hr[c - 1] = (this.lithr[c - 1] + this.somhr[c - 1])
    elif _tracer_varcon.is_active_betr_bgc:
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.hr[c - 1] = _mathfuncmod.dot_sum(this.hr_vr[c - 1, 0:_elm_varpar.nlevdecomp], _elm_varcon.dzsoi_decomp(slice((1) - 1, _elm_varpar.nlevdecomp)))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.somhr[c - 1] = 0.0
        this.lithr[c - 1] = 0.0
        this.decomp_cascade_hr[c - 1, 0:_elm_varpar.ndecomp_cascade_transitions] = 0.0
        if (not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
            this.hr_vr[c - 1, 0:_elm_varpar.nlevdecomp] = 0.0
    for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.decomp_cascade_hr[c - 1, k - 1] = (this.decomp_cascade_hr[c - 1, k - 1] + (this.decomp_cascade_hr_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
    for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        if (is_litter[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1] or is_cwd[(_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1]) - 1]):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.lithr[c - 1] = (this.lithr[c - 1] + this.decomp_cascade_hr[c - 1, k - 1])
    for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        if is_soil[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.somhr[c - 1] = (this.somhr[c - 1] + this.decomp_cascade_hr[c - 1, k - 1])
    for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.hr_vr[c - 1, j - 1] = (this.hr_vr[c - 1, j - 1] + this.decomp_cascade_hr_vr[c - 1, j - 1, k - 1])
    if (_elm_varctl.use_elm_interface and ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        col_cf_summary_pf(this, bounds, num_soilc, filter_soilc)
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.sr[c - 1] = (this.rr[c - 1] + this.hr[c - 1])
        this.er[c - 1] = (this.ar[c - 1] + this.hr[c - 1])
        this.litfire[c - 1] = 0.0
        this.product_closs[c - 1] = ((this.prod10c_loss[c - 1] + this.prod100c_loss[c - 1]) + this.prod1c_loss[c - 1])
        this.somfire[c - 1] = 0.0
        this.totfire[c - 1] = ((this.litfire[c - 1] + this.somfire[c - 1]) + this.vegfire[c - 1])
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, nlev + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.m_decomp_cpools_to_fire[c - 1, l - 1] = (this.m_decomp_cpools_to_fire[c - 1, l - 1] + (this.m_decomp_cpools_to_fire_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    if _elm_varctl.ero_ccycle:
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, nlev + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cpools_yield[c - 1, l - 1] = (this.decomp_cpools_yield[c - 1, l - 1] + (this.decomp_cpools_yield_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.fire_closs[c - 1] = this.fire_closs_p2c[c - 1]
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            this.fire_closs[c - 1] = (this.fire_closs[c - 1] + this.m_decomp_cpools_to_fire[c - 1, l - 1])
        this.dwt_closs[c - 1] = this.dwt_conv_cflux[c - 1]
        this.nep[c - 1] = (this.gpp[c - 1] - this.er[c - 1])
        this.nbp[c - 1] = (((this.nep[c - 1] - this.fire_closs[c - 1]) - this.dwt_closs[c - 1]) - this.product_closs[c - 1])
        this.nee[c - 1] = (((((-this.nep[c - 1]) + this.fire_closs[c - 1]) + this.dwt_closs[c - 1]) + this.product_closs[c - 1]) + this.hrv_xsmrpool_to_atm[c - 1])
        this.landuseflux[c - 1] = (this.dwt_closs[c - 1] + this.product_closs[c - 1])
        this.landuptake[c - 1] = (this.nee[c - 1] - this.landuseflux[c - 1])
    if _elm_varctl.ero_ccycle:
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if is_soil[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.somc_erode[c - 1] = (this.somc_erode[c - 1] + this.decomp_cpools_erode[c - 1, l - 1])
                    this.somc_deposit[c - 1] = (this.somc_deposit[c - 1] + this.decomp_cpools_deposit[c - 1, l - 1])
                    this.somc_yield[c - 1] = (this.somc_yield[c - 1] + this.decomp_cpools_yield[c - 1, l - 1])
    if (not _tracer_varcon.is_active_betr_bgc):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.cwdc_hr[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if is_cwd[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.cwdc_loss[c - 1] = (this.cwdc_loss[c - 1] + this.m_decomp_cpools_to_fire[c - 1, l - 1])
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            if is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.cwdc_loss[c - 1] = (this.cwdc_loss[c - 1] + this.decomp_cascade_ctransfer[c - 1, k - 1])
        if (not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.litterc_loss[c - 1] = this.lithr[c - 1]
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            if is_litter[l - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.litterc_loss[c - 1] = (this.litterc_loss[c - 1] + this.m_decomp_cpools_to_fire[c - 1, l - 1])
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            if is_litter[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.litterc_loss[c - 1] = (this.litterc_loss[c - 1] + this.decomp_cascade_ctransfer[c - 1, k - 1])
        if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
            for l in range(1, _elm_varpar.ndecomp_pools + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cpools_leached[c - 1, l - 1] = 0.0
                if (l != _elm_varpar.i_cwd):
                    for j in range(1, nlev + 1):
                        for fc in range(1, num_soilc + 1):
                            c = filter_soilc[fc - 1]
                            this.decomp_cpools_leached[c - 1, l - 1] = (this.decomp_cpools_leached[c - 1, l - 1] + (this.decomp_cpools_transport_tendency[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.som_c_leached[c - 1] = (this.som_c_leached[c - 1] + this.decomp_cpools_leached[c - 1, l - 1])
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.plant_to_litter_cflux[c - 1] = 0.0
        this.plant_to_cwd_cflux[c - 1] = 0.0
        for j in range(1, nlev + 1):
            this.plant_to_litter_cflux[c - 1] = (((((((((this.plant_to_litter_cflux[c - 1] + (this.phenology_c_to_litr_met_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_c_to_litr_cel_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_c_to_litr_lig_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_c_to_litr_met_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_c_to_litr_cel_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_c_to_litr_lig_c[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_c_to_litr_met_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_c_to_litr_cel_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_c_to_litr_lig_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.plant_to_cwd_cflux[c - 1] = ((this.plant_to_cwd_cflux[c - 1] + (this.gap_mortality_c_to_cwdc[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.fire_mortality_c_to_cwdc[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    return

def col_cf_summary_for_ch4(this, bounds, num_soilc, filter_soilc):
    """L7771-L7862 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    j = 0
    k = 0
    l = 0
    # B001 <- L7788-L7860
    is_litter = _cndecompcascadecontype.decomp_cascade_con.is_litter
    is_soil = _cndecompcascadecontype.decomp_cascade_con.is_soil
    is_cwd = _cndecompcascadecontype.decomp_cascade_con.is_cwd
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.somhr[c - 1] = 0.0
        this.lithr[c - 1] = 0.0
        this.decomp_cascade_hr[c - 1, 0:_elm_varpar.ndecomp_cascade_transitions] = 0.0
        if (not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
            this.hr_vr[c - 1, 0:_elm_varpar.nlevdecomp] = 0.0
    if (((not _tracer_varcon.is_active_betr_bgc)) and ((not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))))):
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cascade_hr[c - 1, k - 1] = (this.decomp_cascade_hr[c - 1, k - 1] + (this.decomp_cascade_hr_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            if (is_litter[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1] or is_cwd[(_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1]) - 1]):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.lithr[c - 1] = (this.lithr[c - 1] + this.decomp_cascade_hr[c - 1, k - 1])
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            if is_soil[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[k - 1] - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.somhr[c - 1] = (this.somhr[c - 1] + this.decomp_cascade_hr[c - 1, k - 1])
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.hr_vr[c - 1, j - 1] = (this.hr_vr[c - 1, j - 1] + this.decomp_cascade_hr_vr[c - 1, j - 1, k - 1])
    return

def col_cf_setvalues(this, num_column, filter_column, value_column):
    """L7865-L8015 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    l = 0
    # B001 <- L7878-L7903
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.phenology_c_to_litr_met_c[i - 1, j - 1] = value_column
            this.phenology_c_to_litr_cel_c[i - 1, j - 1] = value_column
            this.phenology_c_to_litr_lig_c[i - 1, j - 1] = value_column
            this.gap_mortality_c_to_litr_met_c[i - 1, j - 1] = value_column
            this.gap_mortality_c_to_litr_cel_c[i - 1, j - 1] = value_column
            this.gap_mortality_c_to_litr_lig_c[i - 1, j - 1] = value_column
            this.gap_mortality_c_to_cwdc[i - 1, j - 1] = value_column
            this.fire_mortality_c_to_cwdc[i - 1, j - 1] = value_column
            this.m_c_to_litr_met_fire[i - 1, j - 1] = value_column
            this.m_c_to_litr_cel_fire[i - 1, j - 1] = value_column
            this.m_c_to_litr_lig_fire[i - 1, j - 1] = value_column
            this.harvest_c_to_litr_met_c[i - 1, j - 1] = value_column
            this.harvest_c_to_litr_cel_c[i - 1, j - 1] = value_column
            this.harvest_c_to_litr_lig_c[i - 1, j - 1] = value_column
            this.harvest_c_to_cwdc[i - 1, j - 1] = value_column
            this.hr_vr[i - 1, j - 1] = value_column
    # B002 <- L7904-L7909
    for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_cascade_ctransfer[i - 1, l - 1] = value_column
    # B003 <- L7910-L7915
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.f_co2_soil_vr[i - 1, j - 1] = value_column
    # B004 <- L7917-L7925
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.decomp_cpools_sourcesink[i - 1, j - 1, k - 1] = value_column
                this.decomp_cpools_transport_tendency[i - 1, j - 1, k - 1] = value_column
    # B005 <- L7928-L7942
    if ((_tim.nstep_mod == 0) or _elm_time_manager.is_first_restart_step()):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                for fi in range(1, num_column + 1):
                    i = filter_column[fi - 1]
                    this.externalc_to_decomp_cpools[i - 1, j - 1, k - 1] = value_column
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.f_co2_soil[i - 1] = value_column
            this.externalc_to_decomp_delta[i - 1] = value_column
    # B006 <- L7944-L7950
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_cpools_yield[i - 1, k - 1] = value_column
            this.m_decomp_cpools_to_fire[i - 1, k - 1] = value_column
    # B007 <- L7952-L7986
    for fi in range(1, num_column + 1):
        i = filter_column[fi - 1]
        this.hrv_deadstemc_to_prod10c[i - 1] = value_column
        this.hrv_deadstemc_to_prod100c[i - 1] = value_column
        this.hrv_cropc_to_prod1c[i - 1] = value_column
        this.prod1c_loss[i - 1] = value_column
        this.prod10c_loss[i - 1] = value_column
        this.prod100c_loss[i - 1] = value_column
        this.er[i - 1] = value_column
        this.som_c_leached[i - 1] = value_column
        this.somc_yield[i - 1] = value_column
        this.somhr[i - 1] = value_column
        this.lithr[i - 1] = value_column
        this.hr[i - 1] = value_column
        this.cinputs[i - 1] = value_column
        this.coutputs[i - 1] = value_column
        this.cwdc_hr[i - 1] = value_column
        this.litterc_loss[i - 1] = value_column
        this.nee[i - 1] = value_column
        this.er[i - 1] = value_column
        this.som_c_leached[i - 1] = value_column
        this.rr[i - 1] = value_column
        this.ar[i - 1] = value_column
        this.gpp[i - 1] = value_column
        this.npp[i - 1] = value_column
        this.fire_closs[i - 1] = value_column
        this.litfall[i - 1] = value_column
        this.vegfire[i - 1] = value_column
        this.wood_harvestc[i - 1] = value_column
        this.hrv_xsmrpool_to_atm[i - 1] = value_column
    # B008 <- L7988-L8004
    if _elm_varctl.use_crop:
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.somc_fire[i - 1] = value_column
            this.product_closs[i - 1] = value_column
            this.sr[i - 1] = value_column
            this.litfire[i - 1] = value_column
            this.somfire[i - 1] = value_column
            this.totfire[i - 1] = value_column
            this.nep[i - 1] = value_column
            this.nbp[i - 1] = value_column
            this.cwdc_loss[i - 1] = value_column
            this.somc_erode[i - 1] = value_column
            this.somc_deposit[i - 1] = value_column
            this.somc_yield[i - 1] = value_column
    # B009 <- L8006-L8013
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_cpools_leached[i - 1, k - 1] = value_column
            this.decomp_cpools_erode[i - 1, k - 1] = value_column
            this.decomp_cpools_deposit[i - 1, k - 1] = value_column
    return

def col_cf_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L8017-L8059 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    j = 0
    k = 0
    # B001 <- L8034-L8034
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L8036-L8047
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.gpp[c - 1] = 0.0
        this.ar[c - 1] = 0.0
        this.npp[c - 1] = 0.0
        this.vegfire[c - 1] = 0.0
        this.wood_harvestc[c - 1] = 0.0
        this.fire_closs_p2c[c - 1] = 0.0
        this.hrv_xsmrpool_to_atm[c - 1] = 0.0
    # B003 <- L8049-L8056
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.m_decomp_cpools_to_fire_vr[c - 1, j - 1, k - 1] = 0.0
    return

def col_cf_zero_forfates_veg_rr(this, bounds, num_soilc, filter_soilc):
    """L8061-L8087 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L8078-L8078
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L8080-L8084
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.rr[c - 1] = 0.0
    return

def col_cf_zerodwt(this, bounds):
    """L8092-L8126 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    # B001 <- L8108-L8114
    for c in range(bounds.begc, bounds.endc + 1):
        this.dwt_conv_cflux[c - 1] = 0.0
        this.dwt_prod10c_gain[c - 1] = 0.0
        this.dwt_prod100c_gain[c - 1] = 0.0
        this.dwt_crop_productc_gain[c - 1] = 0.0
        this.dwt_slash_cflux[c - 1] = 0.0
    # B002 <- L8116-L8124
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for c in range(bounds.begc, bounds.endc + 1):
            this.dwt_frootc_to_litr_met_c[c - 1, j - 1] = 0.0
            this.dwt_frootc_to_litr_cel_c[c - 1, j - 1] = 0.0
            this.dwt_frootc_to_litr_lig_c[c - 1, j - 1] = 0.0
            this.dwt_livecrootc_to_cwdc[c - 1, j - 1] = 0.0
            this.dwt_deadcrootc_to_cwdc[c - 1, j - 1] = 0.0
    return

def col_cf_summary_pf(this, bounds, num_soilc, filter_soilc):
    """L8129-L8304 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    dtime = 0.0
    c = 0
    j = 0
    l = 0
    fc = 0
    # B001 <- L8151-L8302
    is_litter = _cndecompcascadecontype.decomp_cascade_con.is_litter
    is_soil = _cndecompcascadecontype.decomp_cascade_con.is_soil
    is_cwd = _cndecompcascadecontype.decomp_cascade_con.is_cwd
    dtime = _elm_time_manager.get_step_size()
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.hr[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            this.hr[c - 1] = (this.hr[c - 1] + (this.hr_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.f_co2_soil[c - 1] = 0.0
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.f_co2_soil[c - 1] = (this.f_co2_soil[c - 1] + (this.f_co2_soil_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.cwdc_hr[c - 1] = 0.0
        this.cwdc_loss[c - 1] = 0.0
        this.litterc_loss[c - 1] = 0.0
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        if is_cwd[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                    this.cwdc_loss[c - 1] = (this.cwdc_loss[c - 1] + (this.decomp_cpools_sourcesink[c - 1, j - 1, l - 1] / dtime))
        if is_litter[l - 1]:
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                    this.litterc_loss[c - 1] = (this.litterc_loss[c - 1] + (this.decomp_cpools_sourcesink[c - 1, j - 1, l - 1] / dtime))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externalc_to_decomp_delta[c - 1] = 0.0
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                this.externalc_to_decomp_delta[c - 1] = (this.externalc_to_decomp_delta[c - 1] + (this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externalc_to_decomp_cpools[c - 1, 0:_elm_varpar.nlevdecomp_full, 0:_elm_varpar.ndecomp_pools] = 0.0
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                if (l == _elm_varpar.i_met_lit):
                    this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] = (((((this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] + this.phenology_c_to_litr_met_c[c - 1, j - 1]) + this.dwt_frootc_to_litr_met_c[c - 1, j - 1]) + this.gap_mortality_c_to_litr_met_c[c - 1, j - 1]) + this.harvest_c_to_litr_met_c[c - 1, j - 1]) + this.m_c_to_litr_met_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_cel_lit):
                    this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] = (((((this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] + this.phenology_c_to_litr_cel_c[c - 1, j - 1]) + this.dwt_frootc_to_litr_cel_c[c - 1, j - 1]) + this.gap_mortality_c_to_litr_cel_c[c - 1, j - 1]) + this.harvest_c_to_litr_cel_c[c - 1, j - 1]) + this.m_c_to_litr_cel_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_lig_lit):
                    this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] = (((((this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] + this.phenology_c_to_litr_lig_c[c - 1, j - 1]) + this.dwt_frootc_to_litr_lig_c[c - 1, j - 1]) + this.gap_mortality_c_to_litr_lig_c[c - 1, j - 1]) + this.harvest_c_to_litr_lig_c[c - 1, j - 1]) + this.m_c_to_litr_lig_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_cwd):
                    this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] = (((((this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] + this.dwt_livecrootc_to_cwdc[c - 1, j - 1]) + this.dwt_deadcrootc_to_cwdc[c - 1, j - 1]) + this.gap_mortality_c_to_cwdc[c - 1, j - 1]) + this.harvest_c_to_cwdc[c - 1, j - 1]) + this.fire_mortality_c_to_cwdc[c - 1, j - 1])
                this.externalc_to_decomp_delta[c - 1] = (this.externalc_to_decomp_delta[c - 1] - (this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                if (abs(this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1]) <= F_1PEM20):
                    this.externalc_to_decomp_cpools[c - 1, j - 1, l - 1] = 0.0
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externalc_to_decomp_delta[c - 1] = (-this.externalc_to_decomp_delta[c - 1])
    return

def col_cf_clean(this):
    """L8307-L8313 subroutine (machine-translated)."""
    return

def col_nf_init(this, begc, endc):
    """L8318-L9374 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    k = 0
    l = 0
    active = ''
    fieldname = ''
    longname = ''
    vr_suffix = ''
    data2dptr = None
    data1dptr = None
    c = 0
    fc = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    # B001 <- L8340-L8340
    this.ndep_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B002 <- L8340-L8340
    this.ndep_to_sminn[:] = SPVAL
    # B003 <- L8341-L8341
    this.ndep_to_sminn_nh3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B004 <- L8341-L8341
    this.ndep_to_sminn_nh3[:] = SPVAL
    # B005 <- L8342-L8342
    this.ndep_to_sminn_no3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L8342-L8342
    this.ndep_to_sminn_no3[:] = SPVAL
    # B007 <- L8343-L8343
    this.nfix_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L8343-L8343
    this.nfix_to_sminn[:] = SPVAL
    # B009 <- L8344-L8344
    this.nfix_to_ecosysn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L8344-L8344
    this.nfix_to_ecosysn[:] = SPVAL
    # B011 <- L8346-L8346
    this.fert_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L8346-L8346
    this.fert_to_sminn[:] = SPVAL
    # B013 <- L8347-L8347
    this.soyfixn_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B014 <- L8347-L8347
    this.soyfixn_to_sminn[:] = SPVAL
    # B015 <- L8348-L8348
    this.hrv_deadstemn_to_prod10n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L8348-L8348
    this.hrv_deadstemn_to_prod10n[:] = SPVAL
    # B017 <- L8349-L8349
    this.hrv_deadstemn_to_prod100n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L8349-L8349
    this.hrv_deadstemn_to_prod100n[:] = SPVAL
    # B019 <- L8350-L8350
    this.hrv_cropn_to_prod1n = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L8350-L8350
    this.hrv_cropn_to_prod1n[:] = SPVAL
    # B021 <- L8351-L8351
    this.sminn_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L8351-L8351
    this.sminn_to_plant[:] = SPVAL
    # B023 <- L8352-L8352
    this.potential_immob = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L8352-L8352
    this.potential_immob[:] = SPVAL
    # B025 <- L8353-L8353
    this.actual_immob = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L8353-L8353
    this.actual_immob[:] = SPVAL
    # B027 <- L8354-L8354
    this.gross_nmin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L8354-L8354
    this.gross_nmin[:] = SPVAL
    # B029 <- L8355-L8355
    this.net_nmin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L8355-L8355
    this.net_nmin[:] = SPVAL
    # B031 <- L8356-L8356
    this.denit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L8356-L8356
    this.denit[:] = SPVAL
    # B033 <- L8357-L8357
    this.supplement_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L8357-L8357
    this.supplement_to_sminn[:] = SPVAL
    # B035 <- L8358-L8358
    this.prod1n_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L8358-L8358
    this.prod1n_loss[:] = SPVAL
    # B037 <- L8359-L8359
    this.prod10n_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L8359-L8359
    this.prod10n_loss[:] = SPVAL
    # B039 <- L8360-L8360
    this.prod100n_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L8360-L8360
    this.prod100n_loss[:] = SPVAL
    # B041 <- L8361-L8361
    this.product_nloss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L8361-L8361
    this.product_nloss[:] = SPVAL
    # B043 <- L8362-L8362
    this.ninputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L8362-L8362
    this.ninputs[:] = SPVAL
    # B045 <- L8363-L8363
    this.noutputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L8363-L8363
    this.noutputs[:] = SPVAL
    # B047 <- L8364-L8364
    this.fire_nloss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L8364-L8364
    this.fire_nloss[:] = SPVAL
    # B049 <- L8365-L8365
    this.fire_decomp_nloss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L8365-L8365
    this.fire_decomp_nloss[:] = SPVAL
    # B051 <- L8366-L8366
    this.fire_nloss_p2c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L8366-L8366
    this.fire_nloss_p2c[:] = SPVAL
    # B053 <- L8367-L8367
    this.som_n_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L8367-L8367
    this.som_n_leached[:] = SPVAL
    # B055 <- L8368-L8368
    this.som_n_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L8368-L8368
    this.som_n_runoff[:] = SPVAL
    # B057 <- L8369-L8369
    this.somn_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L8369-L8369
    this.somn_erode[:] = SPVAL
    # B059 <- L8370-L8370
    this.somn_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L8370-L8370
    this.somn_deposit[:] = SPVAL
    # B061 <- L8371-L8371
    this.somn_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L8371-L8371
    this.somn_yield[:] = SPVAL
    # B063 <- L8372-L8372
    this.m_n_to_litr_met_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B064 <- L8372-L8372
    this.m_n_to_litr_met_fire[:, :] = SPVAL
    # B065 <- L8373-L8373
    this.m_n_to_litr_cel_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B066 <- L8373-L8373
    this.m_n_to_litr_cel_fire[:, :] = SPVAL
    # B067 <- L8374-L8374
    this.m_n_to_litr_lig_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B068 <- L8374-L8374
    this.m_n_to_litr_lig_fire[:, :] = SPVAL
    # B069 <- L8375-L8375
    this.r_psi = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B070 <- L8375-L8375
    this.r_psi[:, :] = SPVAL
    # B071 <- L8376-L8376
    this.anaerobic_frac = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B072 <- L8376-L8376
    this.anaerobic_frac[:, :] = SPVAL
    # B073 <- L8377-L8377
    this.potential_immob_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B074 <- L8377-L8377
    this.potential_immob_vr[:, :] = SPVAL
    # B075 <- L8378-L8378
    this.actual_immob_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B076 <- L8378-L8378
    this.actual_immob_vr[:, :] = SPVAL
    # B077 <- L8379-L8379
    this.sminn_to_plant_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B078 <- L8379-L8379
    this.sminn_to_plant_vr[:, :] = SPVAL
    # B079 <- L8380-L8380
    this.supplement_to_sminn_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B080 <- L8380-L8380
    this.supplement_to_sminn_vr[:, :] = SPVAL
    # B081 <- L8381-L8381
    this.gross_nmin_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B082 <- L8381-L8381
    this.gross_nmin_vr[:, :] = SPVAL
    # B083 <- L8382-L8382
    this.net_nmin_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B084 <- L8382-L8382
    this.net_nmin_vr[:, :] = SPVAL
    # B085 <- L8383-L8383
    this.dwt_slash_nflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B086 <- L8383-L8383
    this.dwt_slash_nflux[:] = SPVAL
    # B087 <- L8384-L8384
    this.dwt_conv_nflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B088 <- L8384-L8384
    this.dwt_conv_nflux[:] = SPVAL
    # B089 <- L8385-L8385
    this.dwt_prod10n_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B090 <- L8385-L8385
    this.dwt_prod10n_gain[:] = SPVAL
    # B091 <- L8386-L8386
    this.dwt_prod100n_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B092 <- L8386-L8386
    this.dwt_prod100n_gain[:] = SPVAL
    # B093 <- L8387-L8387
    this.dwt_crop_productn_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B094 <- L8387-L8387
    this.dwt_crop_productn_gain[:] = SPVAL
    # B095 <- L8388-L8388
    this.dwt_nloss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B096 <- L8388-L8388
    this.dwt_nloss[:] = SPVAL
    # B097 <- L8389-L8389
    this.wood_harvestn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B098 <- L8389-L8389
    this.wood_harvestn[:] = SPVAL
    # B099 <- L8390-L8390
    this.dwt_frootn_to_litr_met_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B100 <- L8390-L8390
    this.dwt_frootn_to_litr_met_n[:, :] = SPVAL
    # B101 <- L8391-L8391
    this.dwt_frootn_to_litr_cel_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B102 <- L8391-L8391
    this.dwt_frootn_to_litr_cel_n[:, :] = SPVAL
    # B103 <- L8392-L8392
    this.dwt_frootn_to_litr_lig_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B104 <- L8392-L8392
    this.dwt_frootn_to_litr_lig_n[:, :] = SPVAL
    # B105 <- L8393-L8393
    this.dwt_livecrootn_to_cwdn = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B106 <- L8393-L8393
    this.dwt_livecrootn_to_cwdn[:, :] = SPVAL
    # B107 <- L8394-L8394
    this.dwt_deadcrootn_to_cwdn = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B108 <- L8394-L8394
    this.dwt_deadcrootn_to_cwdn[:, :] = SPVAL
    # B109 <- L8395-L8395
    this.f_nit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B110 <- L8395-L8395
    this.f_nit_vr[:, :] = SPVAL
    # B111 <- L8396-L8396
    this.f_denit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B112 <- L8396-L8396
    this.f_denit_vr[:, :] = SPVAL
    # B113 <- L8397-L8397
    this.smin_no3_leached_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B114 <- L8397-L8397
    this.smin_no3_leached_vr[:, :] = SPVAL
    # B115 <- L8398-L8398
    this.smin_no3_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L8398-L8398
    this.smin_no3_leached[:] = SPVAL
    # B117 <- L8399-L8399
    this.smin_nh4_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B118 <- L8399-L8399
    this.smin_nh4_leached[:] = SPVAL
    # B119 <- L8400-L8400
    this.smin_no3_runoff_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B120 <- L8400-L8400
    this.smin_no3_runoff_vr[:, :] = SPVAL
    # B121 <- L8401-L8401
    this.smin_no3_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B122 <- L8401-L8401
    this.smin_no3_runoff[:] = SPVAL
    # B123 <- L8402-L8402
    this.nh3_soi_flx = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B124 <- L8402-L8402
    this.nh3_soi_flx[:] = SPVAL
    # B125 <- L8403-L8403
    this.smin_nh4_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B126 <- L8403-L8403
    this.smin_nh4_runoff[:] = SPVAL
    # B127 <- L8404-L8404
    this.pot_f_nit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B128 <- L8404-L8404
    this.pot_f_nit_vr[:, :] = SPVAL
    # B129 <- L8405-L8405
    this.pot_f_nit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B130 <- L8405-L8405
    this.pot_f_nit[:] = SPVAL
    # B131 <- L8406-L8406
    this.pot_f_denit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B132 <- L8406-L8406
    this.pot_f_denit_vr[:, :] = SPVAL
    # B133 <- L8407-L8407
    this.pot_f_denit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B134 <- L8407-L8407
    this.pot_f_denit[:] = SPVAL
    # B135 <- L8408-L8408
    this.actual_immob_no3_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B136 <- L8408-L8408
    this.actual_immob_no3_vr[:, :] = SPVAL
    # B137 <- L8409-L8409
    this.actual_immob_nh4_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B138 <- L8409-L8409
    this.actual_immob_nh4_vr[:, :] = SPVAL
    # B139 <- L8410-L8410
    this.smin_no3_to_plant_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B140 <- L8410-L8410
    this.smin_no3_to_plant_vr[:, :] = SPVAL
    # B141 <- L8411-L8411
    this.smin_nh4_to_plant_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B142 <- L8411-L8411
    this.smin_nh4_to_plant_vr[:, :] = SPVAL
    # B143 <- L8412-L8412
    this.f_nit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B144 <- L8412-L8412
    this.f_nit[:] = SPVAL
    # B145 <- L8413-L8413
    this.f_denit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B146 <- L8413-L8413
    this.f_denit[:] = SPVAL
    # B147 <- L8414-L8414
    this.n2_n2o_ratio_denit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B148 <- L8414-L8414
    this.n2_n2o_ratio_denit_vr[:, :] = SPVAL
    # B149 <- L8415-L8415
    this.f_n2o_denit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B150 <- L8415-L8415
    this.f_n2o_denit[:] = SPVAL
    # B151 <- L8416-L8416
    this.f_n2o_denit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B152 <- L8416-L8416
    this.f_n2o_denit_vr[:, :] = SPVAL
    # B153 <- L8417-L8417
    this.f_n2o_nit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B154 <- L8417-L8417
    this.f_n2o_nit[:] = SPVAL
    # B155 <- L8418-L8418
    this.f_n2o_nit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B156 <- L8418-L8418
    this.f_n2o_nit_vr[:, :] = SPVAL
    # B157 <- L8419-L8419
    this.sminn_no3_input_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B158 <- L8419-L8419
    this.sminn_no3_input_vr[:, :] = SPVAL
    # B159 <- L8420-L8420
    this.sminn_nh4_input_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B160 <- L8420-L8420
    this.sminn_nh4_input_vr[:, :] = SPVAL
    # B161 <- L8421-L8421
    this.sminn_nh4_input = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B162 <- L8421-L8421
    this.sminn_nh4_input[:] = SPVAL
    # B163 <- L8422-L8422
    this.sminn_no3_input = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B164 <- L8422-L8422
    this.sminn_no3_input[:] = SPVAL
    # B165 <- L8423-L8423
    this.sminn_input = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B166 <- L8423-L8423
    this.sminn_input[:] = SPVAL
    # B167 <- L8424-L8424
    this.bgc_npool_inputs = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B168 <- L8424-L8424
    this.bgc_npool_inputs[:, :] = SPVAL
    # B169 <- L8425-L8425
    this.smin_no3_massdens_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B170 <- L8425-L8425
    this.smin_no3_massdens_vr[:, :] = SPVAL
    # B171 <- L8426-L8426
    this.soil_bulkdensity = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B172 <- L8426-L8426
    this.soil_bulkdensity[:, :] = SPVAL
    # B173 <- L8427-L8427
    this.k_nitr_t_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B174 <- L8427-L8427
    this.k_nitr_t_vr[:, :] = SPVAL
    # B175 <- L8428-L8428
    this.k_nitr_ph_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B176 <- L8428-L8428
    this.k_nitr_ph_vr[:, :] = SPVAL
    # B177 <- L8429-L8429
    this.k_nitr_h2o_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B178 <- L8429-L8429
    this.k_nitr_h2o_vr[:, :] = SPVAL
    # B179 <- L8430-L8430
    this.k_nitr_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B180 <- L8430-L8430
    this.k_nitr_vr[:, :] = SPVAL
    # B181 <- L8431-L8431
    this.wfps_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B182 <- L8431-L8431
    this.wfps_vr[:, :] = SPVAL
    # B183 <- L8432-L8432
    this.f_denit_base_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B184 <- L8432-L8432
    this.f_denit_base_vr[:, :] = SPVAL
    # B185 <- L8433-L8433
    this.diffus = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B186 <- L8433-L8433
    this.diffus[:, :] = SPVAL
    # B187 <- L8434-L8434
    this.ratio_k1 = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B188 <- L8434-L8434
    this.ratio_k1[:, :] = SPVAL
    # B189 <- L8435-L8435
    this.ratio_no3_co2 = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B190 <- L8435-L8435
    this.ratio_no3_co2[:, :] = SPVAL
    # B191 <- L8436-L8436
    this.soil_co2_prod = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B192 <- L8436-L8436
    this.soil_co2_prod[:, :] = SPVAL
    # B193 <- L8437-L8437
    this.fr_wfps = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B194 <- L8437-L8437
    this.fr_wfps[:, :] = SPVAL
    # B195 <- L8438-L8438
    this.fmax_denit_carbonsubstrate_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B196 <- L8438-L8438
    this.fmax_denit_carbonsubstrate_vr[:, :] = SPVAL
    # B197 <- L8439-L8439
    this.fmax_denit_nitrate_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B198 <- L8439-L8439
    this.fmax_denit_nitrate_vr[:, :] = SPVAL
    # B199 <- L8440-L8440
    this.phenology_n_to_litr_met_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B200 <- L8440-L8440
    this.phenology_n_to_litr_met_n[:, :] = SPVAL
    # B201 <- L8441-L8441
    this.phenology_n_to_litr_cel_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B202 <- L8441-L8441
    this.phenology_n_to_litr_cel_n[:, :] = SPVAL
    # B203 <- L8442-L8442
    this.phenology_n_to_litr_lig_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B204 <- L8442-L8442
    this.phenology_n_to_litr_lig_n[:, :] = SPVAL
    # B205 <- L8443-L8443
    this.gap_mortality_n_to_litr_met_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B206 <- L8443-L8443
    this.gap_mortality_n_to_litr_met_n[:, :] = SPVAL
    # B207 <- L8444-L8444
    this.gap_mortality_n_to_litr_cel_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B208 <- L8444-L8444
    this.gap_mortality_n_to_litr_cel_n[:, :] = SPVAL
    # B209 <- L8445-L8445
    this.gap_mortality_n_to_litr_lig_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B210 <- L8445-L8445
    this.gap_mortality_n_to_litr_lig_n[:, :] = SPVAL
    # B211 <- L8446-L8446
    this.gap_mortality_n_to_cwdn = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B212 <- L8446-L8446
    this.gap_mortality_n_to_cwdn[:, :] = SPVAL
    # B213 <- L8447-L8447
    this.fire_mortality_n_to_cwdn = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B214 <- L8447-L8447
    this.fire_mortality_n_to_cwdn[:, :] = SPVAL
    # B215 <- L8448-L8448
    this.harvest_n_to_litr_met_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B216 <- L8448-L8448
    this.harvest_n_to_litr_met_n[:, :] = SPVAL
    # B217 <- L8449-L8449
    this.harvest_n_to_litr_cel_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B218 <- L8449-L8449
    this.harvest_n_to_litr_cel_n[:, :] = SPVAL
    # B219 <- L8450-L8450
    this.harvest_n_to_litr_lig_n = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B220 <- L8450-L8450
    this.harvest_n_to_litr_lig_n[:, :] = SPVAL
    # B221 <- L8451-L8451
    this.harvest_n_to_cwdn = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B222 <- L8451-L8451
    this.harvest_n_to_cwdn[:, :] = SPVAL
    # B223 <- L8452-L8452
    this.plant_ndemand = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B224 <- L8452-L8452
    this.plant_ndemand[:] = SPVAL
    # B225 <- L8453-L8453
    this.plant_ndemand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B226 <- L8453-L8453
    this.plant_ndemand_vr[:, :] = SPVAL
    # B227 <- L8454-L8454
    this.f_ngas_decomp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B228 <- L8454-L8454
    this.f_ngas_decomp_vr[:, :] = SPVAL
    # B229 <- L8455-L8455
    this.f_ngas_nitri_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B230 <- L8455-L8455
    this.f_ngas_nitri_vr[:, :] = SPVAL
    # B231 <- L8456-L8456
    this.f_ngas_denit_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B232 <- L8456-L8456
    this.f_ngas_denit_vr[:, :] = SPVAL
    # B233 <- L8457-L8457
    this.f_n2o_soil_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B234 <- L8457-L8457
    this.f_n2o_soil_vr[:, :] = SPVAL
    # B235 <- L8458-L8458
    this.f_n2_soil_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B236 <- L8458-L8458
    this.f_n2_soil_vr[:, :] = SPVAL
    # B237 <- L8459-L8459
    this.f_ngas_decomp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B238 <- L8459-L8459
    this.f_ngas_decomp[:] = SPVAL
    # B239 <- L8460-L8460
    this.f_ngas_nitri = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B240 <- L8460-L8460
    this.f_ngas_nitri[:] = SPVAL
    # B241 <- L8461-L8461
    this.f_ngas_denit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B242 <- L8461-L8461
    this.f_ngas_denit[:] = SPVAL
    # B243 <- L8462-L8462
    this.f_n2o_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B244 <- L8462-L8462
    this.f_n2o_soil[:] = SPVAL
    # B245 <- L8463-L8463
    this.f_n2_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B246 <- L8463-L8463
    this.f_n2_soil[:] = SPVAL
    # B247 <- L8464-L8464
    this.externaln_to_decomp_delta = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B248 <- L8464-L8464
    this.externaln_to_decomp_delta[:] = SPVAL
    # B249 <- L8465-L8465
    this.no3_net_transport_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B250 <- L8465-L8465
    this.no3_net_transport_vr[:, :] = SPVAL
    # B251 <- L8466-L8466
    this.nh4_net_transport_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B252 <- L8466-L8466
    this.nh4_net_transport_vr[:, :] = SPVAL
    # B253 <- L8467-L8467
    this.col_plant_ndemand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B254 <- L8467-L8467
    this.col_plant_ndemand_vr[:, :] = SPVAL
    # B255 <- L8468-L8468
    this.col_plant_nh4demand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B256 <- L8468-L8468
    this.col_plant_nh4demand_vr[:, :] = SPVAL
    # B257 <- L8469-L8469
    this.col_plant_no3demand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B258 <- L8469-L8469
    this.col_plant_no3demand_vr[:, :] = SPVAL
    # B259 <- L8470-L8470
    this.plant_n_uptake_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B260 <- L8470-L8470
    this.plant_n_uptake_flux[:] = SPVAL
    # B261 <- L8471-L8471
    this.soil_n_immob_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B262 <- L8471-L8471
    this.soil_n_immob_flux[:] = SPVAL
    # B263 <- L8472-L8472
    this.soil_n_immob_flux_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B264 <- L8472-L8472
    this.soil_n_immob_flux_vr[:, :] = SPVAL
    # B265 <- L8473-L8473
    this.soil_n_grossmin_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B266 <- L8473-L8473
    this.soil_n_grossmin_flux[:] = SPVAL
    # B267 <- L8474-L8474
    this.actual_immob_no3 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B268 <- L8474-L8474
    this.actual_immob_no3[:] = SPVAL
    # B269 <- L8475-L8475
    this.actual_immob_nh4 = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B270 <- L8475-L8475
    this.actual_immob_nh4[:] = SPVAL
    # B271 <- L8476-L8476
    this.smin_no3_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B272 <- L8476-L8476
    this.smin_no3_to_plant[:] = SPVAL
    # B273 <- L8477-L8477
    this.smin_nh4_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B274 <- L8477-L8477
    this.smin_nh4_to_plant[:] = SPVAL
    # B275 <- L8478-L8478
    this.plant_to_litter_nflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B276 <- L8478-L8478
    this.plant_to_litter_nflux[:] = 0.0
    # B277 <- L8479-L8479
    this.plant_to_cwd_nflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B278 <- L8479-L8479
    this.plant_to_cwd_nflux[:] = SPVAL
    # B279 <- L8481-L8481
    this.plant_n_to_cwdn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B280 <- L8481-L8481
    this.plant_n_to_cwdn[:] = SPVAL
    # B281 <- L8483-L8483
    this.bgc_npool_ext_inputs_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B282 <- L8483-L8483
    this.bgc_npool_ext_inputs_vr[:, :, :] = SPVAL
    # B283 <- L8484-L8484
    this.bgc_npool_ext_loss_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B284 <- L8484-L8484
    this.bgc_npool_ext_loss_vr[:, :, :] = SPVAL
    # B285 <- L8485-L8485
    this.decomp_cascade_ntransfer_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B286 <- L8485-L8485
    this.decomp_cascade_ntransfer_vr[:, :, :] = SPVAL
    # B287 <- L8486-L8486
    this.decomp_cascade_sminn_flux_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B288 <- L8486-L8486
    this.decomp_cascade_sminn_flux_vr[:, :, :] = SPVAL
    # B289 <- L8487-L8487
    this.m_decomp_npools_to_fire_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B290 <- L8487-L8487
    this.m_decomp_npools_to_fire_vr[:, :, :] = SPVAL
    # B291 <- L8488-L8488
    this.decomp_cascade_ntransfer = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B292 <- L8488-L8488
    this.decomp_cascade_ntransfer[:, :] = SPVAL
    # B293 <- L8489-L8489
    this.decomp_cascade_sminn_flux = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B294 <- L8489-L8489
    this.decomp_cascade_sminn_flux[:, :] = SPVAL
    # B295 <- L8490-L8490
    this.m_decomp_npools_to_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B296 <- L8490-L8490
    this.m_decomp_npools_to_fire[:, :] = SPVAL
    # B297 <- L8491-L8491
    this.decomp_npools_erode = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B298 <- L8491-L8491
    this.decomp_npools_erode[:, :] = SPVAL
    # B299 <- L8492-L8492
    this.decomp_npools_deposit = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B300 <- L8492-L8492
    this.decomp_npools_deposit[:, :] = SPVAL
    # B301 <- L8493-L8493
    this.decomp_npools_yield = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B302 <- L8493-L8493
    this.decomp_npools_yield[:, :] = SPVAL
    # B303 <- L8494-L8494
    this.decomp_npools_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B304 <- L8494-L8494
    this.decomp_npools_yield_vr[:, :, :] = SPVAL
    # B305 <- L8495-L8495
    this.sminn_to_denit_decomp_cascade_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B306 <- L8495-L8495
    this.sminn_to_denit_decomp_cascade_vr[:, :, :] = SPVAL
    # B307 <- L8496-L8496
    this.sminn_to_denit_decomp_cascade = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B308 <- L8496-L8496
    this.sminn_to_denit_decomp_cascade[:, :] = SPVAL
    # B309 <- L8497-L8497
    this.sminn_to_denit_excess_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B310 <- L8497-L8497
    this.sminn_to_denit_excess_vr[:, :] = SPVAL
    # B311 <- L8498-L8498
    this.sminn_to_denit_excess = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B312 <- L8498-L8498
    this.sminn_to_denit_excess[:] = SPVAL
    # B313 <- L8499-L8499
    this.sminn_leached_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B314 <- L8499-L8499
    this.sminn_leached_vr[:, :] = SPVAL
    # B315 <- L8500-L8500
    this.sminn_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B316 <- L8500-L8500
    this.sminn_leached[:] = SPVAL
    # B317 <- L8501-L8501
    this.decomp_npools_leached = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B318 <- L8501-L8501
    this.decomp_npools_leached[:, :] = SPVAL
    # B319 <- L8502-L8502
    this.decomp_npools_transport_tendency = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B320 <- L8502-L8502
    this.decomp_npools_transport_tendency[:, :, :] = SPVAL
    # B321 <- L8503-L8503
    this.decomp_npools_sourcesink = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B322 <- L8503-L8503
    this.decomp_npools_sourcesink[:, :, :] = SPVAL
    # B323 <- L8504-L8504
    this.externaln_to_decomp_npools = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B324 <- L8504-L8504
    this.externaln_to_decomp_npools[:, :, :] = SPVAL
    # B325 <- L8505-L8505
    this.pmnf_decomp_cascade = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B326 <- L8505-L8505
    this.pmnf_decomp_cascade[:, :, :] = SPVAL
    # B327 <- L8507-L8507
    this.manure_tan_appl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B328 <- L8507-L8507
    this.manure_tan_appl[:] = SPVAL
    # B329 <- L8508-L8508
    this.manure_n_appl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B330 <- L8508-L8508
    this.manure_n_appl[:] = SPVAL
    # B331 <- L8509-L8509
    this.manure_n_grz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B332 <- L8509-L8509
    this.manure_n_grz[:] = SPVAL
    # B333 <- L8510-L8510
    this.manure_n_mix = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B334 <- L8510-L8510
    this.manure_n_mix[:] = SPVAL
    # B335 <- L8511-L8511
    this.manure_n_barns = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B336 <- L8511-L8511
    this.manure_n_barns[:] = SPVAL
    # B337 <- L8512-L8512
    this.fert_n_appl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B338 <- L8512-L8512
    this.fert_n_appl[:] = SPVAL
    # B339 <- L8513-L8513
    this.otherfert_n_appl = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B340 <- L8513-L8513
    this.otherfert_n_appl[:] = SPVAL
    # B341 <- L8514-L8514
    this.manure_n_transf = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B342 <- L8514-L8514
    this.manure_n_transf[:] = SPVAL
    # B343 <- L8515-L8515
    this.nh3_barns = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B344 <- L8515-L8515
    this.nh3_barns[:] = SPVAL
    # B345 <- L8516-L8516
    this.nh3_stores = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B346 <- L8516-L8516
    this.nh3_stores[:] = SPVAL
    # B347 <- L8517-L8517
    this.nh3_grz = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B348 <- L8517-L8517
    this.nh3_grz[:] = SPVAL
    # B349 <- L8518-L8518
    this.nh3_manure_app = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B350 <- L8518-L8518
    this.nh3_manure_app[:] = SPVAL
    # B351 <- L8519-L8519
    this.nh3_fert = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B352 <- L8519-L8519
    this.nh3_fert[:] = SPVAL
    # B353 <- L8520-L8520
    this.nh3_otherfert = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B354 <- L8520-L8520
    this.nh3_otherfert[:] = SPVAL
    # B355 <- L8521-L8521
    this.nh3_total = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B356 <- L8521-L8521
    this.nh3_total[:] = SPVAL
    # B357 <- L8522-L8522
    this.manure_no3_to_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B358 <- L8522-L8522
    this.manure_no3_to_soil[:] = SPVAL
    # B359 <- L8523-L8523
    this.fert_no3_to_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B360 <- L8523-L8523
    this.fert_no3_to_soil[:] = SPVAL
    # B361 <- L8524-L8524
    this.manure_nh4_to_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B362 <- L8524-L8524
    this.manure_nh4_to_soil[:] = SPVAL
    # B363 <- L8525-L8525
    this.fert_nh4_to_soil = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B364 <- L8525-L8525
    this.fert_nh4_to_soil[:] = SPVAL
    # B365 <- L8526-L8526
    this.manure_nh4_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B366 <- L8526-L8526
    this.manure_nh4_runoff[:] = SPVAL
    # B367 <- L8527-L8527
    this.fert_nh4_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B368 <- L8527-L8527
    this.fert_nh4_runoff[:] = SPVAL
    # B369 <- L8528-L8528
    this.manure_n_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B370 <- L8528-L8528
    this.manure_n_to_sminn[:] = SPVAL
    # B371 <- L8529-L8529
    this.synthfert_n_to_sminn = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B372 <- L8529-L8529
    this.synthfert_n_to_sminn[:] = SPVAL
    # B373 <- L8530-L8530
    this.manure_n_total = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B374 <- L8530-L8530
    this.manure_n_total[:] = SPVAL
    # B375 <- L8531-L8531
    this.fan_totnin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B376 <- L8531-L8531
    this.fan_totnin[:] = SPVAL
    # B377 <- L8532-L8532
    this.fan_totnout = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B378 <- L8532-L8532
    this.fan_totnout[:] = SPVAL
    # B379 <- L8538-L8542
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B380 <- L8544-L8544
    this.ndep_to_sminn[begc - 1:endc] = SPVAL
    # B381 <- L8545-L8547
    pass  # hist_addfld1d (infra stub)
    # B382 <- L8549-L8549
    this.nfix_to_ecosysn[begc - 1:endc] = SPVAL
    # B383 <- L8550-L8552
    pass  # hist_addfld1d (infra stub)
    # B384 <- L8555-L8555
    this.nfix_to_sminn[begc - 1:endc] = SPVAL
    # B385 <- L8556-L8558
    pass  # hist_addfld1d (infra stub)
    # B386 <- L8561-L8566
    if (not _elm_varctl.use_fates):
        this.plant_n_to_cwdn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B387 <- L8568-L8588
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_cndecompcascadecontype.decomp_cascade_con.is_litter[k - 1] or _cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1]):
            this.m_decomp_npools_to_fire[begc - 1:endc, k - 1] = SPVAL
            data1dptr = this.m_decomp_npools_to_fire[:, k - 1]  # ptr alias (view)
            fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'N_TO_FIRE')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N fire loss')
            pass  # hist_addfld1d (infra stub)
            if (_elm_varpar.nlevdecomp_full > 1):
                this.m_decomp_npools_to_fire_vr[begc - 1:endc, :, k - 1] = SPVAL
                data2dptr = this.m_decomp_npools_to_fire_vr[:, :, k - 1]  # ptr alias (view)
                fieldname = ((('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'N_TO_FIRE') + _f_trim(vr_suffix))
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N fire loss')
                pass  # hist_addfld_decomp (infra stub)
    # B388 <- L8590-L8668
    for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        if (_fstr_eq(_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]), '')):
            break
        if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
            this.decomp_cascade_sminn_flux[begc - 1:endc, l - 1] = SPVAL
            data1dptr = this.decomp_cascade_sminn_flux[:, l - 1]  # ptr alias (view)
            if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                fieldname = ((('SMINN_TO_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'N_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                longname = ((('mineral N flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]))
            else:
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'N_TO_SMINN')
                longname = ('mineral N flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
            pass  # hist_addfld1d (infra stub)
        if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
            this.decomp_cascade_ntransfer[begc - 1:endc, l - 1] = SPVAL
            data1dptr = this.decomp_cascade_ntransfer[:, l - 1]  # ptr alias (view)
            fieldname = (((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'N_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'N')
            longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' N to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' N')
            pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                this.decomp_cascade_sminn_flux_vr[begc - 1:endc, :, l - 1] = SPVAL
                data2dptr = this.decomp_cascade_sminn_flux_vr[:, :, l - 1]  # ptr alias (view)
                if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                    fieldname = (((('SMINN_TO_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'N_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + _f_trim(vr_suffix))
                    longname = ((('mineral N flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]))
                else:
                    fieldname = ((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'N_TO_SMINN') + _f_trim(vr_suffix))
                    longname = ('mineral N flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                pass  # hist_addfld_decomp (infra stub)
            if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                this.decomp_cascade_ntransfer_vr[begc - 1:endc, :, l - 1] = SPVAL
                data2dptr = this.decomp_cascade_ntransfer_vr[:, :, l - 1]  # ptr alias (view)
                fieldname = ((((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'N_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'N') + _f_trim(vr_suffix))
                longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' N to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' N')
                pass  # hist_addfld_decomp (infra stub)
    # B389 <- L8670-L8670
    this.sminn_no3_input_vr[begc - 1:endc, :] = SPVAL
    # B390 <- L8671-L8671
    data2dptr = this.sminn_no3_input_vr[:, :]  # ptr alias (view)
    # B391 <- L8672-L8672
    fieldname = 'SMINN_NO3_INPUT_vr'
    # B392 <- L8673-L8675
    pass  # hist_addfld_decomp (infra stub)
    # B393 <- L8677-L8677
    this.sminn_nh4_input_vr[begc - 1:endc, :] = SPVAL
    # B394 <- L8678-L8678
    data2dptr = this.sminn_nh4_input_vr[:, :]  # ptr alias (view)
    # B395 <- L8679-L8679
    fieldname = 'SMINN_NH4_INPUT_vr'
    # B396 <- L8680-L8682
    pass  # hist_addfld_decomp (infra stub)
    # B397 <- L8684-L8701
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        this.bgc_npool_ext_inputs_vr[begc - 1:endc, :, k - 1] = SPVAL
        data2dptr = this.bgc_npool_ext_inputs_vr[:, :, k - 1]  # ptr alias (view)
        fieldname = (('BGC_NPOOL_EINPUT_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + '_vr')
        longname = ('N input to ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]))
        pass  # hist_addfld_decomp (infra stub)
        this.bgc_npool_ext_loss_vr[begc - 1:endc, :, k - 1] = SPVAL
        data2dptr = this.bgc_npool_ext_loss_vr[:, :, k - 1]  # ptr alias (view)
        fieldname = (('BGC_NPOOL_ELOSS_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + '_vr')
        longname = ('N LOSS to ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]))
        pass  # hist_addfld_decomp (infra stub)
    # B398 <- L8703-L8703
    this.denit[begc - 1:endc] = SPVAL
    # B399 <- L8704-L8706
    pass  # hist_addfld1d (infra stub)
    # B400 <- L8708-L8708
    this.som_n_leached[begc - 1:endc] = SPVAL
    # B401 <- L8709-L8711
    pass  # hist_addfld1d (infra stub)
    # B402 <- L8713-L8732
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_fstr_eq(_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]), '')):
            break
        if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1]):
            this.decomp_npools_leached[begc - 1:endc, k - 1] = SPVAL
            data1dptr = this.decomp_npools_leached[:, k - 1]  # ptr alias (view)
            fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'N_TO_LEACHING')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N leaching loss')
            pass  # hist_addfld1d (infra stub)
            this.decomp_npools_transport_tendency[begc - 1:endc, :, k - 1] = SPVAL
            data2dptr = this.decomp_npools_transport_tendency[:, :, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'N_TNDNCY_VERT_TRANSPORT')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N tendency due to vertical transport')
            pass  # hist_addfld_decomp (infra stub)
    # B403 <- L8734-L8734
    this.somn_erode[begc - 1:endc] = SPVAL
    # B404 <- L8735-L8737
    pass  # hist_addfld1d (infra stub)
    # B405 <- L8739-L8739
    this.somn_deposit[begc - 1:endc] = SPVAL
    # B406 <- L8740-L8742
    pass  # hist_addfld1d (infra stub)
    # B407 <- L8744-L8744
    this.somn_yield[begc - 1:endc] = SPVAL
    # B408 <- L8745-L8747
    pass  # hist_addfld1d (infra stub)
    # B409 <- L8749-L8749
    this.decomp_npools_erode[begc - 1:endc, :] = SPVAL
    # B410 <- L8750-L8750
    this.decomp_npools_deposit[begc - 1:endc, :] = SPVAL
    # B411 <- L8751-L8751
    this.decomp_npools_yield[begc - 1:endc, :] = SPVAL
    # B412 <- L8752-L8775
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_soil[k - 1]:
            data1dptr = this.decomp_npools_erode[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'N_ERO')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N detachment')
            pass  # hist_addfld1d (infra stub)
            data1dptr = this.decomp_npools_deposit[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'N_DEP')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N hillslope redeposition')
            pass  # hist_addfld1d (infra stub)
            data1dptr = this.decomp_npools_yield[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'N_YLD')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' N erosional loss to inland waters')
            pass  # hist_addfld1d (infra stub)
    # B413 <- L8777-L8777
    this.f_nit[begc - 1:endc] = SPVAL
    # B414 <- L8778-L8780
    pass  # hist_addfld1d (infra stub)
    # B415 <- L8782-L8782
    this.f_denit[begc - 1:endc] = SPVAL
    # B416 <- L8783-L8785
    pass  # hist_addfld1d (infra stub)
    # B417 <- L8787-L8787
    this.pot_f_nit[begc - 1:endc] = SPVAL
    # B418 <- L8788-L8790
    pass  # hist_addfld1d (infra stub)
    # B419 <- L8792-L8792
    this.pot_f_denit[begc - 1:endc] = SPVAL
    # B420 <- L8793-L8795
    pass  # hist_addfld1d (infra stub)
    # B421 <- L8797-L8797
    this.smin_no3_leached[begc - 1:endc] = SPVAL
    # B422 <- L8798-L8800
    pass  # hist_addfld1d (infra stub)
    # B423 <- L8802-L8802
    this.smin_no3_runoff[begc - 1:endc] = SPVAL
    # B424 <- L8803-L8805
    pass  # hist_addfld1d (infra stub)
    # B425 <- L8808-L8813
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.f_nit_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B426 <- L8815-L8820
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.f_denit_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B427 <- L8822-L8827
    if (_elm_varpar.nlevdecomp_full > 1):
        this.pot_f_nit_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B428 <- L8829-L8834
    if (_elm_varpar.nlevdecomp_full > 1):
        this.pot_f_denit_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B429 <- L8836-L8841
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.smin_no3_leached_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B430 <- L8843-L8848
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.smin_no3_runoff_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B431 <- L8850-L8850
    this.n2_n2o_ratio_denit_vr[begc - 1:endc, :] = SPVAL
    # B432 <- L8851-L8853
    pass  # hist_addfld_decomp (infra stub)
    # B433 <- L8855-L8860
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.actual_immob_no3_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B434 <- L8862-L8867
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.actual_immob_nh4_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B435 <- L8869-L8874
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.smin_no3_to_plant_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B436 <- L8876-L8881
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.smin_nh4_to_plant_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B437 <- L8883-L8883
    this.smin_no3_massdens_vr[begc - 1:endc, :] = SPVAL
    # B438 <- L8884-L8886
    pass  # hist_addfld_decomp (infra stub)
    # B439 <- L8888-L8888
    this.k_nitr_t_vr[begc - 1:endc, :] = SPVAL
    # B440 <- L8889-L8891
    pass  # hist_addfld_decomp (infra stub)
    # B441 <- L8893-L8893
    this.k_nitr_ph_vr[begc - 1:endc, :] = SPVAL
    # B442 <- L8894-L8896
    pass  # hist_addfld_decomp (infra stub)
    # B443 <- L8898-L8898
    this.k_nitr_h2o_vr[begc - 1:endc, :] = SPVAL
    # B444 <- L8899-L8901
    pass  # hist_addfld_decomp (infra stub)
    # B445 <- L8903-L8903
    this.k_nitr_vr[begc - 1:endc, :] = SPVAL
    # B446 <- L8904-L8906
    pass  # hist_addfld_decomp (infra stub)
    # B447 <- L8908-L8908
    this.wfps_vr[begc - 1:endc, :] = SPVAL
    # B448 <- L8909-L8911
    pass  # hist_addfld_decomp (infra stub)
    # B449 <- L8913-L8913
    this.fmax_denit_carbonsubstrate_vr[begc - 1:endc, :] = SPVAL
    # B450 <- L8914-L8916
    pass  # hist_addfld_decomp (infra stub)
    # B451 <- L8918-L8918
    this.fmax_denit_nitrate_vr[begc - 1:endc, :] = SPVAL
    # B452 <- L8919-L8921
    pass  # hist_addfld_decomp (infra stub)
    # B453 <- L8923-L8923
    this.f_denit_base_vr[begc - 1:endc, :] = SPVAL
    # B454 <- L8924-L8926
    pass  # hist_addfld_decomp (infra stub)
    # B455 <- L8928-L8928
    this.diffus[begc - 1:endc, :] = SPVAL
    # B456 <- L8929-L8931
    pass  # hist_addfld_decomp (infra stub)
    # B457 <- L8933-L8933
    this.ratio_k1[begc - 1:endc, :] = SPVAL
    # B458 <- L8934-L8936
    pass  # hist_addfld_decomp (infra stub)
    # B459 <- L8938-L8938
    this.ratio_no3_co2[begc - 1:endc, :] = SPVAL
    # B460 <- L8939-L8941
    pass  # hist_addfld_decomp (infra stub)
    # B461 <- L8943-L8943
    this.soil_co2_prod[begc - 1:endc, :] = SPVAL
    # B462 <- L8944-L8946
    pass  # hist_addfld_decomp (infra stub)
    # B463 <- L8948-L8948
    this.fr_wfps[begc - 1:endc, :] = SPVAL
    # B464 <- L8949-L8951
    pass  # hist_addfld_decomp (infra stub)
    # B465 <- L8953-L8953
    this.soil_bulkdensity[begc - 1:endc, :] = SPVAL
    # B466 <- L8954-L8956
    pass  # hist_addfld_decomp (infra stub)
    # B467 <- L8958-L8958
    this.anaerobic_frac[begc - 1:endc, :] = SPVAL
    # B468 <- L8959-L8961
    pass  # hist_addfld_decomp (infra stub)
    # B469 <- L8963-L8963
    this.r_psi[begc - 1:endc, :] = SPVAL
    # B470 <- L8964-L8966
    pass  # hist_addfld_decomp (infra stub)
    # B471 <- L8969-L8974
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.potential_immob_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B472 <- L8976-L8981
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.actual_immob_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B473 <- L8983-L8988
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.sminn_to_plant_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B474 <- L8991-L8996
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.supplement_to_sminn_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B475 <- L8998-L9003
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.gross_nmin_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B476 <- L9005-L9010
    if (((_elm_varpar.nlevdecomp_full > 1)) or ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        this.net_nmin_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B477 <- L9012-L9012
    this.potential_immob[begc - 1:endc] = SPVAL
    # B478 <- L9013-L9015
    pass  # hist_addfld1d (infra stub)
    # B479 <- L9017-L9017
    this.actual_immob[begc - 1:endc] = SPVAL
    # B480 <- L9018-L9020
    pass  # hist_addfld1d (infra stub)
    # B481 <- L9022-L9022
    this.sminn_to_plant[begc - 1:endc] = SPVAL
    # B482 <- L9023-L9025
    pass  # hist_addfld1d (infra stub)
    # B483 <- L9027-L9027
    this.supplement_to_sminn[begc - 1:endc] = SPVAL
    # B484 <- L9028-L9030
    pass  # hist_addfld1d (infra stub)
    # B485 <- L9032-L9032
    this.gross_nmin[begc - 1:endc] = SPVAL
    # B486 <- L9033-L9035
    pass  # hist_addfld1d (infra stub)
    # B487 <- L9037-L9037
    this.net_nmin[begc - 1:endc] = SPVAL
    # B488 <- L9038-L9040
    pass  # hist_addfld1d (infra stub)
    # B489 <- L9042-L9042
    this.f_n2o_nit[begc - 1:endc] = SPVAL
    # B490 <- L9043-L9045
    pass  # hist_addfld1d (infra stub)
    # B491 <- L9047-L9047
    this.f_n2o_denit[begc - 1:endc] = SPVAL
    # B492 <- L9048-L9050
    pass  # hist_addfld1d (infra stub)
    # B493 <- L9052-L9052
    this.fire_nloss[begc - 1:endc] = SPVAL
    # B494 <- L9053-L9055
    pass  # hist_addfld1d (infra stub)
    # B495 <- L9057-L9057
    this.fire_decomp_nloss[begc - 1:endc] = SPVAL
    # B496 <- L9058-L9060
    pass  # hist_addfld1d (infra stub)
    # B497 <- L9062-L9062
    this.dwt_slash_nflux[begc - 1:endc] = SPVAL
    # B498 <- L9063-L9065
    pass  # hist_addfld1d (infra stub)
    # B499 <- L9067-L9067
    this.dwt_conv_nflux[begc - 1:endc] = SPVAL
    # B500 <- L9068-L9070
    pass  # hist_addfld1d (infra stub)
    # B501 <- L9072-L9072
    this.dwt_crop_productn_gain[begc - 1:endc] = SPVAL
    # B502 <- L9073-L9075
    pass  # hist_addfld1d (infra stub)
    # B503 <- L9077-L9077
    this.dwt_prod10n_gain[begc - 1:endc] = SPVAL
    # B504 <- L9078-L9080
    pass  # hist_addfld1d (infra stub)
    # B505 <- L9082-L9082
    this.prod10n_loss[begc - 1:endc] = SPVAL
    # B506 <- L9083-L9085
    pass  # hist_addfld1d (infra stub)
    # B507 <- L9087-L9087
    this.dwt_prod100n_gain[begc - 1:endc] = SPVAL
    # B508 <- L9088-L9090
    pass  # hist_addfld1d (infra stub)
    # B509 <- L9092-L9092
    this.prod100n_loss[begc - 1:endc] = SPVAL
    # B510 <- L9093-L9095
    pass  # hist_addfld1d (infra stub)
    # B511 <- L9097-L9097
    this.prod1n_loss[begc - 1:endc] = SPVAL
    # B512 <- L9098-L9100
    pass  # hist_addfld1d (infra stub)
    # B513 <- L9102-L9102
    this.product_nloss[begc - 1:endc] = SPVAL
    # B514 <- L9103-L9105
    pass  # hist_addfld1d (infra stub)
    # B515 <- L9107-L9107
    this.dwt_frootn_to_litr_met_n[begc - 1:endc, :] = SPVAL
    # B516 <- L9108-L9110
    pass  # hist_addfld_decomp (infra stub)
    # B517 <- L9112-L9112
    this.dwt_frootn_to_litr_cel_n[begc - 1:endc, :] = SPVAL
    # B518 <- L9113-L9115
    pass  # hist_addfld_decomp (infra stub)
    # B519 <- L9117-L9117
    this.dwt_frootn_to_litr_lig_n[begc - 1:endc, :] = SPVAL
    # B520 <- L9118-L9120
    pass  # hist_addfld_decomp (infra stub)
    # B521 <- L9122-L9122
    this.dwt_livecrootn_to_cwdn[begc - 1:endc, :] = SPVAL
    # B522 <- L9123-L9125
    pass  # hist_addfld_decomp (infra stub)
    # B523 <- L9127-L9127
    this.dwt_deadcrootn_to_cwdn[begc - 1:endc, :] = SPVAL
    # B524 <- L9128-L9130
    pass  # hist_addfld_decomp (infra stub)
    # B525 <- L9132-L9132
    this.dwt_nloss[begc - 1:endc] = SPVAL
    # B526 <- L9133-L9135
    pass  # hist_addfld1d (infra stub)
    # B527 <- L9137-L9142
    if _elm_varpar.crop_prog:
        this.fert_to_sminn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B528 <- L9144-L9149
    if _elm_varpar.crop_prog:
        this.soyfixn_to_sminn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B529 <- L9151-L9151
    this.plant_ndemand[begc - 1:endc] = SPVAL
    # B530 <- L9152-L9154
    pass  # hist_addfld1d (infra stub)
    # B531 <- L9156-L9221
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        this.f_ngas_decomp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_ngas_nitri[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_ngas_denit[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_n2o_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_n2_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.smin_nh4_to_plant[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.smin_no3_to_plant[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.f_ngas_decomp_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.f_ngas_nitri_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.f_ngas_denit_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.f_n2o_soil_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.f_n2_soil_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
        this.plant_ndemand_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B532 <- L9223-L9353
    if _elm_varctl.use_fan:
        this.manure_tan_appl[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_appl[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_mix[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_barns[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_n_appl[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.otherfert_n_appl[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_transf[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_barns[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_stores[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_grz[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_manure_app[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_fert[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_otherfert[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.nh3_total[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_no3_to_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_no3_to_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_nh4_to_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_nh4_to_soil[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_nh4_runoff[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fert_nh4_runoff[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.synthfert_n_to_sminn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_to_sminn[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.manure_n_total[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fan_totnin[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
        this.fan_totnout[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B533 <- L9358-L9358
    num_special_col = 0
    # B534 <- L9359-L9365
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
    # B535 <- L9367-L9370
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.dwt_nloss[c - 1] = 0.0
    # B536 <- L9372-L9372 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B536
    return

def col_nf_restart(this, bounds, ncid, flag):
    """L9377-L9480 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    readvar = False
    k = 0
    ptr2d = None
    ptr1d = None
    varname = ''
    # B001 <- L9397-L9409
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.pot_f_nit_vr[:, :]  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.pot_f_nit_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B002 <- L9411-L9413
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B003 <- L9415-L9427
    if _elm_varctl.use_vertsoilc:
        ptr2d = this.f_nit_vr[:, :]  # ptr alias (view)
        pass  # restartvar (infra stub)
    else:
        ptr1d = this.f_nit_vr[:, 0]  # ptr alias (view)
        pass  # restartvar (infra stub)
    # B004 <- L9428-L9431
    if ((_fstr_eq(flag, 'read')) and (not readvar)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B005 <- L9433-L9478
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'external_n')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.externaln_to_decomp_npools[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.externaln_to_decomp_npools[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                this.externaln_to_decomp_npools[:, :, k - 1] = 0.0
        if (not _elm_varctl.pf_hmode):
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.no3_net_transport_vr[:, :]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.no3_net_transport_vr[:, 0]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                this.no3_net_transport_vr[:, :] = 0.0
    return ncid

def col_nf_setvalues(this, num_column, filter_column, value_column):
    """L9483-L9709 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    l = 0
    # B001 <- L9497-L9528
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.phenology_n_to_litr_met_n[i - 1, j - 1] = value_column
            this.phenology_n_to_litr_cel_n[i - 1, j - 1] = value_column
            this.phenology_n_to_litr_lig_n[i - 1, j - 1] = value_column
            this.gap_mortality_n_to_litr_met_n[i - 1, j - 1] = value_column
            this.gap_mortality_n_to_litr_cel_n[i - 1, j - 1] = value_column
            this.gap_mortality_n_to_litr_lig_n[i - 1, j - 1] = value_column
            this.gap_mortality_n_to_cwdn[i - 1, j - 1] = value_column
            this.fire_mortality_n_to_cwdn[i - 1, j - 1] = value_column
            this.m_n_to_litr_met_fire[i - 1, j - 1] = value_column
            this.m_n_to_litr_cel_fire[i - 1, j - 1] = value_column
            this.m_n_to_litr_lig_fire[i - 1, j - 1] = value_column
            this.harvest_n_to_litr_met_n[i - 1, j - 1] = value_column
            this.harvest_n_to_litr_cel_n[i - 1, j - 1] = value_column
            this.harvest_n_to_litr_lig_n[i - 1, j - 1] = value_column
            this.harvest_n_to_cwdn[i - 1, j - 1] = value_column
            this.net_nmin_vr[i - 1, j - 1] = value_column
            this.sminn_nh4_input_vr[i - 1, j - 1] = value_column
            this.sminn_no3_input_vr[i - 1, j - 1] = value_column
    # B002 <- L9530-L9544
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.plant_ndemand_vr[i - 1, j - 1] = value_column
                this.f_ngas_decomp_vr[i - 1, j - 1] = value_column
                this.f_ngas_nitri_vr[i - 1, j - 1] = value_column
                this.f_ngas_denit_vr[i - 1, j - 1] = value_column
                this.f_n2o_soil_vr[i - 1, j - 1] = value_column
                this.f_n2_soil_vr[i - 1, j - 1] = value_column
    # B003 <- L9546-L9631
    for fi in range(1, num_column + 1):
        i = filter_column[fi - 1]
        this.ndep_to_sminn[i - 1] = value_column
        this.nfix_to_sminn[i - 1] = value_column
        this.nfix_to_ecosysn[i - 1] = value_column
        this.fert_to_sminn[i - 1] = value_column
        this.soyfixn_to_sminn[i - 1] = value_column
        this.supplement_to_sminn[i - 1] = value_column
        this.denit[i - 1] = value_column
        this.smin_nh4_to_plant[i - 1] = value_column
        this.smin_no3_to_plant[i - 1] = value_column
        this.fire_nloss[i - 1] = value_column
        this.som_n_leached[i - 1] = value_column
        this.hrv_deadstemn_to_prod10n[i - 1] = value_column
        this.hrv_deadstemn_to_prod100n[i - 1] = value_column
        this.hrv_cropn_to_prod1n[i - 1] = value_column
        this.prod10n_loss[i - 1] = value_column
        this.prod100n_loss[i - 1] = value_column
        this.prod1n_loss[i - 1] = value_column
        this.product_nloss[i - 1] = value_column
        this.potential_immob[i - 1] = value_column
        this.actual_immob[i - 1] = value_column
        this.sminn_to_plant[i - 1] = value_column
        this.gross_nmin[i - 1] = value_column
        this.net_nmin[i - 1] = value_column
        this.f_nit[i - 1] = value_column
        this.pot_f_nit[i - 1] = value_column
        this.f_denit[i - 1] = value_column
        this.pot_f_denit[i - 1] = value_column
        this.f_n2o_denit[i - 1] = value_column
        this.f_n2o_nit[i - 1] = value_column
        this.smin_no3_leached[i - 1] = value_column
        this.smin_no3_runoff[i - 1] = value_column
        this.f_ngas_decomp[i - 1] = value_column
        this.f_ngas_nitri[i - 1] = value_column
        this.f_ngas_denit[i - 1] = value_column
        this.f_n2o_soil[i - 1] = value_column
        this.f_n2_soil[i - 1] = value_column
        this.ninputs[i - 1] = value_column
        this.noutputs[i - 1] = value_column
        this.sminn_input[i - 1] = value_column
        this.sminn_nh4_input[i - 1] = value_column
        this.sminn_no3_input[i - 1] = value_column
        this.fire_nloss[i - 1] = value_column
        this.wood_harvestn[i - 1] = value_column
        this.plant_ndemand[i - 1] = value_column
        this.manure_tan_appl[i - 1] = value_column
        this.manure_n_appl[i - 1] = value_column
        this.manure_n_grz[i - 1] = value_column
        this.manure_n_mix[i - 1] = value_column
        this.manure_n_barns[i - 1] = value_column
        this.fert_n_appl[i - 1] = value_column
        this.otherfert_n_appl[i - 1] = value_column
        this.manure_n_transf[i - 1] = value_column
        this.nh3_barns[i - 1] = value_column
        this.nh3_stores[i - 1] = value_column
        this.nh3_grz[i - 1] = value_column
        this.nh3_manure_app[i - 1] = value_column
        this.nh3_fert[i - 1] = value_column
        this.nh3_otherfert[i - 1] = value_column
        this.nh3_total[i - 1] = value_column
        this.manure_no3_to_soil[i - 1] = value_column
        this.fert_no3_to_soil[i - 1] = value_column
        this.manure_nh4_to_soil[i - 1] = value_column
        this.fert_nh4_to_soil[i - 1] = value_column
        this.fert_nh4_to_soil[i - 1] = value_column
        this.manure_nh4_runoff[i - 1] = value_column
        this.fert_nh4_runoff[i - 1] = value_column
        this.manure_n_to_sminn[i - 1] = value_column
        this.manure_n_total[i - 1] = value_column
        this.synthfert_n_to_sminn[i - 1] = value_column
        this.fan_totnin[i - 1] = value_column
        this.fan_totnout[i - 1] = value_column
    # B004 <- L9632-L9642
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_npools_yield[i - 1, k - 1] = value_column
            this.m_decomp_npools_to_fire[i - 1, k - 1] = value_column
    # B005 <- L9645-L9651
    for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_cascade_ntransfer[i - 1, l - 1] = value_column
            this.decomp_cascade_sminn_flux[i - 1, l - 1] = value_column
    # B006 <- L9653-L9660
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.decomp_npools_sourcesink[i - 1, j - 1, k - 1] = value_column
    # B007 <- L9664-L9698
    if ((_tim.nstep_mod == 0) or _elm_time_manager.is_first_restart_step()):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                for fi in range(1, num_column + 1):
                    i = filter_column[fi - 1]
                    this.m_decomp_npools_to_fire_vr[i - 1, j - 1, k - 1] = value_column
                    this.externaln_to_decomp_npools[i - 1, j - 1, k - 1] = value_column
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                for fi in range(1, num_column + 1):
                    i = filter_column[fi - 1]
                    this.decomp_npools_transport_tendency[i - 1, j - 1, k - 1] = value_column
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.no3_net_transport_vr[i - 1, j - 1] = value_column
                this.nh4_net_transport_vr[i - 1, j - 1] = value_column
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.externaln_to_decomp_delta[i - 1] = value_column
    # B008 <- L9700-L9708
    if _elm_varctl.use_crop:
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.f_nit_vr[i - 1, j - 1] = value_column
                this.f_denit_vr[i - 1, j - 1] = value_column
    return

def col_nf_zerodwt(this, bounds):
    """L9712-L9743 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    # B001 <- L9725-L9731
    for c in range(bounds.begc, bounds.endc + 1):
        this.dwt_conv_nflux[c - 1] = 0.0
        this.dwt_prod10n_gain[c - 1] = 0.0
        this.dwt_prod100n_gain[c - 1] = 0.0
        this.dwt_crop_productn_gain[c - 1] = 0.0
        this.dwt_slash_nflux[c - 1] = 0.0
    # B002 <- L9733-L9741
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for c in range(bounds.begc, bounds.endc + 1):
            this.dwt_frootn_to_litr_met_n[c - 1, j - 1] = 0.0
            this.dwt_frootn_to_litr_cel_n[c - 1, j - 1] = 0.0
            this.dwt_frootn_to_litr_lig_n[c - 1, j - 1] = 0.0
            this.dwt_livecrootn_to_cwdn[c - 1, j - 1] = 0.0
            this.dwt_deadcrootn_to_cwdn[c - 1, j - 1] = 0.0
    return

def col_nf_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L9746-L9773 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L9763-L9763
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L9765-L9769
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.fire_nloss_p2c[c - 1] = 0.0
        this.wood_harvestn[c - 1] = 0.0
    return

def col_nf_summary(this, bounds, num_soilc, filter_soilc):
    """L9776-L10032 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    j = 0
    k = 0
    l = 0
    nlev = 0
    # B001 <- L9792-L9792
    nlev = _elm_varpar.nlevdecomp
    # B002 <- L9793-L9793
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        nlev = _elm_varpar.nlevdecomp_full
    # B003 <- L9795-L9803
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.denit[c - 1] = 0.0
        this.supplement_to_sminn[c - 1] = 0.0
        this.som_n_leached[c - 1] = 0.0
        this.somn_erode[c - 1] = 0.0
        this.somn_deposit[c - 1] = 0.0
        this.somn_yield[c - 1] = 0.0
    # B004 <- L9805-L9869
    if ((not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode)))):
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            for j in range(1, nlev + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cascade_ntransfer[c - 1, k - 1] = (this.decomp_cascade_ntransfer[c - 1, k - 1] + (this.decomp_cascade_ntransfer_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
                    this.decomp_cascade_sminn_flux[c - 1, k - 1] = (this.decomp_cascade_sminn_flux[c - 1, k - 1] + (this.decomp_cascade_sminn_flux_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
        for j in range(1, nlev + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.f_nit[c - 1] = (this.f_nit[c - 1] + (this.f_nit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.f_denit[c - 1] = (this.f_denit[c - 1] + (this.f_denit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.pot_f_nit[c - 1] = (this.pot_f_nit[c - 1] + (this.pot_f_nit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.pot_f_denit[c - 1] = (this.pot_f_denit[c - 1] + (this.pot_f_denit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.f_n2o_nit[c - 1] = (this.f_n2o_nit[c - 1] + (this.f_n2o_nit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.f_n2o_denit[c - 1] = (this.f_n2o_denit[c - 1] + (this.f_n2o_denit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.smin_no3_leached[c - 1] = (this.smin_no3_leached[c - 1] + (this.smin_no3_leached_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.smin_no3_runoff[c - 1] = (this.smin_no3_runoff[c - 1] + (this.smin_no3_runoff_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.denit[c - 1] = this.f_denit[c - 1]
    # B005 <- L9871-L9880
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, nlev + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.m_decomp_npools_to_fire[c - 1, k - 1] = (this.m_decomp_npools_to_fire[c - 1, k - 1] + (this.m_decomp_npools_to_fire_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B006 <- L9883-L9894
    if _elm_varctl.ero_ccycle:
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, nlev + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_npools_yield[c - 1, l - 1] = (this.decomp_npools_yield[c - 1, l - 1] + (this.decomp_npools_yield_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B007 <- L9897-L9900
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.fire_nloss[c - 1] = this.fire_nloss_p2c[c - 1]
    # B008 <- L9901-L9908
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.fire_nloss[c - 1] = (this.fire_nloss[c - 1] + this.m_decomp_npools_to_fire[c - 1, k - 1])
    # B009 <- L9911-L9925
    if _elm_varctl.ero_ccycle:
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[k - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.somn_erode[c - 1] = (this.somn_erode[c - 1] + this.decomp_npools_erode[c - 1, k - 1])
                    this.somn_deposit[c - 1] = (this.somn_deposit[c - 1] + this.decomp_npools_deposit[c - 1, k - 1])
                    this.somn_yield[c - 1] = (this.somn_yield[c - 1] + this.decomp_npools_yield[c - 1, k - 1])
    # B010 <- L9928-L9947
    for j in range(1, nlev + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.supplement_to_sminn[c - 1] = (this.supplement_to_sminn[c - 1] + (this.supplement_to_sminn_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.sminn_input[c - 1] = (this.sminn_input[c - 1] + (((this.sminn_nh4_input_vr[c - 1, j - 1] + this.sminn_no3_input_vr[c - 1, j - 1])) * _elm_varcon.dzsoi_decomp(j)))
            this.sminn_nh4_input[c - 1] = (this.sminn_nh4_input[c - 1] + (this.sminn_nh4_input_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.sminn_no3_input[c - 1] = (this.sminn_no3_input[c - 1] + (this.sminn_no3_input_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B011 <- L9949-L9959
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.dwt_nloss[c - 1] = this.dwt_conv_nflux[c - 1]
        this.product_nloss[c - 1] = ((this.prod10n_loss[c - 1] + this.prod100n_loss[c - 1]) + this.prod1n_loss[c - 1])
    # B012 <- L9962-L9986
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.decomp_npools_leached[c - 1, l - 1] = 0.0
        if (l != _elm_varpar.i_cwd):
            for j in range(1, nlev + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_npools_leached[c - 1, l - 1] = (this.decomp_npools_leached[c - 1, l - 1] + (this.decomp_npools_transport_tendency[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                    this.bgc_npool_inputs[c - 1, l - 1] = (this.bgc_npool_inputs[c - 1, l - 1] + (((this.bgc_npool_ext_inputs_vr[c - 1, j - 1, l - 1] - this.bgc_npool_ext_loss_vr[c - 1, j - 1, l - 1])) * _elm_varcon.dzsoi_decomp(j)))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.som_n_leached[c - 1] = (this.som_n_leached[c - 1] + this.decomp_npools_leached[c - 1, l - 1])
    # B013 <- L9989-L10013
    if (not _elm_varctl.use_fates):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.plant_to_litter_nflux[c - 1] = 0.0
            this.plant_to_cwd_nflux[c - 1] = 0.0
            for j in range(1, nlev + 1):
                this.plant_to_litter_nflux[c - 1] = (((((((((this.plant_to_litter_nflux[c - 1] + (this.phenology_n_to_litr_met_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_n_to_litr_cel_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_n_to_litr_lig_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_n_to_litr_met_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_n_to_litr_cel_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_n_to_litr_lig_n[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_n_to_litr_met_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_n_to_litr_cel_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_n_to_litr_lig_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.plant_to_cwd_nflux[c - 1] = ((this.plant_to_cwd_nflux[c - 1] + (this.gap_mortality_n_to_cwdn[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.fire_mortality_n_to_cwdn[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B014 <- L10015-L10025
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.smin_no3_to_plant[c - 1] = 0.0
        this.smin_nh4_to_plant[c - 1] = 0.0
        for j in range(1, nlev + 1):
            this.smin_no3_to_plant[c - 1] = (this.smin_no3_to_plant[c - 1] + (this.smin_no3_to_plant_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.smin_nh4_to_plant[c - 1] = (this.smin_nh4_to_plant[c - 1] + (this.smin_nh4_to_plant_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B015 <- L10028-L10030 AGENT_QUEUE: type-bound call this%summaryint with arguments
    raise NotImplementedError('type-bound call this%summaryint with arguments')  # B015
    return

def col_nf_summaryint(this, bounds, num_soilc, filter_soilc):
    """L10035-L10235 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    l = 0
    fc = 0
    dtime = 0.0
    # B001 <- L10053-L10053
    dtime = np.float64(_elm_time_manager.get_step_size())
    # B002 <- L10055-L10070
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.f_nit[c - 1] = 0.0
        this.f_denit[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            this.f_nit_vr[c - 1, j - 1] = 0.0
            this.f_nit[c - 1] = (this.f_nit[c - 1] + (this.f_nit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.f_denit_vr[c - 1, j - 1] = 0.0
            this.f_denit[c - 1] = (this.f_denit[c - 1] + (this.f_denit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
        this.denit[c - 1] = this.f_denit[c - 1]
    # B003 <- L10073-L10123
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.f_n2_soil[c - 1] = 0.0
        this.f_n2o_soil[c - 1] = 0.0
        this.f_ngas_decomp[c - 1] = 0.0
        this.f_ngas_nitri[c - 1] = 0.0
        this.f_ngas_denit[c - 1] = 0.0
        this.smin_no3_leached[c - 1] = 0.0
        this.smin_no3_runoff[c - 1] = 0.0
        this.sminn_leached[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            this.f_n2_soil[c - 1] = (this.f_n2_soil[c - 1] + (this.f_n2_soil_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.f_n2o_soil[c - 1] = (this.f_n2o_soil[c - 1] + (this.f_n2o_soil_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.f_ngas_decomp[c - 1] = (this.f_ngas_decomp[c - 1] + (this.f_ngas_decomp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.f_ngas_nitri[c - 1] = (this.f_ngas_nitri[c - 1] + (this.f_ngas_nitri_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.f_ngas_denit[c - 1] = (this.f_ngas_denit[c - 1] + (this.f_ngas_denit_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.smin_no3_leached[c - 1] = (this.smin_no3_leached[c - 1] + (this.no3_net_transport_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            if (not _elm_varctl.pf_hmode):
                this.smin_no3_leached[c - 1] = (this.smin_no3_leached[c - 1] + (this.smin_no3_leached_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.smin_no3_runoff[c - 1] = (this.smin_no3_runoff[c - 1] + (this.smin_no3_runoff_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.sminn_leached_vr[c - 1, j - 1] = ((this.smin_no3_leached_vr[c - 1, j - 1] + this.smin_no3_runoff_vr[c - 1, j - 1]) + (this.nh4_net_transport_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.sminn_leached[c - 1] = (this.sminn_leached[c - 1] + (this.sminn_leached_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
        this.denit[c - 1] = this.f_ngas_denit[c - 1]
        this.f_n2o_nit[c - 1] = (this.f_ngas_decomp[c - 1] + this.f_ngas_nitri[c - 1])
    # B004 <- L10128-L10139
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externaln_to_decomp_delta[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for l in range(1, _elm_varpar.ndecomp_pools + 1):
                this.externaln_to_decomp_delta[c - 1] = (this.externaln_to_decomp_delta[c - 1] + (this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B005 <- L10143-L10146
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externaln_to_decomp_npools[c - 1, 0:_elm_varpar.nlevdecomp_full, 0:_elm_varpar.ndecomp_pools] = 0.0
    # B006 <- L10149-L10206
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for l in range(1, _elm_varpar.ndecomp_pools + 1):
                if (l == _elm_varpar.i_met_lit):
                    this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] = (((((this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] + this.phenology_n_to_litr_met_n[c - 1, j - 1]) + this.dwt_frootn_to_litr_met_n[c - 1, j - 1]) + this.gap_mortality_n_to_litr_met_n[c - 1, j - 1]) + this.harvest_n_to_litr_met_n[c - 1, j - 1]) + this.m_n_to_litr_met_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_cel_lit):
                    this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] = (((((this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] + this.phenology_n_to_litr_cel_n[c - 1, j - 1]) + this.dwt_frootn_to_litr_cel_n[c - 1, j - 1]) + this.gap_mortality_n_to_litr_cel_n[c - 1, j - 1]) + this.harvest_n_to_litr_cel_n[c - 1, j - 1]) + this.m_n_to_litr_cel_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_lig_lit):
                    this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] = (((((this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] + this.phenology_n_to_litr_lig_n[c - 1, j - 1]) + this.dwt_frootn_to_litr_lig_n[c - 1, j - 1]) + this.gap_mortality_n_to_litr_lig_n[c - 1, j - 1]) + this.harvest_n_to_litr_lig_n[c - 1, j - 1]) + this.m_n_to_litr_lig_fire[c - 1, j - 1])
                elif (l == _elm_varpar.i_cwd):
                    this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] = (((((this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] + this.dwt_livecrootn_to_cwdn[c - 1, j - 1]) + this.dwt_deadcrootn_to_cwdn[c - 1, j - 1]) + this.gap_mortality_n_to_cwdn[c - 1, j - 1]) + this.harvest_n_to_cwdn[c - 1, j - 1]) + this.fire_mortality_n_to_cwdn[c - 1, j - 1])
                this.externaln_to_decomp_delta[c - 1] = (this.externaln_to_decomp_delta[c - 1] - (this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                if (abs(this.externaln_to_decomp_npools[c - 1, j - 1, l - 1]) <= F_1PEM21):
                    this.externaln_to_decomp_npools[c - 1, j - 1, l - 1] = 0.0
    # B007 <- L10212-L10227
    if (not _elm_varctl.pf_hmode):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.no3_net_transport_vr[c - 1, j - 1] = (this.smin_no3_runoff_vr[c - 1, j - 1] + this.smin_no3_leached_vr[c - 1, j - 1])
    else:
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.no3_net_transport_vr[c - 1, j - 1] = 0.0
    # B008 <- L10230-L10233
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externaln_to_decomp_delta[c - 1] = (-this.externaln_to_decomp_delta[c - 1])
    return

def col_nf_clean(this):
    """L10238-L10244 subroutine (machine-translated)."""
    return

def col_pf_init(this, begc, endc):
    """L10249-L10966 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    k = 0
    l = 0
    fieldname = ''
    longname = ''
    vr_suffix = ''
    aa = ''
    data2dptr = None
    data1dptr = None
    c = 0
    fc = 0
    num_special_col = 0
    special_col = np.zeros((endc - begc + 1,), dtype=np.int32)
    # B001 <- L10271-L10271
    this.pdep_to_sminp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B002 <- L10271-L10271
    this.pdep_to_sminp[:] = SPVAL
    # B003 <- L10272-L10272
    this.fert_p_to_sminp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B004 <- L10272-L10272
    this.fert_p_to_sminp[:] = SPVAL
    # B005 <- L10273-L10273
    this.hrv_deadstemp_to_prod10p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B006 <- L10273-L10273
    this.hrv_deadstemp_to_prod10p[:] = SPVAL
    # B007 <- L10274-L10274
    this.hrv_deadstemp_to_prod100p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B008 <- L10274-L10274
    this.hrv_deadstemp_to_prod100p[:] = SPVAL
    # B009 <- L10275-L10275
    this.hrv_cropp_to_prod1p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B010 <- L10275-L10275
    this.hrv_cropp_to_prod1p[:] = SPVAL
    # B011 <- L10276-L10276
    this.sminp_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B012 <- L10276-L10276
    this.sminp_to_plant[:] = SPVAL
    # B013 <- L10277-L10277
    this.potential_immob_p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B014 <- L10277-L10277
    this.potential_immob_p[:] = SPVAL
    # B015 <- L10278-L10278
    this.actual_immob_p = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B016 <- L10278-L10278
    this.actual_immob_p[:] = SPVAL
    # B017 <- L10279-L10279
    this.gross_pmin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B018 <- L10279-L10279
    this.gross_pmin[:] = SPVAL
    # B019 <- L10280-L10280
    this.net_pmin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B020 <- L10280-L10280
    this.net_pmin[:] = SPVAL
    # B021 <- L10281-L10281
    this.supplement_to_sminp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B022 <- L10281-L10281
    this.supplement_to_sminp[:] = SPVAL
    # B023 <- L10282-L10282
    this.prod1p_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B024 <- L10282-L10282
    this.prod1p_loss[:] = SPVAL
    # B025 <- L10283-L10283
    this.prod10p_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B026 <- L10283-L10283
    this.prod10p_loss[:] = SPVAL
    # B027 <- L10284-L10284
    this.prod100p_loss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B028 <- L10284-L10284
    this.prod100p_loss[:] = SPVAL
    # B029 <- L10285-L10285
    this.product_ploss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B030 <- L10285-L10285
    this.product_ploss[:] = SPVAL
    # B031 <- L10286-L10286
    this.pinputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B032 <- L10286-L10286
    this.pinputs[:] = SPVAL
    # B033 <- L10287-L10287
    this.poutputs = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B034 <- L10287-L10287
    this.poutputs[:] = SPVAL
    # B035 <- L10288-L10288
    this.fire_ploss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B036 <- L10288-L10288
    this.fire_ploss[:] = SPVAL
    # B037 <- L10289-L10289
    this.fire_decomp_ploss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B038 <- L10289-L10289
    this.fire_decomp_ploss[:] = SPVAL
    # B039 <- L10290-L10290
    this.fire_ploss_p2c = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B040 <- L10290-L10290
    this.fire_ploss_p2c[:] = SPVAL
    # B041 <- L10291-L10291
    this.som_p_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B042 <- L10291-L10291
    this.som_p_leached[:] = SPVAL
    # B043 <- L10292-L10292
    this.somp_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B044 <- L10292-L10292
    this.somp_erode[:] = SPVAL
    # B045 <- L10293-L10293
    this.somp_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B046 <- L10293-L10293
    this.somp_deposit[:] = SPVAL
    # B047 <- L10294-L10294
    this.somp_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B048 <- L10294-L10294
    this.somp_yield[:] = SPVAL
    # B049 <- L10295-L10295
    this.labilep_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B050 <- L10295-L10295
    this.labilep_erode[:] = SPVAL
    # B051 <- L10296-L10296
    this.labilep_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B052 <- L10296-L10296
    this.labilep_deposit[:] = SPVAL
    # B053 <- L10297-L10297
    this.labilep_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B054 <- L10297-L10297
    this.labilep_yield[:] = SPVAL
    # B055 <- L10298-L10298
    this.secondp_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B056 <- L10298-L10298
    this.secondp_erode[:] = SPVAL
    # B057 <- L10299-L10299
    this.secondp_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B058 <- L10299-L10299
    this.secondp_deposit[:] = SPVAL
    # B059 <- L10300-L10300
    this.secondp_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B060 <- L10300-L10300
    this.secondp_yield[:] = SPVAL
    # B061 <- L10301-L10301
    this.occlp_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B062 <- L10301-L10301
    this.occlp_erode[:] = SPVAL
    # B063 <- L10302-L10302
    this.occlp_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B064 <- L10302-L10302
    this.occlp_deposit[:] = SPVAL
    # B065 <- L10303-L10303
    this.occlp_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B066 <- L10303-L10303
    this.occlp_yield[:] = SPVAL
    # B067 <- L10304-L10304
    this.primp_erode = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B068 <- L10304-L10304
    this.primp_erode[:] = SPVAL
    # B069 <- L10305-L10305
    this.primp_deposit = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B070 <- L10305-L10305
    this.primp_deposit[:] = SPVAL
    # B071 <- L10306-L10306
    this.primp_yield = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B072 <- L10306-L10306
    this.primp_yield[:] = SPVAL
    # B073 <- L10307-L10307
    this.m_p_to_litr_met_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B074 <- L10307-L10307
    this.m_p_to_litr_met_fire[:, :] = SPVAL
    # B075 <- L10308-L10308
    this.m_p_to_litr_cel_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B076 <- L10308-L10308
    this.m_p_to_litr_cel_fire[:, :] = SPVAL
    # B077 <- L10309-L10309
    this.m_p_to_litr_lig_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B078 <- L10309-L10309
    this.m_p_to_litr_lig_fire[:, :] = SPVAL
    # B079 <- L10310-L10310
    this.potential_immob_p_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B080 <- L10310-L10310
    this.potential_immob_p_vr[:, :] = SPVAL
    # B081 <- L10311-L10311
    this.actual_immob_p_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B082 <- L10311-L10311
    this.actual_immob_p_vr[:, :] = SPVAL
    # B083 <- L10312-L10312
    this.sminp_to_plant_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B084 <- L10312-L10312
    this.sminp_to_plant_vr[:, :] = SPVAL
    # B085 <- L10313-L10313
    this.net_mineralization_p_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B086 <- L10313-L10313
    this.net_mineralization_p_vr[:, :] = SPVAL
    # B087 <- L10314-L10314
    this.supplement_to_sminp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B088 <- L10314-L10314
    this.supplement_to_sminp_vr[:, :] = SPVAL
    # B089 <- L10315-L10315
    this.gross_pmin_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B090 <- L10315-L10315
    this.gross_pmin_vr[:, :] = SPVAL
    # B091 <- L10316-L10316
    this.net_pmin_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B092 <- L10316-L10316
    this.net_pmin_vr[:, :] = SPVAL
    # B093 <- L10317-L10317
    this.biochem_pmin_to_ecosysp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B094 <- L10317-L10317
    this.biochem_pmin_to_ecosysp_vr[:, :] = SPVAL
    # B095 <- L10318-L10318
    this.biochem_pmin_ppools_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B096 <- L10318-L10318
    this.biochem_pmin_ppools_vr[:, :, :] = SPVAL
    # B097 <- L10319-L10319
    this.biochem_pmin_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B098 <- L10319-L10319
    this.biochem_pmin_vr[:, :] = SPVAL
    # B099 <- L10320-L10320
    this.biochem_pmin = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B100 <- L10320-L10320
    this.biochem_pmin[:] = SPVAL
    # B101 <- L10321-L10321
    this.biochem_pmin_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B102 <- L10321-L10321
    this.biochem_pmin_to_plant[:] = SPVAL
    # B103 <- L10322-L10322
    this.dwt_slash_pflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B104 <- L10322-L10322
    this.dwt_slash_pflux[:] = SPVAL
    # B105 <- L10323-L10323
    this.dwt_conv_pflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B106 <- L10323-L10323
    this.dwt_conv_pflux[:] = SPVAL
    # B107 <- L10324-L10324
    this.dwt_prod10p_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B108 <- L10324-L10324
    this.dwt_prod10p_gain[:] = SPVAL
    # B109 <- L10325-L10325
    this.dwt_prod100p_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B110 <- L10325-L10325
    this.dwt_prod100p_gain[:] = SPVAL
    # B111 <- L10326-L10326
    this.dwt_crop_productp_gain = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B112 <- L10326-L10326
    this.dwt_crop_productp_gain[:] = SPVAL
    # B113 <- L10327-L10327
    this.dwt_ploss = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B114 <- L10327-L10327
    this.dwt_ploss[:] = SPVAL
    # B115 <- L10328-L10328
    this.wood_harvestp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B116 <- L10328-L10328
    this.wood_harvestp[:] = SPVAL
    # B117 <- L10329-L10329
    this.dwt_frootp_to_litr_met_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B118 <- L10329-L10329
    this.dwt_frootp_to_litr_met_p[:, :] = SPVAL
    # B119 <- L10330-L10330
    this.dwt_frootp_to_litr_cel_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B120 <- L10330-L10330
    this.dwt_frootp_to_litr_cel_p[:, :] = SPVAL
    # B121 <- L10331-L10331
    this.dwt_frootp_to_litr_lig_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B122 <- L10331-L10331
    this.dwt_frootp_to_litr_lig_p[:, :] = SPVAL
    # B123 <- L10332-L10332
    this.dwt_livecrootp_to_cwdp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B124 <- L10332-L10332
    this.dwt_livecrootp_to_cwdp[:, :] = SPVAL
    # B125 <- L10333-L10333
    this.dwt_deadcrootp_to_cwdp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B126 <- L10333-L10333
    this.dwt_deadcrootp_to_cwdp[:, :] = SPVAL
    # B127 <- L10334-L10334
    this.decomp_cascade_ptransfer_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B128 <- L10334-L10334
    this.decomp_cascade_ptransfer_vr[:, :, :] = SPVAL
    # B129 <- L10335-L10335
    this.decomp_cascade_sminp_flux_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B130 <- L10335-L10335
    this.decomp_cascade_sminp_flux_vr[:, :, :] = SPVAL
    # B131 <- L10336-L10336
    this.m_decomp_ppools_to_fire_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B132 <- L10336-L10336
    this.m_decomp_ppools_to_fire_vr[:, :, :] = SPVAL
    # B133 <- L10337-L10337
    this.decomp_cascade_ptransfer = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B134 <- L10337-L10337
    this.decomp_cascade_ptransfer[:, :] = SPVAL
    # B135 <- L10338-L10338
    this.decomp_cascade_sminp_flux = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B136 <- L10338-L10338
    this.decomp_cascade_sminp_flux[:, :] = SPVAL
    # B137 <- L10339-L10339
    this.m_decomp_ppools_to_fire = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B138 <- L10339-L10339
    this.m_decomp_ppools_to_fire[:, :] = SPVAL
    # B139 <- L10340-L10340
    this.phenology_p_to_litr_met_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B140 <- L10340-L10340
    this.phenology_p_to_litr_met_p[:, :] = SPVAL
    # B141 <- L10341-L10341
    this.phenology_p_to_litr_cel_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B142 <- L10341-L10341
    this.phenology_p_to_litr_cel_p[:, :] = SPVAL
    # B143 <- L10342-L10342
    this.phenology_p_to_litr_lig_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B144 <- L10342-L10342
    this.phenology_p_to_litr_lig_p[:, :] = SPVAL
    # B145 <- L10343-L10343
    this.gap_mortality_p_to_litr_met_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B146 <- L10343-L10343
    this.gap_mortality_p_to_litr_met_p[:, :] = SPVAL
    # B147 <- L10344-L10344
    this.gap_mortality_p_to_litr_cel_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B148 <- L10344-L10344
    this.gap_mortality_p_to_litr_cel_p[:, :] = SPVAL
    # B149 <- L10345-L10345
    this.gap_mortality_p_to_litr_lig_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B150 <- L10345-L10345
    this.gap_mortality_p_to_litr_lig_p[:, :] = SPVAL
    # B151 <- L10346-L10346
    this.gap_mortality_p_to_cwdp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B152 <- L10346-L10346
    this.gap_mortality_p_to_cwdp[:, :] = SPVAL
    # B153 <- L10347-L10347
    this.fire_mortality_p_to_cwdp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B154 <- L10347-L10347
    this.fire_mortality_p_to_cwdp[:, :] = SPVAL
    # B155 <- L10348-L10348
    this.harvest_p_to_litr_met_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B156 <- L10348-L10348
    this.harvest_p_to_litr_met_p[:, :] = SPVAL
    # B157 <- L10349-L10349
    this.harvest_p_to_litr_cel_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B158 <- L10349-L10349
    this.harvest_p_to_litr_cel_p[:, :] = SPVAL
    # B159 <- L10350-L10350
    this.harvest_p_to_litr_lig_p = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B160 <- L10350-L10350
    this.harvest_p_to_litr_lig_p[:, :] = SPVAL
    # B161 <- L10351-L10351
    this.harvest_p_to_cwdp = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B162 <- L10351-L10351
    this.harvest_p_to_cwdp[:, :] = SPVAL
    # B163 <- L10352-L10352
    this.primp_to_labilep_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B164 <- L10352-L10352
    this.primp_to_labilep_vr[:, :] = SPVAL
    # B165 <- L10353-L10353
    this.primp_to_labilep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B166 <- L10353-L10353
    this.primp_to_labilep[:] = SPVAL
    # B167 <- L10354-L10354
    this.labilep_to_secondp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B168 <- L10354-L10354
    this.labilep_to_secondp_vr[:, :] = SPVAL
    # B169 <- L10355-L10355
    this.labilep_to_secondp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B170 <- L10355-L10355
    this.labilep_to_secondp[:] = SPVAL
    # B171 <- L10356-L10356
    this.secondp_to_labilep_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B172 <- L10356-L10356
    this.secondp_to_labilep_vr[:, :] = SPVAL
    # B173 <- L10357-L10357
    this.secondp_to_labilep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B174 <- L10357-L10357
    this.secondp_to_labilep[:] = SPVAL
    # B175 <- L10358-L10358
    this.secondp_to_occlp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B176 <- L10358-L10358
    this.secondp_to_occlp_vr[:, :] = SPVAL
    # B177 <- L10359-L10359
    this.secondp_to_occlp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B178 <- L10359-L10359
    this.secondp_to_occlp[:] = SPVAL
    # B179 <- L10360-L10360
    this.sminp_leached_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B180 <- L10360-L10360
    this.sminp_leached_vr[:, :] = SPVAL
    # B181 <- L10361-L10361
    this.sminp_leached = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B182 <- L10361-L10361
    this.sminp_leached[:] = SPVAL
    # B183 <- L10362-L10362
    this.sminp_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B184 <- L10362-L10362
    this.sminp_runoff[:] = SPVAL
    # B185 <- L10363-L10363
    this.som_p_runoff = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B186 <- L10363-L10363
    this.som_p_runoff[:] = SPVAL
    # B187 <- L10364-L10364
    this.decomp_ppools_leached = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B188 <- L10364-L10364
    this.decomp_ppools_leached[:, :] = SPVAL
    # B189 <- L10365-L10365
    this.decomp_ppools_transport_tendency = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B190 <- L10365-L10365
    this.decomp_ppools_transport_tendency[:, :, :] = SPVAL
    # B191 <- L10366-L10366
    this.decomp_ppools_sourcesink = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B192 <- L10366-L10366
    this.decomp_ppools_sourcesink[:, :, :] = SPVAL
    # B193 <- L10367-L10367
    this.labilep_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B194 <- L10367-L10367
    this.labilep_yield_vr[:, :] = SPVAL
    # B195 <- L10368-L10368
    this.secondp_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B196 <- L10368-L10368
    this.secondp_yield_vr[:, :] = SPVAL
    # B197 <- L10369-L10369
    this.occlp_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B198 <- L10369-L10369
    this.occlp_yield_vr[:, :] = SPVAL
    # B199 <- L10370-L10370
    this.primp_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B200 <- L10370-L10370
    this.primp_yield_vr[:, :] = SPVAL
    # B201 <- L10371-L10371
    this.decomp_ppools_erode = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B202 <- L10371-L10371
    this.decomp_ppools_erode[:, :] = SPVAL
    # B203 <- L10372-L10372
    this.decomp_ppools_deposit = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B204 <- L10372-L10372
    this.decomp_ppools_deposit[:, :] = SPVAL
    # B205 <- L10373-L10373
    this.decomp_ppools_yield = np.zeros(((endc) - (begc) + 1, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B206 <- L10373-L10373
    this.decomp_ppools_yield[:, :] = SPVAL
    # B207 <- L10374-L10374
    this.decomp_ppools_yield_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B208 <- L10374-L10374
    this.decomp_ppools_yield_vr[:, :, :] = SPVAL
    # B209 <- L10375-L10375
    this.adsorb_to_labilep_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B210 <- L10375-L10375
    this.adsorb_to_labilep_vr[:, :] = SPVAL
    # B211 <- L10376-L10376
    this.desorb_to_solutionp_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B212 <- L10376-L10376
    this.desorb_to_solutionp_vr[:, :] = SPVAL
    # B213 <- L10377-L10377
    this.adsorb_to_labilep = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B214 <- L10377-L10377
    this.adsorb_to_labilep[:] = SPVAL
    # B215 <- L10378-L10378
    this.desorb_to_solutionp = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B216 <- L10378-L10378
    this.desorb_to_solutionp[:] = SPVAL
    # B217 <- L10379-L10379
    this.pmpf_decomp_cascade = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp, _elm_varpar.ndecomp_cascade_transitions), dtype=np.float64)
    # B218 <- L10379-L10379
    this.pmpf_decomp_cascade[:, :, :] = SPVAL
    # B219 <- L10380-L10380
    this.plant_p_uptake_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B220 <- L10380-L10380
    this.plant_p_uptake_flux[:] = SPVAL
    # B221 <- L10381-L10381
    this.soil_p_immob_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B222 <- L10381-L10381
    this.soil_p_immob_flux[:] = SPVAL
    # B223 <- L10382-L10382
    this.soil_p_immob_flux_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B224 <- L10382-L10382
    this.soil_p_immob_flux_vr[:, :] = SPVAL
    # B225 <- L10383-L10383
    this.soil_p_grossmin_flux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B226 <- L10383-L10383
    this.soil_p_grossmin_flux[:] = SPVAL
    # B227 <- L10384-L10384
    this.smin_p_to_plant = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B228 <- L10384-L10384
    this.smin_p_to_plant[:] = SPVAL
    # B229 <- L10385-L10385
    this.plant_to_litter_pflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B230 <- L10385-L10385
    this.plant_to_litter_pflux[:] = 0.0
    # B231 <- L10386-L10386
    this.plant_to_cwd_pflux = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B232 <- L10386-L10386
    this.plant_to_cwd_pflux[:] = SPVAL
    # B233 <- L10387-L10387
    this.plant_pdemand = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B234 <- L10387-L10387
    this.plant_pdemand[:] = SPVAL
    # B235 <- L10388-L10388
    this.plant_pdemand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B236 <- L10388-L10388
    this.plant_pdemand_vr[:, :] = SPVAL
    # B237 <- L10389-L10389
    this.col_plant_pdemand_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp), dtype=np.float64)
    # B238 <- L10389-L10389
    this.col_plant_pdemand_vr[:, :] = SPVAL
    # B239 <- L10390-L10390
    this.externalp_to_decomp_ppools = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full, _elm_varpar.ndecomp_pools), dtype=np.float64)
    # B240 <- L10390-L10390
    this.externalp_to_decomp_ppools[:, :, :] = SPVAL
    # B241 <- L10391-L10391
    this.externalp_to_decomp_delta = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B242 <- L10391-L10391
    this.externalp_to_decomp_delta[:] = SPVAL
    # B243 <- L10392-L10392
    this.sminp_net_transport_vr = np.zeros(((endc) - (begc) + 1, _elm_varpar.nlevdecomp_full), dtype=np.float64)
    # B244 <- L10392-L10392
    this.sminp_net_transport_vr[:, :] = SPVAL
    # B245 <- L10393-L10393
    this.sminp_net_transport_delta = np.zeros(((endc) - (begc) + 1,), dtype=np.float64)
    # B246 <- L10393-L10393
    this.sminp_net_transport_delta[:] = SPVAL
    # B247 <- L10399-L10403
    if (_elm_varpar.nlevdecomp > 1):
        vr_suffix = '_vr'
    else:
        vr_suffix = ''
    # B248 <- L10405-L10405
    this.pdep_to_sminp[begc - 1:endc] = SPVAL
    # B249 <- L10406-L10408
    pass  # hist_addfld1d (infra stub)
    # B250 <- L10411-L10447
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_cndecompcascadecontype.decomp_cascade_con.is_litter[k - 1] or ((_cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1] and ((not _elm_varctl.use_fates))))):
            this.m_decomp_ppools_to_fire[begc - 1:endc, k - 1] = SPVAL
            data1dptr = this.m_decomp_ppools_to_fire[:, k - 1]  # ptr alias (view)
            fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'P_TO_FIRE')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P fire loss')
            pass  # hist_addfld1d (infra stub)
            if (_elm_varpar.nlevdecomp_full > 1):
                this.m_decomp_ppools_to_fire_vr[begc - 1:endc, :, k - 1] = SPVAL
                data2dptr = this.m_decomp_ppools_to_fire_vr[:, :, k - 1]  # ptr alias (view)
                fieldname = ((('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'P_TO_FIRE') + _f_trim(vr_suffix))
                longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P fire loss')
                pass  # hist_addfld_decomp (infra stub)
        if (k >= I_5):
            if (_elm_varpar.nlevdecomp_full > 1):
                this.biochem_pmin_ppools_vr[begc - 1:endc, :, k - 1] = SPVAL
                data2dptr = this.biochem_pmin_ppools_vr[:, :, k - 1]  # ptr alias (view)
                aa = _f_fmt_write('(i1)', k)
                fieldname = (('BIOCHEM_PMIN_PPOOL' + aa) + _f_trim(vr_suffix))
                longname = ('Biochemical mineralization of ppool' + aa)
                pass  # hist_addfld_decomp (infra stub)
    # B251 <- L10449-L10527
    for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        if (_fstr_eq(_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]), '')):
            break
        if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
            this.decomp_cascade_sminp_flux[begc - 1:endc, l - 1] = SPVAL
            data1dptr = this.decomp_cascade_sminp_flux[:, l - 1]  # ptr alias (view)
            if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                fieldname = ((('SMINP_TO_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'P_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                longname = ((('mineral P flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]))
            else:
                fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'P_TO_SMINP')
                longname = ('mineral P flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
            pass  # hist_addfld1d (infra stub)
        if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
            this.decomp_cascade_ptransfer[begc - 1:endc, l - 1] = SPVAL
            data1dptr = this.decomp_cascade_ptransfer[:, l - 1]  # ptr alias (view)
            fieldname = (((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'P_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'P')
            longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' P to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' N')
            pass  # hist_addfld1d (infra stub)
        if (_elm_varpar.nlevdecomp_full > 1):
            if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]):
                this.decomp_cascade_sminp_flux_vr[begc - 1:endc, :, l - 1] = SPVAL
                data2dptr = this.decomp_cascade_sminp_flux_vr[:, :, l - 1]  # ptr alias (view)
                if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                    fieldname = (((('SMINP_TO_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'P_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_short[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + _f_trim(vr_suffix))
                    longname = ((('mineral P flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + 'to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1]))
                else:
                    fieldname = ((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'P_TO_SMINP') + _f_trim(vr_suffix))
                    longname = ('mineral P flux for decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]))
                pass  # hist_addfld_decomp (infra stub)
            if (_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] != 0):
                this.decomp_cascade_ptransfer_vr[begc - 1:endc, :, l - 1] = SPVAL
                data2dptr = this.decomp_cascade_ptransfer_vr[:, :, l - 1]  # ptr alias (view)
                fieldname = ((((_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1]) + 'P_TO_') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + 'P') + _f_trim(vr_suffix))
                longname = (((('decomp. of ' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_donor_pool[l - 1] - 1])) + ' P to ') + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[_cndecompcascadecontype.decomp_cascade_con.cascade_receiver_pool[l - 1] - 1])) + ' P')
                pass  # hist_addfld_decomp (infra stub)
    # B252 <- L10529-L10529
    this.som_p_leached[begc - 1:endc] = SPVAL
    # B253 <- L10530-L10532
    pass  # hist_addfld1d (infra stub)
    # B254 <- L10534-L10553
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if (_fstr_eq(_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]), '')):
            break
        if (not _cndecompcascadecontype.decomp_cascade_con.is_cwd[k - 1]):
            this.decomp_ppools_leached[begc - 1:endc, k - 1] = SPVAL
            data1dptr = this.decomp_ppools_leached[:, k - 1]  # ptr alias (view)
            fieldname = (('M_' + _f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1])) + 'P_TO_LEACHING')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P leaching loss')
            pass  # hist_addfld1d (infra stub)
            this.decomp_ppools_transport_tendency[begc - 1:endc, :, k - 1] = SPVAL
            data2dptr = this.decomp_ppools_transport_tendency[:, :, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'P_TNDNCY_VERT_TRANSPORT')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P tendency due to vertical transport')
            pass  # hist_addfld_decomp (infra stub)
    # B255 <- L10555-L10555
    this.somp_erode[begc - 1:endc] = SPVAL
    # B256 <- L10556-L10558
    pass  # hist_addfld1d (infra stub)
    # B257 <- L10560-L10560
    this.somp_deposit[begc - 1:endc] = SPVAL
    # B258 <- L10561-L10563
    pass  # hist_addfld1d (infra stub)
    # B259 <- L10565-L10565
    this.somp_yield[begc - 1:endc] = SPVAL
    # B260 <- L10566-L10568
    pass  # hist_addfld1d (infra stub)
    # B261 <- L10570-L10570
    this.decomp_ppools_erode[begc - 1:endc, :] = SPVAL
    # B262 <- L10571-L10571
    this.decomp_ppools_deposit[begc - 1:endc, :] = SPVAL
    # B263 <- L10572-L10572
    this.decomp_ppools_yield[begc - 1:endc, :] = SPVAL
    # B264 <- L10573-L10596
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        if _cndecompcascadecontype.decomp_cascade_con.is_soil[k - 1]:
            data1dptr = this.decomp_ppools_erode[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'P_ERO')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P detachment')
            pass  # hist_addfld1d (infra stub)
            data1dptr = this.decomp_ppools_deposit[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'P_DEP')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P hillslope redeposition')
            pass  # hist_addfld1d (infra stub)
            data1dptr = this.decomp_ppools_yield[:, k - 1]  # ptr alias (view)
            fieldname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_history[k - 1]) + 'P_YLD')
            longname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_long[k - 1]) + ' P erosional loss to inland waters')
            pass  # hist_addfld1d (infra stub)
    # B265 <- L10598-L10598
    this.primp_to_labilep[begc - 1:endc] = SPVAL
    # B266 <- L10599-L10601
    pass  # hist_addfld1d (infra stub)
    # B267 <- L10603-L10608
    if (_elm_varpar.nlevdecomp_full > 1):
        this.primp_to_labilep_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B268 <- L10610-L10610
    this.labilep_to_secondp[begc - 1:endc] = SPVAL
    # B269 <- L10611-L10613
    pass  # hist_addfld1d (infra stub)
    # B270 <- L10615-L10620
    if (_elm_varpar.nlevdecomp_full > 1):
        this.labilep_to_secondp_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B271 <- L10623-L10623
    this.secondp_to_labilep[begc - 1:endc] = SPVAL
    # B272 <- L10624-L10626
    pass  # hist_addfld1d (infra stub)
    # B273 <- L10628-L10633
    if (_elm_varpar.nlevdecomp_full > 1):
        this.secondp_to_labilep_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B274 <- L10635-L10635
    this.secondp_to_occlp[begc - 1:endc] = SPVAL
    # B275 <- L10636-L10638
    pass  # hist_addfld1d (infra stub)
    # B276 <- L10640-L10645
    if (_elm_varpar.nlevdecomp_full > 1):
        this.secondp_to_occlp_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B277 <- L10647-L10647
    this.sminp_leached[begc - 1:endc] = SPVAL
    # B278 <- L10648-L10650
    pass  # hist_addfld1d (infra stub)
    # B279 <- L10652-L10657
    if (_elm_varpar.nlevdecomp_full > 1):
        this.sminp_leached_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B280 <- L10659-L10659
    this.labilep_erode[begc - 1:endc] = SPVAL
    # B281 <- L10660-L10662
    pass  # hist_addfld1d (infra stub)
    # B282 <- L10664-L10664
    this.labilep_deposit[begc - 1:endc] = SPVAL
    # B283 <- L10665-L10667
    pass  # hist_addfld1d (infra stub)
    # B284 <- L10669-L10669
    this.labilep_yield[begc - 1:endc] = SPVAL
    # B285 <- L10670-L10672
    pass  # hist_addfld1d (infra stub)
    # B286 <- L10674-L10679
    if (_elm_varpar.nlevdecomp_full > 1):
        this.labilep_yield_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B287 <- L10681-L10681
    this.secondp_erode[begc - 1:endc] = SPVAL
    # B288 <- L10682-L10684
    pass  # hist_addfld1d (infra stub)
    # B289 <- L10686-L10686
    this.secondp_deposit[begc - 1:endc] = SPVAL
    # B290 <- L10687-L10689
    pass  # hist_addfld1d (infra stub)
    # B291 <- L10691-L10691
    this.secondp_yield[begc - 1:endc] = SPVAL
    # B292 <- L10692-L10694
    pass  # hist_addfld1d (infra stub)
    # B293 <- L10696-L10701
    if (_elm_varpar.nlevdecomp_full > 1):
        this.secondp_yield_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B294 <- L10703-L10703
    this.occlp_erode[begc - 1:endc] = SPVAL
    # B295 <- L10704-L10706
    pass  # hist_addfld1d (infra stub)
    # B296 <- L10708-L10708
    this.occlp_deposit[begc - 1:endc] = SPVAL
    # B297 <- L10709-L10711
    pass  # hist_addfld1d (infra stub)
    # B298 <- L10713-L10713
    this.occlp_yield[begc - 1:endc] = SPVAL
    # B299 <- L10714-L10716
    pass  # hist_addfld1d (infra stub)
    # B300 <- L10718-L10723
    if (_elm_varpar.nlevdecomp_full > 1):
        this.occlp_yield_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B301 <- L10725-L10725
    this.primp_erode[begc - 1:endc] = SPVAL
    # B302 <- L10726-L10728
    pass  # hist_addfld1d (infra stub)
    # B303 <- L10730-L10730
    this.primp_deposit[begc - 1:endc] = SPVAL
    # B304 <- L10731-L10733
    pass  # hist_addfld1d (infra stub)
    # B305 <- L10735-L10735
    this.primp_yield[begc - 1:endc] = SPVAL
    # B306 <- L10736-L10738
    pass  # hist_addfld1d (infra stub)
    # B307 <- L10740-L10745
    if (_elm_varpar.nlevdecomp_full > 1):
        this.primp_yield_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B308 <- L10748-L10753
    if (_elm_varpar.nlevdecomp_full > 1):
        this.potential_immob_p_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B309 <- L10755-L10760
    if (_elm_varpar.nlevdecomp_full > 1):
        this.actual_immob_p_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B310 <- L10762-L10767
    if (_elm_varpar.nlevdecomp_full > 1):
        this.sminp_to_plant_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B311 <- L10769-L10774
    if (_elm_varpar.nlevdecomp_full > 1):
        this.supplement_to_sminp_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B312 <- L10776-L10781
    if (_elm_varpar.nlevdecomp_full > 1):
        this.gross_pmin_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B313 <- L10783-L10788
    if (_elm_varpar.nlevdecomp_full > 1):
        this.net_pmin_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B314 <- L10790-L10795
    if (_elm_varpar.nlevdecomp_full > 1):
        this.biochem_pmin_vr[begc - 1:endc, :] = SPVAL
        pass  # hist_addfld_decomp (infra stub)
    # B315 <- L10797-L10797
    this.potential_immob_p[begc - 1:endc] = SPVAL
    # B316 <- L10798-L10800
    pass  # hist_addfld1d (infra stub)
    # B317 <- L10802-L10802
    this.actual_immob_p[begc - 1:endc] = SPVAL
    # B318 <- L10803-L10805
    pass  # hist_addfld1d (infra stub)
    # B319 <- L10807-L10807
    this.sminp_to_plant[begc - 1:endc] = SPVAL
    # B320 <- L10808-L10810
    pass  # hist_addfld1d (infra stub)
    # B321 <- L10812-L10812
    this.supplement_to_sminp[begc - 1:endc] = SPVAL
    # B322 <- L10813-L10815
    pass  # hist_addfld1d (infra stub)
    # B323 <- L10817-L10817
    this.gross_pmin[begc - 1:endc] = SPVAL
    # B324 <- L10818-L10820
    pass  # hist_addfld1d (infra stub)
    # B325 <- L10822-L10822
    this.net_pmin[begc - 1:endc] = SPVAL
    # B326 <- L10823-L10825
    pass  # hist_addfld1d (infra stub)
    # B327 <- L10827-L10827
    this.biochem_pmin[begc - 1:endc] = SPVAL
    # B328 <- L10828-L10830
    pass  # hist_addfld1d (infra stub)
    # B329 <- L10832-L10832
    this.biochem_pmin_to_plant[begc - 1:endc] = SPVAL
    # B330 <- L10833-L10835
    pass  # hist_addfld1d (infra stub)
    # B331 <- L10838-L10838
    this.fire_ploss[begc - 1:endc] = SPVAL
    # B332 <- L10839-L10841
    pass  # hist_addfld1d (infra stub)
    # B333 <- L10843-L10843
    this.fire_decomp_ploss[begc - 1:endc] = SPVAL
    # B334 <- L10844-L10846
    pass  # hist_addfld1d (infra stub)
    # B335 <- L10848-L10848
    this.dwt_slash_pflux[begc - 1:endc] = SPVAL
    # B336 <- L10849-L10851
    pass  # hist_addfld1d (infra stub)
    # B337 <- L10853-L10853
    this.dwt_conv_pflux[begc - 1:endc] = SPVAL
    # B338 <- L10854-L10856
    pass  # hist_addfld1d (infra stub)
    # B339 <- L10858-L10858
    this.dwt_crop_productp_gain[begc - 1:endc] = SPVAL
    # B340 <- L10859-L10861
    pass  # hist_addfld1d (infra stub)
    # B341 <- L10863-L10863
    this.dwt_prod10p_gain[begc - 1:endc] = SPVAL
    # B342 <- L10864-L10866
    pass  # hist_addfld1d (infra stub)
    # B343 <- L10868-L10868
    this.prod10p_loss[begc - 1:endc] = SPVAL
    # B344 <- L10869-L10871
    pass  # hist_addfld1d (infra stub)
    # B345 <- L10873-L10873
    this.dwt_prod100p_gain[begc - 1:endc] = SPVAL
    # B346 <- L10874-L10876
    pass  # hist_addfld1d (infra stub)
    # B347 <- L10878-L10878
    this.prod100p_loss[begc - 1:endc] = SPVAL
    # B348 <- L10879-L10881
    pass  # hist_addfld1d (infra stub)
    # B349 <- L10883-L10883
    this.prod1p_loss[begc - 1:endc] = SPVAL
    # B350 <- L10884-L10886
    pass  # hist_addfld1d (infra stub)
    # B351 <- L10888-L10888
    this.product_ploss[begc - 1:endc] = SPVAL
    # B352 <- L10889-L10891
    pass  # hist_addfld1d (infra stub)
    # B353 <- L10893-L10893
    this.dwt_frootp_to_litr_met_p[begc - 1:endc, :] = SPVAL
    # B354 <- L10894-L10896
    pass  # hist_addfld_decomp (infra stub)
    # B355 <- L10898-L10898
    this.dwt_frootp_to_litr_cel_p[begc - 1:endc, :] = SPVAL
    # B356 <- L10899-L10901
    pass  # hist_addfld_decomp (infra stub)
    # B357 <- L10903-L10903
    this.dwt_frootp_to_litr_lig_p[begc - 1:endc, :] = SPVAL
    # B358 <- L10904-L10906
    pass  # hist_addfld_decomp (infra stub)
    # B359 <- L10908-L10908
    this.dwt_livecrootp_to_cwdp[begc - 1:endc, :] = SPVAL
    # B360 <- L10909-L10911
    pass  # hist_addfld_decomp (infra stub)
    # B361 <- L10913-L10913
    this.dwt_deadcrootp_to_cwdp[begc - 1:endc, :] = SPVAL
    # B362 <- L10914-L10916
    pass  # hist_addfld_decomp (infra stub)
    # B363 <- L10918-L10918
    this.dwt_ploss[begc - 1:endc] = SPVAL
    # B364 <- L10919-L10921
    pass  # hist_addfld1d (infra stub)
    # B365 <- L10923-L10928
    if _elm_varpar.crop_prog:
        this.fert_p_to_sminp[begc - 1:endc] = SPVAL
        pass  # hist_addfld1d (infra stub)
    # B366 <- L10930-L10930
    this.plant_pdemand[begc - 1:endc] = SPVAL
    # B367 <- L10931-L10933
    pass  # hist_addfld1d (infra stub)
    # B368 <- L10935-L10935
    this.adsorb_to_labilep[begc - 1:endc] = SPVAL
    # B369 <- L10936-L10938
    pass  # hist_addfld1d (infra stub)
    # B370 <- L10940-L10940
    this.desorb_to_solutionp[begc - 1:endc] = SPVAL
    # B371 <- L10941-L10943
    pass  # hist_addfld1d (infra stub)
    # B372 <- L10948-L10948
    num_special_col = 0
    # B373 <- L10949-L10957
    for c in range(begc, endc + 1):
        l = _columntype.col_pp.landunit[c - 1]
        if _land.lun_pp.ifspecial[l - 1]:
            num_special_col = (num_special_col + 1)
            special_col[num_special_col - 1] = c
        else:
            this.col_plant_pdemand_vr[c - 1, 0:_elm_varpar.nlevdecomp] = 0.0
    # B374 <- L10959-L10962
    for fc in range(1, num_special_col + 1):
        c = special_col[fc - 1]
        this.dwt_ploss[c - 1] = 0.0
    # B375 <- L10964-L10964 AGENT_QUEUE: type-bound call this%setvalues with arguments
    raise NotImplementedError('type-bound call this%setvalues with arguments')  # B375
    return

def col_pf_restart(this, bounds, ncid, flag):
    """L10969-L11036 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    k = 0
    readvar = False
    ptr2d = None
    ptr1d = None
    varname = ''
    # B001 <- L10988-L11034
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            varname = (_f_trim(_cndecompcascadecontype.decomp_cascade_con.decomp_pool_name_restart[k - 1]) + 'external_p')
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.externalp_to_decomp_ppools[:, :, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.externalp_to_decomp_ppools[:, 0, k - 1]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                this.externalp_to_decomp_ppools[:, :, k - 1] = 0.0
        if (not _elm_varctl.pf_hmode):
            if _elm_varctl.use_vertsoilc:
                ptr2d = this.sminp_net_transport_vr[:, :]  # ptr alias (view)
                pass  # restartvar (infra stub)
            else:
                ptr1d = this.sminp_net_transport_vr[:, 0]  # ptr alias (view)
                pass  # restartvar (infra stub)
            if ((_fstr_eq(flag, 'read')) and (not readvar)):
                this.sminp_net_transport_vr[:, :] = 0.0
    return ncid

def col_pf_setvalues(this, num_column, filter_column, value_column):
    """L11039-L11232 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fi = 0
    i = 0
    j = 0
    k = 0
    l = 0
    # B001 <- L11052-L11106
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.phenology_p_to_litr_met_p[i - 1, j - 1] = value_column
            this.phenology_p_to_litr_cel_p[i - 1, j - 1] = value_column
            this.phenology_p_to_litr_lig_p[i - 1, j - 1] = value_column
            this.gap_mortality_p_to_litr_met_p[i - 1, j - 1] = value_column
            this.gap_mortality_p_to_litr_cel_p[i - 1, j - 1] = value_column
            this.gap_mortality_p_to_litr_lig_p[i - 1, j - 1] = value_column
            this.gap_mortality_p_to_cwdp[i - 1, j - 1] = value_column
            this.fire_mortality_p_to_cwdp[i - 1, j - 1] = value_column
            this.m_p_to_litr_met_fire[i - 1, j - 1] = value_column
            this.m_p_to_litr_cel_fire[i - 1, j - 1] = value_column
            this.m_p_to_litr_lig_fire[i - 1, j - 1] = value_column
            this.harvest_p_to_litr_met_p[i - 1, j - 1] = value_column
            this.harvest_p_to_litr_cel_p[i - 1, j - 1] = value_column
            this.harvest_p_to_litr_lig_p[i - 1, j - 1] = value_column
            this.harvest_p_to_cwdp[i - 1, j - 1] = value_column
            this.primp_to_labilep_vr[i - 1, j - 1] = value_column
            this.labilep_to_secondp_vr[i - 1, j - 1] = value_column
            this.secondp_to_labilep_vr[i - 1, j - 1] = value_column
            this.secondp_to_occlp_vr[i - 1, j - 1] = value_column
            this.sminp_leached_vr[i - 1, j - 1] = value_column
            this.labilep_yield_vr[i - 1, j - 1] = value_column
            this.secondp_yield_vr[i - 1, j - 1] = value_column
            this.occlp_yield_vr[i - 1, j - 1] = value_column
            this.primp_yield_vr[i - 1, j - 1] = value_column
            this.potential_immob_p_vr[i - 1, j - 1] = value_column
            this.actual_immob_p_vr[i - 1, j - 1] = value_column
            this.sminp_to_plant_vr[i - 1, j - 1] = value_column
            this.supplement_to_sminp_vr[i - 1, j - 1] = value_column
            this.gross_pmin_vr[i - 1, j - 1] = value_column
            this.net_pmin_vr[i - 1, j - 1] = value_column
            this.biochem_pmin_vr[i - 1, j - 1] = value_column
            this.biochem_pmin_to_ecosysp_vr[i - 1, j - 1] = value_column
            this.plant_pdemand_vr[i - 1, j - 1] = value_column
            this.adsorb_to_labilep_vr[i - 1, j - 1] = value_column
            this.desorb_to_solutionp_vr[i - 1, j - 1] = value_column
    # B002 <- L11108-L11165
    for fi in range(1, num_column + 1):
        i = filter_column[fi - 1]
        this.pdep_to_sminp[i - 1] = value_column
        this.fert_p_to_sminp[i - 1] = value_column
        this.hrv_deadstemp_to_prod10p[i - 1] = value_column
        this.hrv_deadstemp_to_prod100p[i - 1] = value_column
        this.hrv_cropp_to_prod1p[i - 1] = value_column
        this.prod10p_loss[i - 1] = value_column
        this.prod100p_loss[i - 1] = value_column
        this.product_ploss[i - 1] = value_column
        this.prod1p_loss[i - 1] = value_column
        this.potential_immob_p[i - 1] = value_column
        this.actual_immob_p[i - 1] = value_column
        this.sminp_to_plant[i - 1] = value_column
        this.supplement_to_sminp[i - 1] = value_column
        this.gross_pmin[i - 1] = value_column
        this.net_pmin[i - 1] = value_column
        this.biochem_pmin[i - 1] = value_column
        this.biochem_pmin_to_plant[i - 1] = value_column
        this.primp_to_labilep[i - 1] = value_column
        this.labilep_to_secondp[i - 1] = value_column
        this.secondp_to_labilep[i - 1] = value_column
        this.secondp_to_occlp[i - 1] = value_column
        this.sminp_leached[i - 1] = value_column
        this.fire_ploss[i - 1] = value_column
        this.pinputs[i - 1] = value_column
        this.poutputs[i - 1] = value_column
        this.som_p_leached[i - 1] = value_column
        this.somp_erode[i - 1] = value_column
        this.somp_deposit[i - 1] = value_column
        this.somp_yield[i - 1] = value_column
        this.labilep_erode[i - 1] = value_column
        this.labilep_deposit[i - 1] = value_column
        this.labilep_yield[i - 1] = value_column
        this.secondp_erode[i - 1] = value_column
        this.secondp_deposit[i - 1] = value_column
        this.secondp_yield[i - 1] = value_column
        this.occlp_erode[i - 1] = value_column
        this.occlp_deposit[i - 1] = value_column
        this.occlp_yield[i - 1] = value_column
        this.primp_erode[i - 1] = value_column
        this.primp_deposit[i - 1] = value_column
        this.primp_yield[i - 1] = value_column
        this.fire_ploss[i - 1] = value_column
        this.wood_harvestp[i - 1] = value_column
        this.plant_pdemand[i - 1] = value_column
        this.wood_harvestp[i - 1] = value_column
        this.adsorb_to_labilep[i - 1] = value_column
        this.desorb_to_solutionp[i - 1] = value_column
    # B003 <- L11167-L11176
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_ppools_leached[i - 1, k - 1] = value_column
            this.decomp_ppools_erode[i - 1, k - 1] = value_column
            this.decomp_ppools_deposit[i - 1, k - 1] = value_column
            this.decomp_ppools_yield[i - 1, k - 1] = value_column
            this.m_decomp_ppools_to_fire[i - 1, k - 1] = value_column
    # B004 <- L11178-L11184
    for l in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.decomp_cascade_ptransfer[i - 1, l - 1] = value_column
            this.decomp_cascade_sminp_flux[i - 1, l - 1] = value_column
    # B005 <- L11186-L11194
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.decomp_ppools_sourcesink[i - 1, j - 1, k - 1] = value_column
                this.biochem_pmin_ppools_vr[i - 1, j - 1, k - 1] = value_column
    # B006 <- L11196-L11205
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.m_decomp_ppools_to_fire_vr[i - 1, j - 1, k - 1] = value_column
                this.decomp_ppools_transport_tendency[i - 1, j - 1, k - 1] = value_column
                this.decomp_ppools_yield_vr[i - 1, j - 1, k - 1] = value_column
    # B007 <- L11208-L11230
    if ((_tim.nstep_mod == 0) or _elm_time_manager.is_first_restart_step()):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp_full + 1):
                for fi in range(1, num_column + 1):
                    i = filter_column[fi - 1]
                    this.externalp_to_decomp_ppools[i - 1, j - 1, k - 1] = value_column
        for j in range(1, _elm_varpar.nlevdecomp_full + 1):
            for fi in range(1, num_column + 1):
                i = filter_column[fi - 1]
                this.sminp_net_transport_vr[i - 1, j - 1] = value_column
        for fi in range(1, num_column + 1):
            i = filter_column[fi - 1]
            this.externalp_to_decomp_delta[i - 1] = value_column
            this.sminp_net_transport_delta[i - 1] = value_column
    return

def col_pf_zerodwt(this, bounds):
    """L11235-L11265 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    # B001 <- L11247-L11253
    for c in range(bounds.begc, bounds.endc + 1):
        this.dwt_conv_pflux[c - 1] = 0.0
        this.dwt_prod10p_gain[c - 1] = 0.0
        this.dwt_prod100p_gain[c - 1] = 0.0
        this.dwt_crop_productp_gain[c - 1] = 0.0
        this.dwt_slash_pflux[c - 1] = 0.0
    # B002 <- L11255-L11263
    for j in range(1, _elm_varpar.nlevdecomp_full + 1):
        for c in range(bounds.begc, bounds.endc + 1):
            this.dwt_frootp_to_litr_met_p[c - 1, j - 1] = 0.0
            this.dwt_frootp_to_litr_cel_p[c - 1, j - 1] = 0.0
            this.dwt_frootp_to_litr_lig_p[c - 1, j - 1] = 0.0
            this.dwt_livecrootp_to_cwdp[c - 1, j - 1] = 0.0
            this.dwt_deadcrootp_to_cwdp[c - 1, j - 1] = 0.0
    return

def col_pf_zero_forfates_veg(this, bounds, num_soilc, filter_soilc):
    """L11267-L11293 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fc = 0
    c = 0
    # B001 <- L11284-L11284
    if (not _elm_varctl.use_fates):
        return 
    # B002 <- L11286-L11290
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.fire_ploss_p2c[c - 1] = 0.0
        this.wood_harvestp[c - 1] = 0.0
    return

def col_pf_summary(this, bounds, num_soilc, filter_soilc):
    """L11296-L11590 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    k = 0
    l = 0
    fc = 0
    maxdepth = 0.0
    # B001 <- L11309-L11320
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.supplement_to_sminp[c - 1] = 0.0
        this.som_p_leached[c - 1] = 0.0
        this.somp_erode[c - 1] = 0.0
        this.somp_deposit[c - 1] = 0.0
        this.somp_yield[c - 1] = 0.0
        this.labilep_yield[c - 1] = 0.0
        this.secondp_yield[c - 1] = 0.0
        this.occlp_yield[c - 1] = 0.0
        this.primp_yield[c - 1] = 0.0
    # B002 <- L11323-L11340
    if (not ((_elm_varctl.use_pflotran and _elm_varctl.pf_cmode))):
        for k in range(1, _elm_varpar.ndecomp_cascade_transitions + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_cascade_ptransfer[c - 1, k - 1] = (this.decomp_cascade_ptransfer[c - 1, k - 1] + (this.decomp_cascade_ptransfer_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
                    this.decomp_cascade_sminp_flux[c - 1, k - 1] = (this.decomp_cascade_sminp_flux[c - 1, k - 1] + (this.decomp_cascade_sminp_flux_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B003 <- L11343-L11350
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.primp_to_labilep[c - 1] = (this.primp_to_labilep[c - 1] + (this.primp_to_labilep_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B004 <- L11352-L11359
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.labilep_to_secondp[c - 1] = (this.labilep_to_secondp[c - 1] + (this.labilep_to_secondp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B005 <- L11361-L11368
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.secondp_to_labilep[c - 1] = (this.secondp_to_labilep[c - 1] + (this.secondp_to_labilep_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B006 <- L11370-L11377
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.secondp_to_occlp[c - 1] = (this.secondp_to_occlp[c - 1] + (this.secondp_to_occlp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B007 <- L11380-L11387
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.sminp_leached[c - 1] = (this.sminp_leached[c - 1] + (this.sminp_leached_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B008 <- L11390-L11408
    if _elm_varctl.ero_ccycle:
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.labilep_yield[c - 1] = (this.labilep_yield[c - 1] + (this.labilep_yield_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.secondp_yield[c - 1] = (this.secondp_yield[c - 1] + (this.secondp_yield_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.occlp_yield[c - 1] = (this.occlp_yield[c - 1] + (this.occlp_yield_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.primp_yield[c - 1] = (this.primp_yield[c - 1] + (this.primp_yield_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B009 <- L11411-L11422
    if (not _elm_varctl.use_fates):
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.m_decomp_ppools_to_fire[c - 1, k - 1] = (this.m_decomp_ppools_to_fire[c - 1, k - 1] + (this.m_decomp_ppools_to_fire_vr[c - 1, j - 1, k - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B010 <- L11425-L11436
    if _elm_varctl.ero_ccycle:
        for l in range(1, _elm_varpar.ndecomp_pools + 1):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_ppools_yield[c - 1, l - 1] = (this.decomp_ppools_yield[c - 1, l - 1] + (this.decomp_ppools_yield_vr[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B011 <- L11439-L11442
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.fire_ploss[c - 1] = this.fire_ploss_p2c[c - 1]
    # B012 <- L11443-L11450
    for k in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.fire_ploss[c - 1] = (this.fire_ploss[c - 1] + this.m_decomp_ppools_to_fire[c - 1, k - 1])
    # B013 <- L11453-L11467
    if _elm_varctl.ero_ccycle:
        for k in range(1, _elm_varpar.ndecomp_pools + 1):
            if _cndecompcascadecontype.decomp_cascade_con.is_soil[k - 1]:
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.somp_erode[c - 1] = (this.somp_erode[c - 1] + this.decomp_ppools_erode[c - 1, k - 1])
                    this.somp_deposit[c - 1] = (this.somp_deposit[c - 1] + this.decomp_ppools_deposit[c - 1, k - 1])
                    this.somp_yield[c - 1] = (this.somp_yield[c - 1] + this.decomp_ppools_yield[c - 1, k - 1])
    # B014 <- L11470-L11477
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.supplement_to_sminp[c - 1] = (this.supplement_to_sminp[c - 1] + (this.supplement_to_sminp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B015 <- L11479-L11491
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.dwt_ploss[c - 1] = this.dwt_conv_pflux[c - 1]
        this.product_ploss[c - 1] = ((this.prod10p_loss[c - 1] + this.prod100p_loss[c - 1]) + this.prod1p_loss[c - 1])
    # B016 <- L11494-L11515
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.decomp_ppools_leached[c - 1, l - 1] = 0.0
        if (l != _elm_varpar.i_cwd):
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                for fc in range(1, num_soilc + 1):
                    c = filter_soilc[fc - 1]
                    this.decomp_ppools_leached[c - 1, l - 1] = (this.decomp_ppools_leached[c - 1, l - 1] + (this.decomp_ppools_transport_tendency[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.som_p_leached[c - 1] = (this.som_p_leached[c - 1] + this.decomp_ppools_leached[c - 1, l - 1])
    # B017 <- L11517-L11520
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.biochem_pmin[c - 1] = 0.0
    # B018 <- L11522-L11528
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.biochem_pmin[c - 1] = (this.biochem_pmin[c - 1] + (this.biochem_pmin_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B019 <- L11530-L11534
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.adsorb_to_labilep[c - 1] = 0.0
        this.desorb_to_solutionp[c - 1] = 0.0
    # B020 <- L11536-L11544
    for j in range(1, _elm_varpar.nlevdecomp + 1):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.adsorb_to_labilep[c - 1] = (this.adsorb_to_labilep[c - 1] + (this.adsorb_to_labilep_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.desorb_to_solutionp[c - 1] = (this.desorb_to_solutionp[c - 1] + (this.desorb_to_solutionp_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B021 <- L11546-L11557
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.actual_immob_p[c - 1] = 0.0
        this.smin_p_to_plant[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            this.actual_immob_p[c - 1] = (this.actual_immob_p[c - 1] + (this.actual_immob_p_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.smin_p_to_plant[c - 1] = (this.smin_p_to_plant[c - 1] + (this.sminp_to_plant_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B022 <- L11559-L11583
    if (not _elm_varctl.use_fates):
        for fc in range(1, num_soilc + 1):
            c = filter_soilc[fc - 1]
            this.plant_to_litter_pflux[c - 1] = 0.0
            this.plant_to_cwd_pflux[c - 1] = 0.0
            for j in range(1, _elm_varpar.nlevdecomp + 1):
                this.plant_to_litter_pflux[c - 1] = (((((((((this.plant_to_litter_pflux[c - 1] + (this.phenology_p_to_litr_met_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_p_to_litr_cel_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.phenology_p_to_litr_lig_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_p_to_litr_met_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_p_to_litr_cel_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.gap_mortality_p_to_litr_lig_p[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_p_to_litr_met_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_p_to_litr_cel_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.m_p_to_litr_lig_fire[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
                this.plant_to_cwd_pflux[c - 1] = ((this.plant_to_cwd_pflux[c - 1] + (this.gap_mortality_p_to_cwdp[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j))) + (this.fire_mortality_p_to_cwdp[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B023 <- L11586-L11588 AGENT_QUEUE: type-bound call this%summaryint with arguments
    raise NotImplementedError('type-bound call this%summaryint with arguments')  # B023
    return

def col_pf_summaryint(this, bounds, num_soilc, filter_soilc):
    """L11593-L11720 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    c = 0
    j = 0
    l = 0
    fc = 0
    dtime = 0.0
    # B001 <- L11611-L11611
    dtime = np.float64(_elm_time_manager.get_step_size())
    # B002 <- L11612-L11614
    if (_elm_varctl.use_pflotran and _elm_varctl.pf_cmode):
        pass
    # B003 <- L11620-L11637
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externalp_to_decomp_delta[c - 1] = 0.0
        this.sminp_net_transport_delta[c - 1] = 0.0
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for l in range(1, _elm_varpar.ndecomp_pools + 1):
                this.externalp_to_decomp_delta[c - 1] = (this.externalp_to_decomp_delta[c - 1] + (this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
            this.sminp_net_transport_delta[c - 1] = (this.sminp_net_transport_delta[c - 1] + (this.sminp_net_transport_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B004 <- L11639-L11639
    this.externalp_to_decomp_ppools[:, :, :] = 0.0
    # B005 <- L11640-L11640
    this.sminp_net_transport_vr[:, :] = 0.0
    # B006 <- L11643-L11697
    for l in range(1, _elm_varpar.ndecomp_pools + 1):
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                if (l == _elm_varpar.i_met_lit):
                    this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] = ((((this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] + this.phenology_p_to_litr_met_p[c - 1, j - 1]) + this.dwt_frootp_to_litr_met_p[c - 1, j - 1]) + this.gap_mortality_p_to_litr_met_p[c - 1, j - 1]) + this.harvest_p_to_litr_met_p[c - 1, j - 1])
                elif (l == _elm_varpar.i_cel_lit):
                    this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] = ((((this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] + this.phenology_p_to_litr_cel_p[c - 1, j - 1]) + this.dwt_frootp_to_litr_cel_p[c - 1, j - 1]) + this.gap_mortality_p_to_litr_cel_p[c - 1, j - 1]) + this.harvest_p_to_litr_cel_p[c - 1, j - 1])
                elif (l == _elm_varpar.i_lig_lit):
                    this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] = ((((this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] + this.phenology_p_to_litr_lig_p[c - 1, j - 1]) + this.dwt_frootp_to_litr_lig_p[c - 1, j - 1]) + this.gap_mortality_p_to_litr_lig_p[c - 1, j - 1]) + this.harvest_p_to_litr_lig_p[c - 1, j - 1])
                elif (l == _elm_varpar.i_cwd):
                    this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] = ((((this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] + this.dwt_livecrootp_to_cwdp[c - 1, j - 1]) + this.dwt_deadcrootp_to_cwdp[c - 1, j - 1]) + this.gap_mortality_p_to_cwdp[c - 1, j - 1]) + this.harvest_p_to_cwdp[c - 1, j - 1])
                this.externalp_to_decomp_delta[c - 1] = (this.externalp_to_decomp_delta[c - 1] - (this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] * _elm_varcon.dzsoi_decomp(j)))
                if (abs(this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1]) <= F_1PEM21):
                    this.externalp_to_decomp_ppools[c - 1, j - 1, l - 1] = 0.0
    # B007 <- L11700-L11711
    if (not _elm_varctl.pf_hmode):
        for j in range(1, _elm_varpar.nlevdecomp + 1):
            for fc in range(1, num_soilc + 1):
                c = filter_soilc[fc - 1]
                this.sminp_net_transport_vr[c - 1, j - 1] = 0.0
                this.sminp_net_transport_delta[c - 1] = (this.sminp_net_transport_delta[c - 1] - (this.sminp_net_transport_vr[c - 1, j - 1] * _elm_varcon.dzsoi_decomp(j)))
    # B008 <- L11714-L11718
    for fc in range(1, num_soilc + 1):
        c = filter_soilc[fc - 1]
        this.externalp_to_decomp_delta[c - 1] = (-this.externalp_to_decomp_delta[c - 1])
        this.sminp_net_transport_delta[c - 1] = (-this.sminp_net_transport_delta[c - 1])
    return

def col_pf_clean(this):
    """L11723-L11729 subroutine (machine-translated)."""
    return
