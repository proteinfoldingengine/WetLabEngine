# A cut can be read from X's final holdings after rank-preserving normalization

In the [five-site endpoint experiment](CUT_BOUNDARY.md), the M1 packet gives a reliable two-boundary readout. In one third of common label orders it also erases all differences between the two cuts at its final endpoint. A different archived operation, v16.53 normalization, retains the distinction at X on one of the two five-site trees. Adding one unchanged site and one new label forces that tree arrangement under the inherited degree bound. In this six-site construction X ends with two labels after a Y cut and one after a Z cut. A fresh tree-free M1 call responds differently to these terminal holdings.

This is an exploratory composition. The same source preparations and the M1 control come from the preceding study. The normalizer, receipt generator, and independent record and path verifiers are archived programs. We supply which source to cut, construct the new fixture, and connect the routines. Independent scientific review is pending.

## What the packet erases

Initially every site holds 0. Only the site of the withdrawal loses it. Let s be that site's sole remaining label. The two M1 packet endpoints restore cover one by spreading either 0 or s. Spreading 0 restores exactly the entire common prior. The returned final endpoint does so when 0 comes later than s in the palette priority. For matched Y and Z runs this happens simultaneously when 0 follows both 1 and 2, exactly one third of orders. In the five-site case the full archived producer and checker reproduce the identical terminal holdings at all sites in 960 of 2,880 matched presentations. A later reader of those holdings alone has identical input. Earlier frames, source receipts and global logs carry more information.

## When the receiver has a local record at return

The original five rows are R={0,1,2,3}, X={0,1,3}, S={0}, Y={0,1}, Z={0,2}. Both the four-leaf star and the tree with S,Y below X and X,Z below R are compatible before and after either cut. On the star both cuts give the same measured rank profile, and normalization produces exactly the same full endpoint for each matched ordering. On the second tree the endpoints differ at X for every ordering.

For the six-site preparation extend R to {0,1,2,3,4} and add W={0,4}. The other five-site holdings are preserved. The number and location of labels are part of the designed initial state. The legal arities are 0, 2, 3 and 4, and child holdings must be subsets of parent holdings. R has five other sites to accommodate. Only X can parent at least two of them, and its only such children are S and Y. Each of Y, Z and W can contain at most one possible child. Consequently R must parent X, Z and W, and X must parent S and Y. Both exact tree enumerators agree before and after both cuts. Relax the cap to five in the reconstruction and the star becomes possible again. The five-child star is outside the domain of the stock normalizer.

The two accepted v16.26 source operations remove the same label 0, at Y or Z. X still holds {0,1,3} in both histories; the row-size multisets, per-label occurrence counts, and global heights agree across histories. In both receipts the height increases from one to two and the historical trigger is true.

A node's rank here is the minimum number of labels needed to hit all its child rows. We compute the rank vector directly from the reached holdings on the inferred tree with the stock profile checker and pass that vector to the normalizer. There is no choice of target rank fitted to the desired value at X. The canonical width rule compacts each leaf to a singleton. For a binary parent of two leaves the canonical width is one when the leaves share a covering label and two when they require separate labels.

| Source | Children of X immediately after cut | Measured ranks (R,X) | Final number of labels at X |
|---|---|---|---:|
| Y loses 0 | S={0}, Y={1} | (1,2) | 2 |
| Z loses 0 | S={0}, Y={0,1} | (2,1) | 1 |

Only Y is in X's subtree. The two counts encode where the rank increase occurred. The distinction already exists in the child holdings before normalization; normalization writes it into the size of X's own row. The scalar global height of two cannot distinguish the cases. The two/one terminal readout survives all 1,440 presentations per source (120 palette orders, six root child orders and two orders below X). These are 2,880 checked direct normalization traces in the six-site fixture. The five-site checks cover 576 matched star presentations and 96 matched binary-tree presentations. Representative canonical endpoints return to themselves at the next normalization boundary with the same decoded tree and presentation; no conservation claim is made for other dynamics.

## An existing rule reads the terminal distinction

Restart M1 layers on the terminal holdings alone, with cover target one and measured peak two. It takes no tree, source receipt, X address or supplied packet pair. In all six-site presentations the same two labels (the first two in that presentation) form the unique minimum cover in the matched endpoints. X holds both after the Y cut and just one after the Z cut. The unordered sizes of X at the two returned packet boundaries are respectively {2,2} and {1,2}, as multisets.

As an intervention, enlarge only X in the Z endpoint to hold the same two labels it holds in the Y endpoint. The reached Z child holdings, every other row, the tree containment constraints, and the minimum cover are preserved. The reader's boundary sizes change to {2,2}. This is a deliberately constructed noncanonical input to the packet control. The untouched archived M1 verifier accepted all 4,320 later reads including the interventions.

## Reversing the operations erases the record

Both M1 endpoints have a label common to all sites. On the starting tree, every internal node then has rank one. Normalizing after M1 gives identical complete canonical holdings for matched normalization orders, even for the cut-preserving packet endpoints. We tested the entire set of three possible input states (the restored prior and the two cut-preserving endpoints), independently of the order used to generate them. The five- and six-site analyses together show that either operation can be decisive: the degree rule determines whether X contains a subtree, and operation order determines whether its rank distinction still exists when read. No selector determining that operation order was derived.

## Reproduce

From this directory with CPython, SymPy and assertions enabled:

```sh
python -B terminal_record.py | cmp - terminal_record_expected.json
```

The script checks every direct normalization path against the archived independent v16.53 verifier and its separately constructed canonical endpoint. Packet records are checked by the archived v16.54 verifier. Tree decoding is performed on the distinct source and post-cut holdings. We do not infer a fresh topology from canonical endpoints that may contain repeated holdings. This is a final-state result in a prepared finite model, with no claim about physical spacetime or the autonomous choice of the first operation.
