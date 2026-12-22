"""Reconstruct v15.81's central-state domain check and recheck the v15.82 crossing.
Python 3.10+ and NumPy. The exact bracket starts from rounded input entries.
"""
from fractions import Fraction as F
from itertools import permutations
from math import comb, log1p
import json
from null38 import ensemble, tensor, observe, S, ones, pairs, base, np

if not __debug__:
    raise RuntimeError("Assertions required")

P,Q = tensor({0:S[2]}),tensor({0:S[0],1:S[0]})
U,V = (P+Q)/np.sqrt(2),(P-Q)/np.sqrt(2)
def evolve(rho,lam,u):
    # Two successive dephasings in anticommuting involutions.
    for a,k in [(U,1+lam),(V,1-lam)]:
        z = -np.expm1(-k*u)/2
        rho = (1-z)*rho+z*a@rho@a
    return rho
def determinant(c):
    return sum((-1)**sum(i>j for i,j in [(a,b),(a,d),(b,d)])*c[0][a]*c[1][b]*c[2][d]
               for a,b,d in permutations(range(3)))
def root(rho):
    # Use the generated binary Pauli coefficients before dense state assembly.
    rng=np.random.default_rng(20260928)
    for _ in range(47):
        m=rng.normal(0,.035,(3,3))
        p=base+rng.normal(0,.055,(3,3,3))
    terms=[(F(1),np.eye(8))]+[(F(float(a)),B) for a,B in
        zip([*m.flat,*p.flat],[*ones.reshape(9,8,8),*pairs.reshape(27,8,8)])]
    assert np.linalg.norm(sum(float(a)*B for a,B in terms)/8-rho)<1e-14
    def moment(W):
        return sum(a*int(np.trace(B@W).real) for a,B in terms)/8
    A=P-Q
    def endpoints(W):
        return moment(W),moment(A@W@A)/2
    coords=[endpoints(w) for w in [*ones[0],*ones[1],*pairs[0].reshape(9,8,8)]]
    def det(z):
        t=[a+(b-a)*z for a,b in coords]
        return determinant([[t[6+3*i+j]-t[i]*t[3+j] for j in range(3)] for i in range(3)])
    # det has degree at most four by multilinearity and rank-one quadratic term.
    # Recover its Bernstein coefficients on 0 <= z <= 1/2 by exact elimination.
    sub=[]
    for i in range(5):
        a=F(i,4)
        sub.append([comb(4,k)*a**k*(1-a)**(4-k) for k in range(5)]+[det(a/2)])
    for i in range(5):
        pivot=sub[i][i]
        sub[i]=[a/pivot for a in sub[i]]
        for k in range(5):
            if i!=k:
                sub[k]=[a-sub[k][i]*b for a,b in zip(sub[k],sub[i])]
    coeff=[r[-1] for r in sub]
    assert all(b<a for a,b in zip(coeff,coeff[1:])) and coeff[0]>0>coeff[-1]
    lo,hi=F(0),F(1,2)
    for _ in range(42):
        mid=(lo+hi)/2
        if det(mid)>0:lo=mid
        else:hi=mid
    assert det(lo)>0>det(hi)
    u=-log1p(-2*float((lo+hi)/2))/2
    assert .4<u<.8
    return dict(bernstein=list(map(str,coeff)),z_bounds=[str(lo),str(hi)],
                strength_approx=round(u,10))
def check():
    failed=[]
    selected=ensemble()
    for idx,rho in selected:
        for lam in [-1,-.5,0,.5,1]:
            for depth in [1,2,4,8]:
                state=evolve(rho,lam,depth*.1)
                assert np.linalg.eigvalsh(state).min()>.04
                for edge,C in enumerate(observe(state)[1]):
                    l,s,r=np.linalg.svd(C)
                    assert min(s)>1e-4
                    if np.linalg.det(l@r)<0:
                        failed.append([idx,lam,depth,edge])
                        assert abs(np.linalg.det(C)+7.210837794e-6)<1e-13
                        assert abs(s.min()-.0009280840)<1e-10
    assert failed==[[46,-1,8,0]]
    print(json.dumps(dict(central_settings=240,edges_checked=720,
        failed_candidate_lambda_depth_edge=failed,crossing=root(dict(selected)[46])),indent=2))
if __name__=='__main__':
    check()
