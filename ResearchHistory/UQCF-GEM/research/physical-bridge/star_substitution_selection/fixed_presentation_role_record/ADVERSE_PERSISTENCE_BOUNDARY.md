# Post-freeze persistence boundary for the remote-write result

Source: https://github.com/proteinfoldingengine/WetLabEngine/pull/227#issuecomment-7391425997  
Source comment ID: 7391425997  
Created: 2026-12-03T20:33:31Z  
Relation to frozen science: post-freeze adverse and positive boundary evidence for independent review; not part of science SHA `a0075c01e25ea55f22b5851b478c87d203d5e243`.

The archived maximum-layer primitive can change durable original ownership even when two proposed paths have the same starting and ending holdings and the same per-row signed words. The particular full M8 family in PR #227 has a low-rank checkpoint that blocks that effect for its starting originals.

## Criterion for `clip`

In a layer every input vertex H_j is replaced by a superset H'_j or itself. The additions-before-deletions join preserves every incidence present at both endpoints. Consequently an incidence survives every frame of the output iff it survives every enriched vertex. Any input vertex already of rank at most q remains a vertex through all layers, possibly coalesced with an identical immediate neighbor; no peak-above-q layer shadows it. Under a fixed flat parent and upward-only P1 original transport, an initially present row/role original is still at its row iff the incidence never disappears in the emitted path. Thus a single low-rank absence certifies irreversible original departure regardless of how the guard edits higher layers.

That blocks durable contrast in the PR #227 M8 alternate-order family: with the given full floors and permanent roles, the fully renamed outward-turn vertex has exactly the starting rank q and lacks the original chosen incidence at every participating row. No clipping layer can restore those originals' retention. The other initially held incidences are in every input frame and remain in every output. This statement is for flat upward tagging, an unchanged fully renamed checkpoint and the tested finite-support family; it does not assert what arbitrary nested readers can consume.

## Positive boundary outside the complete M8 caller

Run the unchanged pinned `clip` on a prepared three-row path at q=2 and interpret emitted rows as leaves of a common fixed parent for original tags. Start A={0}, B={0,1}, C={2}. Let A gain then lose 1, and B lose then regain 0. The source role 0 at B starts with its original unit. At the two serial interleavings, B's absence occurs only at the rank-three singleton frame {0}|{1}|{2}. The archived shadow selects (0,1), adds 0 back to B, and removes the proposed loss from the emitted path. B retains its original. In the four nonserial interleavings a rank-two frame includes A holding 1 while B lacks 0. The absence persists through clipping and B's original arrives at its parent; B's later gain is empty. All output frames have rank exactly two and terminal memberships match in all six. This is a persistent ownership difference, not a terminal membership difference. The emitted per-row signed words differ: the input words are matched, but the guard suppresses a write in the serial arms.

The pinned original producer `clip` and the independent historical `_layer_check` plus `_primitive` were run on all six interleavings under all six numerical label permutations (36 checks). Only physical-priority ordering 0<1<2 yielded the two preserved cases; other priorities allowed B's unit to leave in all six. These are accepted layer/path checks on a prepared primitive, not verified full M8 invocations and not an inherited physical grade reader. The path order and floor/cover target are supplied, so this advances conditional provenance preservation rather than native event generation. The next discriminating check is an inherited caller that reaches this kind of guarded-away loss and consumes its surviving original locally after the visible mark is gone.
