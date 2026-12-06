# Original cyclic M5: the next interaction is selected by live widths and must use newly written rows

This replays original v16.54 M5 generator cases, not hypothetical insertions in a path. The new question is which live rows the already certified algorithm consumes and which choices really need priority. It is neither a new numbered campaign nor a physical mechanism.

Let A,B,C form the supplied cyclic orientation A→B→C→A. The initial widths `(4,2,1)` give a single permitted width-gap-two edge A→B. After it the widths are `(3,3,1)`, where the single permitted edge is B→C. After that widths are `(3,2,2)`, so the loop stops. The stock fallback for no eligible edge is never reached, and no priority chooses between group pairs. These are actual complete inherited `balance` calls with empty choice data and full canonical return. Three cyclic rotations encode the same initial physical partition and directed triples; the output below decodes the movers to fixed coordinates A={0,1,2,3}, B={4,5}, C={6}.

| Representation | Moves of the physical labels on A→B then B→C | Genuinely new first-operation triples required by the second | Full primitive edit count |
|---|---|---:|---:|
| ABC | 0 then 0 | 3 | 250 |
| BCA | 0 then 4 | 2 | 164 |
| CAB | 0 then 0 | 3 | 254 |

The difference between “written” and “new” matters. When the incoming u is also the next mover, the next operation requests its entire live star. Triples with two retained A members and u may predate the first update. In this seven-label case exactly three requested triples did **not** exist before the first move: one has u with both old B labels, and two have u and one old B label with C's member. In BCA the next mover t is an old B member. The worker still requires the two B triples with both u and t: one with the other old B member and one with C's member. Both are genuinely new. The code locates all required exact rows before changing the second mover or writing. These rows really come from the first operation's actual slots, not just from a set of plausible destinations. Thus the system still uses what arrived even when it forwards a different label.

The structural schedule generalizes analytically to positive integer c with widths `(c+3,c+1,c)`: unique eligible edges A→B, then B→C, then stop. With an incoming mover, the count of genuinely new required triples in the second star is binomial(c+1,2)+(c+1)c; if an old B member moves it is 2c. Both are positive and depend only on the cyclic triple definition. Smallest size for an unbranched adjacent two-move schedule of this kind is seven: A must exceed B by at least two, and initially B cannot qualify toward C but must after gaining one, so b=c+1≥2. The analytic family is not an exhaustive numerical sweep.

## Controls and boundaries

The original independent generator agrees with the actual generator for the three microcases. The full original verifier accepts all three, including canonicalization; primitive cover ranks are 3 or 4. At an isolated second-worker boundary, swap a newly required exact triple with an existing pad. This preserves the unordered table and rank; stock reads the same triple in the new slot and emits the same unordered after-state. Replace the unique required value with padding instead, and the worker fails before altering the mutable group or writing a row; this deletion lowers the boundary rank from 4 to 3, so that control is not rank-matched. Together these distinguish use of the live content from recognition of its storage location.

The global cyclic group descriptions, orientation, ordered alphabet, balance invocation and guard are supplied. The intermediate ordered group events are not supplied; the particular label forwarded still follows numeric priority. The worker uses a mutable receiving-group membership and globally searches actual triples, whose storage can be inherited from A's original slots. This is operation selection and live content reuse inside a program, not a physical receiver's custody, a native self-starting event, or the source of the cycle geometry.
