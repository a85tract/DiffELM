"""Machine-translated from PhotosynthesisMod.f90 by recast.

NumPy/scalar direct translation. Module state mirrors the Fortran
module exactly; call allocparams before use.
DO NOT hand-edit mechanical blocks -- fix the engine instead.
"""

import math
import os
import re as _re
from typing import Any

import numpy as np

from photosynthesismod_constants import *  # noqa: F401,F403
from photosynthesismod_use_constants import *  # noqa: F401,F403
import allocationmod_numpy as _allocationmod
import columndatatype_numpy as _col
import columntype_numpy as _columntype
import elm_varcon_numpy as _elm_varcon
import elm_varctl_numpy as _elm_varctl
import elm_varpar_numpy as _elm_varpar
import pftvarcon_numpy as _pftvarcon
import quadraticmod_numpy as _qua
import sharedparamsmod_numpy as _sha
import simplemathmod_numpy as _sim
import topounitdatatype_numpy as _top
import vegetationdatatype_numpy as _veget
import vegetationpropertiestype_numpy as _veg
import vegetationtype_numpy as _vege

_RUNTIME = {'abort_msg': None}

_SIGNATURES = {'allocparams': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTO_PARAMS_TYPE))', 'intent': 'UNKNOWN', 'optional': False}], 'result': None, 'result_dtype': None}, 'readparams': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'this', 'dtype': 'UNKNOWN(CLASS(PHOTO_PARAMS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'ncid', 'dtype': 'UNKNOWN(TYPE(FILE_DESC_T))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'photosynthesis': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'esat_tv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'eair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'rb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'btran', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'dayl_factor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'surfalb_vars', 'dtype': 'UNKNOWN(TYPE(SURFALB_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'solarabs_vars', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_vars', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'phase', 'dtype': 'str', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'photosynthesistotal': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_vars', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'fractionation': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'cnstate_vars', 'dtype': 'UNKNOWN(TYPE(CNSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'solarabs_vars', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'surfalb_vars', 'dtype': 'UNKNOWN(TYPE(SURFALB_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'phase', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'hybrid': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'x0', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'je', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'iter', 'dtype': 'int32', 'intent': 'OUT', 'optional': False}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'brent': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'x', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'x1', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'x2', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f1', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f2', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'tol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'ip', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'ic', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'it', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'je', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'ft': {'kind': 'function', 'public': False, 'args': [{'name': 'tl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'ha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': 'ans', 'result_dtype': 'float64'}, 'fth': {'kind': 'function', 'public': False, 'args': [{'name': 'tl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'hd', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'se', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'scalefactor', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': 'ans', 'result_dtype': 'float64'}, 'fth25': {'kind': 'function', 'public': False, 'args': [{'name': 'hd', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'se', 'dtype': 'float64', 'intent': 'IN', 'optional': False}], 'result': 'ans', 'result_dtype': 'float64'}, 'ci_func': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'ci', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'fval', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'je', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'atm2lnd_vars', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_vars', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'photosynthesishydraulicstress': {'kind': 'subroutine', 'public': True, 'args': [{'name': 'bounds', 'dtype': 'UNKNOWN(TYPE(BOUNDS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'esat_tv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'eair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'rb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}], 'buffer': True}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}], 'buffer': True}, {'name': 'btran', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}], 'buffer': True}, {'name': 'dayl_factor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': 'bounds % begp', 'ub': None}]}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'surfalb_inst', 'dtype': 'UNKNOWN(TYPE(SURFALB_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'solarabs_inst', 'dtype': 'UNKNOWN(TYPE(SOLARABS_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'photosyns_inst', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'hybrid_phs': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'x0sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'x0sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'jesun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'jesha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'iter1', 'dtype': 'int32', 'intent': 'OUT', 'optional': False}, {'name': 'iter2', 'dtype': 'int32', 'intent': 'OUT', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_inst', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'brent_phs': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'xsun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'x1sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'x2sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f1sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f2sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'xsha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'x1sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'x2sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f1sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'f2sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'tol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'ip', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'ic', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'it', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'jesun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'jesha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_inst', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'INOUT', 'optional': False}], 'result': None, 'result_dtype': None}, 'ci_func_phs': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'x', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}]}, {'name': 'cisun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cisha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'fvalsun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'fvalsha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'iv', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'bflag', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs0sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs0sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'jesun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'jesha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'lmr_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'par_z_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'rh_can', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'photosyns_inst', 'dtype': 'UNKNOWN(TYPE(PHOTOSYNS_TYPE))', 'intent': 'INOUT', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'calcstress': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'x', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}]}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'spaca': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'x', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}]}, {'name': 'inva', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}, {'lb': '1', 'ub': 'nvegwcs'}], 'buffer': True}, {'name': 'qflx_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qflx_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'flag', 'dtype': 'bool', 'intent': 'OUT', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'spacf': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'x', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}]}, {'name': 'f', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}], 'buffer': True}, {'name': 'qflx_sun', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qflx_sha', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'getvegwp': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'x', 'dtype': 'float64', 'intent': 'OUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'nvegwcs'}], 'buffer': True}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'soilflux', 'dtype': 'float64', 'intent': 'OUT', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'soilstate_inst', 'dtype': 'UNKNOWN(TYPE(SOILSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'getqflx': {'kind': 'subroutine', 'public': False, 'args': [{'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 't', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'gb_mol', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'gs_mol_sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'gs_mol_sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'qflx_sun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'qflx_sha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'havegs', 'dtype': 'bool', 'intent': 'IN', 'optional': False}, {'name': 'atm2lnd_inst', 'dtype': 'UNKNOWN(TYPE(ATM2LND_TYPE))', 'intent': 'IN', 'optional': False}, {'name': 'canopystate_inst', 'dtype': 'UNKNOWN(TYPE(CANOPYSTATE_TYPE))', 'intent': 'IN', 'optional': False}], 'result': None, 'result_dtype': None}, 'plc': {'kind': 'function', 'public': True, 'args': [{'name': 'x', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'level', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'plc_method', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': 'plc', 'result_dtype': 'float64'}, 'd1plc': {'kind': 'function', 'public': False, 'args': [{'name': 'x', 'dtype': 'float64', 'intent': 'IN', 'optional': False}, {'name': 'p', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'c', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'level', 'dtype': 'int32', 'intent': 'IN', 'optional': False}, {'name': 'plc_method', 'dtype': 'int32', 'intent': 'IN', 'optional': False}], 'result': 'd1plc', 'result_dtype': 'float64'}}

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

def _make_paramssharetype():
    """factory for type(paramssharetype) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.q10_mr = 0.0
    o.q10_hr = 0.0
    o.minpsi = 0.0
    o.cwd_fcel = 0.0
    o.cwd_flig = 0.0
    o.froz_q10 = 0.0
    o.decomp_depth_efolding = 0.0
    o.mino2lim = 0.0
    o.organic_max = 0.0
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

def _make_photo_params_type():
    """factory for type(photo_params_type) (components per Derived_Type_Def)."""
    o = _new_derived()
    o.krmax = None
    o.kmax = None
    o.psi50 = None
    o.ck = None
    o.psi_soil_ref = None
    o.lmr_intercept_atkin = None
    return o

params_inst = _make_photo_params_type()  # module state (UNKNOWN(TYPE(PHOTO_PARAMS_TYPE))), set by init

def allocparams(this):
    """L116-L143 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = ''
    # B001 <- L132-L132
    this.krmax = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B002 <- L132-L132
    this.krmax[:] = SPVAL
    # B003 <- L133-L133
    this.kmax = np.zeros(((_elm_varpar.mxpft_nc) - (0) + 1, NVEGWCS), dtype=np.float64)
    # B004 <- L133-L133
    this.kmax[:, :] = SPVAL
    # B005 <- L134-L134
    this.psi50 = np.zeros(((_elm_varpar.mxpft_nc) - (0) + 1, NVEGWCS), dtype=np.float64)
    # B006 <- L134-L134
    this.psi50[:, :] = SPVAL
    # B007 <- L135-L135
    this.ck = np.zeros(((_elm_varpar.mxpft_nc) - (0) + 1, NVEGWCS), dtype=np.float64)
    # B008 <- L135-L135
    this.ck[:, :] = SPVAL
    # B009 <- L136-L136
    this.psi_soil_ref = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    # B010 <- L136-L136
    this.psi_soil_ref[:] = SPVAL
    # B011 <- L138-L141
    if (_elm_varctl.use_hydrstress and (NVEGWCS != I_4)):
        raise RuntimeError('endrun')  # endrun (infra stub)
    return

def readparams(this, ncid):
    """L146-L209 subroutine (machine-translated)."""
    global params_inst
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    subname = ''
    errcode = ''
    readv = False
    temp1d = np.zeros(((_elm_varpar.mxpft) - (0) + 1,), dtype=np.float64)
    temp2d = np.zeros(((_elm_varpar.mxpft) - (0) + 1, NVEGWCS,), dtype=np.float64)
    temp2dto1d = np.zeros(((_elm_varpar.mxpft + 1) * NVEGWCS,), dtype=np.float64)
    temp1dto2d = np.zeros((_elm_varpar.mxpft_nc + 1, NVEGWCS,), dtype=np.float64)
    tstring = ''
    size1d = 0
    true_size = 0
    true_rows = 0
    # B001 <- L169-L169
    pass  # params_inst%allocparams (OOP method stub)
    # B002 <- L171-L171
    size1d = _f_int((((_elm_varpar.mxpft + 1)) * NVEGWCS))
    # B003 <- L172-L172
    true_size = _f_int((((_elm_varpar.mxpft_nc + 1)) * NVEGWCS))
    # B004 <- L173-L173
    true_rows = (_elm_varpar.mxpft_nc + 1)
    # B005 <- L174-L174
    tstring = 'krmax'
    # B006 <- L175-L175
    pass  # ncd_io (infra stub)
    # B007 <- L176-L176
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B008 <- L177-L177
    params_inst.krmax[...] = temp1d
    # B009 <- L178-L178
    tstring = 'psi_soil_ref'
    # B010 <- L179-L179
    pass  # ncd_io (infra stub)
    # B011 <- L180-L180
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B012 <- L181-L181
    params_inst.psi_soil_ref[...] = temp1d
    # B013 <- L182-L182
    tstring = 'kmax'
    # B014 <- L183-L183
    pass  # ncd_io (infra stub)
    # B015 <- L184-L184
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B016 <- L185-L185
    temp2dto1d[:] = np.reshape(temp2d[:, :], np.array([size1d]), order='F')
    # B017 <- L186-L186
    temp1dto2d[:, :] = np.reshape(temp2dto1d[0:true_size], np.array([true_rows, NVEGWCS]), order='F')
    # B018 <- L187-L187
    params_inst.kmax[...] = temp1dto2d
    # B019 <- L188-L188
    tstring = 'psi50'
    # B020 <- L189-L189
    pass  # ncd_io (infra stub)
    # B021 <- L190-L190
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B022 <- L191-L191
    temp2dto1d[:] = np.reshape(temp2d[:, :], np.array([size1d]), order='F')
    # B023 <- L192-L192
    temp1dto2d[:, :] = np.reshape(temp2dto1d[0:true_size], np.array([true_rows, NVEGWCS]), order='F')
    # B024 <- L193-L193
    params_inst.psi50[...] = temp1dto2d
    # B025 <- L194-L194
    tstring = 'ck'
    # B026 <- L195-L195
    pass  # ncd_io (infra stub)
    # B027 <- L196-L196
    if (not readv):
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B028 <- L197-L197
    temp2dto1d[:] = np.reshape(temp2d[:, :], np.array([size1d]), order='F')
    # B029 <- L198-L198
    temp1dto2d[:, :] = np.reshape(temp2dto1d[0:true_size], np.array([true_rows, NVEGWCS]), order='F')
    # B030 <- L199-L199
    params_inst.ck[...] = temp1dto2d
    return ncid

def photosynthesis(bounds, fn, filterp, esat_tv, eair, oair, cair, rb, btran, dayl_factor, atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars, phase):
    """L214-L975 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    jmax_z = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    lnc = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    bbbopt = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    mbbopt = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    kn = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    vcmax25top = 0.0
    jmax25top = 0.0
    tpu25top = 0.0
    lmr25top = 0.0
    kp25top = 0.0
    vcmax25 = 0.0
    jmax25 = 0.0
    tpu25 = 0.0
    lmr25 = 0.0
    kp25 = 0.0
    kc25 = 0.0
    ko25 = 0.0
    cp25 = 0.0
    vcmaxha = 0.0
    jmaxha = 0.0
    tpuha = 0.0
    lmrha = 0.0
    kcha = 0.0
    koha = 0.0
    cpha = 0.0
    vcmaxhd = 0.0
    jmaxhd = 0.0
    tpuhd = 0.0
    lmrhd = 0.0
    vcmaxse = 0.0
    jmaxse = 0.0
    tpuse = 0.0
    lmrse = 0.0
    vcmaxc = 0.0
    jmaxc = 0.0
    tpuc = 0.0
    lmrc = 0.0
    fnps = 0.0
    theta_psii = 0.0
    theta_ip = 0.0
    f = 0
    p = 0
    c = 0
    t = 0
    iv = 0
    cf = 0.0
    rsmax0 = 0.0
    gb = 0.0
    cs = 0.0
    gs = 0.0
    hs = 0.0
    sco = 0.0
    tl = 0.0
    ha = 0.0
    hd = 0.0
    se = 0.0
    scalefactor = 0.0
    ciold = 0.0
    gs_mol_err = 0.0
    je = 0.0
    qabs = 0.0
    aquad = 0.0
    bquad = 0.0
    cquad = 0.0
    r1 = 0.0
    r2 = 0.0
    ceair = 0.0
    fnr = 0.0
    act25 = 0.0
    niter = 0
    nscaler = 0.0
    ai = 0.0
    psn_wc_z = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wj_z = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wp_z = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psncan = 0.0
    psncan_wc = 0.0
    psncan_wj = 0.0
    psncan_wp = 0.0
    lmrcan = 0.0
    gscan = 0.0
    laican = 0.0
    rh_can = 0.0
    lai_z = None
    par_z = None
    vcmaxcint = None
    alphapsn = None
    psn = None
    psn_wc = None
    psn_wj = None
    psn_wp = None
    psn_z = None
    lmr = None
    lmr_z = None
    rs = None
    rs_z = None
    ci_z = None
    alphapsnsun = None
    alphapsnsha = None
    lpc = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    sum_nscaler = 0.0
    total_lai = 0.0
    rad_layers_patch = 0
    # B001 <- L367-L973
    c3psn = _veg.veg_vp.c3psn
    leafcn = _veg.veg_vp.leafcn
    flnr = _veg.veg_vp.flnr
    fnitr = _veg.veg_vp.fnitr
    slatop = _veg.veg_vp.slatop
    forc_pbot = _top.top_as.pbot
    t_veg = _veget.veg_es.t_veg
    t10 = _veget.veg_es.t_a10
    tgcm = _veget.veg_es.thm
    nrad = surfalb_vars.nrad_patch
    tlai_z = surfalb_vars.tlai_z_patch
    c3flag = photosyns_vars.c3flag_patch
    ac = photosyns_vars.ac_patch
    aj = photosyns_vars.aj_patch
    ap = photosyns_vars.ap_patch
    ag = photosyns_vars.ag_patch
    an = photosyns_vars.an_patch
    gb_mol = photosyns_vars.gb_mol_patch
    gs_mol = photosyns_vars.gs_mol_patch
    vcmax_z = photosyns_vars.vcmax_z_patch
    vcmax25_top = photosyns_vars.vcmax25_top_patch
    cp = photosyns_vars.cp_patch
    kc = photosyns_vars.kc_patch
    ko = photosyns_vars.ko_patch
    qe = photosyns_vars.qe_patch
    tpu_z = photosyns_vars.tpu_z_patch
    kp_z = photosyns_vars.kp_z_patch
    theta_cj = photosyns_vars.theta_cj_patch
    bbb = photosyns_vars.bbb_patch
    mbb = photosyns_vars.mbb_patch
    rh_leaf = photosyns_vars.rh_leaf_patch
    leafn = _veget.veg_ns.leafn
    leafn_storage = _veget.veg_ns.leafn_storage
    leafn_xfer = _veget.veg_ns.leafn_xfer
    leafp = _veget.veg_ps.leafp
    leafp_storage = _veget.veg_ps.leafp_storage
    leafp_xfer = _veget.veg_ps.leafp_xfer
    i_vcmax = _veg.veg_vp.i_vc
    s_vcmax = _veg.veg_vp.s_vc
    if (_fstr_eq(phase, 'sun')):
        par_z = solarabs_vars.parsun_z_patch  # ptr alias (view)
        lai_z = canopystate_vars.laisun_z_patch  # ptr alias (view)
        vcmaxcint = surfalb_vars.vcmaxcintsun_patch  # ptr alias (view)
        alphapsn = photosyns_vars.alphapsnsun_patch  # ptr alias (view)
        ci_z = photosyns_vars.cisun_z_patch  # ptr alias (view)
        rs = photosyns_vars.rssun_patch  # ptr alias (view)
        rs_z = photosyns_vars.rssun_z_patch  # ptr alias (view)
        lmr = photosyns_vars.lmrsun_patch  # ptr alias (view)
        lmr_z = photosyns_vars.lmrsun_z_patch  # ptr alias (view)
        psn = photosyns_vars.psnsun_patch  # ptr alias (view)
        psn_z = photosyns_vars.psnsun_z_patch  # ptr alias (view)
        psn_wc = photosyns_vars.psnsun_wc_patch  # ptr alias (view)
        psn_wj = photosyns_vars.psnsun_wj_patch  # ptr alias (view)
        psn_wp = photosyns_vars.psnsun_wp_patch  # ptr alias (view)
    elif (_fstr_eq(phase, 'sha')):
        par_z = solarabs_vars.parsha_z_patch  # ptr alias (view)
        lai_z = canopystate_vars.laisha_z_patch  # ptr alias (view)
        vcmaxcint = surfalb_vars.vcmaxcintsha_patch  # ptr alias (view)
        alphapsn = photosyns_vars.alphapsnsha_patch  # ptr alias (view)
        ci_z = photosyns_vars.cisha_z_patch  # ptr alias (view)
        rs = photosyns_vars.rssha_patch  # ptr alias (view)
        rs_z = photosyns_vars.rssha_z_patch  # ptr alias (view)
        lmr = photosyns_vars.lmrsha_patch  # ptr alias (view)
        lmr_z = photosyns_vars.lmrsha_z_patch  # ptr alias (view)
        psn = photosyns_vars.psnsha_patch  # ptr alias (view)
        psn_z = photosyns_vars.psnsha_z_patch  # ptr alias (view)
        psn_wc = photosyns_vars.psnsha_wc_patch  # ptr alias (view)
        psn_wj = photosyns_vars.psnsha_wj_patch  # ptr alias (view)
        psn_wp = photosyns_vars.psnsha_wp_patch  # ptr alias (view)
    fnps = F_0P15
    theta_psii = F_0P7
    theta_ip = F_0P95
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        fnr = _veg.veg_vp.fnr[(_vege.veg_pp.itype[p - 1]) - (0)]
        act25 = _veg.veg_vp.act25[(_vege.veg_pp.itype[p - 1]) - (0)]
        act25 = ((act25 * F_1000P0) / F_60P0)
        kcha = _veg.veg_vp.kcha[(_vege.veg_pp.itype[p - 1]) - (0)]
        koha = _veg.veg_vp.koha[(_vege.veg_pp.itype[p - 1]) - (0)]
        cpha = _veg.veg_vp.cpha[(_vege.veg_pp.itype[p - 1]) - (0)]
        vcmaxha = _veg.veg_vp.vcmaxha[(_vege.veg_pp.itype[p - 1]) - (0)]
        jmaxha = _veg.veg_vp.jmaxha[(_vege.veg_pp.itype[p - 1]) - (0)]
        tpuha = _veg.veg_vp.tpuha[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrha = _veg.veg_vp.lmrha[(_vege.veg_pp.itype[p - 1]) - (0)]
        vcmaxhd = _veg.veg_vp.vcmaxhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        jmaxhd = _veg.veg_vp.jmaxhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        tpuhd = _veg.veg_vp.tpuhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrhd = _veg.veg_vp.lmrhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrse = _veg.veg_vp.lmrse[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrc = fth25(lmrhd, lmrse)
        if (_f_nint(c3psn[(_vege.veg_pp.itype[p - 1]) - (0)]) == 1):
            c3flag[p - 1] = True
        elif (_f_nint(c3psn[(_vege.veg_pp.itype[p - 1]) - (0)]) == 0):
            c3flag[p - 1] = False
        if c3flag[p - 1]:
            qe[p - 1] = _veg.veg_vp.qe[(_vege.veg_pp.itype[p - 1]) - (0)]
            theta_cj[p - 1] = _veg.veg_vp.theta_cj[(_vege.veg_pp.itype[p - 1]) - (0)]
            bbbopt[(p) - (bounds.begp)] = _veg.veg_vp.bbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
            mbbopt[(p) - (bounds.begp)] = _veg.veg_vp.mbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
        else:
            qe[p - 1] = _veg.veg_vp.qe[(_vege.veg_pp.itype[p - 1]) - (0)]
            theta_cj[p - 1] = _veg.veg_vp.theta_cj[(_vege.veg_pp.itype[p - 1]) - (0)]
            bbbopt[(p) - (bounds.begp)] = _veg.veg_vp.bbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
            mbbopt[(p) - (bounds.begp)] = _veg.veg_vp.mbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
        bbb[p - 1] = _f_max((bbbopt[(p) - (bounds.begp)] * btran[(p) - (bounds.begp)]), 1.0)
        mbb[p - 1] = mbbopt[(p) - (bounds.begp)]
        kc25 = (((F_404P9 / F_1PE06)) * forc_pbot[t - 1])
        ko25 = (((F_278P4 / F_1PE03)) * forc_pbot[t - 1])
        sco = ((0.5 * F_0P209) / ((F_42P75 / F_1PE06)))
        cp25 = ((0.5 * oair[(p) - (bounds.begp)]) / sco)
        kc[p - 1] = (kc25 * ft(t_veg[p - 1], kcha))
        ko[p - 1] = (ko25 * ft(t_veg[p - 1], koha))
        cp[p - 1] = (cp25 * ft(t_veg[p - 1], cpha))
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        if (not _allocationmod.nu_com_leaf_physiology):
            lnc[(p) - (bounds.begp)] = (1.0 / ((slatop[(_vege.veg_pp.itype[p - 1]) - (0)] * leafcn[(_vege.veg_pp.itype[p - 1]) - (0)])))
            vcmax25top = ((((lnc[(p) - (bounds.begp)] * flnr[(_vege.veg_pp.itype[p - 1]) - (0)]) * fnr) * act25) * dayl_factor[(p) - (bounds.begp)])
            if (not _elm_varctl.use_cn):
                vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
            else:
                if _elm_varctl.carbon_only:
                    vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
            jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
        else:
            if (_elm_varctl.carbon_only or _elm_varctl.carbonphosphorus_only):
                lnc[(p) - (bounds.begp)] = (1.0 / ((slatop[(_vege.veg_pp.itype[p - 1]) - (0)] * leafcn[(_vege.veg_pp.itype[p - 1]) - (0)])))
                vcmax25top = ((((lnc[(p) - (bounds.begp)] * flnr[(_vege.veg_pp.itype[p - 1]) - (0)]) * fnr) * act25) * dayl_factor[(p) - (bounds.begp)])
                vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
                jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
            elif _elm_varctl.carbonnitrogen_only:
                sum_nscaler = 0.0
                laican = 0.0
                total_lai = 0.0
                for iv in range(1, nrad[p - 1] + 1):
                    if (iv == 1):
                        laican = (0.5 * tlai_z[p - 1, iv - 1])
                    else:
                        laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
                    total_lai = (total_lai + tlai_z[p - 1, iv - 1])
                    if (NLEVCAN == 1):
                        nscaler = 1.0
                    elif (NLEVCAN > 1):
                        nscaler = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
                    sum_nscaler = (sum_nscaler + nscaler)
                if ((total_lai > 0.0) and (sum_nscaler > 0.0)):
                    lnc[(p) - (bounds.begp)] = (leafn[p - 1] / ((total_lai * sum_nscaler)))
                    lnc[(p) - (bounds.begp)] = _f_min(_f_max(lnc[(p) - (bounds.begp)], F_0P25), F_3P0)
                else:
                    lnc[(p) - (bounds.begp)] = 0.0
                vcmax25top = (((i_vcmax[(_vege.veg_pp.itype[p - 1]) - (0)] + (s_vcmax[(_vege.veg_pp.itype[p - 1]) - (0)] * lnc[(p) - (bounds.begp)]))) * dayl_factor[(p) - (bounds.begp)])
                jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
                vcmax25top = _f_min(_f_max(vcmax25top, F_10P0), F_150P0)
                jmax25top = _f_min(_f_max(jmax25top, F_10P0), F_250P0)
            else:
                if (_vege.veg_pp.active[p - 1] and ((_vege.veg_pp.itype[p - 1] != _pftvarcon.noveg))):
                    sum_nscaler = 0.0
                    laican = 0.0
                    total_lai = 0.0
                    for iv in range(1, nrad[p - 1] + 1):
                        if (iv == 1):
                            laican = (0.5 * tlai_z[p - 1, iv - 1])
                        else:
                            laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
                        total_lai = (total_lai + tlai_z[p - 1, iv - 1])
                        if (NLEVCAN == 1):
                            nscaler = 1.0
                        elif (NLEVCAN > 1):
                            nscaler = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
                        sum_nscaler = (sum_nscaler + nscaler)
                    if ((total_lai > 0.0) and (sum_nscaler > 0.0)):
                        lnc[(p) - (bounds.begp)] = (leafn[p - 1] / ((total_lai * sum_nscaler)))
                        lpc[(p) - (bounds.begp)] = (leafp[p - 1] / ((total_lai * sum_nscaler)))
                        lnc[(p) - (bounds.begp)] = _f_min(_f_max(lnc[(p) - (bounds.begp)], F_0P25), F_3P0)
                        lpc[(p) - (bounds.begp)] = _f_min(_f_max(lpc[(p) - (bounds.begp)], F_0P014), F_0P85)
                        vcmax25top = (math.exp((((_pftvarcon.vcmax_np1[(_vege.veg_pp.itype[p - 1]) - (0)] + (_pftvarcon.vcmax_np2[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lnc[(p) - (bounds.begp)]))) + (_pftvarcon.vcmax_np3[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lpc[(p) - (bounds.begp)]))) + ((_pftvarcon.vcmax_np4[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lnc[(p) - (bounds.begp)])) * _f_log(lpc[(p) - (bounds.begp)])))) * dayl_factor[(p) - (bounds.begp)])
                        jmax25top = (math.exp(((_pftvarcon.jmax_np1 + (_pftvarcon.jmax_np2 * _f_log(vcmax25top))) + (_pftvarcon.jmax_np3 * _f_log(lpc[(p) - (bounds.begp)])))) * dayl_factor[(p) - (bounds.begp)])
                        vcmax25top = _f_min(_f_max(vcmax25top, F_10P0), F_150P0)
                        jmax25top = _f_min(_f_max(jmax25top, F_10P0), F_250P0)
                    else:
                        lnc[(p) - (bounds.begp)] = 0.0
                        lpc[(p) - (bounds.begp)] = 0.0
                        vcmax25top = 0.0
                        jmax25top = 0.0
                else:
                    lnc[(p) - (bounds.begp)] = 0.0
                    vcmax25top = 0.0
                    jmax25top = 0.0
        tpu25top = (F_0P167 * vcmax25top)
        kp25top = (F_20000P * vcmax25top)
        if (dayl_factor[(p) - (bounds.begp)] == 0.0):
            kn[(p) - (bounds.begp)] = 0.0
        else:
            kn[(p) - (bounds.begp)] = math.exp((((F_0P00963 * vcmax25top) / dayl_factor[(p) - (bounds.begp)]) - F_2P43))
        if _elm_varctl.use_cn:
            lmr25top = (F_2P525EM6 * ((_sha.paramsshareinst.q10_mr ** ((((F_25P - F_20P)) / F_10P)))))
            lmr25top = ((lmr25top * lnc[(p) - (bounds.begp)]) / F_12PEM06)
        else:
            if c3flag[p - 1]:
                lmr25top = (vcmax25top * F_0P015)
            else:
                lmr25top = (vcmax25top * F_0P025)
        laican = 0.0
        rad_layers_patch = _f_int(nrad[p - 1])
        for iv in range(1, rad_layers_patch + 1):
            if (iv == 1):
                laican = (0.5 * tlai_z[p - 1, iv - 1])
            else:
                laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
            if (NLEVCAN == 1):
                nscaler = vcmaxcint[p - 1]
                if _allocationmod.nu_com_leaf_physiology:
                    nscaler = 1
            elif (NLEVCAN > 1):
                nscaler = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
            lmr25 = (lmr25top * nscaler)
            if c3flag[p - 1]:
                lmr_z[p - 1, iv - 1] = ((lmr25 * ft(t_veg[p - 1], lmrha)) * fth(t_veg[p - 1], lmrhd, lmrse, lmrc))
            else:
                lmr_z[p - 1, iv - 1] = (lmr25 * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                lmr_z[p - 1, iv - 1] = (lmr_z[p - 1, iv - 1] / ((1.0 + math.exp((F_1P3 * ((t_veg[p - 1] - ((TFRZ + F_55P)))))))))
            if (par_z[p - 1, iv - 1] <= 0.0):
                vcmax_z[p - 1, iv - 1] = 0.0
                jmax_z[(p) - (bounds.begp), iv - 1] = 0.0
                tpu_z[p - 1, iv - 1] = 0.0
                kp_z[p - 1, iv - 1] = 0.0
                if _elm_varctl.use_c13:
                    alphapsn[p - 1] = 1.0
            else:
                vcmax25 = (vcmax25top * nscaler)
                jmax25 = (jmax25top * nscaler)
                tpu25 = (tpu25top * nscaler)
                kp25 = (kp25top * nscaler)
                vcmaxse = (F_668P39 - (F_1P07 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))
                jmaxse = (F_659P70 - (F_0P75 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))
                tpuse = vcmaxse
                vcmaxc = fth25(vcmaxhd, vcmaxse)
                jmaxc = fth25(jmaxhd, jmaxse)
                tpuc = fth25(tpuhd, tpuse)
                vcmax_z[p - 1, iv - 1] = ((vcmax25 * ft(t_veg[p - 1], vcmaxha)) * fth(t_veg[p - 1], vcmaxhd, vcmaxse, vcmaxc))
                jmax_z[(p) - (bounds.begp), iv - 1] = ((jmax25 * ft(t_veg[p - 1], jmaxha)) * fth(t_veg[p - 1], jmaxhd, jmaxse, jmaxc))
                tpu_z[p - 1, iv - 1] = ((tpu25 * ft(t_veg[p - 1], tpuha)) * fth(t_veg[p - 1], tpuhd, tpuse, tpuc))
                if (not c3flag[p - 1]):
                    vcmax_z[p - 1, iv - 1] = (vcmax25 * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                    vcmax_z[p - 1, iv - 1] = (vcmax_z[p - 1, iv - 1] / ((1.0 + math.exp((F_0P2 * ((((TFRZ + F_15P)) - t_veg[p - 1])))))))
                    vcmax_z[p - 1, iv - 1] = (vcmax_z[p - 1, iv - 1] / ((1.0 + math.exp((F_0P3 * ((t_veg[p - 1] - ((TFRZ + F_40P)))))))))
                kp_z[p - 1, iv - 1] = (kp25 * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
            vcmax_z[p - 1, iv - 1] = (vcmax_z[p - 1, iv - 1] * btran[(p) - (bounds.begp)])
            lmr_z[p - 1, iv - 1] = (lmr_z[p - 1, iv - 1] * btran[(p) - (bounds.begp)])
            vcmax25_top[p - 1] = vcmax25top
    rsmax0 = F_2PE4
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        cf = ((forc_pbot[t - 1] / (((_elm_varcon.rgas * F_1PEM3) * tgcm[p - 1]))) * F_1PE06)
        gb = (1.0 / rb[(p) - (bounds.begp)])
        gb_mol[p - 1] = (gb * cf)
        for iv in range(1, nrad[p - 1] + 1):
            if (par_z[p - 1, iv - 1] <= 0.0):
                ac[p - 1, iv - 1] = 0.0
                aj[p - 1, iv - 1] = 0.0
                ap[p - 1, iv - 1] = 0.0
                ag[p - 1, iv - 1] = 0.0
                an[p - 1, iv - 1] = (ag[p - 1, iv - 1] - lmr_z[p - 1, iv - 1])
                psn_z[p - 1, iv - 1] = 0.0
                psn_wc_z[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z[(p) - (bounds.begp), iv - 1] = 0.0
                rs_z[p - 1, iv - 1] = _f_min(rsmax0, ((1.0 / bbb[p - 1]) * cf))
                ci_z[p - 1, iv - 1] = 0.0
                rh_leaf[p - 1] = 0.0
            else:
                ceair = _f_min(eair[(p) - (bounds.begp)], esat_tv[(p) - (bounds.begp)])
                rh_can = (ceair / esat_tv[(p) - (bounds.begp)])
                qabs = (((0.5 * ((1.0 - fnps))) * par_z[p - 1, iv - 1]) * F_4P6)
                aquad = theta_psii
                bquad = (-((qabs + jmax_z[(p) - (bounds.begp), iv - 1])))
                cquad = (qabs * jmax_z[(p) - (bounds.begp), iv - 1])
                r1, r2 = _qua.quadratic(aquad, bquad, cquad)
                je = _f_min(r1, r2)
                if c3flag[p - 1]:
                    ci_z[p - 1, iv - 1] = (F_0P7 * cair[(p) - (bounds.begp)])
                else:
                    ci_z[p - 1, iv - 1] = (F_0P4 * cair[(p) - (bounds.begp)])
                niter = 0
                niter = (niter + 1)
                ciold = ci_z[p - 1, iv - 1]
                ciold, gs_mol[p - 1, iv - 1], niter, photosyns_vars = hybrid(ciold, p, iv, c, t, gb_mol[p - 1], je, cair[(p) - (bounds.begp)], oair[(p) - (bounds.begp)], lmr_z[p - 1, iv - 1], par_z[p - 1, iv - 1], rh_can, atm2lnd_vars, photosyns_vars)
                if (an[p - 1, iv - 1] < 0.0):
                    gs_mol[p - 1, iv - 1] = bbb[p - 1]
                cs = (cair[(p) - (bounds.begp)] - (((F_1P4 / gb_mol[p - 1]) * an[p - 1, iv - 1]) * forc_pbot[t - 1]))
                cs = _f_max(cs, F_1PEM06)
                ci_z[p - 1, iv - 1] = (cair[(p) - (bounds.begp)] - (((an[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol[p - 1, iv - 1]) + (F_1P6 * gb_mol[p - 1])))) / ((gb_mol[p - 1] * gs_mol[p - 1, iv - 1]))))
                gs = (gs_mol[p - 1, iv - 1] / cf)
                rs_z[p - 1, iv - 1] = _f_min((1.0 / gs), rsmax0)
                psn_z[p - 1, iv - 1] = ag[p - 1, iv - 1]
                psn_wc_z[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z[(p) - (bounds.begp), iv - 1] = 0.0
                if ((ac[p - 1, iv - 1] <= aj[p - 1, iv - 1]) and (ac[p - 1, iv - 1] <= ap[p - 1, iv - 1])):
                    psn_wc_z[(p) - (bounds.begp), iv - 1] = psn_z[p - 1, iv - 1]
                elif ((aj[p - 1, iv - 1] < ac[p - 1, iv - 1]) and (aj[p - 1, iv - 1] <= ap[p - 1, iv - 1])):
                    psn_wj_z[(p) - (bounds.begp), iv - 1] = psn_z[p - 1, iv - 1]
                elif ((ap[p - 1, iv - 1] < ac[p - 1, iv - 1]) and (ap[p - 1, iv - 1] < aj[p - 1, iv - 1])):
                    psn_wp_z[(p) - (bounds.begp), iv - 1] = psn_z[p - 1, iv - 1]
                if (gs_mol[p - 1, iv - 1] < 0.0):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    raise RuntimeError('endrun')  # endrun (infra stub)
                    raise SystemExit('')  # STOP
                hs = ((((gb_mol[p - 1] * ceair) + (gs_mol[p - 1, iv - 1] * esat_tv[(p) - (bounds.begp)]))) / ((((gb_mol[p - 1] + gs_mol[p - 1, iv - 1])) * esat_tv[(p) - (bounds.begp)])))
                rh_leaf[p - 1] = hs
                gs_mol_err = (((((mbb[p - 1] * _f_max(an[p - 1, iv - 1], 0.0)) * hs) / cs) * forc_pbot[t - 1]) + bbb[p - 1])
                if (abs((gs_mol[p - 1, iv - 1] - gs_mol_err)) > F_1PEM01):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        psncan = 0.0
        psncan_wc = 0.0
        psncan_wj = 0.0
        psncan_wp = 0.0
        lmrcan = 0.0
        gscan = 0.0
        laican = 0.0
        for iv in range(1, nrad[p - 1] + 1):
            psncan = (psncan + (psn_z[p - 1, iv - 1] * lai_z[p - 1, iv - 1]))
            psncan_wc = (psncan_wc + (psn_wc_z[(p) - (bounds.begp), iv - 1] * lai_z[p - 1, iv - 1]))
            psncan_wj = (psncan_wj + (psn_wj_z[(p) - (bounds.begp), iv - 1] * lai_z[p - 1, iv - 1]))
            psncan_wp = (psncan_wp + (psn_wp_z[(p) - (bounds.begp), iv - 1] * lai_z[p - 1, iv - 1]))
            lmrcan = (lmrcan + (lmr_z[p - 1, iv - 1] * lai_z[p - 1, iv - 1]))
            gscan = (gscan + (lai_z[p - 1, iv - 1] / ((rb[(p) - (bounds.begp)] + rs_z[p - 1, iv - 1]))))
            laican = (laican + lai_z[p - 1, iv - 1])
        if (laican > 0.0):
            psn[p - 1] = (psncan / laican)
            psn_wc[p - 1] = (psncan_wc / laican)
            psn_wj[p - 1] = (psncan_wj / laican)
            psn_wp[p - 1] = (psncan_wp / laican)
            lmr[p - 1] = (lmrcan / laican)
            rs[p - 1] = ((laican / gscan) - rb[(p) - (bounds.begp)])
        else:
            psn[p - 1] = 0.0
            psn_wc[p - 1] = 0.0
            psn_wj[p - 1] = 0.0
            psn_wp[p - 1] = 0.0
            lmr[p - 1] = 0.0
            rs[p - 1] = 0.0
    return atm2lnd_vars, surfalb_vars, solarabs_vars, canopystate_vars, photosyns_vars

def photosynthesistotal(fn, filterp, atm2lnd_vars, cnstate_vars, canopystate_vars, photosyns_vars):
    """L978-L1065 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    f = 0
    fp = 0
    p = 0
    l = 0
    t = 0
    g = 0
    # B001 <- L998-L1063
    forc_pco2 = _top.top_as.pco2bot
    forc_pc13o2 = _top.top_as.pc13o2bot
    forc_po2 = _top.top_as.po2bot
    rc14_atm = cnstate_vars.rc14_atm_patch
    laisun = canopystate_vars.laisun_patch
    laisha = canopystate_vars.laisha_patch
    psnsun = photosyns_vars.psnsun_patch
    psnsha = photosyns_vars.psnsha_patch
    rc13_canair = photosyns_vars.rc13_canair_patch
    rc13_psnsun = photosyns_vars.rc13_psnsun_patch
    rc13_psnsha = photosyns_vars.rc13_psnsha_patch
    alphapsnsun = photosyns_vars.alphapsnsun_patch
    alphapsnsha = photosyns_vars.alphapsnsha_patch
    psnsun_wc = photosyns_vars.psnsun_wc_patch
    psnsun_wj = photosyns_vars.psnsun_wj_patch
    psnsun_wp = photosyns_vars.psnsun_wp_patch
    psnsha_wc = photosyns_vars.psnsha_wc_patch
    psnsha_wj = photosyns_vars.psnsha_wj_patch
    psnsha_wp = photosyns_vars.psnsha_wp_patch
    c13_psnsun = photosyns_vars.c13_psnsun_patch
    c13_psnsha = photosyns_vars.c13_psnsha_patch
    c14_psnsun = photosyns_vars.c14_psnsun_patch
    c14_psnsha = photosyns_vars.c14_psnsha_patch
    fpsn = photosyns_vars.fpsn_patch
    fpsn_wc = photosyns_vars.fpsn_wc_patch
    fpsn_wj = photosyns_vars.fpsn_wj_patch
    fpsn_wp = photosyns_vars.fpsn_wp_patch
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        if (not _elm_varctl.use_fates):
            fpsn[p - 1] = ((psnsun[p - 1] * laisun[p - 1]) + (psnsha[p - 1] * laisha[p - 1]))
            fpsn_wc[p - 1] = ((psnsun_wc[p - 1] * laisun[p - 1]) + (psnsha_wc[p - 1] * laisha[p - 1]))
            fpsn_wj[p - 1] = ((psnsun_wj[p - 1] * laisun[p - 1]) + (psnsha_wj[p - 1] * laisha[p - 1]))
            fpsn_wp[p - 1] = ((psnsun_wp[p - 1] * laisun[p - 1]) + (psnsha_wp[p - 1] * laisha[p - 1]))
        if _elm_varctl.use_cn:
            if _elm_varctl.use_c13:
                rc13_canair[p - 1] = (forc_pc13o2[t - 1] / ((forc_pco2[t - 1] - forc_pc13o2[t - 1])))
                rc13_psnsun[p - 1] = (rc13_canair[p - 1] / alphapsnsun[p - 1])
                rc13_psnsha[p - 1] = (rc13_canair[p - 1] / alphapsnsha[p - 1])
                c13_psnsun[p - 1] = (psnsun[p - 1] * ((rc13_psnsun[p - 1] / ((1.0 + rc13_psnsun[p - 1])))))
                c13_psnsha[p - 1] = (psnsha[p - 1] * ((rc13_psnsha[p - 1] / ((1.0 + rc13_psnsha[p - 1])))))
            if _elm_varctl.use_c14:
                c14_psnsun[p - 1] = (rc14_atm[p - 1] * psnsun[p - 1])
                c14_psnsha[p - 1] = (rc14_atm[p - 1] * psnsha[p - 1])
    return photosyns_vars

def fractionation(bounds, fn, filterp, cnstate_vars, solarabs_vars, surfalb_vars, photosyns_vars, phase):
    """L1068-L1141 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    par_z = None
    alphapsn = None
    f = 0
    p = 0
    c = 0
    t = 0
    g = 0
    iv = 0
    co2 = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    ci = 0.0
    # B001 <- L1095-L1139
    forc_pbot = _top.top_as.pbot
    forc_pco2 = _top.top_as.pco2bot
    c3psn = _veg.veg_vp.c3psn
    nrad = surfalb_vars.nrad_patch
    downreg = cnstate_vars.downreg_patch
    an = photosyns_vars.an_patch
    gb_mol = photosyns_vars.gb_mol_patch
    gs_mol = photosyns_vars.gs_mol_patch
    if (phase == 1):
        par_z = solarabs_vars.parsun_z_patch  # ptr alias (view)
        alphapsn = photosyns_vars.alphapsnsun_patch  # ptr alias (view)
    elif (phase == 0):
        par_z = solarabs_vars.parsha_z_patch  # ptr alias (view)
        alphapsn = photosyns_vars.alphapsnsha_patch  # ptr alias (view)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        g = _vege.veg_pp.gridcell[p - 1]
        co2[(p) - (bounds.begp)] = forc_pco2[t - 1]
        for iv in range(1, nrad[p - 1] + 1):
            if (par_z[p - 1, iv - 1] <= 0.0):
                alphapsn[p - 1] = 1.0
            else:
                ci = (co2[(p) - (bounds.begp)] - ((((((an[p - 1, iv - 1] * ((1.0 - downreg[p - 1])))) * forc_pbot[t - 1]) * (((F_1P4 * gs_mol[p - 1, iv - 1]) + (F_1P6 * gb_mol[p - 1])))) / ((gb_mol[p - 1] * gs_mol[p - 1, iv - 1])))))
                alphapsn[p - 1] = (1.0 + ((((((c3psn[(_vege.veg_pp.itype[p - 1]) - (0)] * ((F_4P4 + ((F_22P6 * ((ci / co2[(p) - (bounds.begp)])))))))) + ((((1.0 - c3psn[(_vege.veg_pp.itype[p - 1]) - (0)])) * F_4P4)))) / F_1000P)))
    return photosyns_vars

def hybrid(x0, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars):
    """L1144-L1259 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    gs_mol = 0.0
    iter = 0
    eps = np.float64('1.E-2')
    eps1 = np.float64('1.E-4')
    itmax = 40
    a = 0.0
    b = 0.0
    fa = 0.0
    fb = 0.0
    x1 = 0.0
    f0 = 0.0
    f1 = 0.0
    x = 0.0
    dx = 0.0
    tol = 0.0
    minx = 0.0
    minf = 0.0
    # B001 <- L1188-L1189
    f0, gs_mol, photosyns_vars = ci_func(x0, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars)
    # B002 <- L1191-L1191
    if (f0 == 0.0):
        return x0, gs_mol, iter, photosyns_vars
    # B003 <- L1193-L1193
    minx = x0
    # B004 <- L1194-L1194
    minf = f0
    # B005 <- L1195-L1195
    x1 = (x0 * F_0P99)
    # B006 <- L1197-L1198
    f1, gs_mol, photosyns_vars = ci_func(x1, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars)
    # B007 <- L1200-L1203
    if (f1 == 0.0):
        x0 = x1
        return x0, gs_mol, iter, photosyns_vars
    # B008 <- L1204-L1207
    if (f1 < minf):
        minx = x1
        minf = f1
    # B009 <- L1210-L1210
    iter = 0
    # B010 <- L1211-L1257
    while True:
        iter = (iter + 1)
        dx = (-((f1 * ((x1 - x0))) / ((f1 - f0))))
        x = (x1 + dx)
        tol = (abs(x) * eps)
        if (abs(dx) < tol):
            x0 = x
            break
        x0 = x1
        f0 = f1
        x1 = x
        f1, gs_mol, photosyns_vars = ci_func(x1, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars)
        if (f1 < minf):
            minx = x1
            minf = f1
        if (abs(f1) <= eps1):
            x0 = x1
            break
        if ((f1 * f0) < 0.0):
            x, gs_mol, photosyns_vars = brent(x0, x1, f0, f1, tol, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, gs_mol, atm2lnd_vars, photosyns_vars)
            x0 = x
            break
        if (iter > itmax):
            f1, gs_mol, photosyns_vars = ci_func(minx, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars)
            break
    return x0, gs_mol, iter, photosyns_vars

def brent(x1, x2, f1, f2, tol, ip, iv, ic, it, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, gs_mol, atm2lnd_vars, photosyns_vars):
    """L1262-L1374 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    x = 0.0
    itmax = 20
    eps = np.float64('1.E-2')
    iter = 0
    a = 0.0
    b = 0.0
    c = 0.0
    d = 0.0
    e = 0.0
    fa = 0.0
    fb = 0.0
    fc = 0.0
    p = 0.0
    q = 0.0
    r = 0.0
    s = 0.0
    tol1 = 0.0
    xm = 0.0
    # B001 <- L1297-L1297
    a = x1
    # B002 <- L1298-L1298
    b = x2
    # B003 <- L1299-L1299
    fa = f1
    # B004 <- L1300-L1300
    fb = f2
    # B005 <- L1301-L1304
    if ((((fa > 0.0) and (fb > 0.0))) or (((fa < 0.0) and (fb < 0.0)))):
        pass  # write(iulog,...) log — no dataflow
        raise RuntimeError('endrun')  # endrun (infra stub)
    # B006 <- L1305-L1305
    c = b
    # B007 <- L1306-L1306
    fc = fb
    # B008 <- L1307-L1307
    iter = 0
    # B009 <- L1308-L1368
    while True:
        if (iter == itmax):
            break
        iter = (iter + 1)
        if ((((fb > 0.0) and (fc > 0.0))) or (((fb < 0.0) and (fc < 0.0)))):
            c = a
            fc = fa
            d = (b - a)
            e = d
        if (abs(fc) < abs(fb)):
            a = b
            b = c
            c = a
            fa = fb
            fb = fc
            fc = fa
        tol1 = (((F_2P * eps) * abs(b)) + (0.5 * tol))
        xm = (0.5 * ((c - b)))
        if ((abs(xm) <= tol1) or (fb == 0.0)):
            x = b
            return x, gs_mol, photosyns_vars
        if ((abs(e) >= tol1) and (abs(fa) > abs(fb))):
            s = (fb / fa)
            if (a == c):
                p = ((F_2P * xm) * s)
                q = (1.0 - s)
            else:
                q = (fa / fc)
                r = (fb / fc)
                p = (s * (((((F_2P * xm) * q) * ((q - r))) - (((b - a)) * ((r - 1.0))))))
                q = ((((q - 1.0)) * ((r - 1.0))) * ((s - 1.0)))
            if (p > 0.0):
                q = (-q)
            p = abs(p)
            if ((F_2P * p) < _f_min((((F_3P * xm) * q) - abs((tol1 * q))), abs((e * q)))):
                e = d
                d = (p / q)
            else:
                d = xm
                e = d
        else:
            d = xm
            e = d
        a = b
        fa = fb
        if (abs(d) > tol1):
            b = (b + d)
        else:
            b = (b + _f_sign(tol1, xm))
        fb, gs_mol, photosyns_vars = ci_func(b, ip, iv, ic, it, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars)
        if (fb == 0.0):
            break
    # B010 <- L1371-L1371
    x = b
    # B011 <- L1373-L1373
    return x, gs_mol, photosyns_vars

def ft(tl, ha):
    """L1377-L1399 function (machine-translated)."""
    ans = 0.0
    # B001 <- L1396-L1396
    ans = math.exp(((ha / (((_elm_varcon.rgas * F_1PEM3) * ((TFRZ + F_25P))))) * ((1.0 - (((TFRZ + F_25P)) / tl)))))
    # B002 <- L1398-L1398
    return ans

def fth(tl, hd, se, scalefactor):
    """L1402-L1425 function (machine-translated)."""
    ans = 0.0
    # B001 <- L1422-L1422
    ans = (scalefactor / ((1.0 + math.exp(((((-hd) + (se * tl))) / (((_elm_varcon.rgas * F_1PEM3) * tl)))))))
    # B002 <- L1424-L1424
    return ans

def fth25(hd, se):
    """L1428-L1450 function (machine-translated)."""
    ans = 0.0
    # B001 <- L1447-L1447
    ans = (1.0 + math.exp(((((-hd) + (se * ((TFRZ + F_25P))))) / (((_elm_varcon.rgas * F_1PEM3) * ((TFRZ + F_25P)))))))
    # B002 <- L1449-L1449
    return ans

def ci_func(ci, p, iv, c, t, gb_mol, je, cair, oair, lmr_z, par_z, rh_can, atm2lnd_vars, photosyns_vars):
    """L1453-L1577 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fval = 0.0
    gs_mol = 0.0
    ai = 0.0
    cs = 0.0
    aquad = 0.0
    bquad = 0.0
    cquad = 0.0
    r1 = 0.0
    r2 = 0.0
    fnps = 0.0
    theta_psii = 0.0
    theta_ip = 0.0
    # B001 <- L1491-L1575
    forc_pbot = _top.top_as.pbot
    c3flag = photosyns_vars.c3flag_patch
    ac = photosyns_vars.ac_patch
    aj = photosyns_vars.aj_patch
    ap = photosyns_vars.ap_patch
    ag = photosyns_vars.ag_patch
    an = photosyns_vars.an_patch
    vcmax_z = photosyns_vars.vcmax_z_patch
    cp = photosyns_vars.cp_patch
    kc = photosyns_vars.kc_patch
    ko = photosyns_vars.ko_patch
    qe = photosyns_vars.qe_patch
    tpu_z = photosyns_vars.tpu_z_patch
    kp_z = photosyns_vars.kp_z_patch
    theta_cj = photosyns_vars.theta_cj_patch
    bbb = photosyns_vars.bbb_patch
    mbb = photosyns_vars.mbb_patch
    fnps = F_0P15
    theta_psii = F_0P7
    theta_ip = F_0P95
    if c3flag[p - 1]:
        ac[p - 1, iv - 1] = ((vcmax_z[p - 1, iv - 1] * _f_max((ci - cp[p - 1]), 0.0)) / ((ci + (kc[p - 1] * ((1.0 + (oair / ko[p - 1])))))))
        aj[p - 1, iv - 1] = ((je * _f_max((ci - cp[p - 1]), 0.0)) / (((F_4P * ci) + (F_8P * cp[p - 1]))))
        ap[p - 1, iv - 1] = (F_3P * tpu_z[p - 1, iv - 1])
    else:
        ac[p - 1, iv - 1] = vcmax_z[p - 1, iv - 1]
        aj[p - 1, iv - 1] = ((qe[p - 1] * par_z) * F_4P6)
        ap[p - 1, iv - 1] = ((kp_z[p - 1, iv - 1] * _f_max(ci, 0.0)) / forc_pbot[t - 1])
    aquad = theta_cj[p - 1]
    bquad = (-((ac[p - 1, iv - 1] + aj[p - 1, iv - 1])))
    cquad = (ac[p - 1, iv - 1] * aj[p - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ai = _f_min(r1, r2)
    aquad = theta_ip
    bquad = (-((ai + ap[p - 1, iv - 1])))
    cquad = (ai * ap[p - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ag[p - 1, iv - 1] = _f_min(r1, r2)
    an[p - 1, iv - 1] = (ag[p - 1, iv - 1] - lmr_z)
    if (an[p - 1, iv - 1] < 0.0):
        fval = 0.0
        return fval, gs_mol, photosyns_vars
    cs = (cair - (((F_1P4 / gb_mol) * an[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cs = _f_max(cs, F_1PEM06)
    aquad = cs
    bquad = ((cs * ((gb_mol - bbb[p - 1]))) - ((mbb[p - 1] * an[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cquad = (-(gb_mol * (((cs * bbb[p - 1]) + (((mbb[p - 1] * an[p - 1, iv - 1]) * forc_pbot[t - 1]) * rh_can)))))
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    gs_mol = _f_max(r1, r2)
    fval = ((ci - cair) + (((an[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol) + (F_1P6 * gb_mol)))) / ((gb_mol * gs_mol))))
    return fval, gs_mol, photosyns_vars

def photosynthesishydraulicstress(bounds, fn, filterp, esat_tv, eair, oair, cair, rb, bsun, bsha, btran, dayl_factor, qsatl, qaf, atm2lnd_inst, soilstate_inst, surfalb_inst, solarabs_inst, canopystate_inst, photosyns_inst):
    """L1580-L2665 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    sun = 1
    sha = 2
    croot_lateral_length = np.float64('0.25')
    c_to_b = np.float64('2.0')
    froot_carbon = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    croot_carbon = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    jmax_z = np.zeros(((bounds.endp) - (bounds.begp) + 1, 2, NLEVCAN,), dtype=np.float64)
    bbbopt = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    mbbopt = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    kn = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    vcmax25top = 0.0
    jmax25top = 0.0
    tpu25top = 0.0
    lmr25top = 0.0
    kp25top = 0.0
    vcmax25_sun = 0.0
    vcmax25_sha = 0.0
    jmax25_sun = 0.0
    jmax25_sha = 0.0
    tpu25_sun = 0.0
    tpu25_sha = 0.0
    lmr25_sun = 0.0
    lmr25_sha = 0.0
    kp25_sun = 0.0
    kp25_sha = 0.0
    kc25 = 0.0
    ko25 = 0.0
    cp25 = 0.0
    vcmaxha = 0.0
    jmaxha = 0.0
    tpuha = 0.0
    lmrha = 0.0
    kcha = 0.0
    koha = 0.0
    cpha = 0.0
    vcmaxhd = 0.0
    jmaxhd = 0.0
    tpuhd = 0.0
    lmrhd = 0.0
    vcmaxse = 0.0
    jmaxse = 0.0
    tpuse = 0.0
    lmrse = 0.0
    vcmaxc = 0.0
    jmaxc = 0.0
    tpuc = 0.0
    lmrc = 0.0
    fnps = 0.0
    theta_psii = 0.0
    theta_ip = 0.0
    f = 0
    p = 0
    c = 0
    t = 0
    iv = 0
    cf = 0.0
    rsmax0 = 0.0
    gb = 0.0
    cs_sun = 0.0
    cs_sha = 0.0
    gs = 0.0
    hs = 0.0
    sco = 0.0
    ft = 0.0
    fth = 0.0
    fth25 = 0.0
    tl = 0.0
    ha = 0.0
    hd = 0.0
    se = 0.0
    scalefactor = 0.0
    ciold = 0.0
    gs_mol_err = 0.0
    je_sun = 0.0
    je_sha = 0.0
    qabs = 0.0
    aquad = 0.0
    bquad = 0.0
    cquad = 0.0
    r1 = 0.0
    r2 = 0.0
    ceair = 0.0
    fnr = 0.0
    act25 = 0.0
    iter1 = 0
    iter2 = 0
    nscaler = 0.0
    nscaler_sun = 0.0
    nscaler_sha = 0.0
    ai = 0.0
    psn_wc_z_sun = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wj_z_sun = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wp_z_sun = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wc_z_sha = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wj_z_sha = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    psn_wp_z_sha = np.zeros(((bounds.endp) - (bounds.begp) + 1, NLEVCAN,), dtype=np.float64)
    rh_leaf_sun = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    rh_leaf_sha = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    psncan_sun = 0.0
    psncan_wc_sun = 0.0
    psncan_wj_sun = 0.0
    psncan_wp_sun = 0.0
    lmrcan_sun = 0.0
    gscan_sun = 0.0
    laican_sun = 0.0
    psncan_sha = 0.0
    psncan_wc_sha = 0.0
    psncan_wj_sha = 0.0
    psncan_wp_sha = 0.0
    lmrcan_sha = 0.0
    gscan_sha = 0.0
    laican_sha = 0.0
    laican = 0.0
    rh_can = 0.0
    an_sun = None
    an_sha = None
    lai_z_sun = None
    par_z_sun = None
    vcmaxcint_sun = None
    alphapsn_sun = None
    psn_sun = None
    psn_wc_sun = None
    psn_wj_sun = None
    psn_wp_sun = None
    psn_z_sun = None
    lmr_sun = None
    lmr_z_sun = None
    rs_sun = None
    rs_z_sun = None
    ci_z_sun = None
    o3coefv_sun = None
    o3coefg_sun = None
    gs_mol_sun = None
    lai_z_sha = None
    par_z_sha = None
    vcmaxcint_sha = None
    alphapsn_sha = None
    psn_sha = None
    psn_wc_sha = None
    psn_wj_sha = None
    psn_wp_sha = None
    psn_z_sha = None
    lmr_sha = None
    lmr_z_sha = None
    rs_sha = None
    rs_z_sha = None
    ci_z_sha = None
    o3coefv_sha = None
    o3coefg_sha = None
    gs_mol_sha = None
    vegwp = None
    sum_nscaler = 0.0
    total_lai = 0.0
    nptreemax = 0
    j = 0
    rs_resis = 0.0
    r_soil = 0.0
    root_biomass_density = 0.0
    root_cross_sec_area = 0.0
    root_length_density = 0.0
    froot_average_length = 0.0
    croot_average_length = 0.0
    soil_conductance = 0.0
    root_conductance = 0.0
    rai = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    rai_n = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    fs = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    fs_n = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    gsminsun = 0.0
    gsminsha = 0.0
    gs_slope_sun = 0.0
    gs_slope_sha = 0.0
    lnc = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    lpc = np.zeros(((bounds.endp) - (bounds.begp) + 1,), dtype=np.float64)
    grav2 = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    # B001 <- L1825-L1825
    def ft(tl, ha):  # statement function
        return math.exp(((ha / (((_elm_varcon.rgas * F_1PEM3) * ((TFRZ + F_25P))))) * ((1.0 - (((TFRZ + F_25P)) / tl)))))
    # B002 <- L1826-L1826
    def fth(tl, hd, se, scalefactor):  # statement function
        return (scalefactor / ((1.0 + math.exp(((((-hd) + (se * tl))) / (((_elm_varcon.rgas * F_1PEM3) * tl)))))))
    # B003 <- L1827-L1827
    def fth25(hd, se):  # statement function
        return (1.0 + math.exp(((((-hd) + (se * ((TFRZ + F_25P))))) / (((_elm_varcon.rgas * F_1PEM3) * ((TFRZ + F_25P)))))))
    # B004 <- L1832-L2663
    qflx_rootsoi_col = _col.col_wf.qflx_rootsoi
    k_soil_root = soilstate_inst.k_soil_root_patch
    hk_l = soilstate_inst.hk_l_col
    hksat = soilstate_inst.hksat_col
    smp = soilstate_inst.smp_l_col
    root_conductance_patch = soilstate_inst.root_conductance_patch
    soil_conductance_patch = soilstate_inst.soil_conductance_patch
    rootfr = soilstate_inst.rootfr_patch
    dz = _columntype.col_pp.dz
    z = _columntype.col_pp.z
    c3psn = _veg.veg_vp.c3psn
    leafcn = _veg.veg_vp.leafcn
    flnr = _veg.veg_vp.flnr
    fnitr = _veg.veg_vp.fnitr
    slatop = _veg.veg_vp.slatop
    stem_leaf = _veg.veg_vp.stem_leaf
    froot_leaf = _veg.veg_vp.froot_leaf
    croot_stem = _veg.veg_vp.croot_stem
    forc_pbot = _top.top_as.pbot
    t_veg = _veget.veg_es.t_veg
    t10 = _veget.veg_es.t_a10
    tgcm = _veget.veg_es.thm
    nrad = surfalb_inst.nrad_patch
    tlai_z = surfalb_inst.tlai_z_patch
    tlai = canopystate_inst.tlai_patch
    tsai = canopystate_inst.tsai_patch
    c3flag = photosyns_inst.c3flag_patch
    ac = photosyns_inst.ac_phs_patch
    aj = photosyns_inst.aj_phs_patch
    ap = photosyns_inst.ap_phs_patch
    ag = photosyns_inst.ag_phs_patch
    vcmax_z = photosyns_inst.vcmax_z_phs_patch
    tpu_z = photosyns_inst.tpu_z_phs_patch
    kp_z = photosyns_inst.kp_z_phs_patch
    gb_mol = photosyns_inst.gb_mol_patch
    cp = photosyns_inst.cp_patch
    kc = photosyns_inst.kc_patch
    ko = photosyns_inst.ko_patch
    qe = photosyns_inst.qe_patch
    theta_cj = photosyns_inst.theta_cj_patch
    bbb = photosyns_inst.bbb_patch
    mbb = photosyns_inst.mbb_patch
    rh_leaf = photosyns_inst.rh_leaf_patch
    leafn = _veget.veg_ns.leafn
    leafn_storage = _veget.veg_ns.leafn_storage
    leafn_xfer = _veget.veg_ns.leafn_xfer
    leafp = _veget.veg_ps.leafp
    leafp_storage = _veget.veg_ps.leafp_storage
    leafp_xfer = _veget.veg_ps.leafp_xfer
    i_vcmax = _veg.veg_vp.i_vc
    s_vcmax = _veg.veg_vp.s_vc
    bsw = soilstate_inst.bsw_col
    sucsat = soilstate_inst.sucsat_col
    ivt = _vege.veg_pp.itype
    an_sun = photosyns_inst.an_sun_patch  # ptr alias (view)
    an_sha = photosyns_inst.an_sha_patch  # ptr alias (view)
    par_z_sun = solarabs_inst.parsun_z_patch  # ptr alias (view)
    lai_z_sun = canopystate_inst.laisun_z_patch  # ptr alias (view)
    vcmaxcint_sun = surfalb_inst.vcmaxcintsun_patch  # ptr alias (view)
    alphapsn_sun = photosyns_inst.alphapsnsun_patch  # ptr alias (view)
    ci_z_sun = photosyns_inst.cisun_z_patch  # ptr alias (view)
    rs_sun = photosyns_inst.rssun_patch  # ptr alias (view)
    rs_z_sun = photosyns_inst.rssun_z_patch  # ptr alias (view)
    lmr_sun = photosyns_inst.lmrsun_patch  # ptr alias (view)
    lmr_z_sun = photosyns_inst.lmrsun_z_patch  # ptr alias (view)
    psn_sun = photosyns_inst.psnsun_patch  # ptr alias (view)
    psn_z_sun = photosyns_inst.psnsun_z_patch  # ptr alias (view)
    psn_wc_sun = photosyns_inst.psnsun_wc_patch  # ptr alias (view)
    psn_wj_sun = photosyns_inst.psnsun_wj_patch  # ptr alias (view)
    psn_wp_sun = photosyns_inst.psnsun_wp_patch  # ptr alias (view)
    gs_mol_sun = photosyns_inst.gs_mol_sun_patch  # ptr alias (view)
    par_z_sha = solarabs_inst.parsha_z_patch  # ptr alias (view)
    lai_z_sha = canopystate_inst.laisha_z_patch  # ptr alias (view)
    vcmaxcint_sha = surfalb_inst.vcmaxcintsha_patch  # ptr alias (view)
    alphapsn_sha = photosyns_inst.alphapsnsha_patch  # ptr alias (view)
    ci_z_sha = photosyns_inst.cisha_z_patch  # ptr alias (view)
    rs_sha = photosyns_inst.rssha_patch  # ptr alias (view)
    rs_z_sha = photosyns_inst.rssha_z_patch  # ptr alias (view)
    lmr_sha = photosyns_inst.lmrsha_patch  # ptr alias (view)
    lmr_z_sha = photosyns_inst.lmrsha_z_patch  # ptr alias (view)
    psn_sha = photosyns_inst.psnsha_patch  # ptr alias (view)
    psn_z_sha = photosyns_inst.psnsha_z_patch  # ptr alias (view)
    psn_wc_sha = photosyns_inst.psnsha_wc_patch  # ptr alias (view)
    psn_wj_sha = photosyns_inst.psnsha_wj_patch  # ptr alias (view)
    psn_wp_sha = photosyns_inst.psnsha_wp_patch  # ptr alias (view)
    gs_mol_sha = photosyns_inst.gs_mol_sha_patch  # ptr alias (view)
    vegwp = canopystate_inst.vegwp_patch  # ptr alias (view)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        froot_carbon[(p) - (bounds.begp)] = ((tlai[p - 1] / slatop[(ivt[p - 1]) - (0)]) * froot_leaf[(ivt[p - 1]) - (0)])
        croot_carbon[(p) - (bounds.begp)] = (((tlai[p - 1] / slatop[(ivt[p - 1]) - (0)]) * stem_leaf[(ivt[p - 1]) - (0)]) * croot_stem[(ivt[p - 1]) - (0)])
        for j in range(1, _elm_varpar.nlevsoi + 1):
            root_biomass_density = (((c_to_b * froot_carbon[(p) - (bounds.begp)]) * rootfr[p - 1, j - 1]) / dz[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])
            root_biomass_density = _f_max((c_to_b * 1.0), root_biomass_density)
            root_cross_sec_area = (_elm_varcon.rpi * (_veg.veg_vp.root_radius[(_vege.veg_pp.itype[p - 1]) - (0)] * _veg.veg_vp.root_radius[(_vege.veg_pp.itype[p - 1]) - (0)]))
            root_length_density = (root_biomass_density / ((_veg.veg_vp.root_density[(_vege.veg_pp.itype[p - 1]) - (0)] * root_cross_sec_area)))
            rai[j - 1] = ((((tsai[p - 1] + tlai[p - 1])) * _veg.veg_vp.froot_leaf[(_vege.veg_pp.itype[p - 1]) - (0)]) * rootfr[p - 1, j - 1])
            croot_average_length = croot_lateral_length
            r_soil = _f_sqrt((1.0 / ((_elm_varcon.rpi * root_length_density))))
            soil_conductance = (_f_min(hksat[c - 1, j - 1], hk_l[c - 1, j - 1]) / ((F32_1PE3 * r_soil)))
            fs[j - 1] = plc(smp[c - 1, j - 1], p, c, ROOT, VEG)
            root_conductance = ((((fs[j - 1] * rai[j - 1]) * params_inst.krmax[(_vege.veg_pp.itype[p - 1]) - (0)])) / ((croot_average_length + z[c - 1, (j) - (- _elm_varpar.nlevsno + 1)])))
            soil_conductance = _f_max(soil_conductance, F_1PEM16)
            root_conductance = _f_max(root_conductance, F_1PEM16)
            root_conductance_patch[p - 1, j - 1] = root_conductance
            soil_conductance_patch[p - 1, j - 1] = soil_conductance
            rs_resis = ((1.0 / soil_conductance) + (1.0 / root_conductance))
            if (((rai[j - 1] * rootfr[p - 1, j - 1]) > 0.0) and (j > 1)):
                k_soil_root[p - 1, j - 1] = (1.0 / rs_resis)
            else:
                k_soil_root[p - 1, j - 1] = 0.0
    fnps = F_0P15
    theta_psii = F_0P7
    theta_ip = F_0P95
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        fnr = _veg.veg_vp.fnr[(_vege.veg_pp.itype[p - 1]) - (0)]
        act25 = _veg.veg_vp.act25[(_vege.veg_pp.itype[p - 1]) - (0)]
        act25 = ((act25 * F_1000P0) / F_60P0)
        kcha = _veg.veg_vp.kcha[(_vege.veg_pp.itype[p - 1]) - (0)]
        koha = _veg.veg_vp.koha[(_vege.veg_pp.itype[p - 1]) - (0)]
        cpha = _veg.veg_vp.cpha[(_vege.veg_pp.itype[p - 1]) - (0)]
        vcmaxha = _veg.veg_vp.vcmaxha[(_vege.veg_pp.itype[p - 1]) - (0)]
        jmaxha = _veg.veg_vp.jmaxha[(_vege.veg_pp.itype[p - 1]) - (0)]
        tpuha = _veg.veg_vp.tpuha[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrha = _veg.veg_vp.lmrha[(_vege.veg_pp.itype[p - 1]) - (0)]
        vcmaxhd = _veg.veg_vp.vcmaxhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        jmaxhd = _veg.veg_vp.jmaxhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        tpuhd = _veg.veg_vp.tpuhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrhd = _veg.veg_vp.lmrhd[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrse = _veg.veg_vp.lmrse[(_vege.veg_pp.itype[p - 1]) - (0)]
        lmrc = fth25(lmrhd, lmrse)
        if (_f_nint(c3psn[(_vege.veg_pp.itype[p - 1]) - (0)]) == 1):
            c3flag[p - 1] = True
        elif (_f_nint(c3psn[(_vege.veg_pp.itype[p - 1]) - (0)]) == 0):
            c3flag[p - 1] = False
        if c3flag[p - 1]:
            qe[p - 1] = _veg.veg_vp.qe[(_vege.veg_pp.itype[p - 1]) - (0)]
            theta_cj[p - 1] = _veg.veg_vp.theta_cj[(_vege.veg_pp.itype[p - 1]) - (0)]
            bbbopt[(p) - (bounds.begp)] = _veg.veg_vp.bbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
            mbbopt[(p) - (bounds.begp)] = _veg.veg_vp.mbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
        else:
            qe[p - 1] = _veg.veg_vp.qe[(_vege.veg_pp.itype[p - 1]) - (0)]
            theta_cj[p - 1] = _veg.veg_vp.theta_cj[(_vege.veg_pp.itype[p - 1]) - (0)]
            bbbopt[(p) - (bounds.begp)] = _veg.veg_vp.bbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
            mbbopt[(p) - (bounds.begp)] = _veg.veg_vp.mbbopt[(_vege.veg_pp.itype[p - 1]) - (0)]
        bbb[p - 1] = bbbopt[(p) - (bounds.begp)]
        mbb[p - 1] = mbbopt[(p) - (bounds.begp)]
        kc25 = (((F_404P9 / F_1PE06)) * forc_pbot[t - 1])
        ko25 = (((F_278P4 / F_1PE03)) * forc_pbot[t - 1])
        sco = ((0.5 * F_0P209) / ((F_42P75 / F_1PE06)))
        cp25 = ((0.5 * oair[(p) - (bounds.begp)]) / sco)
        kc[p - 1] = (kc25 * ft(t_veg[p - 1], kcha))
        ko[p - 1] = (ko25 * ft(t_veg[p - 1], koha))
        cp[p - 1] = (cp25 * ft(t_veg[p - 1], cpha))
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        if (not _allocationmod.nu_com_leaf_physiology):
            lnc[(p) - (bounds.begp)] = (1.0 / ((slatop[(_vege.veg_pp.itype[p - 1]) - (0)] * leafcn[(_vege.veg_pp.itype[p - 1]) - (0)])))
            vcmax25top = ((((lnc[(p) - (bounds.begp)] * flnr[(_vege.veg_pp.itype[p - 1]) - (0)]) * fnr) * act25) * dayl_factor[(p) - (bounds.begp)])
            if (not _elm_varctl.use_cn):
                vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
            else:
                if _elm_varctl.carbon_only:
                    vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
            jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
        else:
            if (_elm_varctl.carbon_only or _elm_varctl.carbonphosphorus_only):
                lnc[(p) - (bounds.begp)] = (1.0 / ((slatop[(_vege.veg_pp.itype[p - 1]) - (0)] * leafcn[(_vege.veg_pp.itype[p - 1]) - (0)])))
                vcmax25top = ((((lnc[(p) - (bounds.begp)] * flnr[(_vege.veg_pp.itype[p - 1]) - (0)]) * fnr) * act25) * dayl_factor[(p) - (bounds.begp)])
                vcmax25top = (vcmax25top * fnitr[(_vege.veg_pp.itype[p - 1]) - (0)])
                jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
            elif _elm_varctl.carbonnitrogen_only:
                sum_nscaler = 0.0
                laican = 0.0
                total_lai = 0.0
                for iv in range(1, nrad[p - 1] + 1):
                    if (iv == 1):
                        laican = (0.5 * tlai_z[p - 1, iv - 1])
                    else:
                        laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
                    total_lai = (total_lai + tlai_z[p - 1, iv - 1])
                    if (NLEVCAN == 1):
                        nscaler = 1.0
                    elif (NLEVCAN > 1):
                        nscaler = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
                    sum_nscaler = (sum_nscaler + nscaler)
                if ((total_lai > 0.0) and (sum_nscaler > 0.0)):
                    lnc[(p) - (bounds.begp)] = (leafn[p - 1] / ((total_lai * sum_nscaler)))
                    lnc[(p) - (bounds.begp)] = _f_min(_f_max(lnc[(p) - (bounds.begp)], F_0P25), F_3P0)
                else:
                    lnc[(p) - (bounds.begp)] = 0.0
                vcmax25top = (((i_vcmax[(_vege.veg_pp.itype[p - 1]) - (0)] + (s_vcmax[(_vege.veg_pp.itype[p - 1]) - (0)] * lnc[(p) - (bounds.begp)]))) * dayl_factor[(p) - (bounds.begp)])
                jmax25top = (((F_2P59 - (F_0P035 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))) * vcmax25top)
            else:
                if (_vege.veg_pp.active[p - 1] and ((_vege.veg_pp.itype[p - 1] != _pftvarcon.noveg))):
                    sum_nscaler = 0.0
                    laican = 0.0
                    total_lai = 0.0
                    for iv in range(1, nrad[p - 1] + 1):
                        if (iv == 1):
                            laican = (0.5 * tlai_z[p - 1, iv - 1])
                        else:
                            laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
                        total_lai = (total_lai + tlai_z[p - 1, iv - 1])
                        if (NLEVCAN == 1):
                            nscaler = 1.0
                        elif (NLEVCAN > 1):
                            nscaler = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
                        sum_nscaler = (sum_nscaler + nscaler)
                    if ((total_lai > 0.0) and (sum_nscaler > 0.0)):
                        lnc[(p) - (bounds.begp)] = (leafn[p - 1] / ((total_lai * sum_nscaler)))
                        lpc[(p) - (bounds.begp)] = (leafp[p - 1] / ((total_lai * sum_nscaler)))
                        lnc[(p) - (bounds.begp)] = _f_min(_f_max(lnc[(p) - (bounds.begp)], F_0P25), F_3P0)
                        lpc[(p) - (bounds.begp)] = _f_min(_f_max(lpc[(p) - (bounds.begp)], F_0P014), F_0P85)
                        vcmax25top = (math.exp((((_pftvarcon.vcmax_np1[(_vege.veg_pp.itype[p - 1]) - (0)] + (_pftvarcon.vcmax_np2[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lnc[(p) - (bounds.begp)]))) + (_pftvarcon.vcmax_np3[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lpc[(p) - (bounds.begp)]))) + ((_pftvarcon.vcmax_np4[(_vege.veg_pp.itype[p - 1]) - (0)] * _f_log(lnc[(p) - (bounds.begp)])) * _f_log(lpc[(p) - (bounds.begp)])))) * dayl_factor[(p) - (bounds.begp)])
                        jmax25top = (math.exp(((_pftvarcon.jmax_np1 + (_pftvarcon.jmax_np2 * _f_log(vcmax25top))) + (_pftvarcon.jmax_np3 * _f_log(lpc[(p) - (bounds.begp)])))) * dayl_factor[(p) - (bounds.begp)])
                        vcmax25top = _f_min(_f_max(vcmax25top, F_10P0), F_150P0)
                        jmax25top = _f_min(_f_max(jmax25top, F_10P0), F_250P0)
                    else:
                        lnc[(p) - (bounds.begp)] = 0.0
                        lpc[(p) - (bounds.begp)] = 0.0
                        vcmax25top = 0.0
                        jmax25top = 0.0
                else:
                    lnc[(p) - (bounds.begp)] = 0.0
                    vcmax25top = 0.0
                    jmax25top = 0.0
        tpu25top = (F_0P167 * vcmax25top)
        kp25top = (F_20000P * vcmax25top)
        if (dayl_factor[(p) - (bounds.begp)] == 0.0):
            kn[(p) - (bounds.begp)] = 0.0
        else:
            kn[(p) - (bounds.begp)] = math.exp((((F_0P00963 * vcmax25top) / dayl_factor[(p) - (bounds.begp)]) - F_2P43))
        if _elm_varctl.use_cn:
            lmr25top = (F_2P525EM6 * ((_sha.paramsshareinst.q10_mr ** ((((F_25P - F_20P)) / F_10P)))))
            lmr25top = ((lmr25top * lnc[(p) - (bounds.begp)]) / F_12PEM06)
        else:
            if c3flag[p - 1]:
                lmr25top = (vcmax25top * F_0P015)
            else:
                lmr25top = (vcmax25top * F_0P025)
        laican = 0.0
        for iv in range(1, nrad[p - 1] + 1):
            if (iv == 1):
                laican = (0.5 * tlai_z[p - 1, iv - 1])
            else:
                laican = (laican + (0.5 * ((tlai_z[p - 1, (iv - 1) - 1] + tlai_z[p - 1, iv - 1]))))
            if (NLEVCAN == 1):
                nscaler_sun = vcmaxcint_sun[p - 1]
                nscaler_sha = vcmaxcint_sha[p - 1]
            elif (NLEVCAN > 1):
                nscaler_sun = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
                nscaler_sha = math.exp((-(kn[(p) - (bounds.begp)] * laican)))
            lmr25_sun = (lmr25top * nscaler_sun)
            lmr25_sha = (lmr25top * nscaler_sha)
            if c3flag[p - 1]:
                lmr_z_sun[p - 1, iv - 1] = ((lmr25_sun * ft(t_veg[p - 1], lmrha)) * fth(t_veg[p - 1], lmrhd, lmrse, lmrc))
                lmr_z_sha[p - 1, iv - 1] = ((lmr25_sha * ft(t_veg[p - 1], lmrha)) * fth(t_veg[p - 1], lmrhd, lmrse, lmrc))
            else:
                lmr_z_sun[p - 1, iv - 1] = (lmr25_sun * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                lmr_z_sun[p - 1, iv - 1] = (lmr_z_sun[p - 1, iv - 1] / ((1.0 + math.exp((F_1P3 * ((t_veg[p - 1] - ((TFRZ + F_55P)))))))))
                lmr_z_sha[p - 1, iv - 1] = (lmr25_sha * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                lmr_z_sha[p - 1, iv - 1] = (lmr_z_sha[p - 1, iv - 1] / ((1.0 + math.exp((F_1P3 * ((t_veg[p - 1] - ((TFRZ + F_55P)))))))))
            if (par_z_sun[p - 1, iv - 1] <= 0.0):
                vcmax_z[p - 1, sun - 1, iv - 1] = 0.0
                jmax_z[(p) - (bounds.begp), sun - 1, iv - 1] = 0.0
                tpu_z[p - 1, sun - 1, iv - 1] = 0.0
                kp_z[p - 1, sun - 1, iv - 1] = 0.0
                vcmax_z[p - 1, sha - 1, iv - 1] = 0.0
                jmax_z[(p) - (bounds.begp), sha - 1, iv - 1] = 0.0
                tpu_z[p - 1, sha - 1, iv - 1] = 0.0
                kp_z[p - 1, sha - 1, iv - 1] = 0.0
                if _elm_varctl.use_c13:
                    alphapsn_sun[p - 1] = 1.0
                    alphapsn_sha[p - 1] = 1.0
            else:
                vcmax25_sun = (vcmax25top * nscaler_sun)
                jmax25_sun = (jmax25top * nscaler_sun)
                tpu25_sun = (tpu25top * nscaler_sun)
                vcmax25_sha = (vcmax25top * nscaler_sha)
                jmax25_sha = (jmax25top * nscaler_sha)
                tpu25_sha = (tpu25top * nscaler_sha)
                kp25_sun = (kp25top * nscaler_sun)
                kp25_sha = (kp25top * nscaler_sha)
                vcmaxse = (F_668P39 - (F_1P07 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))
                jmaxse = (F_659P70 - (F_0P75 * _f_min(_f_max(((t10[p - 1] - TFRZ)), F_11P), F_35P)))
                tpuse = vcmaxse
                vcmaxc = fth25(vcmaxhd, vcmaxse)
                jmaxc = fth25(jmaxhd, jmaxse)
                tpuc = fth25(tpuhd, tpuse)
                vcmax_z[p - 1, sun - 1, iv - 1] = ((vcmax25_sun * ft(t_veg[p - 1], vcmaxha)) * fth(t_veg[p - 1], vcmaxhd, vcmaxse, vcmaxc))
                jmax_z[(p) - (bounds.begp), sun - 1, iv - 1] = ((jmax25_sun * ft(t_veg[p - 1], jmaxha)) * fth(t_veg[p - 1], jmaxhd, jmaxse, jmaxc))
                tpu_z[p - 1, sun - 1, iv - 1] = ((tpu25_sun * ft(t_veg[p - 1], tpuha)) * fth(t_veg[p - 1], tpuhd, tpuse, tpuc))
                vcmax_z[p - 1, sha - 1, iv - 1] = ((vcmax25_sha * ft(t_veg[p - 1], vcmaxha)) * fth(t_veg[p - 1], vcmaxhd, vcmaxse, vcmaxc))
                jmax_z[(p) - (bounds.begp), sha - 1, iv - 1] = ((jmax25_sha * ft(t_veg[p - 1], jmaxha)) * fth(t_veg[p - 1], jmaxhd, jmaxse, jmaxc))
                tpu_z[p - 1, sha - 1, iv - 1] = ((tpu25_sha * ft(t_veg[p - 1], tpuha)) * fth(t_veg[p - 1], tpuhd, tpuse, tpuc))
                if (not c3flag[p - 1]):
                    vcmax_z[p - 1, sun - 1, iv - 1] = (vcmax25_sun * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                    vcmax_z[p - 1, sun - 1, iv - 1] = (vcmax_z[p - 1, sun - 1, iv - 1] / ((1.0 + math.exp((F_0P2 * ((((TFRZ + F_15P)) - t_veg[p - 1])))))))
                    vcmax_z[p - 1, sun - 1, iv - 1] = (vcmax_z[p - 1, sun - 1, iv - 1] / ((1.0 + math.exp((F_0P3 * ((t_veg[p - 1] - ((TFRZ + F_40P)))))))))
                    vcmax_z[p - 1, sha - 1, iv - 1] = (vcmax25_sha * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                    vcmax_z[p - 1, sha - 1, iv - 1] = (vcmax_z[p - 1, sha - 1, iv - 1] / ((1.0 + math.exp((F_0P2 * ((((TFRZ + F_15P)) - t_veg[p - 1])))))))
                    vcmax_z[p - 1, sha - 1, iv - 1] = (vcmax_z[p - 1, sha - 1, iv - 1] / ((1.0 + math.exp((F_0P3 * ((t_veg[p - 1] - ((TFRZ + F_40P)))))))))
                kp_z[p - 1, sun - 1, iv - 1] = (kp25_sun * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
                kp_z[p - 1, sha - 1, iv - 1] = (kp25_sha * (F_2P ** ((((t_veg[p - 1] - ((TFRZ + F_25P)))) / F_10P))))
    rsmax0 = F_2PE4
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        c = _vege.veg_pp.column[p - 1]
        t = _vege.veg_pp.topounit[p - 1]
        cf = ((forc_pbot[t - 1] / (((_elm_varcon.rgas * F_1PEM3) * tgcm[p - 1]))) * F_1PE06)
        gb = (1.0 / rb[(p) - (bounds.begp)])
        gb_mol[p - 1] = (gb * cf)
        for iv in range(1, nrad[p - 1] + 1):
            if (par_z_sun[p - 1, iv - 1] <= 0.0):
                vegwp[p - 1, 0] = 1.0
                gsminsun = bbb[p - 1]
                gsminsha = bbb[p - 1]
                vegwp[p - 1, :], bsun[(p) - (bounds.begp)], bsha[(p) - (bounds.begp)] = calcstress(p, c, t, vegwp[p - 1, :], gb_mol[p - 1], bbb[p - 1], bbb[p - 1], qsatl[(p) - (bounds.begp)], qaf[(p) - (bounds.begp)], atm2lnd_inst, canopystate_inst, soilstate_inst)
                ac[p - 1, sun - 1, iv - 1] = 0.0
                aj[p - 1, sun - 1, iv - 1] = 0.0
                ap[p - 1, sun - 1, iv - 1] = 0.0
                ag[p - 1, sun - 1, iv - 1] = 0.0
                an_sun[p - 1, iv - 1] = (ag[p - 1, sun - 1, iv - 1] - (bsun[(p) - (bounds.begp)] * lmr_z_sun[p - 1, iv - 1]))
                psn_z_sun[p - 1, iv - 1] = 0.0
                psn_wc_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                rs_z_sun[p - 1, iv - 1] = _f_min(rsmax0, ((1.0 / (_f_max((bsun[(p) - (bounds.begp)] * bbb[p - 1]), 1.0))) * cf))
                ci_z_sun[p - 1, iv - 1] = 0.0
                rh_leaf_sun[(p) - (bounds.begp)] = 0.0
                ac[p - 1, sha - 1, iv - 1] = 0.0
                aj[p - 1, sha - 1, iv - 1] = 0.0
                ap[p - 1, sha - 1, iv - 1] = 0.0
                ag[p - 1, sha - 1, iv - 1] = 0.0
                an_sha[p - 1, iv - 1] = (ag[p - 1, sha - 1, iv - 1] - (bsha[(p) - (bounds.begp)] * lmr_z_sha[p - 1, iv - 1]))
                psn_z_sha[p - 1, iv - 1] = 0.0
                psn_wc_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                rs_z_sha[p - 1, iv - 1] = _f_min(rsmax0, ((1.0 / (_f_max((bsha[(p) - (bounds.begp)] * bbb[p - 1]), 1.0))) * cf))
                ci_z_sha[p - 1, iv - 1] = 0.0
                rh_leaf_sha[(p) - (bounds.begp)] = 0.0
            else:
                ceair = _f_min(eair[(p) - (bounds.begp)], esat_tv[(p) - (bounds.begp)])
                rh_can = (ceair / esat_tv[(p) - (bounds.begp)])
                qabs = (((0.5 * ((1.0 - fnps))) * par_z_sun[p - 1, iv - 1]) * F_4P6)
                aquad = theta_psii
                bquad = (-((qabs + jmax_z[(p) - (bounds.begp), sun - 1, iv - 1])))
                cquad = (qabs * jmax_z[(p) - (bounds.begp), sun - 1, iv - 1])
                r1, r2 = _qua.quadratic(aquad, bquad, cquad)
                je_sun = _f_min(r1, r2)
                qabs = (((0.5 * ((1.0 - fnps))) * par_z_sha[p - 1, iv - 1]) * F_4P6)
                aquad = theta_psii
                bquad = (-((qabs + jmax_z[(p) - (bounds.begp), sha - 1, iv - 1])))
                cquad = (qabs * jmax_z[(p) - (bounds.begp), sha - 1, iv - 1])
                r1, r2 = _qua.quadratic(aquad, bquad, cquad)
                je_sha = _f_min(r1, r2)
                if c3flag[p - 1]:
                    ci_z_sun[p - 1, iv - 1] = (F_0P7 * cair[(p) - (bounds.begp)])
                    ci_z_sha[p - 1, iv - 1] = (F_0P7 * cair[(p) - (bounds.begp)])
                else:
                    ci_z_sun[p - 1, iv - 1] = (F_0P4 * cair[(p) - (bounds.begp)])
                    ci_z_sha[p - 1, iv - 1] = (F_0P4 * cair[(p) - (bounds.begp)])
                ci_z_sun[p - 1, iv - 1], ci_z_sha[p - 1, iv - 1], bsun[(p) - (bounds.begp)], bsha[(p) - (bounds.begp)], gs_mol_sun[p - 1, iv - 1], gs_mol_sha[p - 1, iv - 1], iter1, iter2, photosyns_inst, canopystate_inst, soilstate_inst = hybrid_phs(ci_z_sun[p - 1, iv - 1], ci_z_sha[p - 1, iv - 1], p, iv, c, t, gb_mol[p - 1], je_sun, je_sha, cair[(p) - (bounds.begp)], oair[(p) - (bounds.begp)], lmr_z_sun[p - 1, iv - 1], lmr_z_sha[p - 1, iv - 1], par_z_sun[p - 1, iv - 1], par_z_sha[p - 1, iv - 1], rh_can, qsatl[(p) - (bounds.begp)], qaf[(p) - (bounds.begp)], atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
                gsminsun = bbb[p - 1]
                gsminsha = bbb[p - 1]
                gs_slope_sun = mbb[p - 1]
                gs_slope_sha = mbb[p - 1]
                if (an_sun[p - 1, iv - 1] < 0.0):
                    gs_mol_sun[p - 1, iv - 1] = _f_max((bsun[(p) - (bounds.begp)] * gsminsun), 1.0)
                if (an_sha[p - 1, iv - 1] < 0.0):
                    gs_mol_sha[p - 1, iv - 1] = _f_max((bsha[(p) - (bounds.begp)] * gsminsha), 1.0)
                cs_sun = (cair[(p) - (bounds.begp)] - (((F_1P4 / gb_mol[p - 1]) * an_sun[p - 1, iv - 1]) * forc_pbot[t - 1]))
                cs_sun = _f_max(cs_sun, F_1PEM06)
                ci_z_sun[p - 1, iv - 1] = (cair[(p) - (bounds.begp)] - (((an_sun[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol_sun[p - 1, iv - 1]) + (F_1P6 * gb_mol[p - 1])))) / ((gb_mol[p - 1] * gs_mol_sun[p - 1, iv - 1]))))
                cs_sha = (cair[(p) - (bounds.begp)] - (((F_1P4 / gb_mol[p - 1]) * an_sha[p - 1, iv - 1]) * forc_pbot[t - 1]))
                cs_sha = _f_max(cs_sha, F_1PEM06)
                ci_z_sha[p - 1, iv - 1] = (cair[(p) - (bounds.begp)] - (((an_sha[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol_sha[p - 1, iv - 1]) + (F_1P6 * gb_mol[p - 1])))) / ((gb_mol[p - 1] * gs_mol_sha[p - 1, iv - 1]))))
                gs = (gs_mol_sun[p - 1, iv - 1] / cf)
                rs_z_sun[p - 1, iv - 1] = _f_min((1.0 / gs), rsmax0)
                gs = (gs_mol_sha[p - 1, iv - 1] / cf)
                rs_z_sha[p - 1, iv - 1] = _f_min((1.0 / gs), rsmax0)
                psn_z_sun[p - 1, iv - 1] = ag[p - 1, sun - 1, iv - 1]
                psn_wc_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z_sun[(p) - (bounds.begp), iv - 1] = 0.0
                if ((ac[p - 1, sun - 1, iv - 1] <= aj[p - 1, sun - 1, iv - 1]) and (ac[p - 1, sun - 1, iv - 1] <= ap[p - 1, sun - 1, iv - 1])):
                    psn_wc_z_sun[(p) - (bounds.begp), iv - 1] = psn_z_sun[p - 1, iv - 1]
                elif ((aj[p - 1, sun - 1, iv - 1] < ac[p - 1, sun - 1, iv - 1]) and (aj[p - 1, sun - 1, iv - 1] <= ap[p - 1, sun - 1, iv - 1])):
                    psn_wj_z_sun[(p) - (bounds.begp), iv - 1] = psn_z_sun[p - 1, iv - 1]
                elif ((ap[p - 1, sun - 1, iv - 1] < ac[p - 1, sun - 1, iv - 1]) and (ap[p - 1, sun - 1, iv - 1] < aj[p - 1, sun - 1, iv - 1])):
                    psn_wp_z_sun[(p) - (bounds.begp), iv - 1] = psn_z_sun[p - 1, iv - 1]
                psn_z_sha[p - 1, iv - 1] = ag[p - 1, sha - 1, iv - 1]
                psn_wc_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wj_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                psn_wp_z_sha[(p) - (bounds.begp), iv - 1] = 0.0
                if ((ac[p - 1, sha - 1, iv - 1] <= aj[p - 1, sha - 1, iv - 1]) and (ac[p - 1, sha - 1, iv - 1] <= ap[p - 1, sha - 1, iv - 1])):
                    psn_wc_z_sha[(p) - (bounds.begp), iv - 1] = psn_z_sha[p - 1, iv - 1]
                elif ((aj[p - 1, sha - 1, iv - 1] < ac[p - 1, sha - 1, iv - 1]) and (aj[p - 1, sha - 1, iv - 1] <= ap[p - 1, sha - 1, iv - 1])):
                    psn_wj_z_sha[(p) - (bounds.begp), iv - 1] = psn_z_sha[p - 1, iv - 1]
                elif ((ap[p - 1, sha - 1, iv - 1] < ac[p - 1, sha - 1, iv - 1]) and (ap[p - 1, sha - 1, iv - 1] < aj[p - 1, sha - 1, iv - 1])):
                    psn_wp_z_sha[(p) - (bounds.begp), iv - 1] = psn_z_sha[p - 1, iv - 1]
                if ((gs_mol_sun[p - 1, iv - 1] < 0.0) or (gs_mol_sha[p - 1, iv - 1] < 0.0)):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                    raise RuntimeError('endrun')  # endrun (infra stub)
                hs = ((((gb_mol[p - 1] * ceair) + (gs_mol_sun[p - 1, iv - 1] * esat_tv[(p) - (bounds.begp)]))) / ((((gb_mol[p - 1] + gs_mol_sun[p - 1, iv - 1])) * esat_tv[(p) - (bounds.begp)])))
                rh_leaf_sun[(p) - (bounds.begp)] = hs
                gs_mol_err = (((((mbb[p - 1] * _f_max(an_sun[p - 1, iv - 1], 0.0)) * hs) / cs_sun) * forc_pbot[t - 1]) + _f_max((bsun[(p) - (bounds.begp)] * bbb[p - 1]), 1.0))
                if (abs((gs_mol_sun[p - 1, iv - 1] - gs_mol_err)) > F_1PEM01):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
                hs = ((((gb_mol[p - 1] * ceair) + (gs_mol_sha[p - 1, iv - 1] * esat_tv[(p) - (bounds.begp)]))) / ((((gb_mol[p - 1] + gs_mol_sha[p - 1, iv - 1])) * esat_tv[(p) - (bounds.begp)])))
                rh_leaf_sha[(p) - (bounds.begp)] = hs
                gs_mol_err = (((((mbb[p - 1] * _f_max(an_sha[p - 1, iv - 1], 0.0)) * hs) / cs_sha) * forc_pbot[t - 1]) + _f_max((bsha[(p) - (bounds.begp)] * bbb[p - 1]), 1.0))
                if (abs((gs_mol_sha[p - 1, iv - 1] - gs_mol_err)) > F_1PEM01):
                    pass  # write(iulog,...) log — no dataflow
                    pass  # write(iulog,...) log — no dataflow
    grav2[0:_elm_varpar.nlevsoi] = (z[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1] * F_1000P)
    for f in range(1, fn + 1):
        p = filterp[f - 1]
        psncan_sun = 0.0
        psncan_wc_sun = 0.0
        psncan_wj_sun = 0.0
        psncan_wp_sun = 0.0
        lmrcan_sun = 0.0
        gscan_sun = 0.0
        laican_sun = 0.0
        for iv in range(1, nrad[p - 1] + 1):
            psncan_sun = (psncan_sun + (psn_z_sun[p - 1, iv - 1] * lai_z_sun[p - 1, iv - 1]))
            psncan_wc_sun = (psncan_wc_sun + (psn_wc_z_sun[(p) - (bounds.begp), iv - 1] * lai_z_sun[p - 1, iv - 1]))
            psncan_wj_sun = (psncan_wj_sun + (psn_wj_z_sun[(p) - (bounds.begp), iv - 1] * lai_z_sun[p - 1, iv - 1]))
            psncan_wp_sun = (psncan_wp_sun + (psn_wp_z_sun[(p) - (bounds.begp), iv - 1] * lai_z_sun[p - 1, iv - 1]))
            lmrcan_sun = (lmrcan_sun + (lmr_z_sun[p - 1, iv - 1] * lai_z_sun[p - 1, iv - 1]))
            gscan_sun = (gscan_sun + (lai_z_sun[p - 1, iv - 1] / ((rb[(p) - (bounds.begp)] + rs_z_sun[p - 1, iv - 1]))))
            laican_sun = (laican_sun + lai_z_sun[p - 1, iv - 1])
        if (laican_sun > 0.0):
            psn_sun[p - 1] = (psncan_sun / laican_sun)
            psn_wc_sun[p - 1] = (psncan_wc_sun / laican_sun)
            psn_wj_sun[p - 1] = (psncan_wj_sun / laican_sun)
            psn_wp_sun[p - 1] = (psncan_wp_sun / laican_sun)
            lmr_sun[p - 1] = (lmrcan_sun / laican_sun)
            rs_sun[p - 1] = ((laican_sun / gscan_sun) - rb[(p) - (bounds.begp)])
        else:
            psn_sun[p - 1] = 0.0
            psn_wc_sun[p - 1] = 0.0
            psn_wj_sun[p - 1] = 0.0
            psn_wp_sun[p - 1] = 0.0
            lmr_sun[p - 1] = 0.0
            rs_sun[p - 1] = 0.0
        psncan_sha = 0.0
        psncan_wc_sha = 0.0
        psncan_wj_sha = 0.0
        psncan_wp_sha = 0.0
        lmrcan_sha = 0.0
        gscan_sha = 0.0
        laican_sha = 0.0
        for iv in range(1, nrad[p - 1] + 1):
            psncan_sha = (psncan_sha + (psn_z_sha[p - 1, iv - 1] * lai_z_sha[p - 1, iv - 1]))
            psncan_wc_sha = (psncan_wc_sha + (psn_wc_z_sha[(p) - (bounds.begp), iv - 1] * lai_z_sha[p - 1, iv - 1]))
            psncan_wj_sha = (psncan_wj_sha + (psn_wj_z_sha[(p) - (bounds.begp), iv - 1] * lai_z_sha[p - 1, iv - 1]))
            psncan_wp_sha = (psncan_wp_sha + (psn_wp_z_sha[(p) - (bounds.begp), iv - 1] * lai_z_sha[p - 1, iv - 1]))
            lmrcan_sha = (lmrcan_sha + (lmr_z_sha[p - 1, iv - 1] * lai_z_sha[p - 1, iv - 1]))
            gscan_sha = (gscan_sha + (lai_z_sha[p - 1, iv - 1] / ((rb[(p) - (bounds.begp)] + rs_z_sha[p - 1, iv - 1]))))
            laican_sha = (laican_sha + lai_z_sha[p - 1, iv - 1])
        if (laican_sha > 0.0):
            psn_sha[p - 1] = (psncan_sha / laican_sha)
            psn_wc_sha[p - 1] = (psncan_wc_sha / laican_sha)
            psn_wj_sha[p - 1] = (psncan_wj_sha / laican_sha)
            psn_wp_sha[p - 1] = (psncan_wp_sha / laican_sha)
            lmr_sha[p - 1] = (lmrcan_sha / laican_sha)
            rs_sha[p - 1] = ((laican_sha / gscan_sha) - rb[(p) - (bounds.begp)])
        else:
            psn_sha[p - 1] = 0.0
            psn_wc_sha[p - 1] = 0.0
            psn_wj_sha[p - 1] = 0.0
            psn_wp_sha[p - 1] = 0.0
            lmr_sha[p - 1] = 0.0
            rs_sha[p - 1] = 0.0
        if ((laican_sha + laican_sun) > 0.0):
            btran[(p) - (bounds.begp)] = ((bsun[(p) - (bounds.begp)] * ((laican_sun / ((laican_sun + laican_sha))))) + (bsha[(p) - (bounds.begp)] * ((laican_sha / ((laican_sun + laican_sha))))))
        else:
            btran[(p) - (bounds.begp)] = bsun[(p) - (bounds.begp)]
    return bsun, bsha, btran, soilstate_inst, canopystate_inst, photosyns_inst

def hybrid_phs(x0sun, x0sha, p, iv, c, t, gb_mol, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst):
    """L2669-L2900 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    bsun = 0.0
    bsha = 0.0
    gs_mol_sun = 0.0
    gs_mol_sha = 0.0
    iter1 = 0
    iter2 = 0
    toldb = np.float64('1.E-2')
    eps = np.float64('1.E-2')
    eps1 = np.float64('1.E-4')
    itmax = 3
    x = np.zeros((NVEGWCS,), dtype=np.float64)
    gs0sun = 0.0
    gs0sha = 0.0
    havegs = False
    soilflux = 0.0
    x1sun = 0.0
    f0sun = 0.0
    f1sun = 0.0
    xsun = 0.0
    dxsun = 0.0
    x1sha = 0.0
    f0sha = 0.0
    f1sha = 0.0
    xsha = 0.0
    dxsha = 0.0
    b0sun = 0.0
    b0sha = 0.0
    dbsun = 0.0
    dbsha = 0.0
    bflag = False
    tolsun = 0.0
    tolsha = 0.0
    minf = 0.0
    minxsun = 0.0
    minxsha = 0.0
    # B001 <- L2750-L2898
    qflx_tran_veg = _veget.veg_wf.qflx_tran_veg
    vegwp = canopystate_inst.vegwp_patch
    x1sun = x0sun
    x1sha = x0sha
    bflag = False
    b0sun = (-1.0)
    b0sha = (-1.0)
    bsun = 1.0
    bsha = 1.0
    iter1 = 0
    while True:
        x[...] = vegwp[p - 1, :]
        iter1 = (iter1 + 1)
        iter2 = 0
        x0sun = _f_max(F_0P1, x1sun)
        x1sun = (F_0P99 * x1sun)
        x0sha = _f_max(F_0P1, x1sha)
        x1sha = (F_0P99 * x1sha)
        tolsun = (abs(x1sun) * eps)
        tolsha = (abs(x1sha) * eps)
        _out = ci_func_phs(x, x0sun, x0sha, p, iv, c, t, bsun, bsha, bflag, gb_mol, gs0sun, gs0sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        f0sun = _out[1]
        f0sha = _out[2]
        bsun = _out[3]
        bsha = _out[4]
        gs_mol_sun = _out[5]
        gs_mol_sha = _out[6]
        photosyns_inst = _out[7]
        dbsun = (b0sun - bsun)
        dbsha = (b0sha - bsha)
        b0sun = bsun
        b0sha = bsha
        bflag = False
        _out = ci_func_phs(x, x1sun, x1sha, p, iv, c, t, bsun, bsha, bflag, gb_mol, gs0sun, gs0sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        f1sun = _out[1]
        f1sha = _out[2]
        bsun = _out[3]
        bsha = _out[4]
        gs_mol_sun = _out[5]
        gs_mol_sha = _out[6]
        photosyns_inst = _out[7]
        while True:
            if (((abs(f0sun) < eps1)) and ((abs(f0sha) < eps1))):
                x1sun = x0sun
                x1sha = x0sha
                break
            if (((abs(f1sun) < eps1)) and ((abs(f1sha) < eps1))):
                break
            iter2 = (iter2 + 1)
            if (((f1sun - f0sun)) == 0.0):
                dxsun = ((0.5 * ((x1sun + x0sun))) - x1sun)
            else:
                dxsun = (-((f1sun * ((x1sun - x0sun))) / ((f1sun - f0sun))))
            if (((f1sha - f0sha)) == 0.0):
                dxsha = ((0.5 * ((x1sha + x0sha))) - x1sha)
            else:
                dxsha = (-((f1sha * ((x1sha - x0sha))) / ((f1sha - f0sha))))
            x0sun = x1sun
            x1sun = (x1sun + dxsun)
            x0sha = x1sha
            x1sha = (x1sha + dxsha)
            _out = ci_func_phs(x, x1sun, x1sha, p, iv, c, t, bsun, bsha, bflag, gb_mol, gs0sun, gs0sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
            _f_copy_out(x, _out[0])
            f1sun = _out[1]
            f1sha = _out[2]
            bsun = _out[3]
            bsha = _out[4]
            gs_mol_sun = _out[5]
            gs_mol_sha = _out[6]
            photosyns_inst = _out[7]
            if (((abs(dxsun) < tolsun)) and ((abs(dxsha) < tolsha))):
                x0sun = x1sun
                x0sha = x1sha
                break
            if (iter2 == 1):
                minf = abs((f1sun + f1sha))
                minxsun = x1sun
                minxsha = x1sha
            else:
                if (abs((f1sun + f1sha)) < minf):
                    minf = abs((f1sun + f1sha))
                    minxsun = x1sun
                    minxsha = x1sha
            if (((abs(f1sun) < eps1)) and ((abs(f1sha) < eps1))):
                break
            if ((((f1sun * f0sun) < 0.0)) and (((f1sha * f0sha) < 0.0))):
                xsun, xsha, gs_mol_sun, gs_mol_sha, bsun, bsha, photosyns_inst, canopystate_inst, soilstate_inst = brent_phs(x0sun, x1sun, f0sun, f1sun, x0sha, x1sha, f0sha, f1sha, tolsun, p, iv, c, t, gb_mol, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, gs_mol_sun, gs_mol_sha, bsun, bsha, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
                x0sun = xsun
                x0sha = xsha
                break
            if (iter2 > itmax):
                x1sun = minxsun
                x1sha = minxsha
                _out = ci_func_phs(x, x1sun, x1sha, p, iv, c, t, bsun, bsha, bflag, gb_mol, gs0sun, gs0sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
                _f_copy_out(x, _out[0])
                f1sun = _out[1]
                f1sha = _out[2]
                bsun = _out[3]
                bsha = _out[4]
                gs_mol_sun = _out[5]
                gs_mol_sha = _out[6]
                photosyns_inst = _out[7]
                break
        if (bsun > F_0P01):
            gs0sun = (gs_mol_sun / bsun)
        if (bsha > F_0P01):
            gs0sha = (gs_mol_sha / bsha)
        bflag = True
        if (((abs(dbsun) < toldb)) and ((abs(dbsha) < toldb))):
            break
        if (iter1 > itmax):
            break
    x0sun = x1sun
    x0sha = x1sha
    _out = getvegwp(p, c, t, x, gb_mol, gs_mol_sun, gs_mol_sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst)
    _f_copy_out(x, _out[0])
    gs_mol_sun = _out[1]
    gs_mol_sha = _out[2]
    soilflux = _out[3]
    vegwp[p - 1, :] = x
    if (soilflux < 0.0):
        soilflux = 0.0
    qflx_tran_veg[p - 1] = soilflux
    return x0sun, x0sha, bsun, bsha, gs_mol_sun, gs_mol_sha, iter1, iter2, photosyns_inst, canopystate_inst, soilstate_inst

def brent_phs(x1sun, x2sun, f1sun, f2sun, x1sha, x2sha, f1sha, f2sha, tol, ip, iv, ic, it, gb_mol, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, gs_mol_sun, gs_mol_sha, bsun, bsha, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst):
    """L2904-L3049 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    xsun = 0.0
    xsha = 0.0
    nphs = 2
    itmax = 20
    eps = np.float64('1.E-4')
    bflag = False
    phase = 0
    iter = 0
    a = np.zeros((nphs,), dtype=np.float64)
    b = np.zeros((nphs,), dtype=np.float64)
    c = np.zeros((nphs,), dtype=np.float64)
    d = np.zeros((nphs,), dtype=np.float64)
    e = np.zeros((nphs,), dtype=np.float64)
    fa = np.zeros((nphs,), dtype=np.float64)
    fb = np.zeros((nphs,), dtype=np.float64)
    fc = np.zeros((nphs,), dtype=np.float64)
    p = np.zeros((nphs,), dtype=np.float64)
    q = np.zeros((nphs,), dtype=np.float64)
    r = np.zeros((nphs,), dtype=np.float64)
    s = np.zeros((nphs,), dtype=np.float64)
    tol1 = np.zeros((nphs,), dtype=np.float64)
    xm = np.zeros((nphs,), dtype=np.float64)
    x = np.zeros((NVEGWCS,), dtype=np.float64)
    # B001 <- L2957-L2957
    a[:] = np.array([x1sun, x1sha])
    # B002 <- L2958-L2958
    b[:] = np.array([x2sun, x2sha])
    # B003 <- L2959-L2959
    fa[:] = np.array([f1sun, f1sha])
    # B004 <- L2960-L2960
    fb[:] = np.array([f2sun, f2sha])
    # B005 <- L2962-L2967
    for phase in range(1, nphs + 1):
        if ((((fa[phase - 1] > 0.0) and (fb[phase - 1] > 0.0))) or (((fa[phase - 1] < 0.0) and (fb[phase - 1] < 0.0)))):
            pass  # write(iulog,...) log — no dataflow
            raise RuntimeError('endrun')  # endrun (infra stub)
    # B006 <- L2969-L2969
    c[...] = b
    # B007 <- L2970-L2970
    fc[...] = fb
    # B008 <- L2971-L2971
    iter = 0
    # B009 <- L2972-L3042
    while True:
        if (iter == itmax):
            break
        iter = (iter + 1)
        for phase in range(1, nphs + 1):
            if ((((fb[phase - 1] > 0.0) and (fc[phase - 1] > 0.0))) or (((fb[phase - 1] < 0.0) and (fc[phase - 1] < 0.0)))):
                c[phase - 1] = a[phase - 1]
                fc[phase - 1] = fa[phase - 1]
                d[phase - 1] = (b[phase - 1] - a[phase - 1])
                e[phase - 1] = d[phase - 1]
            if (abs(fc[phase - 1]) < abs(fb[phase - 1])):
                a[phase - 1] = b[phase - 1]
                b[phase - 1] = c[phase - 1]
                c[phase - 1] = a[phase - 1]
                fa[phase - 1] = fb[phase - 1]
                fb[phase - 1] = fc[phase - 1]
                fc[phase - 1] = fa[phase - 1]
        tol1[...] = (((F_2P * eps) * np.abs(b)) + (0.5 * tol))
        xm[...] = (0.5 * ((c - b)))
        if ((abs(xm[SUN - 1]) <= tol1[SUN - 1]) or (fb[SUN - 1] == 0.0)):
            if ((abs(xm[SHA - 1]) <= tol1[SHA - 1]) or (fb[SHA - 1] == 0.0)):
                xsun = b[SUN - 1]
                xsha = b[SHA - 1]
                return xsun, xsha, gs_mol_sun, gs_mol_sha, bsun, bsha, photosyns_inst, canopystate_inst, soilstate_inst
        for phase in range(1, nphs + 1):
            if ((abs(e[phase - 1]) >= tol1[phase - 1]) and (abs(fa[phase - 1]) > abs(fb[phase - 1]))):
                s[phase - 1] = (fb[phase - 1] / fa[phase - 1])
                if (a[phase - 1] == c[phase - 1]):
                    p[phase - 1] = ((F_2P * xm[phase - 1]) * s[phase - 1])
                    q[phase - 1] = (1.0 - s[phase - 1])
                else:
                    q[phase - 1] = (fa[phase - 1] / fc[phase - 1])
                    r[phase - 1] = (fb[phase - 1] / fc[phase - 1])
                    p[phase - 1] = (s[phase - 1] * (((((F_2P * xm[phase - 1]) * q[phase - 1]) * ((q[phase - 1] - r[phase - 1]))) - (((b[phase - 1] - a[phase - 1])) * ((r[phase - 1] - 1.0))))))
                    q[phase - 1] = ((((q[phase - 1] - 1.0)) * ((r[phase - 1] - 1.0))) * ((s[phase - 1] - 1.0)))
                if (p[phase - 1] > 0.0):
                    q[phase - 1] = (-q[phase - 1])
                p[phase - 1] = abs(p[phase - 1])
                if ((F_2P * p[phase - 1]) < _f_min((((F_3P * xm[phase - 1]) * q[phase - 1]) - abs((tol1[phase - 1] * q[phase - 1]))), abs((e[phase - 1] * q[phase - 1])))):
                    e[phase - 1] = d[phase - 1]
                    d[phase - 1] = (p[phase - 1] / q[phase - 1])
                else:
                    d[phase - 1] = xm[phase - 1]
                    e[phase - 1] = d[phase - 1]
            else:
                d[phase - 1] = xm[phase - 1]
                e[phase - 1] = d[phase - 1]
            a[phase - 1] = b[phase - 1]
            fa[phase - 1] = fb[phase - 1]
            if (abs(d[phase - 1]) > tol1[phase - 1]):
                b[phase - 1] = (b[phase - 1] + d[phase - 1])
            else:
                b[phase - 1] = (b[phase - 1] + _f_sign(tol1[phase - 1], xm[phase - 1]))
        _out = ci_func_phs(x, b[SUN - 1], b[SHA - 1], ip, iv, ic, it, bsun, bsha, bflag, gb_mol, gs_mol_sun, gs_mol_sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        fb[SUN - 1] = _out[1]
        fb[SHA - 1] = _out[2]
        bsun = _out[3]
        bsha = _out[4]
        gs_mol_sun = _out[5]
        gs_mol_sha = _out[6]
        photosyns_inst = _out[7]
        if (((fb[SUN - 1] == 0.0)) and ((fb[SHA - 1] == 0.0))):
            break
    # B010 <- L3043-L3043
    if (iter == itmax):
        pass  # write(iulog,...) log — no dataflow
    # B011 <- L3044-L3044
    xsun = b[SUN - 1]
    # B012 <- L3045-L3045
    xsha = b[SHA - 1]
    # B013 <- L3047-L3047
    return xsun, xsha, gs_mol_sun, gs_mol_sha, bsun, bsha, photosyns_inst, canopystate_inst, soilstate_inst

def ci_func_phs(x, cisun, cisha, p, iv, c, t, bsun, bsha, bflag, gb_mol, gs0sun, gs0sha, gs_mol_sun, gs_mol_sha, jesun, jesha, cair, oair, lmr_z_sun, lmr_z_sha, par_z_sun, par_z_sha, rh_can, qsatl, qaf, atm2lnd_inst, photosyns_inst, canopystate_inst, soilstate_inst):
    """L3053-L3252 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    fvalsun = 0.0
    fvalsha = 0.0
    ai = 0.0
    cs_sun = 0.0
    cs_sha = 0.0
    aquad = 0.0
    bquad = 0.0
    cquad = 0.0
    r1 = 0.0
    r2 = 0.0
    fnps = 0.0
    theta_psii = 0.0
    theta_ip = 0.0
    term = 0.0
    # B001 <- L3106-L3251
    forc_pbot = _top.top_as.pbot
    c3flag = photosyns_inst.c3flag_patch
    ac = photosyns_inst.ac_phs_patch
    aj = photosyns_inst.aj_phs_patch
    ap = photosyns_inst.ap_phs_patch
    ag = photosyns_inst.ag_phs_patch
    vcmax_z = photosyns_inst.vcmax_z_phs_patch
    cp = photosyns_inst.cp_patch
    kc = photosyns_inst.kc_patch
    ko = photosyns_inst.ko_patch
    qe = photosyns_inst.qe_patch
    tpu_z = photosyns_inst.tpu_z_phs_patch
    kp_z = photosyns_inst.kp_z_phs_patch
    theta_cj = photosyns_inst.theta_cj_patch
    bbb = photosyns_inst.bbb_patch
    mbb = photosyns_inst.mbb_patch
    an_sun = photosyns_inst.an_sun_patch
    an_sha = photosyns_inst.an_sha_patch
    fnps = F_0P15
    theta_psii = F_0P7
    theta_ip = F_0P95
    if bflag:
        _out = calcstress(p, c, t, x, gb_mol, gs0sun, gs0sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        bsun = _out[1]
        bsha = _out[2]
    if c3flag[p - 1]:
        ac[p - 1, SUN - 1, iv - 1] = (((bsun * vcmax_z[p - 1, SUN - 1, iv - 1]) * _f_max((cisun - cp[p - 1]), 0.0)) / ((cisun + (kc[p - 1] * ((1.0 + (oair / ko[p - 1])))))))
        ac[p - 1, SHA - 1, iv - 1] = (((bsha * vcmax_z[p - 1, SHA - 1, iv - 1]) * _f_max((cisha - cp[p - 1]), 0.0)) / ((cisha + (kc[p - 1] * ((1.0 + (oair / ko[p - 1])))))))
        aj[p - 1, SUN - 1, iv - 1] = ((jesun * _f_max((cisun - cp[p - 1]), 0.0)) / (((F_4P * cisun) + (F_8P * cp[p - 1]))))
        aj[p - 1, SHA - 1, iv - 1] = ((jesha * _f_max((cisha - cp[p - 1]), 0.0)) / (((F_4P * cisha) + (F_8P * cp[p - 1]))))
        ap[p - 1, SUN - 1, iv - 1] = (F_3P * tpu_z[p - 1, SUN - 1, iv - 1])
        ap[p - 1, SHA - 1, iv - 1] = (F_3P * tpu_z[p - 1, SHA - 1, iv - 1])
    else:
        ac[p - 1, SUN - 1, iv - 1] = (bsun * vcmax_z[p - 1, SUN - 1, iv - 1])
        ac[p - 1, SHA - 1, iv - 1] = (bsha * vcmax_z[p - 1, SHA - 1, iv - 1])
        aj[p - 1, SUN - 1, iv - 1] = ((qe[p - 1] * par_z_sun) * F_4P6)
        aj[p - 1, SHA - 1, iv - 1] = ((qe[p - 1] * par_z_sha) * F_4P6)
        ap[p - 1, SUN - 1, iv - 1] = ((kp_z[p - 1, SUN - 1, iv - 1] * _f_max(cisun, 0.0)) / forc_pbot[t - 1])
        ap[p - 1, SHA - 1, iv - 1] = ((kp_z[p - 1, SHA - 1, iv - 1] * _f_max(cisha, 0.0)) / forc_pbot[t - 1])
    aquad = theta_cj[p - 1]
    bquad = (-((ac[p - 1, SUN - 1, iv - 1] + aj[p - 1, SUN - 1, iv - 1])))
    cquad = (ac[p - 1, SUN - 1, iv - 1] * aj[p - 1, SUN - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ai = _f_min(r1, r2)
    aquad = theta_ip
    bquad = (-((ai + ap[p - 1, SUN - 1, iv - 1])))
    cquad = (ai * ap[p - 1, SUN - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ag[p - 1, SUN - 1, iv - 1] = _f_max(0.0, _f_min(r1, r2))
    aquad = theta_cj[p - 1]
    bquad = (-((ac[p - 1, SHA - 1, iv - 1] + aj[p - 1, SHA - 1, iv - 1])))
    cquad = (ac[p - 1, SHA - 1, iv - 1] * aj[p - 1, SHA - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ai = _f_min(r1, r2)
    aquad = theta_ip
    bquad = (-((ai + ap[p - 1, SHA - 1, iv - 1])))
    cquad = (ai * ap[p - 1, SHA - 1, iv - 1])
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    ag[p - 1, SHA - 1, iv - 1] = _f_max(0.0, _f_min(r1, r2))
    an_sun[p - 1, iv - 1] = (ag[p - 1, SUN - 1, iv - 1] - (bsun * lmr_z_sun))
    an_sha[p - 1, iv - 1] = (ag[p - 1, SHA - 1, iv - 1] - (bsha * lmr_z_sha))
    if (an_sun[p - 1, iv - 1] < 0.0):
        gs_mol_sun = bbb[p - 1]
        gs_mol_sun = _f_max((bsun * gs_mol_sun), 1.0)
        fvalsun = 0.0
    if (an_sha[p - 1, iv - 1] < 0.0):
        gs_mol_sha = bbb[p - 1]
        gs_mol_sha = _f_max((bsha * gs_mol_sha), 1.0)
        fvalsha = 0.0
    if (((an_sun[p - 1, iv - 1] < 0.0)) and ((an_sha[p - 1, iv - 1] < 0.0))):
        return x, fvalsun, fvalsha, bsun, bsha, gs_mol_sun, gs_mol_sha, photosyns_inst
    cs_sun = (cair - (((F_1P4 / gb_mol) * an_sun[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cs_sun = _f_max(cs_sun, F_10PEM06)
    aquad = cs_sun
    bquad = ((cs_sun * ((gb_mol - _f_max((bsun * bbb[p - 1]), 1.0)))) - ((mbb[p - 1] * an_sun[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cquad = (-(gb_mol * (((cs_sun * _f_max((bsun * bbb[p - 1]), 1.0)) + (((mbb[p - 1] * an_sun[p - 1, iv - 1]) * forc_pbot[t - 1]) * rh_can)))))
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    gs_mol_sun = _f_max(r1, r2)
    cs_sha = (cair - (((F_1P4 / gb_mol) * an_sha[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cs_sha = _f_max(cs_sha, F_10PEM06)
    aquad = cs_sha
    bquad = ((cs_sha * ((gb_mol - _f_max((bsha * bbb[p - 1]), 1.0)))) - ((mbb[p - 1] * an_sha[p - 1, iv - 1]) * forc_pbot[t - 1]))
    cquad = (-(gb_mol * (((cs_sha * _f_max((bsha * bbb[p - 1]), 1.0)) + (((mbb[p - 1] * an_sha[p - 1, iv - 1]) * forc_pbot[t - 1]) * rh_can)))))
    r1, r2 = _qua.quadratic(aquad, bquad, cquad)
    gs_mol_sha = _f_max(r1, r2)
    if (an_sun[p - 1, iv - 1] >= 0.0):
        if (gs_mol_sun > 0.0):
            fvalsun = ((cisun - cair) + (((an_sun[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol_sun) + (F_1P6 * gb_mol)))) / ((gb_mol * gs_mol_sun))))
        else:
            fvalsun = (cisun - cair)
    if (an_sha[p - 1, iv - 1] >= 0.0):
        if (gs_mol_sha > 0.0):
            fvalsha = ((cisha - cair) + (((an_sha[p - 1, iv - 1] * forc_pbot[t - 1]) * (((F_1P4 * gs_mol_sha) + (F_1P6 * gb_mol)))) / ((gb_mol * gs_mol_sha))))
        else:
            fvalsha = (cisha - cair)
    return x, fvalsun, fvalsha, bsun, bsha, gs_mol_sun, gs_mol_sha, photosyns_inst

def calcstress(p, c, t, x, gb_mol, gs_mol_sun, gs_mol_sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst):
    """L3256-L3445 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    bsun = 0.0
    bsha = 0.0
    itmax = 50
    tolf = np.float64('1.E-6')
    toldx = np.float64('1.E-9')
    tol_lai = np.float64('.001')
    wtl = 0.0
    a = np.zeros((NVEGWCS, NVEGWCS,), dtype=np.float64)
    f = np.zeros((NVEGWCS,), dtype=np.float64)
    dx = np.zeros((NVEGWCS,), dtype=np.float64)
    efpot = 0.0
    rppdry_sun = 0.0
    rppdry_sha = 0.0
    qflx_sun = 0.0
    qflx_sha = 0.0
    gs0sun = 0.0
    gs0sha = 0.0
    qsun = 0.0
    qsha = 0.0
    j = 0
    cf = 0.0
    iter = 0
    flag = False
    night = False
    havegs = False
    soilflux = 0.0
    cu_error = 0
    # B001 <- L3312-L3443
    laisun = canopystate_inst.laisun_patch
    laisha = canopystate_inst.laisha_patch
    elai = canopystate_inst.elai_patch
    esai = canopystate_inst.esai_patch
    tsai = canopystate_inst.tsai_patch
    fdry = _veget.veg_ws.fdry
    forc_pbot = _top.top_as.pbot
    forc_rho = _top.top_as.rhobot
    tgcm = _veget.veg_es.thm
    bsw = soilstate_inst.bsw_col
    qflx_tran_veg = _veget.veg_wf.qflx_tran_veg
    sucsat = soilstate_inst.sucsat_col
    if (x[SUN - 1] > 0.0):
        night = True
        x[SUN - 1] = x[SHA - 1]
    else:
        night = False
    gs0sun = gs_mol_sun
    gs0sha = gs_mol_sha
    havegs = True
    gs0sun, gs0sha, qflx_sun, qflx_sha = getqflx(p, c, t, gb_mol, gs0sun, gs0sha, qflx_sun, qflx_sha, qsatl, qaf, havegs, atm2lnd_inst, canopystate_inst)
    if ((((laisun[p - 1] > tol_lai) or (laisha[p - 1] > tol_lai))) and (((qflx_sun > 0.0) or (qflx_sha > 0.0)))):
        iter = 0
        while True:
            iter = (iter + 1)
            _f_copy_out(f, spacf(p, c, x, f, qflx_sun, qflx_sha, atm2lnd_inst, canopystate_inst, soilstate_inst))
            if (_f_sqrt(_f_vsum((f * f))) < (tolf * ((qflx_sun + qflx_sha)))):
                flag = False
                break
            if (iter > itmax):
                flag = False
                break
            _out = spaca(p, c, x, a, qflx_sun, qflx_sha, atm2lnd_inst, canopystate_inst, soilstate_inst)
            _f_copy_out(a, _out[0])
            flag = _out[1]
            if flag:
                break
            _f_copy_out(dx, _sim.matvec_acc(1, NVEGWCS, dx, a, f))
            if (np.max(np.abs(dx)) > F_50000P):
                dx[...] = ((F_50000P * dx) / np.max(np.abs(dx)))
            x[...] = (x + dx)
            if (_f_sqrt(_f_vsum((dx * dx))) < toldx):
                break
    else:
        flag = True
    if flag:
        _out = getvegwp(p, c, t, x, gb_mol, gs0sun, gs0sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        gs0sun = _out[1]
        gs0sha = _out[2]
        soilflux = _out[3]
        bsun = plc(x[SUN - 1], p, c, SUN, VEG)
        bsha = plc(x[SHA - 1], p, c, SHA, VEG)
    else:
        qsun = (qflx_sun * plc(x[SUN - 1], p, c, SUN, VEG))
        qsha = (qflx_sha * plc(x[SHA - 1], p, c, SHA, VEG))
        havegs = False
        gs0sun, gs0sha, qsun, qsha = getqflx(p, c, t, gb_mol, gs0sun, gs0sha, qsun, qsha, qsatl, qaf, havegs, atm2lnd_inst, canopystate_inst)
        if (qflx_sun > 0.0):
            bsun = (gs0sun / gs_mol_sun)
        else:
            bsun = plc(x[SUN - 1], p, c, SUN, VEG)
        if (qflx_sha > 0.0):
            bsha = (gs0sha / gs_mol_sha)
        else:
            bsha = plc(x[SHA - 1], p, c, SHA, VEG)
    if (bsun < F_0P01):
        bsun = 0.0
    if (bsha < F_0P01):
        bsha = 0.0
    if night:
        gs0sun = (bsun * gs_mol_sun)
        gs0sha = (bsha * gs_mol_sha)
        _out = getvegwp(p, c, t, x, gb_mol, gs0sun, gs0sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst)
        _f_copy_out(x, _out[0])
        gs0sun = _out[1]
        gs0sha = _out[2]
        soilflux = _out[3]
        if (soilflux < 0.0):
            soilflux = 0.0
        qflx_tran_veg[p - 1] = soilflux
    return x, bsun, bsha

def spaca(p, c, x, inva, qflx_sun, qflx_sha, atm2lnd_inst, canopystate_inst, soilstate_inst):
    """L3450-L3604 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    flag = False
    tol_lai = np.float64('.001')
    wtl = 0.0
    fsto1 = 0.0
    fsto2 = 0.0
    fx = 0.0
    fr = 0.0
    dfsto1 = 0.0
    dfsto2 = 0.0
    dfx = 0.0
    dfr = 0.0
    a = np.zeros((NVEGWCS, NVEGWCS,), dtype=np.float64)
    leading = 0.0
    determ = 0.0
    grav1 = 0.0
    invfactor = 0.0
    j = 0
    # B001 <- L3506-L3602
    k_soil_root = soilstate_inst.k_soil_root_patch
    laisun = canopystate_inst.laisun_patch
    laisha = canopystate_inst.laisha_patch
    htop = canopystate_inst.htop_patch
    tsai = canopystate_inst.tsai_patch
    ivt = _vege.veg_pp.itype
    a[...] = 0.0
    inva[...] = 0.0
    grav1 = (htop[p - 1] * F_1000P)
    fsto1 = plc(x[SUN - 1], p, c, SUN, VEG)
    fsto2 = plc(x[SHA - 1], p, c, SHA, VEG)
    fx = plc(x[XYL - 1], p, c, XYL, VEG)
    fr = plc(x[ROOT - 1], p, c, ROOT, VEG)
    dfsto1 = d1plc(x[SUN - 1], p, c, SUN, VEG)
    dfsto2 = d1plc(x[SHA - 1], p, c, SHA, VEG)
    dfx = d1plc(x[XYL - 1], p, c, XYL, VEG)
    dfr = d1plc(x[ROOT - 1], p, c, ROOT, VEG)
    a[0, 0] = ((-((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx)) - (qflx_sun * dfsto1))
    a[0, 2] = ((((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * dfx) * ((x[XYL - 1] - x[SUN - 1]))) + ((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx))
    a[1, 1] = ((-((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx)) - (qflx_sha * dfsto2))
    a[1, 2] = ((((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * dfx) * ((x[XYL - 1] - x[SHA - 1]))) + ((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx))
    a[2, 0] = ((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx)
    a[2, 1] = ((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx)
    a[2, 2] = (((((-(((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * dfx) * ((x[XYL - 1] - x[SUN - 1])))) - ((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx)) - (((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * dfx) * ((x[XYL - 1] - x[SHA - 1])))) - ((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx)) - (((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr))
    a[2, I_4 - 1] = (((((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * dfr) * (((x[ROOT - 1] - x[XYL - 1]) - grav1))) + (((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr))
    a[I_4 - 1, 2] = (((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr)
    a[I_4 - 1, I_4 - 1] = (((-(((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr)) - ((((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * dfr) * (((x[ROOT - 1] - x[XYL - 1]) - grav1)))) - _f_vsum(k_soil_root[p - 1, 0:_elm_varpar.nlevsoi]))
    if (laisha[p - 1] <= tol_lai):
        a[1, 1] = (-1.0)
        a[1, 2] = 1.0
    if (laisun[p - 1] <= tol_lai):
        a[0, 0] = (-1.0)
        a[0, 2] = 1.0
    invfactor = 1.0
    a[...] = (invfactor * a)
    determ = ((((((a[I_4 - 1, I_4 - 1] * a[1, 1]) * a[2, 2]) * a[0, 0]) - (((a[I_4 - 1, I_4 - 1] * a[1, 1]) * a[2, 0]) * a[0, 2])) - (((a[I_4 - 1, I_4 - 1] * a[2, 1]) * a[1, 2]) * a[0, 0])) - (((a[I_4 - 1, 2] * a[0, 0]) * a[1, 1]) * a[2, I_4 - 1]))
    if (abs(determ) <= F_1PEM50):
        flag = True
        return inva, flag
    else:
        flag = False
    leading = (1.0 / determ)
    inva[0, 0] = (((((leading * a[I_4 - 1, I_4 - 1]) * a[1, 1]) * a[2, 2]) - (((leading * a[I_4 - 1, I_4 - 1]) * a[2, 1]) * a[1, 2])) - (((leading * a[I_4 - 1, 2]) * a[1, 1]) * a[2, I_4 - 1]))
    inva[1, 0] = (((leading * a[1, 2]) * a[I_4 - 1, I_4 - 1]) * a[2, 0])
    inva[2, 0] = (-(((leading * a[I_4 - 1, I_4 - 1]) * a[1, 1]) * a[2, 0]))
    inva[I_4 - 1, 0] = (((leading * a[I_4 - 1, 2]) * a[1, 1]) * a[2, 0])
    inva[0, 1] = (((leading * a[0, 2]) * a[I_4 - 1, I_4 - 1]) * a[2, 1])
    inva[1, 1] = (((((leading * a[I_4 - 1, I_4 - 1]) * a[2, 2]) * a[0, 0]) - (((leading * a[I_4 - 1, I_4 - 1]) * a[2, 0]) * a[0, 2])) - (((leading * a[I_4 - 1, 2]) * a[0, 0]) * a[2, I_4 - 1]))
    inva[2, 1] = (-(((leading * a[0, 0]) * a[I_4 - 1, I_4 - 1]) * a[2, 1]))
    inva[I_4 - 1, 1] = (((leading * a[I_4 - 1, 2]) * a[0, 0]) * a[2, 1])
    inva[0, 2] = (-(((leading * a[0, 2]) * a[1, 1]) * a[I_4 - 1, I_4 - 1]))
    inva[1, 2] = (-(((leading * a[1, 2]) * a[0, 0]) * a[I_4 - 1, I_4 - 1]))
    inva[2, 2] = (((leading * a[1, 1]) * a[0, 0]) * a[I_4 - 1, I_4 - 1])
    inva[I_4 - 1, 2] = (-(((leading * a[I_4 - 1, 2]) * a[0, 0]) * a[1, 1]))
    inva[0, I_4 - 1] = (((leading * a[0, 2]) * a[2, I_4 - 1]) * a[1, 1])
    inva[1, I_4 - 1] = (((leading * a[1, 2]) * a[2, I_4 - 1]) * a[0, 0])
    inva[2, I_4 - 1] = (-(((leading * a[2, I_4 - 1]) * a[0, 0]) * a[1, 1]))
    inva[I_4 - 1, I_4 - 1] = (((((leading * a[1, 1]) * a[2, 2]) * a[0, 0]) - (((leading * a[1, 1]) * a[2, 0]) * a[0, 2])) - (((leading * a[2, 1]) * a[1, 2]) * a[0, 0]))
    inva[...] = (invfactor * inva)
    return inva, flag

def spacf(p, c, x, f, qflx_sun, qflx_sha, atm2lnd_inst, canopystate_inst, soilstate_inst):
    """L3609-L3688 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    tol_lai = np.float64('.001')
    wtl = 0.0
    fsto1 = 0.0
    fsto2 = 0.0
    fx = 0.0
    fr = 0.0
    grav1 = 0.0
    grav2 = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    temp = 0.0
    j = 0
    # B001 <- L3646-L3686
    k_soil_root = soilstate_inst.k_soil_root_patch
    laisun = canopystate_inst.laisun_patch
    laisha = canopystate_inst.laisha_patch
    htop = canopystate_inst.htop_patch
    tsai = canopystate_inst.tsai_patch
    smp = soilstate_inst.smp_l_col
    qflx_tran_veg = _veget.veg_wf.qflx_tran_veg
    z = _columntype.col_pp.z
    grav1 = (htop[p - 1] * F_1000P)
    grav2[0:_elm_varpar.nlevsoi] = (z[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1] * F_1000P)
    fsto1 = plc(x[SUN - 1], p, c, SUN, VEG)
    fsto2 = plc(x[SHA - 1], p, c, SHA, VEG)
    fx = plc(x[XYL - 1], p, c, XYL, VEG)
    fr = plc(x[ROOT - 1], p, c, ROOT, VEG)
    f[SUN - 1] = ((qflx_sun * fsto1) - (((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx) * ((x[XYL - 1] - x[SUN - 1]))))
    f[SHA - 1] = ((qflx_sha * fsto2) - (((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx) * ((x[XYL - 1] - x[SHA - 1]))))
    f[XYL - 1] = (((((laisun[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SUN - 1]) * fx) * ((x[XYL - 1] - x[SUN - 1]))) + (((laisha[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), SHA - 1]) * fx) * ((x[XYL - 1] - x[SHA - 1])))) - ((((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr) * (((x[ROOT - 1] - x[XYL - 1]) - grav1))))
    f[ROOT - 1] = ((((((tsai[p - 1] * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) / htop[p - 1]) * fr) * (((x[ROOT - 1] - x[XYL - 1]) - grav1))) + _f_vsum((k_soil_root[p - 1, 0:_elm_varpar.nlevsoi] * ((x[ROOT - 1] + grav2[0:_elm_varpar.nlevsoi]))))) - _f_vsum((k_soil_root[p - 1, 0:_elm_varpar.nlevsoi] * smp[c - 1, 0:_elm_varpar.nlevsoi])))
    if (laisha[p - 1] < tol_lai):
        f[SHA - 1] = (x[SHA - 1] - x[XYL - 1])
    if (laisun[p - 1] < tol_lai):
        f[SUN - 1] = (x[SUN - 1] - x[XYL - 1])
    return f

def getvegwp(p, c, t, x, gb_mol, gs_mol_sun, gs_mol_sha, qsatl, qaf, atm2lnd_inst, canopystate_inst, soilstate_inst):
    """L3691-L3789 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    soilflux = 0.0
    qflx_sun = 0.0
    qflx_sha = 0.0
    fx = 0.0
    fr = 0.0
    grav1 = 0.0
    grav2 = np.zeros((_elm_varpar.nlevsoi,), dtype=np.float64)
    j = 0
    havegs = False
    # B001 <- L3728-L3787
    k_soil_root = soilstate_inst.k_soil_root_patch
    laisun = canopystate_inst.laisun_patch
    laisha = canopystate_inst.laisha_patch
    htop = canopystate_inst.htop_patch
    tsai = canopystate_inst.tsai_patch
    smp = soilstate_inst.smp_l_col
    rootfr = soilstate_inst.rootfr_patch
    bsw = soilstate_inst.bsw_col
    hk_l = soilstate_inst.hk_l_col
    hksat = soilstate_inst.hksat_col
    sucsat = soilstate_inst.sucsat_col
    z = _columntype.col_pp.z
    grav1 = (F_1000P * htop[p - 1])
    grav2[0:_elm_varpar.nlevsoi] = (F_1000P * z[c - 1, (1) - (- _elm_varpar.nlevsno + 1):(_elm_varpar.nlevsoi) - (- _elm_varpar.nlevsno + 1) + 1])
    havegs = True
    gs_mol_sun, gs_mol_sha, qflx_sun, qflx_sha = getqflx(p, c, t, gb_mol, gs_mol_sun, gs_mol_sha, qflx_sun, qflx_sha, qsatl, qaf, havegs, atm2lnd_inst, canopystate_inst)
    if (abs(_f_vsum(k_soil_root[p - 1, 0:_elm_varpar.nlevsoi])) == 0.0):
        x[ROOT - 1] = (_f_vsum((smp[c - 1, 0:_elm_varpar.nlevsoi] - grav2)) / _elm_varpar.nlevsoi)
    else:
        x[ROOT - 1] = ((((_f_vsum((k_soil_root[p - 1, 0:_elm_varpar.nlevsoi] * ((smp[c - 1, 0:_elm_varpar.nlevsoi] - grav2)))) - qflx_sun) - qflx_sha)) / _f_vsum(k_soil_root[p - 1, 0:_elm_varpar.nlevsoi]))
    fr = plc(x[ROOT - 1], p, c, ROOT, VEG)
    if (((tsai[p - 1] > 0.0)) and ((fr > 0.0))):
        x[XYL - 1] = ((x[ROOT - 1] - grav1) - (((qflx_sun + qflx_sha)) / ((((fr * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), ROOT - 1]) / htop[p - 1]) * tsai[p - 1]))))
    else:
        x[XYL - 1] = (x[ROOT - 1] - grav1)
    fx = plc(x[XYL - 1], p, c, XYL, VEG)
    if (((laisha[p - 1] > 0.0)) and ((fx > 0.0))):
        x[SHA - 1] = (x[XYL - 1] - ((qflx_sha / (((fx * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) * laisha[p - 1])))))
    else:
        x[SHA - 1] = x[XYL - 1]
    if (((laisun[p - 1] > 0.0)) and ((fx > 0.0))):
        x[SUN - 1] = (x[XYL - 1] - ((qflx_sun / (((fx * params_inst.kmax[(_vege.veg_pp.itype[p - 1]) - (0), XYL - 1]) * laisun[p - 1])))))
    else:
        x[SUN - 1] = x[XYL - 1]
    soilflux = 0.0
    for j in range(1, _elm_varpar.nlevsoi + 1):
        soilflux = (soilflux + (k_soil_root[p - 1, j - 1] * (((smp[c - 1, j - 1] - x[ROOT - 1]) - grav2[j - 1]))))
    return x, gs_mol_sun, gs_mol_sha, soilflux

def getqflx(p, c, t, gb_mol, gs_mol_sun, gs_mol_sha, qflx_sun, qflx_sha, qsatl, qaf, havegs, atm2lnd_inst, canopystate_inst):
    """L3792-L3876 subroutine (machine-translated)."""
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    wtl = 0.0
    efpot = 0.0
    rppdry_sun = 0.0
    rppdry_sha = 0.0
    cf = 0.0
    # B001 <- L3825-L3874
    laisun = canopystate_inst.laisun_patch
    laisha = canopystate_inst.laisha_patch
    elai = canopystate_inst.elai_patch
    esai = canopystate_inst.esai_patch
    fdry = _veget.veg_ws.fdry
    forc_pbot = _top.top_as.pbot
    forc_rho = _top.top_as.rhobot
    tgcm = _veget.veg_es.thm
    cf = ((forc_pbot[t - 1] / (((_elm_varcon.rgas * F_1PEM3) * tgcm[p - 1]))) * F_1PE6)
    wtl = (((elai[p - 1] + esai[p - 1])) * gb_mol)
    efpot = ((forc_rho[t - 1] * wtl) * ((qsatl - qaf)))
    if havegs:
        if (((efpot > 0.0)) and ((elai[p - 1] > 0.0))):
            if (gs_mol_sun > 0.0):
                rppdry_sun = (((fdry[p - 1] / gb_mol) * ((laisun[p - 1] / (((1.0 / gb_mol) + (1.0 / gs_mol_sun)))))) / elai[p - 1])
                qflx_sun = ((efpot * rppdry_sun) / cf)
            else:
                qflx_sun = 0.0
            if (gs_mol_sha > 0.0):
                rppdry_sha = (((fdry[p - 1] / gb_mol) * ((laisha[p - 1] / (((1.0 / gb_mol) + (1.0 / gs_mol_sha)))))) / elai[p - 1])
                qflx_sha = ((efpot * rppdry_sha) / cf)
            else:
                qflx_sha = 0.0
        else:
            qflx_sun = 0.0
            qflx_sha = 0.0
    else:
        if (qflx_sun > 0.0):
            gs_mol_sun = ((((gb_mol * qflx_sun) * cf) * elai[p - 1]) / ((((efpot * fdry[p - 1]) * laisun[p - 1]) - ((qflx_sun * cf) * elai[p - 1]))))
        else:
            gs_mol_sun = 0.0
        if (qflx_sha > 0.0):
            gs_mol_sha = ((((gb_mol * qflx_sha) * cf) * elai[p - 1]) / ((((efpot * fdry[p - 1]) * laisha[p - 1]) - ((qflx_sha * cf) * elai[p - 1]))))
        else:
            gs_mol_sha = 0.0
    return gs_mol_sun, gs_mol_sha, qflx_sun, qflx_sha

def plc(x, p, c, level, plc_method):
    """L3879-L3913 function (machine-translated)."""
    plc = 0.0
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    vegetation_weibull = 0
    # B001 <- L3894-L3911
    ivt = _vege.veg_pp.itype
    if (plc_method == vegetation_weibull):
        if (x >= 0.0):
            plc = 1.0
        else:
            plc = (F_2P ** ((-(((x / params_inst.psi50[(_vege.veg_pp.itype[p - 1]) - (0), level - 1])) ** params_inst.ck[(_vege.veg_pp.itype[p - 1]) - (0), level - 1]))))
        if (plc < F_0P005):
            plc = 0.0
    else:
        _f_print(None, 'must choose plc method')
    return plc

def d1plc(x, p, c, level, plc_method):
    """L3917-L3952 function (machine-translated)."""
    d1plc = 0.0
    # UB-guard + automatic-array allocation (Fortran locals undefined until assignment)
    vegetation_weibull = 0
    # B001 <- L3932-L3950
    ivt = _vege.veg_pp.itype
    if (plc_method == vegetation_weibull):
        if (x >= 0.0):
            d1plc = 0.0
        else:
            d1plc = (-((((params_inst.ck[(ivt[p - 1]) - (0), level - 1] * _f_cfold('log', F_2P)) * ((F_2P ** ((-(((x / params_inst.psi50[(ivt[p - 1]) - (0), level - 1])) ** params_inst.ck[(ivt[p - 1]) - (0), level - 1])))))) * ((((x / params_inst.psi50[(ivt[p - 1]) - (0), level - 1])) ** params_inst.ck[(ivt[p - 1]) - (0), level - 1]))) / x))
    else:
        _f_print(None, 'must choose plc method')
    return d1plc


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

def photosynthesis_flat(fn, filterp, esat_tv, eair, oair, cair, rb, btran, dayl_factor, phase, np_, bounds__begp, bounds__endp, canopystate_vars__laisha_z_patch, canopystate_vars__laisun_z_patch, paramsshareinst__q10_mr, photosyns_vars__ac_patch, photosyns_vars__ag_patch, photosyns_vars__aj_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__an_patch, photosyns_vars__ap_patch, photosyns_vars__bbb_patch, photosyns_vars__c3flag_patch, photosyns_vars__cisha_z_patch, photosyns_vars__cisun_z_patch, photosyns_vars__cp_patch, photosyns_vars__gb_mol_patch, photosyns_vars__gs_mol_patch, photosyns_vars__kc_patch, photosyns_vars__ko_patch, photosyns_vars__kp_z_patch, photosyns_vars__lmrsha_patch, photosyns_vars__lmrsha_z_patch, photosyns_vars__lmrsun_patch, photosyns_vars__lmrsun_z_patch, photosyns_vars__mbb_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsha_z_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__psnsun_z_patch, photosyns_vars__qe_patch, photosyns_vars__rh_leaf_patch, photosyns_vars__rssha_patch, photosyns_vars__rssha_z_patch, photosyns_vars__rssun_patch, photosyns_vars__rssun_z_patch, photosyns_vars__theta_cj_patch, photosyns_vars__tpu_z_patch, photosyns_vars__vcmax25_top_patch, photosyns_vars__vcmax_z_patch, solarabs_vars__parsha_z_patch, solarabs_vars__parsun_z_patch, surfalb_vars__nrad_patch, surfalb_vars__tlai_z_patch, surfalb_vars__vcmaxcintsha_patch, surfalb_vars__vcmaxcintsun_patch, top_as__pbot, veg_es__t_a10, veg_es__t_veg, veg_es__thm, veg_ns__leafn, veg_ns__leafn_storage, veg_ns__leafn_xfer, veg_pp__active, veg_pp__column, veg_pp__itype, veg_pp__topounit, veg_ps__leafp, veg_ps__leafp_storage, veg_ps__leafp_xfer, veg_vp__act25, veg_vp__bbbopt, veg_vp__c3psn, veg_vp__cpha, veg_vp__flnr, veg_vp__fnitr, veg_vp__fnr, veg_vp__i_vc, veg_vp__jmaxha, veg_vp__jmaxhd, veg_vp__kcha, veg_vp__koha, veg_vp__leafcn, veg_vp__lmrha, veg_vp__lmrhd, veg_vp__lmrse, veg_vp__mbbopt, veg_vp__qe, veg_vp__s_vc, veg_vp__slatop, veg_vp__theta_cj, veg_vp__tpuha, veg_vp__tpuhd, veg_vp__vcmaxha, veg_vp__vcmaxhd, allocationmod__nu_com_leaf_physiology, elm_varcon__rgas, elm_varctl__carbon_only, elm_varctl__carbonnitrogen_only, elm_varctl__carbonphosphorus_only, elm_varctl__use_c13, elm_varctl__use_cn, elm_varpar__mxpft, elm_varpar__numpft, pftvarcon__jmax_np1, pftvarcon__jmax_np2, pftvarcon__jmax_np3, pftvarcon__noveg, pftvarcon__vcmax_np1, pftvarcon__vcmax_np2, pftvarcon__vcmax_np3, pftvarcon__vcmax_np4):
    bounds = _Record(begp=bounds__begp, endp=bounds__endp)
    canopystate_vars = _Record(laisha_z_patch=canopystate_vars__laisha_z_patch, laisun_z_patch=canopystate_vars__laisun_z_patch)
    import sharedparamsmod_numpy as _sharedparamsmod
    if not hasattr(getattr(_sharedparamsmod, 'paramsshareinst', None), '__dict__'):
        _sharedparamsmod.paramsshareinst = _Record()
    _sharedparamsmod.paramsshareinst.q10_mr = paramsshareinst__q10_mr
    photosyns_vars = _Record(ac_patch=photosyns_vars__ac_patch, ag_patch=photosyns_vars__ag_patch, aj_patch=photosyns_vars__aj_patch, alphapsnsha_patch=photosyns_vars__alphapsnsha_patch, alphapsnsun_patch=photosyns_vars__alphapsnsun_patch, an_patch=photosyns_vars__an_patch, ap_patch=photosyns_vars__ap_patch, bbb_patch=photosyns_vars__bbb_patch, c3flag_patch=photosyns_vars__c3flag_patch, cisha_z_patch=photosyns_vars__cisha_z_patch, cisun_z_patch=photosyns_vars__cisun_z_patch, cp_patch=photosyns_vars__cp_patch, gb_mol_patch=photosyns_vars__gb_mol_patch, gs_mol_patch=photosyns_vars__gs_mol_patch, kc_patch=photosyns_vars__kc_patch, ko_patch=photosyns_vars__ko_patch, kp_z_patch=photosyns_vars__kp_z_patch, lmrsha_patch=photosyns_vars__lmrsha_patch, lmrsha_z_patch=photosyns_vars__lmrsha_z_patch, lmrsun_patch=photosyns_vars__lmrsun_patch, lmrsun_z_patch=photosyns_vars__lmrsun_z_patch, mbb_patch=photosyns_vars__mbb_patch, psnsha_patch=photosyns_vars__psnsha_patch, psnsha_wc_patch=photosyns_vars__psnsha_wc_patch, psnsha_wj_patch=photosyns_vars__psnsha_wj_patch, psnsha_wp_patch=photosyns_vars__psnsha_wp_patch, psnsha_z_patch=photosyns_vars__psnsha_z_patch, psnsun_patch=photosyns_vars__psnsun_patch, psnsun_wc_patch=photosyns_vars__psnsun_wc_patch, psnsun_wj_patch=photosyns_vars__psnsun_wj_patch, psnsun_wp_patch=photosyns_vars__psnsun_wp_patch, psnsun_z_patch=photosyns_vars__psnsun_z_patch, qe_patch=photosyns_vars__qe_patch, rh_leaf_patch=photosyns_vars__rh_leaf_patch, rssha_patch=photosyns_vars__rssha_patch, rssha_z_patch=photosyns_vars__rssha_z_patch, rssun_patch=photosyns_vars__rssun_patch, rssun_z_patch=photosyns_vars__rssun_z_patch, theta_cj_patch=photosyns_vars__theta_cj_patch, tpu_z_patch=photosyns_vars__tpu_z_patch, vcmax25_top_patch=photosyns_vars__vcmax25_top_patch, vcmax_z_patch=photosyns_vars__vcmax_z_patch)
    solarabs_vars = _Record(parsha_z_patch=solarabs_vars__parsha_z_patch, parsun_z_patch=solarabs_vars__parsun_z_patch)
    surfalb_vars = _Record(nrad_patch=surfalb_vars__nrad_patch, tlai_z_patch=surfalb_vars__tlai_z_patch, vcmaxcintsha_patch=surfalb_vars__vcmaxcintsha_patch, vcmaxcintsun_patch=surfalb_vars__vcmaxcintsun_patch)
    import topounitdatatype_numpy as _topounitdatatype
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pbot = top_as__pbot
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_es', None), '__dict__'):
        _vegetationdatatype.veg_es = _Record()
    _vegetationdatatype.veg_es.t_a10 = veg_es__t_a10
    _vegetationdatatype.veg_es.t_veg = veg_es__t_veg
    _vegetationdatatype.veg_es.thm = veg_es__thm
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_ns', None), '__dict__'):
        _vegetationdatatype.veg_ns = _Record()
    _vegetationdatatype.veg_ns.leafn = veg_ns__leafn
    _vegetationdatatype.veg_ns.leafn_storage = veg_ns__leafn_storage
    _vegetationdatatype.veg_ns.leafn_xfer = veg_ns__leafn_xfer
    import vegetationtype_numpy as _vegetationtype
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.active = veg_pp__active
    _vegetationtype.veg_pp.column = veg_pp__column
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_ps', None), '__dict__'):
        _vegetationdatatype.veg_ps = _Record()
    _vegetationdatatype.veg_ps.leafp = veg_ps__leafp
    _vegetationdatatype.veg_ps.leafp_storage = veg_ps__leafp_storage
    _vegetationdatatype.veg_ps.leafp_xfer = veg_ps__leafp_xfer
    import vegetationpropertiestype_numpy as _vegetationpropertiestype
    if not hasattr(getattr(_vegetationpropertiestype, 'veg_vp', None), '__dict__'):
        _vegetationpropertiestype.veg_vp = _Record()
    _vegetationpropertiestype.veg_vp.act25 = veg_vp__act25
    _vegetationpropertiestype.veg_vp.bbbopt = veg_vp__bbbopt
    _vegetationpropertiestype.veg_vp.c3psn = veg_vp__c3psn
    _vegetationpropertiestype.veg_vp.cpha = veg_vp__cpha
    _vegetationpropertiestype.veg_vp.flnr = veg_vp__flnr
    _vegetationpropertiestype.veg_vp.fnitr = veg_vp__fnitr
    _vegetationpropertiestype.veg_vp.fnr = veg_vp__fnr
    _vegetationpropertiestype.veg_vp.i_vc = veg_vp__i_vc
    _vegetationpropertiestype.veg_vp.jmaxha = veg_vp__jmaxha
    _vegetationpropertiestype.veg_vp.jmaxhd = veg_vp__jmaxhd
    _vegetationpropertiestype.veg_vp.kcha = veg_vp__kcha
    _vegetationpropertiestype.veg_vp.koha = veg_vp__koha
    _vegetationpropertiestype.veg_vp.leafcn = veg_vp__leafcn
    _vegetationpropertiestype.veg_vp.lmrha = veg_vp__lmrha
    _vegetationpropertiestype.veg_vp.lmrhd = veg_vp__lmrhd
    _vegetationpropertiestype.veg_vp.lmrse = veg_vp__lmrse
    _vegetationpropertiestype.veg_vp.mbbopt = veg_vp__mbbopt
    _vegetationpropertiestype.veg_vp.qe = veg_vp__qe
    _vegetationpropertiestype.veg_vp.s_vc = veg_vp__s_vc
    _vegetationpropertiestype.veg_vp.slatop = veg_vp__slatop
    _vegetationpropertiestype.veg_vp.theta_cj = veg_vp__theta_cj
    _vegetationpropertiestype.veg_vp.tpuha = veg_vp__tpuha
    _vegetationpropertiestype.veg_vp.tpuhd = veg_vp__tpuhd
    _vegetationpropertiestype.veg_vp.vcmaxha = veg_vp__vcmaxha
    _vegetationpropertiestype.veg_vp.vcmaxhd = veg_vp__vcmaxhd
    atm2lnd_vars = _Record()
    import allocationmod_numpy as _allocationmod
    _allocationmod.nu_com_leaf_physiology = allocationmod__nu_com_leaf_physiology
    import elm_varcon_numpy as _elm_varcon
    _elm_varcon.rgas = elm_varcon__rgas
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbon_only = elm_varctl__carbon_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbonnitrogen_only = elm_varctl__carbonnitrogen_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbonphosphorus_only = elm_varctl__carbonphosphorus_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c13 = elm_varctl__use_c13
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_cn = elm_varctl__use_cn
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.mxpft = elm_varpar__mxpft
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.numpft = elm_varpar__numpft
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np1 = pftvarcon__jmax_np1
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np2 = pftvarcon__jmax_np2
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np3 = pftvarcon__jmax_np3
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.noveg = pftvarcon__noveg
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np1 = pftvarcon__vcmax_np1
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np2 = pftvarcon__vcmax_np2
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np3 = pftvarcon__vcmax_np3
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np4 = pftvarcon__vcmax_np4
    _out = photosynthesis(bounds=bounds, fn=fn, filterp=filterp, esat_tv=esat_tv, eair=eair, oair=oair, cair=cair, rb=rb, btran=btran, dayl_factor=dayl_factor, atm2lnd_vars=atm2lnd_vars, surfalb_vars=surfalb_vars, solarabs_vars=solarabs_vars, canopystate_vars=canopystate_vars, photosyns_vars=photosyns_vars, phase=phase)
    atm2lnd_vars_, surfalb_vars_, solarabs_vars_, canopystate_vars_, photosyns_vars_, = _out
    photosyns_vars__ac_patch = photosyns_vars.ac_patch
    photosyns_vars__ag_patch = photosyns_vars.ag_patch
    photosyns_vars__aj_patch = photosyns_vars.aj_patch
    photosyns_vars__alphapsnsha_patch = photosyns_vars.alphapsnsha_patch
    photosyns_vars__alphapsnsun_patch = photosyns_vars.alphapsnsun_patch
    photosyns_vars__an_patch = photosyns_vars.an_patch
    photosyns_vars__ap_patch = photosyns_vars.ap_patch
    photosyns_vars__bbb_patch = photosyns_vars.bbb_patch
    photosyns_vars__c3flag_patch = photosyns_vars.c3flag_patch
    photosyns_vars__cisha_z_patch = photosyns_vars.cisha_z_patch
    photosyns_vars__cisun_z_patch = photosyns_vars.cisun_z_patch
    photosyns_vars__cp_patch = photosyns_vars.cp_patch
    photosyns_vars__gb_mol_patch = photosyns_vars.gb_mol_patch
    photosyns_vars__gs_mol_patch = photosyns_vars.gs_mol_patch
    photosyns_vars__kc_patch = photosyns_vars.kc_patch
    photosyns_vars__ko_patch = photosyns_vars.ko_patch
    photosyns_vars__kp_z_patch = photosyns_vars.kp_z_patch
    photosyns_vars__lmrsha_patch = photosyns_vars.lmrsha_patch
    photosyns_vars__lmrsha_z_patch = photosyns_vars.lmrsha_z_patch
    photosyns_vars__lmrsun_patch = photosyns_vars.lmrsun_patch
    photosyns_vars__lmrsun_z_patch = photosyns_vars.lmrsun_z_patch
    photosyns_vars__mbb_patch = photosyns_vars.mbb_patch
    photosyns_vars__psnsha_patch = photosyns_vars.psnsha_patch
    photosyns_vars__psnsha_wc_patch = photosyns_vars.psnsha_wc_patch
    photosyns_vars__psnsha_wj_patch = photosyns_vars.psnsha_wj_patch
    photosyns_vars__psnsha_wp_patch = photosyns_vars.psnsha_wp_patch
    photosyns_vars__psnsha_z_patch = photosyns_vars.psnsha_z_patch
    photosyns_vars__psnsun_patch = photosyns_vars.psnsun_patch
    photosyns_vars__psnsun_wc_patch = photosyns_vars.psnsun_wc_patch
    photosyns_vars__psnsun_wj_patch = photosyns_vars.psnsun_wj_patch
    photosyns_vars__psnsun_wp_patch = photosyns_vars.psnsun_wp_patch
    photosyns_vars__psnsun_z_patch = photosyns_vars.psnsun_z_patch
    photosyns_vars__qe_patch = photosyns_vars.qe_patch
    photosyns_vars__rh_leaf_patch = photosyns_vars.rh_leaf_patch
    photosyns_vars__rssha_patch = photosyns_vars.rssha_patch
    photosyns_vars__rssha_z_patch = photosyns_vars.rssha_z_patch
    photosyns_vars__rssun_patch = photosyns_vars.rssun_patch
    photosyns_vars__rssun_z_patch = photosyns_vars.rssun_z_patch
    photosyns_vars__theta_cj_patch = photosyns_vars.theta_cj_patch
    photosyns_vars__tpu_z_patch = photosyns_vars.tpu_z_patch
    photosyns_vars__vcmax25_top_patch = photosyns_vars.vcmax25_top_patch
    photosyns_vars__vcmax_z_patch = photosyns_vars.vcmax_z_patch
    return photosyns_vars__ac_patch, photosyns_vars__ag_patch, photosyns_vars__aj_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__an_patch, photosyns_vars__ap_patch, photosyns_vars__bbb_patch, photosyns_vars__c3flag_patch, photosyns_vars__cisha_z_patch, photosyns_vars__cisun_z_patch, photosyns_vars__cp_patch, photosyns_vars__gb_mol_patch, photosyns_vars__gs_mol_patch, photosyns_vars__kc_patch, photosyns_vars__ko_patch, photosyns_vars__kp_z_patch, photosyns_vars__lmrsha_patch, photosyns_vars__lmrsha_z_patch, photosyns_vars__lmrsun_patch, photosyns_vars__lmrsun_z_patch, photosyns_vars__mbb_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsha_z_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__psnsun_z_patch, photosyns_vars__qe_patch, photosyns_vars__rh_leaf_patch, photosyns_vars__rssha_patch, photosyns_vars__rssha_z_patch, photosyns_vars__rssun_patch, photosyns_vars__rssun_z_patch, photosyns_vars__theta_cj_patch, photosyns_vars__tpu_z_patch, photosyns_vars__vcmax25_top_patch, photosyns_vars__vcmax_z_patch

def photosynthesistotal_flat(fn, filterp, np_, canopystate_vars__laisha_patch, canopystate_vars__laisun_patch, cnstate_vars__rc14_atm_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__psnsha_patch, photosyns_vars__psnsha_wc_patch, photosyns_vars__psnsha_wj_patch, photosyns_vars__psnsha_wp_patch, photosyns_vars__psnsun_patch, photosyns_vars__psnsun_wc_patch, photosyns_vars__psnsun_wj_patch, photosyns_vars__psnsun_wp_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch, top_as__pc13o2bot, top_as__pco2bot, top_as__po2bot, veg_pp__gridcell, veg_pp__topounit, elm_varctl__use_c13, elm_varctl__use_c14, elm_varctl__use_cn, elm_varctl__use_fates):
    canopystate_vars = _Record(laisha_patch=canopystate_vars__laisha_patch, laisun_patch=canopystate_vars__laisun_patch)
    cnstate_vars = _Record(rc14_atm_patch=cnstate_vars__rc14_atm_patch)
    photosyns_vars = _Record(alphapsnsha_patch=photosyns_vars__alphapsnsha_patch, alphapsnsun_patch=photosyns_vars__alphapsnsun_patch, c13_psnsha_patch=photosyns_vars__c13_psnsha_patch, c13_psnsun_patch=photosyns_vars__c13_psnsun_patch, c14_psnsha_patch=photosyns_vars__c14_psnsha_patch, c14_psnsun_patch=photosyns_vars__c14_psnsun_patch, fpsn_patch=photosyns_vars__fpsn_patch, fpsn_wc_patch=photosyns_vars__fpsn_wc_patch, fpsn_wj_patch=photosyns_vars__fpsn_wj_patch, fpsn_wp_patch=photosyns_vars__fpsn_wp_patch, psnsha_patch=photosyns_vars__psnsha_patch, psnsha_wc_patch=photosyns_vars__psnsha_wc_patch, psnsha_wj_patch=photosyns_vars__psnsha_wj_patch, psnsha_wp_patch=photosyns_vars__psnsha_wp_patch, psnsun_patch=photosyns_vars__psnsun_patch, psnsun_wc_patch=photosyns_vars__psnsun_wc_patch, psnsun_wj_patch=photosyns_vars__psnsun_wj_patch, psnsun_wp_patch=photosyns_vars__psnsun_wp_patch, rc13_canair_patch=photosyns_vars__rc13_canair_patch, rc13_psnsha_patch=photosyns_vars__rc13_psnsha_patch, rc13_psnsun_patch=photosyns_vars__rc13_psnsun_patch)
    import topounitdatatype_numpy as _topounitdatatype
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pc13o2bot = top_as__pc13o2bot
    _topounitdatatype.top_as.pco2bot = top_as__pco2bot
    _topounitdatatype.top_as.po2bot = top_as__po2bot
    import vegetationtype_numpy as _vegetationtype
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.gridcell = veg_pp__gridcell
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    atm2lnd_vars = _Record()
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c13 = elm_varctl__use_c13
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c14 = elm_varctl__use_c14
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_cn = elm_varctl__use_cn
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_fates = elm_varctl__use_fates
    _out = photosynthesistotal(fn=fn, filterp=filterp, atm2lnd_vars=atm2lnd_vars, cnstate_vars=cnstate_vars, canopystate_vars=canopystate_vars, photosyns_vars=photosyns_vars)
    _out = (_out,)
    photosyns_vars_, = _out
    photosyns_vars__c13_psnsha_patch = photosyns_vars.c13_psnsha_patch
    photosyns_vars__c13_psnsun_patch = photosyns_vars.c13_psnsun_patch
    photosyns_vars__c14_psnsha_patch = photosyns_vars.c14_psnsha_patch
    photosyns_vars__c14_psnsun_patch = photosyns_vars.c14_psnsun_patch
    photosyns_vars__fpsn_patch = photosyns_vars.fpsn_patch
    photosyns_vars__fpsn_wc_patch = photosyns_vars.fpsn_wc_patch
    photosyns_vars__fpsn_wj_patch = photosyns_vars.fpsn_wj_patch
    photosyns_vars__fpsn_wp_patch = photosyns_vars.fpsn_wp_patch
    photosyns_vars__rc13_canair_patch = photosyns_vars.rc13_canair_patch
    photosyns_vars__rc13_psnsha_patch = photosyns_vars.rc13_psnsha_patch
    photosyns_vars__rc13_psnsun_patch = photosyns_vars.rc13_psnsun_patch
    return photosyns_vars__c13_psnsha_patch, photosyns_vars__c13_psnsun_patch, photosyns_vars__c14_psnsha_patch, photosyns_vars__c14_psnsun_patch, photosyns_vars__fpsn_patch, photosyns_vars__fpsn_wc_patch, photosyns_vars__fpsn_wj_patch, photosyns_vars__fpsn_wp_patch, photosyns_vars__rc13_canair_patch, photosyns_vars__rc13_psnsha_patch, photosyns_vars__rc13_psnsun_patch

def fractionation_flat(fn, filterp, phase, np_, bounds__begp, bounds__endp, cnstate_vars__downreg_patch, photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch, photosyns_vars__an_patch, photosyns_vars__gb_mol_patch, photosyns_vars__gs_mol_patch, solarabs_vars__parsha_z_patch, solarabs_vars__parsun_z_patch, surfalb_vars__nrad_patch, top_as__pbot, top_as__pco2bot, veg_pp__column, veg_pp__gridcell, veg_pp__itype, veg_pp__topounit, veg_vp__c3psn, elm_varpar__numpft):
    bounds = _Record(begp=bounds__begp, endp=bounds__endp)
    cnstate_vars = _Record(downreg_patch=cnstate_vars__downreg_patch)
    photosyns_vars = _Record(alphapsnsha_patch=photosyns_vars__alphapsnsha_patch, alphapsnsun_patch=photosyns_vars__alphapsnsun_patch, an_patch=photosyns_vars__an_patch, gb_mol_patch=photosyns_vars__gb_mol_patch, gs_mol_patch=photosyns_vars__gs_mol_patch)
    solarabs_vars = _Record(parsha_z_patch=solarabs_vars__parsha_z_patch, parsun_z_patch=solarabs_vars__parsun_z_patch)
    surfalb_vars = _Record(nrad_patch=surfalb_vars__nrad_patch)
    import topounitdatatype_numpy as _topounitdatatype
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pbot = top_as__pbot
    _topounitdatatype.top_as.pco2bot = top_as__pco2bot
    import vegetationtype_numpy as _vegetationtype
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.column = veg_pp__column
    _vegetationtype.veg_pp.gridcell = veg_pp__gridcell
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    import vegetationpropertiestype_numpy as _vegetationpropertiestype
    if not hasattr(getattr(_vegetationpropertiestype, 'veg_vp', None), '__dict__'):
        _vegetationpropertiestype.veg_vp = _Record()
    _vegetationpropertiestype.veg_vp.c3psn = veg_vp__c3psn
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.numpft = elm_varpar__numpft
    _out = fractionation(bounds=bounds, fn=fn, filterp=filterp, cnstate_vars=cnstate_vars, solarabs_vars=solarabs_vars, surfalb_vars=surfalb_vars, photosyns_vars=photosyns_vars, phase=phase)
    _out = (_out,)
    photosyns_vars_, = _out
    photosyns_vars__alphapsnsha_patch = photosyns_vars.alphapsnsha_patch
    photosyns_vars__alphapsnsun_patch = photosyns_vars.alphapsnsun_patch
    return photosyns_vars__alphapsnsha_patch, photosyns_vars__alphapsnsun_patch

def photosynthesishydraulicstress_flat(fn, filterp, esat_tv, eair, oair, cair, rb, bsun, bsha, btran, dayl_factor, qsatl, qaf, np_, bounds__begp, bounds__endp, canopystate_inst__elai_patch, canopystate_inst__esai_patch, canopystate_inst__htop_patch, canopystate_inst__laisha_patch, canopystate_inst__laisha_z_patch, canopystate_inst__laisun_patch, canopystate_inst__laisun_z_patch, canopystate_inst__tlai_patch, canopystate_inst__tsai_patch, canopystate_inst__vegwp_patch, col_pp__dz, col_pp__z, col_wf__qflx_rootsoi, params_inst__ck, params_inst__kmax, params_inst__krmax, params_inst__psi50, paramsshareinst__q10_mr, photosyns_inst__ac_phs_patch, photosyns_inst__ag_phs_patch, photosyns_inst__aj_phs_patch, photosyns_inst__alphapsnsha_patch, photosyns_inst__alphapsnsun_patch, photosyns_inst__an_sha_patch, photosyns_inst__an_sun_patch, photosyns_inst__ap_phs_patch, photosyns_inst__bbb_patch, photosyns_inst__c3flag_patch, photosyns_inst__cisha_z_patch, photosyns_inst__cisun_z_patch, photosyns_inst__cp_patch, photosyns_inst__gb_mol_patch, photosyns_inst__gs_mol_sha_patch, photosyns_inst__gs_mol_sun_patch, photosyns_inst__kc_patch, photosyns_inst__ko_patch, photosyns_inst__kp_z_phs_patch, photosyns_inst__lmrsha_patch, photosyns_inst__lmrsha_z_patch, photosyns_inst__lmrsun_patch, photosyns_inst__lmrsun_z_patch, photosyns_inst__mbb_patch, photosyns_inst__psnsha_patch, photosyns_inst__psnsha_wc_patch, photosyns_inst__psnsha_wj_patch, photosyns_inst__psnsha_wp_patch, photosyns_inst__psnsha_z_patch, photosyns_inst__psnsun_patch, photosyns_inst__psnsun_wc_patch, photosyns_inst__psnsun_wj_patch, photosyns_inst__psnsun_wp_patch, photosyns_inst__psnsun_z_patch, photosyns_inst__qe_patch, photosyns_inst__rh_leaf_patch, photosyns_inst__rssha_patch, photosyns_inst__rssha_z_patch, photosyns_inst__rssun_patch, photosyns_inst__rssun_z_patch, photosyns_inst__theta_cj_patch, photosyns_inst__tpu_z_phs_patch, photosyns_inst__vcmax_z_phs_patch, soilstate_inst__bsw_col, soilstate_inst__hk_l_col, soilstate_inst__hksat_col, soilstate_inst__k_soil_root_patch, soilstate_inst__root_conductance_patch, soilstate_inst__rootfr_patch, soilstate_inst__smp_l_col, soilstate_inst__soil_conductance_patch, soilstate_inst__sucsat_col, solarabs_inst__parsha_z_patch, solarabs_inst__parsun_z_patch, surfalb_inst__nrad_patch, surfalb_inst__tlai_z_patch, surfalb_inst__vcmaxcintsha_patch, surfalb_inst__vcmaxcintsun_patch, top_as__pbot, top_as__rhobot, veg_es__t_a10, veg_es__t_veg, veg_es__thm, veg_ns__leafn, veg_ns__leafn_storage, veg_ns__leafn_xfer, veg_pp__active, veg_pp__column, veg_pp__itype, veg_pp__topounit, veg_ps__leafp, veg_ps__leafp_storage, veg_ps__leafp_xfer, veg_vp__act25, veg_vp__bbbopt, veg_vp__c3psn, veg_vp__cpha, veg_vp__croot_stem, veg_vp__flnr, veg_vp__fnitr, veg_vp__fnr, veg_vp__froot_leaf, veg_vp__i_vc, veg_vp__jmaxha, veg_vp__jmaxhd, veg_vp__kcha, veg_vp__koha, veg_vp__leafcn, veg_vp__lmrha, veg_vp__lmrhd, veg_vp__lmrse, veg_vp__mbbopt, veg_vp__qe, veg_vp__root_density, veg_vp__root_radius, veg_vp__s_vc, veg_vp__slatop, veg_vp__stem_leaf, veg_vp__theta_cj, veg_vp__tpuha, veg_vp__tpuhd, veg_vp__vcmaxha, veg_vp__vcmaxhd, veg_wf__qflx_tran_veg, veg_ws__fdry, allocationmod__nu_com_leaf_physiology, elm_varcon__rgas, elm_varcon__rpi, elm_varctl__carbon_only, elm_varctl__carbonnitrogen_only, elm_varctl__carbonphosphorus_only, elm_varctl__use_c13, elm_varctl__use_cn, elm_varpar__mxpft, elm_varpar__mxpft_nc, elm_varpar__nlevgrnd, elm_varpar__nlevsno, elm_varpar__nlevsoi, elm_varpar__numpft, pftvarcon__jmax_np1, pftvarcon__jmax_np2, pftvarcon__jmax_np3, pftvarcon__noveg, pftvarcon__vcmax_np1, pftvarcon__vcmax_np2, pftvarcon__vcmax_np3, pftvarcon__vcmax_np4):
    bounds = _Record(begp=bounds__begp, endp=bounds__endp)
    canopystate_inst = _Record(elai_patch=canopystate_inst__elai_patch, esai_patch=canopystate_inst__esai_patch, htop_patch=canopystate_inst__htop_patch, laisha_patch=canopystate_inst__laisha_patch, laisha_z_patch=canopystate_inst__laisha_z_patch, laisun_patch=canopystate_inst__laisun_patch, laisun_z_patch=canopystate_inst__laisun_z_patch, tlai_patch=canopystate_inst__tlai_patch, tsai_patch=canopystate_inst__tsai_patch, vegwp_patch=canopystate_inst__vegwp_patch)
    import columntype_numpy as _columntype
    if not hasattr(getattr(_columntype, 'col_pp', None), '__dict__'):
        _columntype.col_pp = _Record()
    _columntype.col_pp.dz = col_pp__dz
    _columntype.col_pp.z = col_pp__z
    import columndatatype_numpy as _columndatatype
    if not hasattr(getattr(_columndatatype, 'col_wf', None), '__dict__'):
        _columndatatype.col_wf = _Record()
    _columndatatype.col_wf.qflx_rootsoi = col_wf__qflx_rootsoi
    import photosynthesismod_numpy as _photosynthesismod
    if not hasattr(getattr(_photosynthesismod, 'params_inst', None), '__dict__'):
        _photosynthesismod.params_inst = _Record()
    _photosynthesismod.params_inst.ck = params_inst__ck
    _photosynthesismod.params_inst.kmax = params_inst__kmax
    _photosynthesismod.params_inst.krmax = params_inst__krmax
    _photosynthesismod.params_inst.psi50 = params_inst__psi50
    import sharedparamsmod_numpy as _sharedparamsmod
    if not hasattr(getattr(_sharedparamsmod, 'paramsshareinst', None), '__dict__'):
        _sharedparamsmod.paramsshareinst = _Record()
    _sharedparamsmod.paramsshareinst.q10_mr = paramsshareinst__q10_mr
    photosyns_inst = _Record(ac_phs_patch=photosyns_inst__ac_phs_patch, ag_phs_patch=photosyns_inst__ag_phs_patch, aj_phs_patch=photosyns_inst__aj_phs_patch, alphapsnsha_patch=photosyns_inst__alphapsnsha_patch, alphapsnsun_patch=photosyns_inst__alphapsnsun_patch, an_sha_patch=photosyns_inst__an_sha_patch, an_sun_patch=photosyns_inst__an_sun_patch, ap_phs_patch=photosyns_inst__ap_phs_patch, bbb_patch=photosyns_inst__bbb_patch, c3flag_patch=photosyns_inst__c3flag_patch, cisha_z_patch=photosyns_inst__cisha_z_patch, cisun_z_patch=photosyns_inst__cisun_z_patch, cp_patch=photosyns_inst__cp_patch, gb_mol_patch=photosyns_inst__gb_mol_patch, gs_mol_sha_patch=photosyns_inst__gs_mol_sha_patch, gs_mol_sun_patch=photosyns_inst__gs_mol_sun_patch, kc_patch=photosyns_inst__kc_patch, ko_patch=photosyns_inst__ko_patch, kp_z_phs_patch=photosyns_inst__kp_z_phs_patch, lmrsha_patch=photosyns_inst__lmrsha_patch, lmrsha_z_patch=photosyns_inst__lmrsha_z_patch, lmrsun_patch=photosyns_inst__lmrsun_patch, lmrsun_z_patch=photosyns_inst__lmrsun_z_patch, mbb_patch=photosyns_inst__mbb_patch, psnsha_patch=photosyns_inst__psnsha_patch, psnsha_wc_patch=photosyns_inst__psnsha_wc_patch, psnsha_wj_patch=photosyns_inst__psnsha_wj_patch, psnsha_wp_patch=photosyns_inst__psnsha_wp_patch, psnsha_z_patch=photosyns_inst__psnsha_z_patch, psnsun_patch=photosyns_inst__psnsun_patch, psnsun_wc_patch=photosyns_inst__psnsun_wc_patch, psnsun_wj_patch=photosyns_inst__psnsun_wj_patch, psnsun_wp_patch=photosyns_inst__psnsun_wp_patch, psnsun_z_patch=photosyns_inst__psnsun_z_patch, qe_patch=photosyns_inst__qe_patch, rh_leaf_patch=photosyns_inst__rh_leaf_patch, rssha_patch=photosyns_inst__rssha_patch, rssha_z_patch=photosyns_inst__rssha_z_patch, rssun_patch=photosyns_inst__rssun_patch, rssun_z_patch=photosyns_inst__rssun_z_patch, theta_cj_patch=photosyns_inst__theta_cj_patch, tpu_z_phs_patch=photosyns_inst__tpu_z_phs_patch, vcmax_z_phs_patch=photosyns_inst__vcmax_z_phs_patch)
    soilstate_inst = _Record(bsw_col=soilstate_inst__bsw_col, hk_l_col=soilstate_inst__hk_l_col, hksat_col=soilstate_inst__hksat_col, k_soil_root_patch=soilstate_inst__k_soil_root_patch, root_conductance_patch=soilstate_inst__root_conductance_patch, rootfr_patch=soilstate_inst__rootfr_patch, smp_l_col=soilstate_inst__smp_l_col, soil_conductance_patch=soilstate_inst__soil_conductance_patch, sucsat_col=soilstate_inst__sucsat_col)
    solarabs_inst = _Record(parsha_z_patch=solarabs_inst__parsha_z_patch, parsun_z_patch=solarabs_inst__parsun_z_patch)
    surfalb_inst = _Record(nrad_patch=surfalb_inst__nrad_patch, tlai_z_patch=surfalb_inst__tlai_z_patch, vcmaxcintsha_patch=surfalb_inst__vcmaxcintsha_patch, vcmaxcintsun_patch=surfalb_inst__vcmaxcintsun_patch)
    import topounitdatatype_numpy as _topounitdatatype
    if not hasattr(getattr(_topounitdatatype, 'top_as', None), '__dict__'):
        _topounitdatatype.top_as = _Record()
    _topounitdatatype.top_as.pbot = top_as__pbot
    _topounitdatatype.top_as.rhobot = top_as__rhobot
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_es', None), '__dict__'):
        _vegetationdatatype.veg_es = _Record()
    _vegetationdatatype.veg_es.t_a10 = veg_es__t_a10
    _vegetationdatatype.veg_es.t_veg = veg_es__t_veg
    _vegetationdatatype.veg_es.thm = veg_es__thm
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_ns', None), '__dict__'):
        _vegetationdatatype.veg_ns = _Record()
    _vegetationdatatype.veg_ns.leafn = veg_ns__leafn
    _vegetationdatatype.veg_ns.leafn_storage = veg_ns__leafn_storage
    _vegetationdatatype.veg_ns.leafn_xfer = veg_ns__leafn_xfer
    import vegetationtype_numpy as _vegetationtype
    if not hasattr(getattr(_vegetationtype, 'veg_pp', None), '__dict__'):
        _vegetationtype.veg_pp = _Record()
    _vegetationtype.veg_pp.active = veg_pp__active
    _vegetationtype.veg_pp.column = veg_pp__column
    _vegetationtype.veg_pp.itype = veg_pp__itype
    _vegetationtype.veg_pp.topounit = veg_pp__topounit
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_ps', None), '__dict__'):
        _vegetationdatatype.veg_ps = _Record()
    _vegetationdatatype.veg_ps.leafp = veg_ps__leafp
    _vegetationdatatype.veg_ps.leafp_storage = veg_ps__leafp_storage
    _vegetationdatatype.veg_ps.leafp_xfer = veg_ps__leafp_xfer
    import vegetationpropertiestype_numpy as _vegetationpropertiestype
    if not hasattr(getattr(_vegetationpropertiestype, 'veg_vp', None), '__dict__'):
        _vegetationpropertiestype.veg_vp = _Record()
    _vegetationpropertiestype.veg_vp.act25 = veg_vp__act25
    _vegetationpropertiestype.veg_vp.bbbopt = veg_vp__bbbopt
    _vegetationpropertiestype.veg_vp.c3psn = veg_vp__c3psn
    _vegetationpropertiestype.veg_vp.cpha = veg_vp__cpha
    _vegetationpropertiestype.veg_vp.croot_stem = veg_vp__croot_stem
    _vegetationpropertiestype.veg_vp.flnr = veg_vp__flnr
    _vegetationpropertiestype.veg_vp.fnitr = veg_vp__fnitr
    _vegetationpropertiestype.veg_vp.fnr = veg_vp__fnr
    _vegetationpropertiestype.veg_vp.froot_leaf = veg_vp__froot_leaf
    _vegetationpropertiestype.veg_vp.i_vc = veg_vp__i_vc
    _vegetationpropertiestype.veg_vp.jmaxha = veg_vp__jmaxha
    _vegetationpropertiestype.veg_vp.jmaxhd = veg_vp__jmaxhd
    _vegetationpropertiestype.veg_vp.kcha = veg_vp__kcha
    _vegetationpropertiestype.veg_vp.koha = veg_vp__koha
    _vegetationpropertiestype.veg_vp.leafcn = veg_vp__leafcn
    _vegetationpropertiestype.veg_vp.lmrha = veg_vp__lmrha
    _vegetationpropertiestype.veg_vp.lmrhd = veg_vp__lmrhd
    _vegetationpropertiestype.veg_vp.lmrse = veg_vp__lmrse
    _vegetationpropertiestype.veg_vp.mbbopt = veg_vp__mbbopt
    _vegetationpropertiestype.veg_vp.qe = veg_vp__qe
    _vegetationpropertiestype.veg_vp.root_density = veg_vp__root_density
    _vegetationpropertiestype.veg_vp.root_radius = veg_vp__root_radius
    _vegetationpropertiestype.veg_vp.s_vc = veg_vp__s_vc
    _vegetationpropertiestype.veg_vp.slatop = veg_vp__slatop
    _vegetationpropertiestype.veg_vp.stem_leaf = veg_vp__stem_leaf
    _vegetationpropertiestype.veg_vp.theta_cj = veg_vp__theta_cj
    _vegetationpropertiestype.veg_vp.tpuha = veg_vp__tpuha
    _vegetationpropertiestype.veg_vp.tpuhd = veg_vp__tpuhd
    _vegetationpropertiestype.veg_vp.vcmaxha = veg_vp__vcmaxha
    _vegetationpropertiestype.veg_vp.vcmaxhd = veg_vp__vcmaxhd
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_wf', None), '__dict__'):
        _vegetationdatatype.veg_wf = _Record()
    _vegetationdatatype.veg_wf.qflx_tran_veg = veg_wf__qflx_tran_veg
    import vegetationdatatype_numpy as _vegetationdatatype
    if not hasattr(getattr(_vegetationdatatype, 'veg_ws', None), '__dict__'):
        _vegetationdatatype.veg_ws = _Record()
    _vegetationdatatype.veg_ws.fdry = veg_ws__fdry
    atm2lnd_inst = _Record()
    import allocationmod_numpy as _allocationmod
    _allocationmod.nu_com_leaf_physiology = allocationmod__nu_com_leaf_physiology
    import elm_varcon_numpy as _elm_varcon
    _elm_varcon.rgas = elm_varcon__rgas
    import elm_varcon_numpy as _elm_varcon
    _elm_varcon.rpi = elm_varcon__rpi
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbon_only = elm_varctl__carbon_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbonnitrogen_only = elm_varctl__carbonnitrogen_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.carbonphosphorus_only = elm_varctl__carbonphosphorus_only
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_c13 = elm_varctl__use_c13
    import elm_varctl_numpy as _elm_varctl
    _elm_varctl.use_cn = elm_varctl__use_cn
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.mxpft = elm_varpar__mxpft
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.mxpft_nc = elm_varpar__mxpft_nc
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.nlevgrnd = elm_varpar__nlevgrnd
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.nlevsno = elm_varpar__nlevsno
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.nlevsoi = elm_varpar__nlevsoi
    import elm_varpar_numpy as _elm_varpar
    _elm_varpar.numpft = elm_varpar__numpft
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np1 = pftvarcon__jmax_np1
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np2 = pftvarcon__jmax_np2
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.jmax_np3 = pftvarcon__jmax_np3
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.noveg = pftvarcon__noveg
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np1 = pftvarcon__vcmax_np1
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np2 = pftvarcon__vcmax_np2
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np3 = pftvarcon__vcmax_np3
    import pftvarcon_numpy as _pftvarcon
    _pftvarcon.vcmax_np4 = pftvarcon__vcmax_np4
    _out = photosynthesishydraulicstress(bounds=bounds, fn=fn, filterp=filterp, esat_tv=esat_tv, eair=eair, oair=oair, cair=cair, rb=rb, dayl_factor=dayl_factor, qsatl=qsatl, qaf=qaf, atm2lnd_inst=atm2lnd_inst, soilstate_inst=soilstate_inst, surfalb_inst=surfalb_inst, solarabs_inst=solarabs_inst, canopystate_inst=canopystate_inst, photosyns_inst=photosyns_inst, bsun=bsun, bsha=bsha, btran=btran)
    bsun_, bsha_, btran_, soilstate_inst_, canopystate_inst_, photosyns_inst_, = _out
    canopystate_inst__vegwp_patch = canopystate_inst.vegwp_patch
    photosyns_inst__ac_phs_patch = photosyns_inst.ac_phs_patch
    photosyns_inst__ag_phs_patch = photosyns_inst.ag_phs_patch
    photosyns_inst__aj_phs_patch = photosyns_inst.aj_phs_patch
    photosyns_inst__alphapsnsha_patch = photosyns_inst.alphapsnsha_patch
    photosyns_inst__alphapsnsun_patch = photosyns_inst.alphapsnsun_patch
    photosyns_inst__an_sha_patch = photosyns_inst.an_sha_patch
    photosyns_inst__an_sun_patch = photosyns_inst.an_sun_patch
    photosyns_inst__ap_phs_patch = photosyns_inst.ap_phs_patch
    photosyns_inst__bbb_patch = photosyns_inst.bbb_patch
    photosyns_inst__c3flag_patch = photosyns_inst.c3flag_patch
    photosyns_inst__cisha_z_patch = photosyns_inst.cisha_z_patch
    photosyns_inst__cisun_z_patch = photosyns_inst.cisun_z_patch
    photosyns_inst__cp_patch = photosyns_inst.cp_patch
    photosyns_inst__gb_mol_patch = photosyns_inst.gb_mol_patch
    photosyns_inst__gs_mol_sha_patch = photosyns_inst.gs_mol_sha_patch
    photosyns_inst__gs_mol_sun_patch = photosyns_inst.gs_mol_sun_patch
    photosyns_inst__kc_patch = photosyns_inst.kc_patch
    photosyns_inst__ko_patch = photosyns_inst.ko_patch
    photosyns_inst__kp_z_phs_patch = photosyns_inst.kp_z_phs_patch
    photosyns_inst__lmrsha_patch = photosyns_inst.lmrsha_patch
    photosyns_inst__lmrsha_z_patch = photosyns_inst.lmrsha_z_patch
    photosyns_inst__lmrsun_patch = photosyns_inst.lmrsun_patch
    photosyns_inst__lmrsun_z_patch = photosyns_inst.lmrsun_z_patch
    photosyns_inst__mbb_patch = photosyns_inst.mbb_patch
    photosyns_inst__psnsha_patch = photosyns_inst.psnsha_patch
    photosyns_inst__psnsha_wc_patch = photosyns_inst.psnsha_wc_patch
    photosyns_inst__psnsha_wj_patch = photosyns_inst.psnsha_wj_patch
    photosyns_inst__psnsha_wp_patch = photosyns_inst.psnsha_wp_patch
    photosyns_inst__psnsha_z_patch = photosyns_inst.psnsha_z_patch
    photosyns_inst__psnsun_patch = photosyns_inst.psnsun_patch
    photosyns_inst__psnsun_wc_patch = photosyns_inst.psnsun_wc_patch
    photosyns_inst__psnsun_wj_patch = photosyns_inst.psnsun_wj_patch
    photosyns_inst__psnsun_wp_patch = photosyns_inst.psnsun_wp_patch
    photosyns_inst__psnsun_z_patch = photosyns_inst.psnsun_z_patch
    photosyns_inst__qe_patch = photosyns_inst.qe_patch
    photosyns_inst__rssha_patch = photosyns_inst.rssha_patch
    photosyns_inst__rssha_z_patch = photosyns_inst.rssha_z_patch
    photosyns_inst__rssun_patch = photosyns_inst.rssun_patch
    photosyns_inst__rssun_z_patch = photosyns_inst.rssun_z_patch
    photosyns_inst__theta_cj_patch = photosyns_inst.theta_cj_patch
    photosyns_inst__tpu_z_phs_patch = photosyns_inst.tpu_z_phs_patch
    photosyns_inst__vcmax_z_phs_patch = photosyns_inst.vcmax_z_phs_patch
    soilstate_inst__k_soil_root_patch = soilstate_inst.k_soil_root_patch
    soilstate_inst__root_conductance_patch = soilstate_inst.root_conductance_patch
    soilstate_inst__soil_conductance_patch = soilstate_inst.soil_conductance_patch
    return bsun_, bsha_, btran_, canopystate_inst__vegwp_patch, photosyns_inst__ac_phs_patch, photosyns_inst__ag_phs_patch, photosyns_inst__aj_phs_patch, photosyns_inst__alphapsnsha_patch, photosyns_inst__alphapsnsun_patch, photosyns_inst__an_sha_patch, photosyns_inst__an_sun_patch, photosyns_inst__ap_phs_patch, photosyns_inst__bbb_patch, photosyns_inst__c3flag_patch, photosyns_inst__cisha_z_patch, photosyns_inst__cisun_z_patch, photosyns_inst__cp_patch, photosyns_inst__gb_mol_patch, photosyns_inst__gs_mol_sha_patch, photosyns_inst__gs_mol_sun_patch, photosyns_inst__kc_patch, photosyns_inst__ko_patch, photosyns_inst__kp_z_phs_patch, photosyns_inst__lmrsha_patch, photosyns_inst__lmrsha_z_patch, photosyns_inst__lmrsun_patch, photosyns_inst__lmrsun_z_patch, photosyns_inst__mbb_patch, photosyns_inst__psnsha_patch, photosyns_inst__psnsha_wc_patch, photosyns_inst__psnsha_wj_patch, photosyns_inst__psnsha_wp_patch, photosyns_inst__psnsha_z_patch, photosyns_inst__psnsun_patch, photosyns_inst__psnsun_wc_patch, photosyns_inst__psnsun_wj_patch, photosyns_inst__psnsun_wp_patch, photosyns_inst__psnsun_z_patch, photosyns_inst__qe_patch, photosyns_inst__rssha_patch, photosyns_inst__rssha_z_patch, photosyns_inst__rssun_patch, photosyns_inst__rssun_z_patch, photosyns_inst__theta_cj_patch, photosyns_inst__tpu_z_phs_patch, photosyns_inst__vcmax_z_phs_patch, soilstate_inst__k_soil_root_patch, soilstate_inst__root_conductance_patch, soilstate_inst__soil_conductance_patch, veg_wf__qflx_tran_veg

_SIGNATURES.update({
    'photosynthesis_flat': {'kind': 'subroutine', 'args': [{'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'esat_tv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'eair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'rb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'btran', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'dayl_factor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'phase', 'dtype': 'str', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'canopystate_vars__laisha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'canopystate_vars__laisun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'paramsshareinst__q10_mr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'photosyns_vars__ac_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ag_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__aj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__an_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__ap_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__bbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c3flag_patch', 'dtype': 'bool', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__cisha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__cisun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__cp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__gb_mol_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__gs_mol_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__kc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__ko_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__kp_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__lmrsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__lmrsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__lmrsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__lmrsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__mbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__qe_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rh_leaf_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__rssun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rssun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__theta_cj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__tpu_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__vcmax25_top_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__vcmax_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__parsha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__parsun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_vars__nrad_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_vars__tlai_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_vars__vcmaxcintsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_vars__vcmaxcintsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_a10', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_veg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__thm', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__active', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_vp__act25', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__bbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__c3psn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__cpha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__flnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnitr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__i_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__kcha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__koha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__leafcn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrse', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__mbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__qe', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__s_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__slatop', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__theta_cj', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'allocationmod__nu_com_leaf_physiology', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rgas', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbon_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonnitrogen_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonphosphorus_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c13', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_cn', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__numpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__noveg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__vcmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}], 'result': None, 'result_dtype': None},
    'photosynthesistotal_flat': {'kind': 'subroutine', 'args': [{'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'canopystate_vars__laisha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_vars__laisun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'cnstate_vars__rc14_atm_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__c14_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__fpsn_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wc_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wj_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsha_wp_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wc_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wj_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__psnsun_wp_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_canair_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__rc13_psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pc13o2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pco2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__po2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'elm_varctl__use_c13', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c14', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_cn', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_fates', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
    'fractionation_flat': {'kind': 'subroutine', 'args': [{'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'phase', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'cnstate_vars__downreg_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__an_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_vars__gb_mol_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_vars__gs_mol_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__parsha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_vars__parsun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_vars__nrad_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pco2bot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__gridcell', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_vp__c3psn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'elm_varpar__numpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}], 'result': None, 'result_dtype': None},
    'photosynthesishydraulicstress_flat': {'kind': 'subroutine', 'args': [{'name': 'fn', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'filterp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'fn'}]}, {'name': 'esat_tv', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'eair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'oair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'cair', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'rb', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'bsun', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'bsha', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'btran', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'dayl_factor', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'qsatl', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'qaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'np_', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'bounds__begp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'bounds__endp', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'canopystate_inst__elai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__esai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__htop_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__laisha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__laisha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'canopystate_inst__laisun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__laisun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'canopystate_inst__tlai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__tsai_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'canopystate_inst__vegwp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '4'}]}, {'name': 'col_pp__dz', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_pp__z', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '((elm_varpar__nlevgrnd)) - ((-elm_varpar__nlevsno+1)) + 1'}]}, {'name': 'col_wf__qflx_rootsoi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'params_inst__ck', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'params_inst__kmax', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'params_inst__krmax', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft)) - (0) + 1'}]}, {'name': 'params_inst__psi50', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft_nc)) - (0) + 1'}, {'lb': '1', 'ub': '4'}]}, {'name': 'paramsshareinst__q10_mr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': []}, {'name': 'photosyns_inst__ac_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__ag_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__aj_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__alphapsnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__alphapsnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__an_sha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__an_sun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__ap_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__bbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__c3flag_patch', 'dtype': 'bool', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__cisha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__cisun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__cp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__gb_mol_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__gs_mol_sha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__gs_mol_sun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__kc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__ko_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__kp_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__lmrsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__lmrsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__lmrsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__lmrsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__mbb_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsha_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsha_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsha_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__psnsun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsun_wc_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsun_wj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsun_wp_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__psnsun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__qe_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__rh_leaf_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__rssha_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__rssha_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__rssun_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__rssun_z_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__theta_cj_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'photosyns_inst__tpu_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'photosyns_inst__vcmax_z_phs_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '2'}, {'lb': '1', 'ub': '1'}]}, {'name': 'soilstate_inst__bsw_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_inst__hk_l_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_inst__hksat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_inst__k_soil_root_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_inst__root_conductance_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_inst__rootfr_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_inst__smp_l_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'soilstate_inst__soil_conductance_patch', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevsoi)'}]}, {'name': 'soilstate_inst__sucsat_col', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '(elm_varpar__nlevgrnd)'}]}, {'name': 'solarabs_inst__parsha_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'solarabs_inst__parsun_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_inst__nrad_patch', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_inst__tlai_z_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}, {'lb': '1', 'ub': '1'}]}, {'name': 'surfalb_inst__vcmaxcintsha_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'surfalb_inst__vcmaxcintsun_patch', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__pbot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'top_as__rhobot', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_a10', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__t_veg', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_es__thm', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ns__leafn_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__active', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__column', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__itype', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_pp__topounit', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_storage', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ps__leafp_xfer', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_vp__act25', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__bbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__c3psn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__cpha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__croot_stem', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__flnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnitr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__fnr', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__froot_leaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__i_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__jmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__kcha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__koha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__leafcn', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__lmrse', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__mbbopt', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__qe', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__root_density', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__root_radius', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__s_vc', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__slatop', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__stem_leaf', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__theta_cj', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__tpuhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxha', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_vp__vcmaxhd', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__numpft)) - (0) + 1'}]}, {'name': 'veg_wf__qflx_tran_veg', 'dtype': 'float64', 'intent': 'INOUT', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'veg_ws__fdry', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': 'np_'}]}, {'name': 'allocationmod__nu_com_leaf_physiology', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rgas', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varcon__rpi', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbon_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonnitrogen_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__carbonphosphorus_only', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_c13', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varctl__use_cn', 'dtype': 'bool', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__mxpft_nc', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevgrnd', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsno', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__nlevsoi', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'elm_varpar__numpft', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__jmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__noveg', 'dtype': 'int32', 'intent': 'IN', 'optional': False, 'dims': None}, {'name': 'pftvarcon__vcmax_np1', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np2', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np3', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}, {'name': 'pftvarcon__vcmax_np4', 'dtype': 'float64', 'intent': 'IN', 'optional': False, 'dims': [{'lb': '1', 'ub': '((elm_varpar__mxpft) - (0) + 1)'}]}], 'result': None, 'result_dtype': None},
})
