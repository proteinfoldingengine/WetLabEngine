# Sharp membership-reference capacity at an exact-rank M9 boundary

Date: 2026-12-03 America/Phoenix  
Status: analytical theorem for independent whole-argument review  
Parent result: reviewed erased-marker symmetry boundary at science `e5182c3d7d9c88fa60957926b53a2511b7ec0bb7`  
Scientific classification: necessary mathematics for the receiver-reference obligation; no native reference writer claimed

## 1. Motivated target

The reviewed erased-marker M9 example retains a descendant permutation after the initiating parent marker is gone, but its returned terminal carrier is isomorphic under a sibling swap. One shared reference on an affected leaf would distinguish that transposition.

This result asks the narrow next question: if such a reference must be represented only by an additional inert membership role on the existing parent/leaf carrier, what capacity does it require?

The theorem does not cover arbitrary relational references, grade structures, additional sites, changed rank, or a supplied external label.

## 2. Exact-rank disjointness theorem

Let a parent have exactly (h) nonempty leaf rows (L_1,ldots,L_h). Assume the covering number of those rows is exactly (h): every set of roles meeting every row has at least (h) elements.

Then the leaf rows are pairwise disjoint.

**Proof.** If one role (r) lies in two distinct rows, (r) covers those two rows. Choose one role from each of the other (h-2) nonempty rows. These at most (h-1) roles cover all (h) rows, contradicting covering number (h). Therefore no role can be shared by two leaves. ∎

At the factual M9 parent-step boundary, each leaf has a distinct active data role. A role intended to anchor leaf identity independently of the current data assignment cannot reuse any of those data roles.

## 3. Unary membership-reference lower bound

Model one independently recognizable leaf anchor as a role that:

- is held on its anchored leaf throughout the relevant route;
- is nested upward, so it is held by the parent and its ancestors;
- is independent of the active data-role assignment;
- is recognizable as the same reference across the compared arms.

By pairwise disjointness, one anchor role cannot be shared across two leaves. By independence, it cannot be one of the (h) active data roles. Thus every independently recognizable anchored leaf requires a distinct additional role at the parent.

Therefore (t) unary membership anchors require at least (t) additional parent roles in this model.

This is a capacity lower bound, not a proof that a native writer supplies those roles.

## 4. Exact residual symmetry and assignment count

Assume the active data roles are fixed or otherwise distinguishable and may be assigned arbitrarily to the (h) symmetric leaves. There are (h!) labeled assignments.

If (t) leaves have independently recognizable anchors, the remaining (h-t) unanchored leaves can still be permuted freely. Each symmetry orbit has size ((h-t)!), so the number of distinguishable assignment classes is

[
rac{h!}{(h-t)!}.
]

Consequences:

- one anchor distinguishes a transposition involving its anchored leaf;
- (t) anchors leave an ((h-t)!)-fold sibling symmetry;
- to distinguish every assignment in this unary scheme requires (h-1) anchored leaves and hence at least (h-1) additional parent roles; the final leaf is fixed by elimination.

If the anchor roles themselves are anonymous under the permitted role symmetry, their contextual identity must also be retained. Merely adding interchangeable tag labels does not create an operative reference.

## 5. Tight read-compatible padding construction

For each of (t) anchored leaves, introduce a fresh fixed role (a_i). Hold (a_i) on that leaf, its parent, and the required ancestors for the entire otherwise unchanged route. Do not schedule a loss of (a_i).

This realizes the lower bound within the unary membership model:

1. **Leaf rank.** The anchor roles are private to their leaves. The leaf rows remain pairwise disjoint, so their covering number remains (h).
2. **Parent cover.** If a parent-level cover uses (a_i) to meet the marked row, replace it with any original/data role in the same row. Hence adding the private tag does not reduce the parent covering number; the original cover remains available, so it does not increase it.
3. **M9 spare selection.** The tag is active below the child root, so it lies in the descendant-active set and is removed from `before[i]-active). It is never selected as a spare.
4. **Clearance commutation.** No tag loss is scheduled. The existing M9 clearances act on the original data roles and commute with the fixed private padding.

Thus one fresh role per anchored leaf is both necessary and sufficient for this specific inert-unary representation, provided the role identities themselves are physically retained.

## 6. Saturated factual boundary

At the displayed erased-marker terminal parent site 9, there are three active leaf roles and exactly those three roles in the parent holding. Within the fixed (h=3), exact-rank carrier, there is no fourth role available to provide even one independent inert unary anchor.

Therefore the required reference cannot be inferred from unused membership capacity already present in that factual return. It would require:

- at least one additional role for the particular transposition;
- two additional roles to distinguish all (3!=6) assignments in the unary scheme; or
- a different inherited reference relation not modeled by inert membership tags.

## 7. Scope and next source question

Derived:

- pairwise disjointness at exact cover rank (h) on (h) nonempty leaves;
- the (t)-role lower bound for (t) independent unary membership anchors;
- the exact residual-symmetry count (h!/(h-t)!);
- tightness of the bound by private fixed padding;
- read compatibility of that padding with the existing M9 local-spare consumer;
- saturation of the displayed (h=3) terminal parent against this representation.

Not derived:

- a stock writer for the anchor roles;
- physical identity for otherwise interchangeable tag roles;
- an inherited non-membership reference, grade reference, or birth/current register;
- a native consumer that observes the erased-marker permutation;
- executed P1 source→marker correspondence;
- event/state/record correspondence or the physical bridge.

The exact next archive question is whether an existing operation already maintains a non-saturated provenance-bound reference relation on the same nested object. Adding the tight padding by hand would be a conditional extension, not a native derivation.

The later author checks of permutation classes, 10,125 padding placements, and 40 sharing controls are excluded from this theorem and are not treated as a prospectively frozen numerical campaign.

## 8. Exact inspected evidence

- Reviewed erased-marker result: https://github.com/proteinfoldingengine/WetLabEngine/pull/227#issuecomment-7394832501
- Author analytical capacity note: https://github.com/proteinfoldingengine/WetLabEngine/pull/227#issuecomment-7395024439
- Archived M9 consumer: `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py`
- Independent M9 checker: `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/verifier.py`
