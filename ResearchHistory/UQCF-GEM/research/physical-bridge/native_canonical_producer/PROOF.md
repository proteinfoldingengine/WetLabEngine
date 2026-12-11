# Typed argument: a state-derived indexed producer and its physical boundaries

## 1. Objects and levels of the claim

A star has a root0 and children1,2,3. Its three indexed views all contain the root. Each child belongs to a nonempty subset of the views. Encode a view by its vertex bit mask, and write a full state as the ordered triple of view masks. The local cover q is the smallest number of views whose union contains every child. A primitive step adds or removes one child-view incidence while preserving nonempty child support. There is no physical clock or spatial metric in these definitions.

The original v16.43 algorithm takes indexed structures. The result established here, if the frozen checks pass, concerns an existing indexed program: the actual source of its target, the caller that binds a transition to that target, adoption inside its working state, and a subsequent read/write. A physical interpretation additionally needs the supplied carrier, meaningful label/order relations and fixed quiet condition to be justified. The bounded original execution does not automatically discharge those premises.

## 2. Complete finite universe and independent checks

Each of three children has seven nonempty subsets of the three views, independently. Hence the full state set has343 members. An independent reconstruction may instead enumerate all three tuples of root-containing view masks whose union is the four-vertex carrier. These two descriptions give the same exact identity set, not merely matching counts.

For one child, the nonempty three-bit cube has nine edges: twelve cube edges minus the three incident to the empty support. Fixing the other two supports gives49 choices, and there are three changed-child coordinates. The complete undirected primitive graph therefore has1323 edges. The checker reconstructs these edges by pairwise incidence difference, independently of the producer's support-recursion and addition masks.

A state has q1 exactly when the three child supports share a label. For a specified label, each child has four supports containing it. Inclusion-exclusion gives 3*4^3 - 3*2^3 + 1 =169 states. If q3, no view can hold two children, since that view plus one holder of the remaining child would give a two-view cover. Thus the three supports are distinct singletons, giving six packed states. The other168 states have q2. These calculations are analytical coverage expectations; the committed result files must also establish all identities and profiles independently.

The original star theorem supplies a general proof of exact-q connectivity except in the fully packed case. This replay does not re-prove that theorem by finite enumeration. It checks the complete selected graph, all components and all15 packed component pairs. For this star only the root profile can deviate; three independently defined scalar objectives still remain separate quantities, even though B1, Binf and Bs each have minimum1 between distinct packed states. Their lower bound follows from isolation in the exact-q graph, and an original swap supplies the upper bound. LEX is a separate diagnostic.

## 3. The producer that actually binds the parent relation

Original `producer.produce` enumerates every state in its graph and reads that state's q from the graph's attained profile. It passes the actual state and derived q to original `normalize`. For m=k=q=3, contraction and palette replacement are identities. The packed branch constructs the target

\[
C=(3,5,9),
\]

meaning child1 in view0, child2 in view1, child3 in view2. This target is created inside the original normalizer. It is not an endpoint supplied by the replay caller.

The normalizer then calls original `graph.proof_path`. That function owns a copied full membership list named `state`. For each child, it reads the target holder, finds the child currently carrying that holder, derives the two ancestry branches and executes its existing addition/deletion sequence. Each primitive changes `state`, appends a copy to its path, and leaves the changed working list for the next iteration. The target, caller return relation and loop context predate the nominated occurrence. They are real original pending context, not a new record created by the audit.

For initial [9,3,5], the first swap gives

\[
[9,3,5]\to[9,11,5]\to[11,11,5]\to[11,9,5]\to[3,9,5].
\]

The last step removes child3 from view0. Its before-state has minimum cover {0,2}; after the loss the three child holders are distinct. The affected cover therefore rises2 to3, and the receiver view2 remains mask5 across the loss. The original next loop reads the adopted [3,9,5], finds child3 as the donor for the required holder, and first adds child3 to view2:

\[
[3,9,5]\to[3,9,13].
\]

The rest of the existing second swap reaches C. The audit supplies no intervening command, endpoint, receiver index, donor dictionary or receipt-reading consumer. This is a concrete positive answer for an occurrence generated inside the existing canonical-normalization frame.

The trace must distinguish the fifteen `proof_path` calls made by original `graph.build` for component-pair certificates from the six calls owned by `normalize`. It also must distinguish mutation inside `proof_path` from its caller's input copy and the outer campaign's eventual certificate. The source does not overwrite an external physical system merely because it returns a verified route. The ordinary and observed complete producer outputs must agree. Stable observation tokens describe runtime object continuity; they are not proposed native physical registers.

## 4. Authentic event preservation does not carry every caller with it

Original v16.26 `factor` accepts a monotone pair of full view collections. On any legal single-deletion pair from the packed paths, its only required step is exactly that deletion. It invokes original `atomic`, adopts the returned after-state, and terminates because the supplied monotone endpoint has been reached.

Consequently the canonical continuation and this standalone factor execution can share the entire authentic primitive receipt and adopted table, while only the first has a remaining canonical-normalization action. This is not a failure of determinism from complete native state: the original active frames differ. It is a failure of the proposal that the reduced pair (complete primitive receipt, current membership table) alone identifies every native continuation.

The controls preserve every field of the receipt, including before/after views, parent, source index, child, local and global covers, delta and trigger. They do not precompensate the state, erase the accepted event or use an idle replacement. All fourteen losses predicted across the six packed paths belong to the frozen control universe, including losses that terminate the normalizer. A true strict-rise bit is therefore neither an independent caller authentication nor a universal instruction to perform another write.

This packed event rises from q-1 to q. It is not the v16.39 conditional decoder premise r to r+1 relative to the retained exact endpoint cover. The static decoder appendix proves a useful information-sufficiency result under its own native-frame premise; it cannot be transferred to this phase by matching a numerical trigger alone.

There is a further distinction inside the canonicalizer itself, recorded prospectively in PRIOR_KNOWLEDGE_UPDATE.md before first execution. The other three-cycle input [5,9,3] reaches [3,9,5] by deleting child2 from view0, with before-state [7,9,5]. The designated [9,3,5] input reaches that same state by deleting child3 from view0, with before-state [11,9,5]. Both then make the same next gain, child3 in view2. The original next swap reads current labeling against the canonical target; it does not read the distinguishing lost-child receipt.

The independent secondary analysis groups every strict loss in the already frozen six paths by its complete adopted state, retaining every receipt and next action or stop. This gives constructive credit to original frame ownership while avoiding a claim that the receipt's distinction causes the canonical continuation. Different authentic receipts are allowed to have the same consequence under a physical law. The agreement therefore does not refute all such laws; it shows that this endpoint-free canonicalizer does not, by this example, recover the earlier v16.39 reciprocal receipt-sensitive mechanism. The new bot's much larger eleven-domain counts are outside this independently checked universe.

## 5. What the label-permutation calculation proves

Let N(s) be the original complete normalization path, with its fixed integer-label conventions. For any packed input s, its endpoint is C. Let pi permute the three view labels, acting on every full state and therefore on paths. Then

\[
\operatorname{end}N(\pi s)=C,
\qquad
\operatorname{end}(\pi N(s))=\pi C.
\]

The three entries of C are distinct. Therefore pi C=C only for the identity permutation. The complete six-by-six diagnostic must consequently yield six endpoint-equal comparisons and thirty endpoint-unequal comparisons. Unequal endpoints also imply unequal paths. For identity pi the paths agree exactly. In particular N(C) is an identity path, but a nontrivial relabeling of C is sent through a nonidentity path to C.

This is a theorem about the implemented indexed map, not an error in the original star theorem. A canonical representative is useful in mathematical verification. If index order is part of the physical native structure, its meaning is an additional relation premise, and permuting states while holding that structure fixed changes the context. If labels are merely names for the same physical situation, the unchanged map fails the corresponding equivariance requirement. Alternatively, canonicalization can be treated as a change of representation, but its intermediate membership edits cannot then be counted without further argument as physical interactions. The test does not rule out all equivariant deterministic maps or all covariant probabilistic laws.

This supplies a precise limit on the new positive result: the endpoint is internally constructed, but its construction uses inherited numerical priority. The source has not derived that priority from the accepted occurrence or from an intrinsic record available to the receiver.

## 6. The fixed quiet event occurs inside another original normalizer

The fixed tree has parents (-1,0,0,0,1,1). The active and quiet inputs are A=[1,23,47] and Q=[5,23,43], and both accepted losses lead to Z=[1,23,43]. The nominated receiver is view1 with mask23 at this checkpoint. These objects remain unchanged.

Original v16.52 accepts the same shape as ordered tree (((),()),(),()). The representation map sends fixed vertices (0,1,2,3,4,5) to its DFS coordinates (0,1,4,5,2,3). This is a declared input representation map, not an event-derived physical pairing. The current internal profile of Q is (2,2), which supplies the generic API's target profile. The input fixture and invocation are supplied; the original default campaign does not select it.

For identity view order, the original shared-anchor and child-trimming rules choose anchor1 and remove view0's redundant incidence at original child2. The first transition is exactly the approved quiet occurrence Q to Z. The existing enclosing operation subsequently performs role transport, whose first five full states in fixed coordinates are

\[
[5,23,43]\to[1,23,43]\to[3,23,43]\to[19,23,43]\to[19,7,43].
\]

The first post-loss gain is in view0. The nominated receiver view1 first changes at edit4, losing original node4, three primitive moves after the quiet loss. This distinction is essential: merely finding a write somewhere would not by itself prove a failure of the nominated receiver's quiet condition.

Original palette order is part of this generic operation's context. Its interface lemma transports that order under relabeling. Accordingly, for each permutation pi the actual test passes order=(pi(0),pi(1),pi(2)) and checks receiver pi(1). It does not reset numerical order and then call the changed frame the same presentation. All six transported executions are checked against the transported fourteen-state hand path, complete primitive legality, profile values and original generic verifier results. Any source failure or partial route must remain visible.

This is a strong route-specific negative control if replayed: the authentic quiet receipt can be natively owned and consumed by a continuing operation, while the receiver fails quietness. Thus genuine ownership and legal bounded-profile continuation are not sufficient for this physical contract. The result neither refutes the original normalization theorem nor proves that no different original producer can preserve the quiet family. No quantum quiet claim follows from it.

## 7. Earlier pruning and current obligation

The static early-source appendix gives another genuine producer: for an actual prefix-retention inclusion and the same extensive grade, `Pruning.ancestor` computes the nearest retained ancestor, and `aggregate` constructs its direct-image grade. Original response code uses an aggregated grade in a later coarse solve. The existing P1 typing document already proves the conditional uniqueness of this action, so this is a source identification rather than a new general theorem.

The fixed event does not shrink the union carrier: another unchanged view still holds the removed child. A union-carrier interpretation therefore gives an identity pruning. Interpreting the changed source view as its own prefix carrier does give a genuine pruning, but its resulting grade belongs to that carrier; this does not by itself identify or activate another indexed receiver. Those are bounded typing observations about the inspected route, not an exclusion of every possible richer native object.

The remaining physical obligation is now concrete. Find an existing rule that owns the actual accepted occurrence on the continuing native domain, derives or authenticates its operative relation without unearned presentation priority, invokes and consumes the inherited action, and preserves the declared quiet family. An original pending frame is eligible evidence. A supplied endpoint is no longer necessary in the canonical example, but neither canonicalization nor a correct prefix pushforward alone establishes the full fixed-quiet interaction law.
