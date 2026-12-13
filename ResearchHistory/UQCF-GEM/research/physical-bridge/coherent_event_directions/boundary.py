"""Check the angular bound and integrate the excluded region under the actual weak law."""
import json
import numpy as np
from scipy.integrate import quad
from closed_process_selection import branch_update
from weak_ray import branch_update as weak_update, projector
eye=np.eye(3)
raw_normal=np.sqrt([3,2,6])/np.sqrt(11)
raw=(eye-np.outer(raw_normal,raw_normal))/2
_,rho=branch_update(raw.astype(complex),0)
rho=np.asarray(rho,dtype=complex)
for second in (1,2):
    _,post=branch_update(rho,second)
    post=np.asarray(post,dtype=complex)
    assert np.linalg.matrix_rank(post,tol=1e-10)==1
    _,after=weak_update(post,projector([1,1,1]),.5)
    assert np.linalg.matrix_rank(after,tol=1e-10)==1

rows={}
worst=0
for pulses in [1,2,5,10,50,100]:
    t=np.sin(np.pi/(4*pulses))**2
    # Integrate physical densities from their stock Kraus definition, averaging
    # over a circle and the independent relative phases in the old x,v plane.
    def marginal(s):
        mean=0
        for w,wt in zip([.211324865405187,.788675134594813],[.5,.5]):
            for phase in [1,-1,1j,-1j]:
                q=np.sqrt([(1-s)*w,(1-s)*(1-w),s])*[1,phase,1]
                # cancel the other off-diagonal entries if a different prior is used
                for flip in [1,-1]:
                    actual=q.copy()
                    actual[2]*=flip
                    density,_=weak_update(rho,projector(actual),.5)
                    mean+=wt*density/8
        return 2*(1-s)*mean
    integral,_=quad(marginal,0,t,epsabs=1e-12)
    expected=(55*t-26*t*t-t**3)/28
    worst=max(worst,abs(integral-expected))
    assert abs(integral-expected)<1e-12
    rows[pulses]=float(expected)
print(json.dumps({'minimum_pulses_at_amplitude_0.01':int(np.ceil(np.pi/(4*np.arcsin(.01)))),
    'excluded_primary_mass_lower_bounds':rows,'quadrature_error':worst,'sharp_then_distinct_sharp_rank':1},indent=2))
