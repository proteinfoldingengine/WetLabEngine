"""Exact author replay; Python 3 / SymPy; no sampling premise."""
import sympy as s
from itertools import product, permutations
I=s.I
P=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
E=s.eye(3); rho=s.diag(3,3,1,1)/8
assert __debug__
def bloch(z):
    z=s.expand_complex(z); x,y=s.re(z),s.im(z); d=1+x*x+y*y
    return s.Matrix([2*x,2*y,1-x*x-y*y])/d
def op(x,y):
    return s.diag(sum((x[i]*P[i] for i in range(3)),s.zeros(2)),sum((y[i]*P[i] for i in range(3)),s.zeros(2)))
def words_rank(gens,k):
    words=[s.eye(4)]; layer=words[:]
    for _ in range(k):
        layer=[s.expand(w*g) for w,g in product(layer,gens)]; words+=layer
    cols=[]
    for w in words:
        for h in [(w+w.H)/2,(w-w.H)/(2*I)]:
            h=h.applyfunc(s.expand_complex)
            cols.append(s.Matrix([s.re(h[i,j]) for i in range(4) for j in range(4)]+[s.im(h[i,j]) for i in range(4) for j in range(4)]))
    return s.Matrix.hstack(*cols).rank()
def expected(X,Y):
    T=Y*X.inv(); K=T.det()*T.inv().T
    r=(T-K).rank(); center=1 if T.T*T==E else 2
    return (4,center+3+r,4 if T.T*T==E and T.det()==1 else 8),r

def check(X,Y,label):
    pred,r=expected(X,Y); A=[op(X[:,i],Y[:,i]) for i in range(3)]
    direct=tuple(words_rank(A,k) for k in (1,2,3))
    assert direct==pred,(label,pred,direct)
    assert words_rank(A+[rho],2)==8
    # All signed permutations of the paired columns (both blocks together).
    for p in permutations(range(3)):
        for signs in product([-1,1],repeat=3):
            M=E[:,list(p)]*s.diag(*signs)
            assert expected(X*M,Y*M)==(pred,r)
    print(label, 'r=',r,'degrees=',direct,'with_rho_degree2=8')
    return A
x=[bloch(z) for z in (0,1+I,1-I,2*I)]
y=[bloch(z) for z in (0,2,-1+I,1+I)]
# The prior witness sign masks encode signs of the global role labels.
masks=(0,13,0,7); R=s.Matrix([[1,0,0],[0,0,1],[0,-1,0]])
for f in range(4):
    roles=[i for i in range(4) if i!=f]
    X=s.Matrix.hstack(*(x[i] for i in roles)); Y=s.Matrix.hstack(*((-1)**((masks[f]>>i)&1)*y[i] for i in roles))
    if f in (2,3): Y=R*Y
    A=check(X,Y,'face'+str(f))
    assert all(s.expand(a*a)==s.eye(4) and s.expand(a*rho-rho*a)==s.zeros(4) for a in A)
check(E,E,'proper orthogonal')
check(E,s.diag(1,1,-1),'improper orthogonal')
check(E,s.diag(2,2,1),'anisotropic two zero differences')
check(E,s.diag(2,3,5),'anisotropic full difference')
check(E,s.diag(6,2,3),'anisotropic one zero difference')
# Exact matched-spectrum control is stronger than equality of eigenvalues:
# simultaneous conjugation of an existing face by a block unitary leaves rho itself fixed.
U=s.diag(P[0],P[2]); assert U*U.H==s.eye(4) and U*rho*U.H==rho
# A finite noncentral set need not be shared; distinct relative axes with the same local Gram.
A=op(E[:,0],E[:,0]); B=op(E[:,1],E[:,1]); assert A!=B and A!=-B
assert A*A==B*B==s.eye(4) and s.trace(rho*A)==s.trace(rho*B)==0
print('432 signed-permutation rank controls; 9 direct matrix-span cases; rho and silent-sign controls PASS')
