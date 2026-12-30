from itertools import permutations
import sympy as m
I=m.eye(8)
edges=[(x,x^b) for x in range(8) for b in (1,2,4) if x<x^b]
E=m.Matrix.hstack(*(I[:,i]+I[:,j] for i,j in edges))
assert E.rank()==7 and len(edges)==12
def data(z):
    v=2*I[:,4]+I[:,2]+z*I[:,1]
    U=I.row_join(E/m.sqrt(2)).row_join(v/m.sqrt(6))
    G=(U.H*U).applyfunc(lambda a:m.simplify(a*m.conjugate(a)))
    assert sorted(sum(a!=0 for a in row)-1 for row in G.tolist())==[3]*5+[4]*3+[6]*3+[7]*9+[12]
    n=0
    for p in permutations((1,2,4)):
        for flip in range(8):
            perm=[flip^sum(b for k,b in enumerate(p) if x&(1<<k)) for x in range(8)]
            n+=int(v[perm,:]==v)
    print(z,"projective symmetries",n)
    assert n==(2 if z==1 else 1)
    return G
assert data(1)==data(m.I)
assert m.Rational(9,12)==m.Rational(3,4)
print("PASS same 21 x 21 probabilities, distinct exchange verdicts")