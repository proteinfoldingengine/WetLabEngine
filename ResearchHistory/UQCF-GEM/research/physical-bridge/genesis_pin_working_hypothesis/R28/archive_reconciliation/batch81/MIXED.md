# Batch 81 follow-up · What changes if a pattern records reachability too?

**Three events suffice for every member of the [Batch 81 family](README.md) if each counted group records both direct links and reachability in the intact graph.** This changes the information used to define a pattern. It does not obtain the answer from the shared record alone.

Let E be direct edges and R the strict reachability relation computed on the entire graph **before** restricting to any group. Compare counts of unlabeled induced structures carrying both relations, optionally coloring vertices by their full incoming and outgoing degrees. A single relabeling of each group must respect both relations and any colors.

## Why two cannot work

Vertex colors are the same at every label in G and H. All two-vertex subsets agree literally except the four possible shortcut pairs between {a,b} and {c,d}. Each such pair is comparable in R in the same direction. For each fixed source there is one direct and one indirect-only pair in either graph. The sinks have equal degree colors. Hence the entire joint census through two vertices agrees. This does not apply to labeled edge queries or to colors specifying the whole order neighborhood.

## A count on triples

For each direct edge x → y, count the events z strictly between x and y in the intact order. Add over the edges. Equivalently, count ordered triples satisfying E(x,y), R(x,z) and R(z,y). Each contribution is recorded inside an unordered three-event group by counting its qualifying role assignments. No endpoints are named in this statistic.

Only shortcuts contribute because all other edges are covers. In G, a → c spans t short intermediates and b → d spans t + 1. In H, b → c spans t + 1, while a → d spans t short intermediates plus every vertex in its k − 1 long layers. Thus

- G gives 2t + 1.
- H gives 2t + 1 + (k − 1)(t + 1).

The difference is positive for every k ≥ 2, t ≥ 1. For k = 5 and t = 2 the counts are 5 and 17. Three is exact for this joint census on this family. [Check 45 pairs](mixed.py) · [Output](mixed.txt).

## Where the extra information enters

The first result counts induced patterns of E alone. The follow-up uses E and the restriction of the global R together. A path between two selected vertices may leave the triple. Recomputing reachability only inside the triple would discard that information. Separate summaries of E through k and the full labeled R agree across the two graphs. They do not specify how direct edges line up with intervals in R. An edge-addressed join, or some independently derived way to compute its sum, would supply the distinction. Neither access to this pairing nor any physical mechanism has been established.
