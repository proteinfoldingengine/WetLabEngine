import sympy as s
from itertools import product
I=s.I
h=s.Matrix([1,0,0])
E=s.eye(3)
def proj(v):
    return v*v.conjugate().T/(v.conjugate().T*v)[0]
P=proj(h)
def simp(M):
    return M.applyfunc(s.simplify)
def calc(vs):
    Z=[simp((E-P)*proj(v)*P) for v in vs]
    K=simp(sum((z*z.conjugate().T for z in Z),s.zeros(3)))
    W=[s.simplify(s.trace(P*proj(v))) for v in vs]
    cols=[(E-P)*v for v,w in zip(vs,W) if w!=0]
    R=s.Matrix.hstack(*cols).rank() if cols else 0
    assert K.rank()==R
    assert s.simplify(s.trace(K)-sum(w*(1-w) for w in W))==0
    assert simp(K*P)==s.zeros(3)
    assert simp(K-K.conjugate().T)==s.zeros(3)
    return K
pool=[s.Matrix([1,a,b]) for a,b in product((-1,0,1),repeat=2) if (a,b)!=(0,0)]+[s.Matrix(v) for v in [(0,1,0),(0,0,1),(0,1,1),(1,0,0)]]
universe=set(product(range(12),repeat=2))
records=[]
for i,j in sorted(universe):
    v,w=pool[i],pool[j]
    k=calc([v,w])
    assert k==calc([w,v])
    assert k==calc([I*v,-2*w])
    records.append((i,j))
def valid(r):
    return len(r)==len(set(r)) and set(r)==universe
assert valid(records) and not valid(records[:-1]) and not valid(records+[records[0]]) and not valid(records[:-1]+[(99,99)])
a=s.Matrix([2,1,0]); y=s.Matrix([1,0,1]); b=s.Matrix([1,I,I]); z=s.Matrix([1,-I,I])
for name,vs in [('350',[a,y,b,z]),('351 mirror',[a,y,b,b.conjugate()])]:
    k=calc(vs)
    assert k.rank()==2
    print(name, 'K=',k.tolist(),'trace=',s.trace(k))
vs=[s.Matrix([1,a,b]) for a,b in [(s.sqrt(2),0),(-s.sqrt(2),0),(0,s.sqrt(2)),(0,-s.sqrt(2))]]
k=calc(vs)
assert k==s.diag(0,s.Rational(4,9),s.Rational(4,9))
assert simp((E-P)*sum((proj(v) for v in vs),s.zeros(3))*P)==s.zeros(3)
weights=lambda v,others: sorted(s.simplify(s.trace(proj(v)*proj(w))) for w in others)
assert weights(h,vs)==[s.Rational(1,3)]*4
for j,v in enumerate(vs):
    assert weights(v,[h]+vs[:j]+vs[j+1:])==[s.Rational(1,9)]*3+[s.Rational(1,3)]
assert calc([h,s.Matrix([0,1,0])])==s.zeros(3)
print('144 ordered pairs; reversal/rephase; 3 identity-record rejects; symmetric singleton K=diag(0,4/9,4/9); zero controls PASS')
