"""R27 joint consistency test. Run with SymPy and assertions enabled."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intersection_branches import V, B, U, proj, zero
I=s.I
Id=s.eye(3)
T=s.diag(U,1)
assert zero(T-T.H) and zero(T*T-Id)
P=[proj(V.row_join(B)[:,j]) for j in range(7)]
Q=[s.simplify(T*p*T) for p in P]
assert zero(Q[0]-P[2]) and zero(Q[2]-P[0]) and not zero(Q[5]-P[5])
assert len({tuple(p) for p in P+Q})==12
r=s.sqrt(530)
a=18*(24-r)/5
b=(62*r-1419)/5
c=s.simplify(a-(b+1)/2)
assert a>0 and b>0 and c>0 and s.simplify(2*c+b+1-2*a)==0
def contrast(L):
    return c*(L[0]+L[2])+b*L[4]+L[5]-a*(L[1]+L[3])
assert zero(contrast(P)-contrast(Q))
print("Shared traceless contrast identity PASS")
# X commutes with the isometry exchanging the two complete descriptions.
E=s.diag(1,1,0)
d2=s.Rational(4770,5184)
A=P[0]+P[2]-(1+d2)*E+2*d2*(Id-E)
Y=(T+Id)*Id[:,1]*Id[:,2].H
X=s.simplify(A/8-(Y+Y.H)+I*(Y-Y.H)/2)
assert zero(T*X*T-X) and zero(X.H-X) and s.simplify(X.trace())==0
assert s.simplify((X**2).trace())<100
def scores(X,L):
    return [s.simplify((X*p).trace()) for p in L]
v=scores(X,P)
assert v==scores(X,Q) and v[0]==v[2]==0
assert v[1]<v[3]<v[6]<v[5]<v[0]<v[4] or v[3]<v[1]<v[6]<v[5]<v[0]<v[4]
print("Centered local scores", [round(float(x),7) for x in v])
g=min(v[j]-v[i] for i in (1,3) for j in (0,2,4,5))
assert g>0
print("Minimum signed margin at epsilon 1/32",s.N(g/32,10))
states=[Id/3+sign*X/32 for sign in (1,-1)]
for rho in states:
    assert s.simplify(rho.trace())==1
    assert all(s.simplify(rho[:j,:j].det())>0 for j in range(1,4))
def gaps(v):
    return [abs(s.simplify(v[i]-v[j])) for i in range(7) for j in range(i)]
m,n=scores(states[0],P),scores(states[1],Q)
assert m[0]==n[2] and m[2]==n[0]
assert gaps(m)==gaps(n) and sum(x!=0 for x in gaps(m))==20
assert m==scores(states[0],Q) and n==scores(states[1],P)
print('Full-rank local states, shared endpoint values and 21 absolute gaps PASS')
print('Nonzero absolute gaps per list',sum(x!=0 for x in gaps(m)))
L=s.simplify((states[0]*contrast(P)).trace())
assert L>0 and s.simplify(L+(states[1]*contrast(Q)).trace())==0
print("Incompatible common contrast values",s.N(L,9),s.N(-L,9))
def rank(L):
    return s.Matrix.hstack(*(p.reshape(9,1) for p in L)).rank()
assert rank(P+Q)==9
assert rank([p-P[0] for p in P+Q])==8
print('Joint rank 9, centered rank 8 PASS')
def fit(v1,v2):
    # A shared endpoint anchors both lists up to a common additive constant.
    return s.simplify(c*(v1[0]+v1[2])+b*v1[4]+v1[5]-a*(v1[1]+v1[3])
                      -c*(v2[0]+v2[2])-b*v2[4]-v2[5]+a*(v2[1]+v2[3]))
for i in (1,-1):
    for j in (1,-1):
        residual=fit([i*z for z in v],[j*z for z in v])
        assert (residual==0)==(i==j)
        print("Relative signs",i,j,"PASS" if i==j else "EXCLUDED")
print("PASS")
