from fractions import Fraction as F
from itertools import permutations
from math import comb

# Exact Gaussian rational arithmetic; H unnormalized, no sqrt or floating point.
def g(x=0,y=0): return (F(x),F(y))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def conj(x): return (x[0],-x[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def divq(x,q): return (x[0]/q,x[1]/q)
def norm(x): return x[0]**2+x[1]**2
def inner(x,y):
    z=g()
    for a,b in zip(x,y): z=add(z,mul(conj(a),b))
    return z
def gram(v): return [[inner(a,b) for b in v] for a in v]
def weights(H):
    n=len(H)
    return [[norm(H[i][j])/(H[i][i][0]*H[j][j][0]) for j in range(n)] for i in range(n)]
def tri(H,h,i,j):
    return divq(mul(mul(H[h][i],H[i][j]),H[j][h]),H[h][h][0]*H[i][i][0]*H[j][j][0])
def symmetries(H,root):
    n=len(H); W=weights(H); mag=[]; U=[]; A=[]
    for p in permutations(range(n)):
        if any(W[i][j]!=W[p[i]][p[j]] for i in range(n) for j in range(n)): continue
        assert p[root]==root
        mag.append(p)
        a=[tri(H,root,i,j) for i in range(n) for j in range(i+1,n) if root not in (i,j)]
        b=[tri(H,root,p[i],p[j]) for i in range(n) for j in range(i+1,n) if root not in (i,j)]
        if a==b: U.append(p)
        if a==[conj(x) for x in b]: A.append(p)
    return tuple(map(set,(mag,U,A)))
def reindex(H,p): return [[H[i][j] for j in p] for i in p]
def rephase(H,p):
    return [[mul(mul(conj(p[i]),H[i][j]),p[j]) for j in range(len(H))] for i in range(len(H))]
def transport(P,s): return tuple(P.index(s[i]) for i in P)
def det(M):
    n=len(M); z=g()
    for p in permutations(range(n)):
        t=g(1)
        for i in range(n): t=mul(t,M[i][p[i]])
        if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2:t=mul(t,g(-1))
        z=add(z,t)
    return z

# order h,a,y,b,z; full magnitude graph fixes h,a,y and swaps b,z.
I=tuple(range(5)); S=(0,1,2,4,3)
def rank3():
    return gram([[g(1),g(),g()],[g(2),g(1),g()],[g(1),g(),g(1)],[g(1),g(0,1),g(0,1)],[g(1),g(0,-1),g(0,1)]])
def rank2():
    return gram([[g(1),g()],[g(1),g(1)],[g(2),g(1)],[g(2),g(0,1)],[g(2),g(0,-1)]])
def tree(kind):
    low={(0,1),(0,3),(0,4),(1,2)}
    H=[[g(1) if i==j else g(F(1,20) if tuple(sorted((i,j))) in low else F(1,10)) for j in range(5)] for i in range(5)]
    if kind=="chirality": H[3][4]=g(0,F(1,10));H[4][3]=conj(H[3][4])
    if kind=="robust": H[1][3]=g(0,F(1,10));H[3][1]=conj(H[1][3])
    # strict diagonal dominance in modulus proves PD; independent principal-minor control
    assert all(det([row[:k] for row in H[:k]])[0]>0 for k in range(1,6))
    return H
cases=[("rank3",rank3(),({I,S},{I},set())),("rank2",rank2(),({I,S},{I},{S})),("real",tree("real"),({I,S},{I,S},{I,S})),("chirality",tree("chirality"),({I,S},{I},{S})),("robust",tree("robust"),({I,S},{I},set()))]
assert det([r[:3] for r in cases[0][1][:3]])==g(1)
assert det([r[:2] for r in cases[1][1][:2]])==g(1)
R=cases[0][1]; W=weights(R)
assert [W[0][1],W[0][2],W[1][2],W[3][4]]==[F(4,5),F(1,2),F(2,5),F(1,9)]
assert all(W[i][j]==F(1,3) for i in range(3) for j in (3,4))
assert [tri(R,0,1,j) for j in (3,4)]==[g(F(4,15),F(2,15)),g(F(4,15),-F(2,15))]
assert [tri(R,0,2,j) for j in (3,4)]==[g(F(1,6),F(1,6))]*2
assert [tri(R,0,1,j)[1]*tri(R,0,2,j)[1] for j in (3,4)]==[F(1,45),-F(1,45)]
count=0
for name,H,expected in cases:
    assert all(H[i][j]!=g() for i in range(5) for j in range(i+1,5))
    assert symmetries(H,0)==expected,(name,symmetries(H,0),expected)
    for P in permutations(range(5)):
        Hp=reindex(H,P); ex=tuple({transport(P,s) for s in S0} for S0 in expected)
        assert symmetries(Hp,P.index(0))==ex
        # Fixed exact unit rephase (transported roles). Triangles and weights unchanged.
        Hq=rephase(Hp,[g(1),g(0,1),g(-1),g(0,-1),g(1)])
        assert symmetries(Hq,P.index(0))==ex
        count+=1
    # identity preserves the entire relational object, not just its class.
    assert reindex(H,I)==H
print("PASS exact magnitude stabilizer and unitary/antiunitary lifts: five fixtures")
print("PASS rank-3 conjugation-even signed product 1/45 vs -1/45; rank-2 mirror control")
print(f"PASS {count} transported permutations plus fixed Gaussian unit rephases; rank/PSD, phase-release, identity controls")
