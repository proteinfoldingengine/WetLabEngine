"""Independent matrix-formula audit of original weak_ray.py; NOT a stock import.
All Haar histories integrated with equal base-measure weights via seeded scrambled Sobol.
Exact theorem is independent of numerical quadrature. No new native caller inferred.
"""
import json, math, numpy as np
from scipy.special import ndtri
from scipy.stats import qmc
from scipy.integrate import quad
import sympy as s

T=np.array([[1/np.sqrt(2),0],[0,1/np.sqrt(3)],[-.5,-1/3]])
D=T.T@T
w,U=np.linalg.eigh(D); R=T@((U*w**(-.5))@U.T)
chi=np.sqrt([3,2,6])/np.sqrt(11)
assert np.linalg.norm(R.T@R-np.eye(2))<1e-14
assert np.linalg.norm(R@R.T-(np.eye(3)-np.outer(chi,chi)))<1e-14
# Phase-pair diagnostic of PR349. Opposite Pauli-Y states in raw loss coordinates.
Y=np.array([[0,-1j],[1j,0]]); Delta=R@Y@R.T
assert np.linalg.norm(Delta.diagonal())<1e-14
# Exact all-outcome first moment of Haar weak instrument, and determinant factor.
t=s.symbols('t',real=True)
g_exact=s.integrate(2*t*s.sqrt(s.Rational(1,2)*(s.Rational(1,2)+s.Rational(3,2)*t)),(t,0,1))
assert g_exact==s.Rational(116,135)
print('Raw loss encoding verified; exact concurrence factor',g_exact,flush=True)

def matrices(Npow,n,d,seed):
    # Independent complex standard-normal directions, Sobol base measure.
    z=ndtri(np.clip(qmc.Sobol(2*d*n,scramble=True,seed=seed).random_base2(Npow),1e-15,1-1e-15)).reshape(-1,n,d,2)
    q=z[...,0]+1j*z[...,1]; q/=np.linalg.norm(q,axis=-1,keepdims=True)
    return q

def stats(q,eta,R):
    N,n,d=q.shape; a=math.sqrt(1+(d-1)*eta); b=math.sqrt(1-eta)
    A=np.broadcast_to(R.astype(complex),(N,d,2)).copy(); p=[]; actual=[]
    for k in range(n):
        v=q[:,k]; z=np.einsum('ni,nij->nj',v.conj(),A); A=b*A+(a-b)*v[:,:,None]*z[:,None,:]
        H=A.conj().transpose(0,2,1)@A
        # H=h I+r·sigma. Exact resolved CP inverse success = smallest eigenvalue.
        h=(H[:,0,0].real+H[:,1,1].real)/2
        r=np.stack((H[:,0,1].real,-H[:,0,1].imag,(H[:,0,0].real-H[:,1,1].real)/2),axis=-1)
        rn=np.linalg.norm(r,axis=-1); lo=h-rn; hi=h+rn
        assert lo.min()>-1e-10
        assert np.min(lo)>0 if eta<1 else True
        # A fixed, mathematical diagnostic Y-direction, all histories included.
        # Finite quadrature averages need not satisfy rotational symmetry exactly.
        tv=np.mean(np.abs(r[:,1])); tv_iso=.5*np.mean(rn)
        C=np.mean(np.sqrt(np.maximum(0,lo*hi)))
        p.append([np.mean(lo),tv,tv_iso,C,np.mean(h),np.mean(np.abs(r[:,0])),np.mean(np.abs(r[:,2]))])
        # Exact direct branch check using independent full-matrix multiplication for a subsample.
        if k==0:
            for j in range(min(N,32)):
                Q=np.outer(v[j],v[j].conj()); K=b*np.eye(d)+(a-b)*Q
                np.testing.assert_allclose(A[j],K@R,atol=2e-14)
                np.testing.assert_allclose(H[j],R.conj().T@((1-eta)*np.eye(d)+d*eta*Q)@R,atol=2e-14)
            actual.append(32)
    return np.array(p)

rows=[]; maxrank=0
for d in (3,4,5):
    # Actual PR348 plane for d3; independent higher-dimensional embedding controls.
    r=R if d==3 else np.eye(d)[:,:2]
    for eta in (.25,.5,.8):
        b=1-eta
        gam=quad(lambda t:(d-1)*(d-2)*t*(1-t)**(d-3)*math.sqrt(b*(b+d*eta*t)),0,1,epsabs=1e-13)[0]
        assert gam<=math.sqrt(1-eta**2)+1e-12
        draws=[]
        for seed in (350,351,352,353):
            draws.append(stats(matrices(15,4,d,seed),eta,r))
        v=np.array(draws); m=v.mean(0); spread=v.std(0,ddof=1)
        for i in range(4):
            n=i+1; prec,tv,tvis,G,h,tvx,tvz=m[i]; predicted=gam**n
            assert abs(h-1)<.014
            assert abs(tv-(1-prec)/2)<.014
            assert abs(tvis-(h-prec)/2)<2e-14 # algebraic identity independent of sampling
            assert abs(G-predicted)<.014
            assert prec>=b**n-.014 and prec<=predicted+.014
            if n==1: assert abs(prec-b)<1e-12 and abs(tv-eta/2)<.002
            rows.append(dict(d=d,eta=eta,n=n,p_recovery=float(prec),tv_y=float(tv),tv_x=float(tvx),tv_z=float(tvz),tv_isotropic_from_radius=float(tvis),G=float(G),G_exact=float(predicted),trace_mean=float(h),unread_TD=float((1-(math.sqrt(1+(d-1)*eta)-math.sqrt(1-eta))**2/(d+1))**n),scramble_std=spread[i].tolist()))
# Additional exact contraction and rank claims are analytic, not extrapolated from finite checks.
result={'scope':'Independent reconstruction from inspected weak-ray formula; source transcription hash did not match and was not executed. PR348/349 raw normalized loss isometry reconstructed from original loss rows. No live caller, actual event selector, or physical decoder derived.','rows':rows,'seeded_scrambles':4,'samples_per_scramble':32768,'total_histories':3*3*4*32768,'histories_depth':4,'exact_d3_eta_half_gamma':'116/135','exact_first_step_relation':'p_recovery + 2 TV = 1','all_depth_relation':'p_recovery(n) + 2 TV(n) = 1 by U(2) invariance of full Haar-history law','independent_full_matrix_first_step_comparisons':3*3*4*32*2,'note':'QMC rows are estimates with across-scramble sample standard deviation; not exact finite equality claims or physical trials.'}
with open('result.json','w') as f: json.dump(result,f,indent=2)
for x in rows:
    if x['d']==3 and x['eta']==.5:print(x,flush=True)
print('PASS',flush=True)
