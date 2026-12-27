"""Engineering check for the public review of §5.10.1. Standard library only."""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
from hashlib import sha256

def test():
    base=Path(__file__).parent
    wanted={"verify.py":"7e03314fbaccc5d4e16593524e0f0d3133777a108342b0ff7a14b1ccd2e1d6ef",
            "REPLAY.txt":"349c6bde19e56275b5f563dd9330cce044b5901edec4a61bcb49a89d91fa9cce"}
    good=lambda items: len(items)==len(wanted) and dict(items)==wanted
    got=[(p,sha256((base/p).read_bytes()).hexdigest()) for p in wanted]
    assert good(got) and not good(got[:1]) and not good(got+got[:1])
    assert not good([(got[0][0],got[1][1]),got[1]]) and not good(got[:1]*2)
    s=[F(x,48) for x in (-13,-9,-7,-2,1,6,10,14)]
    assert sum(s)==0
    cost=lambda t:sum((x+y)**2 for x,y in zip(s,t))/4
    assert min(map(cost,permutations(s)))==cost(s[::-1])==F(1,1152)
    # Four qubits: X^4 and Z^4 commute, Y^4 is their product. Joint signs
    # each have multiplicity 4 by vanishing traces of all three strings.
    t=[x+z+x*z for x,z in product((-1,1),repeat=2) for _ in range(4)]
    for w in [[F(1+j,16) for j in t],[F(3-j,48) for j in t]]:
        assert sum(w)==1 and min(w)==0
    l=sorted(F(j,12) for j in t)
    assert sum((x+y)**2 for x,y in zip(l,l[::-1]))/4==F(1,9)
    # Paired examples can show singleton leakage. CNOT A to B maps
    # XX to XI, SWAP A,C transports that to C and H maps X to Z.
    def cnot(v): return (v[0],v[1]^v[0],v[2])
    def relabel(v): return cnot(v)[::-1]
    sites=list(product((0,1),repeat=3))
    assert len(set(map(relabel,sites)))==8
    for a,b,c in sites:
        x,y,z=relabel((a,b,c))
        assert relabel((a^1,b^1,c))==(x,y,z^1)
    print("digests and rejection controls passed; 40320 orderings min 1/1152; even B=1/9; paired XXI to IIX passed")

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    test()
