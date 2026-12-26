# Batch 79 · Can every single loss hide a difference in protection?

Two graphs on the same 380 events agree on the intact order, every labeled incoming and outgoing degree, and reachability after every single deletion. Of 72,010 two-event deletions, only removing 221 and 228 distinguishes them. Only 128 → 255 differs. These records cannot force that protective link.

## A minimal switch

Use the [Batch 74 integer archive](../batch74/events.txt) and the [Batch 77](../batch77/README.md) model of vertex deletion without repair. Start with the 6,317 cover links H. A adds 128 → 255 and 0 → 273. B adds 128 → 273 and 0 → 255. All four are already reachable. Both graphs have 6,319 edges. The switch preserves each vertex’s two degree counts. Two additions per graph are minimal for distinct realizations with equal labeled degrees because every realization contains H, and one extra edge would be identified by the two changed counts.

## Why only one double loss distinguishes them

For 0 → 255, 0 → 273 and 128 → 273, three separate two-step routes in H go respectively through {93,107,118}, {110,117,125} and {154,192,212}. As long as the endpoints survive, at least one route survives any two deletions. Thus any use of these shortcuts can be replaced. For 128 → 255 the only intermediates are 221 and 228, each on a two-step route. Only deleting both exposes this shortcut. The replay checks the full surviving reachability matrices then differ at exactly that entry. The route proof covers the other 72,009 pairs without simulating them individually.

## Consequence for the hypothesis

By [Batch 78](../batch78/README.md), A protects all relationships across losses of up to two individually safe events. B fails once. Requiring that protection selects the direct link, but neither the intact record nor even these additional constraints require it. Counting degrees again after single losses would reveal adjacency by subtraction. Our post-loss observations are reachability only. This is a counterexample on one synthetic order, with no physical law, geometry or deletion process derived.

[Python replay](check79.py) · [Output](output.txt). Run python3 check79.py with assertions enabled. Code and data supplement, no new text credit.
