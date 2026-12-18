"""Exact interior witness in the R27 frame and independent relational control."""
from ratio import (plus,minus,p,a,Y,c,h,d,Z,u,v,w,r,check,sqrt,I,Matrix,
                   diag,eye,R,simplify,trace)
from itertools import combinations
P=p*p.T
U=diag(Matrix([[3,-I],[-I,3]])/sqrt(10),1)
check('isometry',U.H*U,eye(3))
check('fixed N',U[:,2],eye(3)[:,2])
out=U*Z*U.H
x=simplify(trace(P*out))
y=simplify(trace(a*out))
hidden=simplify(trace(Y*out[:2,:2])/2)
check('signed y',y,3*d/5)
check('signed x',x,c*y)
check('hidden',hidden,4*d/5)
check('ellipse',((x-c*y)/h)**2+y**2,9*d**2/25)
check('commutator',I*(P*a-a*P),h*diag(Y,0)/2)
vectors=[diag(alpha,1,1)*z for z in (plus,minus) for alpha in (1,I)]
frame=Matrix.hstack(*vectors)
check('Gram',(U*frame).H*U*frame,frame.H*frame)
def distinct(values):
    for m,n in combinations(values,2):
        assert simplify(m-n).is_zero is False
Svec=Matrix([0,sqrt(u)/r,sqrt(w)/r])
Bvec=Matrix([0,sqrt(w)/r,-sqrt(u)/r])
rows=[]
for z in vectors:
    q=U*z
    vals=[simplify((q.H*m*q)[0]) for m in (P,a)]
    eig=[simplify((q.H*m*q)[0]/n) for m,n in
         ((Svec*Svec.T,1),(a,3),(Bvec*Bvec.T,5))]
    assert all(e.is_positive for e in eig)
    distinct(eig)
    rows.append(vals)
    print('P,A',*(float(e) for e in vals),'token eigenvalues',*(float(e) for e in eig))
distinct([row[0] for row in rows])
print('ratio',x/y,'normalized radius squared',R(9,25))
# Anonymous tree roles by iterative refinement of edge/nonedge signatures.
edges=set()
i=0
for length in (1,2,29):
    prev=0
    for _ in range(length):
        i+=1
        edges.add((prev,i))
        prev=i
assert len(edges)==32 and i==32
neighbors=[set() for i in range(33)]
for i,j in edges:
    neighbors[i].add(j)
    neighbors[j].add(i)
color=[0]*33
for _ in range(33):
    signatures=[(color[i],tuple(sorted(color[j] for j in ns))) for i,ns in enumerate(neighbors)]
    color=[sorted(set(signatures)).index(sig) for sig in signatures]
assert len(set(color))==33
# Pair signatures of I + sum ZZ/64 are retained for all orientations.
# Pauli strings use binary X and Z masks. Weight counts occupied positions.
ones=(1<<33)-1
logical=[(ones,0),(ones,ones),(0,ones)]
terms=[(0,0)]+[(0,(1<<i)|(1<<j)) for i,j in edges]
weights=[]
for lx,lz in logical:
    for tx,tz in terms:
        assert ((lx&tz).bit_count()+(lz&tx).bit_count())%2==0
        weights.append(((lx^tx)|(lz^tz)).bit_count())
assert min(weights)==31
for (ax,az),(bx,bz) in combinations(logical,2):
    assert ((ax&bz).bit_count()+(az&bx).bit_count())%2==1
assert 33%4==1 # X^33 Y^33 = i Z^33
print('PASS 33 unique roles, 99 commuting products, minimum support',min(weights))
