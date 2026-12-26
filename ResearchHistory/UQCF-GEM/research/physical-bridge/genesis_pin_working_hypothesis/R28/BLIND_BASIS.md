# At most one blind ray per orthonormal basis

Refinement to §5.6.37 [235] · [Base proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/cdaca634ee19986f19c67355d8be3f180a146768/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/INTERNAL_SILENCE.md) · [Exact computation](blind_basis.py)

Take just the three impossible-label states and either Y endpoint. A ray is blind if its population is identical across these four states. Their differences span the three output contrasts by the rank checks, so blindness is equivalent to constancy across the full logical family. In every complex orthonormal basis at least two rays distinguish some inputs. This is sharp by the real rays in the base proof. The same pair of inputs differs on at least two rays by normalization.

## Proof

Let X and Z denote the images of the logical Pauli X and Z multiplied respectively by 5√11 and 55, and B the unscaled image of Pauli Y. A blind basis would make all three diagonals zero. B is imaginary skew-symmetric of rank two with real kernel axis k=(1,1,2). Let P project onto k and Q=I−P.

For any blind column h the real and imaginary parts of Qh are parallel, since their oriented area in the transverse plane is proportional to h*Bh. Rephase each column so Qh is real, allowing zero. Orthogonality then makes every pairwise product of axial coefficients (one conjugated) real. All nonzero axial coefficients thus have one phase modulo sign. The entire basis has form (Q+exp(iθ)P)O with O real orthogonal, including the case of a purely axial column.

Set A=X+tZ for real t and c=cos θ. In the real basis O the matrix

    H = PAP + QAQ + c(PAQ + QAP)

must have zero diagonal for every t, since the imaginary skew part contributes zero on real vectors. A real symmetric hollow 3×3 matrix has determinant twice the product of its three upper off-diagonal entries. Thus det H must factor into real linear factors in t. Its cubic coefficient is (246347−39797c²)/18 > 0. But its discriminant times 6561/244140625 is

    4139840c⁸ + 145665712c⁶ − 805387551c⁴ − 689319440c² − 5170329025

which is at most −5020523473 for |c|≤1. This contradicts real factorization. Two orthogonal blind rays would give a third by normalization, so even two are impossible.

## Minimality and scope

Any three density matrices admit a complex orthonormal basis with identical diagonals across them. Combine the two traceless differences as D+iE. Its numerical range is convex by Toeplitz–Hausdorff and contains zero as the mean of any diagonal. Select a unit vector attaining zero, compress to its complement and repeat while the trace remains zero. This proves four states are minimal for this obstruction. See [Damm and Faßbender](https://doi.org/10.1137/19M1294265) for simultaneous hollowization. No priority claim.

The result ranges over complete orthonormal bases within the archived pointer. The two-outcome split formed by any blind ray and its complement is still blind. No readout, physical event or identification with an external carrier follows. The computation checks the matrix identities, with the reduction and minimality proved above.
