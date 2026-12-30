"""Exact finite algebra checks, no sampling. Python 3 + SymPy.
The four-ray weights and phases are pinned in §4.37's original writer replay.
"""
from collections import Counter
from itertools import combinations
from sympy import Matrix, I, Rational as R, diag, eye, zeros, re, im, expand, sqrt, simplify

W = diag(R(8,9), R(1,24), R(5,72))
S = diag(*[sqrt(W[i,i]) for i in range(3)])
v = [Matrix([1,a,b]) for a,b in [(1,I),(1,-I),(I,I),(I,-I)]]
x = [S*u for u in v]
P = [u*u.H for u in x]
pairs = list(combinations(range(4),2))
basis = [diag(*[int(i==j) for i in range(3)]) for j in range(3)]
for i,j in combinations(range(3),2):
    b=zeros(3);b[i,j]=b[j,i]=1;basis.append(b)
    b=zeros(3);b[i,j]=I;b[j,i]=-I;basis.append(b)
# Express effect B=S^-1 K S^-1 with K a Hermitian linear combination.
# Independent direct projector test uses the physical matrices.
actual_basis = [S.inv()*b*S.inv() for b in basis]
rows, direct, observable = {},{},{}
for i,j in pairs:
    d=v[i]*v[i].H-v[j]*v[j].H
    t=Matrix.hstack(v[i],v[j])
    cs=[expand(t.H*(b*d*W-W*d*b)*t) for b in basis]
    rows[i,j]=Matrix([[expand(f(c[a,b])) for c in cs]
                       for a,b in [(0,0),(0,1),(1,1)] for f in [re,im]])
    observable[i,j]=Matrix([[expand((b*d).trace()) for b in basis]])
    D=P[i]-P[j]
    plane=simplify(D*D)
    ds=[simplify(plane*(b*D-D*b)*plane) for b in actual_basis]
    direct[i,j]=Matrix([[simplify(f(c[a,b])) for c in ds]
                         for a in range(3) for b in range(3) for f in [re,im]])
    assert rows[i,j].rank()==direct[i,j].rank()==2
    assert Matrix.vstack(rows[i,j],direct[i,j]).rank()==2
    assert simplify(D**3-(D**2).trace()*D/2)==zeros(3)
    assert simplify((P[i]-P[j]).trace())==0
test=((0,1),(0,2),(0,3),(1,2))
m=Matrix.vstack(*[rows[k] for k in test])
rr=(1,2,7,8,13,14,19,20)
cc=(0,1,3,4,5,6,7,8)
assert m.extract(rr,cc).det()==R(8128396075,612220032)
assert m.nullspace()==[Matrix([R(64,5),R(3,5),1,0,0,0,0,0,0])]
print('Four-test exact minor:',m.extract(rr,cc).det(),'; scalar-only effect space')
allobs=Matrix.vstack(*observable.values())
protected=Counter(); witness_counts=Counter(); first=None
for n in range(1,7):
    c=Counter()
    for ks in combinations(pairs,n):
        m=Matrix.vstack(*[rows[k] for k in ks])
        a=m.rank(); b=Matrix.vstack(m,allobs).rank()
        c[a,b]+=1
        if a==8:
            protected[n]+=1
            continue
        # Find a genuine observable contrast, not merely a non-scalar allowed effect.
        z=next(z for z in m.nullspace() if allobs*z!=zeros(6,1))
        K=sum((zi*bi for zi,bi in zip(z,basis)),zeros(3))
        assert K==K.H
        bound=sum(abs(re(k))+abs(im(k)) for k in K)/min(W.diagonal())
        eps=1/(1+bound)
        # E±=(I±eps B)/2 positive by ||eps B||<1; exact constraint.
        B=S.inv()*K*S.inv()
        assert 0<eps*bound<1
        for k in ks:
            assert direct[k]*z==zeros(direct[k].rows,1)
        gaps=[simplify(eps*(o*z)[0]/2) for o in observable.values()]
        assert any(g!=0 for g in gaps)
        witness_counts[n]+=1
        if n==3 and first is None:
            first=(ks,gaps)
    print('preserved pairs',n,'rank/joint-rank counts',sorted(c.items()))
assert [protected[n] for n in range(1,7)]==[0,0,0,12,6,1]
assert [witness_counts[n] for n in range(1,7)]==[6,15,20,3,0,0]
print('First three-test flagged-effect example, signed receiver probability gaps:',first)
print('Scalar-only sets by size:',[protected[n] for n in range(1,7)])
print('Witness sets by size:',[witness_counts[n] for n in range(1,7)])
# Reversed pair and reference change conserve the zero constraint.
D=P[0]-P[1]; B=actual_basis[3]; U=Matrix([[0,I,0],[0,0,1],[1,0,0]])
assert U.H*U==eye(3)
assert simplify((U*D*U.H)**2*((U*B*U.H)*(U*D*U.H)-(U*D*U.H)*(U*B*U.H))*(U*D*U.H)**2-U*D**2*(B*D-D*B)*D**2*U.H)==zeros(3)
print('PASS exact direct projector/rational equivalence, all 63 nonempty subsets, flagged-effect certificates and conjugation')
