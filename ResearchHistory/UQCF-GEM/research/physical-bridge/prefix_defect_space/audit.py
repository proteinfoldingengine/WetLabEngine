"""Exact diagnostic of the loss space forced by the archived selected projectors.
No native record writer, environment, or outcome selection is asserted.
"""
import sympy as s
from itertools import product
from collections import Counter
I=s.eye(3); e=[I[:,i] for i in range(3)]; J=I[:,1:]
n=[e[0],(e[0]+e[1])/s.sqrt(2),(e[0]+e[1]+e[2])/s.sqrt(3)]
P=[I-v*v.T for v in n]

def packet(word):
    B=J; rows=[]; ranks=[]; traces=[]
    for j in word:
        f=n[j].T*B; rows.append(f); B=P[j]*B
        L=s.Matrix.vstack(*rows); D=s.eye(2)-B.T*B
        assert D==L.T*L
        # Norm-preserving directions are the common fixed directions.
        G=s.Matrix.vstack(*(n[k].T*J for k in word[:len(rows)]))
        assert G.rank()==D.rank()
        ranks.append(D.rank()); traces.append(s.trace(D))
    return B,L,ranks,traces

w=(0,1,2,0); B,L,ranks,traces=packet(w); D=L.T*L
assert B==s.Matrix([[0,0],[s.Rational(1,2),-s.Rational(1,3)],[0,s.Rational(2,3)]])
assert L==s.Matrix([[0,0],[1/s.sqrt(2),0],[0,1/s.sqrt(3)],[-s.Rational(1,2),-s.Rational(1,3)]])
assert ranks==[0,1,2,2] and traces==[0,s.Rational(1,2),s.Rational(5,6),s.Rational(43,36)]
print('selected word:',w,'prefix ranks:',ranks,'prefix traces:',traces)
print('L:',L,'D:',D)
# Relative effects on the compressed loss space range(L); rational coordinate projector.
L=L[1:,:]; G=s.simplify(L*D.inv()*L.T); assert G*G==G and G.rank()==2
assert G==s.Matrix([[8,-s.sqrt(6),-3*s.sqrt(2)],[-s.sqrt(6),9,-2*s.sqrt(3)],[-3*s.sqrt(2),-2*s.sqrt(3),5]])/11
print('loss-space projector:',G)
for i in range(3):
    C=G[:,i]*G[i,:]; assert C.rank()==1 and C*C==G[i,i]*C
    assert G[i,i]<1 and G[i,i]>0
assert sum((G[:,i]*G[i,:] for i in range(3)),s.zeros(3))==G
assert any(G[i,j]!=0 for i in range(3) for j in range(i))
print('compressed effects nonzero eigenvalues:',list(G.diagonal()))
# Compare same scalar deficit with different first-loss probability tuples.
v1=s.Matrix([1,0]); v2=s.Matrix([11,12])/s.sqrt(265)
for v in [v1,v2]:
    p=[s.simplify((L[i,:]*v)[0]**2) for i in range(3)]
    assert sum(p)==s.Rational(3,4)
    print('same deficit pure input',v.T,'first-loss weights',p,'conditional loss weights',[s.simplify(x/sum(p)) for x in p])
assert L.rank()==2
# Actual selected differences sum in the original carrier, not in independent slots.
# The sum telescopes but does not preserve their sum-of-squares defect.
T=J-B
assert T.T*T!=D
assert T.T*T==s.Matrix([[s.Rational(1,4),s.Rational(1,6)],[s.Rational(1,6),s.Rational(2,9)]])
print('same-carrier summed increments Gram:',T.T*T,'missing:',D-T.T*T)
# Same-carrier rank-2 loss map (diagnostic): no one effect can perfectly read
# both full rank-2 images as opposite binary outcomes.
# Explicit example R with R^T R=D in the span of e0,e1.
R=s.Matrix.vstack(D.cholesky().T,s.zeros(1,2))
assert R.T*R==D
assert R.rank()==B.rank()==2
assert s.Matrix.hstack(B,R).rank()==3
# e1 (carrier coordinate 1) lies in both ranges, attained from two distinct inputs.
a=B.gauss_jordan_solve(e[1])[0]; b=R.gauss_jordan_solve(e[1])[0]
assert B*a==R*b==e[1]
print('same-carrier exact ambiguous ray e1, active preimage:',a.T,'loss preimage:',b.T)
# Show rank onset independent of closing event and check every prefix of all length 2..7 closure words.
counts=Counter(); total=0; prefixes=0
for k in range(2,8):
    for mid in product(range(3),repeat=k-2):
        word=(0,*mid,0); b,l,rs,ts=packet(word); total+=1; prefixes+=k
        assert rs[-1]==len(set(mid)-{0})
        assert rs==sorted(rs) and ts==sorted(ts)
        counts[rs[-1]]+=1
print('words:',total,'prefix checks:',prefixes,'final ranks:',dict(sorted(counts.items())))
print('PASS')
