# Which distinctions survive when the source label is discarded?

**Follow-up to the [silent boundary](README.md) · 24 December 2026.** Exploratory extension after the first proof was frozen. [Recalculation](spectra.py) · [output](SPECTRA.txt). The review of #568 does not cover this extension.

Two records can each distinguish two inputs and lose the distinction completely when averaged equally. In this model, adding the two matrices at their specified scales protects at least **155/371 of the harmonic trace distance**. Given both resulting matrices in common coordinates, their two constituent families can be reconstructed exactly. These statements concern complete matrices. A single reading or copy does not supply them.

## 1. What survives without aligning the records?

Use the two positive matrices for each M=A,H from the [main note](README.md). Write d=p=9/28 for A and d=g=263/336 for H. In the X basis both column norms squared are d. For Bᵢ=I+tᵢX put

    ρ_Mi = M Bᵢ M†/(2d),     T_M = det(M†M)/d²,     0≤T_M≤1.

The normalized matrix has trace one and at most two nonzero eigenvalues. Including a zero for rank one, their product equals det(Bᵢ)det(M†M)/(4d²) by the two-column Gram formula. Its linear entropy and change in purity are therefore

    1−Tr(ρ_Mi²) = (1−tᵢ²) T_M / 2,
    Tr(ρ_M1²)−Tr(ρ_M0²) = (4/15) T_M.

Every nonzero squared entry of N=H†A in this basis is at most pg T_A and at most pg T_H. For example, in ⟨Hv+,Av−⟩ subtract from Av− its projection onto Av+, orthogonal to Hv+. The residual has squared norm p T_A. Removing the projection of Hv+ onto Hv− gives the other estimate. The two diagonal entries of N vanish by the measured means.

At calibrated silence, (2) in the main note gives σ²>p/3000². Both purity gains thus exceed 4/(15g·3000²)=7/184921875. Each separate distinction survives even independent unitary coordinate changes for every matrix. Computing a signed overlap between the two differences still requires common coordinates.

The ratio of the two linear entropies is 3/11 whenever T_M>0. This ratio comes entirely from the priors. It is the impossibility of T_M=0 at calibrated silence that the constraints add. Replacing the two t values by a nonzero opposite pair in (−1,1) gives distinct matrices with identical spectra for full-rank M. That control changes the inputs and makes no claim of preserving the original 30 probabilities.

## 2. Exact reconstruction with unequal weights

Let a±=Av±/√p and h±=Hv±/√g, with v± the X eigenvectors. Write P± and Q± for their respective rank-one projectors. Each a± is perpendicular to the corresponding h± because of the two vanishing means. The two normalized records have weights (1±tᵢ)/2 on their respective projectors.

Forget the source label and consider a fixed known weight 0<w<1,

    Zᵢ = w ρ_Ai + (1−w) ρ_Hi,
    Zᵢ = [(1+tᵢ) Z+ + (1−tᵢ) Z−]/2,   Z± = w P± + (1−w) Q±.

The two distinct t values determine Z± by linear interpolation and extrapolation from Z₀,Z₁. These are identities for matrices, without a proposed physical procedure. If w≠1/2 the two nonzero eigenvalues of each Z± are distinct. For either endpoint Z, its two projectors are

    P=Z[Z−(1−w)I]/[w(2w−1)],    Q=Z[Z−wI]/[(1−w)(1−2w)].

Thus all four original normalized records are determined. No global Gram or signed target is needed for this algebra. It requires the shared space, the two means, equal within-family column norms and known distinct input weights. It recovers neither arbitrary column phases nor the original six rows. It need not be well conditioned near equal mixing.

## 3. A sharp trace-distance bound

Let Δ_A and Δ_H denote the normalized changes from prior 0 to 1 and c=(t₁−t₀)/2. Then Δ_A=c(P+−P−) and Δ_H=c(Q+−Q−). Put D_M=‖Δ_M‖₁/2, where ‖·‖₁ is the trace norm. This is the conventional trace distance for quantum states. For operational background see [Watrous, The Theory of Quantum Information, §3.1](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=132). No optimal measurement assumption enters the bound.

Orthogonality kills the two same-sign terms. Each of the two crossed squared overlaps is at most both T_A and T_H by the residual argument in §1. Also ‖Δ_M‖²_F=2c²T_M. Hence

    0 ≤ −Tr(Δ_A Δ_H) ≤ min(‖Δ_A‖²_F, ‖Δ_H‖²_F).

For w≤1/2, pairing Z₁−Z₀ with Δ_H gives at least (1−2w)‖Δ_H‖²_F. Cauchy–Schwarz gives ‖Z₁−Z₀‖_F ≥ (1−2w)‖Δ_H‖_F. Exchange A,H for w≥1/2. The trace norm of a traceless Hermitian matrix is at least √2 times its Frobenius norm. Indeed the positive and negative eigenvalues each have absolute sum half the trace norm, and the sum of squares in either group cannot exceed the squared sum. Equality holds for either single-family change because its rank is at most two. Therefore

    ‖Z₁−Z₀‖₁/2 ≥ |1−2w| D_heavier.

In the calibrated domain H has rank two by the [prior certificate](../intrinsic_relative_rank/README.md). For 0<w<1 equality holds precisely when A and H span the same two-dimensional plane. For unequal weights with nonzero heavier change, equality requires equality in the pairing and Cauchy inequalities. This forces Δ_A=−Δ_H. A zero heavier change cannot attain equality since the other is then nonzero. At w=1/2 equality means exactly cancellation. The nonzero changes have ranges equal to the respective column planes, so cancellation requires coincident planes. Conversely on a common plane L each P±+Q± is its projector. Consequently ρ_Ai+ρ_Hi is exactly the projector onto L for both i, proving the converse and giving complete erasure at equal mixing.

## 4. What the model supplies

Adding A Bᵢ A† and H Bᵢ H† before normalizing gives w=p/(p+g)=108/371. Therefore the trace distance of that sum after normalization is at least (155/371)D_H>0 throughout the calibrated model. This result needs neither silence nor rank loss. Both original silent examples attain the bound. In each, both individual purity gains are 5184/69169. Mixing the separately normalized matrices equally instead gives the same plane projector divided by two for either input.

The unequal weight comes from the chosen scales of A and H. Rescaling H can change it. The model has not established that a physical system pools these matrices, retains these relative scales or has access to the two complete outputs. The next physical question is whether the existing relationships themselves fix the relative weighting operationally. A different decomposition or normalization could erase a distinction despite exact global preservation.

**Checks.** Run `python3 -B spectra.py` with the same sibling files as the main replay. The script verifies both purities, the equal-purity control, five mixing weights and exact reconstruction at 108/371 for five configurations. The initial test mistakenly applied the interior cancellation criterion to w=1 at the identity. That endpoint removes H and retains the rank-one anchor alone. The corrected test includes this control explicitly. The theorem concerns strictly interior weights.
