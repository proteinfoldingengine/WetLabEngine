"""Python 3, SymPy. No fitted Hamiltonian or endpoint input."""
import sympy as s
from sympy import Matrix as M, eye, sqrt, Rational as R, simplify as simp
z,x,u=eye(3).columnspace()
P=lambda v:v*v.H
I=eye(3)
p0,p1,p2=[I-P(v)/(v.H*v)[0] for v in (z,z+x,z+x+u)]
K=[I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0]
assert sum((k.H*k for k in K),s.zeros(3))==I
def survive(r):return sum((K[j]*r*K[j].H for j in (0,1,3,4)),s.zeros(3))
def guard(r):return M(2,2,lambda i,j:s.trace(K[3*i]*r*K[3*j].H)).applyfunc(simp)
def normalized(r):return (r/s.trace(r)).applyfunc(simp)
def brackets(A,B):return (A*B-B*A).applyfunc(simp)
def fs(A):return simp(s.trace(A.H*A))
r=M(3,3,s.symbols('a:9'))
a=guard(survive(r))
assert a[0,1]==a[1,0]==-r[1,1]/8
assert a[0,1]==-s.trace(K[1]*r*K[1].H)/4
assert guard(P(x))[0,1]==0 and guard(survive(P(x)))[0,1]==-R(1,8)
print('all inputs, next guard',a)
# Raw encoding after P0. The x and u diagonal pointer blocks have carrier rays n2 and z.
n2=(z+x+u)/sqrt(3);d=(x+u)/sqrt(2)
encoding_support=I-P(M([sqrt(3),sqrt(2),sqrt(6)]))/11
B=s.Matrix.vstack(s.zeros(3,3),n2*x.T,z*u.T)
raw=normalized(B*encoding_support*B.H)
def block(j):return raw[3*j:3*j+3,3*j:3*j+3]
assert simp(block(1)-R(9,14)*P(n2))==s.zeros(3)
assert simp(block(2)-R(5,14)*P(z))==s.zeros(3)
# direct rotation d -> x, identity on z. Same rotation in all three old-pointer blocks.
rot=P(z)+x*d.H+u*(u-x).H/sqrt(2)
assert simp(rot.H*rot-I)==s.zeros(3) and simp(rot*d-x)==s.zeros(3,1)
old=block(1)+block(2)
def diag(j):return (rot*(R(7,8)*block(j)+old/24)*rot.H).applyfunc(simp)
rhos=[diag(j) for j in range(3)]
assert simp(sum(rhos,s.zeros(3))-rot*old*rot.H)==s.zeros(3)
for depth in range(2):
    vals=[guard(v) for v in rhos]
    print('write',depth+1,'pooled',guard(sum(rhos,s.zeros(3))))
    print('guard traces', [simp(s.trace(g)) for g in vals])
    print('normalized x,u',normalized(vals[1]),normalized(vals[2]))
    print('commutator squared',fs(brackets(normalized(vals[1]),normalized(vals[2]))))
    assert fs(brackets(normalized(vals[1]),normalized(vals[2])))>0
    if depth==1:assert sum(vals,s.zeros(2))[0,1]==-R(3,56)
    rhos=[survive(v) for v in rhos]
# A coherent rotation on the two guard rows makes no change to the pooled CP map.
def pool(ks):return sum((k*r*k.H for k in ks),s.zeros(3))
U=M([[1,s.I],[s.I,1]])/sqrt(2)
ks=[K[0],K[3]]
uk=[sum((U[i,j]*ks[j] for j in range(2)),s.zeros(3)) for i in range(2)]
assert simp(pool(ks)-pool(uk))==s.zeros(3)
assert simp(pool(ks)-s.trace(guard(r))*P(z))==s.zeros(3)
print('PASS')
# Identify the unique previous leg sourcing the next 0,3 coherence.
for j in [0,1,3,4]:
    g=guard(K[j]*r*K[j].H)
    assert g[0,1]==(-r[1,1]/8 if j==1 else 0)
# Each raw pointer block is only a diagnostic decomposition. The pooled carrier gives the same law.
# Complete dephasing immediately before the second write, in the carrier chart.
deph=lambda t:s.diag(*t.diagonal())
pre=survive((rot*old*rot.H).applyfunc(simp))
assert guard(deph(pre))[0,1]==0
assert guard(deph(pre)).diagonal()==guard(pre).diagonal()
assert all(simp(s.trace(k*(deph(pre)-pre)*k.H))==0 for k in K)
assert all(simp(k*(deph(pre)-pre)*k.H)==s.zeros(3) for k in K)
# A leg-3 sign flip leaves every individual outcome operation invariant.
assert (-K[3])*r*(-K[3]).H==K[3]*r*K[3].H
assert simp(s.trace(K[0]*pre*(-K[3]).H))==R(3,56)
print('unique source, phase and matched dephasing controls PASS')
