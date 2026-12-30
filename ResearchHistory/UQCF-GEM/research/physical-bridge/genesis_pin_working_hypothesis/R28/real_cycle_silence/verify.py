from itertools import product
from collections import Counter
import sympy as s
I=s.I
def ck(c,msg):
    if not c: raise RuntimeError(msg)
def sm(x): return s.simplify(x)
def mat(x): return x.applyfunc(sm)
eye=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Z=s.diag(1,-1); J=X*Z
P=[s.kronecker_product(a,b) for a,b in product((eye,X,Z,J),repeat=2)]
Q=[q for q in P if q.T==q]
ck(len(Q)==10 and all(q.H*q==s.eye(4) for q in Q),"10 forms")
ck(all(s.trace(a.H*b)==(4 if i==j else 0) for i,a in enumerate(Q) for j,b in enumerate(Q)),"Frobenius basis")
ck(all(u.T*q*u in (q,-q) for u,q in product(P,Q)),"covariance")
def frames(Q):
    v=[]
    for e,_,basis in Q.eigenvects():
        v.extend([q if e==1 else I*q for q in s.GramSchmidt(basis,True)])
    T=s.Matrix.hstack(*v)
    ck(mat(T.H*T)==s.eye(4) and mat(T.T*Q*T)==s.eye(4),"Takagi")
    return T
T0=frames(s.kronecker_product(J,J))
L=[mat(T0*frames(q).H) for q in Q]
ck(all(mat(l.T*s.kronecker_product(J,J)*l)==q for l,q in zip(L,Q)),"tensor coordinate identity")
def cycle_data(rays):
    n=len(rays)
    G=mat(s.Matrix.hstack(*rays).H*s.Matrix.hstack(*rays))
    ph={0:s.Integer(1)}; tree=set(); fringe=[0]
    while fringe:
        a=fringe.pop(0)
        for b in range(n):
            if a!=b and G[a,b]!=0 and b not in ph:
                # unit-phase unnecessary: unnormalised gauge weights make tree product positive.
                ph[b]=sm(ph[a]*s.conjugate(G[a,b]))
                fringe.append(b); tree.add(tuple(sorted((a,b))))
    connected=len(ph)==n
    if not connected: return connected,False,None,None
    edges=[(i,j) for i in range(n) for j in range(i+1,n) if G[i,j]!=0]
    # Congruence by nonzero complex gauges preserves reality of phase products.
    # After tree edges are made positive, each non-tree real condition is exactly its fundamental-cycle test.
    bad=sum(sm(s.im(s.conjugate(ph[i])*G[i,j]*ph[j]))!=0 for i,j in edges if (i,j) not in tree)
    tri=0
    for a,b,c in product(range(n),repeat=3):
        if sm(s.im(G[a,b]*G[b,c]*G[c,a]))!=0: tri+=1
    return connected,bad==0,bad,tri
def analyze(seed,label):
    rays=[u*seed for u in P]; n=sm((seed.H*seed)[0])
    ck(s.Matrix.hstack(*rays).rank()==4,"span")
    ck(mat(sum((r*r.H/n for r in rays),s.zeros(4))/16)==s.eye(4)/4,"twirl")
    data=cycle_data(rays)
    c2=[]
    avg=[]
    for q,l in zip(Q,L):
        c=[sm(s.Abs((r.T*q*r)[0])**2/n**2) for r in rays]
        ck(len(set(c))==1,"orbit concurrence")
        c2.append(c[0])
        # independent physical tensor coordinate calculation; no supplied partition in theorem, enumerate all ten.
        A=[];B=[]
        for r in rays:
            v=mat(l*r)
            m=s.Matrix(2,2,list(v))
            a=mat(m*m.H/n);b=mat(m.T*m.conjugate()/n)
            ck(sm(s.trace(a*a))==1-c[0]/2 and sm(s.trace(b*b))==1-c[0]/2,"direct marginal purity")
            A.append(a);B.append(b)
        aa=mat(sum(A,s.zeros(2))/16);bb=mat(sum(B,s.zeros(2))/16)
        ck(aa==bb==eye/2,"marginal means")
        # For traceless Hermitian 2x2 difference, trace distance squared = Tr(D^2)/2.
        # Algebraic pair average over all 16^2 pairs by exact bilinear expansion;
        # this avoids slow redundant symbolic pair operations.
        dA=sm(sum(s.trace(a*a) for a in A)/16-s.trace(aa*aa))
        dB=sm(sum(s.trace(b*b) for b in B)/16-s.trace(bb*bb))
        ck(dA==dB==(1-c[0])/2,"pair distance squared")
        avg.append(dA)
    ck(sum(c2)==4 and sum(avg)==3,"Parseval/average")
    silence=sum(c==1 for c in c2)
    ck(silence==int(data[1]),"real-cycle iff silent")
    V=s.eye(4)[[2,0,3,1],:]; phases=(1,I,-1,-I)
    changed=[phases[i%4]*V*r for i,r in enumerate(rays)]
    ck(cycle_data(changed)==data,"coordinate and phase gauge")
    ck(all(sm(s.Abs((r.T*(V*q*V.T)*r)[0])**2/n**2)==c for q,c in zip(Q,c2) for r in changed),"form gauge")
    # Pairwise overlap squared colors; proof of full projective group only when singleton labels span.
    colors=[sm(s.Abs((seed.H*r)[0])**2/n**2) for r in rays]
    counts=Counter(colors[1:]); single=[i for i in range(1,16) if counts[colors[i]]==1 and colors[i]!=1]
    span={0}
    for h in single: span|={h^j for j in span}
    ck(all(sm(s.Abs((rays[i].H*rays[j])[0])**2/n**2)==colors[i^j] for i,j in product(range(16),repeat=2)),"orbit color identity")
    print(label,"norm",n,"connected/real-cycle/bad fundamental/imaginary ordered triangles",data)
    print(label,"concurrence squared",c2,"sum",sum(c2),"silent",silence,"distinct ray",colors[1:].count(1)==0)
    print(label,"local pair-mean squared distances",avg,"sum",sum(avg),"singleton-generated color group size",len(span))
    return data,silence
complex_out=analyze(s.Matrix([1+2*I,3+5*I,7+11*I,13+17*I]),"complex")
real_out=analyze(s.Matrix([1,3,7,13]),"real")
ck(complex_out[0][0] and not complex_out[0][1] and complex_out[1]==0,"complex rejecting control")
ck(real_out[0][0] and real_out[0][1] and real_out[1]==1,"real silent control")
# Connectedness removal: orthonormal basis, all diagonal phase conjugations fix all four rays.
basis=[s.eye(4)[:,i] for i in range(4)]
ck(not cycle_data(basis)[0],"disconnected")
ck(all(sm(s.Abs((r.T*q*r)[0])**2)==1 for r in basis for q in [s.eye(4),s.diag(1,-1,1,-1)]),"two distinct silent forms")
# Product seed: the projective orbit is disconnected and only four distinct rays; four silent forms.
seed=s.Matrix([1,0,0,0]);rays=[u*seed for u in P]
ck(not cycle_data(rays)[0],"product disconnected")
ck(sum(sm(s.Abs((seed.T*q*seed)[0])**2)==1 for q in Q)==4,"product silent count")
print("Disconnected control: two diagonal conjugations; product orbit four silent forms; no identity exclusion.")
