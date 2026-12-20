"""Exact rational checks. Python 3, SymPy, assertions enabled."""
from sympy import Matrix, Rational as Q, eye, I, diag, zeros, trace, sqrt
from itertools import combinations
def vectors(rows):return [Matrix(r)/1000 for r in rows]
X=vectors([(601,600,600),(600,-602,-600),(-600,600,-603),(-604,-600,600)])
Y=vectors([(110,170,260),(120,-180,-270),(-130,190,-280),(-140,-200,290)])
def ball(V):
    # Circumcenter within the affine hull. Nonnegative weights certify optimality.
    if len(V)==1:return V[0],Q(0)
    B=Matrix.hstack(*(x-V[0] for x in V[1:]))
    G=B.T*B
    l=G.inv()*G.diagonal().T/2
    assert min(l)>0 and sum(l)<1
    c=V[0]+B*l
    r=(c-V[0]).dot(c-V[0])
    assert all((c-x).dot(c-x)==r for x in V)
    return c,r
def sig(x):
    a,b,c=x
    return Matrix([[c,a-I*b],[a+I*b,-c]])
E=eye(2)
Z=diag(E,-E)
indices=range(4)
D=[diag(sig(x),sig(y))/4 for x,y in zip(X,Y)]
edges=list(combinations(indices,2))
lengths=[]
for i,j in edges:
    A=D[i]-D[j]
    L=A*A-trace(A*A)*eye(4)/4
    assert L==L[0,0]*Z and L[0,0]>0
    lengths.append((X[i]-X[j]).dot(X[i]-X[j]))
assert len(set(lengths))==6
B=Matrix.hstack(*(x-X[0] for x in X[1:]))
F=Matrix.hstack(*(y-Y[0] for y in Y[1:]))
assert (B.T*B-F.T*F).is_positive_definite
for n in range(1,5):
    for S in combinations(indices,n):
        a,r=ball([X[i] for i in S])
        b,s=ball([Y[i] for i in S])
        t=Q(0) if n<4 else Q(1,10)
        assert (1+t)**2>r and (1-t)**2>s
        H=diag((1+t)*E-sig(a),(1-t)*E-sig(b))/4
        for i in S:
            R=D[i]+H
            assert R.is_positive_definite and trace(R)==1 and trace(R*Z)==t
        print(''.join(str(i+1) for i in S),'radii',round(float(sqrt(r)),9),round(float(sqrt(s)),9))
assert r>1 and s<1
print('Full squared radii',r,s)
print('Full interval',float(sqrt(r)-1),float(1-sqrt(s)))
assert Q(1040,1000)**2<r<Q(1041,1000)**2
assert r<4 and s<4
# Second certificate via the identity for the sum of squared distances.
variance=sum(lengths)/16
mean=sum(X,zeros(3,1))/4
assert variance==sum((x-mean).dot(x-mean) for x in X)/4>1
print('First block variance',variance,'lower bound',float(sqrt(variance)-1))
for S in combinations(indices,3):
    for V in [X,Y]:
        center=sum((V[i] for i in S),zeros(3,1))/3
        assert all((V[i]-center).dot(V[i]-center)<1 for i in S)
for i in indices:
    assert (eye(4)/4+D[i]/2).is_positive_definite
    assert trace(Z*(eye(4)/4+D[i]/2))==0
print('Independent variance and face-centroid checks passed. Half-scale control is balanced.')
print('PASS')
