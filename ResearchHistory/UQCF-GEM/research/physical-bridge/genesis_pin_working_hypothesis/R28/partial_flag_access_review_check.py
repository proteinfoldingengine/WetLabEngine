"""Coordinator corroboration of Grok review 7899786447. Exact deterministic algebra, not another peer review."""
import sympy as s
from sympy import Matrix, eye, zeros, Rational as Q, sqrt, I, KroneckerProduct
from itertools import product
def simp(m): return m.applyfunc(s.simplify)
def equal(a,b): assert simp(a-b)==zeros(*a.shape)
def eq(a,b): assert s.simplify(a-b)==0, (a,b)
def proj(v): return v*v.H/(v.H*v)[0]
z,x,u=tuple(eye(3)[:,i] for i in range(3))
P=eye(3)-proj(z); A=eye(3)-proj(z+x); H=eye(3)-proj(z+x+u)
K=[proj(z),(eye(3)-A)*P,(eye(3)-H)*A*P,proj(z)*H*A*P,P*H*A*P]
def out(ks,es,B):
    # Direct F,C blocks obtained by tracing E's matrix units, no Gram-distance formula.
    return simp(Matrix.vstack(*(Matrix.hstack(*(ks[j]*B*ks[k].H*(es[k].H*es[j])[0] for k in range(5))) for j in range(5))))
def flag(M): return Matrix(5,5,lambda j,k:s.simplify(s.trace(M[3*j:3*j+3,3*k:3*k+3])))
def carrier(M): return simp(sum((M[3*j:3*j+3,3*j:3*j+3] for j in range(5)),zeros(3)))
def d2(M): return s.simplify(s.trace(M*M)/2)
zE=eye(5)[:,0]; others=tuple(eye(5)[:,i] for i in range(1,5))
G=K[4][:,1:].H*K[4][:,1:]
equal(G,Matrix([[Q(1,4),-Q(1,6)],[-Q(1,6),Q(5,9)]]))
es=[zE,*others[:3],zE]
for val,m,vs in G.eigenvects():
    v=vs[0]; v=v/(4*sqrt((v.H*v)[0])); b=Matrix([0,*v])
    B=b*z.H+z*b.H; rho=eye(3)/3+B/2; sigma=eye(3)/3-B/2
    assert all(t.is_positive for t in rho.eigenvals()) and all(t.is_positive for t in sigma.eigenvals())
    M=out(K,es,rho-sigma); equal(flag(M),zeros(5)); equal(carrier(M),zeros(3))
    eq(d2(M)/d2(B),val)
print("Exact eigenvector density extrema:", sorted(G.eigenvals(),key=float))
# One common orthogonal environmental direction is sufficient for arbitrary anchor overlaps.
cs=[Q(1,2),2*I/3,-Q(3,5),(3+4*I)/10]
e=[Matrix([1,0])]+[Matrix([c,sqrt(1-c*s.conjugate(c))]) for c in cs]
b=(x+(1+I)*u)/8; B=b*z.H+z*b.H
V=Matrix.vstack(*(s.kronecker_product(k,t) for k,t in zip(K,e)))
equal(V.H*V,eye(3)); M=out(K,e,B)
w=[s.conjugate(c)*c for c in cs]
GF=Matrix([[(w[0]+w[2])/4,w[2]/6],[w[2]/6,(w[1]+w[2])/9]])
GFC=Matrix([[w[0]/2+w[2]/4+w[3]/4,(w[2]-w[3])/6],[(w[2]-w[3])/6,w[1]/3+w[2]/9+5*w[3]/9]])
v=b[1:,:]; eq(d2(M),(v.H*GFC*v)[0]); eq(d2(flag(M)),(v.H*GF*v)[0])
print("2D environmental copies and fractional overlaps: exact isometry and contrasts",d2(flag(M)),d2(M))
# All anchor overlaps zero can still retain active-active coherences if other overlaps nonzero.
es_orth=[zE,*others]; es_common=[zE]+[others[0]]*4
Bact=x*u.H+u*x.H
equal(out(K,es_orth,B),zeros(15)); equal(out(K,es_common,B),zeros(15))
assert out(K,es_orth,Bact)!=out(K,es_common,Bact)
print("Zero anchor overlaps: cross silence for both environments; active-active outputs differ")
# A Kraus-basis change affects the partial-copy interface rather than simply permuting it.
R=K[:]; R[0]=(K[0]+K[4])/sqrt(2); R[4]=(K[0]-K[4])/sqrt(2)
equal(sum((r.H*r for r in R),zeros(3)),eye(3))
M=out(R,es_orth,B); assert M!=zeros(15); eq(d2(M),(b.H*K[4].H*K[4]*b)[0]/2); eq(d2(M),Q(37,4608))
print("Orthogonal copies after Hadamard leg rotation:",d2(M),"squared contrast; changed instrument interface")
