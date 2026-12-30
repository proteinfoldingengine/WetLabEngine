"""Exact cross-checks independent of the original verifier and of the coordinate code."""
from fractions import Fraction as F
from math import isqrt
import sympy as S
from sympy import I, sqrt, Matrix, Rational as Q

# Rational enclosures for the full positive-root singleton Gram.
def roots(n):
    k=10**18
    j=isqrt(n*k*k)
    assert j*j<n*k*k<(j+1)**2
    return F(j,k),F(j+1,k)
lo2,hi2=roots(2)
lo5,hi5=roots(5)
low=(13-4*hi5-2*hi2)/3
high=(13-4*lo5-2*lo2)/3
A=Matrix([[1,2/sqrt(5),1/sqrt(2)],[2/sqrt(5),1,sqrt(Q(2,5))],
          [1/sqrt(2),sqrt(Q(2,5)),1]])
# Cramer's rule for ||P_A b||^2 via a bordered determinant.
x=S.ones(3,1)/sqrt(3)
G=A.row_join(x).col_join(x.T.row_join(Matrix([[1]])))
assert S.simplify(1-G.det()/A.det()-(13-4*sqrt(5)-2*sqrt(2))/3)==0
assert F(409100,10**6)<low<high<F(409101,10**6)
assert F(814796,10**6)<1/(3*high)<1/(3*low)<F(814797,10**6)
for re in (F(0),F(1,5),F(-1,30)):
    # |g|=1/3; strict residual determinant divided by 8/9.
    dl=1-F(9,4)*high*(1-re)
    dh=1-F(9,4)*low*(1-re)
    assert 0<dl<dh<F(1,2)
    left=dl*(1-dl)-(3*high-1)**2
    right=dh*(1-dh)-(3*low-1)**2
    assert left>0 if re>=0 else right<0
    print("Re(g)",re,"sign",int(left>0)-int(right<0),"both conjugates")
assert 3*F(1,3)*F(69,100)!=1 and 3*F(1,3)*F(7,10)!=1
for c,val in ((F(69,100),F(-1093,160000)),(F(7,10),F(3,1600))):
    assert c*c*F(3,16)-(1-c)**2==val
print("review reduced test margins verified; c*q=1/3 fails at both reduced c values")
# d=1/2, c=2/3: optional domination fails in either sector.
block=Matrix([[Q(1,6),-sqrt(2)/3],[-sqrt(2)/3,Q(1,3)]])
assert block.det()<0 and (3-sqrt(33))/12 in block.eigenvals()
# Non-maximal null orthogonal to the target, d=c=1/2.
a=Matrix([Q(1,2),Q(1,2),0,1/sqrt(2)])
n=Matrix([sqrt(2),0,0,-1])/sqrt(3)
assert n.dot(a)==0 and n.dot(n)==1 and n[0]**2==Q(2,3)
# Removing positivity permits the otherwise forbidden saturated error.
bad=Matrix([[Q(1,4),Q(1,2)],[Q(1,2),Q(1,2)]])
assert bad.det()<0 and (3-sqrt(17))/8 in bad.eigenvals()
print("review hierarchy, non-maximal and nonpositive adverse controls verified")
# Independently build both conditional matrices and phase-source mixtures.
r=Matrix([1,0,0]); e=Matrix([0,1,0])
H=(Matrix([0,Q(1,2),1/sqrt(2)]),Matrix([0,Q(1,2),I/sqrt(2)]))
Z=(I,(4+3*I)/5,(-4+3*I)/5)
rho=lambda a:a*a.H
def M(h,k):
    return rho(h)+rho(r)/4+(k*r*h.H+S.conjugate(k)*h*r.H)/2
def pure(h,k): return rho(h+k*r/2)
def probability(h,k,lift):
    a=(r+lift*e)/sqrt(2)
    return S.simplify((a.H*M(h,k)*a)[0])
def gap(h,k,lift):
    return S.simplify(probability(h,k,lift)-max(probability(h,z,lift) for z in Z))
for h in H:
    assert S.simplify(M(h,0)-(pure(h,I)+pure(h,-I))/2)==S.zeros(3)
    inside=pure(h,I)/2+(pure(h,Z[1])+pure(h,Z[2]))/4
    assert S.simplify(M(h,4*I/5)-inside)==S.zeros(3)
    assert gap(h,0,I)==Q(3,20) and gap(h,0,-I)==-Q(1,4)
    assert gap(h,1,(1+3*I)/sqrt(10))==sqrt(10)/20
    for l in (*Z,0,1,4*I/5):
        assert probability(h,l,I)==(1-S.im(l))/4
        assert (r.H*M(h,l)*r)[0]==Q(1,4)
print("both labels: inside-hull equality, unrestricted alias, edge gap 3/20, wrong sign -1/4, vertex gap sqrt(10)/20")
