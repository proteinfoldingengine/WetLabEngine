# Independent review of the strict-pruning countermodel

## Verdict

**PASS for the stated, limited conclusion.** Strict reduction of the retained algebra, including a center-preserving reduction with a faithful nontracial state on the actual algebra, does not force a response at this particular receiver. The construction does not derive a native event selector, and it does not refute a rule whose premises already require this receiver to change.

The reviewer read the current `check_strictness.py`, its final `results.json` and the frozen source routine, and checked the mathematical claims independently. The recorded final run passed 2,057 assertions. This review did not repeat the full run or modify the implementation.

## Algebra, channel and center checks

Let E_j=|jj><jj|, E=sum_j E_j and Q=I-E. The first channel is

\[
\Lambda(X)=QXQ+\sum_jE_jXE_j.
\]

It is CPTP, unital and idempotent, with range

\[
\mathcal A_0=M_6\oplus\mathbb C\oplus\mathbb C\oplus\mathbb C.
\]

The second channel is

\[
M(X)=QXQ+\operatorname{Tr}(EX)E/3.
\]

Its Kraus family Q and |ii><jj|/sqrt(3) proves CPTP directly. Its range is

\[
\mathcal A_1=M_6\oplus\mathbb C I_3\subsetneq\mathcal A_0,
\qquad 37<39.
\]

These are also the full-space correctable algebras, not merely image dimensions asserted to be correctability dimensions. For Lambda, the Kraus-product algebra is the span of Q,E_0,E_1,E_2; its commutant is A_0. For M, Kraus products span C Q plus all matrix units on E, whose commutant is A_1. Also M composed with Lambda equals M, so the nested pair has an actual channel factorization.

The center condition in the inherited AXIOM_AUDIT.md is Z(A_1) contained in Z(A_0). Here the old minimal central projections are Q,E_0,E_1,E_2 and the new ones are Q,E. The E owner is exactly the sum of its three old owners. Thus this **second step** obeys condition (C) and its grade pushforward. The preliminary B(C^9) to A_0 step creates sectors and violates (C). The final output explicitly keeps these two claims separate; they must remain separate in the summary.

Both maps fix every Q-supported operator, not just the displayed fixture. Neither is the identity: Lambda removes coherence between E owners, and M sends E_0 to E/3. Global algebra loss can therefore occur while the entire tested receiver state remains fixed.

## Faithful state and domain checks

The review identified and the author corrected one substantive scope issue. The earlier reference (Q+2E)/12 was nontracial on the ambient full matrix algebra but tracial when restricted to the actual A_0. It has been replaced by

\[
\omega=(3S+T+4E)/24.
\]

Its eigenvalues are 1/8 on S, 1/24 on T and 1/6 on E. It is normalized, faithful and fixed by both maps. It is nontracial already on A_0: its density fails to commute with a matrix unit in the M_6 block. The added explicit commutator check tests that distinction. Each old E owner still has grade 1/6 and their merged grade is 1/2.

The archived Z has zero E weight, so it is not faithful on A_0. The final output discloses this and separately supplies

\[
\rho_f=(Z+\omega)/2.
\]

This is positive definite, normalized and fixed by both channels. Since Tr_R omega=I_3/3, its receiver readout is exactly 1529/7776 and its carrier (1,2) entry is -1/54. It supplies a faithful actual-state witness without relabelling the original fixture as faithful. The original Z remains fixed with its original readout 485/3888.

The faithful-stationary no-inflow theorem is correctly typed here: the channels, S and omega all live on a common nine-dimensional domain, with faithful restrictions on the actual retained algebras. There is no attempted inference of channel stationarity from G-c alone; stationarity is explicitly constructed and checked.

## Execution and inherited-premise scope

The unchanged `ontology_continuity_audit.pinch` implementation is verified against Git blob 8871e50f19322adbb62f34ea3837ba8e6cb16c8b before import. Its docstring explicitly requires a supplied orthogonal block decomposition.

The first channel is evaluated by that original routine on all 81 matrix units. The second is evaluated as the original coordinate pinching followed by pinching in a Fourier basis on E. These two bases are mutually unbiased on E, so their composite is exactly complete depolarization of E while retaining Q. Recorded maximum errors are 0 and approximately 2.22e-16 respectively. The exact SymPy formulas independently verify both channels on the full operator basis.

Comparison with the source clauses is appropriate:

- G-c asks for faithfulness on the actual algebra; omega and rho_f satisfy it.
- I-b asks for strict retained-algebra loss; A_0 to A_1 is strict despite a stationary actual state.
- I-c leaves the particular step channel supplied; this diagnostic supplies a legal countermodel, without calling its selection native.
- Condition (C) holds for A_0 to A_1. It is not claimed for the preceding ambient-to-A_0 split.

The merger does not preserve every carrier population on arbitrary E inputs. The code detects this and the result explicitly limits its population-preservation claim to Q. That qualification must not be dropped.

These checks concern the stated inherited premise subset. They are not a claim to have instantiated every additional Genesis history, locality or selector requirement.

## Brief review of the one-use response packet

The adjacent `writer_inverse` implementation and report correctly distinguish the smaller objective from restoration. With supplied P=I-T, the original face instrument gives

\[
\Lambda_s(X)=(I-sT)X(I-sT)+(2s-s^2)TXT.
\]

It fixes every S-supported quiet state, preserves T population and can still change the carrier readout to (485-12s)/3888 on Z. This is fully compatible with the no-inflow theorem. Permanent repair is unnecessary for this result.

The report properly separates the complete unread channel from the selected retained branch, acknowledges that P itself has corank three, and treats its three corank-one retained-factor compilation as a supplied composition. It does not classify complementary rank-one outcomes as corank-one retained primitives.

Its positive quiet guarantee is for the coherent S family. It fails for the larger family containing definite labelled exclusion preparations, and the report and test explicitly disclose this. Thus it must not be presented as satisfying both quiet-family versions. The constructor does not select the joint projector, its operands, nonzero strength or physical use; those remain the unresolved source-to-operation correspondence.

## Source reference

The inherited conditions were checked in `ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/AXIOM_AUDIT.md` at commit 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8, Git blob 818e128bb5eee68b7ca5e008fdc6f2b12cf96706. The frozen copy is retained under `../axioms/source/` and under `../source_expansion/source_cache/`.

No blocking bug remains in the reviewed result. The corrections and scope limits above are material parts of the passing verdict.
