import sympy as s
from itertools import product
R=s.Rational
I=s.I

def outer(v): return v*v.H

def eq(x,y):
    z=x-y
    return all(s.simplify(t)==0 for t in z) if isinstance(z,s.MatrixBase) else s.simplify(z)==0

def norm(v): return s.simplify((v.H*v)[0])

def partial(v, dims, keep):
    inds=list(product(*(range(d) for d in dims)))
    keys=list(product(*(range(dims[i]) for i in keep)))
    drop=[i for i in range(len(dims)) if i not in keep]
    out=s.zeros(len(keys)); index={k:i for i,k in enumerate(keys)}
    for i,x in enumerate(inds):
        if v[i]==0: continue
        for j,y in enumerate(inds):
            if v[j]==0 or any(x[k]!=y[k] for k in drop): continue
            out[index[tuple(x[k] for k in keep)],index[tuple(y[k] for k in keep)]]+=v[i]*s.conjugate(v[j])
    return out.applyfunc(s.simplify)

def stack(vs): return s.Matrix.vstack(*vs)
def projector(vs,n):
    b=s.Matrix.hstack(*vs).columnspace()
    if not b: return s.zeros(n)
    B=s.Matrix.hstack(*b)
    return (B*(B.H*B).inv()*B.H).applyfunc(s.simplify)

def audit(e0,e1,f,weight=R(1,2)):
    n=e0.rows; z=s.zeros(n,1)
    v0=stack([e0,z,z,e1])/s.sqrt(2); v1=stack(f)
    assert eq(norm(v0),1) and eq(norm(v1),1)
    psi=stack([s.sqrt(weight)*v0,s.sqrt(1-weight)*v1]); dims=[2,2,2,n]
    w=partial(psi,dims,[0]); x=partial(psi,dims,[1]); a=partial(psi,dims,[2]);
    assert eq(x,s.eye(2)/2) and eq(a,s.eye(2)/2)
    assert eq(partial(psi,dims,[0,1]),s.kronecker_product(w,x))
    assert eq(partial(psi,dims,[0,2]),s.kronecker_product(w,a))
    Q=s.eye(n)-projector([e0,e1],n); P=projector([f[1],f[2]],n)
    assert eq(P*Q,P) and eq(P*P,P) and eq(P.H,P)
    assert eq(norm(f[1]),norm(f[2]))
    assert eq(norm(P*f[0]),norm(P*f[3]))
    # Conditional E masses for fixed X; independently via partial trace of conditional vectors.
    er=[]; ar=[]
    for x0 in range(2):
        v=stack(f[2*x0:2*x0+2])*s.sqrt(2)
        assert eq(norm(v),1)
        er.append(partial(v,[2,n],[1])); ar.append(partial(v,[2,n],[0]))
        assert eq(er[-1],2*sum((outer(t) for t in f[2*x0:2*x0+2]),s.zeros(n)))
    prob=[s.simplify(s.trace(P*t)) for t in er]
    qp=[s.simplify(s.trace(Q*t)) for t in er]
    assert eq(prob[0],prob[1]) and eq(s.trace(P*outer(e0)),0) and eq(s.trace(P*outer(e1)),0)
    d=s.simplify(s.sqrt(s.trace((ar[0]-ar[1])**2)/2))
    r=s.simplify(norm(f[1])+norm(f[2])); assert (s.simplify(prob[0]-r)).is_nonnegative
    assert (s.simplify(r-(1-d)/2)).is_nonnegative
    return tuple(map(s.simplify,[d,r,*prob,*qp]))

def fixture(kind,q):
    E=[s.eye(4)[:,i] for i in range(4)]; e0,e1,e2,e3=E
    c=s.sqrt((1-q)/2); t=s.sqrt(q/2)
    if kind=='coherent': return e0,e0,[c*e0,t*e2,-t*e2,c*e0]
    if kind=='diagonal': return e0,e1,[c*e1,t*e2,t*e2,c*e0]
    if kind=='leaky_Q': return e0,e1,[c*e3,t*e2,t*e2,c*e0]
    if kind=='independent': return e0,e1,[c*e1,t*e2,I*t*e3,c*e0]
    if kind=='complex':
        u=e2; v=(3*I*e2+4*e3)/5
        return e0,e1,[c*(3*e1+4*u)/5,t*u,t*v,c*(3*e0-4*v)/5]
    raise ValueError(kind)

count=0; relabels=0
for kind in ('coherent','diagonal','leaky_Q','independent','complex'):
    for q in (R(0),R(1,8),R(1,4),R(1,2)):
        e0,e1,f=fixture(kind,q); result=audit(e0,e1,f); count+=1
        if kind in ('coherent','diagonal','leaky_Q','independent'):
            assert result[:4]==(1-2*q,q,q,q)
        if kind=='leaky_Q' and q==R(1,4): print('leaky Q:',result)
        if kind=='complex' and q==R(1,4): print('complex nonorthogonal:',result)
        assert audit(e1,e0,list(reversed(f)),R(1,3))[:4]==result[:4]; relabels+=1
        # E basis phase change and simultaneous target/carrier relabel do not alter probabilities.
        U=s.diag(1,I,-1,-I)
        assert audit(U*e0,U*e1,[U*t for t in f])==result; relabels+=1
print('fixtures',count,'covariance checks',relabels)
# Premise removal: same complement state, perfect vs blind; products fail.
e=s.Matrix([1]); z=s.zeros(1,1)
try:
    audit(e,e,[e/2]*4)
except AssertionError:
    print('reject missing products: PASS')
else: raise AssertionError('missing rejection')
# Duplicate-answer context: P=0, no certificate promised.
assert audit(e,e,[e/s.sqrt(2),z,z,e/s.sqrt(2)])==(1,0,0,0,0,0)
print('duplicate-answer zero certificate: PASS')
# Fixed decoder fails but optimum perfect: same complementary state, swap target mapping.
# This breaks full WX/WA products for E dimension 1; phase-blind decoder is not a loss witness.
try: audit(e,e,[z,e/s.sqrt(2),e/s.sqrt(2),z])
except AssertionError: print('reject phase/decoder-only rival outside premises: PASS')
else: raise AssertionError('missing rejection')
print('All specified exact fixture checks passed; no physical occurrence tested.')
