"""Exact test for the opposite 023 orientation after fixing the 012 sign."""
import sympy as s
I=s.I
# Gram scale 72. Fix 03 and reverse phase of the 023 cyclic product.
B=s.Matrix([[72,69+3*I],[69-3*I,72]])
X=s.Matrix([62,59-3*I])
a=69+3*I
b=59+3*I
rev=s.cancel(62*a.conjugate()*b/(a*b.conjugate()))
assert s.expand(a*rev*b.conjugate()-s.conjugate(a*62*b.conjugate()))==0
for z in [62,rev]:
 Y=s.Matrix([b,z])
 m=s.expand((X.H*B.inv()*Y)[0])
 e,f=[s.expand(72-(V.H*B.inv()*V)[0]) for V in (X,Y)]
 assert e==f and e>0
 M=s.expand(m*s.conjugate(m))
 slack=s.expand(M-(s.sqrt(4770)-e)**2)
 assert bool(slack<0)==(z==rev)
 print('023 reversed',z==rev,'upper magnitude',s.N((s.sqrt(M)+e)/72,14),'required',s.N(s.sqrt(4770)/72,14))
