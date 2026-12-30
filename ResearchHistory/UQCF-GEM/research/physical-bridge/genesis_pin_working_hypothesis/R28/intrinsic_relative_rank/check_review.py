"""Coordinator reconstruction of Grok's extra tests, following review 8034912085.
Run python3 -B check_review.py in this directory. Independent reviewer code
was not supplied. This script imports the frozen direct 27D effects.
"""
import matched as m
import triplet as triple
from inherited import *

def review_case(name, rr, reference, gram_ok, silent, rankN, stack_rank):
    A,R,U,C3,V,S=rr
    N=check(rr,gram_ok,False,silent,True)
    mats=triple.stock_matrices(rr)
    for mat,val in zip(mats,(a,a,b,b,0,1,0)):
        eq(tr(mat),val)
        eq(tr(X*mat))
    stacked=sp.Matrix.vstack(*[s0.reshape(1,6) for s0 in rr])
    assert (A.rank(),N.rank(),stacked.rank())==(2,rankN,stack_rank)
    if reference is not None:
        for l,r in zip(mats,triple.stock_matrices(reference)):eq(l,r)
        eq(z.H*A,z.H*reference[0])
        for B0 in priors:eq(J(rr,B0,z),J(reference,B0,z))
    print(name,'passed. Ranks',2,rankN,stack_rank)

# PAIR.md at the complex midpoint
s0=m.s1/2
c0=rt(1-s0*s0)
phase=(1+I*rt(3))/2
lam=(m.c0-s0*phase.conjugate()*m.L)/c0
eq(lam*lam.conjugate(),m.c0**2)
Y=sp.Matrix.hstack(c0*z+s0*phase*m.ep,lam*z+m.B*m.em)
A=(rt(a/2)*m.rot*Y*m.hb).applyfunc(sp.simplify)
mid=(A,*m.loss[1:])
review_case('complex interior',mid,m.loss,True,False,2,6)
# Uncompensated anchor breaks Gram, while an auxiliary z reflection is allowed.
bad=(*triple.silent[:3],identity[3],*triple.silent[4:])
review_case('uncompensated anchor',bad,None,False,True,2,5)
flip=(sp.diag(1,-1,1)*m.loss[0],*m.loss[1:])
review_case('valid reflection',flip,m.loss,True,False,1,6)
# Rational separators for the four triplet and two matched readings.
p0=q(1010633,278889408)
j=153*rt(15)/1936732
l=459*rt(5)/1936732
j0,j1=[J(m.loss,B0,z) for B0 in priors]
chain=(q(17,233280000000),q(3,1000),p0-l,q(32,10000),p0-j,q(36,10000),p0+j,q(4,1000),p0+l,q(1,20),j0,q(87,1000),j1)
assert all(u<v for u,v in zip(chain,chain[1:]))
print("All exact endpoint separations passed.")
