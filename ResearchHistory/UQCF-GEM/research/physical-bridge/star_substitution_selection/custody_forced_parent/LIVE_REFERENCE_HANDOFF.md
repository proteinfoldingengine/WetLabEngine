# The smallest change that forces the first anchor to switch under every presentation

On the fixed seven-site relay, a source can exchange two **empty** holdings and thereby determine which positive original each receiving tip sends to its parent. The old and new source holdings differ. Every original unit has exactly the same owner at entry in both preparations. Two primitive edits suffice and are necessary to **force a change of the first ternary anchor under every common presentation**. This sharpens the earlier relay, which had already demonstrated presentation-independent propagation after a supplied positive source cut. [Earlier relay and arbitrary-depth extension](NESTED_REPETITION.md) · [Two-edit registration](TWO_EDIT_REFERENCE_PLAN.md)

## Why one edit cannot suffice

Fix a ternary rank-two read, its three physical child sites, and its role set. A candidate consists of an unordered pair of those children and a role held at both. The archived v16.52 reader selects the first pair with any candidate and then the earliest common role in its palette. Any candidate can be selected by putting its two children first and its role first. Consequently, for two admitted tables with at least one candidate each, **some common presentation selects the same physical pair and role if and only if their candidate sets intersect**. Necessity follows because that output must belong to both sets. Sufficiency uses the same pair-first and role-first orders on both. This argument permits arbitrary child and palette permutations and fixes the read site. At the first reached middle-rank read the relative order of the surviving roles is inherited from entry. [Proof for the original worker](FIRST_ANCHOR_INPUT.md)

One incidence gain can only enlarge the candidate set, and one loss can only shrink it. An edit outside the three rows leaves it unchanged. Provided both tables still admit the read at that site, the smaller nonempty set supplies a common candidate. One primitive edit therefore cannot force a different first anchor in every presentation. This bound concerns a comparison of two entry tables. It says nothing about a single edit changing a later cut or changing the first anchor in a fixed presentation.

## An attaining intervention that leaves every original in place

The root R has children A,B,C. A has children U,V,Z. At entry R holds x,y,z,w; A holds x,y,z; U and V each hold x,y; Z holds z; C holds w. B holds one empty role. Start all roles with one original at every site. Prune to the specification with x and y still held at B. Lose x there while y covers B, regain x empty, and lose y while x covers B. Both originals born at B in these roles now belong to R. This is the x preparation. At B, gain empty y and relinquish empty x to reach the y preparation. All other incidences, all role/site masses and all individual original-owner maps agree between the two entries, treating an absent role's mass at a site as zero. The root and A have cover number two at each of the three tables.

| Empty role held by B | Only outer candidate | Inner selected role at U,V | First loss at each tip |
|---|---|---|---|
| x | A,B share x | x | U's and V's own y originals each go to A |
| y | A,B share y | y | U's and V's own x originals each go to A |

A belongs to the unique outer pair. Its width is two and the outer palette has four roles, so the original recursion puts the outer anchor first in A's binding. The only intersecting inner pair is U,V. Both hold x and y, so they select the inherited first role, keep it, and lose the other. Each still holds its own original for the lost role. The recipient A follows from the supplied tree. The passage through A uses the ordinary nested call.

All 864 paired presentations passed, covering all 6 outer orders, 6 inner orders and 24 role orders. Each of the 1,728 complete stock paths was checked with the separate v16.52 verifier, then replayed through the v16.26 atomic loss and receipt verifier while tracking original identities. The order of the two tip deliveries may vary. The two sets of delivered originals differ at every presentation.

Two supplementary controls further restrict an origin claim. The archived positive gluing routine finds a common nonnegative source at **all three** source tables, including the intermediate where B holds both empty roles. Thus restoring compatibility gives no reason to initiate the exchange. At B the stock `replace_role` operation realizes the exact two edits when called with the ordered source and replacement. Reversing those operands realizes the opposite exchange through the very same middle table. At that middle table, swapping x and y fixes all holdings and labeled masses up to role renaming, and exchanges the two possible losses. Current holdings and original custody alone cannot equivariantly choose a single one of those losses on this symmetric state. A history-sensitive physical law would need an accessible distinction that survives to its next consumer. [Code](two_edit_reference.py) · [Exact output](two_edit_reference.json)

## Separating current reference membership from its custody

A second test used a fifth role s at B. In the three arms s was present with its original, absent after losing it to R, or present again with zero mass after reacquisition. The absent and reacquired arms agree on **every** original owner. The initially present and reacquired arms agree on **every** holding; their full stock membership paths match for each common presentation, even though the owner of B's s original differs. This is a separate controlled preparation of the reference layout, without the previously supplied repair step. [Reference comparison registration](LIVE_REFERENCE_PLAN.md) · [Earlier same-table grade reversal](REFERENCE_REVERSAL.md)

With B holding x,y and optionally s, and C holding w alone, reintroducing empty s changes the first role edited at B from x to s in six of the twelve tested presentations. Neither twin's first loss changes in any of the twelve.

With B holding x and optionally s, and C holding w,s, reintroducing empty s changes both twins' positive first losses in **three of twelve** presentations. For outer order B,C,A and palette s,w,z,y,x, the absent arm selects B,A/x, then U,V/x; the two y originals go to A. The reacquired arm selects B,C/s, leaving A outside that pair; A's ordinary palette selects U,V/y and the two x originals go to A. Other transfers can occur between entry and the inner read. The exact matching of all original owners applies at entry. For this control the inner order was fixed and the twelve presentations were the six outer orders paired with two opposite palettes. These fractions count enumerated cases. [Code](live_reference.py) · [Recorded reads, source edits and deliveries](live_reference.json)

## Remaining physical question

A receiver can use a silently changed holding to perform a positive transfer, even when the source change moves no originals and compatibility holds throughout. The demonstrated response survives every order in the two-edit fixture. Its source exchange, its direction, the hierarchy and the outer invocation are still supplied. The next discriminating case would prepare **identical live holdings**, exhibit the locally accessible record that distinguishes the histories, and trace its consumption by an inherited operation before the first anchor. Neither the two-edit response nor its previously derived repetition supplies that event.

From the repository root, with Python and SymPy installed, run

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
for name in live_reference two_edit_reference; do
  python -B "$audit/$name.py" "$PWD" | diff - "$audit/$name.json" || exit 1
done
```
