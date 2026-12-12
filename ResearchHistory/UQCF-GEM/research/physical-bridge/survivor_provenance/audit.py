"""Exact diagnostic reconstruction of archived Genesis projectors, not a native caller."""
import sympy as s
from itertools import product, combinations
from collections import defaultdict
I=s.eye(3); J=I[:,1:]; n=[I[:,0],I[:,0]+I[:,1],I[:,0]+I[:,1]+I[:,2]]
Q=[v*v.T/(v.T*v)[0] for v in n]; P=[I-q for q in Q]
def packet(w):
    B=J; F=[]
    for j in w:
        F.append(B.T*Q[j]*B); B=P[j]*B
    M=J.T*B
    assert sum(F,s.zeros(2))==s.eye(2)-B.T*B
    return M,F
M,F=packet((0,1,2,0)); E=[M.inv().T*f*M.inv() for f in F[1:]]
assert M==s.Matrix([[s.Rational(1,2),-s.Rational(1,3)],[0,s.Rational(2,3)]])
assert all(M.T*e*M==f for e,f in zip(E,F[1:]))
S=sum(E,s.zeros(2)); c=8/(21+s.sqrt(265)); assert s.simplify((s.eye(2)-c*S).det())==0
assert s.simplify(s.trace(s.eye(2)-c*S))>0
print('survivor effects:',E,'sum:',S,'optimal common POVM scale:',c, float(c))
# All selected projections preserve rank on planes: every pair of excluded normals has nonzero overlap.
assert all((a.T*b)[0]!=0 for a,b in product(n,repeat=2))
# Search unique cumulative prefix matrices at each length, first exact nonzero proportional rejection effect.
level={tuple(J):()}; hits=[[] for _ in E]; counts=[]
for depth in range(8):
    counts.append(len(level)); new={}
    for key,w in level.items():
        B=s.Matrix(3,2,key); assert B.rank()==2
        for j in range(3):
            R=B.T*Q[j]*B
            for i,e in enumerate(E):
                z=next((a/b for a,b in zip(R,e) if b!=0),0)
                if z>0 and R==z*e: hits[i].append((depth,w,j,z))
            new.setdefault(tuple(P[j]*B),w+(j,))
    level=new
assert [h[0][0] for h in hits]==[6,1,0]
print('prefix products by depth:',counts,'rejection comparisons:',sum(counts)*9)
print('first matches:',[h[0] for h in hits])
# Reproduce selected-loss effects with direct native success-weight differences.
for i, h in enumerate(hits):
    _,w,j,z=h[0]; B=J
    for k in w: B=P[k]*B
    assert B.T*B-B.T*P[j]*B==z*E[i]
# Equal amplitude implies identical complete selected outputs for all inputs.
a=(0,1,0,1,2,1,0); b=(0,1,2,1,0,1,0)
A,Fa=packet(a); B,Fb=packet(b)
assert P[1]*P[0]*P[1]*P[2]*P[1]==P[1]*P[2]*P[1]*P[0]*P[1]
assert A==B==s.diag(s.Rational(1,4),s.Rational(2,3)) and Fa!=Fb
v=s.Matrix([1,1])/s.sqrt(2); rho=v*v.T
loss=lambda F:tuple(s.trace(f*rho) for f in F)
print('equal amplitude words:',a,b,'M:',A,'survival:',s.trace(A*rho*A.T),'losses:',loss(Fa),loss(Fb))
# Same complete current density and weight, but different aggregate per-label loss effects on the common input.
a=(0,1,0,2,1,2,0); b=(0,2,0,1,0,1,0)
A,Fa=packet(a); B,Fb=packet(b); X=A*rho*A.T; Y=B*rho*B.T
agg=lambda w,F:tuple(sum(s.trace(f*rho) for k,f in zip(w,F) if k==j) for j in range(3))
assert X==Y and agg(a,Fa)!=agg(b,Fb)
print('matched state words:',a,b,'survival:',s.trace(X),'normalized state:',X/s.trace(X),'aggregate losses:',agg(a,Fa),agg(b,Fb))
# Enumerate all reduced start/end P0 words lengths 2..9; check equal-amplitude collisions.
by=defaultdict(list); count=0
for length in range(2,10):
    for mid in product(range(3),repeat=length-2):
        w=(0,*mid,0)
        if any(x==y for x,y in zip(w,w[1:])): continue
        m,f=packet(w); by[tuple(m)].append((w,f)); count+=1
pairs=diff_order=diff_aggregate=0
for group in by.values():
    for (w,f),(u,g) in combinations(group,2):
        pairs+=1; diff_order+=f!=g
        aa=lambda w,F:tuple(tuple(sum((z for k,z in zip(w,F) if k==j),s.zeros(2))) for j in range(3))
        diff_aggregate+=aa(w,f)!=aa(u,g)
print('reduced words:',count,'equal-amplitude pairs:',pairs,'different indexed effects:',diff_order,'different label aggregate effects:',diff_aggregate)
print('PASS: exact reconstruction; physical readout, writer, and live caller not derived')
