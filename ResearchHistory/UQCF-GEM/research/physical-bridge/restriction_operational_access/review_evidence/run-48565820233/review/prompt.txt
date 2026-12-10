You are an independent whole-argument scientific reviewer.

Review the complete argument, not merely the numerical response. In particular:
1. Re-check the support-dominance theorem, selected/adaptive qualification, and local conditional-state bound.
2. Re-check the correction that the compressed effects are one POVM whose binary coarse-grainings are jointly measurable; noncommutativity and generated M2 do not by themselves establish incompatibility or physical access.
3. Re-check the conditional stock-absorber construction on Q, including quiet-state fixation, deficit 1/4 -> 1/16, loss probability 3/16, the common-loss versus loss-resolved alternatives, and the full-extension covariance qualification.
4. Challenge the physical correspondence: the triad binding, coordination of loss environments and invocation remain supplied. Decide whether any inspected source actually binds the writer rays to the absorber axes or supplies a live caller.
5. Assess the post-publication challenge that an equivariant coherent common return carries a sign-representation environment direction, while two sequential stock coordinate-writer calls populate only the exchange-symmetric sector because their native K_i commute. Treat this as a challenge to the positive construction, not as frozen evidence unless it follows from the packet.
6. Preserve adverse findings. Do not infer a probability law, observer receiver, autonomous launch, matching-coordinate event, or native bridge from a conditional channel calculation.

Return exactly one JSON object with:
- verdict: one of ACCEPTED, REVISE, FAIL
- findings: array of strings
- missing_assumptions: array of strings
- counterexamples: array of strings
- limitations: array of strings
A verdict may accept the conditional mathematics while rejecting a native/physical claim. Explicitly state whether the strongest defensible result is conditional and identify the first unsupported correspondence. Do not use markdown outside the JSON object.


===== README.md =====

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


===== SOURCE.md =====

# Source and evidence ledger

## Publication context

Publication base is draft PR 268 at `2df6e1368696f93d6d7a6c6f6984dcf42f59f4bd`. This base is not represented as integrated or scientifically closed. This is a retrospective audit and replication. Exploratory results preceded this commit.

The inherited `ResearchHistory/UQCF-GEM/AGENTS.md` is blob `e5407215a81b914fc02f5c107333a2f0261634ee`. Its full scientific closure requirements govern numbered retained-research stages. This audit introduces no numbered stage or CLOSED/CERTIFIED status. Local checks do not substitute for inherited GitHub stack execution, independent external review or a merge audit.

## Quantum source

Commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`.

Prefix `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`.

| File | Git blob | Use |
|---|---|---|
| record_dilation.py | 2b722dc944b0c36361265fcdc6e37bc2d841067b | Bundled byte-identical source, original writer executed and compared with exact matrix. |
| predictive_consumer.py | 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 | Bundled byte-identical source, original absorber builder and channel application executed. |
| event_commutant_handoff.py | 69d7dda4c9807cb82458e47257eb152f951479e3 | Read to inspect supplied target block and writer construction. Not rerun in this package. |
| writer_gauge.py | 1c1e00c499c292e7aff38e2e41c748c9d9daeb7f | Read for existing phase convention controls. New binding phase control is independently constructed. |
| internal_access_state.py | c550f9e8c5bf28d6ea201c3eb6450d6bef9d26a3 | Read as prior predictive-state and accessibility boundary. Not rerun. |

Canonical source directory https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization

Read PR268 SOURCE.md at publication base, blob `c0cf9782dc804aaa073e5016c07e368aeb70cebe`. It establishes the prior inventory scope and that supplied sequential interfaces do not derive a live record-to-consumer call. This package makes no archive-wide absence claim.

## Structural source

Commit `57f1af8cd95c878d4102c103eddef7e4411045cd`.

Prefix `ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair/`.

| File | Git blob | Execution |
|---|---|---|
| unbounded.py | e00df2e301952f1e07b303c213a014abc2d641fd | Exact function bodies menus, compare, direct_start and main extracted with AST. |
| study.py | 883ef02cb68d3b6bd87bff4248cee7b146cc242b | Exact fixture, events and advance function bodies extracted with AST. |

Canonical source directory https://github.com/proteinfoldingengine/WetLabEngine/tree/57f1af8cd95c878d4102c103eddef7e4411045cd/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair

The whole module import graph was not loaded. The function-excerpt harness verifies the complete file bytes by Git blob hash before extracting the unchanged function ASTs. It then provides standard-library dependencies and the extracted function dependencies. This is source-function replay, not a complete repository replay.

## Prior shared results read

- [Absorber joint binding](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587666125). Positive result independently reproduced, plus full extension, environment and phase controls.
- [Strict partial-restoration condition](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7586853065). Prior requirement for actual T-to-S transfer.
- [Compressed effects and relative commutant](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587225306). Joint-measurability interpretation corrected here.
- [General return freedom](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7586028725). Prior family, not a novelty claim in this package.
- [No loss-to-new-non-inverse-gain theorem](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7562464891).
- [Ten-row gain readiness fixture](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7563487316). Menu and stock policy replicated.
- [Fixed-parent and 29,568-pair normalizer audit](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7564030413). Read only, larger enumeration not repeated.
- [Immediate enabling-chain bound and false-positive packet](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7565171992). Read only, no new proof claim here.
- [Four-dimensional writer opening and forward-history obstruction](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7570191463). Read only, not presented as new evidence or rerun.

## Primary quantum literature

The support inequalities are proved directly. These papers support the established terminology of local operations, steering, joint measurability and non-disturbance. They do not independently verify Genesis results.

- T. Heinosaari and M. M. Wolf, Non-disturbing quantum measurements, J. Math. Phys. 51, 092201 (2010). https://arxiv.org/abs/1005.5659
- R. Uola, T. Moroder and O. Guhne, Joint measurability of generalized measurements implies classicality, Phys. Rev. Lett. 113, 160403 (2014). https://arxiv.org/abs/1407.2224
- T. Heinosaari, J. Kiukas, D. Reitzner and J. Schultz, Incompatibility breaking quantum channels, J. Phys. A 48, 435301 (2015). https://arxiv.org/abs/1504.05768

Further primary sources consulted by the mathematical agent are listed in restriction_math/PROOF_REPORT.md.


===== restriction_math/PROOF_REPORT.md =====

# Independent mathematical check of restriction and operational opportunity

This report provides direct finite-dimensional proofs and exact symbolic checks. The nine-dimensional writer calculations are reconstructed from the matrices supplied in the parent task. They are not execution of an original repository caller. The two-qubit example is an explicit diagnostic control, not an inherited Genesis operation. No result establishes an autonomous caller or derives a physical interaction law.

## 1. Exact support criterion for a fixed future experiment

Let rho and sigma be positive operators on one finite-dimensional input space. Let Phi be any completely positive map with Kraus operators K_a. Phi may be trace preserving, trace nonincreasing, or an individual selected branch of a larger complete instrument. For any positive output effect F,

p_F(Phi(rho)) = Tr[F Phi(rho)] = sum_a ||sqrt(F) K_a sqrt(rho)||_HS^2.

Consequently, the probability is positive exactly when at least one K_a sends some vector in supp(rho) outside ker(F). Equivalently, p=0 exactly when sqrt(F) K_a annihilates supp(rho) for every a.

The following equivalence holds in finite dimension.

supp(sigma) subset supp(rho) if and only if there is a finite c >= 0 with sigma <= c rho.

For the forward implication, restrict to S=supp(rho), invert rho on S, and take c equal to the operator norm of rho^(-1/2) sigma rho^(-1/2). For the reverse implication, any vector in ker(rho) has zero quadratic form for sigma, and positivity implies that sigma annihilates it.

Complete positivity is stronger than needed for the next step. Positivity and linearity imply

Phi(sigma) <= c Phi(rho).

Thus for every fixed positive effect,

0 <= Tr[F Phi(sigma)] <= c Tr[F Phi(rho)].

A genuine restriction of support cannot turn an exactly zero outcome into a positive outcome under a fixed downstream experiment. The statement also gives an approximate bound. An initial probability at most epsilon can increase to at most c epsilon under that support restriction.

### Selected outcomes and adaptive fixed instruments

The proof applies separately to each selected CP branch Phi_y of a complete future instrument. If its unnormalized flag probability was zero, it remains zero. Normalizing a nonzero selected branch cannot turn a zero numerator into a positive one. The probability of that branch must still be reported.

Every fixed finite adaptive instrument, including supplied conditional feedback, has a CP map for each complete transcript. Apply the same theorem to those transcript maps. An adaptive protocol does not evade the theorem merely through postselection. Changing the apparatus or selecting a different protocol changes the experiment being compared.

The script includes an exact three-branch complete CP instrument and verifies branchwise order dominance and exact darkness for a strictly restricted input state.

## 2. Local restriction cannot open a dark receiver effect

Let rho_AB be any state and let {M_x} be a complete local quantum instrument on A. Define the unnormalized receiver states

sigma_B^x = Tr_A[(M_x tensor id_B)(rho_AB)].

Their sum is rho_B. This follows directly by trace preservation of the summed map on A, or by the completeness identity for its Kraus operators. Since every sigma_B^x is positive,

0 <= sigma_B^x <= rho_B.

Therefore supp(sigma_B^x) is contained in supp(rho_B). For every fixed receiver effect F_B >= 0,

0 <= Tr(F_B sigma_B^x) <= Tr(F_B rho_B).

If the original receiver probability is exactly zero, every remote conditional branch is also zero. Remote conditioning can reweight an existing receiver possibility but cannot activate an exactly absent one. For a branch of probability p_x>0, the normalized conditional probability is at most the original probability divided by p_x.

The same conclusion holds after any fixed receiver-only CP map, branchwise, by Section 1. The unconditional receiver state is exactly unchanged by the remote instrument.

This is an algebraic statement about a supplied tensor factorization and a map acting only on A. It does not assume spacetime, spatial separation, a light cone, or an independently supplied physical time.

A later joint interaction can alter the conclusion because it is not a receiver-only CP map on rho_B. The relevant initial input is then rho_AB, including its correlations.

## 3. Rank decrease is not support inclusion

The archive qutrit projectors give a small explicit warning. Let rho=|0><0|, P0=I-|0><0|, and P1=I-|+><+| for |+>=(|0>+|1>)/sqrt(2).

The selected state P1 rho P1 still has rank one, but its ray is proportional to |0>-|1>. It is not a subspace of the original support. The P0 flag probability changes from zero to 1/2 after normalization. The selected branch has probability 1/2. Both binary P1 outcomes contribute unnormalized P0 weight 1/4, so the unread result is also 1/2.

A noncommuting physical projection can rotate the support even if its rank decreases or stays constant. The support theorem does not prohibit this physical disturbance. Describing it solely as removing possibilities conceals the change that permits activation.

## 4. Exact archive writer reconstruction

Use R first and C second. The writer has columns

V|j> = (sum_{i != j}|i>)/sqrt(2) tensor |j>.

Let S=VV^dagger and let T project onto the antisymmetric partner rays in the same exclusion space Q=S+T. Let

H = [[79,0,0],[0,13,-8],[0,-8,16]]/108,
z = V H V^dagger.

The coherent z has rank 3 and support S. Its T flag probability is zero.

For the sharp pointer projectors R_i=|i><i| tensor I, each selected R_i z R_i has rank 2. Each selection leaves the original S support and has conditional T weight 1/2. Summing all three branches yields tau=Delta_R(z), of rank 6 on Q, with T weight 1/2. These are all-outcome calculations.

The actual stock coordinate-plane instrument uses K_i=(I-R_i)/sqrt(2). Its three selected outputs each have rank 3. Their probabilities are

187/432, 121/432, 31/108.

Their conditional T weights are

29/374, 95/242, 23/62.

Their sum is (z+tau)/2, has rank 6 on Q, and has total T weight 1/4. For arbitrary faithful H the branch formulas are

p_i=(1+H_ii)/4,
Tr[T K_i z K_i^dagger]=(1-H_ii)/8.

These aggregate results were already known in the inherited record. The additional classification is precise. A source operation can restrict a local state while rotating the joint branch support and expanding the joint unread support. That is the opening used by the joint T effect.

Once a full-support-on-Q state is the baseline, every later state whose support remains within Q is dominated by a finite multiple of that baseline. No fixed future CP experiment can gain a previously zero positive flag solely by replacing that baseline with another Q-supported state. This conclusion applies to exact zeros and fixed operations. It does not rule out changed probabilities or a new state outside Q.

## 5. No local exact quiet flag on the archived faithful state

The coherent quiet state's reduced matrices are

z_R = [[29,16,13],[16,95,79],[13,79,92]]/216,
z_C = [[79,0,0],[0,13,-4],[0,-4,16]]/108.

Both have rank 3. Exact Sylvester certificates are

z_R leading principal minors = 29/216, 833/15552, 1027/157464.
z_C leading principal minors = 79/108, 1027/11664, 79/6561.

For a positive local flag F_R, Tr[(F_R tensor I)z]=Tr(F_R z_R). Since z_R is strictly positive, this is zero only if F_R=0. The same argument applies to C. Thus no nonzero positive effect on only one existing factor can be completely quiet on this state. Requiring silence on every S-supported quiet preparation only strengthens that obstruction.

The joint effect T is nonzero and is completely dark on every S-supported state. It reads a relational distinction unavailable to a perfectly silent one-factor flag. The carrier marginal is also exactly unchanged by both Delta_R(z) and the stock unread record instrument.

A mathematical joint effect is not yet a native physical measurement or a live receiver caller. It presupposes joint access if used as an actual readout.

## 6. Positive diagnostic with a supplied joint decoder

This two-qubit example illustrates the allowed boundary and is not a new archive result.

Start with rho=|Phi+><Phi+|, where |Phi+>=(|00>+|11>)/sqrt(2). An unread Z measurement on A gives sigma=(|00><00|+|11><11|)/2. Both states have receiver marginal I/2.

Fix the explicitly supplied unitary U=(I tensor H) CNOT_(B controls A). The final B flag |1><1| has probability zero on U rho U^dagger and 1/2 on U sigma U^dagger. Both measurement branches contribute 1/4 unnormalized, so the opening is not a postselection artifact.

The local restriction changes joint correlations and joint support. The existing joint unitary consumes that distinction. It does not explain why the unitary exists, why this pair interacts, or why it is executed.

More generally, if E>=0 satisfies E rho=0 and P is a projector, then the unread binary projection gives

Tr[E(P rho P+(I-P)rho(I-P))] = 2 Tr(E P rho P).

The two branch contributions are equal. For a fixed joint receiver decoder, set E=U^dagger(I tensor F_B)U. This formula exposes the pre-existing relational coupling on which activation depends.

## 7. Correction about the earlier compressed POVM

For G_j=P E_j P with sum_j G_j=P, the G_j are the effects of a single POVM on the support P. Even when they do not commute and generate all M2 algebraically, the binary measurements {G_i,P-G_i} are jointly measurable through that same parent POVM.

For two distinct indices i,j the joint four-outcome POVM can be written

J_11=0, J_10=G_i, J_01=G_j, J_00=P-G_i-G_j.

The final effect is positive because it is the sum of the remaining G_k. Noncommutativity here does not establish measurement incompatibility. Algebraically generating M2 also does not install all its products, gates, instruments, or independently selectable measurements as physical operations.

## Sources and provenance

The algebra above is proved directly in this report. Primary literature was consulted to confirm terminology and the standard causal-operation context.

- Beckman, Gottesman, Nielsen, Preskill, Causal and localizable quantum operations, Phys. Rev. A 64, 052309 (2001). https://arxiv.org/abs/quant-ph/0102043
- Eggeling, Schlingemann, Werner, Semicausal operations are semilocalizable (2001/2002). https://arxiv.org/abs/quant-ph/0104027
- Heinosaari, Reitzner, Stano, Notes on Joint Measurability of Quantum Observables (2008). https://arxiv.org/abs/0811.0783

All exact assertions in exact.py passed in the local run recorded in results.log. This is an in-session independent mathematical reconstruction, not an external bot review, original source execution, CI run, merge, or native caller discovery.


===== binding_audit/REPORT.md =====

# Coherent absorber binding audit

## Status and source

This is an independent in-session reconstruction and execution of the frozen source. It is a retrospective audit. The binding, use of the channel and choice to collect its outcomes are supplied. This work does not establish a native Genesis call or a necessary interaction.

The audited result is [PR 268 comment 7587666125](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587666125). The unchanged module is [predictive_consumer.py at commit 33710b92f7d89e6bdc73c31d49f0fe50c6010c38](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/predictive_consumer.py). Its locally verified Git blob hash is `9ecbd92ccde7c8e60b245d5939551ed02e384ae0`. The local copy is byte-for-byte equal to that blob. Its function `qutrit_absorbing_channel_kraus` is executed unchanged.

Run `python check_binding.py` in this directory with NumPy and SymPy installed. The script verifies the source hash, writes `results.json` and prints the complete results. `check_binding.log` is the saved output. The exact calculation uses a different Gram factor for the source defect matrix, avoiding an eigenvector convention. The full channels agree on all 81 matrix units to maximum absolute error 3.34e-16. Exact assertions cover the nine quiet matrix units, all 36 units supported in Q, and six simultaneous coordinate permutations.

## Verified positive result

Use the ordered pair representation record R first and carrier C second. Indices are cyclic modulo three. Define

\[
v_j=\frac{|j+1,j\rangle+|j+2,j\rangle}{\sqrt2},\qquad
w_j=\frac{|j+1,j\rangle-|j+2,j\rangle}{\sqrt2},\qquad
x_j=|j,j\rangle.
\]

Let V, J and X contain these columns. Then S=VV†, T=JJ†, E=XX† and Q=S+T=I-E. Each fiber has the supplied ordered basis (v_j,w_j,x_j). Binding the original qutrit absorber with active matrix M=[[1/2,-1/3],[0,2/3]] to these three fibers, and coherently summing corresponding Kraus amplitudes, produces a CPTP channel on the full nine-dimensional space. Every outcome preserves Q. Its restriction to Q is exactly

\[
\Phi(Z)=AZA^\dagger+BZB^\dagger,\qquad
A=S+\tfrac12T,\quad B=\tfrac{\sqrt3}{2}VJ^\dagger.
\]

Every state on S is fixed. The signal effect of the aggregated loss outcomes on Q is B†B=3T/4. It has probability zero for every quiet state on S. Its probability on the stated disturbed preparation is 3/16. This is an outcome probability conditional on using the channel. It is not a probability that the channel gets invoked.

For

\[
H=\frac1{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix},
\quad z=VHV^\dagger,\quad Z=\frac{z+\Delta_R(z)}2,
\]

the intact joint state has rank three and Z has rank six. The carrier marginal is the same before and after the record-local disturbance. The disturbed deficit falls from Tr(TZ)=1/4 to Tr(TΦ(Z))=1/16. The matching weight Tr(EZ) remains zero throughout these Q inputs. Thus the deficit concerns departure from the coherent writer image, and should not be conflated with occupation of a matching coordinate.

The carrier's single nonzero off-diagonal pair changes from −1/27 to −11/432. With the previously supplied closure effect having active block [[1/4,-1/6],[-1/6,5/9]], the later read probability changes from 485/3888 to 235/1944, a decrease of 5/1296. Every output and every loss outcome is included. Both full-factor marginals are printed in `results.json`.

## A necessary distinction about the loss environment

The comment's coherent block sum is a valid implementation. Coherence of the complete input route matters for fixing all quiet states. If the entire carrier-coordinate j is resolved as a classical route, including the survival branch, the channel dephases the logical quiet state. On z this changes the joint state by trace distance 2/27. It still lowers the same disturbed deficit to 1/16, so the deficit alone would miss that failure.

However, resolving j only on the loss outcomes leaves every quiet state exactly fixed. Use the single coherent survival operator A and three loss operators

\[
B_j=\frac{\sqrt3}{2}|v_j\rangle\langle w_j|.
\]

The operators satisfy A†A+ΣB_j†B_j=Q. They define a CPTP channel on Q. A full nine-dimensional completion is obtained by retaining the original common survival operator and resolving only the original two loss rows across j. This is also checked as trace preserving. The quiet state is unaffected because every loss branch vanishes on S and the survival branch is identity there.

| Restricted implementation | Kraus rank on Q | Quiet states on S | Disturbed T weight | Carrier off-diagonal entry | Closure probability |
|---|---|---|---|---|---|
| Common loss amplitude | 2 | Fixed | 1/16 | −11/432 | 235/1944 |
| j resolved on loss only | 4 | Fixed | 1/16 | −25/864 | 949/7776 |

The full loss-resolved extension has Kraus rank seven. The common-index condition therefore selects one coherent return and uses fewer restricted Kraus directions. Quietness and a strict decrease alone do not make an unlabelled loss environment necessary. This is a concrete audit of the new implementation wording, not a claim to discover the general Schur-return freedom already discussed in PR 268 comment 7586028725.

## Basis information and phase choice

Projectors onto S and T alone do not specify a partial isometry from T back to S. Replacing J by J D, with D=diag(1,1,−1), leaves S, T and every one-dimensional complementary-ray projector unchanged. Keep the stock absorber matrix fixed in the newly declared ordered triads. The restricted jump becomes (√3/2)V D†J†. This again fixes all S inputs, yields jump probability 3/16 and leaves final deficit 1/16. Nevertheless, on the same Z its carrier off-diagonal entry differs from the original output by −1/144. Its closure probability is 479/3888.

This does not mean that the archived source has undefined matrix entries. The stock source supplies active axes and a concrete M. The freedom appears when importing those axes into the joint writer pair. If an inherited rule already supplied a coherent identification of these axes with each fiber, that rule could settle the choice. This audit does not find or execute such a rule. Imposing full permutation covariance could further restrict the phase choices, so this example is not a claim that every phase choice survives every additional symmetry requirement.

## Permutation scope of the full extension

The restricted Q channel is covariant under all six simultaneous permutations of record and carrier coordinates. Under a permutation π, V transforms without a sign while J acquires the common parity sign of π. Consequently A is invariant and B changes by an irrelevant global sign.

The particular full nine-dimensional lift of the unchanged stock absorber fails this covariance test on E. Its survival operator is

\[
K_0=S+\tfrac12T+\tfrac23E-\tfrac13JX^\dagger.
\]

The last term changes sign under odd coordinate permutations. On the test input |0,0⟩⟨0,0|, the squared Frobenius difference between permuting before and after the full channel is 32/81 for each odd permutation and zero for each even permutation. This exact result concerns the declared cyclic orientation of w_j and a fixed stock M in every ordered triad. Transporting M covariantly along with a basis convention would describe a different comparison and requires specifying that transport rule.

This failure does not invalidate the positive Q-only result, since the tested Q trajectory never occupies E. It also does not prove that a covariant full extension is impossible. For example, the two operators S+T/2+E and (√3/2)VJ† define a covariant CPTP extension with the same Q action. Their action on E differs from the full stock absorber binding. Thus a full-space law needs an explicit extension choice if it is to apply when a matching coordinate becomes occupied.

## What this closes and leaves open

The existing absorber can supply the proposed quiet-preserving partial transfer once the declared joint binding is installed. This positive conditional statement survives both exact reconstruction and execution of the original module. A local record disturbance changes the joint support while leaving the carrier marginal unchanged. The later joint channel can read that distinction and change the carrier.

The audit exposes the additional information in the binding. It identifies the source anchor with v_j, identifies the source active axes with w_j and x_j, coordinates environments across fibers, and invokes the channel. A rule supplying and using those identifications remains to be demonstrated. The general source function accepts a supplied 2×2 contraction and builds a supplied 3D channel. It does not construct the writer fibers or call itself on the nine-dimensional pair.
