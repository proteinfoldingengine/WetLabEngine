# Restriction, relational response and operational access

Date 2026-12-10, America/Phoenix.

This is an unnumbered retrospective audit following PR #268. All exploratory findings were known before this package was committed. It is not prospective preregistration, a new certified stage, an integrated physical model, or a derivation of native initiation. The publication base is the open draft PR #268 head `2df6e1368696f93d6d7a6c6f6984dcf42f59f4bd`. The frozen quantum and structural sources have separate histories, recorded in SOURCE.md.

## Finding

An informational change can enable a later response under an existing operation. The kind of change and the operation that consumes it must both be specified. A true reduction of state support cannot create a previously zero outcome under the same future quantum experiment. A disturbance that changes joint support can do so when a joint operation is already installed. The existing signed structural worker also executes conditional loss cascades once invoked. None of these results derives its own physical connection or initial invocation.

The positive qutrit test is now checked against the original absorber module. Under the supplied joint binding, the mismatch decreases from 1/4 to 1/16 and every intact joint state stays fixed. The loss outcome has probability 3/16 on the disturbed preparation and zero on every intact preparation. Two different return channels satisfy those requirements while giving different later carrier readings. Quietness and restoration therefore do not select a unique physical law.

This audit also corrects the earlier description of compressed effects as a change in measurement compatibility. The noncommuting compressed effects belong to one POVM. Their binary coarse-grainings are jointly measurable. Their generated algebra does not establish new available operations.

## 1. What the approved question requires

The approved question was whether a restriction in one part of the system can create an operational opportunity in another part. Four notions have to be kept distinct.

| Question | Evidence in this audit |
|---|---|
| Can a state change a later probability under a fixed operation? | Yes, including an exactly zero to positive joint loss probability. |
| Can removing states from a support make a previously dark fixed experiment respond? | No, in finite-dimensional positive quantum theory with the comparison operation held fixed. |
| Can the inherited structural rule make a remote edit newly legal and execute it? | Yes for a loss cascade inside its already invoked global loss worker. |
| Does the state produce the physical binding and require that operation to occur? | No such path was found in the inspected interfaces. |

An outcome with nonzero probability is possible conditional on using an operation. It does not show that the operation has been created, selected or invoked. The same distinction applies to a mathematically legal edit in a menu.

## 2. A general support theorem

Let rho and sigma be positive operators on a finite-dimensional input space. Let Phi be a fixed completely positive map and F a positive output effect. The map may be a complete channel, one selected branch, or a specified transcript of a finite adaptive protocol.

If

\[
\operatorname{supp}\sigma\subseteq\operatorname{supp}\rho,
\]

there is a finite c with sigma <= c rho. One can choose c as the largest eigenvalue of rho^(-1/2) sigma rho^(-1/2), with the inverse restricted to the support of rho. Positivity and linearity then give

\[
0\leq\operatorname{Tr}[F\Phi(\sigma)]
\leq c\operatorname{Tr}[F\Phi(\rho)].
\]

An exactly zero probability for rho remains zero for sigma. Normalizing a nonzero selected branch cannot change its zero numerator. The same conclusion holds for each fixed transcript map, so adding postselection to a fixed protocol does not evade the theorem.

The elementary Kraus criterion is also useful. For Phi(X)=sum K_a X K_a†,

\[
\operatorname{Tr}[F\Phi(\rho)]
=\sum_a\|F^{1/2}K_a\rho^{1/2}\|_{\mathrm{HS}}^2.
\]

A positive response requires an existing K_a to send some occupied input direction outside the kernel of F. The formula makes the relevant physical map explicit.

This is a direct application of standard positive-map mathematics. No novelty claim is made for the general theorem. Its purpose here is to prevent support compression, changed probability and newly available dynamics from being conflated.

### Local conditioning gives an even stronger bound

For a complete local instrument on factor A, define unnormalized conditional receiver states sigma_B^x. They obey

\[
\sum_x\sigma_B^x=\rho_B,
\qquad 0\leq\sigma_B^x\leq\rho_B.
\]

Every remote conditional state has support inside the original receiver support. Even after selecting an outcome, a fixed receiver-only positive flag that was impossible cannot become possible. The unconditioned receiver state is unchanged. A later joint operation can consume changed correlations because its input is the full pair, rather than the receiver marginal alone.

This argument assumes a tensor factorization and a map acting on one factor. It does not require spacetime, distance, a physical clock or a light cone. The full proof, approximate probability bound and selected-protocol qualification are in restriction_math/PROOF_REPORT.md.

### Rank reduction does not suffice for the premise

A noncommuting projection can reduce rank while rotating the occupied subspace. For the archived qutrit example, P1 applied to the ray |0> produces the different ray proportional to |0>-|1>. A P0 read that had probability zero then has conditional probability 1/2. Both binary P1 outcomes contribute 1/4 before normalization, giving unread probability 1/2. This familiar physical disturbance does not satisfy support inclusion.

## 3. Applying the theorem to the actual qutrit record

The record and carrier each have three coordinates. The existing writer is V|j>=v_j, where

\[
v_j=(|j+1,j\rangle+|j+2,j\rangle)/\sqrt2,
\quad
w_j=(|j+1,j\rangle-|j+2,j\rangle)/\sqrt2,
\quad x_j=|j,j\rangle.
\]

Indices in this binding are cyclic modulo three. Let J and X contain the columns w_j and x_j. Define the orthogonal projectors S=VV†, T=JJ†, E=XX† and Q=S+T=I-E. S is the coherent writer image. E is the matching-coordinate sector. T is the rest of the exclusion space.

The existing prepared input and quiet pair are

\[
H=\frac1{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix},
\qquad z=VHV^\dagger.
\]

The quiet state has rank three on S. Applying the stock coordinate-plane instrument only to the record gives

\[
Z=\frac12(z+\Delta_R z).
\]

The carrier marginal remains unchanged. The joint state now has rank six on Q and Tr(TZ)=1/4. This is a change of joint support, which is exactly why the support theorem permits a joint response. It is not merely deleting states from S.

For comparison, a selected sharp record coordinate has rank two, but its joint support leaves S. Each such conditional branch has T weight 1/2. Summing the sharp branches gives rank six and T weight 1/2. For the actual stock coordinate-plane instrument, the three branch weights are 187/432, 121/432 and 31/108. Their conditional T weights are 29/374, 95/242 and 23/62. The full unread T weight is 1/4.

Both marginals of z are strictly positive. A nonzero positive flag on only the record, or only the carrier, therefore cannot be exactly silent on z. Exact positive principal-minor certificates are saved in the mathematical report. The joint flag T can be silent because the joint state occupies only S. Thus perfect quietness makes access to the relation between the factors essential for this example.

Once Z is full-support on Q, every later Q-supported state is dominated by a finite multiple of Z. No fixed future experiment can acquire a previously dark positive outcome solely by changing between such Q-supported states. Their nonzero probabilities can still change.

## 4. The inherited absorber passes a conditional response test

The latest prior result [#7587666125](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587666125) binds the archived absorber to the ordered triads (v_j,w_j,x_j). Its supplied active contraction is

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix}.
\]

The independent audit executes the unchanged qutrit absorber source and compares it with an exact reconstruction using a different factorization of its defect matrix. The full nine-dimensional channels agree on all 81 matrix units, with maximum absolute entry error 3.33e-16. The exact Q restriction is

\[
\Phi(Z)=AZA^\dagger+BZB^\dagger,
\qquad A=S+\frac12T,
\qquad B=\frac{\sqrt3}{2}VJ^\dagger.
\]

The channel fixes every state on S. On Q, the total loss effect is B†B=3T/4. The tested values are

| Quantity | Intact pair z | Disturbed pair Z |
|---|---:|---:|
| Input T weight | 0 | 1/4 |
| Loss probability when the channel is used | 0 | 3/16 |
| Output T weight | 0 | 1/16 |
| Joint state fixed | Yes, for every S-supported state | No |

The carrier off-diagonal entry changes from -1/27 to -11/432. The previously supplied closure reading changes from 485/3888 to 235/1944. All outcomes are included.

The mismatch here is departure from the coherent writer image S. Every tested input and output has zero occupation of E. This audit consequently does not establish a response to a carrier entering a forbidden matching coordinate. That would require an explicit operation on E.

The source supplies the absorber matrix and its three-dimensional channel constructor. The experimenter supplies its identification with the joint triads, environment coordination across the triads and its invocation. Those steps have not become native through this verification.

## 5. Quietness and restoration leave different return channels possible

Resolving the complete input into a classical route j destroys quiet coherence. Its effect on the tested z has trace distance 2/27, even though its later deficit still falls to 1/16. Deficit reduction alone therefore misses a quietness failure.

Resolving j only when a loss occurs is different. Keep the one coherent survival operator A and use the three loss operators

\[
B_j=\frac{\sqrt3}{2}|v_j\rangle\langle w_j|.
\]

They vanish on every quiet state. Their total effect is again 3T/4. The channel is trace preserving on Q and has a checked full-space completion.

| Implementation on Q | Kraus rank | Every quiet state fixed | Output deficit | Later closure reading |
|---|---:|---|---:|---:|
| Common loss amplitude | 2 | Yes | 1/16 | 235/1944 |
| Coordinate resolved only on loss | 4 | Yes | 1/16 | 949/7776 |

The common loss amplitude is sufficient and uses fewer independent Kraus directions. The quietness requirement does not make an unlabelled loss environment necessary. This qualifies the wording of the latest prior result. The general freedom to choose different returns was already discussed in [#7586028725](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7586028725), so this is an implementation audit rather than a new general channel family. Counting Kraus directions is one resource comparison. A reduced open-channel description does not make its physical environment free or establish that it is already accessible.

There is also a phase freedom in identifying T with S. Changing J to J diag(1,1,-1) leaves S and T fixed and preserves the same loss probability and final deficit, while changing the later closure reading to 479/3888. This establishes that the projectors alone do not define the coherent identification. Extra symmetry assumptions could restrict that particular alternative.

### The full-space extension needs its own check

The stated Q channel is covariant under all six simultaneous coordinate permutations. The literal full nine-dimensional binding of the stock absorber contains a survival term -JX†/3. Under an odd permutation this changes sign with the declared cyclic orientation and a fixed numerical M in each triad. On the excluded input |0,0><0,0|, the squared Frobenius covariance error is 32/81.

The tested Q trajectory never enters that sector, so this does not invalidate the positive response. A covariant full extension exists, for example with Kraus operators S+T/2+E and (sqrt(3)/2)VJ†. It has different action on E from the literal stock binding. An intended law covering actual matching-coordinate occupation must specify its extension and how the source axes are transported. The detailed qualification is in binding_audit/REPORT.md.

## 6. What the inherited signed structural rule already does

The structural source is separate from the qutrit source. No quantum-to-holdings identification is introduced here.

At pinned structural commit `57f1af8cd95c878d4102c103eddef7e4411045cd`, unbounded.py computes a universal signed menu from all indexed upper and lower rows. Its main loop filters that menu to losses and commits an edit exactly when there is one loss. Otherwise it stops.

The unchanged archived fixture of depth two yields C2 losing x, followed by C1 losing x. The second edit is absent initially and becomes legal after the first. The original main function, executed from hash-verified source function bodies with its standard dependencies, gives the chains C_d losing x through C1 losing x for all seven supplied depths 2 through 8. Adding x to just the source child L2.0 in the depth-two control blocks the continuation and gives an empty trace.

This is a genuine conditional execution inside the existing worker. The supplied global table, initial invocation and rule selecting the sole loss remain resources. It does not establish a local receiver-owned read or a physical initial event.

The signed predicate also gives a general restriction. A legal loss preserves every old indexed containment relation. An old upper row that blocked a gain because it lacked x cannot gain x by losing another membership. Thus a legal loss cannot newly enable a gain except the literal inverse at the edited site. A loss-only prelude cannot solve the absent non-inverse gain caller. This proof and result were already present in [#7562464891](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7562464891).

The ten-row pass/refusal fixture provides a stronger test of gain execution. Both arms have the same sole initial gain S+x. After committing it, the pass arm has sole gain R+x and the refusal arm has no legal edit. The existing loss worker emits no edit in either arm. The table contains enough information, but the inspected caller lacks the appropriate execution branch. The source function compare computes hypothetical successor menus without committing them and intentionally omits same-site responses. On the older 17-row path that omission hides the legal same-site transition from a gain to a loss.

The larger prior tests of all 616 common trees and 29,568 paired normalizer calls were read, not rerun. The present package does not claim those totals as newly executed. It also does not present the known four-dimensional zero-to-positive writer comparison as a new result. All prior comment bodies and source links needed to distinguish these results are included in genesis_access_source.

## 7. Correction of the compressed measurement interpretation

The previous [compression comment](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587225306) described a change in effective observable compatibility. That language was too strong for measurement compatibility.

For P=I-|u><u|, u=(1,1,1)/sqrt(3), the effects G_j=P|j><j|P are noncommuting and their complex algebra has dimension four on the surviving plane. They sum to P, so they form one three-outcome POVM. All three binary measurements {G_j,P-G_j} have a common joint measurement. Assign effect G_j to the one-hot outcome whose j-th bit is one, and zero to the other five bit strings. The marginals are exactly those binary effects.

The exact correction script checks that parent measurement, each squared commutator norm 2/27, effect linear-span dimension three and generated algebra dimension four. A common parent establishes joint measurability. Neither the algebraic closure nor noncommutation installs a set of independently callable gates, state updates or incompatible measurements. This is consistent with the primary quantum measurement literature listed in SOURCE.md.

## 8. Reproduction and review status

Run from this directory with Python 3.12 and the versions in requirements.txt.

```bash
python run_audit.py
```

The run retains standard output and errors for four checks and records their digests in run_results.json. The packaged MANIFEST.json records file sizes and SHA-256 hashes. Source modules are verified by their Git blob hashes. The symbolic proofs and exact matrices supply the universal statements. The finite executions supply the explicitly listed evidence.

Three in-session agents worked separately on the support mathematics, original absorber comparison and structural source trace. The parent inspected their proofs and reran the packaged scripts. This is not external Gemini review or a new bot campaign acceptance.

The publication is a draft research audit. The full inherited GitHub scientific stack, external review, integration, merge and post-merge audit are incomplete. No source production behavior was changed. No physical law, spacetime, gravity signal or autonomous initiation is claimed.

## 9. Next scientific test

The broad question of conditional opportunity has enough positive examples. The next useful advance must supply the missing operation from inherited inputs.

For the qutrit route, the target is an existing operation that takes the actual writer object and fixes the absorber's anchor and active-axis identification on that same object, preserves every quiet input, includes all outcomes, and is reached by a live caller. If the intended domain includes E, its extension and permutation behavior must be specified. A successful test must distinguish a mathematically calculated binding from a physically available reference.

For the structural route, the existing ten-row pass/refusal fixture is the compact execution test. A qualifying archived caller must commit the sole legal first gain, reread the resulting table, make the second gain only in pass, and include same-site continuation where applicable. The current loss worker and comparator do not do this.

Either success would advance operational access. Repeating compressed-algebra calculations, adding a longer loss-only prelude, or installing another supplied joint channel would not close that remaining gap.
