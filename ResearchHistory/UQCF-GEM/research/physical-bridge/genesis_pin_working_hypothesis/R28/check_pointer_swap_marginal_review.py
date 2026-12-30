"""Coordinator's exact corroboration of four reviewer rejecting controls.
Public frozen ref251 data: no random campaign or physical occurrence.
"""
import sympy as s
R=s.Rational
def ket(r,p,o):
    return s.eye(81)[:,9*r+3*p+o]
def bra(i):return s.eye(2)[i,:]
F=s.Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]])
z,x,u=(s.eye(3)[:,i] for i in range(3))
swap=lambda a,b:s.eye(3)-(a-b)*(a-b).T
S=s.kronecker_product(s.eye(9),swap(z,x),s.eye(3))
Vp=R(1,10)*ket(0,0,1)*bra(0)
Vm=R(1,2)*ket(1,0,1)*bra(0)
U=ket(2,2,1)*bra(0)+ket(2,2,2)*bra(1)
A=Vp+S*Vm+U*s.diag(s.sqrt(R(37,50)),1)
B=S*A
rho=s.eye(2)/2
v=s.Matrix([5,-1,-1,0,0,0,0,0,0])/(3*s.sqrt(3))
E=s.kronecker_product(z*z.T,F)
def J(W,e):return s.simplify(s.trace(s.kronecker_product(s.eye(9),e)*W*rho*W.H))
def mass(W,e):
    K=sum((v[r]*W[9*r:9*r+9,:] for r in range(9)),s.zeros(9,2))
    return s.simplify(s.trace(e*K*rho*K.H))
def channel_witness(W):
    # One record/old matrix element for logical |0><0|, sufficient to reject equality.
    return s.simplify(sum(W[3*p+1,0]*s.conjugate(W[3*p+1,0]) for p in range(3)))
inv=s.kronecker_product((z+x)*(z+x).T/2,F)
assert J(A,inv)==J(B,inv)==R(13,800)
print("S-invariant off-diagonal effect",J(A,inv),J(B,inv))
T=s.kronecker_product(s.eye(9),swap(z,u),s.eye(3))
assert mass(A,E)==R(1,864) and mass(T*A,E)==R(1333,97200)
print("z/u swap mass",mass(A,E),mass(T*A,E))
TO=s.kronecker_product(s.eye(9),swap(z,x),swap(z,x))
assert (TO*A).H*(TO*A)==s.eye(2)
assert channel_witness(A)==R(1,100) and channel_witness(TO*A)==0
print("old+pointer swap reduced channel witness",channel_witness(A),channel_witness(TO*A))
remainder=1-R(1,2)**2-R(9,10)**2
assert remainder==-R(3,50)
print("overweight completion remainder",remainder)
print("PASS four exact corroborating rejecting controls")
