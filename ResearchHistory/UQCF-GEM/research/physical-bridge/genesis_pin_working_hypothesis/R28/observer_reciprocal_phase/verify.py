import sympy as s
from itertools import product
I=s.I
Y=s.Matrix([[0,-I],[I,0]])
E=s.eye(2)
k=s.kronecker_product
real=lambda A:((A+A.conjugate())/2).applyfunc(s.expand)
checks=0
def check(v):
 global checks
 assert v
 checks+=1
# Exact rational qubit pairs, including nonzero real components and boundary cases.
vals=[s.Rational(j,4) for j in range(-4,5)]
states=[]
for x,y,z in product(vals,repeat=3):
 if x*x+y*y+z*z<=1:
  a=s.Matrix([[1+z,x-I*y],[x+I*y,1-z]])/2
  states.append((a,y))
# bounded deterministic subset for pairwise matrix checks
sample=states[::7]+[(E/2,0),((E+Y)/2,1),((E-Y)/2,-1)]
for (a,t),(b,u) in product(sample,repeat=2):
 p=k(a,b);q=k(a.conjugate(),b)
 delta=real(p-q)
 check(delta==t*u*k(Y,Y)/2)
 check(real(p)==real(k(a.conjugate(),b.conjugate())))
 check(s.trace(a)==s.trace(b)==1)
 # Spectral witness: +/-1 eigenspaces of real Y tensor Y.
 F=(s.eye(4)+k(Y,Y))/2
 check(F==F.conjugate() and F*F==F)
 check(abs(s.expand(s.trace(F*delta)))==abs(t*u))
 check((delta*delta).applyfunc(s.expand)==(t*u)**2*s.eye(4)/4)
 check(s.trace(delta)==0)
 # Local comparison cannot distinguish target conjugates
 check(real(a)==real(a.conjugate()))
# Correlated alternatives: each local marginal I/2; relative phase survives globally.
plus=(s.eye(4)+k(Y,Y))/4;minus=(s.eye(4)-k(Y,Y))/4;blank=s.eye(4)/4
for m in [plus,minus,blank]:
 check(m==m.conjugate() and s.trace(m)==1)
 check(all(e>=0 for e in m.eigenvals()))
 for side in [0,1]:
  marginal=s.Matrix(2,2,lambda i,j:sum(m[2*i+h,2*j+h] if side==0 else m[2*h+i,2*h+j] for h in range(2)))
  check(marginal==E/2)
check(plus-minus==k(Y,Y)/2)
check(s.trace(F*(plus-minus))==1)
check(s.trace(F*(blank-blank))==0)
print(f'states={len(states)} sample={len(sample)} pairs={len(sample)**2} exact_assertions={checks}')
