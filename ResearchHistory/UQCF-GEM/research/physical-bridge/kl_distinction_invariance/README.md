# Does a new distinction force the shared chart to exchange weight?

Genesis Pin · 16 December 2026 · Draft for review · Physical bridge NOT_DERIVED

**No for newly accessible information in general. Yes conditionally for a new local signal that survives both relabelings in this model.** Even perfect new local distinguishability can coexist with an isolated fully shared chart. When the input alternatives themselves are invariant under both exchanges, a new local signal instead certifies nonzero transfer. This does not explain why the signal must arise.

## Three different questions

1. Can a common closed isometry turn identical global inputs into distinct ones, or nonorthogonal pure inputs into orthogonal ones? No. Its defining equation preserves inner products. An independent new input label would require separate preparation or a different input space.
2. Can an existing global difference become accessible in a part that was initially blind? Yes. We give two cases where the fully shared chart never participates.
3. If a locally hidden distinction is required to become visible without relying on which holder or leaf is named, does that constrain transfer? Yes for the symmetry contract below. This is a test of necessity conditional on a specified kind of new response.

The [latest staged comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7774263345) and [earlier branch-invariant read](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7764140847) distinguish supplied phase choices and access to labels in a different eight-chart sector. Here we use the [original nine charts](https://github.com/proteinfoldingengine/WetLabEngine/tree/2c5109a7979841a1eaaf0a4171862598c9b39ee2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_unresolved_response). No ceiling from the eight-chart sector is assumed.

## Scope

Digits 1 and 2 give the holder of a leaf and 3 means both. Work in the five unresolved charts 31,32,13,23,33. Let d denote the ket 33, P the four-single projector and s the normalized equal sum of those four singles. H exchanges holders and L exchanges leaves. U is any closed unitary preserving the unresolved sector and commuting with both ordinary permutations. The remaining four terminal kets may be fixed. We use no additional record, timing rule or completion requirement. Define

$$
p=1-|\langle d|U|d\rangle|^2 .
$$

This parameter diagnoses a candidate, without choosing its value. At p=0 the fully shared ray is invariant. Mixing elsewhere remains possible. Holder and leaf decompositions are separate views of the same charts.

## Two counterexamples at p=0

Put $J=PHL$. On the singles J interchanges opposite members 31 with 23 and 32 with 13. It vanishes off P. Consider

$$
|\psi_\pm\rangle=(|31\rangle\pm i|23\rangle)/\sqrt2,\qquad
U=I-P+(P-iJ)/\sqrt2.
$$

The inputs are orthogonal and coincide on every chart probability, both individual holder states and both individual leaf states. This follows because the terms differ at every factor in either description. Since $J^2=P$, U is unitary. It commutes with H and L, fixes 33 and sends the two inputs to 31 and 23 up to phase. **Each individual holder and each leaf now has perfectly distinguishable alternatives.** They use different named values. HL exchanges the two input density operators, so no effect invariant under both relabelings can tell them apart.

The conclusion does not depend on permitting an imaginary coupling. Take real signs in the input and the [previous real reflection](https://github.com/proteinfoldingengine/WetLabEngine/tree/2c5109a7979841a1eaaf0a4171862598c9b39ee2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_forced_mixing/) $I-2|s\rangle\langle s|$. Plus moves onto 13 and 32 with equal weights. Minus stays on 31 and 23. The individual trace distances rise from zero to 1/2. The named chart distributions are disjoint. In both examples every output is still singly duplicated. There is no change in total legal count or availability of a triggering withdrawal.

These maps are counterexamples to a universal inference. They include direct cross-single mixing and are not inherited forward withdrawals. Under the stricter [comparable-only support](https://github.com/proteinfoldingengine/WetLabEngine/blob/2c5109a7979841a1eaaf0a4171862598c9b39ee2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_unresolved_response/PROOF.md) the symmetric unitary is diagonal. Then every initially hidden pair considered here stays locally hidden, since diagonal phases preserve the positions of its difference entries.

## What changes if the distinction must survive relabeling?

For two input density operators with identical one-leaf and one-holder reductions write their difference as D. Average by conjugation over I,H,L,HL and denote this linear projection by a bar. An invariant effect has the same expectation on an operator and its average. This is an algebraic test, not a physical averaging step or a derivation that labels are inaccessible. For general background see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). For individually invariant preparations no averaging is needed.

The only possible entries of D are the pairs 31:23 and 32:13 and their adjoints. The population of each single is fixed by the corresponding definite leaf value. Normalization fixes the 33 population. Coherences involving 33 and any single, or the two singles with the same duplicate location, are visible in a leaf reduction. Remaining pairs with the same definite holder are visible in a holder reduction. Thus the hidden Hermitian difference space is four real dimensional. Both exchanges together collapse it to one real direction,

$$
\overline D=cJ,\qquad c=\langle s|D|s\rangle,\qquad |c|\le1/2.
$$

The bound follows from the trace norm at most two of a difference of states, and the four unit singular values of J. The equal mixtures of the two opposite-pair real plus signs versus their minus counterparts attain it.

On the four singles each of the four sign characters of H,L occurs once. Only the invariant character s can mix with d. Each other character acquires only a phase. Since J has eigenvalue +1 on s and vanishes on d, this gives the exact change

$$
\overline{UDU^\dagger}-\overline D
=c\left(U|s\rangle\langle s|U^\dagger-|s\rangle\langle s|\right).
$$

At zero transfer **every invariant effect retains its initial signed contrast**. A previously blind invariant effect cannot acquire sensitivity. This statement allows an existing invariant joint effect to distinguish the inputs already. It does not claim the initial globally invariant contrast was zero.

The probability gap at 33 is $|c|p$. The gap g for a given holder holding both leaves, averaged over holder names, or for a given leaf being shared, averaged over leaf names, is

$$
g=|c|p/2\le p/4 .
$$

For invariant inputs these are the actual individual probabilities compared between preparations. To see this, 33 contributes one to each test, whereas the equal single population contributes one half. For the complete local states of the symmetrized alternatives the trace distance is $|c|\sqrt{p(2-p)}/2$. Indeed in either local decomposition d is ff and s is the symmetric sum of fg and gf, with f the full value and g here denoting the equal singleton ket. Writing $Us=\alpha s+\beta d$ gives diagonal differences of opposite sign and magnitude $|c|p/2$, and off-diagonal magnitude $|c|\sqrt{p(1-p)/2}$.

## A quantitative implication without selecting an endpoint

Any established invariant membership gap g forces $p\ge4g$. By the [previous sharp bound](https://github.com/proteinfoldingengine/WetLabEngine/tree/2c5109a7979841a1eaaf0a4171862598c9b39ee2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_forced_mixing/), each single must then connect to at least two others, each with probability at least

$$
\frac{(1-\sqrt{1-4g})^2}{16}.
$$

This bound is attainable for every g from zero to 1/4 by the invariant matched pair and the real s,d rotation with p equal to 4g and the other character phases one. No lower bound on g follows from conservation. For example g=1/8 would require p at least 1/2 and two individual transition probabilities at least 0.00536 per single. These are logical implications within one transformation. They do not assign a chronology or identify a native physical interaction.

**Next test.** Determine whether the actual participant's available variables distinguish which leaf it holds, or only quantities invariant under leaf exchange. This would separate the counterexample from the transfer certificate. Invariance of only one read under one exchange is weaker than invariance under both used here.

## Verification

[Script](distinction.py) · [Recorded output](distinction.txt). The previous pinned replay and its inherited checks run first. The new test independently computes marginal constraint ranks, both counterexamples and all identities on a basis of hidden differences for 256 seeded symmetric controls. The proof is analytical.

~~~bash
set -eo pipefail
python3 -B distinction.py | diff -u distinction.txt -
~~~
