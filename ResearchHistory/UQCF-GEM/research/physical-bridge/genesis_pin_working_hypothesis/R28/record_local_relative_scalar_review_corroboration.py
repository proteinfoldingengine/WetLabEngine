from sympy import *
Q=Rational
a,b=Q(9,14),Q(5,14); eta=1/sqrt(3)
k=(15-2*sqrt(15))/22
A=k*Matrix([[1/a,-1/sqrt(a*b)],[-1/sqrt(a*b),1/b]])
H=Matrix([[A[0,0],A[0,1]/eta],[A[1,0]/eta,A[1,1]]])
count=0
def check(x):
 global count
 assert bool(x); count+=1
def eq(x,y): check(simplify(x-y)==0)
eq(A[1,1]/A[0,0],Q(9,5))
eq(H.det(),-2*A[0,1]**2)
check(simplify(H.det()).is_negative)
eq((Matrix([[1,1]])*H*Matrix([1,1]))[0],Q(182,33)-Q(826,495)*sqrt(15))
check(simplify((Matrix([[1,1]])*H*Matrix([1,1]))[0]).is_negative)
check(simplify(4-(H[0,0]-H[0,1])).is_positive)
check(simplify(4-(H[1,1]-H[1,0])).is_positive)
x,y,u,v=symbols('x y u v',real=True)
z=x+I*y;w=u+I*v
eq(expand_complex((z*conjugate(w))*conjugate(z*conjugate(w))-(w*conjugate(z))*conjugate(w*conjugate(z))),0)
# Two opposite slots have the same norm 1/24, while the affine effect distinguishes the normalized states.
eq(24*(A[1,1]-A[0,0])/192,A[0,0]/10)
check(simplify(A[0,0]/10).is_positive)
check(A[0,1]!=0) # orthogonal tags force zero cross block, cannot match target.
print(f'{count} exact targeted checks: deconvolution, negative witness, row bound, complex-token symmetry, normalized opposite-slot separation, orthogonal tags.')
