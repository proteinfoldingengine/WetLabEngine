# Retained relations: algebraic coupling and the native writer boundary

## Result and scope

The retained coherent states from PR264 already contain a mathematically determined pairing between the record and active sectors. Together with the individually specified inherited events, they generate the full four-dimensional matrix algebra. No larger memory register is needed to obtain this algebraic connection in these fixtures.

Removing cross-sector coherence leaves enough internal record structure for the supplied PR264 writer to produce its exact five-percentage-point response difference. It nevertheless restores a symmetry that prevents a deterministic covariant rule from selecting a cross-sector **unitary channel** using only that dephased state and the inherited event tuple.

Thus information sufficient to influence a supplied interaction is not automatically sufficient to select that interaction. Keeping the coherent relation removes the particular symmetry obstruction, but it still does not select an interaction law or make the operation occur. The inspected source supplies the writer matrix and its call; it contains no current-state-to-writer selection or launch path.

This is a completed mathematical/source audit with reproducible controls. It does not derive a physical Genesis mechanism. Native bridge **NOT_DERIVED**; physical result **Not claimed**; scientific_breakthrough=false.

## 1. What was held fixed

The publication parent is PR264 at ff8de84bef04e4ef7e2071b0884cfe6ed8089a35. The unchanged source is pinned at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. The [contract](CONTRACT.md) was committed as 113c46cbbcebfb1c08e29708586948f1cf8dbf22 before new numerical execution and disclosed the analytical predictions.

The source supplies two corank-one events on the same four-dimensional carrier:

\[
P_0=I-|e_0\rangle\langle e_0|,\qquad
P_1=I-|n\rangle\langle n|,\qquad
n=(e_0+e_1)/\sqrt2.
\]

Their loss directions determine the record plane R; their common fixed space is the active plane A. The replay recovers the record projector Q using the original loss-span function. Their generated algebra is

\[
\mathcal N=C^*(P_0,P_1)=M_2(R)\oplus\mathbb C I_A.
\]

The carrier and event tuple are inherited candidate data; their physical origin is not derived in this follow-up. These two four-dimensional events are distinct from the three qutrit projectors whose specifically ordered product represents the supplied next contraction M0.

The two complete PR264 states are written

\[
H_j=\begin{pmatrix}C_j&F_j\\F_j^\dagger&D\end{pmatrix},
\]

with

\[
C_1=\operatorname{diag}(7/10,2/15),\quad
C_2=\operatorname{diag}(1/10,11/15),\quad
D=\operatorname{diag}(1/10,1/15),
\]

\[
F_1=\operatorname{diag}(\sqrt7/10,\sqrt2/15),\qquad
F_2=\operatorname{diag}(1/10,\sqrt{11}/15).
\]

They have the same current restricted description (Tr C,D) and different complete states, as in PR264. The replay constructs them through the unchanged original handoff isometries.

## 2. A pairing is already retained

For invertible cross-sector block F:A to R, its polar decomposition determines

\[
\boxed{W=F(F^\dagger F)^{-1/2}:A\longrightarrow R.}
\]

This W is the unique unitary polar factor between the two equal-dimensional sectors. Under a joint change of description it transforms with the sectors, so it is a relation in the supplied state, not an independently chosen coordinate matching. In both PR264 fixtures the source polar-factor function gives W=I2 in the displayed sector coordinates.

This is a mathematical extraction from the complete density-matrix description. It does not establish single-copy acquisition of F, physical implementation of W, or a rule choosing a coupling strength or invoking it. For rank-deficient F, the polar partial isometry is canonical only on its support; extending it to a full sector pairing generally needs more data.

The source also permits extraction of preparation geometry: if H=W_prep rho W_prep^dagger with rho full rank and W_prep isometric, support(H)=W_prep W_prep^dagger. Compressing that support to R recovers the preparation effect M M^dagger. It does not recover the separately supplied next-writer M0. The [source audit](SOURCE_AUDIT.md) distinguishes these inputs.

## 3. The precise obstruction after dephasing

Set F=0 while retaining C and D. Then the dephased state and both inherited events are fixed by every relative-sector phase

\[
G_\theta=e^{i\theta}I_R\oplus I_A.
\]

If a deterministic covariant rule selects a unitary channel from these unchanged inputs, its selected channel must also be fixed by every G_theta. A unitary representative U may change by a global phase, but the continuous symmetry still forces

\[
\boxed{[U,Q]=0.}
\]

Therefore such a selected unitary preserves the record-sector weight and cannot be a cross-sector writer. The proof, including the global-phase qualification, is in [THEOREM.md](THEOREM.md).

This does not contradict PR264's exact dephased response difference of 1/20. That test supplies the nonsymmetric writer L as additional operational structure. It shows that the record can be used by that writer; it does not derive the writer from the dephased data.

The restriction to unitary channels is essential. A supplied reset channel Phi_Q(X)=Tr(X)Q/2 is completely positive, trace-preserving and covariant with Q, yet moves all weight into R. The replay verifies a Kraus realization. This diagnostic counterexample prevents interpreting the theorem as a ban on every physical change or every open-system operation. No reset law is added to the model.

## 4. Full inherited event data change the coherent-state answer

For either coherent H_j, the operator

\[
S=\operatorname{diag}(1,-1,1,-1)
\]

fixes H_j and Q. It does not fix the exact archived L, even modulo global phase: one nonzero diagonal entry remains fixed, while the M0[0,1]=-1/3 entry changes sign. Thus H and Q alone cannot uniquely select that particular unitary channel covariantly.

The normalized Choi infidelity between L and SLS is approximately 0.3139952146. The two writers still give the same scalar record weights on these symmetric inputs, even though their complete output matrices differ. Reproducing one scalar response does not identify the underlying operation.

However, S changes P1. It is not a symmetry of the full individually specified tuple (H,P0,P1). Any operator commuting with the events has the form lambda I_R direct-sum Y_A. Commuting also with H requires

\[
\lambda F=FY_A.
\]

For invertible F this forces Y_A=lambda I_A. Consequently

\[
\boxed{C^*(H,P_0,P_1)=M_4.}
\]

This positive result is essential: the reduced-data obstruction must not be promoted to a no-go for all inherited data.

There are two further limits. First, a full matrix algebra contains many operators and does not select L. Second, admitting the density matrix H as an algebraic generator does not make H a controllable Hamiltonian, a measurement, or a physical instruction. No source rule supplies that operational step.

Individually specified events also carry more orientation information than the abstract algebra N considered only as an unlabeled set. A selector supplied only with (H,N-as-a-set) must respect its normalizer, not merely the pointwise commutant of P0 and P1. Full algebraic generation is not itself a theorem of unique covariant selection.

## 5. The minimum relation for one response is weaker than full algebra

For the formal class of covariant unitary-valued functions of H and Q, the local possibility boundary for changing Tr(QH) is

\[
[Q,H]\ne0\quad\Longleftrightarrow\quad F\ne0.
\]

Necessity is the relative-phase obstruction above. For mathematical sufficiency, consider the family

\[
U_\theta(H,Q)=\exp(\theta[Q,H]).
\]

Its generator is anti-Hermitian, and

\[
\left.\frac{d}{d\theta}\operatorname{Tr}\bigl(Q U_\theta H U_\theta^\dagger\bigr)\right|_{\theta=0}
=2\|F\|_{\mathrm{HS}}^2>0.
\]

This proves existence of a mathematical state-dependent family when F is nonzero. It is not a proposed native evolution. The parameter and execution remain unselected, and a function defined on density-matrix descriptions is generally nonlinear as a map of unknown states. We do not assume it is an implementable single-copy quantum channel.

For the coherent pair the derivatives are exactly 71/450 and 53/450. They vanish after dephasing. The calculation identifies the retained relation relevant to this restricted selection question without requiring a full event history or control of all four-dimensional observables.

## 6. How much of the active sector is algebraically connected?

For the broader algebraic question, define

\[
\mathcal K=\operatorname{span}\{D^k\operatorname{ran}F^\dagger:0\le k<\dim A\}.
\]

The exact result is

\[
\boxed{C^*(\mathcal N,H)=M(R\oplus\mathcal K)\oplus C^*(D|_{\mathcal K^\perp}).}
\]

Thus the connected part is determined by how the cross-sector relation reaches through the active-state structure D. Full algebra requires K=A. Full-rank F is sufficient but unnecessary. A rank-one relation can suffice if its active support reaches all active modes under D. Conversely, positivity forces F ker D=0, so a zero-eigenvalue active subspace cannot be reached in this way.

The frozen six-state audit confirms the predicted distinctions:

| State | Rank F | Dimension K | Generated algebra dimension | Commutant dimension |
| --- | ---: | ---: | ---: | ---: |
| Original coherent H1 | 2 | 2 | 16 | 1 |
| Original coherent H2 | 2 | 2 | 16 | 1 |
| Dephased H1 | 0 | 0 | 6 | 3 |
| Dephased H2 | 0 | 0 | 6 | 3 |
| Supplied rank-one isolated control | 1 | 1 | 10 | 2 |
| Supplied rank-one spreading control | 1 | 2 | 16 | 1 |

The last two states are diagnostic preparations, not claimed native histories. They are I4/4+(E02+E20)/16 and I4/4+(E02+E20+E23+E32)/16. The latter changes only active D mixing while retaining the same rank-one F. Both are positive, with exact minimum eigenvalues 3/16 and 1/4-sqrt(2)/16. They show why rank F alone does not measure the broader connected algebra.

Full M4 is not imposed as a requirement for the user's one-response objective. The scalar criterion in section 5 is weaker.

## 7. What the implementation actually supplies

The [source audit](SOURCE_AUDIT.md) finds:

- local_writer_fixed_order() takes no retained-state or event-tuple argument. Its contraction M0 is fixed in source.
- The polar transport V0 is derived from M0. It is not another independent free parameter.
- The representation of M0 as a qutrit projector product uses a different supplied event triple and a supplied word order.
- global_writer(record_blocks,target_block) receives the destination and is explicitly called by diagnostic code.
- The existing projector/sector recovery routines do not feed into writer selection or launch.

There is no new operational connection from the retained relation F to the choice and application of a writer in the inspected modules. The mathematical pairing, full algebra and possible state-dependent families cannot substitute for that missing operation.

## 8. Verification and reproducibility

The completed [source replay](replay.py) uses byte-verified original functions. [results.json](results.json) contains all six states, every generated algebra basis, closure residuals, all 48 conjugation cases, and the controls. The fixed seed is 264265. No campaign expansion was used.

All primary gates passed. The largest derivative covariance error is 2.64e-16; the largest reset covariance error is 4.43e-16. Algebra-basis closure residuals are below 3.28e-15. The source mutation was rejected through the import verifier.

The controls additionally confirm that -L represents the same channel as L, that a block swap passes the discrete sign-channel check but fails the quarter-phase check, and that S fails to fix the full event tuple. These are necessary safeguards against overbroad symmetry claims.

The separate [exact verifier](verify_exact.py) and [exact results](exact_results.json) reconstruct the objects without production imports. Its first scientific execution passed all six contracted states and controls, including exact commutant and bicommutant bases with independence and commutation checks. A separate expected rejection of Python -O is logged; no scientific execution failed or was interrupted. The general positivity consequence F ker D=0 is proved in [THEOREM.md](THEOREM.md); all six fixture D blocks are positive definite, so their kernel checks alone are not evidence for that general statement.

The independent in-session review passed within the stated scope; [REVIEW.md](REVIEW.md) records the inspected evidence and file identities. It is not external peer review. Execution logs and [ARTIFACTS.json](ARTIFACTS.json) preserve the runs and final artifact bytes.

From the repository root:

```bash
python -m pip install -r ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/requirements.txt
python ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/replay.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/retained_relation_writer_boundary/verify_exact.py
```

Both executables reject Python -O. The source replay accepts --source-dir and --output for a separate pinned source checkout and an output file.

## 9. Parsimony assessment and remaining target

| Checkpoint | Established | Unresolved |
| --- | --- | --- |
| Necessity | Exact historical reconstruction and additional record capacity are unnecessary for the retained pairing in these fixtures. A nonzero relation can support the one-scalar mathematical possibility; full algebra is a stronger requirement. | No claim of globally minimal physical storage or a universal primitive law. |
| Emergence | The current coherent state and inherited events determine a polar pairing and the connected operator algebra. | A state is not automatically an available control operator; selection and physical implementation remain unprovided. |
| Sufficiency | The precise dephased symmetry boundary and coherent algebraic alternatives are established. | No native coupling strength, choice among operations, destination embedding or invocation is derived. |

The next decisive target is an existing operational rule that turns the retained state/event relation into a selected, applied interaction, with its required inputs exposed. More historical storage is not justified by the particular pairing gap tested here. If no such inherited rule exists, the missing dynamical assumption must be named rather than hidden inside a callable matrix function.

This audit is a specific refinement of the inherited stabilizer and writer-gauge results. The general covariance and operator-algebra arguments are standard; [RELATED_WORK.md](RELATED_WORK.md) gives primary context. No new universal no-interaction theorem is claimed.

Publication is a draft research contribution. Complete inherited-stack GitHub CI, external peer review, merge and post-merge closure are not established by this scoped audit.
