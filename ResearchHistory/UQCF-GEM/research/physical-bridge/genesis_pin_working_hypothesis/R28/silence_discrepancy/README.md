# How much signed information must change for silence?

**F16/Q02-R28-SILENT-DISCREPANCY · Working R28 §5.6.80.1 · Companion to [276–278]**  
24 December 2026 UTC · proposed finite-model result · see [scope](SCOPE.md). Review disposition is recorded separately.

**Result.** Keep all 30 probabilities, both null harmonics and the global logical Gram matrix exact. Among configurations with zero designated response, the minimum relative Frobenius error in the remaining weighted signed matrix is

    0.014 < d_min < 0.0143325.

Thus the complete inherited signed calibration rules out silence. The exact optimizer remains unknown. The percentage is an error in one matrix, with all other conditions held fixed. It is neither a probability of detection nor a universal percentage of information. No empirical result or mechanism initiating an interaction follows.

## 1. Domain and metric

Use the supplied six slots, two faithful priors and designated pointer of [276](../SILENT_ANCHOR_RESIDUAL.md), [277](../SILENT_LOGICAL_MIXING.md) and [278](../SILENT_SIGNED_NORM_BUDGET.md). Complex, rank-deficient coefficient matrices are allowed. Set a=9/14, b=5/14, D=diag(a,b), η=1/√3, τ=2η√(ab)=√15/7. The priors are D−√3 σₓ/7 and D−3 σₓ/7. Weight each three-by-two row matrix on the right by √D. Call weighted rows 0,1,2,3,4,5 respectively A₀,R,U,A₃,V,S. Logical columns are x,u. The Frobenius norm is used throughout.

For reference, the exact conditions used to define the feasible silent set are as follows. These are the original effect comparisons by the span calculation in [272](../SILENT_FIXED_ANCHOR_COMPLETION.md) and [276].

- Each of A₀†A₀, R†R, A₃†A₃, S†S, R†S+S†R, U†U+V†V, U†V+V†U has zero trace against σₓ. Their traces are a,a,b,b,0,1,0.
- Both null matrices vanish, (3R/2+ηS)†A₀=0 and (3S/2+ηR)†A₃=0. Write W=22(R†R+S†S)+21η(R†S+S†R) and G=U†U+V†V. Require W+G+A₀†A₀+A₃†A₃=24D.
- K=(R+ηS)†U+V†(S+ηR), K★=τ |u⟩⟨x|. For Δ=K−K★ require Tr Δ=Tr(σₓΔ)=0 as complex equations. Indeed, the real and imaginary phase comparisons test the two parts of these expectations. Unweighting the two independent priors gives the span of I and σₓ. This leaves Δ=[[d,z],[−z,−d]] for complex d,z. Full signed calibration adds Δ=0.
- By positivity of the faithful prior and the positive diagnostic block, zero response means A₀,R,U lie in the same designated plane L. Write P for its orthogonal projector. This is [276]'s silent-plane test. Fixing the normal by a common pointer rotation loses no candidates.

Minimize d_rel=‖Δ‖/τ. This dimensionless convention uses the actual D weights and an unsquared norm. Positivity of the minimum is independent of any fixed nonsingular reweighting in finite dimension. Its numerical size depends on the convention.

The set is closed, and bounded since W dominates (22−21η)(R†R+S†S) and all other Gram contributions are positive. The [construction](UPPER.md) proves nonemptiness. A minimum therefore exists. We do not require an invertible coefficient matrix. The proof of the lower bound below drops some constraints and hence also covers the original domain.

## 2. One angular coordinate covers all complex anchors

Since A₀ is nonzero and lies in the plane, P(3R/2+ηS) has rank at most one. Choose a unit vector p in its kernel and a perpendicular unit vector h in logical space. In a suitable choice of column phases the basis matrix is

    Q=[h,p]=diag(1,exp(iφ)) O,    O=[[1,−t],[t,1]] / √(1+t²).

To justify finite t, first write the real rotation with cosine and sine. In the rotated frame replace each row B by BQ and put F=ηS. Inside the pointer plane F_p=−3R_p/2. If v=‖R_p‖², the zero real cross trace gives Re⟨R_h,F_h⟩=3v/2. Consequently

    24(a cos²θ+b sin²θ) ≥ W_hh = 22a+41v+66‖F_h‖².

Thus sin²θ≤3/16 and 0≤t=tan θ≤√(3/13)<1/2. Write x₀=(1,−t)ᵀ, u₀=(t,1)ᵀ, N=1+t². In this frame D′=(a x₀x₀ᵀ+b u₀u₀ᵀ)/N and K★′=τ exp(−iφ) u₀x₀ᵀ/N.

## 3. A dual inequality valid on a whole interval

The five rational certificates in [lower.py](lower.py) are mathematical test matrices. They require no new physical comparison. In the rotated frame use C=P(R+F), E=(R+3F)/√3. Then K′=C†U+V†E. For each certificate let H be the displayed real two-by-two matrix, H′=exp(−iφ)H, Λ its positive dual matrix, α>0, Z=(αI+Λ)⁻¹. Completing two squares, with the real Frobenius pairing, gives

    2⟨H′,K′⟩ ≤ Tr((αI+Λ)G) + Tr(C H Z Hᵀ C†) + Tr(E Hᵀ Z H E†).

Indeed the linear terms pair U with C H′ and V with E H′†. Their phases cancel from the squared norms. For clarity write P₁=H Z Hᵀ and P₂=Hᵀ Z H. The last two terms together are bounded above by

    l ‖R‖² + m ‖F‖² + 2n Re Tr(R†F) + Tr(Λ W).

Here l,m,n are real multipliers. The verifier certifies this last inequality row by row. On any pointer coordinate in L take the complex column of variables (R_h,F_h,R_p). Let B=[[1,0,0],[0,0,1]] and J=[[0,1,0],[0,0,−3/2]] extract the two logical entries of R,F. The required positive semidefinite difference is

    l BᵀB + m JᵀJ + n(BᵀJ+JᵀB)
    +22 BᵀΛB + 66 JᵀΛJ + 21(BᵀΛJ+JᵀΛB)
    −(B+J)ᵀ P₁ (B+J) − (B+3J)ᵀ P₂ (B+3J)/3.

Outside L only F contributes, giving mI+66Λ−3P₂. These real symmetric inequalities apply to real and imaginary parts separately. All leading minors of both matrices and Λ are strictly positive in exact arithmetic. Using Tr G=1, W+G≤24D′ and the anchor means now yields

    2⟨H′,K′⟩ ≤ α + la + mb/3 + 24 Tr(Λ D′).

## 4. Compare this bound with the target

Let M=N O H Oᵀ. Pull the test back to the original basis. Its entries are those of M/N times phases. Its two diagonal entries share a phase. Since Δ has opposite diagonals and opposite off-diagonals, Cauchy–Schwarz gives

    2N |⟨H′,Q†ΔQ⟩| ≤ √2 ‖Δ‖ √((M₁₁−M₂₂)²+(|M₂₁|+|M₁₂|)²).

Define τ₀=55328333517/10¹¹<τ and

    g(t) = 2τ₀ u₀ᵀ H x₀ − (α+la+mb/3)N − 24(a x₀ᵀΛx₀+b u₀ᵀΛu₀).

On each closed interval the verifier proves u₀ᵀ H x₀>0, g>0 and for both signs

    g² > 2τ² (7/500)² [(M₁₁−M₂₂)² + (M₂₁ ± M₁₂)²].

The polynomials have degree at most four. The script maps each interval into eight closed pieces and proves every Bernstein coefficient positive by rational arithmetic. The Bernstein basis functions are nonnegative and sum to one. This covers every angle, including endpoints. No inference comes from sampling. The preceding inequalities contradict ‖Δ‖≤(7/500)τ.

The interval boundaries are 0, .016, .032, .065, .160 and .500. Numerical search suggested multipliers. Only the rational certificates matter. A [second proof](INDEPENDENT.md) derives a weaker, strictly positive bound without this certificate table, even after dropping the signed mean tests.

## 5. What this settles

The [explicit example](UPPER.md) has d_rel between 0.0143323 and 0.0143325. It retains over 97.97% of one antisymmetric contrast and still leaves the selected response zero. Its discrepancy is an upper bound on the minimum. The [earlier sign-only control](control.py) retains exactly one fifth of that contrast, passes all 30 probabilities and misses the full signed matrix. A [second silent control](zeros.md) preserves **both** off-diagonal signed entries exactly, with diagonal errors −i/4 and +i/4. Thus preserving the off-diagonal contrast even at its exact magnitude is insufficient. Conversely the upper example keeps both diagonal zeros and fails in the off-diagonal entries. The [independent anchor argument](INDEPENDENT.md) also excludes exact calibration. Without the silent-plane condition the inherited identity realizes K★. The full calibrated set is nonempty and compact by the same Gram bound. The continuous nonnegative designated diagnostic therefore has a strictly positive minimum on it. We do not compute that response floor here.

**Premise audit.** The result needs the inherited model, its comparison rules and the given signed target. The real priors alone do not enforce that target. This distinguishes a conditional necessity from spontaneous interaction. No new device, actor, time, physical occurrence or general law of quantum systems is derived. A candidate satisfying the listed constraints with d_rel≤0.014, or a failure of a stated matrix inequality, would refute the lower claim.

[Exact replay](REPLAY.txt) · [separate Batch 76 extension](ARCHIVE.md). Run the Python files with assertions enabled. SymPy 1.14 was used for the lower bound, second proof and sign control. The upper interval and archive checks use only the standard library. The optional direct 27-dimensional reconstruction uses NumPy. Run sh replay.sh from this directory for the full check. The file INDEPENDENT.md contains a second derivation by the same research team, separate from external review.
