from fractions import Fraction as F
from itertools import product
# Directly transcribed integer matrices 6K_j in basis z,x,u, no projectors or SymPy.
K=[[[6,0,0],[0,0,0],[0,0,0]],[[0,3,0],[0,3,0],[0,0,0]],[[0,0,2],[0,0,2],[0,0,2]],[[0,-3,-2],[0,0,0],[0,0,0]],[[0,0,0],[0,3,-2],[0,0,4]]]
T=lambda A:list(map(list,zip(*A)))
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def add(A): return [[sum(a[i][j] for a in A) for j in range(3)] for i in range(3)]
def cp(b,R): return add([mul(mul(k,R),T(k)) for k in (K[:4] if b==0 else K[4:])])
def dp(b,E): return add([mul(mul(T(k),E),k) for k in (K[:4] if b==0 else K[4:])])
X=[[0,0,0],[0,1,0],[0,0,0]]; U=[[0,0,0],[0,0,0],[0,0,1]]
I=[[1,0,0],[0,1,0],[0,0,1]]
scale=lambda c,A:[[c*x for x in row] for row in A]
assert add([mul(T(k),k) for k in K])==scale(36,I)
assert mul(T(K[2]),K[2])==scale(12,U)
assert dp(0,U)==scale(4,U) and dp(1,U)==scale(16,U)
for w in [(0,), (1,), (0,1), (1,0), (0,1,0), (1,0,1)]:
 R=X; E=U
 for b in w:R=cp(b,R)
 for b in reversed(w):E=dp(b,E)
 expected=4**w.count(0)*16**w.count(1)
 assert E==scale(expected,U)
 assert not any(R[2]) and not any(r[2] for r in R)
 if w[-1]==0: assert R[0][0]*R[1][1]-R[0][1]*R[1][0]>0
 else: assert R[1][1]>0 and not any(R[0])
 print(''.join(map(str,w)), 'silent support rank',2-w[-1], 'effect',F(expected,36**len(w)))
# asymmetric stopping: word 0 and words 10,11; mixture with fixed depth 2.
a=F(1,9)+F(4,81)+F(16,81)
mix=F(2,7)*a+F(5,7)*F(25,81)
assert a==F(29,81) and mix==F(183,567) and a<F(5,9) and mix<F(5,9)
assert F(3,5)*F(5,9)==F(1,3)>F(25,81)
assert cp(0,U)[2][2]+cp(1,U)[2][2]==20 # changed swap x/u false response
print('asymmetric stopping',a,'randomized mixture',mix, 'one-step exact G',F(3,5)*F(5,9))
# Outcome-adaptive quantum swap after first zero: explicitly outside supplied theorem.
swap=[[1,0,0],[0,0,1],[0,1,0]]
r=mul(mul(swap,cp(0,X)),T(swap))
r2=add([cp(b,r) for b in (0,1)])
assert F(r2[2][2],36**2)==F(5,36)
print("adaptive changed-instrument false response", F(r2[2][2],36**2))
