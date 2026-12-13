# One original call contracts before the first anchor and later consumes that same vacancy

On a prepared nine-site tree the unchanged v16.52 worker performs its only initially legal pure contraction as edit 1. It then reaches its first original ternary anchor. Later in the same invocation a stock replacement reads the vacancy left by that contraction and writes the identical physical label to a distinct leaf for the first time. With only the contraction withheld, the worker reaches the same replacement and refuses before writing. The anchor reads a disjoint branch and selects a different label. This establishes the order of execution and same-label guard dependence; the anchor and the final receiver holding do not identify the source event.

## Frozen bounded search

[Archive test registered before execution](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7298083257). All 7,236 original v16.52 paths matched a direct unobserved stock replay. The search covers original runs whose first ternary rank-two vertex in preorder is a direct child of the outer root. Earlier sibling cuts are literal outer trims after the sibling returns. Later guards are outer disjoint-role replacements on an earlier child. Nested guard calls and later anchors lie outside this search.

| Boundary | Count |
| --- | ---: |
| Eligible original cases | 1,608 |
| Cases with an earlier sibling trim | 456 |
| Such trim incidences | 864 |
| Cases with both an earlier trim and a subsequent guard on an earlier child | 51 |
| Trim/guard pairs agreeing on both child and incoming label | 0 |

The archive checker uses the certificate's physical edits, root expansion or disjoint-role slots, and works backwards from the endpoint through each root replacement. It locates the first anchor boundary by ordering the remaining single-subtree edits. Its frame numbers, cuts and calls agree with the observational replay for all 1,608 eligible inputs. A rank-one root performs no later outer replacement. At maximal rank the root child palettes are pairwise disjoint, since an overlap would cover two children with one label and lower the rank. Earlier child normalization fixes its root and its following trim only removes incidences. A contracted physical label in one such sibling cannot witness an overlap inside the other. The nine-site test below was derived after the archive null and [registered separately before execution](https://github.com/proteinfoldingengine/WetLabEngine/blob/213f240fcdfde44b7f9499546fde7c002bbeb720/ResearchHistory/UQCF-GEM/research/physical-bridge/first_anchor_vacancy/CONTRACT.md).

## Positive prepared execution

The outer root has, in order, a leaf at 1, a binary child at 2 with leaves 3 and 4, and a ternary child at 5 with leaves 6,7,8. The supplied target ranks are (3,2,2), equal to the starting profile. The root holds all six labels; the eight other rows are {3}, {0,1,2}, {0}, {1}, {4,5}, {4}, {4}, {5}. Label numbers are outer physical indices throughout.

1. At site 2 the two descendant holdings protect labels 0 and 1. At 5 the descendants protect both 4 and 5. All other nonroot sites are singletons. Preserving the union, the only legal initial deletion is label 2 at site 2. The original worker executes exactly this as its first primitive. It keeps the target rank. The choice of normalization as an operation, child order, and indexed palette remain supplied.
2. The very next ternary rank-two call reads the physical rows at 6,7,8. Its only overlap is label 4 on 6 and 7. The skipped-cut control reaches this same read with the same rows. Physical label 2 remains in the outer table only at root 0 through frame 29. The nested anchor has no access to the source bit at site 2. No cross-label map is used.
3. At factual frame 29, the original outer disjoint-role worker calls its stock replacement at child 2 with donor 3 and destination 2. The donor occupies 2 and 4. The helper tests vacancy throughout that child's live subtree, then adds label 2 at site 2 (frame 30) and at leaf 4 (frame 31). It removes 3 in reverse order. Leaf 4 retains label 2 through outer return at frame 43. Its own holding word is {1}, {1,3}, {3}, {2,3}, {2}. Neither the factual worker nor its guard reads an audit trace. [Inherited anchor, trimming and transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ec0c38891cbd412e439cc7c7c2056bdee33190e/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L63-L158).
4. In the separately compiled control, omit only the literal first outer trim. The next 28 primitive edits agree, and every corresponding table differs only by the restored label-2 bit at site 2. The first nine outer replacement calls have identical arguments, including the focal call at control frame 28. That call rejects its occupied destination before any write. Both inputs to the guard have the exact profile. The counterfactual refuses, so it supplies no competing full successful stock endpoint.
5. **Additional history control, after the primary test.** Restore the source bit throughout that corridor and omit its re-addition. The resulting 41-edit path rejoins the complete factual table before the leaf acquires label 2. It passes the stock independent verifier with identical start, endpoint and peak triple (1,1,1). Every non-source site's complete holding word is identical to its factual word. This path is an admissibility control; the original worker rejects its guard. Thus the guarded write in the actual execution depends on the earlier cut, yet the receiver's holding sequence alone cannot certify that cut across admissible histories.

The nine-site state is in the worker's domain, outside the registered five-tree archive. No separate anchor launch, restart, dispatcher, extra reader or logging operand is present in the factual execution. Source and anchor are singleton choices in the indicated senses. The outer disjoint transport still uses supplied order, including a pivot in a same-owner slot exchange. Endogenous initiation, an anchor that consumes a contraction-specific operand, and receiver access to a history-specific record remain open.

## Replay

From this directory run the three scripts in separate Python interpreters. The certificate is SHA-256 374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9. The independent script also rebuilds the prepared trace from physical sets and slot exchanges without importing the stock producer or observational replay.

```sh
python3 -B replay.py > /tmp/anchor-paths.json && cmp paths.json /tmp/anchor-paths.json
python3 -B witness.py > /tmp/anchor-witness.json && cmp witness.json /tmp/anchor-witness.json
python3 -B independent.py > /tmp/anchor-results.json && cmp results.json /tmp/anchor-results.json
```
