# A single source bit changes which exterior gain preserves exact cover rank

In the [reviewed four-child example](V1653_COMPLEMENT_CLEANUP_PERSISTENCE_REVIEW.md), one exterior membership bit changed the stock cleanup. The question here is what the information itself allows without any choice of child order. We derive a constraint on a **different fixed root**, exterior site 6, and distinguish it from the behavior of the original binary receiver at site 2. [Team challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7467498163) · [Exact replay](v1653_last_joint_absence.py).

## Exact invariant test

For every distinct pair of roles x,y, let W(x,y) be the child roots which lack both. At minimum cover rank three every W(x,y) is nonempty. Adding a single role x at root i cannot increase cover rank. It preserves rank three iff it does **not** remove the last member of any W(x,y): the only witness sets it can change involve x, and a pair covers the root children iff its witness set is empty. This statement treats child/role names merely as labels; it assumes neither a child scan nor a particular choice of permitted move. Under gains alone any witness set is nonincreasing.

For the matched row supports (1,3,2,8) and (5,3,2,8), bits encode roles 0–3 and the rows are physical sites (1,2,5,6). Both arms have rank three; the source gain of role 2 at site 1 is the only difference. Site 6 is unchanged, holding only role 3. **Adding role 2 at site 6 is rank-three admissible in the source-absent arm, and not admissible in the source-present arm.** In the latter, site 6 is the last joint absence of {1,2}; after the candidate gain that pair covers all children. This is a genuine constraint on a remote site's admissible action, not a rule selecting or sending the action. In contrast, the same role gain at the binary receiver is rank-three admissible in **both** arms. Exact preservation alone cannot explain why the original planner does it in just one early-cleanup arm.

Complete monotone rank-three closure independently checked against the stock rank function gives 17 versus 5 reachable rows and 4 versus 2 maximal rows. The site-6 gain occurs in one maximal state in the first arm and none in the second. It is possible, not forced, in the first. The prohibition in the second persists while only gains occur, because a lost joint-absence witness cannot be restored by additional gains.

## Where the stock guard supplies extra freedom

After unique-owner cleanup, every role is absent at exactly one child. If every role were absent at the same child, that child would be empty, contrary to the inherited width bound. Some pair of roles therefore has different absent children, so the pair covers all children. No single role covers them. Hence this phase ends at **rank two** on any admitted cleanup with nonempty roots, independently of ordering. Starting at three, the stock rank-three branch uses its permitted deviation rather than enforcing exact preservation throughout.

We verified 576 complete matched stock calls, one pair for every child and palette presentation. In the 48 pairs with the earlier binary-receiver contrast, the source-absent write at that receiver actually occurs 3→3. For exterior site 6, classify the first actual gain of role 2:

| Source arm | 3→3 | 3→2 | 2→2 | No gain |
|---|---:|---:|---:|---:|
| Absent | 120 | 0 | 348 | 108 |
| Present | 0 | 96 | 360 | 120 |

The theorem is about exact rank in the native combinatorial invariant; the observed stock operation uses a weaker guard. No new scheduler, conservation postulate for physics, transported grade, or receiver-owned provenance is asserted.
