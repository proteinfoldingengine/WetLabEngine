"""Coordinator corroboration of named [254] reviewer controls in coefficient coordinates.
Independent from author verifier: reconstruct source Gram from N and tag inner products.
No random sampling. Exact SymPy rationals."""
import sympy as s
q=s.Rational
h=q(17,108); k=q(7,8)/s.sqrt(3)
G=s.diag(*[q(1,24),q(11,12),q(1,24),q(1,24),q(1,24),q(11,12)])
G[1,5]=G[5,1]=k
Gf=s.diag(h*q(1,24),h*q(11,12),h*q(1,24),0,0,0)
# Blind selected K_g=(I+[g])/sqrt(2), g=(z+u)/sqrt(2).
# 3*token-contraction leaves K_g applied to each source pointer.
I=s.eye(3); z,x,u=I.columnspace(); g=(z+u)/s.sqrt(2)
K=(I+g*g.T)/s.sqrt(2)
# each source component p contributes (K x)_p or (K u)_p times respective old tag
v=s.Matrix.vstack(K*x,K*u)
H=s.Matrix(6,6,lambda i,j:s.simplify(v[i]*v[j]*(1 if i//3==j//3 else 1/s.sqrt(3))))
Hf=s.diag(0,h/2,0,0,0,0)
def simp(A): return A.applyfunc(s.simplify)
def eq(A,B): return simp(A-B)==s.zeros(*A.shape)
def gram(P,Q): return s.Matrix(2,2,lambda i,j:sum(Q[P[i][k],P[j][k]] for k in range(3)))
def paired(P,Q): return s.Matrix(2,2,lambda i,j:Q[P[i][0],P[j][0]])
def cov(P,B):
 C=s.eye(6)[:,list(P[0])+list(P[1])]
 return simp(C*s.kronecker_product(B,I)*C.H)
W=((0,1,2),(3,4,5)); T=((3,1,2),(4,0,5)); R=((1,3,2),(0,4,5)); L=(T[1],T[0]); bad=((1,1,2),(3,4,5))
B=s.eye(2)/2
tests=0
def ck(x):
 global tests
 assert bool(x); tests+=1
def val(B,M): return s.simplify(s.trace(B*M))
ck(G.det()>0)
for P,j,quiet in [(W,h/48,0),(T,0,0),(R,q(391,5184),q(17,432)),(L,0,0)]:
 ck(eq(gram(P,G),s.eye(2)));ck(eq(cov(P,B),cov(W,B)))
 ck(val(B,paired(P,Gf))==j)
 d=val(B,gram(P,H));ck(d==q(7,8))
 ck(val(B,paired(P,Hf))==quiet)
 if P==R: ck(val(B,paired(P,Hf))/d==q(17,378))
ck(eq(gram(bad,G),s.diag(q(15,8),1)));ck(not eq(cov(bad,B),cov(W,B)))
for B0 in [s.diag(q(9,14),q(5,14)),s.Matrix([[q(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,q(5,14)]])]:
 ck(not eq(cov(T,B0),cov(W,B0)))
for Q in [s.diag(1,0),s.diag(0,1),s.ones(2)/2]:
 ck(not eq(cov(T,Q),cov(W,Q)))
print("review controls W/T/pointer-only swap/column-swap and duplicate, source-state rejections")
print("J source 17/5184 silent 0 swap 391/5184; swap unnormalized selected mass 17/432; conditional 17/378")
print("PASS",tests,"exact assertions")
