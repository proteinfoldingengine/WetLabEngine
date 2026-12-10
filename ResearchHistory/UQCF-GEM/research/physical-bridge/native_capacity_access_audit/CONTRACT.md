# Native capacity and retained-record access: prospective contract

## Question, source, and status

Continue PR #266 by testing whether an existing archived preparation provides receiver-accessible unused capacity, and whether the existing dilation builders use it while quiet preparations remain quiet in the full state. Separately test a conditional retained outcome-copy resource; do not count a mathematical environment as an existing accessible output.

Scientific source remains 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. Publication parent is PR266 result b580e3cdfc9bf75b1481d6b2f8a1a2564df358be, tree08028a598ea3bfa612c31fb165a00ee1d4b8cc20. This is a scoped mathematical/source audit, not numbered-stage closure or a physical initiation claim.

## Prior knowledge and work already performed

PR266 and shared-thread entries7571354119/7571743390 supply the pair balance, coherent label-loss and pure-ancilla controls. New thread7572368774 was read before execution and already reports the common-transport obstruction, Julia kernel bound, supplied M=J repair with quiet exit, and M=Q flag-only control.

Read-only inspection of 27 production modules and seven supporting files has already found no direct preparation-to-receiver resource binding in that bounded source directory. All34 cached bytes were checked against Git blobs. This static result is prior knowledge, not a prospective numerical discovery.

Paper analysis before this contract derived: Julia r<=2b under exact quietness; positive repair with exact reduced quiet-state fixation forces b=1; Julia M=sqrt(g)J gives second-use match probability g/2 on Q/6; an output-sector swap changes its full quiet behavior but is an additional operation. A conditional correlated outcome-copy construction gives repair g with zero quiet entry, copied-label loss g, and product-baseline rates g/3 and g/6. These predictions are disclosed, not blind discoveries. No new scientific executable has run for this follow-up.

## Fixed objects and quantities

Pair H=C^3_R tensor C^3_C, pointer-first. m_i=|i,i>, E=sum_i|m_i><m_i|, Q=I-E. Original instrument K_i=(I-|i><i|)/sqrt2, V=sum_i|i> tensor K_i. Matching embedding B has columns m_i. The factor swap S_RC gives J=S_RC V B†, with J†J=E, F=JJ†<=Q, JQ=0; psi_i=Jm_i.

For a first-column channel (L0,L1), r=Tr[Q Phi(E/3)], a=Tr[E Phi(Q/6)], b=Tr[L1(Q/6)L1†]. b measures leaving the originally occupied auxiliary sector, not physical time or occurrence.

Julia U(M)=[[M,sqrt(I-MM†)],[sqrt(I-M†M),-M†]].
Common transport uses first column(M,W sqrt(I-M†M)), W the source polar unitary. Preserve its rejection of singular M.
The cyclic shift is tested only for tail_slots=1 and only its first populated column; no Julia second-use result is assigned to shift evolution.

## Frozen builder domain and expected alternatives

Exactly six contractions: sqrt(g)J for g in {0,1/2,1}; Q; I; (1/2)I.

For each, import the unchanged source Julia helper and tail_slots=1 shift helper, and compare their first populated columns/reduced channels. Test unitarity, all three matched inputs, quiet membership, global pointer-projector preservation, and full reduced quiet-state fixation using all36 matrix units in Q.

Expected Julia/shift first-use outcomes:
- sqrt(g)J: r=g,a=0,b=1 for every g including0. At g=0 Julia swaps sectors; zero repair strength is NOT full-system idleness.
- Q: r=0,a=0,b=0; a match moves sectors but remains matched.
- I: r=0,a=0,b=0; full identity on the populated sector.
- (1/2)I: r=0,a=0,b=3/4.

For common transport, I and(1/2)I are accepted and give zero repair/quiet entry. Every sqrt(g)J and Q is singular and must raise the unchanged source's invertibility rejection. Do not change its polar routine.

For the three sqrt(g)J cases only, test second use of the unchanged Julia unitary on Q/6: match probability g/2. Test the explicit output-sector swap B_aux U(M) as a SUPPLIED comparison: quiet full states fixed, r=g,a=0,b=0. B_aux left multiplication is not a common basis relabeling or a found source call.

## Conditional retained-copy domain

This is a hypothetical retained accessible outcome copy D, dimension3. Its presence is not returned by dephase_pointer.

Order R,C,D. Define a_i=|i,i,i>, A=sum|a_i><a_i|; quiet K=sum_{i!=j}|i,j,i><i,j,i| of rank6. Let v_i=(sum_{j!=i}|j>)/sqrt2 and f_i=|i> tensor v_i tensor v_i. Let L=sum|f_i><a_i| and F_D=LL†.
U_g=I+(sqrt(1-g)-1)(A+F_D)+sqrt(g)(L-L†).

Exactly g in {0,1/2,1}. Test unitarity; fixation of K pointwise (therefore all its density matrices); all three matched inputs, original R-label survival, copied D-label loss; and common simultaneous permutations.

Correlated baselines A/3,K/6 have D marginal I/3 and pair marginals E/3,Q/6. Predicted r=g,a=0 and copied-label loss g on each match. The bound d_D,i>=r_i is proved under stable K and matched-input R preservation.

With the SAME U_g but independent baselines E/3 tensor I_D/3 and Q/6 tensor I_D/3, predicted r=g/3,a=g/6. This rejects confusing equal ancillary marginals with statistical independence.

At g=1 test repeated U_g on each a_i: first f_i, second -a_i. Restoring the copied label this way undoes repair.

Construct W:|i,j> -> |i,j,i> solely as an EXPLICIT dilation comparison. Verify W†W=I and that tracing D from W(VV†/3)W† yields Q/6. Do not call W an archived returned resource.

## Symmetry and canonical universe

For every one of six simultaneous coordinate permutations and each g, verify Julia covariance on pair+sector and retained-copy covariance on R,C,D. These36 model/permutation/strength identities form a named complete universe. The supplied output swap acts only on sector labels.

Canonical case identifiers:
julia/{J:g=0,J:g=1/2,J:g=1,Q,I,halfI};
shift_first/{same six};
common_transport/{same six, with accept/reject status};
retained_copy/{g=0,g=1/2,g=1};
product_copy/{g=0,g=1/2,g=1};
output_swap/{g=0,g=1/2,g=1};
and symmetry/{julia,retained_copy}/{g}/{all six permutations}.
Within each reduced quiet-fixation case enumerate ordered pairs of all six off-diagonal basis states, not counts alone. Verify missing/duplicate/substituted identifiers and wrong numerical expectations are rejected.

## Implementation, source gates, and tolerances

Production imports only source-verified record_dilation.py(2b722dc944b0c36361265fcdc6e37bc2d841067b), julia_recurrence.py(77aad0be9d03cfa8e6284a7ded3904852e60922d), shift_history.py(f18caabac70571a0b8d410c96c0daccccd78b5ae), defect_handoff.py(c29f3de8ad63371c5e7f3616d2cfabc00993a9ad). No source edits.
Independent exact verifier builds all objects from rational matrix units/radicals, without importing source or production constructors.
Both reject Python-O.

Probability, unitarity and covariance tolerance2e-12. Direct floating source square-root operators at singular projectors have square-root conditioning: source-versus-exact operator tolerance1e-7, separately reported, never substituted for the2e-12 probability/unitarity threshold. Symbolic identities must be exact. No random search, extra strengths, depths, or dimension expansion.

Reject corrupted source bytes; false full-state idleness from reduced quietness; flagging mistaken for repair; product state mistaken for correlated copy; preserved copy label mistaken for the consumed copy; sector swap mistaken for unchanged source; and coverage mutations. Preserve genuine failures separately from expected rejecting controls.

## Analytical obligations, deliverables, stop

Prove source-family bounds and the retained-copy label-cost bound with their hypotheses. Static source evidence remains bounded to its declared27 modules; do not infer repository-wide absence or physical impossibility.

Commit this contract before scientific execution; publish source notes, proofs, production/exact scripts, full canonical outputs and logs, requirements, independent scoped review and checksum manifest. Read back publication bytes and notify thread111.

Stop after frozen tests, exact verification, rejecting controls, independent review and publication readback. Full inherited-stack GitHub CI, Actions/Gemini review, merge and post-merge closure remain pending unless actually completed. No CLOSED/CERTIFIED label. Native capacity production, receiver access and autonomous initiation are NOT_DERIVED unless an actual source connection is shown.
