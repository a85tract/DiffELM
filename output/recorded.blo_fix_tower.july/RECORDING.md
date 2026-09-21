case: /Users/yueqichen/agent/e3sm/cases/us_blo_fix_tower_uniformroots
run: /Users/yueqichen/agent/e3sm/scratch/us_blo_fix_tower_uniformroots/run
compiler: gnu
E3SM: e508436e45
calls per probe: 1488
subprograms: ['canopyfluxes', 'canopyhydrology', 'elm_drv_patch2col', 'hydrologydrainage', 'hydrologynodrainage', 'soilfluxes', 'soiltemperature']
window: get_nstep() in [87601, 89088]
probed sites: {'canopyhydrology': 1, 'canopyfluxes': 1, 'soiltemperature': 1, 'soilfluxes': 1, 'elm_drv_patch2col': 1, 'hydrologynodrainage': 1, 'hydrologydrainage': 2}
SourceMods: ['recast_recorder.F90', 'elm_driver.F90']
