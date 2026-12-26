"""Exact finite-QM controls, no random samples; see UNRESOLVED_CLOSURE_HISTORY.md."""
import json
import sympy as s

R=s.Rational
I=s.eye(3)
z,x,u=(I[:,i] for i in range(3))
P=lambda v:v*v.H
p0=I-P(z)
p1=I-P(z+x)/2
p2=I-P(z+x+u)/3
legs=[I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0]
C=legs[4].H*legs[4]
G=legs[2].H*legs[2]
N=lambda rho:sum((k*rho*k.H for i,k in enumerate(legs) if i!=2),s.zeros(3))
dual=lambda e:sum((k.H*e*k for i,k in enumerate(legs) if i!=2),s.zeros(3))
tr=lambda e,r:s.simplify(s.trace(e*r))
E=[C,dual(C),dual(dual(C))]
d=(x+u)/s.sqrt(2)
H=(271*x-19*u)/s.sqrt(73802)
count=0
def eq(a,b):
    global count
    if isinstance(a,s.MatrixBase):
        assert all(s.simplify(v)==0 for v in a-b),(a,b)
    else: assert s.simplify(a-b)==0,(a,b)
    count+=1
def yes(a):
    global count
    assert a
    count+=1
def hist(r):
    out=[]
    for _ in E:
        out.append(tr(C,r))
        r=N(r)
    return out
def psd(r):
    eq(r,r.H)
    for n in (1,2,3):
        import itertools
        for ix in itertools.combinations(range(3),n):
            yes(s.simplify(r.extract(ix,ix).det())>=0)
eq(sum((k.H*k for k in legs),s.zeros(3)),I)
eq(G,P(u)/3)
eq(dual(I),I-G)
eq(dual(G),R(4,9)*G)
eq(C,s.Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]]))
eq(E[1],s.Matrix([[0,0,0],[0,R(1,8),-R(7,72)],[0,-R(7,72),R(113,324)]]))
eq(E[2],s.Matrix([[0,0,0],[0,R(1,16),-R(23,432)],[0,-R(23,432),R(1237,5832)]]))
eq(R(162,41)*E[0]-R(810,41)*E[1]+R(972,41)*E[2],G)
for j,e in enumerate(E):
    eq(e*z,s.zeros(3,1))
    eq(tr(e,P(x)),R(1,4*2**j))
    eq(tr(e,P(d)),hist(P(d))[j])
eq(hist(P(d))[0],R(17,72));eq(hist(P(d))[1],R(181,1296));eq(hist(P(d))[2],R(1961,23328))
eq(tr(G,P(d)),R(1,6))
eq(H.H*H,s.eye(1))
eq(tr(E[1],P(H)),R(181,1296))
eq(tr(G,P(H)),R(361,221406))
t=s.symbols("t",real=True)
g=R(19,1296);a=R(145,648);b=R(7,36)
eq((g-a*t)**2-b**2*t*(1-t),(2*t-1)*(73802*t-361)/1679616)
yes(g-a*R(361,73802)>0)
# Sharpness is a globally reversible carrier rotation; no common comparator required.
J=(19*x+271*u)/s.sqrt(73802)
U=z*z.H+H*d.H+J*((x-u)/s.sqrt(2)).H
eq(U.H*U,I);eq(U*d,H)
swap=P(x)+z*u.H+u*z.H
eq(swap.H*swap,I);eq(tr(G,swap*P(d)*swap.H),0)
eq(tr(E[1],swap*P(d)*swap.H),R(1,16))
# Two earliest readings do not determine G, even at the original data.
delta=s.Matrix([[-R(59,69),0,0],[0,R(32,69),1],[0,1,R(9,23)]])
alt=P(d)-delta/10
psd(alt);eq(s.trace(alt),1)
for e in E[:2]:eq(tr(e,alt),tr(e,P(d)))
yes(tr(G,alt)!=tr(G,P(d)))
# Every silent first history reading in [0,1/8] is attainable (analytic family).
for q in (0,R(1,3),1):
    rho=q*P(x)+(1-q)*P(z)
    eq(tr(G,rho),0);eq(tr(E[1],rho),q/8)
# General complex PSD examples and covariance under a nontrivial complex frame permutation.
V=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
eq(V.H*V,I)
for rho in (P(z),P(x),P(u),P(d),P(H),alt,I/3,P((x+s.I*u)/s.sqrt(2)),P((z+x+s.I*u)/s.sqrt(3))):
    hs=hist(rho)
    eq(R(162,41)*(hs[0]-5*hs[1]+6*hs[2]),tr(G,rho))
    for j,e in enumerate(E):
        eq(tr(e,rho),hs[j]);eq(tr(V*e*V.H,V*rho*V.H),hs[j])
    eq(tr(V*G*V.H,V*rho*V.H),tr(G,rho))
    # explicit no-hit mass bookkeeping, not normalized conditional retest
    eq(s.trace(N(rho)),1-tr(G,rho))
    eq(tr(G,N(rho)),R(4,9)*tr(G,rho))
print(json.dumps(dict(checks=count,depth_d=[str(v) for v in hist(P(d))],
    silent_max_depth1="1/8",sharp_g=str(tr(G,P(H))),
    two_reading_control_g=str(tr(G,alt)),two_reading_control_depth2=str(hist(alt)[2]),
    identity_g="1/6",swap_g="0",coefficient=["162/41","-810/41","972/41"],
    sympy=s.__version__),indent=2,sort_keys=True))
