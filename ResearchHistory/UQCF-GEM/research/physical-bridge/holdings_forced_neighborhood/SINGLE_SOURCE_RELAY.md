# One source membership controls a later receiver pulse in a stock execution

The [previous matched continuation](RECEIVER_RECORD_CONSUMPTION.md) needed two different exterior rows at preparation. In original v16.43 records 6417 and 6594 one membership at one source suffices. Both are unmodified stock paths in the pinned archive. The result depends on the inherited presentation.

## The actual runs

The leaf order is S, X, E, D. X starts at a, E at c and D at {b,c} in both. The root is full. Both have cover number three and use the same tree, traversal, palette and caller.

| Record | S initially | S, X, E, D at the live color-loop entry | E's complete local history |
|---|---|---|---|
| 6417 | {d} | b, a, c, **c** | c → {b,c} → b → {b,c} → c |
| 6594 | {b,d} | b, a, c, **b** | c throughout |

The single input change is the addition of b at S. In 6417 every cover must contain a,c,d; D keeps c. In 6594 both {a,b,c} and {a,c,d} cover the leaves. Stock order chooses the former, then retains b ahead of c at D. When the live loop begins (after three and two edits respectively), S has become {b} in both arms, E has never changed, and D alone distinguishes the complete holdings tables. The subsequent loop reads current colors, positions and fixed dimensions, without consulting the earlier cover choice.

In 6417 S holds the only b and is due to change to a. To preserve cover three the worker first places b on a later leaf whose color is duplicated. E and D both hold c; E occurs first in traversal. In 6594 b is already duplicated at D, so S changes directly. E is already in its target role and stays unchanged. Both executions end at the same complete physical table a,b,c,a. There is no separately supplied E address or second call. The pulse is a transient change of E's own holdings, not durable memory or a transported source unit.

## Traversal control with the same starting rows, intermediate holdings and endpoint

Exchange only the positions of S and D in traversal, holding physical holdings and palette order fixed. Original archive records 5277 and 6521 reach the **same pair of physical tables** at the color-loop boundary as above, with D holding c or b. They reach the same physical endpoint too. Yet E stays at c for the entirety of both executions. This separates the origin of the retained distinction from the ordering needed to express it at E. Across all 576 joint presentations of the positive pair, 72 isolate the surviving original D distinction at loop entry and four also give different subsequent histories at the previously quiet E. These are counts, not probabilities.

There is a general obstruction for this worker when the number of leaves exceeds the target cover q. For any chosen initially singleton E={x}, place E first and x first in the palette. Every cover contains x. Trimming keeps it, and renaming leaves it at canonical index zero. At the first color-loop iteration E already holds its goal. Every later spare-leaf search scans strictly later indices; the final cleanup also omits index zero. Thus E can be kept unchanged for the entire execution. The same presentation protects E in both arms of any matched singleton comparison. This argument assumes independent freedom to order leaves and labels. The explicit four-record control above preserves the endpoint even with the palette fixed.

## Census and limits

The [screen](single_source_relay.py) checked 30,048 qualifying archived four-leaf/four-label routes and 14,760 five-leaf/three-label routes; the exclusions and stage criteria are in the script. All checked paths matched stock regeneration and passed the archived path checker on the original graph. A comparison fixes the ordered starts outside S, requires opposite surviving first losses at D with no intervening D edit, matches all other current holdings at the same loop stage and q, and requires E to be an initially quiet singleton distinct from S and D. Repeated local frames are suppressed. Counts are by source/receiver choices, pair and stage. They need not be independent.

When *every* minimum cover forces the required retained singleton in both arms, there were 18 matching comparisons in the four-leaf domain and none in the five-leaf domain. None yielded a different subsequent local E history. In the exploratory screen allowing the stock tie rules, the four-leaf domain had 12 positives among 6,172 comparisons: six differ by one source incidence and six by two. The five-leaf domain had zero positives among 4,674 such comparisons. The earlier strict and exploratory categories are disjoint. The single-bit positive is thus a result about execution under ordered choices. Its activation still comes from the supplied call. The comparison uses logical operation boundaries and needs no synchronization of primitive edit counts.

[Prospective scope](SINGLE_SOURCE_RELAY_SCOPE.md) · [Census output](single_source_relay_expected.json) · [Presentation controls](one_bit_relay_controls.py) · [Control output](one_bit_relay_controls_expected.json). The stock-tie census and endpoint-preserving swap extend the initial forced-cover screen. Independent review requested.
