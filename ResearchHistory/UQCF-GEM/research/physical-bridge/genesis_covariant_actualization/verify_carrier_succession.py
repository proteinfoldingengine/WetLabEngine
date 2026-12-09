#!/usr/bin/env python3
import json, math, numpy as np
from carrier_succession import *

def r(x): return float(f"{x:.12g}")

d=7; hs=[holonomy(d,j) for j in range(3)]; ps=[profile(d,j) for j in (1,2,3)]
q,Q=continuation_weights(d)
comm=max(np.linalg.norm(a@b-b@a) for j,a in enumerate(hs) for b in hs[j+1:])
access=max(np.linalg.norm(hs[0]@p-p@hs[0]) for p in triad(d,1))
e=np.eye(5); rho=proj(e[:,1]); empty=float(np.trace(residual(5,1)@pinch(holonomy(5,0),rho)).real)
assert comm<1e-10 and access<1e-10 and abs(empty)<1e-10
out={"status":"PASS","dimension":d,"closures":3,"angle":r(math.pi/12),
 "commutant_dimensions":[commutant_dim(hs[:j]) for j in (1,2,3)],
 "active_dimensions":[x["active"] for x in ps],"algebra_dimensions":[x["algebra"] for x in ps],
 "center_dimensions":[x["center"] for x in ps],"scalar_sectors":[x["scalars"] for x in ps],
 "conditional_weights":[r(x) for x in q],"cumulative_weights":[r(x) for x in Q],
 "minimum_d_for_two_records_plus_qutrit":min_dimension(2,True),
 "holonomy_commutator_max":r(comm),"next_cycle_access_error":r(access),
 "empty_carrier_weight_after_pinching":r(empty)}
print(json.dumps(out,indent=2,sort_keys=True))
