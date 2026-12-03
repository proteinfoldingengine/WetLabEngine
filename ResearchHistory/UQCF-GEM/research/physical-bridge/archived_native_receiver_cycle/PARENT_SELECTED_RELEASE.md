# An enclosing normalization chooses the release and runs the receiving write

In the previous seven-node example the experiment selected a source deletion and called normalization on its output. Here the original v16.53 normalizer generates both the cut and the subsequent guarded transfer inside one uninterrupted call. There is one initial invocation per run. The caller supplies a prepared tree and its measured rank profile. It supplies no individual cut, receiving address, transfer label, intermediate palette order, root plan or restart.

## Two runs from the same ten-node interior

The larger example has 13 nodes. Its outer root has a selector leaf, a ten-node subtree, and a disjoint spectator leaf. The subtree is physically identical in both inputs. The only difference is which single label the selector holds. The selector and subtree share just that label, either 0 or 1. The spectator shares nothing with either. The original ternary rank-two rule binds this unique overlap and passes it first in the subtree's local palette. Inside the subtree, the first branch holds both 0 and 1. The stock routine keeps the bound label there and removes the other as its first physical edit. The subsequent child call derives its own complementary-cover transfer. Both rank profiles are [2,2,3,1].

| In the 13-node tree | Selector holds 0 | Selector holds 1 |
|---|---|---|
| First edit, at branch 3 | Delete 1 | Delete 0 |
| Edit 7, at branch 9 | Release 0 | Release 1 |
| Edit 8, at branch 5 | Acquire 0 | Acquire 1 |
| Edits 9 and 10 | Put 0 into leaves 6 and 7 | Put 1 into leaves 6 and 7 |

Before edit 7, every incidence of the seven-node inner subtree agrees between runs, including both the releasing branch and the receiving subtree. The enclosing context supplies the distinction through the bound ordering. In both arms the original atomic producer and independent verifier reproduce each of the two deletions, including the before and after views. The original path verifier accepts both complete trajectories. Both eventually reach the same global endpoint.

The first deletion and the later release have a common upstream selector. The first deletion alone has no demonstrated causal power over the choice of transfer. There are direct causal controls on the guarded release and the receiving write. In separate fresh runs, restoring the released source bit just before the receiver step makes the original lift reject that step as requiring two edits. Withholding the acquired bit at entry to the original leaf writer makes its root-membership guard reject the write. Both controls succeed for both selector labels, with the selected plan and program position held fixed.

## What fixes the destination

For the order screen the ten-node tree is run directly with an external selector leaf holding 0 or 1. Physical addresses in this smaller tree are two less than their counterparts inside the larger example. The four upper supports of the inner tree, in reference order, are {2}, {2}, {0}, {1}. The first branch has two leaves that each hold 2. Only one upper branch initially holds the chosen label. During complementary-cover cleanup, the only remaining physical site missing that label is the first site in traversal order that originally lacked it. The stock canonical upper target puts its first palette label on the first two branches. Its first missing site in that target is therefore the third branch. The initial missing site is among the first two and must differ from the third. At the start of the transfer the third branch has room in its complement: in this three-label example no site can own both other missing labels at the third position, since the first two sites would both have to hold those two labels initially. Every initial upper support is a singleton.

The original transfer consequently releases the chosen label at the third branch and installs it at the unique site that still lacks it. The destination can be read directly from the physical state immediately before release. The convention for reaching that state and for designating the source uses traversal order. Whenever the branch with two leaves receives the transfer, its canonical upper support at the end of this inner call consists solely of that label. The stock clearance writes it into both leaves. Receipt of a label at a leaf branch has no descendant writer to exercise.

The checker permutes all 24 global palette orders, six outer sibling orders, 24 inner sibling orders, and both leaf orders for each of the two singleton preparations. Every complete path passed the independent v16.53 verifier against its own canonical endpoint. The labels and sites were mapped back to the same physical identities before comparison.

| Check | Runs |
|---|---:|
| Guarded release and acquisition of the unique overlap label | 13,824 / 13,824 |
| Original inner traversal, with every other order varied | 576 / 576 use the same physical route |
| Guarded transfer selects the branch with two leaves | 4,608 / 13,824 |
| Both leaves store the transferred label at inner completion when selected | 4,608 / 4,608 |

The orders are exhaustive for the ten-node pair. The 13-node enclosing construction and its interventions were verified under the reference traversal. Both constructions are new inputs to the historical code. The prepared overlap determines what is released once normalization starts. Why normalization starts and what fixes a physical traversal before the release remain open. The stored quantity demonstrated here is a label that distinguishes the selected source event in this pair.

[Checker](parent_selected_release.py) · [Physical trajectories, atomic records, interventions and routing counts](parent_selected_release_results.json) · [Previous leaf-memory result](RECEIVER_LEAF_MEMORY.md) · [Historical normalizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

From the repository root, run with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/parent_selected_release.py ResearchHistory/UQCF-GEM/demos
```
