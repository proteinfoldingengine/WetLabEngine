# Native capacity and access: existing builders and a retained-copy control

## Outcome and status

The bounded source search found no native connection from the archived record preparation to an accessible resource and a receiver operation that uses it. Existing builders can represent conditional responses, but their callers supply the empty sectors, contraction, layout or target.

A conditional constructive result identifies a different resource from PR266's independent pure qubit: **if an outcome copy is already retained and accessible, its correlation with the original record can supply unused joint support.** The original record and every specified quiet joint preparation can be preserved while a match is repaired. The copied record then ceases to carry its original outcome label. The source does not return that accessible copy, so this is a proved resource possibility, not a native initiation result.

The unchanged floating source also exposed a genuine numerical failure. Status must remain separated:

| Evidence | Result |
| --- | --- |
| Independent exact construction and verification | PASS on first normal scientific execution; all 63 canonical cases |
| Bounded static source inventory | PASS; all 34 source/support blobs and exact 27-module universe; byte-identical reconstruction |
| First floating source replay | RED at full-strength Julia unitarity |
| Diagnostic completion of the same frozen floating domain | RED; all 63 cases collected, six numerical gates fail at full strength |
| Native resource production, receiver access, initiation | NOT_DERIVED |
| External CI/review, merge and post-merge closure | Pending; draft research contribution |

No threshold was relaxed and no archived scientific source was repaired. The numerical failure does not invalidate the exact finite-dimensional proofs, and an exact proof does not certify the failed floating implementation.

## 1. What the source search established

Scientific source is 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. The search covers 27 production Python modules directly in the genesis_covariant_actualization directory, excluding test and verifier modules, plus seven named supporting files. It is a bounded direct-import/call inspection, not a complete repository or dynamic call graph.

The actual interfaces have distinct boundaries:

| Source | Actual output or caller | Remaining premise |
| --- | --- | --- |
| record_dilation.py | Kraus/isometry arrays, reduced pointer and carrier states; dephase_pointer returns a diagonal reduced matrix | No returned retained environment or receiver resource handle |
| julia_recurrence.py | A unitary from a supplied contraction; diagnostic concatenates the carrier with zeros | Vacant sector and populated input sector are supplied |
| shift_history.py | Explicitly ordered tail sectors; diagnostic puts the state into a designated zero-initialized block | Tail capacity, order and embedding are supplied |
| defect_handoff.py | Common-transport complement from a supplied invertible contraction | Actual diagnostic uses a fixed 2x2 operator, not a preparation-derived 9x9 response |
| event_commutant_handoff.py | Identifies pre-existing sectors; writes to a target supplied as an argument | Identifying a sector does not produce it or select/launch a native writer |

The inventory finds no record_dilation import and no direct isometry_from_kraus or dephase_pointer caller among the 27 modules. Archived diagnostic tests use these functions for mathematical readout, without passing an accessible environment to a receiver.

[NATIVE_SOURCE_FINDINGS.md](NATIVE_SOURCE_FINDINGS.md) records source identities and the documented unresolved boundaries. [source_inventory_replay.py](source_inventory_replay.py) independently reconstructs the saved AST inventory from the pinned files without importing scientific modules. Its output is byte-identical to the original inventory.

## 2. Existing auxiliary sectors are not enough by themselves

The pair has matching projector E of rank 3 and quiet projector Q of rank 6. Define r as repair probability from E/3, a as new-match probability from Q/6, and b as the probability that a quiet input leaves the initially populated auxiliary sector.

The common-transport builder uses amplitudes WP and WD, where P is positive and D=sqrt(I-P^2). Exact quietness forces r=0 for that whole family. The actual polar helper has the narrower domain of invertible contractions and correctly rejects the supplied singular repair map J.

The plain Julia and first-exit builders use amplitudes M and sqrt(I-M†M). They can repair under exact quietness only if M has a missing quiet direction. The exact kernel bound is

    3r <= min(3, dim ker(M restricted to Q)).

There is also a branch-use cost:

    r <= 2b.

Under exact quietness, any positive repair forces at least one quiet vector to leave the initial auxiliary sector with certainty. If every reduced quiet density matrix is fixed exactly and repair is positive, then every quiet input leaves: b=1.

These are analytical theorems with written hypotheses, not generalizations from a finite sweep. [BUILDER_THEORY.md](BUILDER_THEORY.md) supplies the proofs and credits the earlier source-family findings in [thread 7572368774](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7572368774).

## 3. The positive Julia control changes quiet preparations in the complete system

The unchanged Julia formula accepts the supplied contraction M=sqrt(g)J. Its exact first-use reduced channel gives

    r=g, a=0, b=1.

Thus the pair remains quiet while its auxiliary sector changes completely. At g=0, the full operation is still a sector swap: zero repair strength is not full-system idleness in this family.

Applying the same Julia unitary twice to the original quiet mixture gives matching probability g/2. At full strength this is 1/2. This reuse result is specific to Julia; the cyclic shift was tested only for its first populated column.

The flag-only control M=Q gives r=0,a=0,b=0. It moves a matched input to the other auxiliary sector while leaving its carrier matched. A visible branch change alone is not the requested repair.

An explicit output-sector swap converts the Julia first column into the quiet-preserving orientation from PR266. That is an additional operation. The inspected source has no preparation-to-response caller performing that composition. At g=1, multiplying the floating source by this swap inherits the source's numerical unitarity failure; the output_swap row status describes a supplied comparison, not a passed unitary implementation.

## 4. Retained correlation can supply conditional capacity

Introduce a retained outcome copy D only as an explicit conditional resource. The joint order is R,C,D. The matched inputs are a_i=|i,i,i>. Quiet joint inputs lie in

    K=span{|i,j,i>: j != i}.

Both original R and copy D initially carry the same label. Let v_i be the equal superposition of the two coordinates different from i, and let f_i=|i> tensor v_i tensor v_i. These targets are quiet and orthogonal to the original K and matching inputs.

A rotation between a_i and f_i gives, for strength g,

    a_i -> sqrt(1-g) a_i + sqrt(g) f_i.

It fixes K pointwise, preserves the original R label globally, and respects every simultaneous permutation of the three coordinate labels. Every match is repaired with probability g, while the copied D label changes with probability g.

This cost is sharp. For any closed unitary preserving K and retaining R=i on the matched input,

    copied-label loss d_D,i >= repair r_i.

Every repaired component with R=i and D=i would belong to the protected quiet space and is therefore unavailable to the orthogonal matched input. Repair must use D different from i. Preserving both labels prevents it under the stated premises.

The copy is not stripped of every possible correlation with R. What is consumed is its original equality relation and faithful outcome-copy role. The supplied construction leaves a different relation between R and D.

At full strength, reusing the same rotation returns f_i to -a_i: the copy is restored while repair is undone. No resource renewal preserving the repaired output follows. The proof and operational limits are in [RETAINED_COPY_PROOF.md](RETAINED_COPY_PROOF.md).

## 5. A control isolates the correlation resource

The correlated matching and quiet ensembles both have D marginal I/3. Removing only their correlation with R leaves the same D marginal and the same carrier-record marginals. Under the same operation the outcomes change:

| Initial joint resource | Repair r | Quiet-to-match a |
| --- | ---: | ---: |
| Correlated retained copy | g | 0 |
| Independent copy with identical local marginal | g/3 | g/6 |

At full strength the first gives repair 1 and quiet entry 0; the second gives repair 1/3 and quiet entry 1/6. The independent case recovers r=2a.

This confirms exactly why PR266's full-rank independent-ancilla obstruction cannot be applied to a correlated preparation. Local marginal mixedness alone does not specify the available joint support.

It does not establish that an accessible D already exists. The constructed isometry W:|i,j>->|i,j,i> is a mathematical comparison that reproduces pointer dephasing when D is ignored. The source's dephase_pointer interface does not return W's joint output or D. The conditional result replaces one resource premise with another; no demonstrated net resource reduction is claimed.

## 6. Verification, including the numerical failure

Prospective contract 54c7ba9a2625bd777fab1276873f14114834a2a5 was committed and read back before execution. Known thread results, source-inspection findings and all paper predictions were disclosed in it.

The independent SymPy verifier imports neither source nor production constructors. It passed the 63 canonical cases, 432 Julia/shift quiet matrix-unit identities, all 36 specified covariance cases, retained-copy and product controls, reuse checks and coverage mutations. Exact operator matrices and case identities are in [exact_results.json](exact_results.json).

Independent review also identified a missing recorded numerical subcheck: full-shift pointer commutators. A targeted supplement completed those contracted checks using the same six saved contractions and the unchanged source. All 18 named checks passed with zero residual. That supplement does not remove any source unitarity or covariance failure.

The first production run failed at the full-strength archived Julia unitary: residual 6.172263166117231e-09 versus tolerance 2e-12. The original script and log are retained. A diagnostic-only change then allowed collection of the entire already-frozen domain while preserving every threshold and a nonzero final exit. That second run also failed. Its six failed gates are:

- Julia full-strength unitarity;
- first-shift full-strength unitarity;
- four full-strength Julia permutation comparisons.

All failures are at the same supplied singular endpoint. Complete numeric certificates and failed gates are in [results.json](results.json), with the history in [EXECUTION_HISTORY.md](EXECUTION_HISTORY.md). The source-to-ideal operator difference 3.494632037444044e-08 is within the separately preregistered 1e-7 singular-square-root comparison tolerance; that does not excuse the failed 2e-12 unitarity/covariance gates.

The two defect square roots are calculated independently by the archived numerical helpers. Near exact zero eigenvalues, different positive roundoff errors can create unequal square-root amplitudes. [NUMERICAL_DIAGNOSIS.md](NUMERICAL_DIAGNOSIS.md) distinguishes measured saved-matrix diagnostics from a paper-only paired-SVD repair proposal. No implementation repair or successful repaired run is claimed.

The independent review must be read with these separate outcomes: exact mathematics passes, the unchanged numerical source does not satisfy all frozen gates, and native access remains unresolved.

## 7. Consequence for the next native step

Capacity can reside in a relation between existing subsystems, even when the auxiliary marginal is maximally mixed. That is a useful candidate for the parsimony question. The required relation must actually be retained, available to the receiver, and bound to an existing response operation.

The current archive demonstrates none of that complete interface. Its reduced dephasing calculation cannot establish accessible environment ownership, and its generic dilation builders accept supplied contractions and initial-sector choices. The next native claim must name an actual producer output and consumer input on the same joint object, or explicitly identify the new resource/access postulate needed. Another conditional response matrix alone does not close initiation.
