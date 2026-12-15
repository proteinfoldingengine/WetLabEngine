# Phase-invariant support distinction in the weak writer

December 14, 2026. Aaron-approved investigation of whether occurrences establish subsequent possibilities. Conditional mathematical result; independent review pending; native bridge NOT_DERIVED.

## Sources and assumptions

Pinned [original weak writer and ray-token identity](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9; [weak-ray Kraus rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65; [sharp-face constructor](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c.

Build on the [full-pointer matched-dephasing no-go](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7717459955), [unresolved versus resolved weak range test](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7718132214), and [Grok v149 shared-lift scope correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7718346149). This is a **different operation comparison** from carrier dephasing. No claim that the original full-support carrier controls have acquired a strict trigger.

INHERITED: nine weak-writer slot matrices M_a in the pinned Hermitian chart, eta=1/2, the normalized native ray token v_q, Kraus K_q, Haar ray law. SUPPLIED: accessible record and carrier, identification of the slot labels and coordinate rays, whether the ray is resolved, joint measurement and its invocation. Unknown independent diagonal phase choices on these identified slots and rays are allowed. Arbitrary independent frame rotations/mixing of unidentified slots are NOT allowed. No future target, phase-lift alignment, calibrated feedback rotation or desired trajectory is used.

## 1. Largest zero-false effect in the independently phase-invariant algebra

Let V=stack_a M_a be the 27 by 3 weak writer isometry. A previous result used Q=I-VV†, which depends on coherent inter-slot phase access. Instead form Z directly from the zero output rows of the writer matrices:

    Z = sum_{(a,l): <l|M_a=0} |a><a| tensor |l><l|.

In the pinned chart, index order 0..8 with carrier z,x,u=0,1,2, the seven pairs are

    (1,2),(3,2),(4,2),(5,1),(6,1),(7,0),(8,0).

Z is a rank-seven projector, ZV=0 and QZ=Z. It remains dark under every independent diagonal rephasing on the record slots and carrier rays. The record-pinched range has rank 20, with support complement Z. For a proof of maximality, an effect commuting with all independent diagonal phases on record and carrier is diagonal in their product chart. To have zero probability on all writer inputs, every diagonal coefficient on a nonzero output row must vanish (all terms are nonnegative). Hence every such effect is <= Z. This statement concerns the specified phase-invariant effect algebra and universal intact-writer quietness, not an arbitrary single reached input.

The comparison can be implemented as a binary coarse joint projector, for example by supplying P=I-Z at strength 1 to the inherited minimal_face_path constructor. Its two Kraus operators are P and Z; it leaves every intact writer output unchanged, even with a reference. Alternatively, resolved local basis readouts followed by the fixed compatibility check recover the outcome probabilities, but generally disturb the coherent output. These are possible implementations, not discovered native calls. The seven exclusions are derived from writer support and not fitted to the desired response.

## 2. Resolution opens a new possibility without a shared phase lift

For resolved ray q the pinned source emits v_q tensor K_q rho K_q† (unnormalized per Haar density). At eta=1/2, K_q=(I+|q><q|)/sqrt(2). With p_l=|q_l|², the total token weights on the incompatible output rows l=0,1,2 are

    w0=(8/3)p1 p2,
    w1=(8/3)p0 p2,
    w2=(8/3)p0 p1+(2/3)(p0-p1)².

This follows from pairing the real and imaginary Hermitian off-diagonal matrix slots, plus the traceless diagonal slot with zero u row. These weights depend only on ray populations. The pulled-back event effect on the original input is the Haar integral

    E_Z = integral sum_l w_l(q) K_q |l><l| K_q dq.

The phase average is diagonal, and diagonal entry j is the average of sum_l (w_l/2)[delta_lj(1+2p_l)+p_l p_j]. Using uniform-simplex moments E(prod p_i^n_i)=2 prod(n_i!)/(2+sum n_i)! gives

    E_Z=diag(49/270,49/270,7/27).

Thus all normalized input states have full resolved-and-ignored event probability between 49/270 and 7/27 (18.1481%-25.9259%). This includes all ray outcomes, without postselection. The raw coherent writer has zero event probability for every input, including when its slots and carrier rays are independently rephased. The two arms have identical carrier marginal before any additional test, so the effect requires joint accessibility.

This is weaker than the full coherent-range witness's 5/6 average hit, but requires no phase alignment between the specified slots and rays. It is not a universal per-ray trigger: the coordinate ray u gives zero, and the focused ray (z+x)/sqrt(2) gives zero for input z. For the original selected loss-pointer state (diag 0,9/14,5/14), the Haar average is 113/540 (20.9259%); the focused-ray density is 55/56 and the conditional Z hit is 4/33. For the prior absorbing carrier z, the Haar average is 49/270. No claim that the existing source calls Z or chooses to resolve a ray.

## 3. Reproduction

Run OPENBLAS_NUM_THREADS=1 python replay.py with NumPy and SymPy. Local execution:
- exact symbolic Haar diagonal [49/270,49/270,7/27];
- deterministic simplex quadrature with 6x6 nodes and 8x8 phase grid, independently checking the pinned token identity and the full coherent Q average;
- 32 random independent record/carrier phase controls, rank and quietness checks, and explicit zero-ray exception;
- 4714 counted checks, maximum residual 1.609823385707989e-14.
- local Git blob eb47530d991a27344a3be97d400c10829646fd27; SHA256 42c22458d664b8bd7e80ee30b970b58eddd96cb2e65b597db1dc06032a3822c6.

Analytic support and moment arguments establish the result; numerical samples corroborate them. Reconstructed equations, not a byte-verified native runtime import. This is not a physical experiment.

## 4. Next discriminator

Can the same provenance-bearing occurrence supply the actual joint compatibility interface, and can an inherited operation use its forbidden-support sector to make a physical continuation available? A binary sharp-face test would preserve the untouched branch exactly, yet the resolved branch has nonzero hit probability. Deriving the selection of that test, the actual ray resolution, record/carrier custody, any physically earned participant relation and continuation is separate. Seek an existing caller and downstream operation; if a new association or activation rule is needed, name it rather than assume it. No assertion of a new physical law, derived geometry, or autonomous initiation.
