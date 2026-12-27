import sympy as s
from itertools import combinations
I=s.I
h=s.Matrix([1,0,0]); P=h*h.H; Q=s.eye(3)-P
orig=[s.Matrix(v) for v in [(2,1,0),(1,0,1),(1,I,I),(1,-I,I)]]
mirror=orig[:3]+[s.Matrix([1,-I,-I])]
real=[s.Matrix(v) for v in [(2,1,0),(1,0,1),(1,1,1),(1,-1,1)]]
def proj(v): return s.simplify(v*v.H/(v.H*v)[0])
def tangent(E):
    v=Q*E*h
    return s.Matrix([s.re(v[1]),s.re(v[2]),s.im(v[1]),s.im(v[2])])
def families(vs):
    ps=list(map(proj,vs)); pairs=list(combinations(range(len(ps)),2)); es=ps+[(ps[i]+ps[j])**2/4 for i,j in pairs]
    return ps, [s.simplify(e) for e in es], pairs
def rank(es): return s.Matrix.hstack(*map(tangent,es)).rank()
def W(vs):
    ps=list(map(proj,[h]+vs)); return s.Matrix([[s.simplify(s.trace(x*y)) for y in ps] for x in ps])
def povm(es):
    n=len(es); es=[e/n for e in es]; return es+[s.eye(3)-sum(es,s.zeros(3))]
def dist(es,delta): return s.simplify(sum(abs(s.simplify(s.trace(e*delta))) for e in es)/2)
def check(vs,name,want):
    ps,es,pairs=families(vs); assert (rank(ps),rank(es))==want
    print(name,'rank direct, quadratic:',rank(ps),rank(es))
    effects=povm(es); assert s.simplify(sum(effects,s.zeros(3))-s.eye(3))==s.zeros(3)
    # 0 <= P_i <= I and 0 <= (P_i+P_j)/2 <= I. Squares are positive contractions.
    for e in es:
        assert s.simplify(e-e.H)==s.zeros(3)
        for f in [e,s.eye(3)-e]:
            for k in range(1,4):
                for ix in combinations(range(3),k): assert s.simplify(f.extract(ix,ix).det())>=0
    for f in [effects[-1]]:
        for k in range(1,4):
            for ix in combinations(range(3),k): assert s.simplify(f.extract(ix,ix).det())>=0
    for alt in [list(reversed(vs)),[v*ph for v,ph in zip(vs,[I,-1,-I,1])],[v.conjugate() for v in vs]]:
        ps2,es2,_=families(alt); assert (rank(ps2),rank(es2))==want
    # Stationary identity: every state and relational datum retained.
    U=s.eye(3)
    assert all(U*e*U.H==e for e in es)
    return ps,es,pairs
assert W(orig)==W(mirror)
assert s.Matrix.hstack(h,*orig).rank()==s.Matrix.hstack(h,*mirror).rank()==3
check(orig,'original',(4,4)); ps,es,pairs=check(mirror,'mirror',(3,4)); check(real,'real control',(2,2))
u=s.Matrix([0,I,-I])/s.sqrt(2); delta=h*u.H+u*h.H
assert s.simplify(delta*delta-(P+u*u.H))==s.zeros(3)
assert dist(povm(ps),delta)==0
contrasts=[s.simplify(s.trace(e*delta)) for e in es]
print('mirror single/pair contrasts:',contrasts)
print('mirror expanded classical distance:',dist(povm(es),delta))
assert dist(povm(es),delta)>0
for e,ij in zip(es[len(ps):],pairs):
    print('pair',ij,'rank with singles',rank(ps+[e]))
assert any(rank(ps+[e])==4 for e in es[len(ps):])
print('PASS: equal W, global rank, positivity, completeness, covariance, blind control, identity')
