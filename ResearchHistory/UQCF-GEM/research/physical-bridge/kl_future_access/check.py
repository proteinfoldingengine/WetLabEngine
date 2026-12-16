"""Closed chart access probes. Python 3.10+, standard library only."""
import contextlib, io, runpy
from collections import Counter
from pathlib import Path
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
path=Path(__file__).resolve().parents[1]/"kl_stationarity/audit.py"
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    stock=runpy.run_path(str(path))
assert buf.getvalue()==path.with_suffix(".txt").read_text()
pred,closure,edits,actions,act=[stock[k] for k in
                                ("pred","closure","edits","actions","act")]
print("archived audit matched, renamed sources",len(closure))
mate={}
for (p,t),src in pred.items():
    if len(src)!=2:
        continue
    r,s=sorted(src)
    for a,b in ((r,s),(s,r)):
        assert closure[p,a]=={t} and (p,a) not in mate
        mate[p,a]=b
    assert not list(edits(p,t))
    assert stock["trim"](p,r)==stock["trim"](p,s)==t
print("disjoint source pairs",len(mate)//2)
assert len(mate)==76
renames=0
for (p,r),s in mate.items():
    for g,pi in actions(p,len(r)):
        assert mate[p,act(r,g,pi)]==act(s,g,pi)
        renames+=1
print("exchange covariance checks",renames)

def menu(p,r):
    return {(e["index"],e["leaf"]) for e in edits(p,r)}

# One application of (I+iX)/sqrt(2) on each block. Gaussian integers
# represent the numerator exactly, all denominators are powers of sqrt(2).
def step(col):
    x,y=col
    return (x+1j*y,1j*x+y)

def measure(col,k):
    return tuple(F(int(z.real**2+z.imag**2),2**k) for z in col)

def contrast(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/2

hist=Counter()
for (p,r),s in mate.items():
    if r>s:
        continue
    m,n=menu(p,r),menu(p,s)
    assert len(m)==len(n)==1 and not m&n
    # A named legality test separates both members of every block.
    cols=((1,0),(0,1))
    series=[]
    for k in range(5):
        u,v=cols
        assert sum(a.conjugate()*b for a,b in zip(u,v))==0
        a,b=measure(u,k),measure(v,k)
        assert sum(a)==sum(b)==1
        series.append(contrast(a,b))
        cols=tuple(step(x) for x in cols)
    hist[tuple(map(int,series))]+=1
assert hist=={(1,0,1,0,1):38}
print("uses 0..4, maximal chart contrast",dict(hist))
# Every possible classical continuation on a pair is a postprocessing of
# its two chart probabilities. Check all four deterministic binary maps.
for a in (0,1):
    for b in (0,1):
        u,v=step((1,0)),step((0,1))
        assert sum(x*y for x,y in zip((a,b),measure(u,1)))==sum(
            x*y for x,y in zip((a,b),measure(v,1)))
print("all binary chart postprocessings agree after one use")

# A unitary with rotation cosine 3/5. For each n>0, the real numerator
# of (3+4i)^n is 3 modulo 5 by the recurrence a(n+2)=6a(n+1)-25a(n).
# Its imaginary numerator is 4 modulo 5, so neither component vanishes.
x,y=1,0
for n in range(1,201):
    x,y=3*x-4*y,4*x+3*y
    assert x*x+y*y==25**n and (x%5,y%5)==(3,4)
    assert abs(x*x-y*y)<25**n
print("nonattainment control: first 200 positive powers strictly below perfect")

# No naming needed for the second probe. On each renamed three-source
# block mix the symmetric pair vector and the two-move chart.
p,P,_=stock["cases"][10]
Q,C=[stock["cases"][i][1] for i in (11,12)]
assert mate[p,P]==Q
blocks=set()
for g,pi in actions(p,3):
    a,b,c=[act(z,g,pi) for z in (P,Q,C)]
    assert mate[p,a]==b
    assert [len(menu(p,z)) for z in (a,b,c)]==[1,1,2]
    assert len({stock["trim"](p,z) for z in (a,b,c)})==1
    blocks.add((frozenset([a,b]),c))
assert len(set().union(*(pair|{z} for pair,z in blocks)))==3*len(blocks)
for pair,z in blocks:
    for g,pi in actions(p,3):
        assert (frozenset(act(a,g,pi) for a in pair),act(z,g,pi)) in blocks
def full(col,k):
    a,b=measure(col,k)
    return (a/2,a/2,b)
v,w=(1,0),(0,1)
for k in range(3):
    a,b=full(v,k),full(w,k)
    assert contrast(a,b)==abs(a[2]-b[2])==[1,0,1][k]
    if k==1:
        assert a==b==(F(1,4),F(1,4),F(1,2))
    v,w=step(v),step(w)
print("unnamed menu-size test, renamed blocks",len(blocks),"contrast 1,0,1")
