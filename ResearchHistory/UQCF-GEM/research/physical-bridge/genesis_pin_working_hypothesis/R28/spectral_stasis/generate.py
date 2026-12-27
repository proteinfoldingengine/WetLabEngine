"""Rebuild every same-profile comparison. No numerical thresholds or I/O writes."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
labels = "haybz"
# The six cross entries all have the same value.
W = {tuple(sorted(pair)): q for pair, q in
     zip(("ha", "hy", "ay", "bz"), (Q(4,5), Q(1,2), Q(2,5), Q(1,9)))}

def overlap(i, k):
    return Q(1) if i == k else W.get(tuple(sorted((i,k))), Q(1,3))

def distances():
    rows = []
    stats = {}
    for suffix in product("01", repeat=4):
        mask = "0" + "".join(suffix)
        if "1" not in mask:
            continue
        group = dict(zip(labels, mask))
        gap = Q(0)
        error = Q(0)
        for side, k in product("01", labels):
            members = [i for i in labels if i != k and group[i] == side]
            if not members:
                continue
            values = [overlap(i,k) for i in members]
            midpoint = (min(values) + max(values)) / 2
            error = max(error, max(abs(v-midpoint) for v in values))
            for i, j in combinations(members, 2):
                g = abs(overlap(i,k)-overlap(j,k))
                gap = max(gap,g)
                rows.append("|".join((mask,i,j,k,str(g.numerator),str(g.denominator))))
        assert gap == 2*error
        stats[mask] = (gap,error)
    assert len(stats) == 15 and len(rows) == len(set(rows)) == 210
    assert min(stats.values()) == (Q(2,9), Q(1,9))
    assert [m for m,(g,e) in stats.items() if g == Q(2,9)] == ["00111"]
    assert min(g for m,(g,e) in stats.items() if m != "00111") >= Q(3,10)
    return ("\n".join(rows)+"\n").encode("ascii")

def tests():
    assert overlap('h','y')-overlap('a','y') == Q(1,10)
    assert overlap('y','z')-overlap('b','z') == Q(2,9)
    # For p>q the square of the sine of the angle difference is
    # p+q-2pq-2sqrt(pq(1-p)(1-q)).
    p,q = Q(1,3),Q(1,9)
    t = p+q-2*p*q-Q(2,27)
    assert t>0 and t*t == 4*p*q*(1-p)*(1-q)
    assert Q(3,10)**2 > Q(2,27)
    # Whole-block control. Bloch vectors in coordinates (x, sqrt(15)*y, z).
    h,a,y = (1,0,0),(Q(3,5),Q(1,5),Q(-1,5)),(0,0,1)
    def dot(v,w):
        return v[0]*w[0]+15*v[1]*w[1]+v[2]*w[2]
    rays = [h,a,y] + [tuple(-x for x in v) for v in (h,a,y)]
    assert all(dot(v,v)==1 for v in rays)
    assert all(sum(col)==0 for col in zip(*rays))  # uniform ensemble F=I/2
    assert [(1+dot(v,w))*Q(1,2) for v,w in combinations([h,a,y],2)] == [
        Q(4,5),Q(1,2),Q(2,5)]
    # Identity on every matrix unit incl. reference fixes all operators.
    # This finite control checks a three-dimensional system with binary reference.
    def check_fixed(channel):
        for i,j in product(range(6),repeat=2):
            assert channel(i,j)==(i,j)
    check_fixed(lambda i,j:(i,j))
    try:
        check_fixed(lambda i,j:(j,i))  # transposition fixes diagonals only
    except AssertionError:
        pass
    else:
        raise AssertionError("transposition falsely accepted as identity")
    # Holding z fixed while identifying y with b violates Gram preservation.
    assert overlap('b','z') != overlap('y','z')
    print("15 cuts, 210 exact records. Unique best cut 00111. Gap 2/9, error 1/9.")
    print("Conditional third-ray displacement squared >= 2/27.")
    print("Repeated block and identity controls pass. Transposition and fixed z rejected.")

if __name__ == "__main__":
    data = distances()
    if sys.argv[1:] == ["--emit"]:
        sys.stdout.buffer.write(data)
    else:
        assert len(sys.argv)==1
        assert Path(__file__).with_name("records.psv").read_bytes()==data
        tests()
