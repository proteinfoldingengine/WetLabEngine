"""Exact controls for randomized drift receiver inference."""
from fractions import Fraction as F
from itertools import permutations, product

ALPHA, BET = F(1, 2), F(4)
CAPS = (F(0), F(1, 2))


def walk(rule):
    """Traverse all prefixes; track mass, predictable mean, and first crossings."""
    nodes = [((), F(1), F(1), F(0), False, (False,) * len(CAPS))]
    for n in range(1, 5):
        new = []
        for h, weight, wealth, p_sum, ever, cap_ever in nodes:
            p = rule(h)
            assert 0 <= p <= 1
            for v in (0, 1):
                prefix = h + (v,)
                w = weight * (p if v else 1-p)
                z = wealth * BET**v / (1 + (BET-1)*p)
                ps = p_sum + p
                score = sum(prefix)
                # Direct statistic with the arithmetic pooled mean.
                assert z >= BET**score / (1+(BET-1)*ps/n)**n
                matched = []
                for d, past in zip(CAPS, cap_ever):
                    pd = (3+d)/4
                    declare = ALPHA*BET**score > (1+(BET-1)*pd)**n
                    matched.append(past or (declare and ps/n <= pd))
                new.append((prefix,w,z,ps,ever or z > 1/ALPHA,tuple(matched)))
        assert len(new)==2**n and len({x[0] for x in new})==2**n
        assert sum(v[1] for v in new)==sum(v[1]*v[2] for v in new)==1
        nodes=new
    crosses=sum(w for _,w,_,_,flag,_ in nodes if flag)
    false=sum(w for _,w,_,_,_,flags in nodes if any(flags))
    assert 0 <= false <= crosses <= ALPHA
    return crosses,false


def window_threshold():
    alpha, b, cap = F(1,20), F(2), F(1,2)
    factor=1+(b-1)*(3+cap)/4
    first=next(n for n in range(1,101) if alpha*b**n > factor**n)
    assert first==47 and alpha*b**(first-1)<=factor**(first-1)
    return first


def odds(rows):
    return tuple((r[0]+r[2])/sum(r) for r in rows)


def score(rows):
    a,b=rows
    parity_plus=F(a[0]+a[3]+b[0]+b[3],2)
    return a[0]+a[1], b[2]+b[3], parity_plus, parity_plus


def other_controls():
    a=((F(1),0,0,0),(0,0,F(1,3),0))
    b=((0,F(1,3),0,0),(0,0,0,F(1)))
    assert odds(a)==(1,1) and odds(b)==(0,0)
    mix=tuple(tuple(F(x+y,2) for x,y in zip(u,v)) for u,v in zip(a,b))
    assert odds(mix)==(F(3,4),F(1,4))
    assert sum(score(mix))==F(7,3)<3
    assert all(sum(p)/4==sum(score(mix))/4 for p in permutations(score(mix)))
    dead=((0,0,0,0),(0,0,0,F(1)))
    assert sum(score(dead))<=3 and sum(dead[0])==0
    # Preparation-indexed maps: each has a constant meter-positive sign.
    # The supplied source sign is positive except for label 1.
    source_sign=(1,-1,1,1)
    meter_sign=(1,1,1,1)
    exposed=(source_sign[0]==1,source_sign[1]==-1,
             source_sign[2]*meter_sign[2]==1,source_sign[3]*meter_sign[3]==1)
    assert sum(exposed)==4 and len(set(meter_sign))==1
    # A fixed silent channel cannot attain this score; model membership matters.
    assert sum(exposed)>3
    print("Silent regime mixture produces pooled gap 1/2, below the score rejection threshold")
    print("Label-aware constant-meter control wins every round; zero-success control abstains")


def constant(p):
    return lambda history: p


if __name__=="__main__":
    fixtures=(
        constant(F(1,2)),
        constant(F(3,4)),
        lambda h: F(1,2) if h and h[-1] else F(1),
        lambda h: F(7,8) if sum(h)%2 else F(1,2),
    )
    result=tuple(walk(r) for r in fixtures)
    assert result[0][1]>0
    print("4 adapted-process fixtures, 16 prefixes at final depth each; crossing masses",result)
    print("With fixed bet 2, error 1/20, cap 1/2, first all-win exclusion:",window_threshold())
    other_controls()
