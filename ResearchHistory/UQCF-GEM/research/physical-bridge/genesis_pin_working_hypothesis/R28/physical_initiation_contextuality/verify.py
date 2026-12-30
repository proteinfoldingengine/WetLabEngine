from collections import Counter
from itertools import product, combinations
from fractions import Fraction
import sympy as s

I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
K=s.kronecker_product; E=s.eye(4)
A=[[K(X,I),K(I,X),K(X,X)], [K(I,Y),K(Y,I),K(Y,Y)], [K(X,Y),K(Y,X),K(Z,Z)]]
sgn=(1,1,1,1,1,-1)
triples=list(product((-1,1),repeat=3))
def prod(xs):
    v=1
    for x in xs:v*=x
    return v

def contexts(A):return list(A)+list(map(list,zip(*A)))

def parity_options(p):return [t for t in triples if prod(t)==p]

def check_quantum(A,p):
    for ops,sign in zip(contexts(A),p):
        assert all(o.H==o and o*o==E for o in ops)
        assert all(a*b==b*a for a,b in combinations(ops,2))
        assert ops[0]*ops[1]*ops[2]==sign*E
        P=[]
        for t in triples:
            v=E
            for x,o in zip(t,ops):v=v*(E+x*o)/2
            v=s.simplify(v); assert v*v==v and v.H==v
            assert s.trace(v)==int(prod(t)==sign)
            assert v.rank()==int(prod(t)==sign)
            P.append(v)
        assert sum(P,s.zeros(4))==E
        assert all(a*b==s.zeros(4) for a,b in combinations(P,2))

def record(rows,cols):return tuple(rows)+tuple(cols)

def mismatch(rec):
    return tuple((i,j) for i,j in product(range(3),repeat=2) if rec[i][j]!=rec[3+j][i])

def parity_valid(rec,p):return tuple(map(prod,rec))==tuple(p)

# Independent full-universe enumeration: choose all 6 local contexts directly.
def universe(p):return list(product(*(parity_options(q) for q in p)))

def construct(p,cell):
    i,j=cell
    c=list(p[3:]); c[j]*=-1
    ans=[]
    # four independent row-table entries; complete last row/column algebraically
    for a,b,d,e in product((-1,1),repeat=4):
        rows=((a,b,p[0]*a*b),(d,e,p[1]*d*e),
              (c[0]*a*d,c[1]*b*e,p[2]*c[0]*a*d*c[1]*b*e))
        cols=[list(t) for t in zip(*rows)]
        assert tuple(map(prod,cols))==tuple(c)
        cols[j][i]*=-1
        ans.append(record(rows,tuple(map(tuple,cols))))
    return ans

def validate(candidate,expected,cell,p):
    if len(candidate)!=16 or len(set(candidate))!=16: return False
    if set(candidate)!=expected: return False
    if any(not parity_valid(r,p) or mismatch(r)!=(cell,) for r in candidate):return False
    return all(Counter(r[k] for r in candidate)==Counter({t:4 for t in parity_options(q)}) for k,q in enumerate(p))

def check_coupling(p):
    U=universe(p)
    assert len(U)==len(set(U))==4096
    hist=Counter(len(mismatch(r)) for r in U)
    assert hist=={1:144,3:1344,5:2016,7:576,9:16}
    all_opt=[]
    for cell in product(range(3),repeat=2):
        rows=construct(p,cell)
        expected={r for r in U if mismatch(r)==(cell,)}
        assert validate(rows,expected,cell,p)
        assert not validate(rows[:-1],expected,cell,p)
        assert not validate(rows[:-1]+rows[:1],expected,cell,p)
        alt=next(r for r in U if mismatch(r)!=(cell,))
        assert not validate(rows[:-1]+[alt],expected,cell,p)
        corrupted=list(rows[0]); t=list(corrupted[0]);t[0]*=-1;corrupted[0]=tuple(t)
        assert not validate(rows[:-1]+[tuple(corrupted)],expected,cell,p)
        all_opt+=rows
    assert len(set(all_opt))==144
    assert set(all_opt)=={r for r in U if len(mismatch(r))==1}
    for k,q in enumerate(p):assert Counter(r[k] for r in all_opt)==Counter({t:36 for t in parity_options(q)})
    probs=[Fraction(sum(cell in mismatch(r) for r in all_opt),len(all_opt)) for cell in product(range(3),repeat=2)]
    assert probs==[Fraction(1,9)]*9
    # Independent noncontextual controls (one scalar per square cell).
    violations=Counter()
    for vals in product((-1,1),repeat=9):
        r=[vals[i:i+3] for i in (0,3,6)]; c=list(zip(*r));rec=record(r,c)
        violations[sum(prod(t)!=q for t,q in zip(rec,p))]+=1
    assert violations=={1:96,3:320,5:96}
    return hist,violations,probs

check_quantum(A,sgn)
hist,viol,pr=check_coupling(sgn)
print('six commuting triples, 24 rank-one joint projectors, uniform 1/4 in I/4: PASS')
print('shared-value parity violations:', sorted(viol.items()))
print('complete six-context mismatch histogram:', sorted(hist.items()))
print('144 exact-one-mismatch records; all context marginals uniform; individual mismatch:',pr[0])
# Gauge and role transpose controls, not an imposed chronology.
B=[row[:] for row in A];B[0][0]=-B[0][0]
p2=(-1,1,1,-1,1,-1);check_quantum(B,p2);assert check_coupling(p2)==(hist,viol,pr)
C=list(map(list,zip(*A)));p3=sgn[3:]+sgn[:3];check_quantum(C,p3);assert check_coupling(p3)==(hist,viol,pr)
print('sign gauge, role transpose, missing/duplicate/substitution/parity controls: PASS')
# Complete pure stationary model: |Phi_4> = sum_i |i,i>/2.
v=s.zeros(16,1)
for i in range(4):v[5*i]=s.Rational(1,2)
rho=v*v.H
assert s.trace(rho)==1 and rho*rho==rho
red=lambda M:s.Matrix(4,4,lambda i,j:sum(M[4*i+k,4*j+k] for k in range(4)))
assert red(rho)==E/4
assert s.eye(16)*rho*s.eye(16)==rho
for ops,q in zip(contexts(A),sgn):
    for t in parity_options(q):
        P=E
        for x,o in zip(t,ops):P=P*(E+x*o)/2
        assert s.trace(rho*K(P,E))==s.Rational(1,4)
U=K(s.diag(1,1,-1,-1),E);alt=U*rho*U.H
assert U.H*U==s.eye(16) and alt!=rho and red(alt)==E/4 and alt*alt==alt
print('global pure identity model and distinguishable globally reversible alternative: PASS')
