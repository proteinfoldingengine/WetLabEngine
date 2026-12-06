# The archived B2 action requires information beyond its local quantum input

The independently reviewed v15.14 example has a genuine software dependency: B2 reads a previously stored A1 bit and chooses an operation. Here the receiver's own quantum state fails a stronger test. Even if allowed to replace B2 with *any* single measurement on its two qubits, and told the B1 outcome, it cannot reproduce the two recorded B2 outcome probabilities without additional information. A trusted local-writer model permits identification of the A1 operation from full joint branch data. Removing that locality promise admits a different operation reproducing every stock run.

[Previous independent review](V1514_BRANCH_PROVENANCE_REVIEW.md) · [Prospective provenance test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7466426864) · [Executable](v1514_predecessor_identifiability.py) · [Results](v1514_predecessor_identifiability.json)

## Where the A1 bit enters

There are exactly three reachable predecessors to A1: the prepared state and the two possible B1-first frames. Both A1 outcomes have positive weight at each. Their respective zero-outcome weights are 0.213649, 0.192761 and 0.246374. In the original driver the caller supplies the four-bit string to run. That function takes its A1 entry and passes it as the outcome argument to advance. The same value selects the A1 projector and becomes the committed record entry. The checks enforce readiness, admissibility and output-sector consistency. None selects which of these two positive outcomes actually occurs. Profiling all 80 original runs confirms that each returned snapshot object becomes the next call's input, and that B2's instrument resolver receives the stored A1 bit. This establishes data flow in the trusted driver. It assigns no P1 cut to A1.

## What the receiver can infer by itself

Fix B1 and compare the two honest inputs just after A1 and B1 and before A2. Both orders of A1 and B1 give the same joint state and the same B2 branch probabilities. Give an alternative receiver the two B qubits and knowledge of the B1 value. Use one copy and a common physical operation on both arms; an independent ancilla or private randomization is allowed. The A1 bit, other correlated side records and access to subsystem A are withheld.

| B1 | Stock P(B2=0) if A1=0 | Stock P(B2=0) if A1=1 | Stock gap | Largest gap available from local state | Lower bound on worst-arm probability error |
|---|---:|---:|---:|---:|---:|
| 0 | 0.149984 | 0.735179 | 0.585195 | 0.056693 | 0.264251 |
| 1 | 0.195894 | 0.731331 | 0.535437 | 0.097076 | 0.219180 |

For any common binary measurement the zero-outcome rate has the form Tr(E sigma) with 0 ≤ E ≤ I. The difference on the two inputs is bounded by the sum of the positive eigenvalues of their traceless difference, i.e. half its trace norm. Its positive-eigenspace projector attains that gap; the replay checks it directly. If each arm approximates the stock rate within epsilon, the gap can shrink by at most 2 epsilon, giving the last column. This bound applies to reproducing even the output distribution. It is stronger than failure to guess the A1 bit perfectly. The stock bit suffices; the test does not establish a unique possible encoding for the needed side information.

For the honest conditional branch weights, the optimal single-copy error for guessing A1 from B after B1 is 0.192761 or 0.246374, respectively. Ignoring the outcome label and averaging gives exactly the prior B marginal, as checked on all three predecessors. These are conditional probabilities of the supplied model. Their use does not constitute an observed physical communication channel.

## What full joint outputs identify

Promise that A1 acts on A alone, with the identity on B, and trust the prepared joint density matrix. Write R for that matrix with row index (i,j) on A and column index (k,l) on B. Applying a labeled local branch with linear map S gives output matrix R_out = S R. The original A1-first input has rank 16 in this rearrangement; its smallest singular value is approximately 0.010901. Consequently each exact subnormalized joint output uniquely identifies its branch map, including its probability. Both recovered maps agree with the archived project-and-rotate maps on the whole A operator space.

The rank also follows from the archived preparation. The pure component is obtained from four plus states by two independent pair evolutions. In the Pauli-X basis the first pair's coefficient matrix is triangular, with nonzero diagonal entries cos(0.9w) and −i(0.39/w)sin(0.9w), where w²=0.39²+0.17². The other pair has diagonal cos(0.9·0.27) and −i sin(0.9·0.27). Thus the pure coefficient matrix V on the A:B split is invertible. Up to transpose, contraction with the full mixed input maps X to 0.9 V X V† + (0.1/16) Tr(X) I. If this is zero, multiplication by the inverse factors makes X proportional to minus its trace times a positive definite matrix. Taking the trace forces X=0. This is channel identification from trusted ensemble-level input and outputs, not a single-run receiver measurement.

With only labeled B marginals the same inversion recovers each local measurement effect, but the state change on A is undetermined. Appending a flip on the second A qubit leaves every B marginal in that test identical while changing normalized joint outputs by trace distances 0.358 and 0.437.

## Fixed alternative outside the locality promise

Choose a unit vector eta in the B1=0 sector orthogonal both to the initial pure component and to the B1=0 postselection of its B1-unitary image. This sector has dimension eight, so such a vector exists. The reflection W=I−2|eta><eta| commutes with the initial state and both honest B1-first predecessors, including their subnormalized forms. Each predecessor consists of an identity term on its sector plus a rank-one term; the reflection leaves both invariant. Precompose *both* original A1 branch operators with this same W. Every post-A1 state and branch weight on the reachable predecessors agrees, so all later trusted operations agree as well.

The numerical construction reproduces the full 320 successor snapshots across five schedules and 16 outcome assignments, including rho, tau, the record, both weights and controller metadata. An independently selected probe from the extremal eigenspace of the difference of the two zero-outcome effects gives a probability difference of 0.544860. This distinguishes actual instruments, beyond a Kraus phase convention. W is a supplied hypothetical control outside the A-local promise. No alternative was added to the archived driver.

The receiver-local probability-gap test was added during the registered source-provenance audit. The earlier P1-specific finding remains in force: the seven-site relay contains no observed operation that commits its lost scalar to the A1/B2 interface. These results locate where the bit is supplied in the analogue, demonstrate why B2 genuinely needs additional information there, and delimit what input/output evidence can certify about the writer. Independent review requested.
