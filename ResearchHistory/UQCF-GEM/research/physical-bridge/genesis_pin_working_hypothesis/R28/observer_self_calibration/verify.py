from itertools import product
import sympy as S
R=S.Rational
B=[(0,1),(1,0),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(-R(3,5),R(4,5)),(R(3,5),-R(4,5))]
weights=[R(1,2),R(1,3),R(2,3)]
bits=list(product(range(2),repeat=4))
def ix(b): return bits.index(tuple(b))
def psi(c,s,t):
    v=S.zeros(16,1)
    for x in range(2):
        v[ix((0,x,x,0))]=S.sqrt(1-t)/S.sqrt(2)
        v[ix((1,x,x,0))]=S.sqrt(t)/2
        v[ix((1,x,x,1))]=S.sqrt(t)*c*(-1)**x/2
        v[ix((1,x,1-x,1))]=S.sqrt(t)*s/2
    return v
def clean(M): return M.applyfunc(S.simplify)
def marg(v,keep):
    D=v*v.H; rest=[i for i in range(4) if i not in keep]; k=list(product(range(2),repeat=len(keep)))
    return clean(S.Matrix(len(k),len(k),lambda i,j:sum(D[ix([ (dict(zip(keep,k[i]))|dict(zip(rest,r)))[n] for n in range(4)]),ix([(dict(zip(keep,k[j]))|dict(zip(rest,r)))[n] for n in range(4)])] for r in product(range(2),repeat=len(rest)))))
def gram(v,keep):
    rest=[i for i in range(4) if i not in keep]; k=list(product(range(2),repeat=len(keep))); rr=list(product(range(2),repeat=len(rest)))
    M=S.Matrix(len(k),len(rr),lambda i,j:v[ix([(dict(zip(keep,k[i]))|dict(zip(rest,rr[j])))[n] for n in range(4)])]);return clean(M*M.H)
def conditional(v,w,x):
    M=S.Matrix(2,2,lambda a,e:v[ix((w,x,a,e))]);d=clean(M*M.H);return clean(d/S.trace(d))
def audit(v,c,s,t):
    assert S.simplify((v.H*v)[0])==1
    W=marg(v,[0]); assert W==S.Matrix([[1-t,S.sqrt(t*(1-t)/2)],[S.sqrt(t*(1-t)/2),t]]).applyfunc(S.simplify)
    for k in ([0,1],[0,2],[0,3]): assert marg(v,k)==gram(v,k)
    assert marg(v,[0,1])==marg(v,[0,2])==clean(S.kronecker_product(W,S.eye(2)/2))
    d0=conditional(v,0,0)-conditional(v,0,1);d1=conditional(v,1,0)-conditional(v,1,1)
    assert S.simplify(S.trace(d0*d0)/2)==1
    assert S.simplify(S.trace(d1*d1)/2-c*c)==0
    fixed=S.simplify((conditional(v,1,0)[0,0]+conditional(v,1,1)[1,1])/2)
    assert S.simplify(fixed-(1+c*c)/2)==0
    # Q=e1, P=e1 iff the wrong-decoder component is nonzero.
    for x in range(2):
        mass=sum(abs(v[ix((1,x,a,1))])**2 for a in range(2)); total=sum(abs(v[ix((1,x,a,e))])**2 for a,e in product(range(2),repeat=2))
        assert S.simplify(mass/total)==R(1,2)
    assert (s==0)==all(v[ix((1,x,1-x,1))]==0 for x in range(2))
    return marg(v,[0,3]),fixed
for t in weights:
    ref=psi(1,0,t); WE=marg(ref,[0,3]); wrong=psi(0,1,t)
    assert S.simplify((ref.H*wrong)[0]-(1-t/2))==0
    assert ref*ref.H!=wrong*wrong.H
    for c,s in B:
        v=psi(c,s,t); m,f=audit(v,c,s,t);assert m==WE
        # simultaneous X/A bit swap and conjugation transport the fixed decoder
        swap=S.Matrix([v[ix((w,1-x,1-a,e))] for w,x,a,e in bits]);assert marg(swap,[0,3])==WE
        assert conditional(swap,1,0)==S.Matrix([[0,1],[1,0]])*conditional(v,1,1)*S.Matrix([[0,1],[1,0]])
        assert marg(v.conjugate(),[0,3])==WE
        assert S.simplify(1-f-(1-c*c)/2)==0 # reversed decoder accuracy
        assert S.diag(*list((v*v.H).diagonal()))!=v*v.H
        assert S.diag(*list(WE.diagonal()))!=WE # dephasing loses W coherence
        print('t=',t,' c=',c,' s=',s,' D=',abs(c),' fixed=',f,' Q=',R(1,2),' P=',R(0) if s==0 else R(1,2),sep='')
    # Wrong evidence: dephased WE cannot substitute for coherent WE.
    assert WE!=S.diag(*list(WE.diagonal()))
print('PASS: 18 exact fixtures; coherent WE collisions; two marginal algorithms; relabel/conjugation, wrong-decoder and dephasing controls')
