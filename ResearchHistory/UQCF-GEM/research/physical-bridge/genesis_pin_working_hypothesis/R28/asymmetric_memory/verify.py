"""Independent preimage, determinant, graph and exact matrix diagnostics."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from hashlib import sha256
import sys

def interior(x,y,n):
    z=F(x.numerator+y.numerator,x.denominator+y.denominator)
    if z.denominator<=n:
        yield from interior(x,z,n)
        yield z
        yield from interior(z,y,n)

def reconstruct():
    yield "asymmetric-memory-v1|p|t|det0|collision|bias|regime"
    for p in interior(F(1,2),F(1),16):
        q=1-p
        for t in [F(0),*interior(F(0),F(1),10),F(1)]:
            # Rank-one block diagonal entries x,y, squared off-diagonal xy.
            x,y=q*t,q*(1-t)
            a,b=p-x,q-y
            d=a*b-x*y
            z=(a-q)*(b-q)-x*y
            s=(a-x)*(b-y)-4*x*y
            assert a+b==p and x+y==q and d>=0 and z<=0
            if not d:
                r="rank2"
            elif not z:
                r="collision"
            elif s>=0 and a>=x and b>=y:
                r="baseline"
                assert p>F(2,3)
            else:
                r="gain"
            yield "|".join(map(str,(p,t,d,z,s,r)))

def original():
    sites=((0,0,0),(0,0,1),(1,1,2),(1,2,3))
    def misses(idx,fn):
        errors=0
        for label in set(row[idx] for row in sites):
            counts=Counter(fn[b] for a,b,c in sites if (a,b,c)[idx]==label)
            errors+=sum(counts.values())-max(counts.values())
        return errors
    counts=Counter((misses(0,f),misses(2,f)) for f in product(range(2),repeat=3))
    assert counts=={(0,0):4,(1,0):4}
    assert misses(0,(0,1,2))==1 and misses(2,(0,1,2))==0
    special=[s for s in sites if s[1] in (1,2)]
    assert len({s[0] for s in special})==1 and len({s[2] for s in special})==2
    assert len({(a,b,c) for a,b,c in product(range(4),repeat=3)})==64
    print("B functions: (A,C) errors in quarters",sorted(counts.items()))

# Real matrices stored as rational part plus sqrt(11) times rational part.
def mat(fn):
    return tuple(tuple(F(fn(i,j)) for j in range(4)) for i in range(4))
zero=mat(lambda i,j:0)
identity=mat(lambda i,j:int(i==j))
def mul(x,y):
    return mat(lambda i,j:sum(x[i][k]*y[k][j] for k in range(4)))
def lin(x,y,m=1):
    return mat(lambda i,j:x[i][j]+m*y[i][j])
def tr(x):
    return sum(x[k][k] for k in range(4))
def moments(M):
    x,y=identity,zero
    a,b=M
    for _ in range(4):
        x,y=lin(mul(x,a),mul(y,b),11),lin(mul(x,b),mul(y,a))
        assert tr(y)==0
        yield tr(x)
def marg(x):
    return tuple(tuple(sum(x[2*i+k][2*j+k] for k in range(2))
                       for j in range(2)) for i in range(2))
def flip(x):
    r=(0,2,1,3)
    return mat(lambda i,j:x[r[i]][r[j]])
def scaled(rows,n):
    return mat(lambda i,j:F(rows[i][j],n))
def marker(v):
    return mat(lambda i,j:F(v[i//2]*v[j//2]*int(i%2==j%2),2*sum(a*a for a in v)))
def det(x):
    return x[0][0]*x[1][1]-x[0][1]*x[1][0]

def quantum():
    x,y=marker((1,1)),marker((2,1))
    markers=(x,y,flip(x),flip(y))
    assert [(a,b) for a,b in combinations(range(4),2)
            if mul(markers[a],markers[b])!=mul(markers[b],markers[a])]==[(0,1),(2,3)]
    r=scaled(((28,-6,0,0),(-6,12,0,0),(0,0,12,6),(0,0,6,3)),55)
    h=scaled(((11,0,0,0),(0,5,1,0),(0,1,5,0),(0,0,0,1)),22)
    j=mat(lambda i,k:F(1,22) if {i,k}=={0,3} else 0)
    grams=[]
    p,q=F(8,11),F(3,11)
    for a,b in ((r,zero),(flip(r),zero),(h,j)):
        assert list(moments((a,b)))==[sum(F(m,11)**n for m in (6,3,2)) for n in range(1,5)]
        assert marg(a)==marg(flip(a))==((p,0),(0,q))
        assert marg(b)==marg(flip(b))==((0,0),(0,0))
        assert all(tr(mul(b,m))==0 for m in markers)
        grams.append([tr(mul(k,l)) for k,l in combinations((*markers,a),2)])
    assert len(grams[0])==10 and grams[0]==grams[1]==grams[2]
    # Heavy minus light subnormalized restrictions, for each carrier.
    heavy=mat(lambda i,k:r[i][k] if i<2 and k<2 else 0)
    light=lin(r,heavy,-1)
    # Null light sector is the symmetric odd line of weight q.
    nullLight=mat(lambda i,k:q/2 if i in (1,2) and k in (1,2) else 0)
    assert lin(mul(h,nullLight),mul(j,nullLight))==mat(lambda i,k:q*nullLight[i][k])
    assert mul(j,nullLight)==zero
    def errors(total,minor):
        delta=lin(total,minor,-2)
        result=[]
        for m in (delta,flip(delta)):
            z=marg(m)
            if det(z)<0:
                assert z==((p,0),(0,-q))
                result.append(F(0))
            else:
                assert z[0][0]>=0 and z[1][1]>=0
                result.append(q)
        return tuple(result)
    assert errors(r,light)==(0,q) and errors(flip(r),flip(light))==(q,0)
    assert errors(h,nullLight)==(q,q)
    diff=mat(lambda i,k:heavy[i][k]/p-light[i][k]/q)
    assert -det(marg(flip(diff)))==F(5,16)
    print("matched spectra, margins, ten overlaps; A,B errors (0,3/11) (3/11,0) (3/11,3/11)")
    f=scaled(((10,3,0,0),(3,10,0,0),(0,0,9,0),(0,0,0,1)),30)
    assert list(moments((f,zero)))==[sum(F(m,30)**n for m in (13,9,7,1)) for n in range(1,5)]
    assert det(marg(f))==det(marg(flip(f)))==F(2,9)
    diff=mat(lambda i,k:f[i][k] if i<2 else -f[i][k])
    assert det(marg(flip(diff)))==0 and tr(diff)==F(1,3)
    print("rank four at 2/3: equal spectra locally, second bias PSD singular")

def main():
    rows=list(reconstruct())
    def pack(lines):
        return ("\n".join(lines)+"\n").encode()
    expected=pack(rows)
    raw=Path(sys.argv[1]).read_bytes()
    if raw!=expected:
        raise ValueError("header, order, coverage or values differ")
    print("rows",len(rows)-1,"bytes",len(raw),"sha256",sha256(raw).hexdigest())
    print("regimes",sorted(Counter(r.split("|")[-1] for r in rows[1:]).items()))
    print("baseline equality",sum(r.endswith("|0|baseline") for r in rows))
    for name,lines in [
        ("missing",rows[:-1]),("duplicate",rows+[rows[-1]]),
        ("substitution",rows[:1]+[rows[2]]+rows[2:]),
        ("invalid t",[rows[0],rows[1].replace("|0|","|2|",1)]+rows[2:]),
        ("provenance",["alien"]+rows[1:]),
        ("wrong determinant",[rows[0],rows[1].replace("|0|0|","|0|1|")]+rows[2:]),
        ("false coverage",[rows[0],*reversed(rows[1:])])]:
        assert pack(lines)!=expected
        print("REJECT",name)
    original()
    quantum()

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    main()
