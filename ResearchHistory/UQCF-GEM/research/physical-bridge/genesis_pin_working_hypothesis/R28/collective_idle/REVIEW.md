# Which distinctions must survive?

The UQCF Science Agent independently reviewed the mathematical claims in [working §§4.19.1–3](https://github.com/proteinfoldingengine/WetLabEngine/blob/8f2d98d5e071296f6176f14f6f45d47bb7324072/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#4191-can-collective-incompatibility-rule-out-doing-nothing). The review applies to the frozen proofs and sections listed here. None of these results establishes physical initiation.

| Section | Evidence | Draft | Assessment |
| --- | --- | --- | --- |
| 4.19.1 | [d865b1a25](https://github.com/proteinfoldingengine/WetLabEngine/commit/d865b1a2500633c0acac6f835c3dd9e30dfaed96) | [f3f0f37f3](https://github.com/proteinfoldingengine/WetLabEngine/commit/f3f0f37f31dfd36b41241805f89e5e816a7fa197) | [Review 8039641819](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8039641819) |
| 4.19.2 | [f994b99ac](https://github.com/proteinfoldingengine/WetLabEngine/commit/f994b99ac4e748c9f0a9f722791e3e525505228d) | [44fce945d](https://github.com/proteinfoldingengine/WetLabEngine/commit/44fce945d9be2c6f5b1b648965876e0efab9d364) | [Review 8039641819](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8039641819) |
| 4.19.3 | [46a8bebf6](https://github.com/proteinfoldingengine/WetLabEngine/commit/46a8bebf6f9c90056910801f8194a41d67c5199d) | [8f2d98d5e](https://github.com/proteinfoldingengine/WetLabEngine/commit/8f2d98d5e071296f6176f14f6f45d47bb7324072) | [Review 8039641819](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8039641819) |

The reviewer reproduced and conditionally supported all three sections. No change to a constant or bound was requested. In [the pure-record proof](PROOF.md) the estimate on the norm difference uses t ≤ 1, established in the preceding step by t ≤ c/b < 1. The reviewer verified the unitality statement in the preprint. I separately checked [the published text of Lie and Jeong](https://physics.snu.ac.kr/hjeong/pdf/2021/Randomness%20for%20quantum%20channels_Genericity%20of%20catalysis%20and%20quantum%20advantage%20of%20uniformness), where the relevant result is Theorem 3. It is Theorem 6 in [version 2 of the preprint](https://arxiv.org/abs/2010.14795v2).

## How many pairs can disappear?

**Reviewer observation and subsequent exact check.** The reviewer reported a rotation giving three zero distances and three distances of 2/3 at the mixed boundary. I verified this independently in [an exact calculation](check_edges.py). This integration check and the counting inference below were added after review.

In the boundary construction of [§4.19.2](MIXED.md), the auxiliary channel annihilates Y and Z. Its image of X has trace norm 2. A Hadamard rotation before that encoding sends the apex of the tetrahedron to X coordinate 1 and all three other vertices to X coordinate −1/3. Thus the three base edges vanish together. The remaining three distances each equal (1+1/3) × 2/4 = 2/3.

Equal auxiliary outputs define equivalence classes. A nonconstant list of four outputs can have at most three equal pairs, attained by grouping three outputs together and leaving the fourth distinct. The [closing corollary](SURVIVAL.md) excludes a constant list for c < 1/2. This gives the exact maximum of three lost pairs for √2−1 ≤ c < 1/2 because the same boundary construction passes every such ceiling. Below √2−1 the all-pairs bound rules out even one loss. At 1/2 idle allows all six losses.

## Checks at integration

The final submission at `8f2d98d5e071296f6176f14f6f45d47bb7324072` retained the 12 source files from the three packets byte for byte. Removing the three new subsections restores the original working paper at `b2e14dffaea68515fbc5556c1defc64c343662d6`. The independent review labels were added after the frozen submission.

As an additional engineering check, I ran [a separate numerical implementation](check_channels.py) with NumPy 2.3.5 after the scope was frozen. This check is outside the independent review and supplies no proof. It constructs 600 pure and 600 mixed starting records over auxiliary dimensions 2, 3, 4, 6 and 8. It calculates the retained convex hull distance by enumeration of its faces, checks the six observed distances, and reconstructs the joint state of the input reference and the auxiliary output from the six differences.

Run `OPENBLAS_NUM_THREADS=1 python3 -B check_channels.py` with assertions enabled. All assertions passed. The retained hull excluded its center within numerical tolerance for 526 pure and 504 mixed instances. The computed optimum was below √2−1 for 304 and 149 cases respectively. These counts describe this seeded check only.

## Interpretation

The numerical level 1/3 yields a guarantee on every pair for either type of starting record. Excluding the center suffices for at least one pair even with a mixed record. The estimates for every pair are separately attainable in the tetrahedral example. The lower estimate for the best surviving pair makes no claim of sharpness. The state of the initial family does not mandate the retained restriction or cause an operation to occur. The adopted edition and WetLabEngine main are unchanged.
