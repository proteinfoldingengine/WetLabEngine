"""Exact controls for the analytical companion. Run with assertions enabled."""
from itertools import permutations
from sympy import Matrix, Rational as R, eye, ones, sqrt, symbols, simplify

h,a,y,b,z=range(5)
labels=set(range(5))
W=eye(5)
for i,j in permutations(labels,2):
    W[i,j]={(h,a):R(4,5),(h,y):R(1,2),(a,y):R(2,5),(b,z):R(1,9)}.get(
        tuple(sorted((i,j))),R(1,3))
one=ones(5,1)
assert all(W[:k,:k].det()>0 for k in range(1,6))
assert (W-eye(5)/10).det()==R(2059,37500)
third=set()
omit=set()
for i,j in permutations(labels,2):
    ks=labels-{i,j}
    if all(W[i,k]<=W[j,k] for k in ks):
        third.add((i,j))
    if all(W[i,k]<=W[i,j]<=W[j,k] for k in ks):
        omit.add((i,j))
assert third=={(i,j) for i,j in permutations(labels,2) if min(i,3)>=min(j,3)}
assert omit=={(i,j) for i in (b,z) for j in (h,a,y)}
assert W[a,b]==W[h,b] and W[a,z]==W[h,z] and W[a,y]<W[h,y]
assert W[b,a]==W[z,a] and W[b,y]==W[z,y] and W[b,h]==W[z,h]
print("Common third alternatives: 9 strict comparisons, 1 tie. Omit-self: 6 strict.")

# Enumerate ordered partitions by inserting a new symbol into or between blocks.
def partitions(n):
    if n==0:
        yield ()
        return
    for old in partitions(n-1):
        for k in range(len(old)):
            yield old[:k]+(old[k]+(n-1,),)+old[k+1:]
        for k in range(len(old)+1):
            yield old[:k]+((n-1,),)+old[k:]

w=Matrix([4,10,12,21,21])/68
assert sum(w)==1 and W*w==one*R(8,17)
inv=W.inv()
seen=set()
for blocks in partitions(5):
    key=tuple(next(k for k,c in enumerate(blocks) if i in c) for i in range(5))
    assert key not in seen
    seen.add(key)
    goal=one+Matrix(key)/10000
    x=inv*goal
    assert min(x)>0 and W*x==goal and (x[b]==x[z])==(key[b]==key[z])
assert (len(seen),sum(len(set(k))==5 for k in seen),sum(k[b]==k[z] for k in seen))==(541,120,75)
print("First moments: 8/17 tie, 541 weak orders, 120 strict, 75 with b=z.")

# Positive square-root Gram. Schur complement of the anchor columns.
G=W.applyfunc(sqrt)
r,s,c=G[h,a],G[h,y],G[h,b]
assert G[a,y]==r*s and simplify(G[:3,:3].det())==R(1,10)
n=(13-4*sqrt(5)-2*sqrt(2))/3
assert 0<n<R(2,3)
schur=G[3:,3:]-G[3:,:3]*G[:3,:3].inv()*G[:3,3:]
assert (schur-(2*eye(2)/3+(R(1,3)-n)*ones(2,2))).applyfunc(simplify)==eye(2)*0
# Clear the common positive denominator (1+s)(4/3-2c) before expanding.
H,A,Y,D=1-r*s,1+s,1+r,R(4,3)-2*c
X=(1-c)*H+(r-c)*A+(s-c)*Y
u=Matrix([D*H,D*A,D*Y,X,X])
assert min(H,A,Y,D,1-c,r-c,s-c)>0
assert (G*u-one*(G*u)[b]).applyfunc(lambda v:v.expand())==one*0
assert all(G[b,j]>=c for j in labels) and G[b,b]>c>R(1,2)
assert 1-c<sqrt(1-W[h,a])
assert G*one != one*(G*one)[b]
print("Positive Gram: all five top weights equal at a simple majority. Later steps strict.")

# Spectral profile obstruction at the only possible first-moment tie.
assert 4*w[b]>1 and 1-3*w[b]==R(5,68)
d=(1-3*w[b])/w[b]
assert d==R(5,21)
v,l=symbols("v l",real=True)
e=(1-R(8,17))/2
assert e==R(9,34) and simplify(l*l-l+e-(l-R(1,2))**2)==R(1,68)
bound=R(8,17)-e+e*v**2-2*v*(v/68+e-R(3,68))
assert simplify(bound-(7+8*v*v-15*v)/34)==0
assert bound.diff(v).subs(v,d)<0 and bound.diff(v,2)>0
assert bound.subs(v,d)==R(856,7497) and bound.subs(v,d)-W[b,z]==R(23,7497)
print("Complete spectral-profile tie excluded: overlap excess 23/7497.")

# Weight-free h reference, uniform bounds.
k=Matrix([1,1,0,3,3])
assert sum(k)==8 and (k.T*W*k)[0]==R(158,5)
assert 8-sqrt(2*(k.T*W*k)[0])>R(1,20)
assert (1-W[h,a])/120==R(1,600)
for j in (b,z):
    assert W[h,a]-W[h,j]==R(7,15)
    assert sqrt(1-W[a,j])-(1-W[h,j])==sqrt(R(2,3))-R(2,3)>0
print("Reference h: 7/15, >1/600, >=sqrt(2/3)-2/3.")
