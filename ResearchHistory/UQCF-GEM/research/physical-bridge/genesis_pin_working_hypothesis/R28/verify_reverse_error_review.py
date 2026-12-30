import sympy as s
import json
f0,f1,f2,f3,f4=s.eye(5).columnspace()
a,b,c,d=f1-f3,f1+f4,f2-f3,f2-f4
n=(a*c.H+b*d.H)/6
l=f0*c.H/3
assert n.H*n != l.H*l
assert (n.H*n).eigenvals()=={s.Rational(1,4):1,s.Rational(1,36):1,0:3}
assert (l.H*l).eigenvals()=={s.Rational(2,9):1,0:4}
assert s.trace(l.H*l*n)==s.Rational(1,27)
K=s.Rational(4,3)*s.sqrt(2)+s.Rational(8,9)
assert s.simplify(K-(12*s.sqrt(2)+8)/9)==0
L=s.simplify((s.Rational(1,27)/K)**2)
assert L>s.Rational(1,6561)
# Genuinely complex mixing of threshold and nonthreshold coordinates.
R=s.eye(5);R[0,0]=s.Rational(3,5);R[1,1]=s.Rational(3,5);R[0,1]=4*s.I/5;R[1,0]=4*s.I/5
assert R.H*R==s.eye(5)
B=R*s.diag(*[s.Rational(i,10) for i in [8,2,6,1,4]])*R.H
P=R*s.diag(1,0,1,0,0)*R.H
Q=s.eye(5)-P
S=R*s.diag(*[s.sqrt(s.Rational(i,10)) for i in [8,2,6,1,4]])*R.H
T=R*s.diag(*[s.sqrt(1-s.Rational(i,10)) for i in [8,2,6,1,4]])*R.H
assert (S*S-B).applyfunc(s.simplify)==s.zeros(5)
assert (T*T-(s.eye(5)-B)).applyfunc(s.simplify)==s.zeros(5)
R0=R*s.diag(1/s.sqrt(s.Rational(8,10)),0,1/s.sqrt(s.Rational(6,10)),0,0)*R.H
R1=R*s.diag(0,1/s.sqrt(s.Rational(8,10)),0,1/s.sqrt(s.Rational(9,10)),1/s.sqrt(s.Rational(6,10)))*R.H
assert (R0*S-P).applyfunc(s.simplify)==s.zeros(5)
assert (R1*T-Q).applyfunc(s.simplify)==s.zeros(5)
for C in (n,l):
    assert (R0*S*C*S*R0-P*C*P).applyfunc(s.simplify)==s.zeros(5)
    assert (R1*T*C*T*R1-Q*C*Q).applyfunc(s.simplify)==s.zeros(5)
J=P-Q
nd=(n+J*n*J)/2; no=n-nd
ld=(l+J*l*J)/2; lo=l-ld
assert s.simplify(s.trace(lo.H*lo*no))==0
assert (l.H*l*n-lo.H*lo*no-ld.H*l*n-lo.H*ld*n-lo.H*lo*nd).applyfunc(s.simplify)==s.zeros(5)
print(json.dumps({"review":"7930478920","n_norm":"1/2","l_norm":"sqrt(2)/3","cubic":"1/27","threshold_compression":"pass","complex_telescoping":"pass","reviewer_tighter_coefficient":str(K),"reviewer_tighter_bound":str(L),"approximate_bound":str(L.evalf(12))},sort_keys=True,indent=2))
