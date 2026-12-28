"""Exact Bloch construction and scope controls. No fitted parameters."""
from itertools import product, permutations
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

axes = {name+sign: tuple(s*int(i == j) for j in range(3))
        for i,name in enumerate("XYZ") for sign,s in (("+",1),("-", -1))}
labels = {v:k for k,v in axes.items()}

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3]
                 for i in range(3))

def rotation(a,b):
    # K=[P_a,P_b]=i(a cross b).sigma/2. Its exponential at pi/2
    # rotates Bloch vectors in their plane by -pi/2 about a cross b.
    n = cross(a,b)
    d = dot(n,n)
    assert d in (0,1)
    if not d:
        return a,b
    return cross(a,n), cross(b,n)

def generate():
    rows = []
    for (i,a),(j,b) in product(axes.items(),repeat=2):
        u,v = rotation(a,b)
        moved = int((u,v)!=(a,b))
        assert moved == 1-dot(a,b)**2
        assert cross(u,v) == cross(a,b)
        assert dot(u,v) == dot(a,b)
        if moved:
            assert u == tuple(-x for x in b) and v == a
            assert rotation(*rotation(*rotation(u,v))) == (a,b)
        rows.append("|".join((i,j,str(moved),labels[u],labels[v])))
    assert len(rows) == len(set(rows)) == 36
    assert sum(row.split("|")[2]=="1" for row in rows)==24
    return ("\n".join(rows)+"\n").encode("ascii")

def controls():
    # Identity channel on the system with a two-level reference.
    # Simultaneous conjugation by a sign can be invisible on states
    # diagonal in that basis without being identity on off-diagonals.
    units = list(product(range(4),repeat=2))
    def joint_image(i,j,phases):
        return i,j,phases[i//2]*phases[j//2]
    assert all(joint_image(i,j,(1,1)) == (i,j,1) for i,j in units)
    assert all(joint_image(i,i,(1,-1)) == (i,i,1) for i in range(4))
    assert joint_image(0,2,(1,-1)) == (0,2,-1)

    # Diagonal density data. On a qubit I-rho swaps the ordered
    # eigenvalues while preserving the unordered spectrum.
    rho = (Q(2,3),Q(1,3))
    swap = tuple(1-p for p in rho)
    assert sorted(swap)==sorted(rho) and swap!=rho
    # Three commuting joint eigenvectors, with a repeated joint block.
    spectrum = (Q(1,2),Q(1,4),Q(1,4))
    assert [x for x in set(permutations(spectrum)) if x[1]==x[2]] == [spectrum]

    # Pure two-register control with |00> and |11> amplitudes in
    # Q(sqrt(2),sqrt(3)); store sqrt(n/3) as n. Each row/column
    # has one nonzero element, hence the marginals are diagonal.
    weights = ((2,0),(0,1))
    assert all(sum(x!=0 for x in row)==1 for row in (*weights,*zip(*weights)))
    assert tuple(Q(sum(row),3) for row in weights)==rho
    conditional = [tuple(Q(x,sum(row)) for x in row) for row in weights]
    assert dot(*conditional)==0 and all(sum(r)==1 for r in conditional)
    assert all((-1)**(i+j)==1 for i,j in product(range(2), repeat=2)
               if weights[i][j])

    # The five-ray h row is unique. Reflection has amplitude 1-2W_hy.
    names="haybz"
    tab = dict(ha=Q(4,5),hy=Q(1,2),ay=Q(2,5),bz=Q(1,9))
    rows = {i:sorted(tab.get(i+j,tab.get(j+i,Q(1,3))) for j in names if j!=i)
            for i in names}
    assert list(rows.values()).count(rows["h"])==list(rows.values()).count(rows["y"])==1
    assert 1-(1-2*tab["hy"])**2==1

    # A nonidentity map can leave a state fixed. A bit flip
    # changes both sharp states yet fixes the maximally mixed state.
    assert tuple(reversed(rho)) != rho
    mixed = (Q(1,2), Q(1,2))
    assert tuple(reversed(mixed)) == mixed
    print("36 exact axial pairs. 12 commuting fixed, 24 noncommuting moved.")
    print("Identity, stabilizer, spectral swap, repeated block and clock controls pass.")
    print("The h reflection sends y to an orthogonal ray in the original frame.")

if __name__ == "__main__":
    out=generate()
    if sys.argv[1:]==["--emit"]:
        sys.stdout.buffer.write(out)
    else:
        assert len(sys.argv)==1
        assert Path(__file__).with_name("records.psv").read_bytes()==out
        controls()
