# Coherence transformation: exact geometric and directional recovery bounds

Aaron-approved UQCF-GEM coherence investigation, independent of the search for an initiating caller. Continues PR351–356 and is complementary to PR358/359. No native bridge or fundamental physical law derived, no priority claim. The purpose is to test the original macroscopic proposition from below, not assume it: can the same microscopic occurrence establish new accessible structure and make earlier quantum coherence less recoverable?

## 1. Operational definitions and premises

Use the unchanged inherited weak-ray Kraus K=sqrt(B)(I+gQ), B=1−eta, g=sqrt((1+(d−1)eta)/B)−1, Q=|q><q|, 0<eta<1. The normalized Haar ray base measure and Born density are the prescribed original law; no derivation of recurrence, physical time, participant, instrument, target, or resolution/custody is claimed.

Let S have dimension 2<=r<d, and E be an isometric embedding of the r-dimensional logical code into the carrier. Write t=<q|S|q> with 0<t<1 and h=1+g(g+2)t. To measure preservation of arbitrary quantum information, prepare the code maximally entangled with a mathematical reference R of dimension r. This is a diagnostic benchmark, not an inferred additional physical register or the original numerical density of PR355. We use basis-independent reference entanglement entropy and optimal exact heralded state-independent recovery as two distinct measures of retained quantum information. Neither is defined to equal all basis-dependent coherence measures or thermodynamic entropy.

For the selected branch A=K E, A†A has eigenvalues B h, B (multiplicity r−1). The Born density for the maximally entangled diagnostic is z=B(h+r−1)/r. The normalized pure reference/carrier output has reference eigenvalues pi_h=(h,1,...,1)/(h+r−1). Therefore the conditional loss of reference entanglement in bits is exactly

  D_r(h) = log2(r) − H(pi_h)
         = h log2(h)/(h+r−1) − log2((h+r−1)/r).

It is strictly increasing in h>1, with derivative (r−1)log2(h)/(h+r−1)^2. The exact universal heralded reversal coefficient for the fine operation density is B, by the positive rank-one target Choi condition and F†F<=I; the scaled left inverse sqrt(B) A^+ attains it. On the maximally entangled input conditioned on that event, the reversal probability is P_rev=B/z=r/(h+r−1). This is optimal exact reversal for all logical inputs under the branch-known filter contract, evaluated on the stated benchmark prior. It is not a deterministic inverse, nor an invocation of the filter, nor a claim that all information lost to the carrier is globally destroyed.

## 2. Sharp geometric bound

Write q=sqrt(t)u+sqrt(1−t)v with u in S, v perpendicular to S. The weak operation retains r−1 directions and rotates u to a line proportional to (1+gt)u+g sqrt(t(1−t))v. Its unique nonzero principal angle theta obeys

  cos(theta)=(1+gt)/sqrt(h).
  h>sec²(theta) for every nonzero tilt at finite nonzero nonsharp strength.

Consequently, in this model,

  P_rev <= r/(r−1+sec²(theta)),
  D_r(h) >= D_r(sec²(theta)).

Strict for a nonzero tilt at finite g. These are strength-independent sharp envelopes (supremum of reversal, infimum of deficit), not an attained finite-strength equality: at any fixed 0<theta<pi/2 and h>sec²(theta), put v0=sqrt(h)cos(theta)−1, g=(h−1)/v0−2, t=v0/g. These satisfy g>0, 0<t<1 since g v0=h+1−2sqrt(h)cos(theta)>v0² by h sin²(theta). Choose eta=g(g+2)/(d+g(g+2)). This realizes the specified h,theta. In the limiting sequence h↓sec²(theta), g→infinity, eta→1, t→0 and the event density z→0. A sharp conditional bound does not guarantee appreciable event weight.

PR352's same-support two-root focus in d=3, r=2, eta=.5 has t=1/5 and 1/2, theta=atan(1/3), h=8/5 and 5/2. Reference deficit .038763395277 and .136879431433 bits; conditional reversal 10/13 and 4/7. The same support motion thus has distinct attenuation/quantum-information costs. Strength-independent geometric infimum .001999116128 bits, reversal supremum 18/19. These are calculated for the reference diagnostic on the code, not entropy measurements on the original actual source prior.

## 3. Directional opening versus exact recoverability

PR355/356: for fixed L with rank(L|S)=k<min(r,rank L), let X=S intersect ker L and Z=(S+ker L)^perp. The rank-one weak update opens one additional rank exactly when x=<q|P_X|q> and z0=<q|P_Z|q> are both positive. X lies within S; Z lies outside S. In the maximally entangled benchmark, define W_new as the actual joint conditional probability of the reference's conjugate X-sector and the carrier's Z-sector after the fine event (with the projectors granted as diagnostics). This is a quantitative newly accessible directional weight, NOT the success probability of invoking L or a native choice of participants.

Using P_Z K P_X=sqrt(B)g P_Z Q P_X,

  W_new = ||P_Z K P_X||_F²/(r z)
        = g² x z0/(h+r−1)
        = (1−P_rev) [g/(g+2)] [x/t] z0.

Because x<=t and z0<=1−t,

  W_new <= (1−P_rev) g(1−t)/(g+2) <= 1−P_rev.
  W_new + P_rev <= 1.
  h >= (1+(r−1)W_new)/(1−W_new).
  D_r(h) >= D_r((1+(r−1)W_new)/(1−W_new)).

This is a specific conditional tradeoff, not an exhaustive quantum-resource budget: the probabilities refer to different hypothetical measurements on the same benchmark, not mutually exclusive observed events. The ratio bound at fixed t,g is attained when q lies in X+Z. The strength-independent bound is sharp in the limit g→infinity at fixed h>1, t=(h−1)/(g(g+2)), x=t,z0=1−t, with z→0. Strict at finite strength for W_new>0. The result does not require a numerical threshold or a newly fitted entropy scale. The same two-root focus with q in X+Z gives W_new=.06153846 and .07142857. The result generalizes to nonprojective L via its kernel, without identifying W_new as L's output weight.

## 4. Coherent and classical information ledger

Keep a pure dilation of the complete instrument including complementary E_env. With maximally entangled reference R, the global pure state gives exactly I(R:C)+I(R:E_env)=2 log2 r. This is the standard pure-state mutual-information identity, not a new physical law. The unread Haar carrier channel is depolarizing, Phi(rho)=lambda rho+(1−lambda)I/d, lambda=1−c²/(d+1), c=sqrt(B)g. After n prescribed occurrences with full coherent complement retained, lambda^n replaces lambda, R is unchanged, RC is lambda^n |Bell_E><Bell_E|+(1−lambda^n)I/(rd). The reduced carrier eigenvalues are lambda^n/r+(1−lambda^n)/d on S and (1−lambda^n)/d outside. Thus S(C) increases from log2 r to log2 d for the maximally mixed code input, and I(R:C) falls to zero by data processing; I(R:E_env) increases to 2 log2 r. This is loss of carrier access, not global entropy production: complete state entropy remains zero. The entropy gain is a reduced-state entropy, not thermodynamic entropy without a further physical identification.

If the resolved outcomes Y are instead accessible as classical data, the conditional joint reference/carrier states are pure. S(R)−average S(R|Y)=I(R:Y), the Holevo information of the conditional reference ensemble; for continuous rays it is an integral of relative entropy, not the differential Shannon entropy of the ray label. With Haar overlap t distributed Beta(r,d−r) under the base measure, Born weight z=B+d eta t/r, the mean deficit is integral z D_r(h) dmu(t). At d=3,r=2,eta=.5, quadrature gives .197361692845 bits and average reversal 1−eta=.5. At repeated resolved events the average reference entanglement is nonincreasing by concavity of entropy; individual selected branches need not be. For the maximally entangled qubit benchmark PR351 gives the exact average concurrence (116/135)^n at this strength; average entanglement entropy in bits <= this concurrence (standard binary entropy/concurrence bound). This does not assume the outcome law is native.

Finite-design ledger verification uses 12 qutrit mutually unbiased rays (computational basis and three quadratic Fourier bases) and the original Kraus formula divided by sqrt(12). Its second moment exactly matches the Haar unread channel; it is a supplied finite diagnostic and not the continuous resolved outcome law. At focus: global entropy 0, carrier entropy 1.20821562617 bits, I(R:C)=1.48428196820, I(R:E_env)=.51571803180; classical reference information .19863755055 and mean selected reference entanglement .80136244945. Dephasing the explicit finite outcome register raises global entropy by H(Y)=3.56019590720 bits. These numbers distinguish record dephasing entropy, reduced entropy, and accessible quantum entanglement; none is automatically the universe's entropy.

## 5. Required counterexamples and arrow-of-time boundary

(a) Rank gain alone has no positive universal cost. At eta=.5, d3, S=span(e1,e2), fixed T=span(e0,e2), q=sqrt(t)e1+sqrt(1−t)e0, every 0<t<1 opens rank 1->2, yet h=1+3t→1 and D_2→0 as t→0. New minimum unnormalized target squared singular value = t(1−t)/2→0. At t=10^−8 the reference deficit is 1.6230318723e−16 bits. A finite-weight or geometric bound is stronger than merely counting accessible dimensions.

(b) A reversible unitary (rotate u toward v by theta, fix the common directions) produces the identical support with zero reference-entanglement loss and perfect inverse recovery. Thus no universal geometry tax exists for arbitrary quantum dynamics. This control does not claim the rotation is a native interaction.

(c) The very same weak branch can INCREASE reference entanglement for a nonmaximally entangled prior: choose logical populations proportional to (1/h,1,...,1) along the filter axes. The resulting conditional spectrum is uniform. Any one-path entropy arrow is false without a stated averaging/accessibility restriction. Global unitary dilation preserves all quantum information, and retaining/controlling the coherent records can reverse the evolution in principle.

(d) PR358/359 and the coherent dark-herald work demonstrate conditional new responses and recovery from coherent histories. They do not supply the interaction or exclude identity/idle. The present tradeoff does not make those premises automatic. No entropy monotone can be promoted to a fundamental arrow solely by counting externally prescribed occurrences. Need an inherited law that changes which observables/operations are physically accessible, and proof of a strict nonreturn or statistically justified macroscopic irreversibility under the *derived* accessibility restriction. Avoid assuming global information destruction, physical clock, unavailable reference, or mandatory dephasing.

## 6. Evidence and established science

Local execution used exact original weak_ray.py Git blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, checked before import. Geometry test: 1,800 distinct weak-filter cases (d3–7, all proper r>=2, complex frames incl. actual PR348 loss-plane gauge), 3,600 original branch updates including entropy-increasing controls, 36 near-sharp fixed-angle inverse-parameter controls, six tiny-cost openings, 45 Haar integrals and explicit finite-design purification/dephasing accounting. Maximum comparison residual 1.611625e−7 at extreme near-sharp inverse-parameter check (declared 2e−7 tolerance for those controls; ordinary 2e−9). Directional audit: 1,680 rank/opening/bound cases, 27 sharp-limit cases, max residual 2.862e−12. Rank gain at tiny t is exact analytically; numerical evidence uses floating point plus high-precision entropy evaluation. Neither execution is a laboratory experiment, a full original upstream writer replay, or independent scientific review.

Archive audit.tar.xz.b64 decodes with base64 -d audit.tar.xz.b64 > audit.tar.xz; SHA256 f40bd589787ff812c1f928f0e3ccba3aaf69dae2cc7984ca3e8d8c1ddbc720e0. Extract tar -xJf audit.tar.xz; run OPENBLAS_NUM_THREADS=1 python audit.py and OPENBLAS_NUM_THREADS=1 python directional.py beside pinned weak_ray.py. Executed blobs: audit.py 77e921e869f2de63e603f94b77853943b9c501b7; result.json bf50f7454eb7cf80ea3a63fc20f0e6a232495e89; directional.py 20f32c3380b38ec0bc9af6d2cf5ae9934a94e35b; directional.json ebb6d0bc277c65176068f17b9a613b5f47be7c4b. Exact readback of archive required before claiming complete repository custody.

Relevant established results: [Vidal, Entanglement monotones (2000)](https://arxiv.org/abs/quant-ph/9807077); [Kretschmann, Schlingemann, Werner, Information-Disturbance Tradeoff (2008)](https://arxiv.org/abs/quant-ph/0605009); [Baumgratz, Cramer, Plenio, Quantifying Coherence (2014)](https://doi.org/10.1103/PhysRevLett.113.140401). The model-specific directional and geometric bounds are the contribution tested here; no literature priority or universal novelty assertion.

## 7. Next falsifier

Find whether a same-occurrence native operation physically restricts future access to the complementary coherence such that a nontrivial geometry/weight bound survives and the lost accessibility cannot be recovered by any inherited continuation. Retain full coherent custody as positive control, and a reversible equal-geometry control as falsifier. Compare the original graph/process operations and actual source/receiver accessibility rather than supplying a trace, reset, or new measurement solely to make entropy increase. The working hypothesis is not revised here. Native bridge NOT_DERIVED. No independent review, CI, merge, physical law, or Gemini retry.
