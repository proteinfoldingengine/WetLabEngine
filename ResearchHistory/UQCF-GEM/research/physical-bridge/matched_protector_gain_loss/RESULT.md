# A source-dependent release and a retained receiver permission under signed edits

A single source membership can change whether a protecting site can gain a new label, shed its old label and allow a matched receiver to lose that old label. Across 17,460 strictly matched pairs, 288 permit a three-edit release to the receiver on exactly one side, even after allowing every candidate protector and label. In 192 pairs a particular release available on only one side leaves a receiver membership difference that controls permission for a later edit on a different label. No source-dependent three-edit release was the unique sequence of legal moves at all three stages. Each path in this report is a legal execution chosen for comparison.

## Registered counts

All sizes use distinct sites, labelled presentations, a fixed full root and all nonempty proper nonroot rows. The scorekeeper names the source and receiver. The transition sees all rows and no designated origin, recipient, direction of pursuit, or preferred order. The receiver starts with the same row, the same indexed subset rows and the same indexed superset rows in both members of each pair. This is full matching of the inputs to its own signed guards, not a derivation of physical access. Bystander permutations count once at the start. The three-step path begins at the preparation without preliminary edits. Gains reaching the full root row are counted as options but further evolution at that branch boundary is outside the archived unique-root domain.

| Labels / nonroot sites | Matched pairs | Quiet vs nonempty full menu | Only one side has any release | Particular release exists on only one side | Later receiver edit passes mask |
|---|---:|---:|---:|---:|---:|
| 3 / 3 | 72 | 0 | 0 | 0 | 0 |
| 3 / 4 | 252 | 24 | 0 | 0 | 0 |
| 4 / 3 | 2,016 | 0 | 36 | 60 | 48 |
| 4 / 4 | 15,120 | 288 | 252 | 468 | 144 |
| Total | 17,460 | 312 | 288 | 528 | 192 |

In 948 pairs at least one side permits a release. The 528 pairs with a source-sensitive choice of protector, protected label, and gained label account for 648 one-sided signatures. The 288 and 192 columns above are separate subsets of the 528; the 192 are not asserted to be a subset of the 288. No quiet-versus-nonempty pair had a singleton on the moving side or permitted a release starting with the proposed three edits. No one-sided signature had a singleton full signed menu at every one of its three moves. The 192 later-read pairs all required two intervening edits at other sites within the registered zero-through-two horizon. Zero passed immediately or after just one intervening edit. No complete path through the read was forced.

## A four-site example with a reachable control

The root holds a,b,c,d. The three other sites are source S, receiver R and protector P. On the release side their initial holdings are S=abc, R=acd, P=a. In the matched comparator S=ab, R=acd, P=a. In each preparation P is the only nonroot subset of R, and R has no other nonroot superset. S is initially incomparable with R. P can gain c exactly on the release side because both its supersets S and R, and the root, hold c. The comparator permits no three-step release to R from its initial state. It could take other moves.

| Selected edit on release side | Consequence |
|---|---|
| P gains c | P holds ac and still prevents R from losing a. |
| P loses a | P holds c. R is now free to lose a. |
| R loses a | R holds cd. Its missing a is the retained membership difference. |

The full signed menus at these stages have 7, 6 and 7 alternatives, respectively, counting the indicated edit. After P's first two moves, the same preparation also admits a path omitting R's loss. On BOTH histories S then loses b and gains d, taking S from abc to acd. The resulting states are:

| History | S | R | P | Can R lose d? |
|---|---|---|---|---|
| R previously lost a | acd | cd | c | Yes |
| R kept a | acd | acd | c | No |

Restoring only R's a in the first state gives exactly the second reachable state. When R still holds a, the equal row S is a distinct subset witness holding d. When R lacks a, S is no longer a subset of R. This makes the record relevant to an available later action by R itself. R could already lose d at the very beginning. The contrast concerns whether that permission survives the subsequent edits. It neither creates an initially unavailable d-loss nor proves that R must take it.

## Control after the original enumeration

CONTROL_PLAN.md was registered after examining the first output, before enumerating all reachable controls. On 192 of 192 mask-positive pairs there is a legal pair of histories from the same preparation: perform or omit R's release, then make the identical outside edits in both histories. The states differ only by R's one label, and the particular later receiver edit is legal only on the release branch. In every reachable-control witness found in the specified horizon, that later edit was already legal initially. No separate detector, reader, erasure command or counterfactual jump is needed to reach the control. Selecting and comparing the paths is the researcher's operation. This is not a finding about the ability to identify which source sent the label or the elimination of every other route in the comparison preparation.

## Two deductions from the rule

1. Every existing inclusion between two distinct nonroot rows survives any single legal signed edit within the domain. If P is contained in R, gaining at P requires the new label in R; losing at R requires that P lacks the removed label. Losing at P or gaining at R also preserves inclusion. Thus P cannot cease protecting an old label by gaining a new label and escaping the receiver's subset set. In the example it sheds the old label itself.
2. A mask-sensitive positive read on a different label cannot occur immediately after ANY legal loss of x at R under this rule. Immediately before that loss no other subset of R contained x. Removing x leaves the family of other subset rows identical. For a different label, any legal loss in the smaller receiver row remains legal upon restoring x, including the nonempty-row condition. A smaller receiver row can have additional supersets, so any other-label gain legal in the smaller row was already allowed in the larger one. The no-immediate result follows generally. The zero with one intervening move is only the bounded enumeration result.

## What the experiment establishes

The signed rule admits a route that pure pruning could never take under the previous test's matched quiet conditions. The present constructive examples start with other legal edits in both preparations. They demonstrate conditional release and later guard sensitivity. The same-signature condition is needed because distinct routes to the same receiver can coexist. One-sidedness concerns the registered three consecutive edits. Legal moves alone supply neither a choice among competitors nor a rule that forces motion, maps an outcome to the physical world, or assigns idleness a probability. Sites, the palette, global membership access and the rule itself are supplied classical structure.

## Reproduction

Use Python 3.11 or later and the unmodified holdings_only_causal_pair/unbounded.py from PR #191 at commit 57f1af8cd95c878d4102c103eddef7e4411045cd. check.py authenticates the entire file before loading the original standalone menus function. The independent bit-mask implementation agrees on the entire signed menu for all 42,672 labelled states. Explicit tree enumeration checks all 1,512 three-label states. Two generators each for site and label permutations were tested in every labelled state. result.json encodes label a as 1, b as 2, c as 4 and d as 8; negative event codes indicate loss. An output witness is an illustrative legal path, not an estimated frequency.

```sh
python -B check.py /path/to/unbounded.py > actual.json
cmp actual.json result.json
python -B controls.py > controls-actual.json
cmp controls-actual.json controls.json
```
