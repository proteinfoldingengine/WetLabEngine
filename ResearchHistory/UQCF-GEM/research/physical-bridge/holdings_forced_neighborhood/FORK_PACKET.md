# A generated packet transfers the effect of Y's stored distinction to X

An unchanged v16.54 routine can read the [two matched preparations](FORK_RECORD.md) and generate different terminal holdings at X. In the exhibited pair, X can tell the results apart by counting its own labels. The two preparations have identical holdings at X, identical memberships everywhere except Y, and the same unique named tree. No receiver index, target label for X, packet argument, or list of sites enters the later call.

This is a newly constructed composition of M4 preparation and M1 layers. It is an exploratory computation at the parent commit 837c5c08d42edc5b8f1564343e985249d0d0862e. The initial preparation commands, the invocation of M1, its lower cover target, and its palette priority are supplied. Independent scientific review is pending.

## How the write is generated

Use the 13 published rows, with the geometric marker 2. Prepare the first history by the stock M4 command (8,11) and the second by (8,10). X holds {0,1} in both and has parent B in the entire unique starting tree. The only difference at the end of preparation is whether Y holds {2,8,9,10} or {2,8,9,11}.

Pass all the holdings to M1 layers. The requested cover target is three, the measured starting minimum is four, and the peak metadata is four. A cover is a set of labels that touches every row. The inherited routine computes a minimum cover and breaks ties by the supplied label order. It builds two legs from the prepared holdings. On the second leg it takes the last two labels of the selected ordered cover and adds the last label to every row that holds the penultimate one. This is the producer's actual operation. Its endpoint is also the final state of the returned path. The returned path starts at the endpoint of the other leg and undergoes layer replacement; it does not start at the supplied holdings. The script checks all actual second-leg frames against this account and checks the full M1 record with the stock verifier.

| Y's stored label | Selected cover, in order | Generated operation | Changed sites on second leg | X at return |
|---|---|---|---|---|
| 10 | 10, 5, 1, 3 | Add 3 wherever 1 is held | B, E, H, X | {0,1,3} |
| 11 | 10, 1, 2, 6 | Add 6 wherever 2 is held | A, C, E, F, Y, Z | {0,1} |

Both arms use the same exploratory witness priority, (7,10,5,1,9,4,0,3,2,11,6,8). Before the experiment no packet, receiving row, or different target was specified for the two legs being compared. This witness order was found by searching; the following census includes every ordering. Asking for target four on the same inputs produces a single unchanged frame in each arm.

## The ordering is causally relevant

The two preparations are exchanged by swapping labels 10 and 11 everywhere, leaving every site fixed. Transporting the priority order along with this exchange transports the generated packet and leaves its changed sites invariant. A deterministic relabeling-equivariant operation on these unadorned holdings must give X the same *number* of labels in both histories, since X itself is fixed by the relabeling between inputs. The observed cardinality difference is possible because the common external priority makes the two ordered inputs inequivalent. Numerical ascending priority gives identical terminal X holdings.

At each fixed geometric marker (2 or 5), each history admits nine minimum covers, eight shared with its paired history. We counted the final holdings of X for all 12! common label orders, comparing the same order across histories.

| Paired terminal outcome at X | Number of common orders per marker |
|---|---:|
| One gains a label and the other does not | 29,975,616 |
| Both gain different labels | 8,453,808 |
| Same holdings | 440,572,176 |
| Total | 479,001,600 |

The count concerns X at return. Equal terminal holdings do not imply identical global paths. The counts weight presentations equally to report a fraction of orderings, with no physical probability interpretation. The primary calculation filters the candidate covers by each successive priority label. An independent brute-force check scores each cover by binary priority weights under all 10! orders of the labels that occur in minimum covers. Inserting the two inactive labels gives exactly 132 full priorities per active ordering. Full stock traces are checked for representative orders and controls; the census uses the derived endpoint formula.

## Geometry through the operation

For any compatible starting tree, the footprint of each label contains the ancestors of its sites. A completed packet gives the added label the union of two such footprints, which is again ancestor-closed. The tree therefore remains compatible at the packet endpoint. This does not require X or another site to change parent.

Primitive order adds a second condition. When both a parent and a child need the new label, the parent must gain it first to preserve the starting tree at every frame. In the displayed presentation both generated legs and both full returned paths preserve the starting tree throughout. For the displayed pair of legs, B must precede H and X, and A must precede E, F, Y and Z. Exactly 415,134,720 of the 13! row orders meet both sets of constraints (one fifteenth). These are row-order counts, separate from the palette-order census.

## Reproduction

From this directory, with assertions enabled, CPython and SymPy are sufficient for the first line. The independent enumeration also uses NumPy.

```sh
python -B fork_packet.py | cmp - fork_packet_expected.json
python -B fork_packet_orders.py
```

The result locates a working conditional handoff from a stored distinction to a separate site's holdings. M1 examines the collection of rows as a whole. X's output is readable from its own row in this model, while a physical access or autonomous start law remains open.
