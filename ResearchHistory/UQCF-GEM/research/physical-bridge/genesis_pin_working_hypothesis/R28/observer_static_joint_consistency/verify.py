from itertools import product, combinations
import sympy as s
I=s.eye(3); Q=s.Rational
X=s.Matrix([[0,3,0],[3,0,4],[0,4,0]])
L=(5*I-X)/10; R=(5*I+X)/10
count=0
def check(ok):
    global count
    assert ok
    count+=1
def inside(A): return A==A.T and A[0,2]==0 and A[2,0]==0
def pos(A):
    return all(A.extract(k,k).det()>=0 for n in (1,2,3) for k in combinations(range(3),n))
def joint(effects, js):
    check(set(js)==set(product((0,1),repeat=len(effects))))
    check(sum(js.values(),s.zeros(3))==I)
    for A in js.values(): check(inside(A) and pos(A))
    for i,E in enumerate(effects): check(sum((A for b,A in js.items() if b[i]),s.zeros(3))==E)
def prob(vals,b): return s.prod(v if k else 1-v for v,k in zip(vals,b))
# All ordered triples of endpoint pairs from {0,1/2,1}^2.
for pairs in product(list(product((Q(0),Q(1,2),Q(1)),repeat=2)),repeat=3):
    a,b=zip(*pairs); es=[p*L+q*R for p,q in pairs]
    js={bits:prob(a,bits)*L+prob(b,bits)*R for bits in product((0,1),repeat=3)}
    joint(es,js)
E=R; F=I/4+R/2
check(E*F==F*E); check(not inside(E*F)); check((E*F)[0,2]==Q(3,50))
check(inside(E) and inside(F)); check(pos(E) and pos(I-E) and pos(F) and pos(I-F))
# Reducible block families: commuting effects on 01 or 12.
for edge in (0,1):
    B=s.zeros(3); B[edge,edge+1]=B[edge+1,edge]=1
    for coeffs in product((Q(-1,2),Q(0),Q(1,2)),repeat=3):
        es=[(I+t*B)/2 for t in coeffs]
        js={bits:s.prod([A if k else I-A for A,k in zip(es,bits)]) for bits in product((0,1),repeat=3)}
        joint(es,js)
# All-refinements premise forces arbitrary rank-one effect into S.
v=s.Matrix([1,0,1]); P=v*v.T/2; J=P/3
ambient=[J,I/2-J,I/3-J,I/6+J]
check(all(pos(A) for A in ambient)); check(sum(ambient,s.zeros(3))==I)
check(ambient[0]+ambient[1]==I/2 and ambient[0]+ambient[2]==I/3)
check(not inside(J))
# Missing/corrupt atom controls.
es=[E,F]; js={bits:prob((0,Q(1,4)),bits)*L+prob((1,Q(3,4)),bits)*R for bits in product((0,1),repeat=2)}
joint(es,js)
wrong=dict(js); wrong.pop((0,0)); check(set(wrong)!=set(product((0,1),repeat=2)))
wrong=dict(js); wrong[0,0]+=I/10; check(sum(wrong.values(),s.zeros(3))!=I)
check(X==I*X*I and E==I*E*I)
print(f'{count} exact assertions; 729 affine triples; 54 block triples; identity survives')
