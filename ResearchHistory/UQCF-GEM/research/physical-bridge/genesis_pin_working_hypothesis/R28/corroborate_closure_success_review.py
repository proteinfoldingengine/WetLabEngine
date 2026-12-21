"""Separate coordinator check of reviewer-specific exact values, no random inputs."""
import sympy as s
import json
I=s.eye(3)
z,x,u=I[:,0],I[:,1],I[:,2]
rt=s.sqrt
H=(59*x-32*u)/rt(4505)
X=(rt(265)*x+4*rt(201)*z)/59
Y=(rt(17)*H-X)/4
C=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])
G=u*u.T/3
inner=lambda a,b:s.simplify((a.T*b)[0])
val=lambda A,b:inner(b,A*b)
D=(5*rt(265)*x+rt(337)*z)/(59*rt(2))
Vx=(8*D-rt(34)*H)/(3*rt(2))
results={"X_norm_squared":inner(X,X),"H_norm_squared":inner(H,H),
         "Y_norm_squared":inner(Y,Y),"X_dot_Y":inner(X,Y),"H_dot_Y":inner(H,Y),
         "X_closure":val(C,X),"removal_precursor_G":val(G,Vx),
         "h_closure":val(C,H),"sharp_d_G":val(G,(X+Y)/rt(2))}
expected={"X_norm_squared":1,"H_norm_squared":1,"Y_norm_squared":1,"X_dot_Y":0,
          "H_dot_Y":4/rt(17),"X_closure":s.Rational(265,13924),
          "removal_precursor_G":s.Rational(1024,7155),"h_closure":s.Rational(281,612),
          "sharp_d_G":s.Rational(32,795)}
assert all(s.simplify(results[k]-v)==0 for k,v in expected.items())
print(json.dumps({k:str(v) for k,v in results.items()},sort_keys=True,indent=2))
