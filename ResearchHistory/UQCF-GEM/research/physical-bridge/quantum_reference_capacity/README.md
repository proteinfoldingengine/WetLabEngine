# Quantum reference capacity for the inherited weak-event relative response

2026-12-12. GPT independent author analysis and local bounded replay. Follow-up to PR333. Scope frozen at 55e598f36ef02c54739f944065d14666e205919d, pre-freeze derivations disclosed. Native bridge NOT_DERIVED. No claim of mathematical priority, physical realization, external review, CI, certification or merge.

## 1. What is being tested

PR333 identifies the conditional Haar density emitted by the actual stock weak branch as sufficient for adjacent-event predictive statistics, but current-state recurrence does not consume it. Earlier PR225 archive BRANCH_WEIGHT_ACCESS.md already established branch-local scale blindness and the distinction between coherent reference and exact one-copy weight readout. Here we do not seek exact measurement of a likelihood. Instead, can a fixed quantum measurement reproduce the specific relative response probability, with an unknown physical reference, without measuring the reference orientation or reconstructing the history?

Let H=C^d, d>=2, eta in [0,1], R=|r><r| the supplied last-event ray, sigma the current density operator, alpha=Tr(R sigma). The inherited next Haar ray Q has effect (1-eta)I+d eta Q. Its relative overlap t=Tr(RQ) has density, with respect to normalized Beta(1,d-1) measure dg(t),

    w_alpha(t)=1-eta+d eta[t alpha+(1-t)(1-alpha)/(d-1)].

With h=((d-1)/d)^(d-1), the tail response p(alpha)=Pr(t>1/d)=h[1+eta(alpha-1/d)].

Resource model: ONE current carrier sigma and m independent pure reference tokens R^tensor m, in a supplied tensor decomposition with an accessible joint reader. All rays and carrier states are eligible. The reader must be a fixed POVM, independent of the unknown R and sigma, reproducing the response for every such input. These supplied reference copies, coupling and joint measurement are not derived or inherited by this benchmark. Copying an unknown ray is not assumed possible. Reproducing a probability distribution is weaker than reproducing the actual next ray, post-measurement state, successive full quantum dynamics or a native physical event.

## 2. General necessary and sufficient response theorem

For m>=1, let V=Sym^m(H) tensor H and S be the orthogonal projection onto Sym^(m+1)(H) within V; W=I_V-S. On R^tensor m tensor sigma,

    Tr(S (R^tensor m tensor sigma))=(1+m alpha)/(m+1).

Indeed the symmetrizer is the average of permutations, and on vectors with symmetric first m factors it reduces in expectation to the average of identity and the m exchanges of the last factor with a reference factor.

Any desired affine response p(alpha)=p0+(p1-p0)alpha can therefore be realized by E=e_plus S+e_minus W, where e_plus=p1 and e_minus=((m+1)p0-p1)/m, provided both are in [0,1]. Arbitrary behavior outside the supplied reference-symmetric support is irrelevant.

Necessity does NOT assume the reader is covariant. Average its universal response over normalized Haar rays. Let D_k=binomial(d+k-1,k). The averaged parallel input (sigma=R) is S/D_(m+1). The averaged orthogonal input (sigma=(I-R)/(d-1)) is (I_V/D_m - S/D_(m+1))/(d-1), by the Haar pure-state moment on Sym^k. The latter puts weight 1/(m+1) in S and m/(m+1) in W, uniformly within each sector. This follows from D_(m+1)/D_m=(d+m)/(m+1). Positivity of the effect and its complement forces its sector-averaged probabilities to lie in [0,1]; solving the two response equations yields the same e_plus and e_minus. Hence the criterion is sharp for ALL fixed POVMs on the declared resource, not just symmetric measurements. For a full probability measure apply this argument to every measurable set; both forced sector measures must be nonnegative and normalized. The constructive S/W measurement followed by a sector-conditioned output distribution attains the criterion. These are standard symmetrization facts applied to the inherited law, not a new general overlap-measurement claim.

## 3. Sharp copy requirements

Binary threshold t>1/d: e_plus=h[1+eta(1-1/d)], e_minus=h[1-eta/d-eta/m]. The upper bounds are automatic on eta in [0,1], since p1 is an actual probability and e_minus<=p0. Thus EXACT iff eta<=dm/(d+m). For eta>0 the minimum number of pure reference copies is ceil(d eta/(d-eta)); zero copies fail because for fixed nonscalar sigma the target depends on R.

Full overlap distribution: with respect to dg, the two forced sector densities are

    w_plus(t)=1-eta+d eta t,
    w_minus(t)=w_0(t)-(w_1(t)-w_0(t))/m.

Both integrate to 1 because E_g[t]=1/d. w_minus is affine with minimum at t=1, where it equals 1-eta-d eta/m. Thus EXACT iff eta<=m/(m+d), and for 0<eta<1 minimum m=ceil(d eta/(1-eta)). At eta=1 there is no finite m; negativity occurs on a positive-measure interior interval near t=1, not merely a zero-measure endpoint. At eta=0 both tasks require no reference. No infinite-copy construction is claimed here.

Focus d=3 eta=1/2: one pure token suffices for the binary response (e_plus=16/27, e_minus=4/27); full marginal requires three. The PR333 collision 001/010 has identical carrier diag(16,4,1)/21 but distinct last rays Q1/Q0. The same fixed symmetric/antisymmetric POVM on token+carrier yields exactly 26/63 vs 34/63 (gap 8/63), without z, a named coordinate orientation, or historical word as an input to the reader. The token is supplied, and the underlying absolute future event distribution of the common carrier remains identical.

## 4. Mixed-token limitation

Suppose one token is independently prepared as omega_R=(1-s)I/d+sR, s>0. The original branch_update on I/d yields exactly this normalized state at strength s when R is its supplied outcome. It does not independently produce a second reference carrier alongside sigma.

For a universal response linear in alpha, average over R: the response on I/d tensor sigma is the alpha=1/d value. Linearity in omega_R forces the pure-token response to have the same offset there but slope divided by s. Applying the theorem at m=1 with effective eta'=eta/s gives the exact criteria eta/s<=d/(d+1) (tail) and eta/s<=1/(d+1) (full marginal). This follows even if the formal effective eta exceeds 1, because the lower sector coefficient becomes negative. For d=3 s=1/2, the target strength cannot exceed 3/8 for the tail and 1/8 for the full marginal. A same-strength mixed token fails both exact tasks; it can support weaker relational statistics. This does not show every mixed or correlated memory architecture fails. In particular, a joint correlated writer is not covered by this product-input theorem.

## 5. Actual source and computation

Pinned original weak_ray.py blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, source SHA256 03d310051ddcfd9dcfca9ac2ab33ac775c948bd8ccc03bce49b7cb3217d51197; verified before import. Original branch_update used for conditional first-moment quadrature of the inherited next-law density and for independently prepared mixed tokens. New diagnostic code constructs permutation symmetrizers (not an original reader) and compares their full matrix expectations to the inherited law. Executed exact rational grid 392 cases (377 admit tail; 192 admit full law), 191 additional boundary cases (some binary thresholds exceed 1 and are outside the declared domain), 144 full-matrix preparations, 116 explicit negative-sector controls, 112 mixed-token rational cases, 48 mixed-token stock preparations, 1776 original branch calls. Four focus checks across identity and simultaneous complex frame. The 304 full-law interior-negative and 26 binary-negative counts include exact grid, threshold and matrix parameter checks; they are not independent counts of experiments. 1238 eigenvalue-density normalization checks also aggregate these calls. Max residual 2.220446049250313e-15. Reproduce with Python and NumPy: python audit.py. Actual output result.json SHA256 7b5b86406cc3a51c268f97c9cabeaaf4c9745ea4a61052e12962ebd0a4f1c4a2. Executed audit.py SHA256 af65198461f54b1003ab3fc2bda9158aa381e0a56a17baae33597112e786d6a9. Summary counts and focus are the actual retained output; no per-case raw matrix archive was generated. Floating residuals may vary across platforms.

Source inspection at original PR225 pin 33710b92f7d89e6bdc73c31d49f0fe50c6010c38: weak_ray.py emits (density,sigma); record_dilation.py (2b722dc944b0c36361265fcdc6e37bc2d841067b) stacks supplied Kraus maps and reads a supplied pointer basis; event_geometry.py (c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f) computes overlaps and transport from supplied ray projectors; branch_weight_access.py (d1b46ee89d6319690190a765bac222d4d7f02bda) gives scale controls and coherent overlap, not a native token writer; shift_history.py (f18caabac70571a0b8d410c96c0daccccd78b5ae) provides an explicitly supplied power dilation/record slots; carrier_succession.py (cb16883e459987cd47a10f3f36f1d896e5f70883) supplies a ladder and conditional weights; closed_process_selection.py (f2228278b43e7d174322e82135d899fe49fdd315) enumerates supplied histories. No inspected chain generates the independent last-ray tokens and invokes the fixed collective reader. This is bounded source inspection, not an archive-wide absence theorem.

## 6. Relation to the thesis and exact next obligation

A useful quantum record need not deliver an exact classical likelihood or history label. A relative response can be reproduced by one supplied pure reference for the focus task, but weak same-strength product reference fails. This quantifies the difference between statistical sufficiency and the resource required to implement it physically. The actual quantum record producer, joint interaction, participant factorization, accepted occurrence, recurrence and reader are still supplied or missing. No native active/quiet pass. Next test: find an inherited occurrence-owned quantum output carrying the required relative resource and an unchanged joint consumer; consider correlated memory rather than cloning a pure unknown ray or postulating an exact scalar reader. The benchmark does not license adding the symmetrizer as a native law. No claim that it produces a separate receiver, dictates whether interaction occurs, or derives geometry.

Literature context: Fanizza et al., Beyond the Swap Test, Phys Rev Lett 124 060503 (2020), https://doi.org/10.1103/PhysRevLett.124.060503; Barnett, Chefles, Jex, Comparison of two unknown pure quantum states, https://arxiv.org/abs/quant-ph/0202087. These motivate collective relative measurements; the exact resource thresholds above are derived for the specific inherited response family.
