#!/usr/bin/env python3
"""Deterministic symbolic checks; no sweep. SymPy 1.14.0."""
from sympy import Matrix, eye, zeros, sqrt, I, Rational as Q, simplify, kronecker_product
import json

checks=0
def eq(a,b):
    global checks
    checks+=1
    d=a-b
    if hasattr(d,"rows"):
        assert all(simplify(x)==0 for x in d), (a,b)
    else:
        assert simplify(d)==0,(a,b)

def ok(x):
    global checks
    checks+=1
    assert bool(x)

def proj(v): return v*v.H
def ptr(s,dp,dc):
    return Matrix(dp,dp,lambda i,j: sum(s[i*dc+k,j*dc+k] for k in range(dc)))
def ctr(s,dp,dc):
    return Matrix(dc,dc,lambda i,j: sum(s[k*dc+i,k*dc+j] for k in range(dp)))
def outer_matrix(U,tags):
    return Matrix.vstack(*[tags[i]*U[i,:] for i in range(3)])
def gram(tags):
    return Matrix(3,3,lambda i,j:(tags[j].H*tags[i])[0])
def trace(m): return simplify(m.trace())

z,x,u=[eye(3)[:,i] for i in range(3)]
n=Matrix([sqrt(3),sqrt(2),sqrt(6)])/sqrt(11)
v=Matrix([sqrt(2),-sqrt(3),0])/sqrt(5)
w=Matrix([sqrt(18),sqrt(12),-5])/sqrt(55)
U=Matrix.hstack(v,w)
tags=[(z+x)/sqrt(2),(z+x+u)/sqrt(3),z]
G=gram(tags)
eq(U.H*U,eye(2));eq(U*U.H,eye(3)-proj(n))
eq(G.det(),Q(1,6))
eq(Matrix.diag(*[G.inv()[i,i] for i in range(3)]),Matrix.diag(4,3,2))
W=outer_matrix(U,tags)
eq(W.H*W,eye(2))
for a in range(2):
    for b in range(2):
        e=zeros(2);e[a,b]=1
        d=ptr(W*e*W.H,3,3)
        eq(d,(U*e*U.H).multiply_elementwise(G))
for j in (0,1,2):
    f=eye(3)[:,j]
    e=U.H*proj(f)*U
    eq(e.det(),0);ok(e.trace()>0)
    eq(W.H*kronecker_product(proj(f),eye(3))*W,e)

rho=[proj(W[:,i]) for i in range(2)]
D=[ptr(r,3,3) for r in rho]
eq(rho[0]*rho[1],zeros(9))
eq(D[0],Matrix([[Q(2,5),-Q(2,5),0],[-Q(2,5),Q(3,5),0],[0,0,0]]))
eq(D[1].det(),Q(18,55)*Q(12,55)*Q(25,55)/6)
ok(D[0][:2,:2].det()>0)
ok(D[1].det()>0)
ok(trace(D[0]*D[1])>0)
records=[]
expected={(0,0):(Q(2,15),Q(3,145)),(0,1):(Q(1,5),Q(2,95)),(1,0):(Q(9,110),Q(6,385)),(1,1):(Q(4,55),Q(12,605))}
for a in (0,1):
    b=1-a
    for i in (0,1):
        f=eye(3)[:,i]
        p=D[a][i,i]; pp=D[b][i,i]
        lam=simplify(1/(D[a].pinv()[i,i]))
        floor=simplify(lam*p*pp/(2*p+lam*pp))
        eq(lam,expected[a,i][0]);eq(floor,expected[a,i][1])
        B=simplify(D[a]-lam*proj(f))
        # Rank loss at maximal domination; verify every principal minor nonnegative.
        ok(all(simplify(B[j,j])>=0 for j in range(3)))
        ok(all(simplify(B.extract([j,k],[j,k]).det())>=0 for j,k in ((0,1),(0,2),(1,2))))
        eq(B.det(),0)
        eq(simplify((D[a]+lam*proj(f)).trace()),1+lam)
        # Reject an oversized domination candidate by the quadratic form on D^+ f.
        q=D[a].pinv()*f
        ok(simplify((q.H*(D[a]-2*lam*proj(f))*q)[0])<0)
        records.append({"first":a,"label":i+1,"p":str(p),"p_other":str(pp),"lambda":str(lam),"exact_pair_floor":str(floor)})
J=[simplify(1-ctr(r,3,3)[0,0]) for r in rho]
eq(J[0],Q(3,5));eq(J[1],Q(17,55));eq(sum(J)/2,Q(5,11))
for r in records: ok(J[r["first"]]>Q(r["exact_pair_floor"]))

# Missing common rank-one calibration: distinguish the named pair by a prepared
# orthogonal carrier flag while retaining exactly its two pointer densities.
f0=kronecker_product(D[0],proj(z)); f1=kronecker_product(D[1],proj(x))
eq(ptr(f0,3,3),D[0]);eq(ptr(f1,3,3),D[1]);eq(f0*f1,zeros(9))
eq(ctr(f0,3,3),proj(z));ok(D[0][1,1]*D[1][1,1]>0)
label_effect=Matrix.diag(D[0][1,1],D[1][1,1]);ok(label_effect.det()>0)

# Missing support domination: settled isometry, rank-one label, two globally
# orthogonal outputs, fixed silent carrier, but no positive lambda at label 1.
S=outer_matrix(U,[z,z,z])
eq(S.H*S,eye(2));eq(ptr(proj(S[:,0]),3,3),proj(v))
eq(ctr(proj(S[:,0]),3,3),proj(z));eq(ctr(proj(S[:,1]),3,3),proj(z))
eq(proj(S[:,0])*proj(S[:,1]),zeros(9))
q=n
eq((q.H*proj(v)*q)[0],0);ok((q.H*proj(eye(3)[:,0])*q)[0]>0)

# Missing discrimination: complete pointer channel tensored with z.
s0=kronecker_product(D[0],proj(z));s1=kronecker_product(D[1],proj(z))
eq(ptr(s0,3,3),D[0]);eq(ptr(s1,3,3),D[1])
eq(ctr(s0,3,3),proj(z));eq(ctr(s1,3,3),proj(z))
ok(trace(s0*s1)>0)
eq(trace(s0/2),Q(1,2));eq(trace(s1/2),Q(1,2))

# Expanded silent space (deliberately supplied): copy the raw isometry into
# three silent directions in a 5-dimensional carrier; retain both old active axes.
e=[eye(5)[:,i] for i in range(5)]
T=Matrix.hstack(e[0],e[3],e[4]);W5=outer_matrix(U,[T*t for t in tags])
eq(W5.H*W5,eye(2))
for a in (0,1):
    r=proj(W5[:,a]);eq(ptr(r,3,5),D[a])
    eq(trace(ctr(r,3,5)*(proj(e[1])+proj(e[2]))),0)
eq(proj(W5[:,0])*proj(W5[:,1]),zeros(15))

# Complex pointer re-expression and common carrier permutation preserve
# pullback, pair data, support domination and J when labels/projector move too.
P=Matrix([[0,0,I],[1,0,0],[0,1,0]])
C=Matrix([[0,1,0],[0,0,1],[1,0,0]])
K=kronecker_product(P,C)
eq(K.H*K,eye(9))
for a in (0,1):
    R=K*rho[a]*K.H
    eq(ptr(R,3,3),P*D[a]*P.H)
    eq(trace(ctr(R,3,3)*(eye(3)-proj(C*z))),J[a])
    for i in (0,1):
        f=P*eye(3)[:,i]
        eq((f.H*(P*D[a]*P.H).pinv()*f)[0],D[a].pinv()[i,i])
# Scalar bound sanity: with J=0 and delta=0 the supplied positive shared label
# makes LHS > 0; with exact error and J=floor the rearranged bound is equality.
for row in records:
    p,pp,lam,j=[Q(row[k]) for k in ("p","p_other","lambda","exact_pair_floor")]
    ok(lam*pp>0)
    eq(lam*pp*(1-j/p),2*j)
    ok(j<p)
    # Positive noise tolerance for excluded full silence.
    delta=Q(1,10000)
    ok(simplify(sqrt(pp)-(1+1/sqrt(lam))*sqrt(delta))>0)
    # At J=0 the exact nonlinear inequality fails below the stated threshold.
    ok(simplify(lam*(sqrt(pp)-sqrt(delta))**2-delta)>0)
print(json.dumps({"checks":checks,"source_pair":records,"raw_model_diagnostic_J":list(map(str,J)),
                  "raw_model_mixed_prior_J":"5/11","controls":["label_rank_removed","support_removed","pair_discrimination_removed","silent_dimension_expanded","complex_coordinate_covariance"],
                  "scope":"symbolic finite named checks; universal inequality analytic; no physical pair execution"},sort_keys=True,indent=2))
