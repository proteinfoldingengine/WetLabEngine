import sympy as S
from itertools import combinations, permutations
R=S.Rational
I=S.I
sm=lambda x:S.simplify(S.expand_complex(x))
dot=lambda a,b:sm((a.T*b)[0])
k=S.sqrt(65)/13
h=S.Matrix([1,0,0]); a=S.Matrix([R(3,5),R(4,5),0]); y=S.Matrix([0,-R(1,4),S.sqrt(15)/4])
n=S.Matrix([k,k/2,9*k/(2*S.sqrt(15))])
r=(1+k)/2;q=sm(1/(3*r));l=2*q-1
assert sm(dot(n,n)-1)==0
assert all(sm(dot(u,n)-k)==0 for u in [h,a,y])
assert sm(r*q-R(1,3))==0
assert R(1,9)<R(5,13)<1  # k is the positive square root
assert sm(k*k-R(5,13))==0
s=S.sqrt(1-l*l);x=(-R(7,9)-l*l)/s
# exact squared positivity using positive q; x²<s² iff -7/9 > 2l²-1
assert sm((1-l*l)**2-(-R(7,9)-l*l)**2)>0
B=S.Matrix([s,0,l]); Z=S.Matrix([x,S.sqrt(s*s-x*x),l]); e=S.Matrix([0,0,1])
A=[h,a,y,n,n]; C=[e,e,e,B,Z]
# avoid simplifying nested radical products unnecessarily; B,Z norms by construction
assert sm(dot(B,B)-1)==0 and sm(dot(Z,Z)-1)==0
assert sm(dot(B,Z)+R(7,9))==0
assert sm(dot(B,e)-l)==0 and sm(dot(Z,e)-l)==0
assert all(sm(dot(u,u)-1)==0 for u in A)
W=S.eye(5)
for i,j in combinations(range(5),2):
    W[i,j]=W[j,i]=sm((1+dot(A[i],A[j]))*(1+dot(C[i],C[j]))/4)
target=S.Matrix([[1,R(4,5),R(1,2),R(1,3),R(1,3)],[R(4,5),1,R(2,5),R(1,3),R(1,3)],[R(1,2),R(2,5),1,R(1,3),R(1,3)],[R(1,3),R(1,3),R(1,3),1,R(1,9)],[R(1,3),R(1,3),R(1,3),R(1,9),1]])
assert W==target
raw=[S.Matrix(v) for v in [[1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,I]]]
v=[u/S.sqrt((u.H*u)[0]) for u in raw]
G=S.Matrix(5,5,lambda i,j:(v[i].H*v[j])[0])
assert G.applyfunc(lambda g:sm(g*S.conjugate(g)))==W
assert S.Matrix.hstack(*raw).rank()==3
# Both slices span because overlaps strictly below 1; intersection one line
assert W[0,1]<1 and W[3,4]<1
assert all(sm((1+dot(A[i],n))/2-r)==0 for i in range(3))
# rank lower bound for any complex completion: nonzero Bloch Gram 4-minor
assert (2*W-S.ones(5))[:4,:4].det()!=0
# Determinant restriction in local root coordinates
X,Y,T=S.symbols('X Y T',real=True)
assert S.Matrix([[X,T],[Y,0]]).det()==-Y*T
Q=S.Matrix([[0,0,0],[0,0,-R(1,2)],[0,-R(1,2),0]])
assert list((Q.T*Q).diagonal())==[0,R(1,4),R(1,4)]
anchor_new=sm((1+dot(h,a)+dot(a,y)+dot(y,h))/4)
anchor_old=sm(G[0,1]*G[1,2]*G[2,0])
assert anchor_new==R(7,20) and anchor_old==R(2,5)
# Cubic trace = n+6 sum W +6 sum Re cyclic triangles
triple=anchor_new+q*(sum(W[i,j] for i,j in combinations(range(3),2))+3*k)+3*r*(W[3,4]+l)/2
# above two-anchor triangles have TWO siblings times q/2; two-sibling triangles three anchors
cube=sm(5+6*sum(W[i,j] for i,j in combinations(range(5),2))+6*triple)
oldcube=sm(S.trace(G**3))
assert oldcube==R(194,5) and sm(cube-oldcube)!=0
# Independent cubic by block sum: tr S_A^3=3+6 sum anchor W+6 anchor triple; B part 2+6W_bz;
# tr S_A² S_B=2q*(3r + 2 sum real anchor/root triples); tr S_A S_B²=3r*(2q+2 real sibling/root triple).
A3=3+6*sum(W[i,j] for i,j in combinations(range(3),2))+6*anchor_new
B3=2+6*W[3,4]
AA_B=2*q*(3*r+sum(W[i,j]+k for i,j in combinations(range(3),2)))
A_BB=3*r*(2*q+W[3,4]+l)
assert sm(cube-(A3+B3+3*AA_B+3*A_BB))==0
# Permutation symmetry of W exactly
autos=[p for p in permutations(range(5)) if W.extract(p,p)==W]
assert autos==[(0,1,2,3,4),(0,1,2,4,3)]
print('10 exact W weights; unit Bloch rays; minimum complex rank 3; both factors vary, determinant Takagi squares (1/4,1/4,0)')
print('anchor triangle old/new:',anchor_old,anchor_new,'; W automorphisms:',len(autos))
print('cubic original:',oldcube,'; alternative:',cube)
print('identity and swapped-factor alternatives remain; no onset or full-Gram transfer')
