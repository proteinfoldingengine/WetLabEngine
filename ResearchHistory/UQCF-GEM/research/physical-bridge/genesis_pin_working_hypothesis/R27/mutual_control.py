"""Numerical check of both signs of the curve parameter on each selected branch."""
import mpmath as mp
mp.mp.dps=55
import sympy as S
from itertools import combinations,product
edges=list(combinations(range(4),2))
target=[3844,4770,3490,3490,4770,3844]
def config(x,s,w,t,a,b):
    E=lambda r:mp.exp(1j*r)
    return mp.matrix([[8]*4,[mp.sqrt(3)*z for z in [1,E(x),1j*E(a),1j*E(a+w)]],
                      [mp.sqrt(5)*z for z in [1,-E(s),E(b),-E(b+t)]]])
def trial(omit,seed):
    h=edges.index(omit)
    def eq(*v):
        Q=config(*v)
        G=Q.H*Q
        return [abs(G[i,j])**2-L for k,((i,j),L) in enumerate(zip(edges,target)) if k!=h]+[v[pivot]-step]
    pivot=3 if omit==(0,1) else 1
    for step in [mp.mpf('0.00001'),mp.mpf('-0.00001')]:
        y=mp.findroot(eq,tuple(step*z for z in seed),tol=mp.mpf('1e-48'))
        assert max(map(abs,eq(*y)))<mp.mpf('1e-40')
        Q=config(*y)
        G=Q.H*Q
        a,b=sorted(set(range(4))-set(omit))
        def phase(G,c):return mp.arg(G[a,b]*G[b,c]*G[c,a])
        G0=config(*([0]*6)).H*config(*([0]*6))
        assert all(phase(G,c)*phase(G0,c)>0 for c in omit)
        i,j=omit
        assert abs(abs(phase(G,i))-abs(phase(G,j)))>mp.mpf('1e-14')
        assert abs(abs(G[i,j])**2-target[h])>mp.mpf('1e-12')
        c=mp.lu_solve(Q[:,:3],-Q[:,3])
        weights=[abs(z)**2 for z in c]+[mp.mpf(1)]
        assert min(abs(z/sum(weights)-mp.mpf('0.25')) for z in weights)>mp.mpf('1e-10')
        print(omit,float(step),float(abs(G[i,j])**2),float(weights[0]/sum(weights)))
I=S.I
x,s,w,t,a,b=S.symbols('x s w t a b',real=True)
Q=S.Matrix([[1]*4,[1,1,I,I],[1,-1,1,-1]])
W=S.diag(64,3,5)
G=Q.H*W*Q
V=S.Matrix([[0]*4,[0,x,a,a+w],[0,s,b,b+t]])
D=I*Q.multiply_elementwise(V)
H=D.H*W*Q+Q.H*W*D
def dotL(i,j):return S.expand(2*S.re(G[j,i]*H[i,j]))
m=S.Symbol('m')
roots=S.solve(-354*m**2-60*m+670,m)
count=0
assert [S.expand(G[i,j]*G[j,i]) for i,j in edges]==[3844,4770,3490,3490,4770,3844]
assert len(roots)==2 and len(set(roots))==2
for omit in edges:
    for l,r in product(roots if omit!=(0,1) else [None], roots if omit!=(2,3) else [None]):
        if l is not None and r is not None and l==r:continue
        eq=[dotL(i,j) for i,j in edges if (i,j)!=omit and (i,j) not in [(0,1),(2,3)]]
        if l!=None:eq.append(x-l*s)
        if r!=None:eq.append(w-r*t)
        eq.append(s-1 if l!=None else t-1)
        A,B=S.linear_eq_to_matrix(eq,[x,s,w,t,a,b])
        assert S.simplify(A.det())!=0
        sub=dict(zip([x,s,w,t,a,b],A.inv()*B))
        trial(omit,[mp.mpf(str(S.N(sub[z],55))) for z in (x,s,w,t,a,b)])
