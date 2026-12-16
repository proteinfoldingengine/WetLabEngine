"""Exact verification on all 25 charts. Python 3.10+ with SymPy."""
import contextlib, io, runpy
from pathlib import Path
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
source=Path(__file__).resolve().parents[1]/"kl_record_response/check.py"
log=io.StringIO()
with contextlib.redirect_stdout(log):
    env=runpy.run_path(str(source))
assert log.getvalue()==source.with_name("results.txt").read_text()
sp,charts,moves,owners,row,branch,ket,eq,prob,rotation,f,g,u,v,even,odd=(
    env[k] for k in "sp charts moves owners row branch ket eq prob rotation f g u v even odd".split())
A,B=env["A"],env["B"]
print("prior 25-chart response audit reproduced")
I=sp.eye(25)
def verify(U):
    assert eq(U.T*U,I)
    for w in (row,branch):
        assert eq(w*U,U*w)
    for t in charts:
        if not moves[t]:
            assert eq(U*ket(t),ket(t))
def parent_count(t):
    return sum(x in y for y in t for x in (1,2))
def transfer(a,b,vs=(1,2,3,4)):
    return any(set(x).isdisjoint(y) for x,y in zip(owners(a,vs),owners(b,vs)))
def le(a,b):
    return all(set(x)<=set(y) for x,y in zip(a,b))
def audit(U,comparable):
    verify(U)
    touched=0
    for i,j in product(range(25),repeat=2):
        if U[i,j]==0 or i==j:
            continue
        touched+=1
        a,b=charts[i],charts[j]
        assert not transfer(a,b)
        if comparable:
            assert le(a,b) or le(b,a)
        else:
            assert sum(map(len,a))==sum(map(len,b))
    return touched

# Two possible short-row incidences for leaf 3, fixed leaf 4 in row two.
X=((0,1),(0,1,2,3,4))
Y=((0,1,3),(0,1,2,4))
M=((0,1,3),(0,1,2,3,4))
N=((0,1,2,3),(0,1,2,3,4))
assert [len(moves[z]) for z in (X,Y,M,N)]==[1,1,2,3]
assert owners(X,(1,2,4))==owners(Y,(1,2,4))
assert owners(M,(3,4))==owners(N,(3,4))
assert all(le(x,z) for x in (X,Y) for z in (M,N))
assert all(s in moves[M] for s in (X,Y)) and M in moves[N]
seen=set()
for a,b in [(sp.sqrt(2)/2,sp.sqrt(2)/2),(sp.S(1),sp.S(0))]:
    U=I.copy()
    seen.clear()
    for W in (I,row,branch,row*branch):
        x,y,m,n=[W*ket(z) for z in (X,Y,M,N)]
        for z in (x,y,m,n):
            idx=list(z).index(1)
            assert idx not in seen
            seen.add(idx)
            U-=z*z.T
        J=m*(a*x+b*y).T+n*(b*x-a*y).T
        U+=J+J.T
    assert len(seen)==16
    edges=audit(U,True)
    plus=U*(ket(X)+ket(Y))/sp.sqrt(2)
    minus=U*(ket(X)-ket(Y))/sp.sqrt(2)
    gap=sp.simplify(prob(minus,lambda z:parent_count(z)==4)-
                    prob(plus,lambda z:parent_count(z)==4))
    assert gap==2*a*b
    print("comparable support",edges,"off-diagonal terms, exclusive flips 0, parent gap",gap)

# Exchange spare ancestor memberships while keeping both leaf allocations.
U=I.copy()
for j,t in enumerate(charts):
    if owners(t,(3,4)) not in (owners(A,(3,4)),owners(B,(3,4))):
        continue
    if parent_count(t)!=3:
        continue
    other=[z for z in charts if z!=t and owners(z,(3,4))==owners(t,(3,4)) and parent_count(z)==3]
    z,=other
    U[:,j]=ket(z)
print("count-preserving permutation, moved",audit(U,False),"exclusive flips 0")

# Only the fully duplicated leaf pattern can be shared with zero exclusive flips.
tips=(3,4)
all_leaf_sets={owners(t,tips) for t in charts}
allowed=[{owners(t,tips) for t in charts if not transfer(s,t,tips)} for s in (A,B)]
common=allowed[0]&allowed[1]
F,=[t for t in charts if owners(t,tips) in common]
assert common=={((0,1),(0,1))} and len(all_leaf_sets)==9
full=ket(F)
print("owner patterns",len(all_leaf_sets),"zero-flip common patterns",len(common),"shared chart",F)
# Send R+ to a*even + b*full and R- to odd. a^2+b^2=1.
for k in range(21):
    t=sp.Rational(k,20)
    a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
    U=rotation(even,full,a,b)*rotation(u,even,0,1)*rotation(v,odd,0,1)
    verify(U)
    assert eq(U*u,a*even+b*full) and eq(U*v,odd)
    cost=sum(prob(U*ket(s),lambda z:transfer(s,z,tips)) for s in (A,B))/2
    assert cost==(1-a)**2/4
    gap=prob(U*u,lambda z:parent_count(z)==4)-prob(U*v,lambda z:parent_count(z)==4)
    assert gap==b*b==4*(sp.sqrt(cost)-cost)
print("sharp exclusive-flip bound, 21 exact unitary cases, final cost",cost,"contrast",gap)
