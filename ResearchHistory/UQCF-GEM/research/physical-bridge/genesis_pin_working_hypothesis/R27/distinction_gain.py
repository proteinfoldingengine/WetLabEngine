"""Exact archive gain controls. Python, SymPy and assertions enabled."""
import contextlib,io
from itertools import combinations
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from scale_free import K,a,b,S,D,L,Id,f,g,n,zero,score,roots,P,T4,J,f4,g4,n4,m4,Xboth,D4,d
    from intersection_branches import V,B,proj
def plane(i,j):
    A=V[:,[i,j]]
    return s.simplify(A*(A.H*A).inv()*A.H)
planes=[plane(*ij) for ij in combinations(range(4),2)]
Z=S(f4,g4)
Y=Xboth
M=Z+(1-10/a)*(Y-Z)
if not __debug__:
    raise RuntimeError('Enable assertions')
for X in (M,Y):
    assert zero(X-X.H) and X.trace()==0 and s.simplify((X*X).trace())<10000
    assert s.simplify(score(X,D4)-2*K)==0
# Both states are I/4+X/400. The normalized entries below subtract rank/4
# and divide by the common gap d = 2K/400.
print("Shared gap",s.simplify(K/200))
A=f4.row_join(g4).row_join(n4/2+s.sqrt(3)*m4/2)
local=[s.simplify(A.H*X*A) for X in (M,Y)]
for j in range(2):
    for z in roots:
        W=T4**j*f4.row_join(g4).row_join(n4/2+s.sqrt(3)*z*m4/2)
        for X,H in zip((M,Y),local):
            assert zero(W.H*X*W-(-1)**j*H)
print('Six local compressions match up to sign PASS')
def values(group):
    return [tuple(s.radsimp(score(H,p)/(2*K)).simplify() for p in group) for H in local]
def compare(group):
    before,after=values(group)
    both=list(zip(before,after))
    assert all(abs(v)<=abs(u) for u,v in both)
    repeated=both*3+[(-u,-v) for u,v in both]*3
    counts=[0,0,0]
    for (u,v),(w,t) in combinations(repeated,2):
        old,new=abs(u-w),abs(v-t)
        assert new<=old
        counts[0 if new==old else 1 if new==0 else 2]+=1
    print(len(repeated),'labeled entries. Unchanged, vanished, reduced nonzero',counts)
    return before,after
rays=compare(P)
assert rays[0]==(s.Rational(1,2),5,-s.Rational(1,2),-5,0,0,0)
assert rays[1]==(s.Rational(1,2),0,-s.Rational(1,2),0,0,0,0)
plane=compare(planes)
print('Plane entries',[[round(float(i),7) for i in row] for row in plane])
for u,v in zip(rays[0],rays[1]):
    assert abs(v)<=abs(u)
w4,w5,w6=[B[:,i] for i in range(3)]
derived=[proj(11*w4+9*w6+sign*64*w5) for sign in (1,-1)]
old,new=values(derived)
assert old[0]==old[1] and new[0]!=new[1]
print('Derived gap divided by d',old[0]-old[1],s.simplify(new[0]-new[1]))
print('PASS')
