# Coherent absorber binding audit

## Status and source

This is an independent in-session reconstruction and execution of the frozen source. It is a retrospective audit. The binding, use of the channel and choice to collect its outcomes are supplied. This work does not establish a native Genesis call or a necessary interaction.

The audited result is [PR 268 comment 7587666125](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7587666125). The unchanged module is [predictive_consumer.py at commit 33710b92f7d89e6bdc73c31d49f0fe50c6010c38](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/predictive_consumer.py). Its locally verified Git blob hash is `9ecbd92ccde7c8e60b245d5939551ed02e384ae0`. The local copy is byte-for-byte equal to that blob. Its function `qutrit_absorbing_channel_kraus` is executed unchanged.

Run `python check_binding.py` in this directory with NumPy and SymPy installed. The script verifies the source hash, writes `results.json` and prints the complete results. `check_binding.log` is the saved output. The exact calculation uses a different Gram factor for the source defect matrix, avoiding an eigenvector convention. The full channels agree on all 81 matrix units to maximum absolute error 3.34e-16. Exact assertions cover the nine quiet matrix units, all 36 units supported in Q, and six simultaneous coordinate permutations.

## Verified positive result

Use the ordered pair representation record R first and carrier C second. Indices are cyclic modulo three. Define

\[
v_j=\frac{|j+1,j\rangle+|j+2,j\rangle}{\sqrt2},\qquad
w_j=\frac{|j+1,j\rangle-|j+2,j\rangle}{\sqrt2},\qquad
x_j=|j,j\rangle.
\]

Let V, J and X contain these columns. Then S=VV†, T=JJ†, E=XX† and Q=S+T=I-E. Each fiber has the supplied ordered basis (v_j,w_j,x_j). Binding the original qutrit absorber with active matrix M=[[1/2,-1/3],[0,2/3]] to these three fibers, and coherently summing corresponding Kraus amplitudes, produces a CPTP channel on the full nine-dimensional space. Every outcome preserves Q. Its restriction to Q is exactly

\[
\Phi(Z)=AZA^\dagger+BZB^\dagger,\qquad
A=S+\tfrac12T,\quad B=\tfrac{\sqrt3}{2}VJ^\dagger.
\]

Every state on S is fixed. The signal effect of the aggregated loss outcomes on Q is B†B=3T/4. It has probability zero for every quiet state on S. Its probability on the stated disturbed preparation is 3/16. This is an outcome probability conditional on using the channel. It is not a probability that the channel gets invoked.

For

\[
H=\frac1{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix},
\quad z=VHV^\dagger,\quad Z=\frac{z+\Delta_R(z)}2,
\]

the intact joint state has rank three and Z has rank six. The carrier marginal is the same before and after the record-local disturbance. The disturbed deficit falls from Tr(TZ)=1/4 to Tr(TΦ(Z))=1/16. The matching weight Tr(EZ) remains zero throughout these Q inputs. Thus the deficit concerns departure from the coherent writer image, and should not be conflated with occupation of a matching coordinate.

The carrier's single nonzero off-diagonal pair changes from −1/27 to −11/432. With the previously supplied closure effect having active block [[1/4,-1/6],[-1/6,5/9]], the later read probability changes from 485/3888 to 235/1944, a decrease of 5/1296. Every output and every loss outcome is included. Both full-factor marginals are printed in `results.json`.

## A necessary distinction about the loss environment

The comment's coherent block sum is a valid implementation. Coherence of the complete input route matters for fixing all quiet states. If the entire carrier-coordinate j is resolved as a classical route, including the survival branch, the channel dephases the logical quiet state. On z this changes the joint state by trace distance 2/27. It still lowers the same disturbed deficit to 1/16, so the deficit alone would miss that failure.

However, resolving j only on the loss outcomes leaves every quiet state exactly fixed. Use the single coherent survival operator A and three loss operators

\[
B_j=\frac{\sqrt3}{2}|v_j\rangle\langle w_j|.
\]

The operators satisfy A†A+ΣB_j†B_j=Q. They define a CPTP channel on Q. A full nine-dimensional completion is obtained by retaining the original common survival operator and resolving only the original two loss rows across j. This is also checked as trace preserving. The quiet state is unaffected because every loss branch vanishes on S and the survival branch is identity there.

| Restricted implementation | Kraus rank on Q | Quiet states on S | Disturbed T weight | Carrier off-diagonal entry | Closure probability |
|---|---|---|---|---|---|
| Common loss amplitude | 2 | Fixed | 1/16 | −11/432 | 235/1944 |
| j resolved on loss only | 4 | Fixed | 1/16 | −25/864 | 949/7776 |

The full loss-resolved extension has Kraus rank seven. The common-index condition therefore selects one coherent return and uses fewer restricted Kraus directions. Quietness and a strict decrease alone do not make an unlabelled loss environment necessary. This is a concrete audit of the new implementation wording, not a claim to discover the general Schur-return freedom already discussed in PR 268 comment 7586028725.

## Basis information and phase choice

Projectors onto S and T alone do not specify a partial isometry from T back to S. Replacing J by J D, with D=diag(1,1,−1), leaves S, T and every one-dimensional complementary-ray projector unchanged. Keep the stock absorber matrix fixed in the newly declared ordered triads. The restricted jump becomes (√3/2)V D†J†. This again fixes all S inputs, yields jump probability 3/16 and leaves final deficit 1/16. Nevertheless, on the same Z its carrier off-diagonal entry differs from the original output by −1/144. Its closure probability is 479/3888.

This does not mean that the archived source has undefined matrix entries. The stock source supplies active axes and a concrete M. The freedom appears when importing those axes into the joint writer pair. If an inherited rule already supplied a coherent identification of these axes with each fiber, that rule could settle the choice. This audit does not find or execute such a rule. Imposing full permutation covariance could further restrict the phase choices, so this example is not a claim that every phase choice survives every additional symmetry requirement.

## Permutation scope of the full extension

The restricted Q channel is covariant under all six simultaneous permutations of record and carrier coordinates. Under a permutation π, V transforms without a sign while J acquires the common parity sign of π. Consequently A is invariant and B changes by an irrelevant global sign.

The particular full nine-dimensional lift of the unchanged stock absorber fails this covariance test on E. Its survival operator is

\[
K_0=S+\tfrac12T+\tfrac23E-\tfrac13JX^\dagger.
\]

The last term changes sign under odd coordinate permutations. On the test input |0,0⟩⟨0,0|, the squared Frobenius difference between permuting before and after the full channel is 32/81 for each odd permutation and zero for each even permutation. This exact result concerns the declared cyclic orientation of w_j and a fixed stock M in every ordered triad. Transporting M covariantly along with a basis convention would describe a different comparison and requires specifying that transport rule.

This failure does not invalidate the positive Q-only result, since the tested Q trajectory never occupies E. It also does not prove that a covariant full extension is impossible. For example, the two operators S+T/2+E and (√3/2)VJ† define a covariant CPTP extension with the same Q action. Their action on E differs from the full stock absorber binding. Thus a full-space law needs an explicit extension choice if it is to apply when a matching coordinate becomes occupied.

## What this closes and leaves open

The existing absorber can supply the proposed quiet-preserving partial transfer once the declared joint binding is installed. This positive conditional statement survives both exact reconstruction and execution of the original module. A local record disturbance changes the joint support while leaving the carrier marginal unchanged. The later joint channel can read that distinction and change the carrier.

The audit exposes the additional information in the binding. It identifies the source anchor with v_j, identifies the source active axes with w_j and x_j, coordinates environments across fibers, and invokes the channel. A rule supplying and using those identifications remains to be demonstrated. The general source function accepts a supplied 2×2 contraction and builds a supplied 3D channel. It does not construct the writer fibers or call itself on the nine-dimensional pair.
