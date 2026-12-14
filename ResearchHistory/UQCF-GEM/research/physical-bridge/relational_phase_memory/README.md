# Relational phase memory: prefix accessibility and correlated-phase recovery

December 13, 2026 MST. Aaron-approved continuation of the mechanics of information in quantum coherence, revision 19, mutual_coherence_access (adbe610cf480164a839e8edff2b46e6980fc5a67), and the first-missing-record frontier (601dd876fe30336300d11df332edc89bcb05daca). Native bridge NOT_DERIVED. Standard quantum reference-frame and trace-distance results are used; no priority claim.

## 1. Actual source and model

Read the original predictive_consumer.py at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0. Reconstruct the original three projectors and five stopped legs. On quiet D=span(z,x), the coherent writer V sends
    Vz=|0>⊗z,
    Vx=a⊗z+b⊗x,
where a=(|1>-|3>)/2, b=(|1>+|4>)/2, L=span(tags1,3,4), squared norms 1/2 and inner product 1/4. Under n prescribed repetitions with a new coherent outcome factor at each call,
    Z_n=|0>^⊗n,
    V_n z=Z_n⊗z,
    V_n x=Σ_{j=1}^n b^⊗(j-1)⊗a⊗|0>^⊗(n-j)⊗z + b^⊗n⊗x.
These repetitions, fresh record slots, preparation and later readout/access are supplied. No derivation of time or native invocation.

Prepare the two logical carriers in (|x,z>+exp(iφ)|z,x>)/sqrt(2); compare φ and φ+δ. Apply unchanged V_n,V_m on the respective carriers, keeping global coherence. Neither initial carrier nor either entire local output history reveals the relative phase by itself: their reduced densities are identical under both hypotheses. These are two coherent alternatives of one joint preparation, not cloned unknown states. The invariant readout comparison grants a common unknown G in U(3) on every available L record mode (tags0,2 fixed), with effects commuting with that common action. This is a stipulated accessible effect family. The complete coherent global states have trace distance |sin(δ/2)|.

## 2. First-gap and common-frame exact access rule

For any access mask on one history, partial trace of the cross term |V_n x><V_n z| contracts all hidden factors against the vacuum column. Let k be its longest initial contiguous accessible record prefix. If any record is missing, all terms of occupation degree j>k vanish exactly: they carry a nonvacuum label at the first inaccessible record. If the final carrier is omitted, the remaining terms all carry anchor z on that carrier, and the resulting retained record ket has orthogonal occupied-prefix components f_j=b^⊗(j-1)⊗a with later accessible slots in vacuum. Their squared norms are 2^-j for j=1..k; accessible records after the gap cannot increase the contrast. Including the final carrier after a gap does not change this cross term (the surviving components already have carrier z). If no record is missing and the carrier is also available, the final degree-n component includes the additional b^⊗n⊗x and its squared norm becomes 2^(1-n). The total cross-ket norm is then one.

Let k,l be the two accessible prefix lengths with both final carriers omitted. The difference of the two reduced densities has only cross-history blocks and their adjoints. Before a frame restriction the exact trace distance is |sin(δ/2)| sqrt((1-2^-k)(1-2^-l)). Common central U(1) averaging removes all j≠h cross terms because their total occupied-record degrees differ. For j=h the occupied-pattern subspaces of the left and right histories are equivalent U(3) modules, and the two vectors are identical under the canonical matching of occupied slots; remaining accessible slots are vacuum. Their cross operator becomes a positive density multiplied by a pattern-transfer isometry, with trace norm 2^-j. The common U(3) twirl cannot further reduce this norm: a Hermitian contraction formed by the phase-aligned swap between the two equal-degree patterns commutes with every common G and attains that upper bound. The corresponding binary effect (I+contraction)/2 is the mathematical optimal read, not a demonstrated native coupling. For general δ its phase convention is supplied; for opposite phases the real matching swap suffices.

Thus
    D_common(k,l,δ)=|sin(δ/2)| Σ_{j=1}^{min(k,l)}2^-j
                  =|sin(δ/2)|(1-2^-min(k,l)).
With matched complete n histories AND both final carriers, the same sector identification works for the last degree including its x carrier term; summing all sector weights gives the full |sin(δ/2)|. Independent unknown central phases on the two paths instead kill every cross block, including same-degree ones, even with complete carrier and record access under that independent symmetry. The central U(1) and full common U(3) twirls are distinct operations; equality of their optimal contrasts here follows from the explicit invariant witness, not assumed in general.

## 3. A measurable distinction between irreversible access loss and correlated phase noise

Keep the record-only prefixes; set q=min(k,l). As a supplied phase-noise model, multiply each L record component of history A by exp(iθ_A,t) and each of B by exp(iθ_B,t), leaving vacuum and carriers fixed. The classical random phases may be correlated across slots and histories, but are sampled independently of the unknown common record frame and no noise flag is supplied to the reader. Define
    γ_j=E exp(i Σ_{t=1}^j (θ_A,t-θ_B,t)).
By the preceding matching-degree proof the exact invariant phase contrast after the noise average is
    D_common_noise=|sin(δ/2)| Σ_{j=1}^q 2^-j |γ_j|.
The phase-aligned swap attains it with known coefficients; for the real nonnegative sign examples below it requires no varying complex read orientation. This is a phase-specific diagnostic, not quantum-state fidelity, entanglement, or a universal coherence monotone.

Controls:
- Identical random phase on paired slots cancels in γ_j, even if every marginal phase is completely unknown. No loss of this relative-phase contrast.
- Independent relative phase increments with E exp(i(θ_A,t-θ_B,t))=γ give γ_j=γ^j. For opposite phases the exact result is (|γ|/2)(1-(|γ|/2)^q)/(1-|γ|/2). With independent fair random ±1 signs it is zero at every depth.
- A SINGLE hidden fair sign repeated at every slot on A relative to B gives γ_j=0 for odd j, 1 for even j. The first-record contrast is zero but two-record access gives 1/4. At q=4 the contrast is 5/16, and q→∞ gives 1/3. This is a correlated-phase cancellation, not a reversal of an earlier physically destroyed record; the same first record must remain in the granted joint prefix. It is not an asserted native source of correlated noise.
- If the first coherent record on either history is excluded from all later permitted reads, every cross-history phase component vanishes under the unchanged writer with no recontact. Extra suffix records and both carriers do not help. Unlike the correlated-noise example, extending the same restricted suffix access never reveals the relative phase. No actual physical exclusion is derived.

The independent-noise and shared-sign controls have identical single-slot phase statistics. Their different joint distinguishability demonstrates that single-slot coherence measurements cannot determine what can be read from longer coherent records. The correlations of the phase perturbations matter. This is standard correlated-noise/relational-information logic applied to the inherited geometric record weights.

## 4. Implication and next experiment

The operational diagnostic must distinguish (a) an inaccessible local phase, (b) a joint phase that survives in a shared reference sector, (c) higher-order phase memory that cancels correlated noise, and (d) an actual record-access exclusion. The same globally coherent preparation and fixed writer are used across access arms. Noise arms instead specify different reduced states via supplied phase randomization, potentially purified outside the accessed domain.

A precise next target is to derive whether the inherited physical occurrence itself supplies a common relational reference or a persistent access exclusion, and whether the unmodified next consumer actually reads a surviving joint contrast without granting the pattern swap, new record delivery, or a scheduled repeat. Compare the actual source path with independent-frame, common-frame, first-gap and correlated-sign controls. The capacity and phase diagnostics do not establish participant selection, autonomous invocation, a physical entropy law, emergent geometry or time. Native bridge NOT_DERIVED.

Literature: Bartlett/Rudolph/Spekkens, Rev. Mod. Phys. 79, 555 (2007), doi:10.1103/RevModPhys.79.555; Gour/Spekkens, New J. Phys. 10, 033023 (2008), doi:10.1088/1367-2630/10/3/033023. Reference-frame twirling is established, not a new physical principle.

## 5. Executed evidence and limits

Local NumPy audit.py, deterministic seed 20261213: 1715 numerical comparisons, max residual 1.887379141862766e-15; 124 explicit access partitions through five writer calls (all masks with/without carrier), 24 common complex frames across 144 matched-prefix pairs, 45 compact exact roots-of-unity central-twirl controls, 40 enumerated independent sign-strength controls through eight slots, and five complete paired-history controls. The analytic proof extends to arbitrary finite depth. The numerical common-frame tests check the invariant exchange witness; they are not a full nonabelian Haar integration. Two final executions give identical JSON, including after removal of an unreachable scratch expression. Reconstructed original projector equations; no byte-verified stock runtime import, new native caller, physical experiment, independent review or CI.

Run OPENBLAS_NUM_THREADS=1 python audit.py. Local Git blobs audit 3c3a1be816037e9e47cf7b5b05b02cc9ee7076b7, result 1a410eea4d5c13014959b36dfba24a17a805c6a2. Local SHA256 audit 64feb9ee969ce594f3826a8bc940c6d9df0a7660ac400be5e4693c941b6d6501, result f017a19a0f3b4debbd4a860d634d49620a565aa11811f58320ae86595cfdbca4. No new PR, merge, thesis change or independent verdict.
