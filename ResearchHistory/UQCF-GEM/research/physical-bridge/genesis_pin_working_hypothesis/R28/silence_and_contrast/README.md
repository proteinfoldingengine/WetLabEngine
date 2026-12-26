# What must remain distinguishable when the original diagnostic is silent?

**F16/Q02-R28-SILENCE-AND-CONTRAST · Working §5.6.80.5.3 · 24 December 2026.** [Scope](SCOPE.md) · [quantitative proof](BOUND.md) · [scalar endpoint](STOCK.md) · [exact checks](verify.py) · [output](REPLAY.txt).

In this model, a zero reading for either faithful prior forces both the anchor and its comparison to distinguish the priors as matrices. Their changes have a strictly negative inner product. The result allows the rows to vary and assumes neither rank loss, an extra overlap value, a full harmonic null nor a preferred pointer direction.

The statement concerns the supplied finite model. A matrix difference can exist without the system making a record of it. Neither access to these matrices nor an interaction is derived.

**[Follow-up on discarding the source label](POOLING.md).** Each record changes its spectrum at silence. In the two silent examples, averaging the normalized records equally erases both changes. Adding the matrices before normalization retains at least 155/371 of one record’s trace distance throughout the calibrated domain. The different weights have different physical implications.

## The two comparisons

Use the complex 3 by 2 weighted rows A,R,U,C,V,S of [§5.6.80.5.1](../intrinsic_relative_rank/README.md), a=9/14, b=5/14, p=a/2, D=diag(a,b), η=1/√3, X the logical swap. Keep the 30 original probabilities, seven scalar stock comparisons, exact signed K and global Gram, allowing any stack rank. Write H=3R/2+ηS and N=H†A. In the X eigenbasis the two measured means Tr N=Tr(XN)=0 imply

    N = [[0,n],[m,0]].

With the supplied whitened priors Bᵢ=I+tᵢX, t₀=−2/√15, t₁=−2/√5, form

    Aᵢ=A Bᵢ A†,    Hᵢ=H Bᵢ H†,    Cᵢⱼ=Tr(Aᵢ Hⱼ).

The subscripted matrices in this section are derived positive matrices. Their traces are a and 2g respectively for both i, where g=9p/4+b/6. Here C without subscripts denotes the second anchor. All four overlaps use the same pointer space. Common unitary changes of pointer basis preserve them. Separate arbitrary rotations of A and H need not.

Cyclicity gives Cᵢⱼ=Tr(Bⱼ N Bᵢ N†) and therefore

    Cᵢⱼ=(1−tᵢ)(1+tⱼ)|n|²+(1+tᵢ)(1−tⱼ)|m|²,
    C₀₁+C₁₀−C₀₀−C₁₁ = −Tr[(A₁−A₀)(H₁−H₀)]
                         = (t₁−t₀)² ‖N‖²_F.                         (1)

This identity uses just the two vanishing means and the common matrix structure. The right side is positive for N≠0. Thus both changes are nonzero, and crossed priors have greater total overlap than matched priors. This describes their relative orientation, without assigning either prior a larger designated response. Dividing each family by its own constant trace preserves the sign.

When N≠0, an explicit static witness follows. Let Δ=H₁−H₀≠0 and E=(I+Δ/‖Δ‖op)/2. Then 0≤E≤I. Its trace pairing with the H change is positive and with the A change is negative by (1). This effect is constructed from H and the priors. Its availability as a physical measurement is a further question. The original 30 observed numbers do not determine (1).

## No rank assumption is needed

For any pointer plane with projector P let s² be the sum of squared Frobenius norms of the components of A,R,U outside P. The least s² over planes equals the smallest eigenvalue of AA†+RR†+UU†. Write σ=min(|n|,|m|). The [certificate transfer](BOUND.md) gives, even when the Gram has operator error γ,

    γ + 260(s + σ/√p) + 200s² > 37/400.                            (2)

At exact Gram this implies s+σ/√p > 1/3000. This conservative inequality holds for every plane including the minimizing one. In particular:

* If σ=0, every plane has s>1/3000. This includes the rank-one anchor and N=0.
* If s=0, both squared singular values exceed p/3000², and (1) exceeds (t₁−t₀)² a/3000². For that same plane the original positive diagnostic J vanishes for one faithful prior exactly when s=0, hence for both. The hidden distinction is therefore compulsory at that boundary.
* More generally (1) is at least 2(t₁−t₀)²σ². For s≤1/3000 it strictly exceeds (t₁−t₀)² a(1/3000−s)².

The qualitative exclusion of simultaneous zeros already follows from the earlier rank theorem. The quantitative statement (2) connects configurations of both ranks, including nearby cases with no exact null. The term in (1) is a matrix overlap, not a detection probability. Identity gives positive equal readings with zero gap. No claim is made that unequal readings are inevitable.

## How balanced must the surviving comparison be?

For N≠0 define the imbalance

    I_N = ||n|²−|m|²| / (|n|²+|m|²)
        = (1−t₀t₁)/|t₁−t₀| · |C₀₁−C₁₀|/(C₀₁+C₁₀).

The second equality follows by expanding the two terms above. Values zero and one mean equal strength and one surviving direction respectively. The smaller squared singular value fraction is exactly (1−I_N)/2. At silence there is a stronger restriction.

Write v± for the X eigenvectors and assume only that A,R lie in a common plane P, that the four scalar stock pairs for A,R,S and R†S+S†R take their inherited values, and that the two means of N vanish. Set Δ_A=det(A†A). For either sign, PHv± is perpendicular to Av± inside the plane, and

    9p/4 ≤ ‖PHv±‖² = 9p/4 + η² ‖PSv±‖² ≤ g.

Resolving Av∓ in the resulting orthogonal basis gives |v±†N v∓|²=‖PHv±‖² Δ_A/p, as in the [silent rank identity](../sharp_silent_discrepancy/RANK.md). If N≠0, the smaller squared singular value is at least 243/263 times the larger. Therefore

    I_N ≤ (1−243/263)/(1+243/263) = 10/253 ≈ 0.03953.              (3)

Equation (2) rules out the undefined N=0 case at calibrated silence. Above (3), A and R alone span all three pointer dimensions. This implication needs no K, Gram, loss or U condition. The final test in [verify.py](verify.py) attains (3) with the reduced plane assumptions. Sharpness with the entire calibration remains open. A small imbalance by itself does not prove silence.

## Checks and interpretation

Run `python3 -B verify.py` with SymPy and assertions enabled. The script runs the inherited five rational certificates and direct 27-dimensional controls. Earlier messages from the imported modules are included. It then tests seven calibrated configurations and two cases relaxing one calibration each. The two silent examples give ‖N‖²=3645/25774 and zero imbalance. The matched pair of [§5.6.80.5.1](../intrinsic_relative_rank/PAIR.md) has exactly the same two positive readings but different imbalances, one maximal and the other strictly between 10/253 and one. Dropping either K or the Gram allows both s and N to vanish while all 30 comparisons remain exact.

A [separate scalar identity](STOCK.md) gives the sharp 2/9 endpoint characterizing the four additional stocks of #568. It is independent of (1)–(3). No step here requires a rule minimizing that scalar. Enlarging the completion set by freeing the anchor Gram preserves the earlier counterexample to forcing by one fixed Hermitian mean.

The follow-up distinguishes individual spectral change, which survives independent coordinate rotations, from the signed cross term, which uses a common frame. The remaining question is what fixes an operational weighting of the records. The static difference alone gives no physical initiation, time, dynamics or selected response.
