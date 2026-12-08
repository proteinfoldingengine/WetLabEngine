# M5 cumulative net cycle: matched representation and exact return collision

**Unregistered 36-label stock Python control.** The reviewed two-group write derived a unique group direction after a noncyclic balance call. Test what happens when the same inherited noncyclic scheduler is allowed to make repeated moves on five complete modules.

- Before any move, there are five disjoint complete 3-uniform modules with physical widths A=3,B=C=D=7,E=12, precisely 326 unordered triple supports and no mixed triple. No directed cycle or move list is an input.
- In the forward encoding, widths are presented A,B,C,D,E. In the reverse encoding, present E,D,C,B,A. The stock routine describes groups by contiguous labels from its supplied size list. The control constructs the corresponding in-block order-preserving coordinate bijection and checks that undoing it gives **literally the same initial set of physical triples**. In either encoding invoke the unchanged noncyclic `balance_route`; the stock lexicographic group priority can depend on this presentation. No inference claims that group descriptions, call, or within-group order are generated.
- Read results before canonical retagging by decoding exact triples back to the common physical labels, discarding only full-palette padding. Recover final modules from triple connected components (check full completeness), and match initial to final components by maximal shared membership over all 120 bijections. This diagnostic uses two global holdings frames. It does not read the stock move log to identify the cycle, though the log is compared independently.

| Presentation | Stock relocations | Primitive edits before canonicalization | Best / next group overlap | Two-frame net transfers |
|---|---:|---:|---:|---|
| Forward | 11, all movers distinct | 4,898 | 25 / 23 | A→D, D→B, B→A, and E→A ×4 |
| Reverse | 10, six distinct movers | 4,910 | 31 / 25 | E→A ×4 and E→B; no cycle |

Net means subtract opposite counts for each pair and keep the positive direction. In the forward case the net move ledger and the two-frame net match exactly. In the reversed case some labels move more than once, so the ledger and two-frame net are not the same, and neither supports claiming a presentation-invariant cycle. The raw forward cycle strictly precedes canonical retagging; after the full unmodified return the **complete ordered table, including padding and canonical numeric labels, is exactly identical** across the two arms (13,420 vs 14,432 edits). The two different physical histories are therefore not recoverable from the returned table alone. This is not a claim that the stock return log is identical or that every physical intermediate trace is equivalent.

**Independent rank/floor replay check.** For each stock relocation of u, the exact complete triple cores on the five groups with u removed remain present throughout that relocation. Their disjoint groups have 35 labels and require 35−2×5=25 hits. Every other row contains u, so adding u gives a cover of size at most 26. All rows stay at floor 3 or larger and every completed relocation has the full disjoint-module 26-cover core plus full-palette padding. Checked at every primitive frame through last relocation for both presentations. This limited certificate does not check the canonicalization suffix's rank, does not rerun the exponential generic rank routine at width 36, and is not a registered campaign or a verifier-approved archive fixture.

The result shows a cumulative directed cycle can appear without a preloaded successor edge, but here it depends on supplied presentation and survives only in an aligned two-frame comparison. No chart-independent predecessor, physical time, or receiver-owned reading is derived.

Replay: `python -B m5_module_cycle.py '<v16.54-parent-support-connectivity directory>'`. Hash-locked producer and Path from archive 3558f52ae88e62f24e2a32aebb40c1b58a303a21.
