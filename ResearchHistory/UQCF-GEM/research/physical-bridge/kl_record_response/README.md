# Does a quantum record require a responsive interaction?

UQCF-GEM · Exploratory theory · 15 December 2026 (Arizona) · Independent review pending

**No such physical necessity follows from orthogonality, even with perfect internal correlation.** Orthogonal records have a mathematical separator. A record of another variable can also have a fixed relationship to that variable. Neither statement supplies a physical operation capable of making a further system depend on the distinction. If distinguishability is defined by a permitted response, the existence of a response is already a premise.

We derive a quantitative result on the existing 25-chart space. For an exchange-sign record, the archived withdrawal support forces zero contrast in every other membership, including their joint state. Allowing changes in leaf ownership gives an exact upper envelope for that contrast. The bound is over possible isometries. No particular interaction, observation, order of events or elapsed time enters the bound. Explicit examples test attainability.

## 1. Which implication is at issue?

For two orthogonal vectors, projection onto one separates them in the full matrix algebra. This fact supplies neither a physical reader nor permission to couple the record to anything else. The same record can belong to a model with only transformations acting independently of its value or one with a value-dependent coupling. Even a ready two-state recipient and a controlled copy are extra structure. On orthogonal inputs the abstract assignment $|r_j\rangle|b\rangle\mapsto|r_j\rangle|b_j\rangle$ with orthogonal recipient outputs preserves inner products. The ability to write this map does not make it physically available.

We use a strong test for a consequence elsewhere. Identify the degrees carrying the record and compare the reduced states of *everything else jointly*. If the two reduced states are equal, no statistic of those other degrees alone can respond differently. This comparison is a state identity. No measurement takes place. It does not exclude differences in the carrier or in correlations spanning it. A completely unspecified notion of interaction cannot be tested from two state vectors alone.

A perfect correlation between two records is a different implication. It gives a conditional dependence without an arrow of causation. Section 3 makes such a pair without assuming a preparation history. For background on the role of accessible tests see [Matthews, Wehner and Winter](https://arxiv.org/abs/0810.2327).

## 2. A distinction fixed by exchange symmetry

Use the same five-vertex tree as [the earlier record-identity investigation](https://github.com/proteinfoldingengine/WetLabEngine/blob/e1d5a2120cc0fe31e9733bc62197815cd969452d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_record_identity/README.md). The root is 0 and the branches are 0–1–3 and 0–2–4. The [archived rule](../kl_leaf_access/stock/atomic.py) requires ancestor closure and preservation of the union. There are 25 ordered two-row charts and 40 directed withdrawals. We use a different pair of states from the split-versus-together test.

Let A = 0123 / 0124 and B = 0124 / 0123, with a slash separating rows. Write chart labels as kets. In both, the two parent vertices 1 and 2 are present in both rows. Only the assignments of the two leaves to holders differ. Let

$$
R_+=(A+B)/\sqrt2,\qquad R_-=(A-B)/\sqrt2.
$$

These vectors are orthogonal. Either interchanging the rows or interchanging the two branches exchanges A and B. The two vectors therefore have eigenvalues +1 and −1 respectively under either exchange. Their density operators are invariant. The binary distinction can be specified by exchange parity without naming a preferred row or branch, or setting a laboratory phase. This uses the ordinary permutation representation on the chart basis. The representation and coherent states are model assumptions. A model that quotients away the odd sector would remove one alternative.

The record carrier consists of the four leaf-membership bits. All other membership bits are the exterior E. We embed valid charts into the occupancy basis to define this restriction. Invalid charts supply no physical states. No auxiliary register is used. The exterior includes the internal vertices of both rows and has room for nontrivial changes.

A uniquely held leaf cannot be withdrawn under the stock rule. Every permissible descendant of A has its original leaf assignment, every descendant of B has the other one. There are four descendants of each including the input. Thus for **any** coherent isometry V with that support, even if every extra output system is included in E,

$$
\operatorname{Tr}_{\rm leaves}(|VA\rangle\langle VB|)=0.
$$

The two output exterior states for $R_+$ and $R_-$ are identical. This includes nonidle maps. For example, A and B may each be mapped to the normalized sum of their own two one-withdrawal alternatives with coefficient $1/\sqrt2$ per alternative. The two images are orthogonal. Their exterior density operators for the two signs coincide. The single-use source map respects withdrawal support. Its extension to a closed unitary on the entire chart space needs reverse directions. No claim is made that a nontrivial global deletion-only unitary exists.

### Does merely admitting the reverse arrows repair this?

Even allowing **every comparable chart** as an output of a single transformation leaves these signs invisible to E. Here comparable means coordinatewise inclusion in either direction, so this grants the whole descendant and ancestor sets. A descendant keeps the original unique owners. A strict ancestor can duplicate either leaf or both. Since the original assignments disagree at both leaves, the only common output assignment has both leaves in both rows. Ancestor closure then fixes the entire chart to 01234 / 01234. With one direction per chart, orthogonality of the two columns makes the product of their coefficients there zero. All other cross terms vanish on restriction to E by distinct leaf assignments. Thus a single map that gives exterior contrast needs some matrix element to an incomparable chart, in this chart-only model.

This is a support test on the full map. A sequence of separately comparable moves could have incomparable net support. Extra degrees at the fully duplicated chart could also change the conclusion. The result complements the [unresolved-sector study](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759957270) on nine charts. Here the proof is specific to the two records and does not require the map to respect swaps or fix terminal states.

## 3. A genuine correlation with no assumed source history

Place two copies of the same two-branch pattern below one common root, with two holder rows. There are eleven tree vertices. Both rows contain all seven nonleaf vertices. In each copy the two leaves are split across holders in one of its two orientations. In the resulting four-dimensional subspace let the two complete alternatives be $R_+\otimes R_+$ and $R_-\otimes R_-$. The factors here are disjoint sets of existing leaf bits. No source label is stored in an extra register.

In the equal mixture, both copies have equally likely exchange signs and the signs agree perfectly. In operator language each local exchange has expectation zero and their product has expectation one. Both record states are invariant as densities under exchange of copies, branches within either copy and the common row swap. This is a static record of a relationship. It says nothing about which copy was first.

Every one of the four underlying leaf assignments has a disjoint 16-chart descendant set. Hence everything outside the two leaf carriers has identical reduced states on the two alternatives for any withdrawal-supported isometry. As a separate counterfactual on the full four-dimensional span, hold the second copy fixed and vary the first sign. This comparison is outside the support of the equal correlated mixture. Tracing out just the first copy's leaf bits kills the sign difference, even if the second copy and every other degree are retained jointly. This separates a pre-existing correlation from the ability to transmit the first sign to an independently held second system.

## 4. How much ownership change could make the sign consequential?

Return to the five-vertex tree. Remove the withdrawal-only restriction temporarily. For any isometry V define q as the average squared weight, on basis inputs A and B with equal weights, of output charts whose leaf assignment differs from that input. It is a property of the map on the basis, not a count of actual edits or a probability conditioned on measuring a coherent input. Define

$$
D_E=\tfrac12\|\rho_E^+-\rho_E^-\|_1.
$$

Here $\rho_E^\pm$ are the reduced output states on E from the two signs. This is the most generous exterior distinction. An inherited receiver may access less. We obtain

$$
D_E\le
\begin{cases}
2\sqrt{q(1-q)} & 0\le q\le 1/2,\\
1 & 1/2\le q\le 1 .
\end{cases}
$$

If each term in VA and VB can change the owner set of **at most one** of the two leaves, the sharper bound is $D_E\le q$. All bounds are attainable inside the 25 original dimensions by row- and branch-equivariant unitaries fixing every terminal chart. The one-leaf restriction is on the two tested input columns.

**Proof.** Decompose VA and VB into vectors $a_z,b_z$ on E indexed by final leaf assignment z. The cross operator after eliminating the leaves is $\sum_z|a_z\rangle\langle b_z|$. The triangle inequality gives $D_E\le\sum_z\|a_z\|\|b_z\|$. Group the assignments into the original A assignment and its complement. Write α for the A-input weight outside its own assignment and β for the B-input weight inside the A assignment. Cauchy–Schwarz first within the groups and then across them gives

$$
D_E\le\sqrt{(1-\alpha)\beta}+\sqrt{\alpha(1-\beta)}
\le 2\sqrt{e(1-e)},\qquad e=(\alpha+\beta)/2\le q.
$$

Use monotonicity up to one half and the general bound one above it. Under the one-leaf restriction neither original assignment can be reached from the other. The shared assignments require a change on both inputs. Their overlap sum is bounded by the geometric mean of the two change weights, hence by their average q.

**Sharpness.** Write $w_A,w_B$ for the equal normalized one-withdrawal vectors from A,B. Define $W_\pm=(w_A\pm w_B)/\sqrt2$. Let $T_+$ be the normalized sum of the two charts with both leaves together and all parent memberships present. Let $H_-$ be the normalized signed sum of the four charts reached by one withdrawal from those together charts, with coefficients +1/2, −1/2, −1/2, +1/2 for the identity, branch swap, row swap, and both applied to any one such chart. A different representative can change the overall sign.

The six directions $R_\pm,W_\pm,T_+,H_-$ are orthonormal with their indicated parities under both swaps. All lie outside the four terminal charts. $R_\pm,T_+$ have four parent incidences and two legal withdrawals, while $W_\pm,H_-$ have three parent incidences and one legal withdrawal. The parent count is intrinsic to E. The move count agrees on these states. No participant is selected.

- For the one-leaf case rotate $R_+$ toward $T_+$ and $R_-$ toward $H_-$ with squared sine q. The contrast of the four-parent event is q.
- Up to q = 1/2 send $R_+$ to $aR_++bW_+$ and $R_-$ to $bR_-+aW_-$ with $a\ge b\ge0$ and $a^2+b^2=1$. Then $q=(1-2ab)/2$ and the parent-count contrast is $a^2-b^2=2\sqrt{q(1-q)}$.
- From q = 1/2 to 1, map $R_+$ to $cR_++sT_+$ and $R_-$ to $cW_-+sH_-$ with $c^2+s^2=1$. Then $q=(1+s^2)/2$ and the parent-count contrast is one.

These are algebraic orthogonal maps on symmetry-matched planes, extended by identity on unused directions. They are existence controls, not prescribed dynamics in the necessity proof. They use nonterminal states and are compatible with the [fixed-terminal saturation check](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759822205). For a countercontrol, exchanging A and B and fixing all other charts has q = 1 and zero exterior contrast. Even maximal reassignment does not force sensitivity.

## 5. When a change forces exterior contrast

A sharper statement holds on the chart alone. Each output term from A or B may change at most one leaf’s set of holders, and V must respect branch exchange. Let $q_{\mathrm{pair}}$ be the average weight from A and B that places both leaves exclusively with the same holder. Then

$$
D_E=q_{\mathrm{pair}}.
$$

In particular, **if both leaves stay singly held then $D_E=q$ for every such V**. The equalities include the possibility of zero. No mixing angle, final readout or repeated operation has been chosen. They concern the two specific exchange signs and this allocation of carrier and exterior.

**Proof.** The two starting assignments differ at both leaves. Under the one-change condition a final assignment reachable from both must take one leaf from each starting assignment. The only two possibilities put both leaves with holder one or both with holder two. A duplicated leaf would differ from both starting singletons at that coordinate, leaving a second change necessary for one input.

For every other assignment, only one of VA, VB has a component. Restricting to E removes that assignment's sign sensitivity. In each common assignment the leaf pattern itself is fixed by branch exchange. Thus the E component of the output from $R_+$ is even under branch exchange on the parent memberships. The E component from $R_-$ is odd. These are orthogonal subspaces for both assignments together. Their positive contributions therefore have disjoint support. The trace distance of the two reduced states is half the sum of those contributions' traces. This equals $q_{\mathrm{pair}}$ by adding the squared norms of the sum and difference vectors. No cancellation is possible between the two exterior parities.

**The distinction need not show up in a classical chart.** At full transfer replace $T_+$ in the one-leaf construction by the equal positive sum of the same four basis charts used to build $H_-$, normalized with coefficient 1/2. The plus and minus alternatives now have identical probabilities for every chart. The full parent states still have orthogonal exchange parities. Both alternatives have just one available withdrawal on each chart. The exterior carries the distinction entirely in coherence. This does not show that an inherited physical process can read that coherence.

**Why exclusive ownership matters.** At unit change weight one may instead duplicate a leaf without moving the other. For A take the normalized sum of the two charts obtained by adding the missing occurrence of one leaf. Use the row-exchanged version for B. These sets of assignments are disjoint and have no exterior contrast. Rotating the resulting even and odd modes toward $T_+$ and $H_-$ respectively allows every $q_{\mathrm{pair}}$ from zero to one at the same total q = 1. This uses original chart dimensions and supplied transformations.

| Controls at q = 1 | Full exterior contrast | Four-parent event contrast |
|---|---:|---:|
| Transfer with different parent counts | 1 | 1 |
| Transfer with different exterior parity only | 1 | 0 |
| Duplication only | 0 | 0 |
| Exchanging both leaf owners at once, outside the one-change assumption | 0 | 0 |

The equality shows exactly what is conditional. A symmetric single-leaf transfer must put a distinction elsewhere in this model. Existence of the record does not require any such transfer.

## 6. Interpretation and reproduction

The original rule has q = 0. In this model a response of the rest of the system to the sign requires overlapping output assignments with surviving coherence. Transferring a whole bit requires q at least one half, or one with the one-leaf restriction. These are bounds for this encoded distinction, not universal rates. They constrain what a candidate mechanism would have to do. No nonzero q, physical implementation, selected outcome, source preparation or activation follows from distinguishability.

Run `python3 -B check.py` with Python 3.10+ and SymPy (tested with 1.14.0). The [check](check.py) uses the previous stock-blob verifier and [saved output](results.txt). It verifies all 25 charts and 40 edges, the two-copy descendant sets, the active and blind controls, and 33 exact full-matrix bound examples plus 33 additional one-leaf controls. The latter check the common assignments, cancellation outside them and orthogonality of the exterior contributions, as well as symmetry and terminal fixation. The continuous bounds are analytic. Parent `ca6e3cc064c3b71d2a58c030e6521c3011d5aefb`. This is a chart model. No P1 receiver or physical law has been identified.
