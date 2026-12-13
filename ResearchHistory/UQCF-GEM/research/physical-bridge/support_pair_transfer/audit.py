"""Test two support-equivalent weak branches and the induced coarse instrument.
Uses unchanged hash-verified original helpers. Grouping by support is diagnostic.
"""
import hashlib, json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import numpy as np
pins={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','subspace_holonomy.py':'b98ed71c7faa01a501c6de62b269d4b5ff2645c5'}
for name,pin in pins.items():
    data=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==pin
import weak_ray as W
import subspace_holonomy as G
rng=np.random.default_rng(351352)
counts=Counter(); errors={}
def ck(name,a,b,tol=2e-9):
    e=float(np.linalg.norm(np.asarray(a)-np.asarray(b)))
    counts[name]+=1; errors[name]=max(errors.get(name,0),e)
    assert e<tol,(name,e)
def adj(x):return x.conj().T
def tr(x):return float(np.trace(x).real)
def td(x):return float(np.abs(np.linalg.eigvalsh((x+adj(x))/2)).sum()/2)
def support(x):
    u,s,_=np.linalg.svd(x,full_matrices=False);u=u[:,s>1e-10];return u@adj(u)
T=np.array([[1/np.sqrt(2),0],[0,1/np.sqrt(3)],[-.5,-1/3]])
D=T.T@T; ew,ev=np.linalg.eigh(D);R=T@(ev@np.diag(ew**-.5)@ev.T)
chi=np.sqrt([3,2,6])/np.sqrt(11)
ck('raw_loss_embedding',R@R.T,np.eye(3)-np.outer(chi,chi))
Y=np.array([[0,-1j],[1j,0]])
focus={}
# For d=3 use the original loss plane; for d>3 use simultaneously rotated coordinate planes.
for d in (3,4,5):
  base=R if d==3 else np.eye(d)[:,:2]
  for frame in range(6):
    if frame: U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    else: U=np.eye(d)
    E=U@base; S=E@adj(E); I=np.eye(d); E0=E
    for eta in (.2,.5,.8):
      B=1-eta; g=np.sqrt((1+(d-1)*eta)/B)-1
      for case,t in enumerate((.06,.12,.2,.47,.72,.91)):
        # Random orientation on the actual active plane, fixed focus frame at eta=.5,t=.2.
        Z=np.eye(2) if frame==0 and case==2 else np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        F0=E@Z;u=F0[:,0];l=F0[:,1]
        v=(I-S)@(rng.normal(size=d)+1j*rng.normal(size=d));v/=np.linalg.norm(v)
        if abs(1-(g+2)*t)<1e-7: continue
        t2=(1-t)/(1+(g*g+2*g)*t)
        def tilt(t):return g*g*t*(1-t)/(1+g*t)**2
        def derivative(t):return g*g*(1-(g+2)*t)/(1+g*t)**3
        def weight(t):return t*(1-t)**(d-3)/abs(derivative(t))
        w=np.array([weight(t),weight(t2)]); w=w/w.sum()
        A=[]; P=[]; H=[]; Q=[]; a=[]
        for j in (t,t2):
          q=np.sqrt(j)*u+np.sqrt(1-j)*v; Q.append(W.projector(q));k=W.kraus(Q[-1],eta);counts['stock_kraus_calls']+=1
          A.append(k@F0);P.append(support(A[-1]));a.append(B+d*eta*j)
        ck('support_collision',P[0],P[1]);ck('tilt_collision',tilt(t),tilt(t2))
        assert abs(t-t2)>1e-8 and td(Q[0]-Q[1])>1e-8
        # Existing direct rotation is exactly polar transport on the old support.
        V=G.direct_rotation(S,P[0]);counts['stock_rotation_calls']+=1
        ck('rotation_intertwines',V@S@adj(V),P[0]);ck('rotation_unitarity',adj(V)@V,I)
        extracted=S-S@P[0]@S;extracted/=tr(extracted)
        ck('extracted_line',extracted,W.projector(u))
        C=G.intersection_projector(S,P[0]);counts['stock_intersection_calls']+=1
        ck('intersection_line',C,W.projector(l))
        for i in range(2):
          H.append(adj(A[i])@A[i]);expected=np.diag([np.sqrt(a[i]),np.sqrt(B)])
          ck('gram',H[-1],expected@expected)
          ck('direct_rotation_polar',A[i],V@F0@expected)
          rho=F0@np.diag([.63,.37])@adj(F0)
          z,out=W.branch_update(rho,Q[i],eta);counts['stock_branch_calls']+=1
          ck('stock_selected_state',z*out,A[i]@np.diag([.63,.37])@adj(A[i]))
        # Disintegrated instrument relative to the induced support base measure.
        # Pull back only as analysis, not a new physical inverse call.
        abar=w@np.array(a);cbar=np.sqrt(B)*(w@np.sqrt(a));kappa=cbar/np.sqrt(abar*B)
        assert 0<kappa<1 and cbar>0
        # Validate entire CP map, including off-diagonal matrix units.
        AF=[adj(F0)@adj(V)@a0 for a0 in A]
        choi=sum(w[i]*np.outer(AF[i].reshape(-1),AF[i].reshape(-1).conj()) for i in range(2))
        assert np.linalg.matrix_rank(choi,tol=1e-10)==2
        counts['rank_two_coarse_choi']+=1
        for i in range(2):
          for j in range(2):
            x=np.zeros((2,2),complex);x[i,j]=1
            actual=sum(w[k]*AF[k]@x@adj(AF[k]) for k in range(2))
            expected=x*np.array([[abar,cbar],[cbar,B]])
            ck('coarse_cp_matrix_units',actual,expected)
        # Full-rank phase partners: equal probabilities for this u, different output.
        r=.8;plus=(np.eye(2)+r*Y)/2;minus=(np.eye(2)-r*Y)/2
        X=sum(w[j]*A[j]@plus@adj(A[j]) for j in range(2)); Zout=sum(w[j]*A[j]@minus@adj(A[j]) for j in range(2))
        ck('phase_weight_equal',tr(X),tr(Zout));p=tr(X)
        ck('coarse_phase_trace_distance',td(X/p-Zout/p),2*r*cbar/(abar+B))
        ck('coarse_full_rank_support',support(X),P[0]);ck('coarse_full_rank_support',support(Zout),P[0])
        # Next invocation on actual coarse state, without prior Q. One sample is a matrix check,
        # full next-ray TV follows analytically, not inferred from the sample.
        q=W.projector(rng.normal(size=d)+1j*rng.normal(size=d));zn,yn=W.branch_update(X/p,q,eta);zm,ym=W.branch_update(Zout/p,q,eta)
        counts['stock_branch_calls']+=2
        ck('next_density_difference',zn-zm,d*eta*tr(q@(X/p-Zout/p)))
        assert td(yn-ym)>0
        counts['positive_continuations']+=1
        if d==3 and eta==.5 and frame==0 and case==2:
          focus=dict(t=[t,t2],tilt_squared=tilt(t),base_weights=w.tolist(),filter_eigenvalues=[a[0],a[1]],mean_a=abar,coherence_multiplier=cbar,extra_dephasing=kappa,conditional_phase_distance=td(X/p-Zout/p),next_law_tv=eta*td(X/p-Zout/p)/2,normalized_input_phase_distance=r,common_support_error=float(np.linalg.norm(P[0]-P[1])))
# Explicit numerical degeneracy controls; no support movement means no oriented read.
E=R;S=E@adj(E)
for Q in (W.projector(R[:,0]),W.projector(chi)):
    for eta in (0.,.5,.8):
        k=W.kraus(Q,eta);counts['stock_kraus_calls']+=1;ck('no_motion_endpoint',support(k@E),S)
# d2: full carrier support never moves under invertible weak updates.
for eta in (.2,.5,.8):
    k=W.kraus(W.projector([1,1j]),eta);counts['stock_kraus_calls']+=1;ck('d2_no_support_motion',support(k),np.eye(2))
result={'scope':'Hash-verified stock weak-ray and direct rotation helpers; reconstructed PR348 loss plane, not upstream writer reenactment. Two-ray same-support coarsening is mathematical, not a native support measurement, retained record, alignment, coupling or caller. No exact recovery operation implemented; rank/CP proof in report.','pins':pins,'counts':dict(counts),'max_errors':errors,'focus':focus}
print(json.dumps(result,indent=2,sort_keys=True))
