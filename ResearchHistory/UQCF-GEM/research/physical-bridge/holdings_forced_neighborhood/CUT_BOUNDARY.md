# A source cut determines a receiver's two-endpoint readout under every presentation

This exploratory follow-up to the [13-site packet experiment](FORK_PACKET.md) uses the original v16.26 atomic withdrawal and v16.54 M1 layers producer in a new five-site preparation. X distinguishes which site lost label 0 by comparing the sizes of its own holdings at the two endpoints of the returned M1 trace. The answer is independent of the order of the labels, the order of the rows, and which endpoint is considered first. We explicitly supplied the source event and connected the two routines. This is an unnumbered construction pending independent scientific review.

## Why change the question from one endpoint to two?

There is a general obstruction for the previous single-endpoint readout. Put all the labels initially held by X after every label that X lacks in the supplied priority order. The final endpoint of M1 layers is the endpoint of its second generated leg. Each packet on that leg copies the last label of a selected ordered minimum cover to rows holding the penultimate label. Whenever X holds the penultimate label, it already holds the last one. Inductively its holdings remain unchanged throughout this leg, for any number of such packets on which the producer is defined. Clipping preserves that endpoint. For two starting states with the same X, one common order therefore suppresses any final difference at X. The script checks this order on the four previous prepared states. This statement concerns the returned endpoint; X may be edited elsewhere on the path.

## Common preparation and genuine source event

| Site | Holdings before the event |
|---|---|
| R | {0,1,2,3} |
| X | {0,1,3} |
| S | {0} |
| Y | {0,1} |
| Z | {0,2} |

Withdraw 0 from leaf Y or leaf Z. Exactly one incidence is removed in each case. The two compatible named trees before either cut are the star and the tree with S and Y below X and X and Z below R. Both independent PR #186 tree enumerators return the same two edge sets before and after either cut. The stock atomic producer and receipt verifier admit both withdrawals on both trees. In every receipt the old local minimum covers are destroyed, the trigger is true, and the global height changes from one to two. The aggregate row-hitting number likewise changes from one to two in both histories. The two prepared histories have the same per-label occurrence counts (4,3,2,2), the same multiset of row sizes, and exactly the same prior at X. The relationship between X's holdings and the affected source's surviving label differs.

The new harness passes the reached holdings to M1 layers with the target taken from the receipt's old height and the peak from its new height. It makes that handoff explicitly. The receipt records a genuine trigger in v16.26; the new use of its fields does not establish that v16.26 itself launches M1. With the common prior and its initial cover target, the no-cut M1 control gives one unchanged frame.

## What forces the receiver observable

Write s for the affected source's sole remaining label. The singleton row S forces 0 into every cover and the singleton source forces s. The pair {0,s} hits every row. It is the unique minimum cover. For a reduction from two to one the original M1 rule constructs both ordered packets on this pair. One adds 0 wherever s is held, thereby returning 0 to the cut site. The other adds s wherever 0 is held and preserves the cut. Clipping preserves both endpoints. Renaming labels can exchange their order but cannot change this unordered pair. This is a property of the two endpoints of the stock operation; it makes no claim of two simultaneously realized physical states.

X initially holds 0 and 1 and lacks 2. After a Y cut, s=1 and X has both labels of the minimum cover. Neither endpoint changes its size. After a Z cut, s=2 and one endpoint must add 2 at X. Thus the exact orientation-independent readout is the absolute difference between the two endpoint sizes, zero or one. Equivalently, on these traces the parity of the number of local X edits differs. A participant would need access to both endpoints or a retained parity bit to read this out locally. No such memory device or participant-local collection rule was added.

| Cut | Unique cover | Unordered sizes at X | Size at X on the endpoint retaining the cut |
|---|---|---|---:|
| 0 withdrawn from Y | {0,1} | {3,3} as a multiset | 3 |
| 0 withdrawn from Z | {0,2} | {3,4} as a multiset | 4 |

Each completed packet preserves ancestor closure on either starting tree because it takes the union of two label footprints. The common star remains compatible at every intermediate returned frame for every tested presentation. A proof of intermediate compatibility on the other tree is not used.

## Exhaustive stock replays and counterexamples

The script runs all 24 label orders and all 120 row orders in each condition. The original M1 verifier accepts all 5,760 full records. X's compressed sequences of holding sizes on the returned path are as follows.

| Source cut | X size sequence | Presentations |
|---|---|---:|
| Y | 3 | 2,400 |
| Y | 3,4,3 | 480 |
| Z | 3,4 | 1,440 |
| Z | 4,3 | 1,120 |
| Z | 4,3,4,3 | 320 |

A transient write alone is inconclusive. A single terminal X reading of size three is compatible with either source. The parity and endpoint-difference statements survive both controls.

Exactly one of the two stock endpoints preserves the source withdrawal. Reading that endpoint gives a single distinguishable X state under every priority. Declaring this endpoint to be the realized output requires a selection rule; the stock routine returns both boundaries of an ordered path. Even imposing cover one and forbidding the return of 0 at Z does not force X to gain 2 among general admissible edits. After a Z cut one can instead add 1 to S and to Z. Both starting trees remain compatible, the final cover is one, 0 is still absent at Z, and X is unchanged. This explicit control locates the necessity in the inherited packet family.

## Reproduction and scope

With assertions enabled and the same dependencies as the parent experiment, run from this directory:

```sh
python -B cut_boundary.py | cmp - cut_boundary_expected.json
```

The 13-site impossibility argument applies to a shared receiver prior and the second-leg endpoint of M1 layers. The constructive result uses a different, designed five-site fixture and cover-two-to-one call. It was found exploratorily after examining the two M1 legs and testing small preparations. It does not derive the first withdrawal, the historical coupling of the two routines, persistent local memory, or physical geometry.
