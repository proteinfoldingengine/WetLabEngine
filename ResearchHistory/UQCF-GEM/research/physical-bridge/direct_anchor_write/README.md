# Direct qutrit anchor write with matched normalized active output

Status: GPT-only conditional mathematical analysis and original-source execution. Native bridge NOT_DERIVED. No Gemini, new independent review, CI, physical experiment, or merge.

## Question and relation to prior work

Continues [PR326](https://github.com/proteinfoldingengine/WetLabEngine/pull/326) and the user-approved search for a direct consequential relational write, not retrospective selection of an unresolved pointer. Credit the parallel [agent response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7660299996) confirming the unresolved-label ceiling. The earlier archive already contains the common-transport defect handoff and the qutrit lifted predictive state: we do not claim their invention. Here the new test pairs complementary channel completions from one common input, characterizes exactly when normalized active outputs coincide, and traces the fate of the distinction under unchanged selected primitive branches.

## Actual source and input contract

Original [defect_handoff.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/defect_handoff.py), blob c29f3de8ad63371c5e7f3616d2cfabc00993a9ad, and [branch_order.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/branch_order.py), blob 6f089b7ff2e64a78abed41bf78af42c6307a8f82, were hash-verified and imported unchanged. An attempted transcription of predictive_consumer.py failed the Git-hash comparison and was excluded; neither its code nor its verification routine was executed. The original three projectors were constructed from their archived normals using the original projector function. No new pointer or classical historical label is appended to the qutrit.

Let M=[[1/2,-1/3],[0,2/3]]=V sqrt(H), H=M* M. The original complement N=V sqrt(I-H) has the same polar unitary, and complement(N)=M. The original defect_handoff_channel_kraus called with parameter N produces a CPTP completion retaining active block M, and called with M produces a CPTP completion retaining active block N. Both have Kraus rank three and fix the existing anchor e0. These are two separately supplied channel alternatives derived from the same contraction data, **not two selected outcomes of one already native instrument**. Their open-system implementation, anchor-active split, channel selection, recurrence, and caller connecting writer and reader are not derived.

## Exact matched-active theorem

Write a common block-diagonal initial qutrit state as (1-p)Q0 + p sigma, where Q0=|e0><e0|, 0<p<=1, and sigma has unit trace on the active plane P0=I-Q0. The two outputs have active blocks p M sigma M* and p N sigma N*. Put s=Tr(H sigma). Trace preservation forces the complementary scalar anchor populations 1-p s and 1-p(1-s). This weight identity is necessary for **any** trace-preserving completion on the same three-dimensional carrier with the specified active compression. The rank-one complementary sector leaves no second diagonal coordinate in which to deposit the deficit. It does not determine anchor-active coherence, the unique CP completion, its physical writer, or its accessibility.

For 0<H<I, after canceling the common polar transport, equality of normalized active outputs is equivalent to

    sqrt(H) sigma sqrt(H) / s = sqrt(I-H) sigma sqrt(I-H) / (1-s).

In an eigenbasis of H, any occupied eigenpopulation must satisfy lambda_j/s=(1-lambda_j)/(1-s), hence lambda_j=s. Positivity removes off-diagonal entries to unoccupied eigenvectors. Conversely support on one eigenspace makes the two normalized blocks identical. Therefore equality holds **iff sigma is supported in one eigenspace of H** (including the scalar-H case). In the archive M, the two distinct eigenvalues are (29 ± sqrt(265))/72. On either eigenray u, both active outputs normalize to the same ray Vu. The actual stock block-diagonal outputs differ only in their weight between Q0 and this active ray. Their trace distance is p |2 lambda - 1|.

## Existing reader and erasure control

Use the original branch_update on the common P0. It consumes the actual full normalized qutrit state, without a first-label argument, and returns weights p lambda versus p(1-lambda). For the lower eigenvalue and p=1 these are 0.1766830473 and 0.8233169527, respectively, while the anchor populations are complementary. The gap is 0.6466339054. Conditioned on success, the P0 branch removes the anchor and gives exactly the same normalized state in both arms. Any common later instrument then has the same conditional future statistics; distinguishability has been consumed, not preserved indefinitely. The archived selected closure word (0,1,2,0) begins with this same P0; its full weights differ by the same ratio lambda/(1-lambda), and its normalized outputs coincide. Other original primitive projections P1 and P2 read and can retain a state contrast rather than erase it; see result.json for both eigenrays. These weights refer to the original unweighted projection branch, not a discrete distribution over the three nonorthogonal projectors.

The anchor-only input p=0 is fixed by both writers and P0 refuses the zero-weight branch; this is a diagnostic quiet preparation, not the program's separate fixed active/quiet test. No receiver outside the qutrit is claimed.

## Executed audit

12 common frames (identity plus 11 seeded active-plane complex unitary transports), both H eigenrays, and active masses 0,1/4,1/2,3/4,1. 96 matched nonzero pairs, 24 anchor-only quiet pairs, 384 arbitrary positive mixed-input pairs, and 101 mixed eigenpopulation checks (485 total non-eigen/equality-control checks). 576 original primitive branch calls, 192 original full-closure calls and 768 common post-P0 suffix calls (1,536 total), all passed. Maximum residual 3.9968028886505635e-15. The equality theorem and necessity of scalar anchor mass are analytic; the finite experiment is a verification, not a sampled physical process.

Reproduce with python audit.py (NumPy). All remote source bytes and actual local stdout verified: audit 81f2432a91e1f99732fe4e56d0b6c7297b9fd121; result 4499a17d61f10901bd51b10765b58b7d90e85830; dependencies as above.

## Disposition

DERIVED conditionally: in the stated same-carrier CPTP completion class, the anchor population is forced by trace normalization once the active compression is fixed. Complementary completions yield exactly matched normalized active rays only on a common eigenspace of H, and the stock branch reader uses their differing mass without a separately attached first-event label. Conditioning on P0 success consumes the distinction. This is not a derivation that the contraction dictates such a physical completion; the alternative writer calls and subsequent reader invocation are assembled by the diagnostic, and the full qutrit states do not reconverge before the read. Neither the physical origin of the rank-three open channel nor an actual event-to-receiver coupling has been earned.

Next first unsupported premise: find an inherited occurrence that fixes the actual completion/anchor relation and invokes the same consumer, or show an exact obstruction to the necessary state-level completion inside the declared closed qutrit class. Do not supply a choice between complementary channels, an absorbing environment, new record, or subsequent outcome as a derived law. Preserve original fixed quiet and provenance controls. Native bridge NOT_DERIVED.
