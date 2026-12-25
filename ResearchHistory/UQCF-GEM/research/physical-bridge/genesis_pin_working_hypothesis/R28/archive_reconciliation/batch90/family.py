from fractions import Fraction
for d in range(3,65):
    t=[Fraction(j,d-1) for j in range(d)]
    # Distinct primary labels for each nonzero branch of each input.
    cols=[{(j,b):w for b,w in enumerate((1-x,x)) if w} for j,x in enumerate(t)]
    assert all(sum(c.values())==1 for c in cols)
    assert len(set().union(*cols))==sum(map(len,cols))==2*d-2
    assert t[-1]-t[0]==1
    for j in range(1,d-1):
        for b in (0,1):
            for c in (0,1):
                # Product of square roots on an identical label equals its weight.
                assert sum(k*cols[i].get((i,b),0) for i,k in zip((j-1,j,j+1),(1,-2,1)) if b==c)==0
    bad=t.copy()
    bad[1]/=2
    assert bad[0]-2*bad[1]+bad[2]!=0
print("62 dimensions checked, d=3..64, primary dimensions 4..126")
