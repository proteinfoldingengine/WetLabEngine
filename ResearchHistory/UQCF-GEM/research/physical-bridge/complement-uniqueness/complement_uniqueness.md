# Which complementary structures fit the same four states?

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical result with exact controls · Independent review pending

## Scope

Use the [four full-rank states in #423](../internal-complement/internal_complement.md), with 0 < q < p < 1. Write σ(u) for the Pauli matrix in real unit direction u. The directions are x,y,z and −(2,3,6)/7. In the display coordinates the states are (I + σ(u) ⊗ diag(p,−q))/4. All decompositions of the four-dimensional support into two nontrivial quantum factors are two by two. We compare ordered factors B,E up to local changes of coordinates. Require only that E have identical marginal states across the four inputs. This is an extra condition chosen to test hidden distinctions. No dynamics is assumed. For the general observable-algebra viewpoint see [Zanardi, Lidar and Lloyd](https://doi.org/10.1103/PhysRevLett.92.060402).

## Classification

Represent any candidate split by a unitary from the display space onto B ⊗ E. Its two block columns are isometries V₀,V₁ with orthogonal ranges and projectors P₀+P₁=I. Define Lⱼ(X)=Tr_B Vⱼ X Vⱼ†. The input differences span all traceless qubit directions in the two blocks with relative coefficients p and −q. Hence the constant E condition gives pL₀(X)=qL₁(X) on traceless X.

For any isometry V of this size, with P=VV†, the sum of squared Hilbert–Schmidt norms over the three Pauli matrices is

Σₐ ‖L(σₐ)‖₂² = 2‖Tr_E P‖₂² − ‖Tr_B P‖₂².

To verify, include the identity and divide the four matrices by √2 to form an orthonormal operator basis. The resulting sum is basis independent. In the matrix unit basis, arrange the two columns of V as coefficient matrices Mᵢ with rows on B and columns on E. The four terms sum to Σᵢⱼ Tr(MᵢMᵢ†MⱼMⱼ†) = Tr[(Tr_E P)²]. Remove the identity term and rescale.

Replacing P by I−P replaces each partial trace H by 2I−H. Both have the same squared norm since H has trace two in dimension two. Thus the Pauli sums agree for the two columns. Because p≠q the proportionality above forces both sums to vanish.

It follows that each column sends all qubit states to a fixed marginal on E. In the coefficient notation M₀†M₁=0 and M₀†M₀=M₁†M₁ for the two column vectors of that isometry. The two nonzero ranges in B are orthogonal, hence each has rank one. The common E state is pure. Therefore Vⱼ acts by a qubit unitary on B with one fixed E ray. The two rays are orthogonal because the two ranges are orthogonal.

After local coordinate changes, all that remains is one relative qubit unitary up to phase, or equivalently a proper rotation R of Pauli directions. Conversely every such rotation works. The average of the two block states on B gives Bloch vectors (p u−q R u)/2. The E marginal is I/2.

## What is unique?

For a pair with unit difference direction d, its local to global trace-distance ratio r obeys

r² = [(p−q)² + 2pq(1−d·Rd)]/(p+q)².

Every ratio is at least (p−q)/(p+q). The sign-product split of #423 has R=I and attains all six minima. No other rotation fixes three independent directions. Even requiring only equal ratios on all six pairs uniquely identifies this split. Indeed the quadratic form of (pI−qR)ᵀ(pI−qR) minus a scalar identity would vanish on the six edges of an affinely independent tetrahedron. Three edges from one vertex form a basis. Their differences give the remaining three, forcing every cross term to vanish. A proper rotation fixes an axis, so the common ratio must be the minimum. The argument imposes a comparison condition and does not explain why it must hold.

For the exclusion score of Section 4.7, define weights w=(2,3,6,7) with Σ wᵢuᵢ=0. The effects wᵢ(I−σ(uᵢ))/18 sum to I. Evaluating them on B gives

C_B ≥ (p−q)/2 + (q/36) Σᵢ wᵢ(1−uᵢ·Ruᵢ).

The right side is strictly above the aligned value for every nonidentity R. The aligned value is exact by the matching common lower bound in #423. Thus the same split uniquely minimizes collective exclusion as well.

## Two rules derived from the same states

The aligned split is recovered by sign products. In those recovered coordinates the mean B Bloch vector is nonzero. The two sectors are distinguished intrinsically by the unequal magnitudes p,q of the block contrasts. A half-turn on the weaker sector about the mean B direction defines another split without an external axis or a labeling choice. This change is a mathematical comparison. It needs no physical pulse. At p=3/4 and q=7/10 the aligned score is 1/40 and the half-turn score is at least 21/40, with the same constant E marginal. The global score is 29/40 in both. A continuum of angles is available. Neither permutation invariance nor coordinate covariance suffices to select one.

At p=q the proportionality no longer forces vanishing. For example exchanging the ordered factors gives nonzero Lⱼ on traceless directions while the complementary marginal stays constant. This is an exception to the classification argument. No complete classification at equality is claimed.

Run python complement_uniqueness.py with SymPy and assertions enabled. Compare stdout with complement_uniqueness_replay.txt. The examples check the norm identity and several splits. The argument above establishes the universal quantifier within the stated family. No physical access, activation or priority is claimed.
