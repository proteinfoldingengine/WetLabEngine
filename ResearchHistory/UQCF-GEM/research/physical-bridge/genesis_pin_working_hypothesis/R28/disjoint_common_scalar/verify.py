from itertools import combinations, permutations
from collections import Counter
import sympy as s
Q=s.Rational
V=[s.Matrix(x) for x in [(1,0,0),(0,1,0),(0,0,1),(-Q(2,7),-Q(3,7),-Q(6,7))]]
I=s.eye(3)
X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
def pauli(v): return sum((v[i]*m for i,m in enumerate([X,Y,Z])),s.zeros(2))
def B(v,p,q): return s.kronecker_product(pauli(v),s.diag(p,-q))
def clean(m): return m.applyfunc(s.simplify)
def key(v): return tuple(v)
def half(n): return 2*n*n.T/n.dot(n)-I
def refl(n): return I-2*n*n.T/n.dot(n)
for p,q in [(Q(3,4),Q(1,4)),(Q(1,2),Q(1,2))]:
    counts=Counter(); joint=Counter(); signed=0
    for t,w in enumerate(V):
        rest=[i for i in range(4) if i!=t]
        for i,j in combinations(rest,2):
            a,b=V[i],V[j]
            assert a.cross(b)!=s.zeros(3,1)
            counts['singleton-singleton constant']+=1
            # reflection is the second compatible orientation from two axial scores.
            w2=refl(a.cross(b))*w
            assert w2!=w and a.dot(w2)==a.dot(w) and b.dot(w2)==b.dot(w)
            joint['singleton-singleton two']+=1
        for i in rest:
            v=V[i]; a,b=[V[j] for j in rest if j!=i]
            R=half(a+b); F=refl(a.cross(b))
            assert R*a==b and R*b==a and F*a==a and F*b==b
            n=a+b; U=s.kronecker_product(pauli(n),s.eye(2))
            # Unnormalized U; divide by n·n in conjugation.
            for x in V:
                assert clean(U*B(x,p,q)*U.H/n.dot(n))==B(R*x,p,q)
            if p==q:
                n=a.cross(b); U=s.kronecker_product(pauli(n),X)
                for x in V:
                    assert clean(U*B(x,p,q)*U.H/n.dot(n))==B(F*x,p,q)
            rv=R*v
            if rv==v: mode='signed'
            elif rv==-v: mode='unsigned'
            else: mode='constant'
            assert mode==('unsigned' if t==3 else 'constant')
            if mode=='unsigned':
                assert a.dot(b)==v.dot(a)==v.dot(b)==0
                # Exact polynomial identity on sphere, checked symbolically.
                x=s.Matrix(s.symbols('x y z'))
                assert s.expand(x.dot(x)-a.dot(x)**2-b.dot(x)**2-v.dot(x)**2)==0
                assert F*v==-v
            counts['singleton-pair '+mode]+=1
            orb=[w,R*w]+([F*w,R*F*w] if p==q else [])
            # Independent dot-pair / signed volume test against orbit construction.
            for y in orb:
                assert sorted([a.dot(y),b.dot(y)])==sorted([a.dot(w),b.dot(w)])
                if p!=q:
                    assert (a.dot(y),b.dot(y),a.cross(b).dot(y)) in [(a.dot(w),b.dot(w),a.cross(b).dot(w)),(b.dot(w),a.dot(w),-a.cross(b).dot(w))]
            fiber={key(y) for y in orb if v.dot(y)==v.dot(w)}
            joint['singleton-pair '+str(len(fiber))]+=1
            # Every split invariant under coordinate relabeling and simultaneous rotation.
            P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
            assert half(P*(a+b))*P==P*R
            assert refl((P*a).cross(P*b))*P==P*F
            assert half(b+a)==R and refl(b.cross(a))==F
    assert sum(counts.values())==24
    print('p,q',p,q, 'common',sorted(counts.items()),'joint',sorted(joint.items()))
# Adverse controls: common scalars are constant for nonparallel axial rotations;
# the classification cannot be extended to parallel axes (signed), or to a
# general pair normal not orthogonal to the singleton's axis.
assert half(V[0]+V[1])*(V[0]+V[1])==V[0]+V[1]
assert half(V[0]+V[1])*V[2]==-V[2]
print('exact checks passed; identity comparison preserves each full density and every relation')
