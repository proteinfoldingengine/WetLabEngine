"""Exact coordinator corroboration of the signed [270] review; no stochastic test.
Uses the frozen author 27D reconstruction. Independently constructs the reduced
rank-two/no-Gram and sharp projection-cap witnesses; reviewer code unavailable.
"""
from anchor_direction_rank import *
T=S.Matrix([[Q(3,2),eta],[eta,Q(3,2)]])
Hanchor=S.Matrix([[22,21*eta],[21*eta,22]])
cstar=(5160-564*S.sqrt(3))/529
assert S.simplify((Hanchor-cstar*T.T*T).det())==0
assert Hanchor[0,0]-cstar*(T.T*T)[0,0]>0
assert cstar>Q(15,2)
res=Hanchor-Q(15,2)*T.T*T
assert res.eigenvals()=={Q(21,8)-S.sqrt(3)/2:1,Q(21,8)+S.sqrt(3)/2:1}
# Strictness follows on any nonzero logical vector: either a weighted anchor
# component is nonzero (positive definite residual), or all anchors vanish,
# when the global Gram 24D forces positive contribution from other row pairs.
assert D.det()>0
for R in (rows(I6),rows(M0),rows(M)):
    RR=mat(R)
    _,A,B,X,Y=forms(RR)
    F=X+Y
    strict=simp(24*D-Q(15,2)*F)
    assert strict[0,0]>0 and strict.det()>0
    assert S.simplify((S.sqrt(X.det())+S.sqrt(Y.det()))**2-floor)>0
# Reduced stock means/null harmonics; not a match to the full signed Kxu.
Rng=[S.Matrix.hstack(z,zero),S.Matrix.hstack(x,zero),S.Matrix.hstack(z,zero),
     S.Matrix.hstack(zero,z),S.Matrix.hstack(zero,z),S.Matrix.hstack(zero,ii*x)]
Mng=mat(Rng)
means(Mng)
assert pull(Mng,Kzx)==S.zeros(2) and pull(Mng,Kzu)==S.zeros(2)
assert S.Matrix.hstack(*Rng).rank()==2
_,A,B,X,Y=forms(Mng)
assert A.rank()==B.rank()==1
assert pull(Mng,G)==S.Matrix([[1,7*ii*S.sqrt(3)/24],[-7*ii*S.sqrt(3)/24,1]])
# Direct reduced-premise saturation of each cap. Weighted rows with one
# shared pointer component and one perpendicular component; inner product zero.
for aa,bb,expected in [(a,b,Q(20,263)),(b,a,Q(4,19))]:
    m=aa*expected
    r1=S.sqrt(m)*z+S.sqrt(aa-m)*x
    r5=-k*S.sqrt(m)*z+S.sqrt(bb-k**2*m)*x
    assert tr(r1.H*r1)==aa and tr(r5.H*r5)==bb
    assert tr(r1.H*r5)==0
    assert simp(proj(z)*r5)==simp(-k*proj(z)*r1)
    assert S.simplify(tr(r1.H*proj(z)*r1)/aa)==expected
# Exact oriented failure of the inherited silent M0.
assert pull(M0,Kxu)==S.Matrix([[0,S.sqrt(3)],[0,0]])
assert tau(Kxu)==S.Matrix([[0,0],[S.sqrt(3),0]])
print("Strict determinant bound corroborated; residual eigenvalues 21/8 +/- sqrt(3)/2; optimal anchor constant (5160-564sqrt(3))/529.")
print("Independent reduced rank-two/no-Gram witness has Gram [[1,7i sqrt(3)/24],[-7i sqrt(3)/24,1]], both null phases zero and all extracted means.")
print("Both projection caps attained under the reduced premises, without requiring Gram. Reviewer's additional Gram-attaining example not supplied.")
print("M0 signed Kxu transposes the nonzero off-diagonal; still not full baseline silence.")
