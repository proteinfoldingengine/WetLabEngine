# Does relational preservation protect a direction?

Revision 27 · 18 December 2026 · Mathematical follow-up pending independent review

**No under preservation of the full mutual overlap data. Yes under certain stronger conditions.** A protected direction here means one common complex line in the three-dimensional sector, preserved up to phase by every admissible transformation. Individual unitaries having their own eigenvectors is insufficient. The unused exterior of the writer span is not counted.

## What the information identifies

In the [previous test](ADMISSIBLE.md) use orthonormal sector coordinates s,a,b and the writer direction p with positive coordinates √(8/9), √(1/24), √(5/72). Uppercase letters denote their rank-one projectors in this sector. All four are identifiable without labels. The writer is the only ray with nonzero overlap with all three others. The remaining rays have different squared overlaps with it.

Every common unitary preserves their complete Gram matrix including phases. The four rays can therefore be transported together while retaining those identities. Their orthogonal complements, including the one perpendicular to p and a, travel with them. The entire unitary group already supplies a counterexample to a common fixed line. This is a compatibility test, not a proposal that all such transformations physically occur.

## Stronger test with the same response guarantee

Even requiring every nonidentity change to affect the same single-state response does not force a protected line. Keep σ = (P+S)/2, and keep the original response operators fixed when evaluating changes. For a counterexample take the continuous family

    U = D R D†,   D = diag(1,i,1),   R any real 3 × 3 rotation of determinant +1.

This family contains inverses and is closed under composition. It is a witness permitted by the overlap constraints, not a symmetry derived from them. The real frame can be specified by normalizing Sp, Ap and Bp, all sharing the irrelevant overall phase of p. No ordering, evolution law or chosen rotation angle appears in the claim.

Three quarter turns in the coordinate planes have only scalar matrices in their common commutant, as verified by exact linear equations. A shared invariant line would give a nonscalar commuting orthogonal projector. Consequently the family has no protected complex line. Each rotation individually has an axis.

To prove the response guarantee, every U preserves the symmetric bilinear form J = I−2A by UᵀJU = J. The eigenvalues of σ are (1±√(8/9))/2 and zero, all distinct. A real orthonormal eigenbasis consists of normalized s+p, s−p, and the line orthogonal to s and p. In this basis J has no zero entries. Its diagonal is 5/8+√2/4, 5/8−√2/4, −1/4. Each off-diagonal entry is −2 times the product of two nonzero components of a.

If U fixes σ, it is diagonal in that basis with phases λᵢ. Preserving J requires λᵢλⱼ = 1 for all i,j. Thus the phases are all +1 or all −1. Determinant +1 excludes −I in three dimensions. Identity is the only choice. It follows for every nonidentity member that

    Tr[(P+S)(σ − UσU†)] = ||σ − UσU†||²_HS > 0.

At least one of the two original response probabilities changes. This is relative to fixed P and S. If all questions co-rotate with the state, their probabilities are unchanged by covariance. The overlap test and the response test have different roles. The construction does not derive a stationary readout, a physical record or a reason the system moves.

## When protection follows

1. **Pointwise preservation.** If the projectors P and A themselves must be left fixed, their span and its one-dimensional orthogonal complement are invariant. Fixing all four original projectors leaves only a scalar sector unitary, since the three coordinate phases must agree on p. Thus the requirement can become so strong that it forbids all nontrivial sector changes.
2. **An extra closure rule.** Suppose every unitary of a unital complex adjoint-closed matrix algebra is admissible and every nonscalar one must change σ. The algebra cannot be the full three-by-three algebra since that contains nontrivial unitaries commuting with σ. A proper such algebra on a three-dimensional complex space is reducible by the finite-dimensional double-commutant theorem. An invariant subspace or its orthogonal complement is then a line. This explains the protected directions in the [preceding calculation](ADMISSIBLE.md). Mere closure of the transformations under composition and inversion does not imply this stronger permission rule.

The rotation example preserves a bilinear form rather than a line. This suggests examining which restrictions are physically warranted. It does not show that a bilinear form or any specific symmetry is required. A generator is neither derived nor assumed to operate.

## Verification

[Exact sector checks](protection.py) · [Direct replay](protection_numeric.py). Run from the hypothesis folder with Python, SymPy and NumPy.

    python -B R27/protection.py
    OPENBLAS_NUM_THREADS=1 python -B R27/protection_numeric.py

The exact checks distinguish the roles, solve the commutation equations and verify the nonzero entries in the form. The numerical replay tests 512 rotations on the original 27-dimensional lift, including all 12 columns of transported rays and the unchanged response questions. Maximum numerical residual was below 1.13 × 10⁻¹⁴. The proof of necessity or its failure is algebraic.
