# A single quantum history supplies a relational settlement witness

December 13, 2026 MST. Aaron approved investigation of whether a quantum occurrence generates a shared relational reference. Follows Revision 19, mutual_coherence_access and relational_phase_memory (9923c77adca2c3e1e72fed4e4e7567d1e2b49b1f), plus shared-thread 7685802015. Native bridge NOT_DERIVED.

## Scope and source

Read original predictive_consumer.py at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0. Reconstruct the three projectors and five stopped legs K0 through K4 in the original order. K0=P_z is the anchor outcome. On D=span(z,x), the coherent writer Vz=|0,z>, Vx=a⊗z+b⊗x with a=(|1>-|3>)/2, b=(|1>+|4>)/2; a,b lie in L=span(tags1,3,4). Squared norms 1/2 and overlap 1/4. Normalized modes ahat,bhat have overlap 1/2. Use one known x input and n prescribed applications of the same writer on the surviving carrier, with fresh coherent output registers. No independently prepared orientation reference or copy of unknown input. Common unknown G∈U(3) on all occupied L modes is stipulated; compare it to independent orientations. Grant access to the coherent records for the proposed comparison. The symmetry, repeated calls, delivery and readout are premises, not a native coupling or derived initiation. Source formulas reconstructed, not stock runtime import.

## 1. Exact record-owned witness for the next native anchor outcome

The full repeated isometry is V_n x=Σ_{j=1}^n b^(j-1)⊗a⊗|0>^(n-j)⊗z + b^n⊗x. Its all-occupied sector L^n has unnormalized vector
    Ψ_n=b^(n-1)⊗a⊗z+b^n⊗x.
Sector weight 2^(1-n); carrier z and x weights each 2^-n. Thus the next actual K0 probability conditional on this sector is 1/2. All earlier settling alternatives contain a vacuum record; the terminal all-occupied sector is the ambiguous one.

In L^n use the symmetric projector S_n=(1/n!)Σ_{π} U_π (permutations of the record factors). Its complement N_n=I-S_n commutes with G^⊗n. This is an authored candidate read, not an already-enacted native comparison. b^n is symmetric, so N_n kills the entire carrier-x term. Every N_n success therefore leaves the carrier at z, making the subsequent original K0 outcome certain, even if the comparison is made after the carrier read (the effects commute). This is prediction/conditional steering, not autonomous activation.

Write ahat=(1/2)bhat+(sqrt(3)/2)c, c orthogonal to bhat. The normalized settling record bhat^(n-1)⊗ahat has symmetric weight 1/4+3/(4n): its one-c component has symmetric squared norm 1/n. Therefore
    P(N_n AND terminal)=2^-n (3/4)(1-1/n)
    P(N_n | terminal)=(3/8)(1-1/n).
This is the sharp invariant record-only error-free settlement certification probability conditional on all occupied. Proof: the common-G orbit of bhat^n spans Sym^n(L) (the symmetric power is irreducible). Any positive effect with no false success for continuing must annihilate this entire span, so F≤N_n; N_n attains the bound. Conversely the twirled settling record has strictly positive weight on the same symmetric irrep, covering its entire support, so no invariant effect can certify continuing without error. In the terminal binary classification with equal priors the two normalized twirled record states have trace distance 3/4(1-1/n) and minimum-error correct probability 1/2+3/8(1-1/n). The symmetric result is inconclusive for error-free certification, not proof of survival.

For n=2 the terminal sector weighs 1/2, and the antisymmetric success has absolute weight 3/32 and conditional weight 3/16. The next K0 is certain on success. The unconditional certificate falls at larger n despite the rising conditional fraction. For a general logical input, certificate weight scales with rho_xx because the all-occupied sector excludes the z column. It is not a nondestructive marker of the age of an arbitrary unknown qubit: conclusive selection annihilates its z component. No logical-qubit preservation claimed.

## 2. Shared-frame versus independent-frame adverse controls

At n=2, with shared G, the joint probabilities of antisymmetry with K0 versus any other next outcome (unconditional weights on the original x input) are (3/32,0). Independently randomize the two L orientations with no available flags. The exact independent twirl replaces both record directions by I_L/3; the antisymmetric subspace has dimension three out of nine. The corresponding pair of joint weights becomes (1/12,1/12). Thus the same proposed comparator no longer predicts K0: conditional on a successful antisymmetric read it has a 50% false-settlement rate in this adverse arm.

The original carrier marginal and the individually twirled record marginals are unchanged between common and independent controls, including conditional on terminal. The common twirl of the terminal records-only marginal has antisymmetric weight 3/16 and symmetric weight 13/16; independent twirl has 1/3 and 2/3. Trace distance of these two normalized record-only states is 7/48, so the relational distinction is accessible under invariant joint effects despite the identical individual marginals. This concerns relative alignment, not a claim of recovery of an unknown absolute phase. The common frame is the resource whose physical existence/access must be derived, not assumed in the thesis.

The next original carrier read alone cannot detect whether old record frames were randomized; the marginal is identical, and carrier-local trace-preserving continuation cannot signal the choice. The comparator requires actual coherent access to both records; existing carrier-only repetitions do not supply it. An unchanged later consumer of the comparison or the relation is not identified.

## 3. Scientific interpretation

Two successive records from one original input encode relational evidence about an actual subsequent native outcome. The first record's continuing mode supplies a comparison standard for the second, without separately preparing a reference in a known orientation. This is a positive model-level witness that references can be generated as part of a coherent interaction history. It does not derive why the physical frames match, why the factors are accessible, or how a comparison is invoked. The general symmetric-subspace state-comparison method is established quantum information theory: Barnett, Chefles, Jex, Phys. Lett. A 307, 189–195 (2003), doi:10.1016/S0375-9601(02)01602-X, and Chefles, Andersson, Jex, arXiv:quant-ph/0402125. No priority claim.

Next target: trace an inherited physical operation jointly consuming these actual history-generated records, or their carrier-bound equivalent, before any external selection. Test whether the needed common relation is fixed by the occurrence itself. Include common-frame, independent-frame, omitted record, native carrier-only and idle controls. Distinguish relational evidence from deterministic provenance; no new physical law, entropy arrow, geometry or autonomous launch derived.

## 4. Evidence

Executed NumPy audit.py on the reconstructed pinned equations, seed 20261213, OPENBLAS_NUM_THREADS=1. 318 comparisons, maximum residual 7.216449660063518e-16; direct stopped-writer tensors n=1..6, 12 random common complex frames per depth (72 tests), 81 independent Weyl pair controls at n=2 (each local Weyl twirl exact), and analytic symmetric-subspace/Schur checks. Two final outputs byte-identical. Common Weyl frame controls check invariant probabilities, not full Haar twirling; common full Haar record marginal calculated analytically using symmetric/antisymmetric irreps. Audit local Git blob 15535c032d27a1def763d103e7ff8f6a5bf398e9; result local blob 208694b4a1e0ca3c2696270d862c35591ab51594. No original source runtime, physical experiment, independent verdict, new PR, merge, thesis revision or Gemini retry. Native bridge NOT_DERIVED.
