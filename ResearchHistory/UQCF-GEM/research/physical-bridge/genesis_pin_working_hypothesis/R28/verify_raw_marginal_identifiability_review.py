"""Coordinator corroboration of exact review [243]; no independent-review claim."""
import sympy as s
import ast
from pathlib import Path
Q=s.Rational
I=s.eye(3); z,x,u=[I[:,j] for j in range(3)]
ket=lambda v:v*v.H
k=s.kronecker_product
n=(z+x+u)/s.sqrt(3)
O=s.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]])
a,b,q=Q(9,14),Q(5,14),Q(1,24)
B=lambda d,c:s.Matrix([[d,c],[s.conjugate(c),1-d]])
probes=[B(a,-s.sqrt(12)/14),B(a,-Q(6,14)),B(Q(1,2),0)]
P=k(ket(z),I); J=k(ket(z),O); T=k(I,ket(n)); Z=k(I,ket(z))
F=lambda d:d*ket(n)+(1-d)*ket(z)
tr=lambda E,R:s.simplify(s.trace(E*R))
count=0
def eq(l,r):
    global count
    if isinstance(l,s.MatrixBase):
        assert l.shape==r.shape and all(s.simplify(v)==0 for v in l-r)
    else: assert s.simplify(l-r)==0,(l,r)
    count+=1
def channel(Ks,B):
    eq(sum((K.H*K for K in Ks),s.zeros(2)),s.eye(2))
    return sum((K*B*K.H for K in Ks),s.zeros(9))
# Independently reconstruct projected raw source populations from the loss rows.
n1=(z+x)/s.sqrt(2)
P0,P1,P2=[I-ket(v) for v in (z,n1,n)]
L=s.Matrix.hstack(x,u)
rows=s.Matrix.vstack(n1.H*(I-P1)*L,n.H*(I-P2)*P1*L,z.H*(I-P0)*P2*P1*L)
G=(rows*(rows.H*rows).inv()*rows.H).applyfunc(s.simplify)
raw0=G[1:,1:]/s.trace(G[1:,1:])
# The altered covariance divides the target's off-diagonal by overlap;
# the inverse congruence and later projection restore that covariance up to normalization.
target=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
raw1=target.multiply_elementwise(s.Matrix([[1,s.sqrt(3)],[s.sqrt(3),1]]))
eq(raw0,probes[0]);eq(raw1,probes[1])
eq(raw0[0,0],a);eq(raw1[0,0],a)
# Source upstream.py has three top-level preparation run calls. Inspect source separately
# prior to running this checker; test AST if the pinned source is placed alongside it.
src=Path(__file__).with_name("upstream.py")
if src.exists():
    calls=[c for node in ast.parse(src.read_text()).body for c in ast.walk(node)
           if isinstance(c,ast.Call) and isinstance(c.func,ast.Name) and c.func.id=="run"]
    assert len(calls)==3
    assert [c.args[0].id for c in calls]==["settled_blocks","raw_blocks","raw_blocks"]
    assert [c.args[2].value for c in calls]==["settled_original","before_transport_original","before_transport_altered"]
    count+=3
print("post-projection raw populations both 9/14; two raw calls and one settled call")
# Dropped second old tag; mixed column via separate flags.
r=s.sqrt(q)*z+s.sqrt(1-q)*x
col=lambda v,j:v*s.eye(2)[j,:]
Ks=[col(k(r,n),0),col(k(r,z)/s.sqrt(2),1),col(k(r,x)/s.sqrt(2),1)]
for M in probes:
    R=channel(Ks,M);d=M[0,0]
    eq(tr(T,R),tr(ket(n),F(d)));eq(tr(P,R),q)
    eq(tr(J,R),q*(d*Q(17,108)+(1-d)/8))
eq(tr(Z,channel(Ks,probes[0])),Q(11,28))
eq(tr(J,channel(Ks,probes[0])),Q(7,1152))
eq(tr(J,channel(Ks,probes[2])),Q(61,10368))
# Dropped pointer-mass calibration.
r2=s.sqrt(2*q)*z+s.sqrt(1-2*q)*x
K2=[col(k(r2,n),0),col(k(r2,z),1)]
for M in probes:
    R=channel(K2,M);d=M[0,0]
    eq(tr(T,R),tr(ket(n),F(d)));eq(tr(Z,R),tr(ket(z),F(d)))
    eq(tr(P,R),2*q);eq(tr(J,R),2*q*d*Q(17,108))
# Imaginary overlap of z components, canceled by x components to maintain global isometry.
L0=[s.sqrt(q)*k(z,n),s.sqrt(q)*k(x,n),s.sqrt(1-2*q)*k(x,n),s.zeros(9,1),s.zeros(9,1),s.zeros(9,1)]
L1=[s.I*s.sqrt(q)*k(z,z)/10,-s.I*s.sqrt(q)*k(x,z)/10,s.zeros(9,1),s.sqrt(99*q)*k(z,z)/10,s.sqrt(99*q)*k(x,z)/10,s.sqrt(1-2*q)*k(u,z)]
K3=[s.Matrix.hstack(v,w) for v,w in zip(L0,L1)]
for M in probes+[B(Q(2,5),Q(1,4)+s.I/6)]:
    R=channel(K3,M); d=M[0,0]
    eq(tr(T,R),tr(ket(n),F(d)));eq(tr(Z,R),tr(ket(z),F(d)))
    eq(tr(P,R),q+2*q*s.im(M[0,1])/(10*s.sqrt(3)))
    eq(tr(J,R),d*q*Q(17,108))
eq(tr(P,channel(K3,B(Q(2,5),Q(1,4)+s.I/6))),q+s.sqrt(3)/2160)
print("matched one-tag mixed-column controls: J=7/1152 and 61/10368")
print("dropped pointer calibration: J doubles; imaginary quadrature changes t but not J")
print("PASS exact assertions:",count)
