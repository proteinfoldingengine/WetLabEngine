"""R29 G. Exact integer verification. Python 3.11+, standard library.
Represent a + b sqrt(-3) by (a,b). No floating-point comparisons.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
from math import comb
from hashlib import sha256

L = tuple(range(4))
V = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
I = (1,0,0,0,1,0,0,0,1)
Z = (0,)*9
Q = [tuple(3*I[a]-v[a//3]*v[a%3] for a in range(9)) for v in V]
E = [(q,Z) for q in Q]
D = [(tuple(x-3*i for x,i in zip(q,I)),I) for q in Q]


def mul(a,b):
    return tuple(a[i]*b[j]+a[i+1]*b[j+3]+a[i+2]*b[j+6]
                 for i in (0,3,6) for j in range(3))


def apply(k,h):
    a,b=k
    c,d=h
    return (tuple(x-3*y for x,y in zip(mul(a,c),mul(b,d))),
            tuple(x+y for x,y in zip(mul(a,d),mul(b,c))))


def word(law,w):
    h=I,Z
    for i in w:
        h=apply(law[i],h)
    a,b=h
    return F(sum(x*x+3*y*y for x,y in zip(a,b)),3*24**len(w))


def table(law,n):
    return {w:word(law,w) for w in product(L,repeat=n)}


def marginal(t,slots):
    out=Counter()
    for w,p in t.items():
        out[tuple(w[i] for i in slots)] += p
    return dict(out)


def tv(a,b):
    assert a.keys()==b.keys()
    return sum(abs(a[w]-b[w]) for w in a)/2


def perm(p,pi):
    return {tuple(w[j] for j in pi):value for w,value in p.items()}


def check_tables(p,q):
    for n in range(5):
        assert sum(p[n].values())==sum(q[n].values())==1
        for law in (p[n],q[n]):
            assert all(v>0 and v==law[w[::-1]] for w,v in law.items())
        if n:
            for law in (p,q):
                assert marginal(law[n],tuple(range(n-1)))==law[n-1]
                assert marginal(law[n],tuple(range(1,n)))==law[n-1]
    assert p[2]==q[2] and p[3]!=q[3]
    assert p[3][(0,0,0)]==F(9,256) and q[3][(0,0,0)]==F(11,256)
    print('joint TV at lengths 0..4',*(str(tv(p[i],q[i])) for i in range(5)))
    for i,j in combinations(L,2):
        a=marginal(p[4],(i,j))
        assert a==marginal(q[4],(i,j))
        expected=F(1,4)+F(1,8)*F(5,6)**(j-i-1)
        scores=[sum(a[x,pi[x]] for x in L) for pi in permutations(L)]
        assert scores[0]==max(scores)==expected and scores.count(expected)==1
        # Each local relabeling induces some relative permutation. Check all 24.
        for tau in permutations(L):
            relabeled={(x,tau[y]):v for (x,y),v in a.items()}
            matches=[sum(relabeled[x,pi[x]] for x in L) for pi in permutations(L)]
            assert matches.count(max(matches))==1 and max(matches)==expected
        print('pair',i+1,j+1,'best agreement',str(expected))
    for l in (p,q):
        print('triple probabilities: all equal, exactly two equal, all distinct',
              *(str(sum(v for w,v in l[3].items() if len(set(w))==k)) for k in (1,2,3)))
    pos={w for w in p[3] if p[3][w]>q[3][w]}
    assert pos=={w for w in p[3] if len(set(w))==2}
    assert sum(p[3][w] for w in pos)==F(131,192)
    assert sum(q[3][w] for w in pos)==F(113,192)
    assert tv(p[3],q[3])==F(3,32)


def order(p):
    hist=Counter(tv(p,perm(p,pi)) for pi in permutations(L))
    print('slot TV spectrum',[(str(v),hist[v]) for v in sorted(hist)])
    assert sorted(hist.values())==[2,2,2,4,6,8]
    assert hist[0]==2 and min(x for x in hist if x)==F(1,32)
    templates={tuple(perm(p,pi)[w] for w in p) for pi in permutations(L)}
    assert len(templates)==12
    assert min(sum(abs(t-u) for t,u in zip(a,b))/2 for a,b in combinations(templates,2))==F(1,32)
    weights={(4,):729,(3,1):395,(2,2):369,(2,1,1):135,(1,1,1,1):29}
    ex={w:F(weights[tuple(sorted(Counter(w).values(),reverse=True))],55296) for w in p}
    assert sum(ex.values())==1 and all(perm(ex,pi)==ex for pi in permutations(L))
    assert tv(p,ex)==max(hist)/2==F(41,1152)
    print('distance to exchangeability',tv(p,ex))


def binomial():
    # Each trial is one fresh length-three block. No overlapping windows.
    n=512
    for a in (131,113):
        count=sum(comb(n,j)*a**j*(192-a)**(n-j) for j in range(326,n+1))
        error=F(count,192**n)
        if a==131:
            error=1-error
        print('decision error at p=%s/192 %.8f' % (a,float(error)))
        assert error<F(1,50)


def run():
    p,q=([table(ops,i) for i in range(5)] for ops in (E,D))
    check_tables(p,q)
    order(p[4])
    binomial()
    # Digest over every word, both laws, in canonical lexicographic order at each length.
    rows=''.join(f"{''.join(map(str,w))}|{p[n][w]}|{q[n][w]}\n"
                 for n in range(5) for w in sorted(p[n]))
    print('341 paired word weights',sha256(rows.encode()).hexdigest())


if __name__=='__main__':
    run()
