# A source cut can force an ordered sequence and leave a count at a distant receiver

In a prepared family, the original v16.26 withdrawal rule has exactly two possible initial writes, both at the same site. Each supplied choice leaves exactly one legal write anywhere at every subsequent nonterminal configuration. The distant receiver starts with identical holdings. Under all maximal continuations it retains a different **number** of labels in the two cases. Reading this distinction requires only its own final holdings. The sequence below describes logical dependencies. The mathematics allows a caller to stop.

## A reference changes how far a loss travels

Start with the root R, internal sites P1 through Pd in a line, and a tip T holding two labels, 0 and 1. At each internal site including R, attach three additional leaves that initially each hold a distinct private label. Give every internal site the union of the labels in its descendant leaves. In this symmetric control the two initial choices are to withdraw 0 or 1 from T. Either choice of label x gives exactly the same sequence of sites, Pd through P1, at each of which the only legal withdrawal removes x. The resulting holdings at matched sites distinguish named labels. Swapping the two label names exchanges the complete histories. [Control and output](forced_withdrawal_chain_expected.json)

For the count experiment replace one private leaf of P1 with a branch H. Its four singleton leaves carry 0 and three private labels. Keep the union rule. This preparation makes the two signals structurally different before the cut. In particular P1's branch through H can support 0 independently of T. All runs use the same preparation within their depth.

| Depth | Sites | Labels | Cut at T | Only possible subsequent writes, in order | Final number at P1 |
|---:|---:|---:|---|---|---:|
| 2 | 17 | 13 | remove 0 | P2 removes 0 | 10 |
| 2 | 17 | 13 | remove 1 | P2, P1 each remove 1 | 9 |
| 3 | 21 | 16 | remove 0 | P3, P2 each remove 0 | 13 |
| 3 | 21 | 16 | remove 1 | P3, P2, P1 each remove 1 | 12 |
| 4 | 25 | 19 | remove 0 | P4, P3, P2 each remove 0 | 16 |
| 4 | 25 | 19 | remove 1 | P4, P3, P2, P1 each remove 1 | 15 |

The smaller count is a positive local record. Once P1 has lost a label, its own holdings certify that T lost 1 in this experiment. The larger count also occurs along the other history before its last write. A receiver seeing the larger count alone cannot tell whether that write is still possible elsewhere. Comparing the two final counts presumes both paths reached a terminal state.

The code gives the archived worker every possible (site, label) pair on every compatible tree at every reachable state, including attempts at the root. It uses the stock verifier for every accepted edit. At depth two it independently reconstructs every frame’s tree set a second way by exact cover of child blocks. It also checks the entire terminal state has zero legal withdrawals. The initial source, all intermediate sites, and the point of termination are read from the legal-move sets. There is no rank filter, supplied endpoint, or tie-breaking between follow-on moves. The historical global cover height stays four in both arms. The old local trigger flag fires at P2 on the arm that stops there and never fires on the arm that writes P1. A trigger flag therefore cannot be the instruction that runs this sequence. [Enumerator](anchored_withdrawal.py) · [Raw results](anchored_withdrawal_expected.json) · [Stock worker](../../../demos/v16.26-consistency-increment-law/engine.py) · [Stock verifier](../../../demos/v16.26-consistency-increment-law/verify.py)

## Why it works at any depth d ≥ 2

A site can withdraw a label exactly when it is a nonroot holder of that label, another label will still occupy the site, and none of its children holds the withdrawn label. These three tests follow from the archived checks for membership, ancestor closure, and preservation of occupied sites. In the prepared initial state every internal label has child support, every private or reference leaf is a singleton, and T alone has a choice. Once T loses x, its parent alone loses its last child support for x. This repeats up the line. For x=0 the loss reaches P2, then H supplies 0 to P1. For x=1 the loss reaches P1, then the immutable root stops it. Each removal is at a site that still holds other labels. Since the remaining nonroot labels are child-supported or are the sole label of a leaf, each listed end is terminal. Thus the written receivers and their order are forced conditional on taking further withdrawals. P1 begins with 3d+4 labels and ends with 3d+4 or 3d+3. The family has 4d+9 sites and 3d+7 labels. The preparation grows with d.

The argument also has to recover the tree on which the worker evaluates child support. Use the inherited arities 0, 2, 3 or 4 and child-row containment. The three top private leaves and P1 must attach to R. At P1 its two private leaves, H and P2 require all four places. The private labels in H's three marker leaves occur in no other remaining branch, forcing their attachment to H. The three private leaves at every deeper level and the next internal row, when present, force the trunk attachments in turn. This leaves one available child place each at H and Pd. T and the singleton W in H carrying 0 must occupy those places. Neither can parent the other, since it would have only one possible child. When T carries 1 it must occupy the place at Pd. When T and W both equal {0}, exchanging those identical rows gives exactly two named trees. They admit identical withdrawals, including identical sites and labels, at every subsequent frame. All private witness labels remain in place during the two histories. In the symmetric control with no H, four incomparable maximal proper rows force each internal site's four children at every frame, with a unique named tree throughout.

There are two useful failures. At depth one in the H construction the terminal trunk parent and H's parent coincide. Just after T loses 1, five named trees fit. Three of them also allow H to lose a private label. The unrestricted unique-next-step claim therefore starts at depth two. Lifting the arity bound also changes inference. Even the symmetric control admits the star when arbitrary degree is allowed. The private labels, incidence preparation and degree rule carry genuine information about the route.

## What failed in the original six-site comparison

The [thread challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7262822817) asked whether the earlier Y versus Z result survives when every legal v16.26 withdrawal may follow. On the original inferred tree, cutting 0 at Y admits 24 maximal paths, and cutting 0 at Z admits 36. Each arm has four terminal states. Two whole terminal states occur in both arms. In fact doing the other source cut second makes the two histories identical immediately. A claim about distinct endpoints under rank-preserving withdrawals depends on that restriction. [Original comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7262263912) · [Enumeration](unfiltered_withdrawals_expected.json)

Changing which label is cut at the **same** Y yields a positive control on the original tree. All 24 maximal paths after Y loses 0 leave X with {0,1}. All 96 after Y loses 1 leave X with {0}. A second fixture changes S identically in the two arms to {3}. Both cuts now have zero height change and a false trigger. X newly gains exactly one permitted withdrawal, of the label just removed at Y. All 24 maximal paths on each side end with X holding {1,3} or {0,3}, respectively. The longer construction above makes each subsequent write globally unique and preserves a distinction in cardinality.

## An exact limit for a single changed membership

Fix a rooted tree, the root's holdings, and the set of occupied sites. In any terminal state each nonroot leaf holds one label. Every nonroot internal site holds exactly the union of the holdings of its children. Containment forces inclusion of that union, and any extra label can be withdrawn. Conversely, choose any one of its initial labels at each leaf. Clear the other labels from the leaves, then remove surplus labels at internal sites from the bottom upward. Every step is stock-legal and realizes those choices. The root always stays fixed. This proves a complete characterization of all terminal outcomes, including trees with coincident nonempty rows. For a tree consisting only of the root, the sole outcome is its initial holdings.

In particular two preparations on that same tree have a common terminal state exactly when every nonroot leaf initially has at least one label in common between them. If the preparations differ by one valid site-label membership bit, the larger state can reach the smaller in one legal withdrawal. Every terminal reachable from the smaller is also reachable from the larger. They cannot force disjoint terminal readouts. We checked this on all 553 three-label states of a fixed five-site tree and every one of its 2,076 comparable one-bit pairs. In the two post-cut inputs of the chain the same leaf holds {0} versus {1}. This is one binary choice and **two** different membership bits. Their terminal records attain disjointness at that minimum distance. The single-bit obstruction assumes a shared fixed tree, full unfiltered withdrawals and a common root. [Executable check](unfiltered_withdrawals.py)

A single withdrawal can newly enable at most one other withdrawal, of the same label at the immediate nonroot parent. That happens exactly when no sibling still holds the label. Once enabled it stays enabled until executed. The child that lost this label must keep some other label and that label must be supported by its parent, so the parent cannot become a singleton containing only the removable label. Every maximal path is finite because each write deletes one membership. Consequently the newly enabled write occurs on every maximal path. This local implication explains both the six-site control and the ordered construction.

## Scope and replay

The initial holdings, the degree bound and the choice to study withdrawals are supplied. The original primitive is called to execute an edit. Admissibility selects the only possible source site in the displayed prior and forces all follow-ons once a source label is chosen. It leaves both source labels admissible and permits stopping. Even a reached state with further legal withdrawals passes the archived factor verifier when requested as both start and end of an empty path. Determining whether any event must occur, or which family of operations acts, requires further input or a further inherited law. A local count can distinguish the terminal histories; no local detector or read operation is implemented. This is an exploratory mathematical construction with existing software. Independent scientific review is pending.

Run from this directory in a checkout containing the historical demos, using Python with assertions enabled.

```sh
python -B forced_withdrawal_chain.py | cmp - forced_withdrawal_chain_expected.json
python -B anchored_withdrawal.py | cmp - anchored_withdrawal_expected.json
python -B unfiltered_withdrawals.py | cmp - unfiltered_withdrawals_expected.json
```

For an independent historical mechanism where an earlier value is explicitly retained by a running program, see the [v16.53 campaign replay](RETAINED_RANK_HISTORY.md).
