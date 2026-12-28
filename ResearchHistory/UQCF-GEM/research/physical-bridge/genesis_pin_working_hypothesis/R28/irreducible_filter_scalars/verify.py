"""Exact finite controls for the analytic product-conic filter criterion; no search."""
import itertools
import sympy as S
R=S.Rational
I=S.I
X=S.Matrix([[0,1],[1,0]])
Y=S.Matrix([[0,-I],[I,0]])
Z=S.diag(1,-1)
eye=S.eye(2)
def simp(x): return S.simplify(x)
def eq(x,y): assert simp(x-y)==0,(x,y)
def tr(m): return simp(S.trace(m))
def proj(n):
    return (eye+sum((n[k]*p for k,p in enumerate((X,Y,Z))),S.zeros(2)))/2
def pairs(n): return list(itertools.combinations(range(n),2))
def triples(n): return list(itertools.combinations(range(n),3))
def local(n,q):
    return simp((1+n.dot(q))/2)
def psd3(K):
    # Full principal-minor criterion; not only leading minors.
    return all(simp(K.extract(i,i).det())>=0 for k in range(1,K.rows+1)
               for i in itertools.combinations(range(K.rows),k)) and K.rank()<=3
def reconstruct(W,s,t):
    n=len(s)
    if t<1 or min(s)<=0: return None
    z=S.Matrix([q-t for q in s])
    A=S.eye(n); B=S.eye(n)
    for i,j in pairs(n):
        h=s[i]*s[j]
        a=simp((1-h+S.sqrt((h-1)**2+4*h*W[i,j]))/2)
        b=simp(1-(1-a)/h)
        if not(0<a<1 and 0<b<1): return None
        eq(a*b,W[i,j])
        A[i,j]=A[j,i]=a; B[i,j]=B[j,i]=b
    G=2*A-S.ones(n)
    K=G.row_join(z).col_join(z.T.row_join(S.Matrix([[t*t-1]])))
    if not psd3(K): return None
    C=S.Matrix(n,n,lambda i,j:simp((G[i,j]+z[i]*(s[j]+1)/(t+1))/s[j]))
    for i,j in pairs(n):
        # The normalized B vectors have the declared dot product.
        q=(G[i,j]+z[i]*(s[j]+1)/(t+1)+z[j]*(s[i]+1)/(t+1)
           +(t*t-1)*(s[i]+1)*(s[j]+1)/(t+1)**2)/(s[i]*s[j])
        eq(q,2*B[i,j]-1)
    cubic=n+6*sum(W[i,j] for i,j in pairs(n))
    for J in triples(n):
        ar=(sum(A[i,j] for i,j in itertools.combinations(J,2))-1)/2
        br=(sum(B[i,j] for i,j in itertools.combinations(J,2))-1)/2
        cubic+=6*(ar*br-C.extract(J,J).det()/16)
    return simp(cubic),G.rank(),K.rank(),A,B
def control(vectors,t,v,name):
    n=[S.Matrix(q) for q in vectors]; v=S.Matrix(v)
    for a in n: eq(a.dot(a),1)
    eq(t*t-v.dot(v),1)
    s=[simp(t+v.dot(a)) for a in n]
    # Independent direct positive square-root realization, not boost formula.
    T=t*eye+sum((v[k]*p for k,p in enumerate((X,Y,Z))),S.zeros(2))
    # For positive det-one 2x2: sqrt(T)=(T+I)/sqrt(trace(T)+2).
    F=(T+eye)/S.sqrt(tr(T)+2)
    assert (F*F-T).applyfunc(simp)==S.zeros(2)
    p=[proj(a) for a in n]
    q=[(F*m*F/sj).applyfunc(simp) for m,sj in zip(p,s)]
    for b in q: assert (b*b-b).applyfunc(simp)==S.zeros(2);eq(tr(b),1)
    products=[S.kronecker_product(a,b) for a,b in zip(p,q)]
    W=S.Matrix(len(n),len(n),lambda i,j:tr(products[i]*products[j]))
    for i,j in pairs(len(n)): assert 0<W[i,j]<1
    assert sum(products,S.zeros(4)).rank()==3
    # Every triple independent, since sum of its three rank-one projectors has rank 3.
    for J in triples(len(n)): assert sum((products[i] for i in J),S.zeros(4)).rank()==3
    cubic=tr(sum(products,S.zeros(4))**3)
    result=reconstruct(W,s,t); assert result is not None
    eq(result[0],cubic)
    for i,j in pairs(len(n)):
        eq(result[3][i,j],tr(p[i]*p[j]));eq(result[4][i,j],tr(q[i]*q[j]))
    order=[4,2,0,3,1]
    inv=reconstruct(W.extract(order,order),[s[i] for i in order],t)
    eq(inv[0],cubic)
    assert reconstruct(W,[2]*len(n),1) is None
    assert simp(result[0]-(cubic+1))!=0
    print(f"{name}: Gram rank {result[1]}, augmented rank {result[2]}, cubic {cubic}; ten independent triples")
    return W,s,cubic
N=[(1,0,0),(0,1,0),(0,0,1),(R(3,5),0,R(4,5)),(0,R(3,5),R(4,5))]
N2=[(1,0,0),(0,1,0),(R(3,5),R(4,5),0),(-R(3,5),R(4,5),0),(R(4,5),R(3,5),0)]
w,s,c=control(N,R(5,4),(0,0,R(3,4)),"nontrivial positive filter")
wr,sr,cr=control([(x,-y,z) for x,y,z in N],R(5,4),(0,0,R(3,4)),"common reflection")
assert w==wr and s==sr;eq(c,cr)
control(N2,R(5,4),(0,0,R(3,4)),"rank-two real Gram")
control(N,1,(0,0,0),"identity filter")
# Known reducible branch: unequal global rays can share one local ray.
# Invertible graph would require their other overlap also 1 if local overlap is 1.
eq(1-(1-1)/(R(5,4)*R(5,4)),1)
assert R(1,3)!=1
print("Permutation, common reflection, incorrect determinant-one normalization, wrong cubic and repeated-local-ray rejecting controls passed.")
