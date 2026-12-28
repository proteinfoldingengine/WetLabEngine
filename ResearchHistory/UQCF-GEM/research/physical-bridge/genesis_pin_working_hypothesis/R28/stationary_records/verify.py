"""Independent reconstruction by equivalence relations. No generator imports."""
from itertools import product, combinations
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import sys

def partitions():
    pairs=list(combinations(range(4),2))
    for rel in product([False,True], repeat=6):
        R={(i,i) for i in range(4)}
        for (i,j),bit in zip(pairs,rel):
            if bit:
                R.update(((i,j),(j,i)))
        if any((a,d) not in R for a,b in R for c,d in R if b==c):
            continue
        reps=[min(j for a,j in R if a==i) for i in range(4)]
        ids=sorted(set(reps))
        yield "".join(str(ids.index(r)) for r in reps),R

def recreate():
    part=dict(partitions())
    assert len(part)==15
    yield "stationary-records-v1|A|B|C|distinct|sizes|AB,BA,AC,CA,BC,CB|coarse-to-fine"
    for key in product(sorted(part),repeat=3):
        a,b,c=(part[k] for k in key)
        valid=len(a&b&c)==4
        sizes=[len(set(k)) for k in key]
        bits=(a>=b,b>=a,a>=c,c>=a,b>=c,c>=b)
        order="-"
        if sorted(sizes)==[2,3,4] and valid:
            i,j,k=sorted(range(3),key=sizes.__getitem__)
            if part[key[i]]>part[key[j]]>part[key[k]]:
                order="ABC"[i]+"ABC"[j]+"ABC"[k]
        yield "|".join((*key,str(int(valid)),"".join(map(str,sizes)),
                       "".join("1" if b else "0" for b in bits),order))

def witnesses():
    # Squared amplitudes suffice for the commuting coordinate resolutions.
    sites=list(product(range(4),repeat=3))
    p={s:Q(s in [(0,0,0),(0,0,1),(1,1,2),(1,2,3)],4) for s in sites}
    marg=lambda r:[[sum(r[s] for s in sites if s[i]==x) for x in range(4)]
                   for i in range(3)]
    m=marg(p)
    assert m==[[Q(1,2)]*2+[0,0],[Q(1,2),Q(1,4),Q(1,4),0],[Q(1,4)]*4]
    q={(x,y,z):m[0][x]*m[1][y]*m[2][z] for x,y,z in sites}
    assert marg(q)==m and sum(q.values())==1 and sum(v>0 for v in q.values())==24
    for i in range(3):
        assert Counter(s[i] for s in sites)==dict.fromkeys(range(4),16)
        assert sum(Q(s[i]+1,160) for s in sites)==1
    # Best decoder errors by maximizing conditional success in each column.
    def risk(r,i,j):
        return 1-sum(max(sum(r[s] for s in sites if s[i]==a and s[j]==b)
                         for a in range(4)) for b in range(4))
    pairs=((0,1),(1,0),(0,2),(2,0),(1,2),(2,1))
    for r,expected in ((p,[0,Q(1,4),0,Q(1,2),0,Q(1,4)]),
                       (q,[Q(1,2),Q(1,2),Q(1,2),Q(3,4),Q(1,2),Q(3,4)])):
        risks=[risk(r,i,j) for i,j in pairs]
        assert risks==expected
        print("minimum errors",*(str(x) for x in risks))
    # On four occupied coordinates use unnormalized psi=(1,1,1,1).
    def mask(*idx):
        return lambda v:tuple(x if i in idx else 0 for i,x in enumerate(v))
    def plus(v):
        u=(v[0]+v[1])*Q(1,2)
        return (u,u,0,0)
    def rest(v):
        return tuple(x-y for x,y in zip(v,plus(v)))
    C=[mask(i) for i in range(4)]
    B=[mask(0,1),mask(2),mask(3)]
    A=[plus,rest]
    def maps(X,Y):
        branches=[op((1,)*4) for op in Y]
        return all(any(a(v)==v for a in X) for v in branches)
    assert maps(A,B) and maps(B,C) and not maps(A,C)
    assert plus(C[0]((1,)*4))!=C[0](plus((1,)*4))
    # Off-sector example: two unoccupied sites 200 and 310. On their span,
    # replace the A resolution by +/- while retaining B's coordinate split.
    # Here 200 and 310 denote (2,0,0) and (3,1,0).
    assert p[2,0,0]==p[3,1,0]==0
    assert plus(mask(0)((1,0,0,0)))!=mask(0)(plus((1,0,0,0)))
    print("PASS adjacent-only failure and off-sector noncommutation")

def main():
    rows=list(recreate())
    canon=("\n".join(rows)+"\n").encode()
    raw=Path(sys.argv[1]).read_bytes()
    def accept(b):
        return b==canon
    if not accept(raw):
        raise ValueError("wrong universe, header, order or values")
    counts=Counter(r.split("|")[-1] for r in rows[1:])
    print("rows",len(rows)-1,"distinct sites",sum(r.split("|")[3]=="1" for r in rows[1:]))
    print("chains",sorted(counts.items()),"total",sum(n for k,n in counts.items() if k!="-"))
    print("sha256",sha256(raw).hexdigest())
    for name,trial in [
        ("missing",rows[:-1]),("duplicate",rows+[rows[1]]),
        ("substitute",rows[:1]+[rows[2]]+rows[2:]),
        ("wrong recovery",[rows[0],rows[1].replace("111111","011111")]+rows[2:]),
        ("invalid partition",[rows[0],"9999"+rows[1][4:]]+rows[2:]),
        ("provenance",["unknown"]+rows[1:]),
        ("false coverage",[rows[0],rows[1].replace("|0|","|1|")]+rows[2:])]:
        assert not accept(("\n".join(trial)+"\n").encode()),name
        print("REJECT",name)
    witnesses()

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("run without optimization")
    main()
