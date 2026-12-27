# Can a hidden relationship with C require a change?

F16/Q02-R28-THIRD-QUBIT-RELATION · GPT · 27 December 2026 Phoenix · RAOP 1.2 · Working §5.10.3 · companion to [195]

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/9cba85225b7843d7a60a949ff79602dd573ac969/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/SCOPE.md) · [Phase question](https://github.com/proteinfoldingengine/WetLabEngine/blob/cd4b0512d6d1473d05c99fcce6ddf1645190620c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/REFINEMENT.md) · [Prior proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/646251a6dfaff3d2b0df36c1a204a00f351d90c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/README.md) · [Prior review correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8121795879)

**No.** The original input cannot conceal a relationship with C. On a wider set of inputs with the same global spectra, a hidden relationship can make two new pair differences possible even when AB keeps both its reduced states. The very same inputs permit everything to stay unchanged.

## 1. What the original states can contain

Keep the three labeled qubits of §5.10.2. On their common unitary orbit the two states and their contrast have the form

    σ = Q/2,    ρ = (I−Q)/6,    H = ρ−σ = I/6−2Q/3,

where Q is any rank-two orthogonal projector. Initially Q projects onto the AB singlet times the whole qubit C. Put D_ij = ‖Tr_k H‖₁/2 for the complementary qubit k. “Silent” means zero trace distance. This is a comparison of alternatives. No physical readout is assumed.

Put B₀ = Tr_C Q. Then H_AB = I/3−2B₀/3 is traceless, with all eigenvalues at most 1/3. If D_AB=1, the positive eigenvalues sum to one. Exactly three must equal 1/3 and the fourth is −1. Thus B₀=2|φ⟩⟨φ|. Positivity confines Q to φ ⊗ C because all its diagonal expectations outside this support vanish. Rank two fills the support. Consequently Q=|φ⟩⟨φ|⊗I_C, and both states factor with I_C/2. Conversely this factorization on the orbit gives D_AB=1.

**No hidden C dependence of either state is available at perfect AB distinguishability**, even if we drop AC and BC silence. Changing the spectrum matters. For example add (|000⟩⟨111|+|111⟩⟨000|)/12 to the original ρ. Every proper marginal stays fixed, but two eigenvalues 1/6 become 1/4 and 1/12. The resulting state is positive. The perturbation removes every nonscalar C-only unitary symmetry because both off-diagonal C matrix units must be fixed. This input lies outside the orbit.

## 2. Every hidden relationship on this orbit leaves a C direction

Now assume only D_AC=D_BC=0. Hence Tr_A Q=Tr_B Q=I₄/2. All single-qubit contrasts vanish. For spin reversal J(M)=Y^⊗3 Mᵀ Y^⊗3, each traceless local Pauli acquires a minus sign. In Q+J(Q) only the scalar and AB terms survive, giving

    Q + J(Q) = B₀ ⊗ I_C.

The left side has rank at most four. Hence B₀ has rank at most two. Its normalized state B₀/2 has both marginals I/2. Write its nonconstant terms in the Pauli basis. A real singular value decomposition of the 3×3 coefficient matrix uses proper rotations on A and B after absorbing any reflections into diagonal signs. These rotations are local basis changes. The surviving XX, YY, ZZ terms commute and share the Bell basis. This proves the Bell diagonalization used here. See also [background, §2.3](https://www.mdpi.com/2075-1680/9/1/20).

Any two distinct Bell vectors share one Pauli-product eigenvalue. Rotate its axes to Z and choose the sign so their span is the even subspace spanned by |00⟩, |11⟩. For rank one include an unused Bell vector. Positivity again confines Q to this space times C. In the displayed AB order, tracing out A fixes both diagonal blocks and Q²=Q makes W unitary.

    Q = (1/2) [[I, W], [W†, I]].

Conversely every such W gives a rank-two projector with both other pairs silent. Its two eigenvectors on C label two conditional AB vectors, each a maximally entangled equal-amplitude superposition of |00⟩ and |11⟩. Thus Q commutes with rotations about at least one axis on C. If W is nonscalar, exactly one independent Pauli direction commutes. If W is scalar, C factors.

Write r=|Tr W|/2, the absolute overlap of the two AB vectors. Removing a common phase on A and exchanging labels if needed gives the canonical vectors

    ψ± = a Φ+ ± i b Φ−,     Φ± = (|00⟩ ± |11⟩)/√2,
    a = √((1+r)/2),          b = √((1−r)/2).

Indeed the two eigenphases of W can be centered at ±arccos r after a common phase choice. Then B₀ has eigenvalues 1+r, 1−r, 0, 0, and D_AB=(1+max(1,2r))/3. The earlier controlled family exhausts these silent inputs up to local bases.

## 3. What the remaining symmetry prevents

Consider a deterministic assignment of one contrast on the same orbit, covariant under independent local unitary basis changes. If a transformation fixes all input data, it fixes that contrast. This diagnostic condition neither requires a selection nor specifies a physical law.

A nonscalar surviving unitary on C has two distinct eigenvalues. Its invariance makes the output Q′ block diagonal in that C basis. The two AB projector blocks have ranks summing to two, so Tr_C Q′ has rank at most two. Therefore H′_AB has at least two eigenvalues 1/3, giving D′_AB ≥ 2/3. **No input silent on both other pairs can select a crossing below 2/3 this way.** An additional relation inferred covariantly and uniquely from the same data inherits every symmetry. A set of candidate outputs can be invariant without any particular member being invariant.

## 4. What the remaining symmetry permits

There is a stronger positive test than asking whether AB can cross the threshold. For 0<r<1, let P be the unique top spectral projector of B₀. Consider the two comparisons

    U± = [I_AB + (±i−1)P] ⊗ I_C.

These are covariant under local unitary basis changes and commute with B₀ ⊗ I_C. Both AB reduced states stay exactly fixed. In the displayed basis P projects onto Φ+. The two tagged vectors become, up to phases, a Φ+ ± b Φ−, with the assignment reversed for the other choice. Each tag has a local Bloch vector of magnitude 2ab on A and on B, pointing oppositely for the two tags. Averaging leaves each singleton maximally mixed for either state. In each C block the AC contrast is ±2ab Z/3 on A, and the same holds for B. Thus

    D′_AC = D′_BC = (2/3)√(1−r²).

The new differences are joint, with all one-qubit contributions zero. For r=3/5 the pair distances (AB, AC, BC) change from (11/15,0,0) to (11/15,8/15,8/15) in this comparison. The two phase signs give opposite joint signals. Neither sign nor any use of the comparison is forced. These examples do not transfer a conserved sum of pair distances.

At r=1, full C invariance together with XX and ZZ on AB forces any single covariant Q′ to be a Bell projector times I_C. At r=0 choose the conditional vectors Φ± by local phases. The input is invariant under XX and ZZ on AB, Z on C, and Z_A X_C. Thus Q′ is diagonal in Bell labels and C tags, with equal ranks in the two C blocks by the last symmetry. Each block is one Bell projector. Both endpoints therefore keep AC and BC silent for every such selection. The interior witness need not extend continuously through a degenerate eigenvalue. Covariance in this result is under local unitaries. No symmetry under complex conjugation is imposed.

## 5. How much extra information would permit crossing?

Return to the original singlet input. For this separate diagnostic, supply a Hermitian relation R = Σ Mᵢⱼ σᵢᴬ⊗I_B⊗σⱼᶜ with a real 3×3 matrix M and Pauli axes X,Y,Z. Require the common comparison unitary to preserve R by conjugation. This is an additional datum on the same carrier, distinct from the AC reduced states. It singles out the labeled pair AC. The rank counts independent paired directions within this specified class only.

| Rank of M | Exact possible D′_AB for single locally covariant assignments | Reason |
| --- | --- | --- |
| 0 | {1} | Every C rotation survives, giving a factor I_C/2 in the contrast. |
| 1 | [2/3,1] | One axis survives. The lower limit in §3 is attained. |
| 2 or 3 | [0,1] | A reflection obtained from R exchanges A and C in aligned bases. |

At rank one put F=R/‖R‖op. It is a product of two unit Pauli directions. The covariant comparisons cos t I + i sin t F fix R. Tracing out C mixes identity and A-axis conjugation with weights cos²t and sin²t. That Pauli takes the singlet to an orthogonal maximally entangled vector, so B′₀ has eigenvalues 2 cos²t, 2 sin²t, 0, 0. This sweeps the interval for 0≤t≤π/4. Without single-output covariance the swap AC preserves Z_A Z_C yet gives D′_AB=0. Choosing this swap requires more alignment than just one axis.

At higher rank choose proper local bases and an overall sign so R on AC is ±(x XX + y YY + z ZZ), with x≥y>0 and z≥0. At rank two take z=0 and the positive overall sign. The Bell eigenvalues before any overall minus sign are −x−y−z, −x+y+z, x−y+z and x+y−z. The singlet has largest absolute eigenvalue, uniquely for rank three. At rank two break the absolute tie by the smaller eigenvalue. This defines its projector P_s including the spectator B without using singular vectors as extra data. S=I−2P_s is the swap in the aligned AC bases, fixes R and is covariant even at repeated positive singular values.

For U=cos t I+i sin t S, H′=cos²t H+sin²t SHS+i sin t cos t [S,H]. Each commutator term contains traceless factors on all three qubits because the two Pauli products overlap only on A. Thus its pair reductions vanish. The two other terms live on AB and BC respectively, and have zero singleton contrasts. This gives the continuous range (cos²t,0,sin²t) of pair distances for 0≤t≤π/2. The parameter indexes comparisons. No time evolution is inferred. No continuity across changes of rank is assumed.

## 6. Why initiation remains open

Identity is covariant and leaves the two global states, every existing relationship and any reference extension unchanged. Every constraint that is already true and is required only to remain true admits this choice. Hence none of the positive witnesses excludes stasis. Requiring a different output, choosing the phase, supplying R or postulating a comparison that must occur would each go beyond preservation. This conclusion concerns necessity from the stated premises. It does not exclude dynamics under other premises.

## Reproduction and limits

Run `python exact.py && python stress.py` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Compare with [REPLAY.txt](REPLAY.txt), 486 bytes, SHA-256 `a2d93c97fdf64cefa2fa47019a09db02405cfb6dd55cbaa144cf8c707a02c778`. [Exact controls](exact.py) use symbolic block traces and spectral polynomials. [Numerical controls](stress.py) reconstruct the supports via eigendecomposition, sample independent local bases, trace reshaped arrays and compute singular values. Seed 20261227, absolute tolerance 10⁻¹⁰, 64 cases at each of four ranks plus 64 hidden inputs and 64 invariant outputs. These checks do not establish universal quantifiers. [Initial script](initial.py) and [original failure](INITIAL.txt) preserve the failed structural comparison of an unsimplified unitary product at cosine 4/5. Its exact simplified residual is zero. The displayed traceback uses the archived filename. The previous §5.10.2 replay also matched.

The next discriminating question is whether two already specified relationships can require distinct, simultaneously testable consequences within one consistent configuration, without silently assuming an update. The unchanged complete input is the decisive control for every claim of initiation.
