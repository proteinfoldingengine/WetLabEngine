"""Coordinator exact corroboration of frozen ref257 strict witness; not external review.
No numerical sampling, seed, or new scientific campaign. Uses concrete record/old vectors
rather than the frozen author's coefficient-only isometry test.
"""
import sympy as s
Q=s.Rational
a,b,h=Q(9,14),Q(5,14),Q(17,108)
I=s.eye(3); z,x,u=I.columnspace()
n=s.Matrix([1/s.sqrt(3),s.sqrt(Q(2,3))]); old=s.Matrix([1,0])
e=s.eye(6).columnspace()
v=e[1]+e[5]
# Square root of the 6x6 record-only Gram: eigenvalue 43/24 on v, 1/24 elsewhere.
R=(s.eye(6)+(s.sqrt(43)-1)*v*v.T/2)/s.sqrt(24)
R=s.simplify(R)
V=s.Matrix.hstack(*[s.kronecker_product(R[:,j], n if j<3 else old) for j in range(6)])
def sim(M): return M.applyfunc(s.simplify)
def eq(A,B): return sim(A-B)==s.zeros(*A.shape)
checks=0
def ck(x):
    global checks
    assert bool(x)
    checks+=1
ck(eq(R.H*R,s.eye(6)/24+Q(7,8)*v*v.T))
ck(s.simplify(R.det())!=0)
ck(s.simplify((n.H*old)[0])==1/s.sqrt(3))
B0=s.Matrix([[a,-s.sqrt(3)/7],[-s.sqrt(3)/7,b]])
B1=s.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
Bp=s.Matrix([[a,s.sqrt(a*b)],[s.sqrt(a*b),b]])
Bm=s.Matrix([[a,-s.sqrt(a*b)],[-s.sqrt(a*b),b]])
w=s.sqrt(Q(101,294))*x+s.sqrt(Q(193,294))*u
P=sim(w*w.H); A=I-P
def matrix(P):
    A=I-P
    return sim(A.row_join(s.sqrt(a/b)*P).col_join((s.sqrt(b/a)*P).row_join(A)))
M=matrix(P)
def output(M):
    W=sim(V*M)
    # Logical basis outputs in pointer ⊗ record ⊗ old, columns stacked for each pointer slot.
    return s.Matrix.hstack(*[s.Matrix.vstack(*[W[:,3*i+j] for j in range(3)]) for i in range(2)])
T=output(M)
ck(eq(P*P,P)); ck(eq(A*P,s.zeros(3))); ck(P.rank()==1); ck(A.rank()==2)
ck(eq(T.H*T,s.eye(2)))
F=s.diag(0,Q(17,72)) # <n|F|n>=17/108, F|old>=0
ck((n.H*F*n)[0]==h);ck(eq(F*old,s.zeros(2,1)))
# Direct visible RO states and physical selected old effect, not a reduced Gram assertion.
K=V*s.kronecker_product(s.eye(2),I)
old_effect=s.kronecker_product(z*z.H,s.eye(6),F)
for B in [B0,B1,(B0+B1)/2,Bp,Bm]:
    before=sim(V*s.kronecker_product(B,I)*V.H)
    after=sim(V*M*s.kronecker_product(B,I)*M.H*V.H)
    ck(eq(before,after))
    J=s.simplify(s.trace(T*B*T.H*old_effect))
    ck(J==Q(17,4032))
    N=sim(M*s.kronecker_product(B,z*z.H)*M.H)
    ck(s.simplify(h*N[1,1]/2)==0)
# A and P linearly independent: coefficient matrices cannot vanish together or individually
# for nonzero logical linear combination. Explicit evaluation on basis supported in A and P.
ck(eq(A*z,z)); ck(eq(P*w,w)); ck(eq(P*z,s.zeros(3,1))); ck(eq(A*w,s.zeros(3,1)))
# Tag subspaces record ranges directly computed from R; disjoint, each dimension 3.
ck(R[:,:3].rank()==3);ck(R[:,3:].rank()==3);ck(R.rank()==6)
# Rejecting control: a non-balanced projector onto x gives exact visible eqs but fails global isometry.
bad=matrix(x*x.H); Tbad=output(bad)
for B in [B0,B1]:
    ck(eq(V*bad*s.kronecker_product(B,I)*bad.H*V.H,V*s.kronecker_product(B,I)*V.H))
ck(not eq(Tbad.H*Tbad,s.eye(2)))
print("strict witness Tdagger T =",sim(T.H*T))
print("direct full RO equality for two inputs, midpoint, endpoints; J=17/4032, S=0")
print("record dimensions 3+3=6; A,P independent, no nonzero pure-old-output ray")
print("unbalanced projector rejects physical isometry, Tbad Gram =",sim(Tbad.H*Tbad))
print("PASS",checks,"exact assertions")
