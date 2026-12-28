"""Independent preimage enumeration, then exact four-dimensional checks."""
from fractions import Fraction as F
from itertools import combinations, product
from hashlib import sha256
from pathlib import Path
from collections import Counter
import sys

def cells(rows):
    # At bit i, store membership of site i in each label's preimage.
    full=(1<<len(rows))-1
    tables=[]
    for axis in zip(*rows):
        pre=[sum(1<<k for k,t in enumerate(axis) if t==v) for v in range(4)]
        tables.append([sum(b for i,b in enumerate(pre) if m & (1<<i)) for m in range(16)])
    return full,tables

def reconstruct():
    occ=[(0,0,0),(0,0,1),(1,1,2),(1,2,3)]
    # Full joint signatures in the independent model from 6-bit site IDs.
    full=[(k//16,(k//4)%4,k%4) for k in range(64)]
    alt=occ+[(2,3,0),(2,3,1),(3,1,2),(3,2,3)]
    assert all(Counter(x)==dict.fromkeys(range(4),2) for x in zip(*alt))
    domains=[cells(full),cells(alt)]
    def incidence(m,domain):
        unit,lookup=domain
        a,b,c=[x[y] for x,y in zip(lookup,m)]
        return sum(1<<k for k in range(8)
                   if (a if k&4 else unit^a) & (b if k&2 else unit^b) & (c if k&1 else unit^c))
    yield "internal-memory-v1|A|B|C|common|independent|alias"
    _,answers=cells(occ)
    for code in range(4096):
        m=[int(x,16) for x in f"{code:03x}"]
        a,b,c=[q[t] for q,t in zip(answers,m)]
        same=f"{a:04b}"[::-1] if a==b==c else "-"
        yield "|".join([*f"{code:03x}",same,*(f"{incidence(m,w):02x}" for w in domains)])

def mat(f):
    return tuple(tuple(F(f(i,j)) for j in range(4)) for i in range(4))
def mul(x,y):
    return mat(lambda i,j: sum(x[i][k]*y[k][j] for k in range(4)))
def tr(x):
    return sum(x[i][i] for i in range(4))
def dot(x,y):
    return tr(mul(x,y))
def rev(x):
    s=(0,2,1,3)
    return mat(lambda i,j:x[s[i]][s[j]])
def marker(x,y):
    v=(x,y)
    return mat(lambda i,j:F(v[i//2]*v[j//2]*(i%2==j%2),2*(x*x+y*y)))
def margin(x):
    return tuple(tuple(sum(x[2*i+a][2*j+a] for a in range(2))
                       for j in range(2)) for i in range(2))

def quantum():
    x,y=marker(1,1),marker(2,1)
    marks=(x,y,rev(x),rev(y))
    assert [(i,j) for i,j in combinations(range(4),2)
            if mul(marks[i],marks[j])!=mul(marks[j],marks[i])]==[(0,1),(2,3)]
    assert all(tr(m)==1 and mul(m,m)==mat(lambda i,j:m[i][j]/2) for m in marks)
    for r in range(2,9):
        d=r*r+3
        p,q=F(d-2,d),F(2,d)
        pos=mat(lambda i,j:(p if i==0 else q if i==3 else 0) if i==j else 0)
        u,w=(r,0,0,1),(0,1,1,0)
        neg=mat(lambda i,j:F(u[i]*u[j]+w[i]*w[j],d))
        grams=[]
        for state,loss in [(pos,F(0)),(neg,q)]:
            assert rev(state)==state
            assert margin(state)==margin(rev(state))==((p,0),(0,q))
            power=state
            # First four moments determine four eigenvalues for these real symmetric matrices.
            for n in range(1,5):
                assert tr(power)==p**n+q**n
                power=mul(power,state)
            data=marks+(state,)
            grams.append([dot(a,b) for a,b in combinations(data,2)])
            assert grams[-1]==[F(9,20),F(1,4),F(1,4),F(1,4),F(1,4),
                              F(1,4),(4*p+q)/10,F(9,20),F(1,4),(4*p+q)/10]
            # Difference of unnormalized conditional states on the second side.
            delta=[[state[i][j]-state[2+i][2+j] for j in range(2)] for i in range(2)]
            assert delta[0][1]==delta[1][0]==0
            assert (1-abs(delta[0][0])-abs(delta[1][1]))/2==loss
            assert state[0][0]==p-loss/2
            assert state[1][1]+state[2][2]==loss
        assert grams[0]==grams[1]
        print("matched",r,"p",p,"errors",0,q,"joint",pos[0][0],neg[0][0])

def main():
    rows=list(reconstruct())
    data=Path(sys.argv[1]).read_bytes()
    def pack(lines):
        return ("\n".join(lines)+"\n").encode()
    target=pack(rows)
    if data!=target:
        raise ValueError("header, order, coverage or entries differ")
    print("rows",len(rows)-1,"bytes",len(target),"sha256",sha256(data).hexdigest())
    parts=[r.split("|") for r in rows[1:]]
    print("patterns",sorted(Counter(t[3] for t in parts).items()))
    nonconstant=[t for t in parts if t[3] not in ("-","0000","1111")]
    print("nonconstant",len(nonconstant),"all eight signatures",*(sum(t[i]=="ff" for t in nonconstant) for i in (4,5)))
    print("globally identical",*(sum(t[i]=="81" for t in nonconstant) for i in (4,5)))
    assert "5|9|3|1100|ff|81" in rows
    for name,test in [
        ("missing",rows[:-1]),("duplicate",rows+[rows[1]]),
        ("substitution",rows[:1]+[rows[2]]+rows[2:]),
        ("invalid",rows[:1]+["g"+rows[1][1:]]+rows[2:]),
        ("provenance",["wrong-source"]+rows[1:]),
        ("wrong value",rows[:1]+[rows[1].replace("0000","1111")]+rows[2:]),
        ("false coverage",rows[:1]+[rows[1].replace("01|01","ff|ff")]+rows[2:])]:
        assert pack(test)!=target
        print("REJECT",name)
    quantum()
if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    main()
