# Batch 78 · When two individually safe losses break a relationship

Among 162 events whose individual removal always preserves reachability between all survivors, exactly one of the 13,041 pairs can break it when removed together. Removing events 221 and 228 from the graph of indispensable links breaks only 128 → 255. Adding that direct link leaves the intact order unchanged and protects this pair. Thus some preservation follows from the order, while universal protection requires more information.

## What the order forces

Use the fixed 380 labeled events and all directed graphs G whose positive-length reachability is the archived strict order R. Delete vertices and incident edges without repair. H consists of covers, the ordered pairs with no event strictly between them. By [Batch 77](../batch77/README.md), H ⊆ G ⊆ R. For any deletion D, reachability in H minus D gives exactly the relations guaranteed in every realization. It is a lower bound by inclusion and is attained by H. The full order as a graph preserves all surviving relations.

For a fixed D, all surviving relations are guaranteed iff no surviving pair has a nonempty original interior wholly contained in D. Such a pair would become a new cover with no direct edge in H. Conversely, if there are no such pairs, every cover of the restricted order remains in H minus D and these generate the restriction.

## Exact replay

* 31,495 of 34,825 ordered pairs survive every single deletion sparing their endpoints in every compatible graph. The 3,330 others can fail. Event 241 alone breaks 98 in H.
* 162 deletions are universally safe for all surviving pairs. These include 114 minimal or maximal events and 48 with both predecessors and successors.
* Among pairs of safe vertices it suffices to test interiors of size two. Singleton interiors are excluded by individual safety. Only {221,228} occurs. Both events are incomparable because a chain here would supply singleton subintervals. The other 13,040 pairs guarantee preservation.
* Adding 128 → 255 to H suffices for all deletions of up to two individually safe vertices because this was the only lost relation. This edge is necessary for that guarantee because both possible intermediates can disappear. This restricted requirement differs from tolerating any two losses.

[Verifier](check78.py) · [Output](output.txt) · [Integer archive](../batch74/events.txt). Run python3 check78.py with assertions enabled. The search checks the general criterion by enumerating two-element interiors, and recomputes reachability for the exceptional deletion and every singleton. This is a code and data supplement with no new text inventory credit. Graph semantics, fixed vertices and deletion are supplied. No physical process or preference for a graph is inferred.
