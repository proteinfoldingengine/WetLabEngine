"""Exact checks for EXCHANGE_SIGNATURE.md. Python 3.12, SymPy 1.14. Run without -O."""
from sympy import Matrix, I, sqrt, ones, eye, diag, simplify, expand, Rational as Q
from itertools import permutations, combinations, product
P=Matrix([[5184,3844,4770,3490],[3844,5184,3490,4770],
          [4770,3490,5184,3844],[3490,4770,3844,5184]])
assert sorted((2*P-5184*ones(4)).eigenvals())==[120,1536,5240,13840]
group=[s for s in permutations(range(4)) if P.extract(s,s)==P]
assert group==[(0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0)]
# Phase signs on ascending triangles. A projective unitary preserves these phases.
tri=list(combinations(range(4),3))
for perm in group[1:]:
    rows=[[1,-1,1,-1]]
    for j,T in enumerate(tri):
        L=[perm[k] for k in T]
        row=list(eye(4).row(j));i=tri.index(tuple(sorted(L)))
        row[i]-=(-1)**sum(x>y for x,y in combinations(L,2))
        rows.append(row)
    Z=Matrix(rows).nullspace()
    assert len(Z)==1 and all(abs(c)==1 for c in Z[0])
    print('permutation',perm,'phase pattern',list(Z[0]))
weights={3,5,64}
sums={sum(q) for n in range(4) for q in combinations(weights,n)}
allowed=[]
for p,q,r in [(3844,4770,3490),(4770,3844,3490),(3490,3844,4770)]:
    for sign in [-1,1]:
        x=(72+sign*sqrt(p))/2
        y=simplify((72-x+(r-q)/(4*x))/2)
        z=simplify(72-x-y)
        h2=simplify((q-(2*y-72)**2)/4)
        assert simplify((2*z-72)**2+4*h2-r)==0
        assert x>0 and y>0 and z>0 and h2!=0
        if h2<0:
            print(p,sign,'negative squared inner product')
            continue
        assert simplify(y*z-h2)>0
        options=[simplify(z+h2/z),simplify(y+h2/y)]
        hit=any(simplify(x-u)==0 for u in sums) or any(simplify(L-u)==0 for L in options for u in weights)
        print(p,sign,'x',float(x),'single-row tests',*[float(L) for L in options],'survives',hit)
        if hit:allowed.append((x,y,z,h2))
assert allowed==[(5,Q(3,2),Q(131,2),Q(9,4))]
M=Matrix([[8]*4,[sqrt(3)*j for j in (1,1,I,I)],[sqrt(5)*j for j in (1,-1,1,-1)]])
H=M.H*M
assert M.rank()==3 and M*Matrix([1,-1,-1,1])==Matrix.zeros(3,1)
for T in tri:assert simplify(H.extract(T,T).det())==7680
assert diag(1,1,-1)*M==M[:,[1,0,3,2]]
assert all(expand(H[i,j]*H[j,i])==P[i,j] for i,j in product(range(4),repeat=2))
print('reference minors, cancellation, pair exchange verified')

# If U mixes W, V occurs only on A. U,W on S,B must be orthogonal.
from sympy import symbols
t=symbols('t',real=True)
assert expand(t*(64-t)-(5-t)*t)==59*t
assert [q for n in range(4) for q in combinations(weights,n) if sum(q)==5]==[(5,)]
# Centred Gram of four pure qubit projectors would have rank <=3.
assert (2*P-5184*ones(4)).rank()==4
# All triple cyclic products have strictly positive real parts by PSD.
assert 72*(3844+4770+3490)-72**3>0
print('single-sector alignment and rank checks passed')
