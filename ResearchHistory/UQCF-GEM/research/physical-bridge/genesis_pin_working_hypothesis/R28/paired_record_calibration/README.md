# Calibrating a retained contrast and a perpendicular receiver record

**F16/Q02-R28-PAIRED-RECORD-CALIBRATION · Conditional finite quantum result and audit of an existing experiment.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/916d7f36f60ba70b9183c71a1532da57603494eb/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/paired_record_calibration/SCOPE.md). Dependencies: working R28 §4.36 and [the contrasting definitions of exact source and receiver trace distances](https://github.com/proteinfoldingengine/WetLabEngine/blob/b92e651b4029bfc78454c4bc162aa849afca0dc5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/APPROX_PAIR_RECEIVER.md). The goal is to certify both two-input contrasts from one existing coherent-probe record and separate population controls. This is a lower-bound calibration, distinct from the earlier upper bound on complementary capacity.

## Settings and result

Supply an input qubit, unchanged input labels 0 and 1, a designated source qubit at the output, and a receiver with a fixed observed Hermitian contraction Y. Accept standard finite quantum mechanics. Let W be an isometric dilation of the common channel, with the receiver observable extended by identity to any unobserved environment. Write the source and observed receiver marginals N and M. The input contrasts X and Z are differences of the two opposite Pauli states. Their span has the native algebraic square (uX+vZ)^2=(u²+v²)I in the supplied polarization code. The recognition of this algebra does not identify physical source and receiver compartments.

Define e₀=P(source 1|input 0), e₁=P(source 0|input 1). On the coherent input P₊=(I+X)/2, define V=2|N(P₊)₀₁| (the equatorial fringe visibility for normalized qubit data) and K=Tr[(Z_source⊗Y) W P₊ W†] (the recorded binary correlation). Define the two-input source distance s=||N(X)||₁/2, and the signed meter contrast D=Tr[Y M(Z)]/2. Then

    s ≥ max(0, V − sqrt(e₀(1−e₀)) − sqrt(e₁(1−e₁))),
    |K−D| ≤ e₀+e₁+sqrt((1−e₀)e₁)+sqrt(e₀(1−e₁)) = ε,
    ||M(Z)||₁/2 ≥ |D| ≥ max(0, |K|−ε).

When e₀=e₁=0, V=s and K=D. Hence positive lower bounds on both contrasts follow directly if the observed V and |K| exceed the two budgets at the same setting. A common basis-label reversal flips both K and D and exchanges e₀,e₁. The criteria are invariant.

## Proof

Expand W|0〉=|0〉a+|1〉b and W|1〉=|0〉c+|1〉d. Then ||a||²=1−e₀, ||b||²=e₀, ||c||²=e₁, ||d||²=1−e₁. With the inner product linear in its second slot,

    N(X)₀₁ = 〈d,a〉+〈b,c〉,
    2N(P₊)₀₁ = N(X)₀₁+〈b,a〉+〈d,c〉.

The off-diagonal modulus of a traceless Hermitian qubit matrix is at most half its trace norm. The reverse triangle and Cauchy–Schwarz give the source bound. Subtracting the two separate meter expectations from the coherent-probe meter correlation gives

    K−D = −〈b,Yb〉+〈c,Yc〉+Re(〈a,Yc〉−〈b,Yd〉).

Contractivity of Y and Cauchy–Schwarz give the receiver budget. When e₀=e₁=0, b=c=0, N(X) has zero diagonal and these two identities become exact. Duality gives the lower bound on receiver trace distance. The argument holds for arbitrary complex amplitudes and environment dimensions. Bounds away from e₀=e₁=0 are sufficient certificates; optimality is unclaimed.

## Controls and selection

Exact controls in [verify.py](verify.py) independently contract density matrices. In the paired isometry |0〉↦|0〉|0〉, |1〉↦|1〉(3|0〉+4|1〉)/5 with the displayed meter, (V,K)=(3/5,4/5)=(s,D). A rational source rotation gives e₀=e₁=1600/160801, strict positive lower bounds 313203/804005 and 454804/804005, with actual s=3/5 and D=4/5. Both global isometries preserve arbitrary input distinctions. Identity gives (s,D)=(1,0) and the orthogonal full basis tag gives (0,1). They represent distinct limiting controls.

The same entire reduced joint state on the coherent + input admits a globally preserving alternative: prepare that joint state independently of the input and route the original input intact into an unobserved third system. This is an isometry on the input code: |x〉↦|ω〉⊗|x〉 with |ω〉 equal to the original paired isometry’s output on |+〉. Both true contrasts at the original ports are zero, yet their one-input proxies remain (3/5,4/5). The basis controls reject this alternative with e₀=e₁=1/2. This is an exact identification counterexample, with no new claim of a physical intervention.

Postselection is an independent gate. A successful CP map J with J*(I)=pI, p>0 on the input code has the common CPTP normalization J/p used above. Equal probabilities on 0, 1, + and +i give this exact effect condition by operator spanning. A single success rate or equality on 0 and 1 alone does not exclude off-diagonal terms in the success effect. A filter diag(1,1/2) has success rates 1 and 1/4 on the basis states. Its normalized output on the equal mixture has 0-weight 4/5, whereas averaging the two normalized basis outputs gives 1/2. This explicitly rejects assuming affine normalization. If the actual full retained degrees of freedom are unspecified, a mathematical dilation of a conditional map does not identify a globally retained physical system.

## Existing experimental candidate

Pryde, O’Brien, White, Bartlett and Ralph, [Phys. Rev. Lett. 92, 190402 (2004)](https://doi.org/10.1103/PhysRevLett.92.190402), [author preprint v1](https://arxiv.org/abs/quant-ph/0312048v1), Fig. 3(c) reports simultaneous nonzero fringe visibility and output signal–meter correlation at intermediate meter settings in coincidence-conditioned data. These are the two one-input proxies above. The paper describes an inserted attenuation that balances ideal weak-branch statistics. Table I and the preceding basis-fidelity discussion characterize the strong arrangement. The inspected weak-setting report does not tabulate both per-input population errors and success probabilities on a spanning input set at the same intermediate setting. Do not apply the strong-setting errors to Fig. 3(c), infer two-input operational distances from one probe alone, or treat destructive characterization coincidences as a separate downstream record use.

The displayed weak-output expression in the inspected arXiv v1 page 3 gives identical meter coefficient vectors on both successful signal terms. Read literally it factors and cannot generate the changing correlation for a balanced coherent input. The audit does not repair the expression by assuming a relative sign. The graphical observations and apparatus description are separate evidence. The statement here is limited to that rendering of v1 and makes no claim about the form in the publisher’s final PDF. [Kok and Munro’s comment](https://doi.org/10.1103/PhysRevLett.95.048901) challenges the interpretation of coincidence-conditioned fidelity, and [the authors’ reply](https://arxiv.org/abs/quant-ph/0507175v1) defends the conditional measure. The common-channel and matched weak-setting tests above pertain to this project’s two-input identification question. They do not adjudicate that published debate. Exact published visual points are not digitized or assigned new error bars.

**Status and decisive next test.** The experiment is a physical correspondence for the existing apparatus and conditional data. It does not independently certify both proposed two-input contrasts or physical global preservation on the inspected record. The decisive test is reanalysis of raw, matched intermediate-setting counts for H,V,+,+i with the denominator retained and a source-basis error bound for H and V, or direct separately prepared ± and H/V output comparisons. Identify no new coupling or receiver. A setting satisfying the stated calibration with either lower bound contradicted by its direct two-input test would falsify the certificate. No claim of physical initiation or new experimental evidence. Local complete deterministic controls are recorded in [REPLAY.txt](REPLAY.txt); independent exact-version review pending.
