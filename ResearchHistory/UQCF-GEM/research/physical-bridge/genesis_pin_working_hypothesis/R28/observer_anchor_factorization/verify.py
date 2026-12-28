import sympy as S
from itertools import product
import json, hashlib
R=S.Rational
I=S.I
b=[S.eye(4)[:,j] for j in range(4)]
P=lambda x:x*x.H
simp=lambda m:m.applyfunc(S.simplify)
trA=lambda m:S.Matrix(2,2,lambda i,j:S.simplify(sum(m[2*i+k,2*j+k] for k in range(2))))
trE=lambda m:S.Matrix(2,2,lambda i,j:S.simplify(sum(m[2*k+i,2*k+j] for k in range(2))))
weights=[R(1,2),R(1,3),R(2,3)]
angles=[(1,0),(0,1),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(S.sqrt(2)/2,S.sqrt(2)/2)]
phases=[1,-1,I,-I]
Z=S.diag(1,1,0,0)
def check_U(U):
    assert simp(U.H*U)==S.eye(4)
def calc(p,c,s,z,swap):
    U=S.Matrix.hstack(b[0],c*b[1]+z*s*b[2],-S.conjugate(z)*s*b[1]+c*b[2],b[3])
    check_U(U)
    u=[b[0],b[3]][::(-1 if swap else 1)]
    v=[b[1],b[2]][::(-1 if swap else 1)]
    # blocks in fixed W,X order; a coordinate change only on K
    a=S.Matrix.vstack(*[S.sqrt(w/2)*x for w,cols in [(p,u),(1-p,v)] for x in cols])
    coords=S.Matrix.vstack(*[simp(U.H*a[k:k+4,0]) for k in range(0,16,4)])
    restored=simp(S.diag(U,U,U,U)*coords)
    assert restored==a and S.simplify((a.H*a)[0])==1
    assert simp(P(restored)-P(a))==S.zeros(16)
    # dephased W,X blocks, all abstract block laws retained
    for k in range(0,16,4):
        assert simp(U*P(coords[k:k+4,0])*U.H-P(a[k:k+4,0]))==S.zeros(4)
    assert all(simp(U.H*x)==x for x in u)
    ar=[trA(P(simp(U.H*x))) for x in u]
    er=[trE(P(simp(U.H*x))) for x in u]
    assert S.trace(ar[0]*ar[1])==0 and S.trace(er[0]*er[1])==0
    vr=[trA(P(simp(U.H*x))) for x in v]
    delta=simp(vr[0]-vr[1]); assert delta[0,1]==delta[1,0]==0
    d=S.Abs(delta[0,0]); expected=S.Abs(c*c-s*s)
    assert S.simplify(d-expected)==0
    accuracy=S.simplify(sum(S.trace(ar[j]*vr[j]) for j in range(2))/2)
    assert S.simplify(accuracy-c*c)==0
    transported=simp(U*Z*U.H)
    assert all(transported*x==Z*x for x in u)
    assert S.simplify((b[1].H*transported*b[1])[0]-c*c)==0
    return [str(p),str(c),str(s),str(z),swap,str(d),str(accuracy)]
def scalar_universe():
    out=[]
    for p in weights:
        for c,s in angles:
            for z in phases:
                for swap in (0,1):
                    out.append([str(p),str(c),str(s),str(z),swap,str(S.Abs(c*c-s*s)),str(S.sympify(c*c))])
    return out
def validate(rows):
    assert rows==scalar_universe()
rows=[calc(*args) for args in product(weights,angles,phases,(0,1)) for args in [(args[0],*args[1],args[2],args[3])]]
validate(rows)
for bad in [rows[:-1],rows+[rows[0]],rows[:1]+rows[:1]+rows[2:], [rows[0][:-2]+['0','0']]+rows[1:]]:
    try: validate(bad)
    except AssertionError: pass
    else: raise AssertionError('corrupt rows accepted')
try: check_U(S.diag(1,2,1,1))
except AssertionError: pass
else: raise AssertionError('invalid rotation accepted')
a=S.Matrix.vstack(*b); changed=a.copy(); changed[0]=0
assert P(a)!=P(changed)
print('APF exact rows:',len(rows))
print('matrix vs scalar universe: exact equality; whole pure and abstract blocks invariant')
print('missing, duplicate, substituted, wrong-value, invalid-unitary, changed-state controls: rejected')
print('D range endpoints:',sorted(set(r[-2] for r in rows)))
print('canonical rows SHA256:',hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
