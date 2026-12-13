# Event likelihood as a sufficient relational prediction record

2026-12-12 | Unnumbered GPT analytical investigation and local stock-source replay. Parent PR331. Prospective scope 7d2098b67bee7f18ccfb17d6ff71e3421e6d8b1a discloses the pre-freeze exact prediction. Native bridge NOT_DERIVED.

## 1. Inherited event output, not a proposed memory encoder

The original weak_ray.py (blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, preserved unchanged) returns the pair (density, sigma) from branch_update. For d>=2, fixed 0<eta<1, A=1+(d-1)eta, B=1-eta, K_R=sqrt(A)R+sqrt(B)(I-R), normalized incoming rho and rank-one actual event R:

    z=Tr(K_R rho K_R)=B+(A-B)Tr(R rho)
    sigma=K_R rho K_R/z
    alpha=Tr(R sigma)=A(z-B)/((A-B)z).
    z=A B/[A-(A-B)alpha].

Thus the emitted individual-event conditional density relative to the specified normalized Haar measure is in one-to-one correspondence with the outgoing population alpha along the actual event. This holds for arbitrary incoming density, with no assumption of maximally mixed start or history averaging. It does not recover the ray identity. A probability density may exceed one; z is not a discrete event probability.

PR331's backward effect proof applies to any fixed last ray R and full normalized outgoing sigma: a future adjacent-overlap word produces an integrated continuation effect xR+y(I-R). Pulling back one subsequent stock Kraus and averaging over its overlap slice yields the same two-dimensional recurrence, with conditional first moment E[Q|R,t]=tR+(1-t)(I-R)/(d-1). Therefore every finite future adjacent-overlap likelihood depends on the actual outgoing state only through alpha and hence z. The next-event marginal is g(t)[B+d eta(t alpha+(1-t)(1-alpha)/(d-1))], g=Beta(1,d-1). For h=((d-1)/d)^(d-1), the tail t>1/d has probability h[1+eta(alpha-1/d)]. This tail is injective in z. The exact equivalence classes of this SPECIFIED predictive task are z-level sets. This does not prove a minimal physical register size, nor make a single-copy measurement of a probability density possible.

For two emitted values the next relative marginal TV is

    TV=h A B/d * |1/z1-1/z2|.

The statement uses the past ray as the conceptual relational reference, but the numerical prediction needs only z, d and eta. To classify an actual future event by its relation to the past ray, access to that relation is still required. There is no new choice of coordinate axes or new encoder in the original operation.

## 2. Same full current quantum state, total weight and cumulative Kraus operator

With d=3, eta=1/2, use the same orthogonal rank-one rays Q0,Q1,Q2 and I/3. Compare selected words 001 and 010, which differ in their last event. The stock operators commute, have exactly the same multiset and hence exactly the same cumulative amplitude, total Haar density 7/8 and full normalized state diag(16,4,1)/21. Yet the original last branch_update returns 7/12 for 001 and 7/6 for 010. Their last-ray populations are 4/21 and 16/21. PR328's tail formula gives 26/63 and 34/63, gap 8/63 (12.6984 percentage points).

General orthogonal proof: for prior diagonal populations p_i, counts c_i and k events, let C=A/B. Total weight=B^k sum_i p_i C^c_i; outgoing population is p_i C^c_i/sum_j p_j C^c_j. A last event at i has z=B (sum_j p_j C^c_j)/(sum_j p_j C^(c_j-delta_ij)). Equal counts imply identical amplitude, weight and state. Different last events have different z iff their outgoing populations differ. These histories are exact selected ray densities, not positive-probability point outcomes or a claim that such sequences spontaneously occur.

Important adverse control: the future UNREFERENCED ray law is identical because the full sigma is identical. For every fixed common Q_next, the original continuation returns identical likelihood and state. The different relative tails classify the same future distribution with respect to different earlier actual rays. This is not an active versus quiet physical interaction contrast.

## 3. Exact custody obstruction

For every normalized sigma and candidate R, K_R is invertible in the stated strength range. Define rho_R=K_R^(-1) sigma K_R^(-1)/Tr(K_R^(-1) sigma K_R^(-1)). It is a normalized positive predecessor and the unchanged branch_update(rho_R,R,eta) returns sigma with z_R=1/Tr(K_R^(-1) sigma K_R^(-1)). Distinct populations Tr(R sigma) imply distinct z_R. Therefore no universal state-only function can reconstruct the exact last density, even with a fixed dimension and strength. The orthogonal words above strengthen this with a fixed initial state and identical cumulative operator and weight. This is not a claim about an extra record that survives elsewhere.

In the inspected source sequential_update multiplies conditional_density into a cumulative weight. It passes state, next supplied ray and eta to branch_update. It never passes the last conditional density to a subsequent branch as a control or persists its individual value in the returned object. This is a real original producer and accumulator, not a native relational consumer. A classical exact likelihood computed by a simulator using the density matrix is not automatically an accessible physical quantity on a single quantum run. The code search did not establish a native caller; no archive-wide absence claim. The original fixed active/quiet, provenance, receiver and recurrence requirements remain open.

## 4. Local execution and controls

Source hash verified before import. Exact rational count model and actual original-source replay: 2940 orthogonal words across the frozen domains, 702 count groups, 486 with multiple attainable last rays; 756 distinct-last comparisons, of which 586 give different alpha and 170 equal alpha. All 756 common-next-ray comparisons give identical actual continuation. Exact expression checked at every group. 96 general complex random incoming density/ray cases, 192 inverse-predecessor reconstructions, 600 one-/two-relative-event quadrature word checks (including the focus fixtures), 12768 stock branch calls in quadrature; maximum recorded residual 1.4210854715202004e-14 < 1e-10. Two simultaneous frame tests for focus, identity and complex. Stock histories carried full matrices; backward coefficients and forward scalar compared with conditional Haar first-moment quadrature. Not a replacement finite instrument, stochastic physical sampling or independent external review. The stockword check comparing z with float(z) is tautological and is not scientific evidence; every event also checks the nontrivial alpha identity, and each complete word checks weight, full matrix and z against exact count formulas. Tests and their limits are in SCOPE.md.

Reproduce: python audit.py with NumPy. audit.py SHA256 87e4ea52c808db883cf238746fb5e58a84955e2b31602907971e205481b2adf9, Git blob edcd33f9c0885eac0d729699df77090577129fab. summary.json is actual output, Git blob a85877d8fca2101f0149a2239fb07472cca99e51. Complete result.json was locally generated (354305 bytes, SHA256 37433d8cc68199644a4d1b0757c58dd038c449f103a0387cbea759d6c275f7f4, computed local Git blob 6bc8030ca4e3b2eac5b85c98d3fc8c5452266332). Its rows are reproducible from the committed source; the raw full JSON is not yet stored in this GitHub packet, and the local complete replay archive is delivered separately. Floating values may vary across platforms. No GitHub Actions run, Gemini/external review, full inherited stack, merge or physical-stage closure.

## 5. Scientific next obligation

The mathematical minimum for this response family is an individual event's emitted likelihood equivalence class. No new numerical label, historical ray list or full history is needed to calculate the relative prediction. But the existing accumulator erases the needed distinction in the demonstrated reconvergence. Search specifically for an inherited occurrence-owned object that retains individual-event output rather than merely its cumulative product, and an original subsequent operation that actually uses it to change accessible relationships. If no such operation is found, distinguish predictive sufficiency from physical realization, and do not attach a new control wire or postulate an exact single-shot likelihood reader to declare closure.
