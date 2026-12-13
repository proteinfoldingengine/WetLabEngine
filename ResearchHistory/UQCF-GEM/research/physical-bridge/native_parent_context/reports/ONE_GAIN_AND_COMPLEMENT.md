# Admission review: one-gain selection, donor roles, and the complement helper

This companion was completed as a static source/proof audit before the separate bounded parent-context replay. Its no-execution statements describe this companion, not the later execution reported in the packet root. The merged packet source inventory carries the same immutable originals.

## Status and scope

This is a static, same-model proof/source review of Part 2 comments [7632837372](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7632837372), [7633819663](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7633819663), and [7634050277](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7634050277). Their retrieved text is preserved in `COMMENTS_READ_BEFORE_SCOPE.json`.

Original source snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. Nine selected original source identities were checked; the packet root `SOURCE_MANIFEST.json` records byte counts, SHA-256 and Git blobs. The complete original v16.53 helper and relevant enclosing producer, original v16.26 atomic definition, v16.34 adjacency, and v16.54 packet/model definitions were read. Relevant v16.54 consumer and verifier bodies were also inspected.

**No scientific module was imported or executed. No bot execution count was independently replayed. No external review or live native example is claimed.** The combinatorial conclusions below are direct proofs and source deductions, separated from the comments' reported experiments.

## 1. The exact one-gain selector is valid under its stated transition conditions

Let the native state be an indexed family of ancestor-closed views on a fixed finite rooted tree, with fixed union U. An accepted atomic loss removes leaf incidence `(s,l)` from view s. Let p be l's parent, K its children in U, A the pre-loss state, and Z the adopted post-loss state. Assume

`tau_p(A)=1`, `tau_p(Z)=2`.

Write `H_j=Z_j ∩ K`, the children held by view j after the loss. Define

`C(Z) = {(j,c): K \ H_j = {c}}`,

and the admissible non-source compensation set

`R(Z,s) = {(j,c) in C(Z): j != s}`.

Then R is exactly the set of single non-source incidence gains for which adding the gain immediately before the same incidence loss gives a two-edge path with the old full local-cover profile at all three states.

### Proof

Since the loss changes only view s and no post-loss view covers K, the pre-loss one-view cover must be s alone. Thus `A_s ∩ K=K`, and `H_s=K\{l}`. Every other view is unchanged.

A non-source gain must create a one-view cover after the loss. The changed recipient j therefore had to lack exactly the child c being added. This proves necessity. A gain outside the affected child set cannot repair its cover coordinate.

Conversely, suppose `j != s` and `K\H_j={c}`. The two-step route is

`A -> B=A+(j,c) -> E=B-(s,l)=Z+(j,c)`.

The premise forces `|K|>=2`, so j already holds another child of p and therefore p itself. Adding c is ancestor-legal. It creates no descendants in j, preserves U, and does not alter leaf legality in source s. At B the original full source view s remains, while at E recipient j covers K. Hence the affected coordinate remains one throughout. Only incidences of children of p are changed, so all other local-cover coordinates remain unchanged. Both edits are nonidentity and affect distinct views.

This is compatible with original v16.26 `atomic` (`engine.py` 24–26) and the exact-profile adjacency written in v16.34 `producer.py` 25–26. The latter is an adjacency predicate on supplied states, not a live path producer or event handler.

Since `(s,l)` is always in C, a unique non-source compensation exists exactly when C contains two members. No minimum-cover tie-break is required to calculate R. Zero and multiple candidates remain genuine alternatives; the theorem does not supply a unique action in those cases.

### Typed-event limitation

The source incidence deleted in B→E is the same index/leaf pair as in A→Z, but it is a different typed state transition. Its local change is one-to-one rather than one-to-two. Therefore the theorem supplies a legal **pending-loss** compensation path; it does not replace an already authenticated A→Z receipt with B→E or show that an original caller executes the precommit path.

The post-loss gain Z→E restores the old coordinate, but that edge itself changes the profile from two to one. It is not an exact-profile edge inside Z's current fiber.

## 2. Necessary donor restriction and the role of the retained source index

Original v16.54 represents each child c by a row `S_c={j:c in Z_j}` of view labels. `Path.packet(x,y)` in `model.py` 70–73 adds x to every original row containing y. `shadow` at 98–102 invokes that operation and returns its endpoint.

For a candidate `(j,c)` in R, the packet with recipient j and donor d makes **exactly that one gain if and only if d currently holds c**:

`shadow(S, pair=(j,d)) = S + incidence(j,c)` iff `d in S_c`.

Indeed, j already holds every other child, so all other attempted packet writes are no-ops. If d lacks c, every child d holds is already held by j and the whole packet is identity. If d holds c, precisely that missing membership is written. Union preservation guarantees at least one such donor. Every eligible donor has the same endpoint, and `{j,d}` is a minimum two-view cover of the post-loss child family.

**The actual loss source s is not generally a valid packet donor.** It is valid exactly when `c != l`, because `H_s=K\{l}`. When the unique compensation adds the lost child l to another view, a different donor is necessary.

### Exact counterexample to using the loss source as donor

Take a three-leaf star with child names a, b, c and three indexed views. Suppress the common root in this notation:

| State | View 0 | View 1 | View 2 |
| --- | --- | --- | --- |
| Pre-loss A | {a,b,c} | {b,c} | {a} |
| Post-loss Z after losing a from view 0 | {b,c} | {b,c} | {a} |

The loss is legal and preserves union; local cover changes one-to-two. The unique non-source compensation is add a to view 1. Donor view 0 lacks a, so `packet(1,0)` is identity. Donor view 2 holds a, so `packet(1,2)` gives the unique gain.

This is an analytical counterexample, not a newly executed fixture. With parents `(-1,0,0,0)` and a,b,c labelled 1,2,3, its masks are pre-loss `[15,13,3]` and post-loss `[13,13,3]`.

### What source index distinguishes

Swap views 0 and 1 in the pre-loss row above and instead remove the same a from view 1. The adopted Z is still exactly `[13,13,3]`. Both receipts have the same removed leaf, parent and one-to-two cover change. The unique required recipients are now opposite: view 1 in the first history, view 0 in the second. Donor view 2 is the same in both.

Thus the retained source index distinguishes **the excluded undo role from the recipient role**. It does not generally identify the donor. Current membership state, leaf, parent and cover values alone cannot recover the correct recipient for both histories. On this fixed two-arm context, retaining the binary source-index distinction suffices to choose between the two recipients; this is not a universal one-bit memory theorem. The argument does not assert that two complete native objects containing different authenticated receipts are identical.

The original default `shadow(S)` does not solve this association. Its ordered minimum cover is `(0,2)` for this common Z, so it writes a to view 0 in both histories. That is the required compensation in one arm and an undo of the actual loss in the other. Supplying an explicit ordered pair derived by a new harness would demonstrate the conditional packet but would add the still-missing binding rule.

## 3. The target-one complement obstruction is exact

Let P be the n view labels and `S_c` the labels holding child c. The complement helper works on `T_c=P\S_c`. By De Morgan's law,

`union_c T_c=P` iff `intersection_c S_c` is empty.

For a valid original child cover, this means that no single view covers all children. A target with cover one has a nonempty intersection of S and therefore fails complement union admission.

Original v16.53 `cover.reconfigure` checks the complement union at **both** endpoints before constructing the path (`cover.py` 3–8). Hence it cannot target a legitimate cover-one repaired state, even when the mathematically correct target is supplied. Capacity and surplus requirements are additional conditions; satisfying them does not remove this union obstruction.

The enclosing original `normalize_four` uses expansion/contraction for root target one or two and calls this complement helper only in its other branch (`producer.py` 234–248). Its first child call checks the exact parent target at 217, before any child-state update. Therefore a raw state at cover two supplied with the old target one meets a source-visible guard obstruction before an incidence write. That source deduction does not reproduce the comment's four-arm/six-order campaign or its other reported lengths.

This is an implementation-domain obstruction for the complement interface. It does not exclude other gain producers or every original pending operation.

## 4. Deduplication forces cover two under the full-union premise

Assume the helper's complement start is admitted, P is nonempty, and the corresponding original views cover every child. Let

`d_j = number of children missing from view j`,

`D = sum_j(d_j-1) = total complement memberships - n`.

Complement union admission ensures `d_j>=1`. At `cover.py` 17 the helper fixes one owner bin for each view label. At 19–21 it removes every other membership of that label. Each removal is an original-side gain, and the owner membership remains throughout, so these removals satisfy the helper's duplicate-deletion guard. The prefix contains exactly D writes.

After the prefix, every view misses exactly one child: its owner. No view covers all children. At least two views must have different missing children, because otherwise that common missing child would be absent from every view, contradicting the original full union; the prefix only adds original memberships. Those two views together cover every child. The cover at the end of the prefix is therefore exactly two.

### Stronger general lower bound

If the initial finite cover number is r, any one view j can be supplemented by at most one holder for each of its missing children. Consequently

`r <= 1+d_j`, hence `d_j>=r-1`.

Summing gives the general bound

`D >= n(r-2)` for `r>=2`.

The comment's `D>=n` for r≥3 and `D>=2n` for a four-child r=4 state are consequences. The latter bound does not require a separate argument special to four children.

### The full-union assumption is necessary

Complement admission alone is insufficient. For example, take two views that both hold only a from K={a,b,c}. The complements cover both view labels and can satisfy capacities/surplus, but both labels can retain b as their sole missing child after deduplication. Original b is then still absent from every view, and there is no finite cover of all K. The theorem's original full-union premise prevents this case.

### Identity-target detour and the meaning of quiet

If target equals start, `goals` equals `owners` (17–18), so the transfer loop is skipped. The final loop at 31–33 restores exactly the D removed complement memberships. The returned path therefore has exactly **2D nonidentity writes** and returns to its initial endpoint.

For initial cover at least three, D≥n>0, so this contradicts **pathwise quiet** if the native primitive states are actually adopted or observed. It does not contradict endpoint equality: the endpoint is identical by construction. Calling it an endpoint-quiet failure would overclaim. Treating the whole detour as one unobserved atomic batch would require an independently justified original batching/observation contract. For cover two, D can be zero, so the helper does not disturb every possible identity-target input.

## 5. What can be deduced for the displayed star fixtures without execution

For the displayed active adopted state `[3,5,9,17]`, each of four views holds one of four root children. There are twelve complement memberships, so D=8. In the supplied target `[3,13,9,17]`, view 1 gains child 3. The removed complement membership was not that label's first owner; therefore owners and goals agree, no transfer is needed, and the target has seven duplicate memberships. The source formula gives a path length of `8+7=15` writes.

For the displayed quiet adopted state `[3,13,1,17]`, missing-child counts are `(3,2,4,3)`, again giving D=8. An identical target gives 16 writes by the theorem above. These are source-based deductions for the displayed endpoints, not a replay of the comments' executions or all presentations.

**Timing correction:** the theorem says the cover is two at completion of the eight-gain prefix. It need not first reach two at write eight. In ordinary view order, the active fixture's first gains add child 2 to view 2, child 2 to view 3, and child 3 to view 0. After the third write, views 0 and 3 hold `{1,3}` and `{2,4}`, already giving cover two. Thus any publication should say “at the end of the eight-gain prefix,” not “first reaches two at write eight.”

The comments' counts of 19,995 losses, 3,227 selected losses, candidate histograms, 5,971 packet trials, four-arm/six-order runs, 12–22 quiet updates, and all 24 presentations remain **author-reported, unpublished execution evidence** in this review. Their claims were read, not independently reproduced or externally accepted here.

## 6. Concrete next original operation and admission decision

Original `Path.packet` is a concrete next consumer that avoids the complement helper's forced deduplication. On a one-deficit recipient and an eligible donor it writes exactly the desired single gain. Original public `mechanisms.packet_family` at 11–17 and `produce` at 325–327 call it and return the original path. Thus no new receiver-writing primitive is needed for this conditional effect.

The caller still obtains its ordered operands from the supplied case identity. Default `shadow` chooses an ordered minimum cover and can select the undo role in the two-history example above. The selected original caller bodies do not read the authentic loss-source role, compute the non-source compensation set, bind an eligible donor, and adopt the full native continuation. A root-support packet endpoint is also not automatically a full-state adopter; supplying that interpretation in a harness must remain explicit.

The concrete next source target is therefore an original producer or enclosing state machine that retains enough occurrence identity to distinguish source from recipient and binds the existing packet or equivalent original single-gain consumer to an available donor. It need not serialize a receipt: an original pending event retained in an active frame can qualify. It must, however, preserve its authentic event type, use an actually available relation, adopt the result, and satisfy the fixed quiet contract.

Admission decisions:

- **Accept analytically, with conditions:** the exact one-gain classifier, necessary-and-sufficient donor condition, source-index role distinction, target-one complement obstruction, deduplication cover-two theorem, and general bound `D>=n(r-2)`.
- **Preserve as unreviewed execution reports:** the bot's enumerated totals and presentation-wide checks.
- **Do not admit as a complete native example:** either supplying the packet operands from the derived selector in a new harness or rerunning the complement helper with a fitted target.
- **No new original occurrence-binding caller found in this selected source inspection.** The original packet is a suitable conditional consumer, not a newly discovered live activation rule.
