"""Fortran side only: prior and posterior veg_ws__h2ocan and the two canopy fluxes, per recorded CanopyFluxes call.

    python tools/h2ocan_scan.py [output/recorded.blo_gswp3.july]

Reads the recorder dumps as text; no engine, no JAX. Written for RecastEngine-Pro #81: on a dry canopy the
update max(0, h2ocan + (qflx_tran_veg - qflx_evap_veg)*dtime) leaves a rounding residue of two equal 1e-3 terms.
"""
import glob, re, sys
import numpy as np
recording = sys.argv[1] if len(sys.argv) > 1 else "output/recorded.blo_gswp3.july"
files = sorted(glob.glob(f"{recording}/dumps/fortran_canopyfluxesmod/canopyfluxes_flat_*.txt"))
want = {'veg_ws__h2ocan', 'veg_wf__qflx_tran_veg', 'veg_wf__qflx_evap_veg', 'dtime', 'timeinfomod__dtime_mod'}
rows = []
for f in files:
    vals = {}
    with open(f) as fh:
        lines = fh.read().split('\n')
    i = 0
    while i < len(lines):
        m = re.match(r'# (INPUT|OUTPUT): (\S+?)(?:\((\d+)\))?$', lines[i])
        if m:
            kind, name, n = m.group(1), m.group(2), m.group(3)
            n = int(n) if n else 1
            if any(w in name for w in ('h2ocan', 'qflx_tran_veg', 'qflx_evap_veg', 'dtime')):
                arr = np.array([float(x) for x in lines[i+1:i+1+n]])
                vals[(kind, name)] = arr
            i += 1 + n
        else:
            i += 1
    rows.append((f.rsplit('_', 1)[1][:4], vals))
keys = sorted({k for _, v in rows for k in v})
print('keys:', keys)
p = 1  # the one real patch (filter -> patch 2 -> index 1)
prior = np.array([v[('INPUT', 'veg_ws__h2ocan')][p] for _, v in rows])
post = np.array([v[('OUTPUT', 'veg_ws__h2ocan')][p] for _, v in rows])
tran = np.array([v[k][p] for _, v in rows for k in [next(k for k in v if 'qflx_tran_veg' in k[1] and k[0]=='OUTPUT')]])
evap = np.array([v[k][p] for _, v in rows for k in [next(k for k in v if 'qflx_evap_veg' in k[1] and k[0]=='OUTPUT')]])
dt = 1800.0
print('steps', len(rows))
print('prior==0', int((prior == 0).sum()), ' post==0', int((post == 0).sum()))
resid = (post > 0) & (post < 1e-12)
print('post in (0,1e-12):', int(resid.sum()), ' values:', np.unique(np.round(np.log10(post[resid]))) if resid.any() else '')
print('prior at those steps: ==0', int((prior[resid]==0).sum()), ' in (0,1e-12)', int(((prior[resid]>0)&(prior[resid]<1e-12)).sum()), ' >1e-12', int((prior[resid]>1e-12).sum()))
tiny_prior = (prior > 0) & (prior < 1e-12)
print('prior in (0,1e-12):', int(tiny_prior.sum()), ' of those post==0:', int((post[tiny_prior]==0).sum()), ' post tiny:', int(((post[tiny_prior]>0)&(post[tiny_prior]<1e-12)).sum()))
both_tiny = (prior < 1e-12) & (post < 1e-12)
print('steps where prior and post both < 1e-12 (dry canopy):', int(both_tiny.sum()))
print('|flux*dt| where post is a residue: min %.3e median %.3e max %.3e' % (np.abs((tran-evap)*dt)[resid].min(), np.median(np.abs((tran-evap)*dt)[resid]), np.abs((tran-evap)*dt)[resid].max()))
print('h2ocan when wet: max %.3e  count > 1e-12: %d' % (post.max(), int((post > 1e-12).sum())))
# a few example steps
idx = np.flatnonzero(resid)[:6]
for i in idx: print(f'  call {i+1}: prior={prior[i]!r} post={post[i]!r} tran*dt={tran[i]*dt:.3e} evap*dt={evap[i]*dt:.3e}')
# the #84 test: post < 1e-3 * prior ?
print('#84 rule fires (post < 1e-3*prior) on', int((post < 1e-3*prior).sum()), 'steps; of the residue steps:', int((post[resid] < 1e-3*prior[resid]).sum()))
