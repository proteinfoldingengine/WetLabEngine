# Event-first decoding: exact support recovery does not always identify the affected relation

**Status:** exploratory GPT-only source execution and exact finite audit. Native bridge NOT_DERIVED. No Gemini, CI, external review or physical experiment. Continues PR318 and the user's direction to remove supplied explanatory premises.

## Source and new question

Credit the original October [miss_event producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/miss_event/producer.py), which already decodes an atomic support change from singleton/pair miss-count differences without identifying its row address. The earlier independent checker explicitly marks root_address_decoded=false. The present test asks whether the exact decoded change plus the **complete named poststate and affected parent** suffice to identify a source event's structural address and its effect on another entity's actual raw deletion menu. This is an event-first diagnostic rather than a normalizer selecting a preferred anchor before a loss.

Original producer.py is copied byte-identically as miss_event.py, blob bf314fa82f3dc7a59a90a5d80c133b91399a0fb1; pins.py blob 1fd993972e539a91bd04f0412bcebb1a9886684d. These files are hash-verified and executed. Original v16.26 atomic/cover semantics (engine.py blob c10ac57f988a439144e21898bd2b33ece0838a9b) are independently reconstructed for ordered indexed prefix views covering a fixed carrier. A local copy attempt of that engine did not match its pinned Git hash, so it was excluded from the execution. No original receipt verifier or full original engine run is claimed.

The diagnostic transposes the native membership carrier at a named parent: for each child c, S_c is its set of holding views. The original field/decode operates on this family of supports, not on an asserted physical measurement. The parent, complete indexed posttable, and the actual field difference are given to the reconstruction; their native availability is NOT derived.

## Exact inverse address criterion

A committed legal loss of label s at child c transforms S_c to T=S_c minus {s}. For nonempty H of size one or two define the miss field M(H) as the number of child supports disjoint from H. Its difference for this event is

    D(H) = 1[s in H and H intersect T is empty].

The existing decoder recovers s, S_c and T from the supplied D. The parent v is known; its named adopted children and all indexed postviews Z are given. The complete set of candidate addresses is

    A(Z,v,s,T) = { c : parent(c)=v, S_c(Z)=T, v in Z_s }.

For a decoded legal loss, T is nonempty and does not contain s. Restoring s at any candidate child yields a prefix view, because s holds its parent; s cannot already hold a descendant of that child in the poststate. The restored incidence is therefore a legal own-tip, union-preserving deletion back to the same Z. Conversely any legal loss consistent with the decoded fields must have this form. Hence unique address recovery is equivalent to |A|=1. No preferred index or order is used. This is a reconstruction theorem conditional on the granted data, not a new native binding mechanism.

Every candidate's prior child-support multiset is identical: replace one copy of T by T union {s}. Thus the complete unordered before and after miss fields (even all degrees), local minimum cover number and original local cover-rise trigger agree across all candidates. This stronger ambiguity cannot be repaired by adding higher-order unnamed support moments. It is not a claim about records explicitly identifying a child.

## Exact effect on the raw receiver menu

Let M_r(Y) be all legal own-view single-incidence losses for another view r != s. Only legality/admissibility, not compulsory progress, an executed response, or a readable physical rejection, is meant by menu.

A source loss can only remove a raw legal deletion from another view's menu, because that view's own tip/ancestor structure is unchanged and its exterior coverage only decreases. The only possible removal is r's deletion of the same c. It is removed precisely when T={r} and c is a global leaf of the carrier. If T has at least two members, exterior coverage remains. If c is internal and T={r}, every descendant is held by r by nonempty coverage and prefix closure; hence c was not an own-tip of r before the loss. Therefore the effect is either {(r,c)} or the empty set. The exact original event address resolves this relation without a supplied receiver destination when a removal exists.

## Explicit structural ambiguity

Tree parents (-1,0,0,2), two views. Label s=0, receiver r=1. c=1 is a global leaf; c=2 has child3. Prestate A=[3,15] loses child1@view0; prestate B=[5,15] loses child2@view0. Both reach [1,15]. Receiver starts identically in both and stays unchanged. Both events are legal and preserve full cover profile; both local triggers false. At parent0 the decoded support is {0,1}->{1}, and D=(1,0,0) in the original query order in both. Full prior support multiset at the affected parent is the same. The available record, named parent and complete named endpoint agree. Nevertheless A withdraws receiver1's previously legal deletion of child1, while B changes no receiver raw deletion. Candidate children 1 and 2 are structurally inequivalent; this is not simply a relabeling ambiguity. A downstream rule restricted to this diagnostic record cannot determine even whether the receiver's bare operation menu changed.

This is not a matched complete initial receiver-access test if the receiver is granted the *pre-event menu*: that menu already differs in these two preparations. No initial blindness or physical activation is inferred.

## Executed census and fixed control

All covered ordered triples for parents (-1,0,0,0), (-1,0,0,2), (-1,0,0,1,1), (-1,0,0,0,1,1), and ordered quadruples for (-1,0,0,2). Each admitted loss is tested using the original field/decode functions; every compatible address is reconstructed, replayed and compared. 27,389 event instances, 32,041 candidate checks, 22,863 unique addresses, 4,526 ambiguous addresses, 2,724 event instances with ambiguous exact receiver-menu change, 210 ambiguous even as to whether any receiver menu change occurred. Every event's local trigger is invariant across candidate addresses. 16,410 actual instances remove a receiver deletion; 5,960 have the original local cover-rise criterion. Counts are event instances, not independent collision groups or empirical probabilities.

Preserve fixed active A=[1,23,47], loss2@2, quiet B=[5,23,43], loss2@0, both reaching [1,23,43] on (-1,0,0,0,1,1). The original decoder distinguishes these different events (lost label2 versus label0, prior support masks6 versus3, common remaining mask2). But in both cases the same raw receiver deletion 2@1 becomes forbidden. The raw menu change therefore does not meet selective active/quiet. A separate already-at-poststate has the same final raw menu; no occurrence-dependent invocation is implied.

## Next gate and reproduction

The previous normalizer supplied the anchor before the event. This decoder derives the changed holder set after the event, and on a unique candidate it also derives the affected address given the diagnostic posttable. It does not derive that the posttable or field difference is available to a native receiver, and the explicit collision proves that aggregate content alone can be insufficient for structural event binding. Preserve the actual occurrence's child/lineage association, or derive an existing record that uniquely identifies it; do not add another unnamed moment or treat an offline decoder as a physically available consumer. To achieve the stronger user target, find an inherited live operation that consumes such a provenance-bound distinction without a fresh call, supplied recipient or future endpoint.

Run python audit.py using the unchanged pinned decoder dependencies. Executed audit blob a307ab9e95fbe6312bfb11b4367ce07ae90a16b2; full local stdout blob 0ed9b399675f03d798dfaf667f56c0ebdd7f79db. Compact summary transcribed from that run. No original engine/verifier execution, external review, CI, native quiet pass or physical-law promotion. Native bridge NOT_DERIVED.
