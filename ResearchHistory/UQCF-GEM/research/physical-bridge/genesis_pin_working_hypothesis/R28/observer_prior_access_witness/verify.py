from fractions import Fraction as F
from itertools import product
import sympy as s

# W,X,A.  Equal context masses. Fixed A-to-X decoder, not an executed read.
cells=list(product(range(2),repeat=3))
p={k:F(0) for k in cells}
for w,x,a in cells:
    p[w,x,a]=F(1,4) if w==0 and a==x else F(1,8) if w==1 else F(0)

def score(table,w):
    q={(x,a):table[w,x,a] for x,a in product(range(2),repeat=2)}
    z=sum(q.values()); assert z>0
    m=[sum(q[x,a] for a in range(2)) for x in range(2)]
    assert all(m)
    blind=F(1,2)*sum(abs(q[0,a]/m[0]-q[1,a]/m[1]) for a in range(2))
    opt=sum(max(q[0,a],q[1,a]) for a in range(2))/z
    fixed=sum(q[x,x] for x in range(2))/z
    return blind,opt,fixed,max(m)/z
assert score(p,0)==(1,1,1,F(1,2))
assert score(p,1)==(0,F(1,2),F(1,2),F(1,2))
for w in range(2):
    for bit in range(2):
        assert sum(p[w,x,a] for x,a in product(range(2),repeat=2) if x==bit)==F(1,4)
        assert sum(p[w,x,a] for x,a in product(range(2),repeat=2) if a==bit)==F(1,4)
# Exhaustive independent support-mask diagnostic: exact=one cell per row with opposite columns;
# blind+balanced=all four cells. Independent enumeration through allowed support sets.
valid=[]
for mask in range(256):
    support={cells[i] for i in range(8) if mask>>i&1}
    for good,flip in product(range(2),repeat=2):
        g={(x,a) for w,x,a in support if w==good}
        b={(x,a) for w,x,a in support if w!=good}
        if g=={(0,flip),(1,1^flip)} and len(b)==4:
            valid.append((mask,good,flip))
expected=[]
for good,flip in product(range(2),repeat=2):
    target=[(w,x,a) for w,x,a in cells if w!=good or a==x^flip]
    expected.append((sum(1<<cells.index(k) for k in target),good,flip))
assert sorted(valid)==sorted(expected) and len(valid)==4
assert all(mask.bit_count()==6 for mask,_,_ in valid)
# Pure and mixed diagnostic share all diagonal effects; pure rival is literally same density matrix.
v=s.Matrix([s.sqrt(s.Rational(p[k].numerator,p[k].denominator)) for k in cells]); rho=v*v.T
classical=s.diag(*[s.Rational(p[k].numerator,p[k].denominator) for k in cells])
assert v.dot(v)==1 and rho*rho==rho and rho.trace()==1
assert rho.diagonal()==classical.diagonal() and rho!=classical
assert rho.rank()==1 and classical.rank()==6
# Relabel W, X, A independently, transform decoder correspondingly, preserve scores.
for fw,fx,fa in product(range(2),repeat=3):
    q={(w^fw,x^fx,a^fa):p[w,x,a] for w,x,a in cells}
    assert score(q,fw)[:2]==(1,1) and score(q,1^fw)[:2]==(0,F(1,2))
    assert sum(q[fw,x,a] for x,a in product(range(2),repeat=2) if x==a^fx^fa)==F(1,2)
# Duplicated answer in both contexts cannot witness changed capability.
dup={k:F(1,4) if k[1]==k[2] else F(0) for k in cells}
assert all(score(dup,w)[:2]==(1,1) for w in range(2))
# Partial recovery, and skew-prior no advantage with positive equal-prior contrast.
q={k:F(0) for k in cells}
for w,x,a in cells: q[w,x,a]=F(3,16) if x==a else F(1,16)
assert score(q,0)==(F(1,2),F(3,4),F(3,4),F(1,2))
for w in range(2):
    for x,a in product(range(2),repeat=2): q[w,x,a]=[[F(3,10),F(1,10)],[F(1,20),F(1,20)]][x][a]
assert score(q,0)==(F(1,4),F(4,5),F(7,10),F(4,5))
# Original target from reviewed proof; fixed A is blind, C distinguishes; no good context among A/B/C labels for A.
original=[(0,0,0),(0,0,1),(1,1,2),(1,2,3)]
target=[t for t in original if t[1] in (1,2)]
assert len(target)==2 and len({t[0] for t in target})==1 and len({t[2] for t in target})==2
print('256 support masks; 4 exact valid context/decoder orientations; minimal 6 occupied cells')
print('exact vs blind D=1,0; success=1,1/2; W independent of X and A individually')
print('8 relabelings; duplicate, partial, skew-prior, inherited-target controls passed')
print('pure rank 1 vs diagonal rank 6; equal commuting statistics only; static pure rival identical full state')
