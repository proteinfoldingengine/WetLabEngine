# Independent review of nonorthogonal calibration moments

[Signed exact-version Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8074609085) reproduced and conditionally supported frozen evidence `4fa7b586daf7431ac46527bca7a18acba3553725`, scope `30a56e7384dbcf99b23b5bcb067cf33eb3d51651`, draft `6162b44a7af5bff63f12b9c6a263595344a702d2` and author replay SHA-256 `34cc5ecd940d27f756d4214401cab9ba0c01bc666da088588450217366043f57`. Signed comment SHA-256 `a63b3ec31718df8dd9e3f6bf836e2dd23236c289e3a650c1511c67e992ee42ca`.

The reviewer reported two matching 228-byte exact replays and verified inertia, coefficient signs, physical-root uniqueness, monotonicity, the antisymmetric probability and premise-removal controls. Its confirming rank-three example has D=0 but k=1/2. Its mixed-state rejecting control has true T=2 with only the first input mixed. The antisymmetric outcome remains a measurable probability but substituting 24 times it into the pure-state formula understates the mismatch. This is a genuine domain limitation. Separate reviewer scripts were not deposited. The coordinator derived both controls independently below.

## Coordinate-level corroboration

A separate exact Cholesky construction builds four unit states for each single-negative-edge Gram matrix and computes the signed sums directly. Both Gram determinants are 165/256 and s=15/8. The within-pair negative sign gives k=1/8 and T=1+√3/2; the cross-pair negative sign gives k=0 and T=√((15+√165)/8). This checks that the same pair fidelities and determinant do not fix the calibration. Initial trial values of the determinant and signed k were corrected against the direct projector calculation. The corrected exact control is below.

```python
"""Independent construction of same-fidelity pure states in C^4."""
from sympy import Matrix, Rational as R, diag, eye, factor, simplify, symbols

z = symbols("z")

def h_from_negative_edge(i, j):
    G = (eye(4)*3 + Matrix.ones(4))/4
    G[i,j] = G[j,i] = R(-1,4)
    X = G.cholesky().T
    assert (X.T*X - G).applyfunc(simplify) == Matrix.zeros(4)
    assert all((X[:,k].T*X[:,k])[0].simplify() == 1 for k in range(4))
    H = (X*diag(1,1,-1,-1)*X.T).applyfunc(simplify)
    return G, H

G_in,H_in=h_from_negative_edge(0,1)
G_cross,H_cross=h_from_negative_edge(0,2)
assert G_in.det() == G_cross.det() == R(165,256)
polys = [factor(H.charpoly(z).as_expr()) for H in (H_in,H_cross)]
assert (H_in**3).trace().simplify()/3 == R(1,8)
assert (H_cross**3).trace().simplify() == 0
assert all((H**2).trace().simplify()/2 == R(15,8) for H in (H_in,H_cross))
assert polys[0] == factor((4*z-5)*(4*z+3)*(16*z*z+8*z-11)/256)
assert polys[1] == factor((256*z**4-480*z*z+165)/256)
print(*polys,sep="\n")

# Independent re-evaluation of two reviewer extensions.
from sympy import sqrt
x1=Matrix([1,0,0]); x2=Matrix([R(1,2),sqrt(3)/2,0])
x3=Matrix([0,1,0]); x4=Matrix([0,0,1])
H3=x1*x1.T+x2*x2.T-x3*x3.T-x4*x4.T
assert H3.rank()==3 and (H3**2).trace()/2==R(3,2) and (H3**3).trace()/3==R(1,2)
assert simplify(H3.charpoly(z).as_expr()-(z+1)*(2*z*z-2*z-1)/2)==0
Hm=diag(R(3,2),R(1,2),-1,-1)
y=4; s=(Hm**2).trace()/2; k=(Hm**3).trace()/3
D=R(1,2) # Half distinct basis products and half with one repeated slot.
assert s==R(9,4) and k==R(1,2) and y*((y-s)**2-4*D)==R(17,4)>k*k
print("Reviewer rank-three k=1/2 and mixed-state underestimation controls confirmed")
```

```text
(4*z - 5)*(4*z + 3)*(16*z**2 + 8*z - 11)/256
(256*z**4 - 480*z**2 + 165)/256
Reviewer rank-three k=1/2 and mixed-state underestimation controls confirmed
```
