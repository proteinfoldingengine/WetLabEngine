"""Genesis Pin | Batch 76 follow-up, fixed-table sensitivity.

Run with Python 3.9+ and assertions enabled. No downloads or dependencies.
Optional argument: path to the original events.txt for an independent
reconstruction of the embedded table. Event numbers start at zero.
Source https://github.com/proteinfoldingengine/WetLabEngine/tree/5afac8a64e4063af6539c7d0b66b0ebaf7202d0e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation
See batch74/events.txt and batch76/{check76.py,reuse76.py,error76.py}.

The ten outputs are inherited from the two selected patterns. Each free
recorded intermediate retains its original reachability. Every still-uncovered
entry must belong to a new rectangle (all inputs of a state combine with all
of its outputs). Cost counts distinct originally forbidden cells in their union.
We permit additions only. No transitive reclosure, geometry change, event
creation or actual physical transfer is implied. Direct bypass would allow
zero added states. This is a follow-up calculation, separate from Batch 76.
"""
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Please enable assertions.")
T = (286,273,260,256,229,266,282,307,323,332)
W1 = (192,149,140,111,180,212,189,204,171,200)
W2 = (161,238,172,195,182,126,147,170,210,152)
W = tuple(i for i in range(380) if i not in T)
# One six-digit code per non-target event in order. First three hex digits
# encode permitted outputs. Last three encode those with no strict middle.
# The low bit of either mask corresponds to the first element of T.
DATA = """
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3ff000 3ff000 3ff001 3ff000 3ff000 3fb000
3ff000 3ff000 3ff000 3ff000 3fe0d2 3ff000 3ef006 3ff000 3ff000 3ff001
3ff000 3ff000 3ff000 3ff000 3ff000 3ed000 3ff000 3ff000 3ff000 3ff000
3ff000 3ff000 3ff000 3ff000 3fe000 3ff002 3fd010 3ff001 3ef005 3e9000
3ff000 3ff002 3ff000 3ff000 3ef205 3ff001 3ff00a 3ff000 1ff000 3e9008
3ff003 2f1010 3ff000 056052 3eb00a 3fd000 37c000 3ff002 3fc010 3ff001
37f001 3e9040 3fe080 3ff000 3ef005 32e026 15e118 1eb000 3eb000 37e200
3e1100 3e9000 3ff000 37e000 3eb10a 3ff001 1eb080 2a4004 3e9040 10a00a
3e9041 0f3010 15e118 3eb201 3ff106 3e1100 0e1000 240040 2e10e0 3e5140
3e4140 3fc000 304100 3e1140 1eb00a 3ea2e0 056056 10a000 304100 16a000
3fc198 074034 2e1040 3e1141 004000 200000 32c024 050050 2e1000 274074
180080 274034 12a02a 3a8008 200000 308000 10c10c 300000 200000 17e17e
046046 2e1040 0c1000 002000 041041 004004 004004 324124 17c17c 052052
06a06a 2a10a1 043043 308208 260060 224024 300100 300100 058058 3a81a8
078078 000000 040040 200000 12c12c 3a01a0 040040 200000 200200 200000
281281 200000 10a10a 108108 002002 2a12a1 200200 200000 200200 0c10c0
041041 280280 060060 004004 2a00a0 100100 000000 004004 080080 000000
000000 080080 000000 200000 000000 000000 000000 0a00a0 200000 200200
000000 000000 100000 000000 000000 000000 001001 000000 200200 000000
000000 000000 000000 000000 000000 000000 000000 200200 000000 000000
000000 200200 100100 000000 000000 000000 000000 000000 200200 000000
000000 000000 000000 200200 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
000000 000000 000000 000000 000000 000000 000000 000000 000000 000000
""".split()
assert len(DATA) == len(W) == 370

def reconstruct(path):
    pts = [tuple(map(int, line.split())) for line in Path(path).read_text().splitlines()]
    assert len(pts) == 380 and all(len(p) == 4 for p in pts)
    future = [set() for _ in pts]
    for i, j in combinations(range(380), 2):
        t, *a = pts[i]
        u, *b = pts[j]
        gap = 4*(u-t)**2 - sum((x-y)**2 for x,y in zip(a,b))
        assert u > t and gap != 0
        if gap > 0:
            future[i].add(j)
    assert sum(map(len, future)) == 34825
    def mask(cols):
        return sum(1 << k for k,t in enumerate(T) if t in cols)
    for row, code in zip(W, DATA):
        via = set().union(*(future[v] for v in future[row]))
        assert via <= future[row]
        assert code == f"{mask(future[row]):03x}{mask(future[row]-via):03x}"
    print("All embedded rows matched the source.")

def decode(offset):
    return {(w,t) for w,code in zip(W, DATA) for k,t in enumerate(T)
            if int(code[offset:offset+3], 16) & (1 << k)}

E, N = decode(0), decode(3)
assert N <= E and (len(E), len(N)) == (1629,224)

def certificate(rows, columns, allowed, demand):
    """Find one required pair per column, no two in one allowed rectangle."""
    def extend(todo, pairs):
        if not todo:
            return pairs
        choices = {t: [w for w in rows if (w,t) in demand and
                       all((w,b) not in allowed or (a,t) not in allowed
                           for a,b in pairs)] for t in todo}
        t = min(todo, key=lambda b: len(choices[b]))
        for w in choices[t]:
            result = extend([b for b in todo if b != t], pairs + [(w,t)])
            if result:
                return result
        return None
    return extend(columns, [])

def one_cell(rows, cols, exception=None, reuse=True):
    cells = set(product(rows,cols))
    allowed = E & cells
    demand = (N if reuse else E) & cells
    assert certificate(rows,cols,allowed,demand) # one column per state suffices
    for cell in sorted(cells-allowed):
        if exception and cell == exception[0]:
            # Construct the smaller cover by merging the two named columns.
            _, a, b = exception
            lower = certificate(rows,[t for t in cols if t != b],allowed|{cell},demand)
            assert lower and len(lower) == len(cols)-1
            shared = {w for w,t in demand if t in (a,b)}
            union = set(product(shared,(a,b))) | {(w,t) for w,t in demand if t not in (a,b)}
            assert demand <= union and union-allowed == {cell}
        else:
            # The explicit certificate is sufficient. Failure to find one would
            # be inconclusive and must never be taken as evidence for a saving.
            assert certificate(rows,cols,allowed|{cell},demand), cell
    print(len(rows), "rows,", len(cols), "outputs,", len(allowed), "allowed,",
          len(demand), "required,", len(cells-allowed), "single additions checked.",
          "Reductions:", exception[0] if exception else "none")

def full_table():
    # Every output has at least one uncovered demand. With <=9 rectangles
    # some nonempty set S of columns touches fewer rectangles than |S|.
    # Take an inclusion-minimal such set. A singleton is impossible, and
    # any incident rectangle meeting S only at t could be removed from
    # the count by deleting t, contradicting minimality. Every incident
    # rectangle therefore covers >=2 columns in S. A row with just one
    # permitted column in S, which it still needs, costs at least one
    # new permission in that row. Count such rows without double counting.
    assert {t for _,t in N} == set(T)
    permitted = {w:{t for t in T if (w,t) in E} for w in W}
    needed = {w:{t for t in T if (w,t) in N} for w in W}
    def count(S):
        return sum(1 for w in W if needed[w] & S and len(permitted[w] & S) == 1)
    bounds = {s:count(set(s)) for k in range(2,11) for s in combinations(T,k)}
    assert len(bounds) == 1013
    minima = [min(v for s,v in bounds.items() if len(s)==k) for k in range(2,11)]
    print("Lower bounds for subset sizes 2 through 10:",minima)
    assert minima == [17,13,15,15,14,14,15,16,21]
    best = [s for s,v in bounds.items() if v == min(minima)]
    assert best == [(286,229,282)]
    print("Unique minimizing subset for this bound:",best[0])
    # Seven singleton columns and two pairs. A row needing 282 alone can
    # use either pair. Choose the one with fewer missing permissions.
    A, B = {286,282}, {229,282}
    groups = [(g,set()) for g in [A,B]+[{t} for t in T if t not in A|B]]
    for w in W:
        for t in sorted(needed[w]):
            _, inputs = min((q for q in groups if t in q[0]),
                            key=lambda q:len(q[0]-permitted[w]))
            inputs.add(w)
    assert len(groups) == 9 and all(inputs for _,inputs in groups)
    union = set().union(*(set(product(inputs,g)) for g,inputs in groups))
    assert N <= union and len(union-E) == 13
    print("Nine-state construction adds exactly these 13 cells:",sorted(union-E))
    print("Ten states suffice with zero additions. At most nine cost exactly 13.")

if __name__ == "__main__":
    if len(sys.argv)>1:
        reconstruct(sys.argv[1])
    one_cell(W1,T[:5])
    one_cell(W2,T[5:],((210,282),282,332))
    one_cell(W1+W2,T,((192,332),286,332))
    one_cell(W1+W2+(208,),T)
    for rows,cols in [(W1,T[:5]),(W2,T[5:]),(W1+W2,T)]:
        one_cell(rows,cols,reuse=False)
    full_table()

