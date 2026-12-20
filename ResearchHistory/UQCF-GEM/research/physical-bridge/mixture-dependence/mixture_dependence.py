"""Exact rational and radical checks. Python 3, SymPy, assertions on."""
import sys,io
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'partner-order'))
with redirect_stdout(io.StringIO()):
    from partner_order import X,Y,rad,K,fits,x,y,Matrix,Q,norm2,sqrt
from itertools import combinations,product
from sympy import simplify,zeros
idx=range(4)
def edges(V):return Matrix.hstack(*(v-V[0] for v in V[1:]))
def contrast(V,c):return sum((v*a for v,a in zip(V,c)),zeros(3,1))
def ball(V):
    # Check every possible affinely independent supporting subset.
    for k in range(1,len(V)+1):
        for S in combinations(V,k):
            a=S[0]
            if k>1:
                B=edges(S)
                if B.rank()<k-1:continue
                G=B.T*B
                w=G.inv()*G.diagonal().T/2
                if min(w)<0 or sum(w)>1:continue
                a=a+B*w
            r=norm2(S[0]-a)
            if all(norm2(v-a)<=r for v in V):return a,r
    raise AssertionError
assert edges(X).rank()==edges(Y).rank()==3
assert ball(X)[1]==rad[x] and ball(Y)[1]==rad[y]
assert all(rad[k]<1 for k in rad if k!=x)
assert rad[x]>1 and rad[x]<Q(11,10)**2 and rad[y]<Q(9,10)**2
assert K[x]<K[y]
print('Original affine ranks: X=3 Y=3. Each sector feasible alone.')
for i in idx:
    face=[j for j in idx if j!=i]
    V=[Y[j] for j in face]
    B=edges(V)
    w=(B.T*B).inv()*B.T*(Y[i]-V[0])
    W=Y.copy()
    W[i]=V[0]+B*w
    assert B.T*(Y[i]-W[i])==zeros(2,1)
    assert edges(W).rank()==2
    assert all(edges(s).rank()==2 for s in combinations(W,3))
    c=Matrix.hstack(*W).col_join(Matrix.ones(1,4)).nullspace()[0]
    assert sum(c)==0 and all(z!=0 for z in c)
    c=c/sum(z for z in c if z>0)
    assert contrast(W,c)==zeros(3,1) and norm2(contrast(X,c))>0
    center,r=ball(W)
    scale2=rad[y]/r
    # Rescaling by sqrt(scale2) matches the original full Y minimum weight.
    for factor2 in (1,scale2):
        assert factor2*r<=rad[y]
        assert (edges(X).T*edges(X)-factor2*edges(W).T*edges(W)).is_positive_definite
        trial=rad.copy()
        for k in (2,3,4):
            for S in combinations(idx,k):
                key='Y'+''.join(str(j+1) for j in S)
                trial[key]=factor2*ball([W[j] for j in S])[1]
        assert all(fits(trial[a],trial[b])==(b in K[a]) for a,b in product(rad,repeat=2))
        if factor2==scale2:assert trial[y]==rad[y]
    print('Projected label',i+1,'signed mixture weights',list(c),'matched scale squared',scale2)
print('All 8 controls: affine ranks 3/2, every triple independent, 484/484 matches each.')
print('PASS')
