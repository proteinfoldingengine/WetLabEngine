"""Exact local interval and six-copy checks. Run with assertions enabled."""
import sympy as s
import contextlib,io
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intrinsic_gain import (P,f,g,n,a,b,K,D,L,S,score,zero,roots,T4,
        f4,g4,n4,m4,X,Y,Aplus,Aminus,r,gap)
assert zero(P[5]-f*f.H)
F,c,t,h=s.symbols('F c t h',positive=True)
E=s.eye(3)
w=s.Matrix([F,c/2,t/2])
slack=1-F-(c**2+t**2)/(4*F)
rho=w*w.H/F+s.diag(0,h,slack-h)
assert s.simplify(rho.trace()-1)==0
lo=(2*F-c)**2/(8*F)
for sign in [1,-1]:
    u=(f+sign*g)/s.sqrt(2)
    assert s.simplify(score(rho,u*u.H)-lo-h/2-(1+sign)*c/2)==0
assert s.simplify(slack.subs(F,c/2)-(2*c-2*c**2-t**2)/(2*c))==0
print("Original f ray, interval endpoints, zero criterion PASS")
v=((10-a)*g-b*n)/r
u=b*g-a*n
alpha=s.simplify((v.H*u)[0])
assert s.simplify(alpha-10*b/r)==0 and 0<alpha<1
threshold=s.simplify(2*alpha/(1+alpha**2))
for m in [threshold/2,threshold,(threshold+1)/2,s.Integer(1)]:
    C=s.simplify(m*alpha)
    for z in [C/2,(1-s.sqrt(1-m*m))/2,s.Rational(1,2)]:
        rem=s.simplify(1-z-m*m/(4*z))
        if rem<0:
            assert z==C/2 and m>threshold
            continue
        vec=z*f+m*u/2
        for e in [v,(b*g+(10-a)*n)/r]:
            state=vec*vec.H/z+rem*e*e.H
            assert s.simplify(state.trace()-1)==0 and score(state,L)==0
            assert s.simplify(score(state,D)-K*b*m)==0
            assert s.simplify(score(state,Aplus-Aminus)-C)==0
            assert s.simplify(score(state,Aminus)-(2*z-C)**2/(8*z)-(rem/2 if e==v else 0))==0
print("Below, at and above threshold and maximal gap PASS")
print("Threshold fraction of maximum",s.N(threshold,12))
for j in (0,1):
    for z in roots:
        W=T4**j*f4.row_join(g4).row_join(n4/2+s.sqrt(3)*z*m4/2)
        local=s.simplify(W.H*Y*W)
        q=score(local,P[5])
        C=10*gap/(K*r)
        small=score(local,[Aminus,Aplus][j])
        bound=s.simplify((2*q-C)**2/(8*q))
        assert q==s.Rational(1,4) and small>=bound>0
        assert s.simplify(small-(q-C/2))==0
print("Six copies, F =",q,"lower bound",s.N(bound,12),"actual smaller score",s.N(small,12))
print("PASS")
