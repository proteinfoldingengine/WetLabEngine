"""Exploratory replay for the paired qutrit record. Run with OPENBLAS_NUM_THREADS=1."""
import hashlib, json, sys
from collections import Counter
from fractions import Fraction as Rat
from pathlib import Path
import numpy as np
pins={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b','atomic_actualization.py':'3861dcad6b21d5f29a2888603fa94bb32e6d3c2c'}
for name,pin in pins.items():
    raw=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==pin
import weak_ray as W
import atomic_actualization as A
import record_dilation as D
rng=np.random.default_rng(180356)
C=Counter(); residual={}
def ck(key,actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-np.asarray(expected)))
    assert err < 2e-10,(key,err,actual,expected)
    C[key]+=1;residual[key]=max(err,residual.get(key,0))
def dag(a):return a.conj().T
def ket(a,b):return np.outer(a,b.conj())
def pr(a):return ket(a,a)
def unit(a):return a/np.linalg.norm(a)
def random_ray(n=3):return unit(rng.normal(size=n)+1j*rng.normal(size=n))
def rank(a):return int(np.linalg.matrix_rank(a,tol=1e-9))
def expect(a,v):return float(np.vdot(v,a@v).real)
def red(a):return np.einsum('aiaj->ij',a.reshape(9,3,9,3))
def tr(a):return float(np.trace(a).real)
kron=np.kron
I=np.eye(3,dtype=complex);J=np.eye(27,dtype=complex);e0,e1,e2=I
F=[I/np.sqrt(3),np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=ket(I[i],I[j]);F.extend([(H+dag(H))/np.sqrt(2),1j*(H-dag(H))/np.sqrt(2)])
F=np.array(F)
def op(M):return np.einsum('aij,ij->a',F.conj(),M)
def token(q):return op(np.sqrt(4/3)*(pr(q)-I/3)+I/(3*np.sqrt(3)))
def writer(eta):
    c=np.sqrt(1+2*eta)-np.sqrt(1-eta);kap=c*c/12
    return D.isometry_from_kraus((np.sqrt(3*(1-3*kap)+kap)*F[0],)+tuple(np.sqrt(kap)*f for f in F[1:]))
def pair(rho,q,eta,V):
    density,sigma=W.branch_update(rho,pr(q),eta)
    v=token(q);m=3*kron(pr(v),I)@V
    joint=A.apply_branch(m,rho)/density
    ck("actual_pair",joint,kron(pr(v),sigma))
    return density,sigma,joint
def exchanged(x,u,z):
    a=kron(op(ket(u,x)),z);b=kron(op(ket(z,x)),u)
    return a,b,(a-b)/np.sqrt(2)
def transfer(joint,g):
    R=J-2*pr(g)
    return red(A.apply_branch(R,joint))
def pinched(joint,g):
    f,l=A.minimal_face_path(pr(g),1.)
    y=A.apply_branch(f,joint);n=A.apply_branch(l,joint)
    ck("two_outcomes",tr(y+n),1)
    return tr(y),red(y+n)
# First check routing and idleness. A swap places the chosen pointer in
# the unobserved sibling, leaving the same blank pointer at the receiver.
x,u,z=e1,e2,e0
q=unit(x+z);chi=np.sqrt([3,2,6])/np.sqrt(11)
S=I-pr(z);rho=S@(I-pr(chi))@S;rho/=tr(rho)
V=writer(.5);density,sigma,r=pair(rho,q,.5,V)
a,b,g=exchanged(x,u,z)
blank=pr(token(x));blind=kron(blank,sigma)
ck('same_carrier',red(r),red(blind))
ck('record_swap',kron(pr(token(q)),blind).reshape(9,9,3,9,9,3).transpose(1,0,2,4,3,5).reshape(243,243),kron(blank,r))
ck('idle',red(A.apply_branch(J,r)),sigma)
ck('blind',transfer(blind,g),sigma)
ck('wrong_target',transfer(r,exchanged(u,x,z)[2]),sigma)
ck('intact_writer',dag(g)@V,0)
ck('repeat_reflection',(J-2*pr(g))@(J-2*pr(g)),J)
p,sharp=pinched(r,g);gain=expect(transfer(r,g)-sigma,z)
ck('focused_weight',p,1/33);ck('focused_gain',gain,2/33)
ck('focused_pinching',expect(sharp-sigma,z),1/33)
# Separate rational calculation from the given conditional diagonal after P0.
y=Rat(5,14);Z=Rat(1,2)+Rat(3,4)*(1-y)
p0=Rat(2,3)*Rat(1,4)*Rat(1,2)*y/Z
avg=y*(Rat(1,2)/9+Rat(1,2)*2/45)
assert (Z,p0,avg)==(Rat(55,56),Rat(1,33),Rat(1,36))
focus=dict(primary_density=density,flag=p,reflection_gain=gain,sharp_gain=expect(sharp-sigma,z))
# Haar integral. Squared moduli are uniform on the simplex. Relative
# phase grid integrates harmonics through order three exactly.
nodes,weights=np.polynomial.legendre.leggauss(4)
base=np.zeros((3,3),complex);gain_av=ps_av=sharp_av=norm=0.
for s,ws in zip((nodes+1)/2,weights/2):
 for t,wt in zip((nodes+1)/2,weights/2):
  for c in range(4):
   for d in range(4):
    q=np.sqrt([s,(1-s)*t,(1-s)*(1-t)])*[1,1j**c,1j**d]
    den,post,pair_state=pair(rho,q,.5,V)
    w=2*(1-s)*ws*wt*den/16; norm+=w;base+=w*post
    p1,sh=pinched(pair_state,g);ps_av+=w*p1
    gain_av+=w*expect(transfer(pair_state,g)-post,z)
    sharp_av+=w*expect(sh-post,z)
ck('haar_mass',norm,1);ck('haar_unread',base,red(V@rho@dag(V)))
ck('haar_reflection',gain_av,1/36);ck('haar_sharp',sharp_av,1/72)
ck('haar_probability',ps_av,5/504)
focus.update(average_reflection_gain=gain_av,average_sharp_gain=sharp_av,average_flag=ps_av)
# The projective continuum is tested with deterministic spanning rays
# and separate random openings. Test code uses the old plane as oracle.
def grid(basis):
    yield from basis
    for i,a in enumerate(basis):
        for b in basis[i+1:]:
            for phase in (1,1j):yield unit(a+phase*b)
def spans(x,u,z,g,alg):
    quiet=[];cons=[];free=[];tokens=[]
    def add(q,y):
        v=kron(token(q),y);quiet.append(v)
        h=kron(np.eye(9),I-pr(y))
        cons.append(np.column_stack([h@m@v for m in alg]))
    for q in grid([x,u,z]):
        tokens.append(token(q))
        for y in (x,u,z):free.append(kron(token(q),y))
        # q belongs to a quiet old plane through x. For q parallel x
        # either other basis direction completes such a plane.
        t=q-x*np.vdot(x,q)
        for y in grid([x,unit(t) if np.linalg.norm(t)>1e-8 else u]):add(q,y)
    for q in grid([u,z]):
        for y in grid([x,u,z]):add(q,y)
    for _ in range(10):
        q=random_ray();t=unit(q-x*np.vdot(x,q))
        for y in grid([x,t]):add(q,y)
    B=np.column_stack(quiet)
    ck('quiet_rank',rank(B),26);ck('annihilator',dag(g)@B,0)
    ck('unknown_target_rank',rank(np.column_stack(free)),27)
    ck('pointer_alone',rank(np.column_stack(tokens)),9)
    ck('alg_dim',rank(np.stack(alg).reshape(5,-1)),5)
    ck('quiet_linear_nullity',5-rank(np.vstack(cons)),2)
    ck('identity_scalar_allowed',np.vstack(cons)[:,:2],0)
frames=[I]+[np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for _ in range(12)]
for U in frames:
 for j in range(3):
  x,u,z=np.roll(U,j,axis=1).T
  a,b,g=exchanged(x,u,z);G=pr(g)
  ck('exchange_line',G@G,G)
  # Independently rotate the two axes in x-perp. The operation uses only x.
  yz=np.column_stack([u,z])@np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
  ck('old_plane_removed',pr(exchanged(x,*yz.T)[2]),G)
  L=I-pr(x);E=np.column_stack([x,u])
  rho=E@np.array([[.58,.18j],[-.18j,.42]])@dag(E)
  for eta in (.25,.5,.75):
    V=writer(eta);A0=kron(pr(np.eye(9)[0]),I);S=V@dag(V)
    alg=[J,A0,S,A0@S,S@A0];spans(x,u,z,g,alg)
    for gen in [A0,S]:
        ck('generator_kills_products',gen@np.column_stack([a,b]),0)
    for v in [x,u,z]:
        for gen in [kron(pr(v),np.eye(9)),kron(np.eye(3),kron(pr(v.conj()),I)),kron(np.eye(9),pr(v))]:
            for f in [kron(u,kron(x.conj(),z)),kron(z,kron(x.conj(),u))]:
                ck('coordinate_diagonal',gen@f-expect(gen,f)*f,0)
    quiet=[*grid([u,z]),*grid([x,u])]
    opens=[unit(x+z),unit(x+1j*z)]+[random_ray() for _ in range(8)]
    for q,opening in [(q,False) for q in quiet]+[(q,True) for q in opens]:
        K=W.kraus(pr(q),eta);ck('rank',rank(L@K@E),1+int(opening))
        den,post,joint=pair(rho,q,eta,V)
        p,sh=pinched(joint,g);p_formula=(2/3)*(1-eta)*abs(np.vdot(x,q)*np.vdot(z,q))**2*expect(rho,u)/den
        ck('weight',p,p_formula)
        assert (p>1e-12)==opening
        C['opening' if opening else 'quiet']+=1
        ck('pinch_vs_reflection',sh,(post+transfer(joint,g))/2)
        for phase in (1,1j,-1,-1j):
            R=J+(phase-1)*G;ck('unitarity',dag(R)@R,J)
            out=red(A.apply_branch(R,joint));ck('trace',tr(out),1)
            assert np.linalg.eigvalsh(out)[0]>-2e-10
            if not opening or phase==1:ck('neutral',out,post)
            else:
                h=unit(L@q)
                ck('active_response',expect(out-post,h),abs(phase-1)**2*p/2)
        # A contraction on the line and a separate replacement state.
        lam=.3+.4j
        h=unit(L@q) if opening else u
        second=red(A.apply_branch(J+(lam-1)*G,joint))+(1-abs(lam)**2)*p*pr(z)
        ck('channel_mass',tr(second),1)
        if opening:ck('channel_gain',expect(second-post,h),p*(abs(1-lam)**2/2+(1-abs(lam)**2)*abs(np.vdot(h,z))**2))
        else:ck('channel_quiet',second,post)
    # For an input concentrated on x the nominal 2-plane is not occupied.
    _,_,pure=pair(pr(x),opens[0],eta,V);ck('pure_boundary',expect(pure,g),0)
print(json.dumps(dict(focus=focus,counts=dict(C),max_residual=max(residual.values()),pins=pins,
    numpy=np.__version__,scope='Conditional joint record. No intrinsic selector or launch.'),indent=2,sort_keys=True))
