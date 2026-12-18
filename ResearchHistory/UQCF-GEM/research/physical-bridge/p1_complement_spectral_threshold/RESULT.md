# Exact spectral threshold for receiver delivery when the unread flag marginal is unchanged

Date: 2026-12-18 America/Phoenix. Author: ChatGPT research session. Proposed stable ID: Q02-P1-SPECTRAL-1 (F15 follow-up). Source parent: 2a5724766ba7315241ad4d0176206ec315f64426. Status: AUTHOR ANALYTICAL RESULT, conditional, unreviewed; no numerical campaign, claim promotion, or native bridge derivation. This is a non-numbered proof checkpoint, not a newly postulated law. No mathematical-priority claim.

## 1. Concrete objective and source contract

The accepted p1_receiver_location_resolution/RESULT.md §§2–5 and ACCEPTANCE.md (Gemini run 40933321991, freeze 812daac0a1af84cfe656824298b3a70d962fd432) hold the same normalized source encoding, exact P1 reset C and initially blind designated receiver R fixed. The two pure complement flags e_0,e_u are orthonormal for every fixed isometric realization of C: W|j>=|j>e_0 for retained j=o,p,v; W|u>=|p>e_u. The source pair z+=(1,1,2,1)/5 and z-=(1,1,1,2)/5 gives the exact nominated receiver difference (tau_u−tau_0)/5, tau_i=Tr_E |e_i><e_i|. Its trace distance ranges from 0 to 1/5. W_R and W_E respectively attain the extremes. No new source-only calibration, closure of the native bridge, or reopening of occurrence is intended.

Admission questions:
1. Missing premise: a joint-event restriction forcing nonzero contrast in the already nominated receiver, independently of which complete isometry is selected.
2. Candidate constraint: preservation of the unread complement's full marginal across the two retained-vs-removed flags, plus spectral dominance. Motivation is the native investigation of preservation/retention of informational relationships; the inherited P1 source map DOES NOT supply this unread-output relation. Native producer remains to be found.
3. Standing adversary W_E is excluded by unequal unread marginals; a correlation-only (Bell) completion passes mere marginal equality and must also be tested.
4. If the candidate is satisfied, all compatible realizations have a nonzero receiver trace distance; at rank two with a qubit R its exact size is fixed without selecting a coupling or a measurement.
5. Falsifier: construct orthogonal pure flags with the same fixed unread density having top eigenvalue >1/2 but identical R marginals, or a different contrast than the qubit formula under its exact premises. Native interpretation fails if preservation or spectral dominance is inserted instead of independently derived.

Premise tags: physical event occurrence ACCEPTED INPUT (DIRECTION_UPDATE_2026_10_21 §2); P1 extensive-grade contraction INHERITED mathematical structure, with physical event typing and normalized mixture encoding SUPPLIED; exact reset channel/complement-flag reduction and contrast expression ACCEPTED-CONDITIONAL; fixed E/R factorization, pure isometric dilation and full receiver algebra SUPPLIED benchmark; new constraint K: sigma=Tr_R |e_0><e_0|=Tr_R |e_u><e_u| (NEW ASSUMPTION, not presumed inherited). Equality here refers to the two individual flag marginals and hence to the stipulated source pair; it is not a claim that E is input-independent on all coherent superpositions, that E remains in its initial state, or that E is accessible.

## 2. Exact threshold theorem

Let E,R be finite-dimensional, e_0,e_1 normalized orthogonal pure vectors in E⊗R, and assume their E marginals equal the same density sigma. Write its nonzero eigenvalues lambda_1≥...≥lambda_r>0 and let lambda=lambda_1. Require dim R≥r and a nonempty class of such orthogonal purifications (in particular dim R≥2 for rank-one sigma). Write tau_i=Tr_E |e_i><e_i| and D(tau_0,tau_1)=||tau_0−tau_1||_1/2.

Claim: for all compatible orthogonal pure flag pairs with this common sigma, D(tau_0,tau_1)>0 if and only if lambda>1/2. When lambda≤1/2, a pair with D=0 exists for each such sigma. This is an exact boundary over the stated class, not a claim about all actual quantum records.

Proof. Choose one eigenbasis |j> of sigma, used identically for both flags. The Schmidt expansions are e_i=Σ_j sqrt(lambda_j)|j> |r_j^i>, where the r_j^i are orthonormal in R for each i. This follows by projecting the given e_i onto the E eigenvectors and normalizing. Then tau_i=Σ_j lambda_j |r_j^i><r_j^i| and

0=<e_0|e_1>=Σ_j lambda_j <r_j^0|r_j^1>.                   (1)

If lambda>1/2, it is the nondegenerate largest eigenvalue. Eq. (1) implies

|<r_1^0|r_1^1>| ≤ (1−lambda)/lambda <1.                   (2)

Were tau_0=tau_1, their unique leading eigenrays would coincide, making that overlap have modulus one. Contradiction. No preferred eigenbasis in R, coupling, endpoint detector or clock chosen.

Conversely, if lambda≤1/2, the nonzero lengths lambda_j can close a polygon, i.e. there exist phases theta_j with Σ_j lambda_j exp(i theta_j)=0. This elementary criterion is exact: necessary by the triangle inequality; sufficient because the possible magnitudes of the sum of vectors with lengths l_1,...,l_n form [max(0,2 max_j l_j−Σ_j l_j), Σ_j l_j], obtained inductively by varying the angle of the next summand continuously (two lengths give [|a−b|,a+b]). With any fixed orthonormal r_j, take r_j^0=r_j and r_j^1=exp(i theta_j)r_j. Both E marginals are sigma, both R marginals equal Σ_j lambda_j |r_j><r_j|, and (1) gives orthogonality. Thus exact global distinguishability can reside solely in correlations, even with no change to either marginal. QED.

### Quantitative guard

For lambda>1/2 let lambda_2 be the next eigenvalue (0 at rank one), P_i=|r_1^i><r_1^i|, t=|<r_1^0|r_1^1>| and s=sqrt(1−t²)>0. For i≠k, Tr(P_i tau_k)≤lambda t²+lambda_2(1−t²). Therefore

Tr[(P_0−P_1)(tau_0−tau_1)]≥2(lambda−lambda_2)s².

The operator norm ||P_0−P_1||_infinity=s (restrict to their two-dimensional span). Trace-norm duality gives

D(tau_0,tau_1)≥(lambda−lambda_2)s≥(lambda−lambda_2) sqrt(2lambda−1)/lambda>0.   (3)

No numerical optimality is asserted for higher dimensions. For the stipulated P1 pair the lower bound is (3)/5.

## 3. Exact two-dimensional receiver case

If dim R=2, rank(sigma)≤2. Rank one means the flags share a pure E ray and have orthogonal R vectors, so D=1. At rank two write lambda=p≥1/2, q=1−p. Fix the Schmidt basis in R for e_0 and write e_1=(I_E⊗U)e_0, U unitary on R. Eq. (1) is p U_00+q U_11=0. A 2×2 unitary has |U_00|=|U_11|, as follows from norm-one row and column relations. If p≠q both diagonal entries must vanish (take moduli). It follows that U swaps the two eigenrays, and tau_1=I_R−tau_0: the output eigenvalues are interchanged. If p=q=1/2 both R marginals are I_R/2 automatically. Thus for the entire compatible class of fixed pure isometric P1 implementations with fixed common E marginal and qubit R,

D(tau_0,tau_u)=2p−1,    D(omega_R(+),omega_R(−))=(2p−1)/5.   (4)

This is exact, including rank one, not a lower-bound estimate. It is an observable-in-principle trace-distance separation given the already supplied full R algebra; it does not assert an inherited observer, optimized measurement executed, or a downstream consumer.

## 4. Positive and rejecting controls; exact hand calculations

- W_R: e_0=|00>,e_u=|01> in E,R order. Common E pure, p=1, R contrast 1/5. Passes K.
- W_E: e_0=|00>,e_u=|10>. E marginals orthogonal, so K fails; R contrast 0 as previously accepted, no contradiction.
- Orthogonal Bell flags e_0=(|00>+|11>)/sqrt(2) and e_u=(|00>−|11>)/sqrt(2): equal E=I/2 and R=I/2. K alone fails to exclude correlation-only location; p=1/2 gives zero. These flags define valid source-reset isometry via the already accepted flag-free parametrization; no change to C.
- p=3/4, q=1/4: e_0=sqrt(p)|00>+sqrt(q)|11>, e_u=sqrt(p)|01>+sqrt(q)|10>. Orthogonal with E identical and R diagonals (3/4,1/4) versus (1/4,3/4). D_R=1/2 for flags; stipulated source-pair contrast=1/10. All compatible isometries subject to these hypotheses give that same contrast (4).
- Rank four, lambda=(.4,.3,.2,.1), phases (+,−,−,+) give zero overlap (.4+.1−.3−.2=0), both marginals unchanged. A non-maximally mixed environment alone is insufficient beyond rank two; dominant eigenvalue must exceed 1/2. Endpoint lambda=.5 also admits vanishing distinction by the polygon construction.
- Removing global orthogonality permits identical flags for any sigma. Removing the equal-E premise permits W_E with zero R contrast even for pure E outputs. Removing purity of individual global flags makes the Schmidt argument inapplicable; the theorem is not asserted for orthogonal mixed states (additional purification/environment could hide information there).
- Pure source reset and exactly preserved retained coherences force the orthogonal pure flag representation only in the accepted fixed-isometry benchmark; it is not a native derivation of such a dilation.

Controls are exact analytical examples, not a computational campaign. No producer/checker counts, workflow execution or independent review claimed.

## 5. Scientific implication and limitations

The accepted source theorem leaves D_R in [0,1/5]. This narrows the missing **joint informational constraint**, not the native source law: if an inherited law can establish K plus spectral dominance, the same source pair has nonzero contrast for every compatible joint realization, and under the nominated qubit interface the magnitude is fixed by one basis-independent invariant (lambda_max of the common unread state). One does not need to fix a microscopic joint isometry, receiver eigenbasis or an outcome decoder to prove the contrast. It is stronger than saying that some complement contains information and strictly different from assuming E remains pure: mixed shared E states can still force the contrast. It is not a universal no-masking result, is not offered as original quantum-information mathematics, and does not derive the common unread density or its spectrum from the P1 contraction. No claim is made that ordinary global conservation alone implies K or that the Q192 twirled-Petz branch is native. In particular the common E marginal is a separate physical hypothesis, not relabeled as a consequence of informational preservation.

Next decisive native test: find one existing retention/compatibility operation acting on BOTH source and complementary records that gives equality of E flag marginals and a spectrum on the dominant side without assuming access, purity, factorization or a chosen reader. Test W_R, W_E and matched Bell construction against that independently sourced constraint; no new arbitrary channel sweep. If no native producer exists, record K and spectrum as a sharper conditional minimal boundary in this stated class; do not reopen closed routes. The mathematical result identifies the required kind of premise; the native operation and real consumer remain open.

Protocol v1.1. Proposed finding/question Q02-P1-SPECTRAL-1. Classification: CONDITIONAL_MATHEMATICS + EXACT_SCOPE_BOUNDARY; no physical result, scientific_breakthrough false, native bridge NOT_DERIVED. Review: author-side algebra and exact hand checks only; independent Gemini whole-argument review pending. No new numbered stage, default-branch merge, empirical or scientific claim-status change. Source dependencies pinned at 2a5724766ba7315241ad4d0176206ec315f64426; exact accepted-result freeze and review run above.
