# Does preserving quantum distinctions force reciprocal interaction?

15 December 2026 · Genesis Pin research note · Unreviewed · Physical bridge NOT_DERIVED

**No universal necessity follows from finite distinguishability alone.** Identity and independent local unitaries preserve it. A stronger conditional result holds for the two-leaf correction. When a reversible implementation must resolve both leaves using only three record states in total, one leaf must be able to influence the other. Exchange symmetry forces influence in both directions under the same operation. A fourth record state permits a completely independent correction of each leaf.

The inference is about the number of distinguishable records available to a specified correction. A finite *upper bound of three* has not been derived from the chart. The [prior capacity audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/931a23af2d0fb27d4bc7c706980fc5c9fe1d0020/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_capacity_without_recurrence/README.md) established the rank used by one channel. A different channel can use more directions while producing the same classical chart data.

## Main comparison

A leaf records whether holder A, holder B or both hold it. On a blank auxiliary input all nine charts resolve into the four singleton-only charts and a tag. Terminal blanks stay fixed. The [stock representation](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L55) supplies holder and leaf exchanges. We varied the allowed amplitudes and the size of the auxiliary. Each implementation uses a single fixed operation.

| Question | Three tag states including blank | Four states as independent binary flags |
|---|---|---|
| Can the global transformation preserve every distinction? | Yes | Yes |
| Can both leaves be completely insensitive to the opposite input? | Impossible, even without symmetry | Yes |
| Do the two swaps guarantee a measurable influence in both directions? | Yes, with coherent access to the leaf registers | No |
| How much leaf entanglement can a suitable independent preparation guarantee? | Negativity at least $3\sqrt6/16$, sharp | Zero for this product implementation |
| Can ordinary chart probabilities distinguish the balanced examples? | All 81 entries agree | All 81 entries agree |
| Can a reader recover the set of removed leaves given a resolved terminal and the tag? | At best 8/9 for uniform chart inputs in either balanced example | Always |

**One-use test.** Hold the receiving leaf in a fixed mixture of the equal coherent singleton superposition (75%) and the duplicated state (25%). Change the other leaf from a singleton to duplicated. The probability of finding the receiver in the antisymmetric singleton superposition increases by **at least 25 percentage points**. Reverse the roles with the same law and the bound still holds. The readout is invariant under interchanging holder names. Ordinary membership tests need not see it.

**No chosen sender.** Identical independent half mixtures on the two leaves yield perfectly agreeing local parity readings, with probability of the odd outcome between 1/4 and 1/2. An additional phase-sensitive control distinguishes entanglement from this observable agreement. The coherent input gives negativity 4/9 and its dephased version gives zero under every archived real lift, with the same parity statistics.

[Proof and counterexamples](LEAVES.md) · [Sharp entanglement theorem](ENTANGLEMENT.md) · [Replay of all 16 legal source–terminal pairs and receipt test](RECEIPTS.md)

## Three meanings of reciprocity

1. **Influence between records.** The first result uses only blank inputs and a reduced two-leaf channel. The two leaves are independent register factors in the supplied representation. They are different from the two holders. For a closed nonproduct bipartite unitary with unrestricted local operations, two-way signalling is already known from [Beckman et al., theorem 7](https://www.preskill.caltech.edu/pubs/preskill-2001-causal.pdf#page=16). The leaf result needs a separate proof because the tag starts blank and is discarded.
2. **Reverse transitions between chart sectors.** The [shared-thread bridge argument](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7753979471) identifies a sufficient condition for reverse blocks across the only connection between two sides of a cut. In the actual 27-dimensional model we find a symmetric completion with zero reverse amplitude from every terminal to chart 33 despite certain forward correction from 33 blank. Only one extra moving dimension beyond the stock reflection is needed. Minimizing rank of change would uniquely choose the reflection, an extra assumption. [Sharp circulation bounds](PROOF.md) · [Cost of forbidding a reverse chart block](INCOMPARABLE.md)
3. **Redistribution of one particular record.** At fixed chart AA, the reverse transfer guaranteed by the archived correction can be limited to the distinction between blank and occupied. We also construct one fixed completion under which a phase invisible to either holder separately routes logical distinguishability d between chart and tag as $d\cos^2(\phi/2)$ and $d\sin^2(\phi/2)$. Joint distinguishability remains d. This result uses a second application if starting from the damaged chart. Another completion with the same first outputs does not route by phase. [Construction, bounds and controls](CHANNELS.md)

The results concern permitted responses. They neither derive a generator nor require an operation to execute. Withdrawal-only support applies to the prescribed blank correction. Extending it to every tag would contradict finite closed reversibility as established [previously](https://github.com/proteinfoldingengine/WetLabEngine/blob/931a23af2d0fb27d4bc7c706980fc5c9fe1d0020/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_capacity_without_recurrence/CLOSED.md).

## Next physical test

The stock recorder distinguishes four sets of removed leaves behind each terminal. Determine whether an inherited operation actually consumes that distinction after the terminal is fixed and other chart coherence is unavailable. Perfect access would exclude the three-state implementation for the balanced data. Failure of one readout would leave the size of the accessible space open. The chart must independently justify either a tight capacity restriction or a physical operation able to use the larger space.

## Reproduction

Use Python 3.12 with NumPy 2.3.5, with assertions enabled. Keep this research branch's sibling directories kl_correction_reference_reuse and kl_leaf_access. From this directory run

~~~bash
python3 verify.py
~~~

[Verifier](verify.py) checks the five inherited Git blob IDs, runs all seven scripts offline and compares bytes. The algebra establishes the universal bounds. Numerical controls include six archived coefficient pairs and 256 seeded complex examples. The incomparable-weight controls also use exact integer arithmetic.

| Test | Code | Output |
|---|---|---|
| Two leaves, entanglement and independent flags | [leaves.py](leaves.py) | [leaves.txt](leaves.txt) |
| Receipt sets and accessible histories | [receipts.py](receipts.py) | [receipts.txt](receipts.txt) |
| Directed sector flow | [flow.py](flow.py) | [flow.txt](flow.txt) |
| Incomparable transitions | [incomparable.py](incomparable.py) | [incomparable.txt](incomparable.txt) |
| Chart and tag channels | [reverse.py](reverse.py) | [reverse.txt](reverse.txt) |
| One fixed phase-sensitive operation | [phase.py](phase.py) | [phase.txt](phase.txt) |
| Alternative completions | [split.py](split.py) | [split.txt](split.txt) |
