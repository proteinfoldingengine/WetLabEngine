"""Exact support-frontier formulas and finite checks of algebra growth.
Archived weak-ray and subspace helpers are imported only after byte verification.
The weak calls, rays and retention of support histories are supplied diagnostics.
"""
import hashlib,json,math
from pathlib import Path
from collections import Counter
import numpy as np
pins={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','subspace_holonomy.py':'b98ed71c7faa01a501c6de62b269d4b5ff2645c5'}
for name,pin in pins.items():
    data=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==pin
import weak_ray as W
import subspace_holonomy as G
rng=np.random.default_rng(352353)
counts=Counter(); errors={}; focus={}
def adj(a):return a.conj().T
def ck(name,a,b,tol=2e-9):
    e=float(np.linalg.norm(np.asarray(a)-np.asarray(b)));counts[name]+=1;errors[name]=max(errors.get(name,0),e);assert e<tol,(name,e,a,b)
def unitary(d):return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
def support(a):
    u,s,_=np.linalg.svd(a,full_matrices=False);u=u[:,s>1e-10];return u@adj(u)
def rank(a,tol=1e-8):return int(np.linalg.matrix_rank(a,tol))
def commutant_dim(ps):
    d=len(ps[0]);I=np.eye(d);M=np.vstack([np.kron(I,p)-np.kron(p.T,I) for p in ps]);return d*d-rank(M)
def algebra_dim(ps):
    # Independent closure using orthonormal Hilbert-Schmidt vectors.
    d=len(ps[0]);basis=[]
    def append(x):
        v=x.reshape(-1).astype(complex)
        for _ in range(2):
            for u in basis:v-=np.vdot(u,v)*u
        n=np.linalg.norm(v)
        if n>1e-9:basis.append(v/n);return True
        return False
    append(np.eye(d))
    for p in ps:append(p)
    i=0
    while i<len(basis):
        x=basis[i].reshape(d,d)
        for p in ps:append(x@p)
        i+=1
    return len(basis)
def step(E,q,eta,rho=None):
    Q=W.projector(q);K=W.kraus(Q,eta);counts['stock_kraus_calls']+=1
    if rho is None:rho=E@np.diag([.63,.37])@adj(E)
    z,out=W.branch_update(rho,Q,eta);counts['stock_branch_calls']+=1
    ck('stock_state_update',z*out,K@rho@adj(K))
    assert z>=1-eta-1e-12 and z<=1+(len(E)-1)*eta+1e-12
    return np.linalg.qr(K@E)[0][:,:2],out
T=np.array([[1/np.sqrt(2),0],[0,1/np.sqrt(3)],[-.5,-1/3]])
ew,ev=np.linalg.eigh(T.T@T);R=T@(ev@np.diag(ew**-.5)@ev.T)
ck('actual_loss_plane',R@R.T,np.eye(3)-np.outer(np.sqrt([3,2,6])/np.sqrt(11),np.sqrt([3,2,6])/np.sqrt(11)))
# Exact inverse construction: two preimages for every strictly interior tilt.
for d in range(3,8):
    for frame in range(8):
        E=(R if d==3 else np.eye(d)[:,:2]).astype(complex)
        E=unitary(d)@E@unitary(2);S=E@adj(E);I=np.eye(d)
        u,l=E.T
        v=(I-S)@(rng.normal(size=d)+1j*rng.normal(size=d));v/=np.linalg.norm(v)
        for eta in (.125,.5,.875):
            g=np.sqrt((1+(d-1)*eta)/(1-eta))-1
            bound=g/(g+2);theta_max=np.arcsin(bound)
            for fraction in (.05,.25,.5,.75,.95):
                theta=fraction*theta_max;y=np.tan(theta)**2
                roots=np.roots([g*g*(1+y),2*g*y-g*g,y])
                assert len(roots)==2 and np.max(np.abs(roots.imag))<1e-12
                target=np.outer(l,l.conj())+W.projector(np.cos(theta)*u+np.sin(theta)*v)
                for t in roots.real:
                    assert 0<t<1
                    E1,out=step(E,np.sqrt(t)*u+np.sqrt(1-t)*v,eta);P=E1@adj(E1)
                    ck('reachable_target',P,target);ck('single_direction_change',rank(S-P),2)
                    ck('principal_angle',np.linalg.norm(P-S,2),np.sin(theta))
                    ck('common_line',G.intersection_projector(S,P),W.projector(l));counts['stock_intersection_calls']+=1
                    assert rank(out)==2
                counts['interior_target_pairs']+=1
            # Exact maximum at t=1/(g+2).
            t=1/(g+2);E1,_=step(E,np.sqrt(t)*u+np.sqrt(1-t)*v,eta)
            ck('sharp_bound_attained',np.linalg.norm(E1@adj(E1)-S,2),bound)
            # Target outside the bound has no real t preimage.
            theta=(theta_max+np.pi/2)/2;y=np.tan(theta)**2
            disc=(2*g*y-g*g)**2-4*g*g*(1+y)*y
            assert disc<0;counts['outside_tilt_rejections']+=1
            if d>=4:
                # Two independent directions tilt: even tiny angles are impossible in one update.
                vs=np.linalg.svd(I-S)[0][:,:d-2];a=theta_max/3
                N=np.cos(a)*E+np.sin(a)*vs[:,:2];N=N@adj(N)
                assert rank(N-S)==4 and np.linalg.norm(N-S,2)<bound
                counts['two_direction_rejections']+=1
            if d==3 and eta==.5 and frame==0:focus.update(max_angle_degrees=float(np.degrees(theta_max)),max_sin=float(bound),t_at_max=t)
# Generic complete support histories: rank of union and exact finite algebra dimension.
profiles={}
for d in range(3,8):
    for j in range(16):
        E=(R if d==3 else np.eye(d)[:,:2]).astype(complex);E=unitary(d)@E
        ps=[E@adj(E)];rho=E@np.diag([.63,.37])@adj(E);eta=(.125,.5,.875)[j%3];profile=[]
        for n in range(d+1):
            r=min(d,n+2)
            ck('union_dimension',rank(np.hstack(ps)),r)
            if n==0:adim,cdim=2,4+(d-2)**2
            elif n==1:adim,cdim=5+int(d>3),2+(d-3)**2
            else:adim,cdim=r*r+int(d>r),1+(d-r)**2
            ck('commutant_dimension',commutant_dim(ps),cdim)
            ck('algebra_dimension',algebra_dim(ps),adim)
            # Stock closure on bounded 3D and 4D witness histories, avoiding cost at large d.
            if d<=4 and j==0:
                ck('stock_algebra_dimension',G.algebra_dimension(ps),adim);counts['stock_algebra_calls']+=1
            profile.append([n,r,adim,cdim]);counts['generic_prefixes']+=1
            if n<d:
                q=rng.normal(size=d)+1j*rng.normal(size=d);old=ps[-1];E,rho=step(E,q,eta,rho);ps.append(E@adj(E));ck('actual_state_support',ps[-1]@rho@ps[-1],rho)
                assert np.linalg.norm(ps[-1]-old,2)<= (np.sqrt((1+(d-1)*eta)/(1-eta))-1)/(np.sqrt((1+(d-1)*eta)/(1-eta))+1)+1e-12
        if j==0:profiles[str(d)]=profile
# Adverse control: a whole sequence can leave the original common line untouched.
for eta in (.125,.5,.875):
    E=R.astype(complex);l=E[:,1];u=E[:,0];v=np.sqrt([3,2,6])/np.sqrt(11);ps=[E@adj(E)];rho=E@np.diag([.63,.37])@adj(E)
    for n in range(8):
        # Explicitly keep q in original two-dimensional moving sector, no l component.
        q=np.cos(.2+.1*n)*u+np.exp(.3j*n)*np.sin(.2+.1*n)*v
        E,rho=step(E,q,eta,rho);ps.append(E@adj(E))
        ck('restricted_common_line',ps[-1]@l,l)
        ck('restricted_algebra',algebra_dim(ps),5)
        counts['restricted_prefixes']+=1
# Pair-only observable compression cannot see logical phases; a generic third support can.
E=R.astype(complex);S=E@adj(E);u,l=E.T;v=np.sqrt([3,2,6])/np.sqrt(11)
eta=.5;q=(u+v)/np.sqrt(2);E1,_=step(E,q,eta);P=E1@adj(E1);V=G.direct_rotation(S,P)
F=V@E;Y=np.array([[0,-1j],[1j,0]]);delta=F@Y@adj(F)
for m in (S,P,S@P@S,P@S@P,1j*(S@P-P@S)):
    ck('pair_phase_blind',np.trace(m@delta),0)
# The comparison inputs are full-rank phase partners in the current plane.
Xplus=F@(np.eye(2)+.8*Y)@adj(F)/2;Xminus=F@(np.eye(2)-.8*Y)@adj(F)/2
# Generic third event constructed with a phase-sensitive moving direction, all common weak calls.
# Its effect is compared before the call. No assertion this ray is selected intrinsically.
up=(F[:,0]+1j*F[:,1])/np.sqrt(2);normal=(np.eye(3)-P)@v;normal/=np.linalg.norm(normal);q=np.sqrt(.5)*up+np.sqrt(.5)*normal
Q=W.projector(q);zp,yp=W.branch_update(Xplus,Q,eta);zm,ym=W.branch_update(Xminus,Q,eta);counts['stock_branch_calls']+=2
ck('phase_sensitive_density_gap',zp-zm,.5*3*.5*.8)
# Both selected outputs full rank, same support. Supports from output matrices are diagnostic.
P2=support(yp);ck('third_support_agrees',P2,support(ym));ck('third_full_algebra',G.algebra_dimension([S,P,P2]),9);counts['stock_algebra_calls']+=1
new_line=P-G.intersection_projector(P,P2);counts['stock_intersection_calls']+=1
ck('new_support_line',new_line,W.projector(up))
ck('new_line_phase_gap',np.trace(new_line@(Xplus-Xminus)),.8)
ck('third_support_effect_gap',np.trace(P2@(Xplus-Xminus)),-.08)
focus.update(phase_sensitive_density_gap=zp-zm,pair_algebra=5,triple_algebra=9,third_support_effect_gap=float(np.trace(P2@(Xplus-Xminus)).real),new_line_phase_gap=float(np.trace(new_line@(Xplus-Xminus)).real),third_support_output_distance=float(np.abs(np.linalg.eigvalsh(yp-ym)).sum()/2))
# Distinct supplied preparations and prior rays genuinely reconverge under stock updates.
# They yield different ordered support pairs but the same complete current density.
previous=[];states=[]
for _ in range(2):
    q=W.projector(rng.normal(size=3)+1j*rng.normal(size=3));K=W.kraus(q,eta);counts['stock_kraus_calls']+=1
    Ki=np.linalg.inv(K);pre=Ki@Xplus@adj(Ki);pre/=np.trace(pre)
    z,rho=W.branch_update(pre,q,eta);counts['stock_branch_calls']+=1
    ck('reconvergent_preparation',rho,Xplus);states.append(rho);previous.append(support(pre))
assert np.linalg.norm(previous[0]-previous[1])>.01
focus['distinct_previous_support_gap']=float(np.linalg.norm(previous[0]-previous[1],2))
for _ in range(32):
    q=W.projector(rng.normal(size=3)+1j*rng.normal(size=3));z1,r1=W.branch_update(states[0],q,eta);z2,r2=W.branch_update(states[1],q,eta);counts['stock_branch_calls']+=2
    ck('same_current_density',z1,z2);ck('same_current_output',r1,r2)
    ck('same_next_support',support(r1),support(r2))
print(json.dumps({'scope':'Conditional support-image frontier and generated-algebra dimensions. Mathematical history retention and every weak call are supplied. No native caller, physical availability, new participant or ambient dimension derived.','pins':pins,'counts':dict(counts),'max_errors':errors,'focus':focus,'profiles':profiles},indent=2,sort_keys=True))
