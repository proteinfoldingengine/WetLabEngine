# What can retention of the entire target span certify?

F16/Q02-R28-TWIN-FIXED-RETENTION (TFR) · 28 December 2026 UTC · provisional conditional theorem and counterexample. [Working #395](https://github.com/proteinfoldingengine/WetLabEngine/pull/395) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8164065552) · [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/620cfb5c7b4ca6954988e20f06f82777567c3cbe/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/twin_fixed_retention/SCOPE.md) · [parent §5.10.16.41](https://github.com/proteinfoldingengine/WetLabEngine/blob/83c19bb6396ce413354f63f3073ad76c761b98ee/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [signed FSR review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8163938732) · [correction and receipt](https://github.com/proteinfoldingengine/WetLabEngine/blob/0fc1db9710462cbd9c5609dad1863bf0db8e4c8a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/frame_score_robustness/INDEPENDENT_REVIEW.md).

## Question and hypotheses

Can complete retention of the two target rays, even their entire operator space, replace the calibrated aggregate condition that certifies the other three rays? What is the best multiplier on the previous lower bound for one joint comparison? The first answer is negative. The second is an exact infimum. Keeping all target operators fixed costs nothing in this infimum, even with every singleton deficit strictly positive.

Supply finite complex quantum mechanics and the strict five-ray [FCR](https://github.com/proteinfoldingengine/WetLabEngine/tree/3c84dd12e5a9b68f9ffa385e709c16b5986c197d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/flag_context_recovery) model of §5.10.16.15 as used in [CFR](https://github.com/proteinfoldingengine/WetLabEngine/blob/67d956f62d98622d6a6624a7a05304e4c6f617d5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cyclic_frame_retention/README.md). Squared singleton overlaps W12=4/5, W13=1/2, W23=2/5. Both twins b,z have squared overlap 1/3 with every singleton and 1/9 with each other. Assume positive definite complex Gram and rank-one cross block, with aligned nonreal twin product. The three different singleton signatures identify x1,x2,x3, with singleton row sums 23/10,22/10,19/10. Only the twins can exchange. Let A be the singleton span, H its orthogonal complement on the five-dimensional occupied space, P_j the three rank-one projectors and B=span{b,z}. Use P_A and P_H for the corresponding projections. Alignment makes the two A components equal to √q r, r unit. All constructions use the same input roles, fixed comparison frame, target and recovery rule. Phases of representatives carry no physical meaning.

As in §§38–41, Φ is a hypothetical joint completely positive trace-preserving (TP) comparison, equivalently a jointly positive block comparison with prescribed full Gram traces on this basis. A trace-nonincreasing (TNI) relaxation is allowed only with discarded trace in both costs. We also test the extra constraint Φ(|v><w|)=|v><w| for all v,w in B. This fixes all four target blocks. It says nothing about the other cross blocks. A channel in the Schrödinger picture need not fix a Heisenberg effect on unrelated inputs. There is no presumption of a physical map, extra record, read or earlier state.

Keep S=ΣP_j, T=Σw_jP_j, L=TS⁺, E=Tr[L†L Φ(S)]−2 Re Tr[L Φ(T)]+Tr[T S⁺ T], δ_j=1−Tr[P_jΦ(P_j)]. The original [FSR proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/0b95269d9a8b9ba87820b1fc0c289d8565aacde7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/frame_score_robustness/README.md) gives

    E = Σ_j { Σ_i ||(L−w_j I)K_i x_j||² + w_j² ℓ_j },
    δ_j = Σ_i ||(I−P_j)K_i x_j||² + ℓ_j,      ℓ_j=1−Tr Φ(P_j) ≥ 0.

Use the stronger algebraic FSR constants γ=((23−√465)/200,(13−4√10)/100,(29−√265)/200) in this ratio, not the separate conservative rational triple.

## 1. A reversible counterexample that also preserves the decoder

The identity is allowed. Compare it with U=I−2(P_A−P_r), P_r=|r><r|. This unitary reflection fixes H and r pointwise. It fixes both twins, every superposition of them and even their entire common-phase family. It preserves A as a subspace, fixes the signed FCR decoder Z supported on H, and preserves every inner product of the whole frame when applied jointly. It introduces no state and loses no global information. For each singleton,

    p = |<r,x_j>|² = 1/(3q),     <x_j,U x_j> = 2p−1,     δ_j=4p(1−p).

Strictly 0<p<1. Equality p=1 would make all three independent rays coincide. Thus every δ_j is positive. FSR forces E>0 despite exact preservation of the target operator space and the decoder. A second version I−2P_d with d the unit vector orthogonal to the other four frame rays fixes those four exactly and moves just the selected singleton. Its nonzero projection on d follows from independence and its nonzero projection on the other four from their overlaps. This version need not preserve H.

**Frame audit.** Original-ray survival uses the *original* P_j to test the comparison output. A passive change of coordinates carries both sides along and leaves every number unchanged. The reflected whole in isolation is unitarily equivalent to the original. If only the intrinsic Gram is available and independent alignments are allowed, an alignment by U† removes the apparent movement. This is precisely the obstruction to deriving fixed-frame retention from internal target data alone. It does not establish an invariant historical change. No inference of actual loss is licensed by a positive δ.

## 2. Exact infimum under one joint CP comparison

For each strict completion put μ_j equal to the least squared norm of (L−w_j I)y over unit y perpendicular to x_j. This is the second smallest eigenvalue of (L−w_j I)†(L−w_j I) counting the simple zero. By FSR it equals min(w_j²,λ_min(N_j,H_j)) in that section's notation. Then for any positive g_j,

    inf E / Σ_j g_j δ_j = min_j μ_j/g_j,     all three δ_j > 0.

This holds separately for TP, for TNI with the stated loss, and for either restricted to fixing the entire target operator space on B. The lower bound follows from the displayed expansions since w_j²≥μ_j. A ratio with zero denominator is excluded.

For sharpness let d_j be the unit reciprocal direction of singleton j in the full five-vector frame. Thus d_j is orthogonal to the other four and c_j=|<d_j,x_j>|²>0. Choose any unit minimizer u_j perpendicular to x_j. For 0<a<1 use the pair

    K0=I−a P_(d_j),       K1=√(2a−a²) |u_j><d_j|.

Their adjoint products sum to I. K0 acts identically and K1 vanishes on the other four rays and their span. Consequently every operator on that span survives. Only singleton j contributes, by exactly

    δ_j = c_j [a²(1−c_j) + (2a−a²)],
    E_j = c_j [a² ||(L−w_j I)d_j||² + (2a−a²) μ_j].

Now use a **single** channel with six Kraus matrices, the three pairs each scaled by 1/√3. Set a=s for any minimizing index and s² for the other two. Linearity of E and δ for convex combinations gives each listed contribution divided by three. All three deficits are positive. For each fixed strict frame the selected contribution is order s and the others order s², so the ratio tends to the lower bound as s decreases to zero. This family indexes mathematical alternatives. It prescribes no evolution. The TP subset supplies the upper bound for TNI. Omitting the TNI trace cost would invalidate the proof, as uniform attenuation illustrates without the B constraint.

## 3. Eliminate phase choice for the FSR ratio

Let t be the cosine of the phase of the cyclic singleton product. Its modulus is 2/5. Positive definiteness gives h=det G_A=(8t−7)/10>0, hence 7/8<t≤1. For singleton j and remaining columns Y=(x_k,x_l), set C=Y†Y, H_j=Y†(I−P_j)Y, D=diag(w_k−w_j,w_l−w_j), N_j=D C D. Write a,b for these two weight gaps, q_j=ab, v=W_kl. The polynomial det(N_j−λH_j)=hλ²−Q_jλ+K_j has K_j=(1−v)q_j² and

    Q_j = a²(1−W_jl)+b²(1−W_jk)−2ab(v−2t/5).

Expanding the two-by-two determinant gives the following exact terminating decimals.

| j | q_j | Q_j | K_j | lower endpoint for μ_j |
|---|---:|---:|---:|---:|
| 1 | .04 | .005+.032t | .00096 | (37−√985)/200 |
| 2 | −.03 | .054−.024t | .00045 | 3/220 |
| 3 | .12 | −.051+.096t | .00288 | (45−3√97)/200 |

For j=1,3 the polynomial at q_j is respectively −.00036 and −.00108 for all t. The smaller root λ lies strictly below q_j and its derivative is (4/5)λ(λ−q_j)/(Q_j−2hλ)<0. Evaluate at t=1. For j=2, λ≥K_j/Q_j>3/220, approaching this bound as h decreases to zero. The w_j² branch exceeds all listed lower endpoints. For comparison with γ, the first two lower ratios exceed 3 and the third is between 1.21 and 1.22 (direct squaring, or bound each square root between adjacent multiples of 1/1000). Thus throughout strict FCR,

    E ≥ [(45−3√97)/(29−√265)] Σ_j γ_j δ_j.

The multiplier is about 1.2147793930. It is the exact infimum with all three deficits positive. The inequality is then strict since the first two ratios exceed the multiplier. The identity gives equality at zero cost with undefined ratio. In particular the reviewer's finite search value near 1.785 was a valid upper bound. No conflict with that search. No unitary-only optimum is claimed.

### Full realizability and degeneracy

It suffices for the common multiplier to realize t=1, but the following also shows the other endpoint can be approached without dropping the two twins. Take 0≤θ<θ₀=arccos(7/8), t=cos θ. In an orthonormal coordinate basis set

    x1=e1, x2=(2e1+e2)/√5,
    x3=e1/√2+√2(exp(iθ)−1)e2+√(4t−7/2)e3,
    b0=(√65−5)(1+9i/√15)/16,
    z0=√2(exp(−iθ₀)−exp(−iθ)) b0 / √(4t−7/2),
    v=(e1+b0 e2+z0 e3)/√3.

The three x vectors have the required norms and products. Direct substitution gives |2+b0|²=5 and |1+2(exp(−iθ₀)−1)b0|²=2. Therefore all |<x_j,v>|²=1/3. Also |b0|²=(9−√65)/4 and |z0|²=|b0|² sin((θ₀−θ)/2)/sin((θ₀+θ)/2)≤|b0|². Thus q=||v||²≤(1+2|b0|²)/3<1/2. For g=(99+i√199)/300, |g|²=1/9 and |g−q|<1−q because 2q(1−Re g)<8/9. Choose two unit vectors in the last two coordinates with inner product (g−q)/(1−q). Add v to √(1−q) times each. These are independent modulo A with common A projection and aligned nonreal product g, as required. Conjugating the singleton and common-projection coordinates realizes the opposite triangle phase. The rank-loss endpoint is excluded. Strictness is needed for the reciprocal directions. There is no exchange of singular and small-channel limits.

## 4. Controls and physical scope

[Prospective code](https://github.com/proteinfoldingengine/WetLabEngine/blob/da9ef9da819f93ddb86c98fb3576b5ce71a2ac9a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/twin_fixed_retention/tfr.py) failed before emitting a row. [Retained failure](https://github.com/proteinfoldingengine/WetLabEngine/blob/136c67c4cd19a6a606236d08205a2e0f398561cd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/twin_fixed_retention/RED.md) and [corrected source](https://github.com/proteinfoldingengine/WetLabEngine/blob/136c67c4cd19a6a606236d08205a2e0f398561cd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/twin_fixed_retention/tfr.py) predate the successful execution. The fix applies the density to x before contracting with x. Two deterministic runs under CPython 3.12.16 / NumPy 2.3.5 matched each other byte for byte. From this directory run

    sha256sum -c SHA256SUMS
    python3 -I tfr.py produce > /tmp/tfr.json
    cmp /tmp/tfr.json records.json
    python3 -I tfr.py verify /tmp/tfr.json | diff - REPLAY.txt

The producer uses ambient eigensystems and Kraus products. The verifier reconstructs the full Gram from invariant products, c_j=1/(G⁻¹)jj, the quadratic roots and scalar norm formulas. It reconstructs keys by distinct triples. Across three phases, six singleton orders, two twin orders and two gauges, 72 representations give 360 comparisons and seven rejecting controls. For t=1 the reflection has E≈0.321082 and all deficits ≈0.869253. The ratios at s=2^−8,2^−14,2^−20 are about 1.251814,1.215358,1.214788. These are checks of the argument. The limiting proof is analytical. The explicit TP alternatives need not be reversible on the occupied space. Global preservation for the counterexample uses only the reflection and the unchanged whole.

[Observer DCPW](https://github.com/proteinfoldingengine/WetLabEngine/blob/755fb0859552ef83eb776f9484d17becf9903bef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/observer_decoder_compatible_phase/README.md) bounds phase sensitivity for a supplied neutral effect and calibrated phase hull. The reflection fixes every state in that family and therefore all those statistics, even with that calibration. The sharpness sequence fixes only the original B blocks by construction. The [initiation rival](https://github.com/proteinfoldingengine/WetLabEngine/blob/06d23a5f2ec3b20efe74ab641953493b5445df37/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/prior_access_rivals/README.md) retains a stationary never-read explanation. A remains blind for the original twin distinction on every effect, H has strictly imperfect positive recovery by the same signed rule, and zero advantage for one chosen rule alone would be weaker. Nothing here requires an independent recovery, possession of a copy, actual loss or ordering. Full joint data including fixed singleton comparison outputs would distinguish the rival from the identity. This result concerns the inability of *target data alone* to enforce those outputs.

Next test a separately justified relational constraint linking an existing singleton to the target while remaining invariant under common basis transport. It must exclude the residual reflection by more than specifying the missing comparison alignment. Even successful retention would leave the never-read rival. No new empirical claim, adoption, numbered-stage certification or independent verdict at freeze.
