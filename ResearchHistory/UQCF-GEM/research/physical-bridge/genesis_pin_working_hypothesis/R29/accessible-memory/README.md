# R29 Supplement E · Can the ring limit accessible memory to three dimensions?

31 December 2026 (Arizona) · Aaron Spradlin directed the program. GPT conducted this retrospective mathematical study. [Adopted R29](../../REVISION_29_ADOPTED.md) and [Supplement D](../symmetry/README.md) remain unchanged. No numbered-stage closure, experimental confirmation or priority claim is made.

**No.** The same eight input-output pairs admit a symmetric channel whose record tells us nothing about the input and another whose record needs **16 quantum dimensions** to preserve the performance of eight binary tests. Even restricting storage to three dimensions with separate classical notes incurs a positive loss on four tests in the second model. These are statements about possible continuations. The data select neither continuation and supply no access to an environment by themselves.

**Independent AI review.** [Grok’s signed verdict](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8269274362) on the [frozen study](https://github.com/proteinfoldingengine/WetLabEngine/blob/246dc68b6469b84080a661a504bd7be9d883caf9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/accessible-memory/README.md) was “reproduced and conditionally supported.” Grok replayed the submitted program, independently checked the arguments and calculations, and verified the six references. The release expands the verifier and clarifies the test conditions. This review covers E1–E4 in the draft. It is separate from human peer review.

**Why the timing of a question matters.** Imagine saving a record now and learning later which two preparations you need to distinguish. Saving one answer in advance works if you know the question. Otherwise you need a record that can answer several different questions. Here some of those questions require incompatible measurements. The order is a rule of the proposed comparison task. It is not a claim that the static relationships create time.

## E1. Which memory?

Use Supplement D's four vertices, numbered cyclically. Write E_jk = |j⟩⟨k|. Set H_j = z_j E_(j,j+1) plus its adjoint for phases (1,1,1,z), z = i or −1. The unordered data D are the eight mappings

    ρ_j^± = (I ± H_j)/4  →  (I ± t H_j)/4,     0 < t < 1.

Sums and differences imply Φ(I)=I and Φ(H_j)=tH_j for any compatible quantum channel Φ. The attenuation is supplied. Static geometry alone still allows identity. Each input has rank three. All eight together have full four-dimensional support because their average is I/4. Individual rank gives no shared three-level space.

Let V be a pure-record isometry realizing Φ, with receiver and complementary record as its two outputs. Let Ψ denote the complementary channel obtained by tracing out the receiver. Minimal complements agree up to a change of record basis. Larger pure implementations embed that record isometrically. We compare three tasks.

- **Implementation r.** Minimum discarded dimension for the full receiver map, equal to Choi rank. Supplement D's threshold concerns r of the **mean** map.
- **Comparison memory m.** A common completely positive trace-preserving encoder receives Ψ(ρ) before it learns which pair will be compared. Preserve the optimal equal-prior success for every pair, allowing a different read for each pair. Write Dtr(X,Y)=‖X−Y‖₁/2, so success is (1+Dtr)/2. Count the quantum dimension retained. Even finite classical flags may be kept for free. There is no other quantum side information, prior shared entanglement or label supplied to the encoder.
- **Recovery memory.** Require one decoder to recover each complementary state exactly. By contractivity, the cost is at least m. Keeping the minimal record suffices for both tasks. A constant record costs one dimension because the decoder may prepare the common state.

| Compatible channel | r | m | Exact record recovery |
|---|---:|---:|---:|
| Symmetric minimum Φ★ | 2 | 1 | 1 |
| Symmetric average Φav of four different channels | 4 | 1 | 1 |
| Depolarizing Φdep | 16 | 16 | 16 |

The first two maps in Supplement D multiply entries by a correlation matrix with adjacent entries t, diagonal ones, and opposite entries 1 or (1+t²)/2 respectively. Their spectra give ranks two and four. For any such Schur map write V|j⟩=|j⟩|v_j⟩ with the required Gram matrix. All eight inputs have uniform diagonal. Every record equals Σ_j |v_j⟩⟨v_j|/4. **Even m=1 does not imply r≤3.** Thus limiting readable information would not, on its own, trigger Supplement D's branch constancy theorem. Matching the data at minimum implementation cost gives r=2, since a unitary cannot shrink H_j. A minimum over possible maps is a different question from a cap on all maps.

## E2. When can the record first reveal an input difference?

The least r permitting any two complementary states to differ depends on which symmetries are required of Φ.

| Covariance imposed on Φ | 0 < t ≤ 1/2 | 1/2 < t < 1 |
|---|---:|---:|
| Diagonal signs and the phase-corrected cyclic shift W | 5 | 5 |
| Every unitary symmetry of the unordered pairs | 6 | 5 |

**Lower bounds.** As in Supplement D, conjugation by diagonal signs splits Choi support into a diagonal sector and one sector span(E_jk,E_kj) per unordered pair. W maps |j⟩ to w_j |j+1⟩ with w=(1,1,1,conjugate(z)). It cycles the four adjacent sectors and swaps the opposite sectors. Thus r = d + 4a + 2b where d is diagonal rank and a,b are ranks per adjacent and opposite sector. With r≤4 either all Kraus operators preserve even/odd parity or all switch parity. In both cases every Kraus product K_l†K_k preserves parity, so tr(K_l†K_k H_j)=0. These are the entries of Ψ(H_j) in the Kraus basis. The record is constant on the eight inputs.

At rank five, a varying record requires d=a=1 and b=0. The full symmetry group includes R|j⟩=r_j|1−j⟩ with r=(1,1,z,z). It sends the edge list to (H₀,H₃,H₂,z²H₁). The sole diagonal Kraus line transforms by a fourth root under W. Reflection reverses the diagonal cycle, forcing its character to equal its inverse. Thus the operator is √u diag(1,ω,1,ω) up to phase, ω=±1. Reflection swaps the two units on edge 0. That line is √q(E₀₁+ε E₁₀), ε=±1 up to common phase, and the other three follow by W. Here u,q>0 and u+2q=1 by trace preservation. The edge-0 output gives t=ωu+εq. Only diagonal-to-edge products can see the edge and the trace is proportional to 1+ωε. A varying record requires ω=ε, hence both positive and t=(1+u)/2>1/2.

**Attainment.** For signs and W take √t I and the four directed jumps √(1−t) E_(j+1,j). For full symmetry above half take √(2t−1) I and the four operators √(1−t) H_j. For full symmetry at or below half use √t I, √s Z and four √s H_j with s=(1−t)/3 and Z=diag(1,−1,1,−1). The lists have independent members. For the directed list the jump terms kill off-diagonal units and their input and output supports each sum to (1−t)I. In the last case ΣH_j²=2I and ΣH_j H_k H_j=H_k while ZH_kZ=−H_k. These identities also check the five-operator full-symmetry list since (2t−1)+2(1−t)=1 and (2t−1)+(1−t)=t. In each list the identity-to-edge entries of Ψ(H_j) are nonzero. Any full symmetry permutes the H_j up to signs. The intersections of their squared supports recover the vertex rays and ring adjacency, so Z goes to ±Z. This proves the required covariance. These thresholds concern the **first possible difference**, separate from the cost of remembering it.

## E3. Eight comparisons that require all sixteen dimensions

Consider the same fully symmetric counterexample as Supplement D,

    Φdep(X)=tX+(1−t)tr(X) I/4.

Let f=Σ_j |jj⟩/2, a=√((1−t)/4), b=√((1+15t)/4), A=aI₁₆+(b−a)|f⟩⟨f|. The Choi matrix is A², full rank. A minimal complementary channel is Ψ(X)=A(X⊗I)A. Indeed V|i⟩=Σ_k |k⟩⊗A|ik⟩ gives both maps by partial trace. This is a globally reversible embedding on the input space, extendible to a unitary with a pure initial record. It demonstrates compatibility within D's channel model. It does not derive sixteen physically available levels.

**Distance check.** With c=√((a²+b²)/2), the 28 unordered comparisons have the following record distances.

| Pair | Count | Dtr | At t=1/2 |
|---|---:|---:|---:|
| Same edge, different sign | 4 | (3a²+ac)/2 | 3/8 |
| Adjacent edges | 16 | (3a²+ac)/(2√2) | 3/(8√2) |
| Opposite edges | 8 | (7a²+ab)/4 | (7+√17)/32 |

**Claim.** Keeping the four same-edge distances plus just four opposite-edge distances forces m≥16. The opposite comparisons use ρ_j⁺ against ρ_(j+2)^± for j=0,1. The proof also gives the table.

1. Let B_k be the encoder Kraus operators, including classical flags in orthogonal output sectors. Equality of trace distance for an input difference requires its positive and negative parts to have orthogonal output supports. Indeed a maximizing binary effect must accept the entire positive output and reject the entire negative output to attain the input bound. Hence for every M=B_k†B_l the matrix elements between the two input sign spaces vanish in both directions.
2. For each L=H₀±H₂ or H₁±H₃ put U=L⊗I. The record difference is AUA/4. Since L is a traceless involution, f and Uf are orthonormal. On their span AUA=abU, elsewhere AUA=a²U. Its sign is U, giving the opposite row of the table. Therefore each M commutes with all four U. Taking sums and differences gives commutation with every H_j⊗I. Products of adjacent H_j² recover the vertex projectors and sandwiching H_j gives edge units. These generate the full four-by-four matrix algebra. Thus M=I⊗Y.
3. For one H_j let u,v be its positive and negative unit eigenvectors. Set p=u⊗conjugate(u), n=v⊗conjugate(v), s=(p+n)/√2 and h=(p−n)/√2. For A(H_j⊗I)A the ordinary positive eigenvectors u⊗y with y perpendicular to conjugate(u) have eigenvalue a². The analogous negative space gives −a². On the remaining space the operator is a(|As⟩⟨h|+|h⟩⟨As|), because Ah=ah. Its two nonzero eigenvectors are (As/c ± h)/√2 with eigenvalues ±ac. This gives the same-edge row after dividing the difference by two. An adjacent sum or difference of generators divided by √2 has spectrum 1,−1,0,0, by its three-vertex path matrix. The same argument gives the adjacent row.
4. The special negative eigenvector has coefficient ((a+b)/(2c)−1)/2 along p, nonzero since b>a. Its component in the first-factor u sector is solely along p. Taking matrix elements of I⊗Y against all ordinary positive vectors forces Y to preserve the conjugate u ray. Reversing signs gives the conjugate v ray. The same holds for Y† by switching Kraus indices. Hence Y commutes with both conjugated spectral projectors for each edge and is scalar by the same matrix-unit argument. Each nonzero B_k is consequently a scaled isometry on 16 dimensions. For a flagged encoder take a Kraus list refined by flag. Each such isometry must fit in a single flag block. This proves the lower bound, and storing the record attains it.

This also establishes the largest possible m in this model since no four-to-four map has Choi rank above 16. At t=0 the special coefficient vanishes and Ψ(X)=X⊗I/4 compresses to four dimensions. At t=1 the complement is constant. A record needing sixteen dimensions for these tests does not encode sixteen perfectly readable messages. In fact every two source states have overlapping supports and processing cannot make them perfectly distinguishable.

## E4. A positive penalty for using three levels

Use just the four opposite comparisons in E3, equally weighted. Allow a common encoder to retain a quantum system of dimension at most three and a classical flag. The measurement can depend on the announced pair and flag. **The mean loss of optimal equal-prior guessing probability is at least**

    (1−t)(1−√(7/8))/4.

At half attenuation this is about **0.807 percentage points**. The full record gives (39+√17)/64, or 67.37985% success. Subtracting the guaranteed loss gives an upper bound of about 66.57253% for the three-level strategy. The comparison uses the record output of Φdep. No analogous gap is claimed for all compatible channels. This is a lower bound, with no assertion of optimality. The equipment, access, choice of tests and probabilities are stipulated.

**Proof.** For each L take the optimal output Hermitian contraction B (twice the binary effect minus identity), and let G be its pullback under the encoder. Put r_L=tr[(L⊗I)G]/16. In the common eigenbasis of U and AUA/4, the absolute eigenvalues of the difference are at least (1−t)/16. Each diagonal deficit 1−U_ii G_ii is nonnegative. Summing gives distance loss at least (1−t)(1−r_L)/2.

Equivalently r_L is the expectation of Lᵀ⊗B in the normalized Choi state of X ↦ encoder(X⊗I/4). This state is block diagonal in the flag and has a common decomposition into pure states of Schmidt rank at most three. For one such state let ρ be its first marginal and X=√ρ. In the Schmidt basis its correlation is tr(X Lᵀ X C), with the first observable expressed in that basis and C the transpose of the compressed second observable extended by zero. Hilbert–Schmidt Cauchy–Schwarz on the two observables sandwiched by √X gives

    |correlation|² ≤ tr(X Lᵀ X Lᵀ) tr(X C X C†) ≤ tr(X Lᵀ X Lᵀ),

since C is contractive and tr(X²)=1. All first-factor matrices may now be returned to the original basis. The four conjugations by Lᵀ average to T(X)=Σ_j H_jᵀ X H_jᵀ/2. On diagonal matrices this averages the two neighbors (eigenvalues 1,0,0,−1). On each adjacent pair of units it is a phased swap divided by two, and it kills opposite units. Its largest eigenvalue on traceless matrices is 1/2. Hence

    tr(X T(X)) ≤ 1/2 + (tr X)²/8 ≤ 7/8

by rank at most three. Averaging over tests and the common decomposition gives mean r_L≤√(7/8). Guessing probability loses half the distance loss. For quantum dimension k from one through four, replacing the rank bound by k replaces 7/8 by 1/2+k/8. At k=4 the lower bound becomes zero. That alone says nothing about whether four levels attain perfect preservation. If the pair is known before encoding, measuring its optimal binary test immediately and saving one bit evades this bound.

## E5. Interpretation, attribution and replay

- **What follows.** A restriction on a local register, a bound on the information readable from it and an upper bound on the complete pure record are different premises. The stated relations force no three-level ceiling. If only the original receiver is accessible, its eight outputs agree across all models. No observation on those receiver states alone identifies the record cost. No physical trigger, minimum-memory law or prediction outside ordinary quantum information theory follows.
- **Project provenance.** R29 §§85–86 motivated separating distinguishability from recovery. Supplement D supplies the ring and three channels. The parallel [working record §§112–115](https://github.com/proteinfoldingengine/WetLabEngine/blob/b3b079ee643aaaca58cde2abcbd6c4b025aeab3a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md) studies local mixed hardware and additional saturation tests. We use it for context, without importing those tests as premises or extending the review to those sections.
- **Prior work.** [Datta and Holevo](https://arxiv.org/abs/quant-ph/0510145) give complementary depolarizing channels. [Koashi and Imoto](https://arxiv.org/abs/quant-ph/0103128) address asymptotic mixed-state compression. [Jenčová, Theorem 4](https://arxiv.org/abs/2303.11707) relates reversibility for a pair to preserving the trace norms for all prior ratios. Here the specific family permits a finite set of equal-prior comparisons. The Kraus-product condition connects to [Duan, Severini and Winter](https://arxiv.org/abs/1002.2514) and [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034). [D’Ariano](https://arxiv.org/abs/quant-ph/0310024) gives background on covariant operations. The ring proofs here are project derivations using established mathematics. We make no claim of first discovery.
- **Reproduction.** Run [verify.py](verify.py) with Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Compare [REPLAY.txt](REPLAY.txt). For both phases at t=1/4, 1/2 and 3/4, numerical checks cover the channel examples, both partial traces on every matrix unit, all 28 distances, and the constraints on general 16-by-16 Kraus products. Their nullity falls from 16 to one when the same-edge tests are added. The t=0 control retains nullity 16. A specific flagged three-level encoder checks the inequality numerically. Exact symbolic checks verify the reduced commutant and averaging spectrum. The release adds checks at both limiting channels, tests the special eigenvectors at five strengths per phase, and checks 48 pure-state cases of the correlation bound. Following independent review, the verifier also checks the involution formula and special negative eigenvectors symbolically for both phases, tests t=0.49 and 0.51 around the symmetry threshold, and evaluates the bound for k=1 through 4. These finite checks supplement the mathematical proofs.
- **Falsifiers.** A compatible fully symmetric rank-five map at t=1/2 with unequal record outputs, a common encoder below sixteen preserving the eight specified distances for Φdep, or a flagged three-level encoder beating E4 under those test rules would contradict the corresponding claims.
