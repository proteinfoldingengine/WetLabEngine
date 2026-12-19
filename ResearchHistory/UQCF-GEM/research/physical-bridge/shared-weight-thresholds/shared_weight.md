# Can the possibility of a new dependency require redistribution?

F16 / Q02–Q03 · SHARED-WEIGHT · GPT · 19 December 2026 Phoenix · conditional proof and exact computation · independent review pending

## Answer

No. The original family already satisfies its collective relations and admits staying unchanged. An available alternative with stronger participation requirements does not disqualify it. Even insisting on positive redistribution does not ensure a new dependency. The model does determine sharp conditional limits on what a transfer can do.

Terminology matters. The nine-dimensional common block has identical weight and identical conditional state for every label. It carries no information about which of the six inputs is present. The calculation moves common probability weight. It does not demonstrate a flow of distinguishing information. For general background on degrees of freedom that carry no label information see [Koashi and Imoto](https://arxiv.org/abs/quant-ph/0101144).

## Inputs and assumptions

Replay [PR 399](https://github.com/proteinfoldingengine/WetLabEngine/pull/399) at ce7e8f76759389b8407133359bf8daf4b91d4903. The six normalized unread states have settings (a,b) with a in {1,i,(3+4i)/5} and b in {+i,−i}. Write H for the projector onto their occupied span, P for the part of H where all state differences vanish and B=H−P. The computation obtains ranks 65, 9 and 56 respectively, with ρ_i P=P/405. A pattern lists the states with strictly positive directional weight v†ρ_i v on a common vector. Only the 18 nonempty patterns count. Losing a feasible pattern adds at least one compulsory implication, but their counts need not agree.

Test all channels of this form with 0<ε<1 and any density τ supported in B. Put D=I−P+√(1−ε)P and

    Φ(X) = D X D + ε Tr(PX) τ.
    Φ(ρ_i) = ρ_i − εP/405 + ετ/45.

Complete positivity follows from the two terms and trace preservation from D²=I−εP. All difference matrices remain fixed. Each input moves trace distance ε/45. The output support is the sum of its original support and ran τ. The retained P part stays positive. At ε=0 the same formula gives identity. More generally the displayed outputs are consistent alternative states, without making a claim that this channel occurs.

The inputs determine H,P,B. We chose to study redistribution within B. The rule, positive amount and target are test assumptions. No universal channel law or dimension-selection principle is inferred. A rank r target means the added positive component has r independent directions, not that the ambient system grows by r dimensions. The rank results concern exact zeros at every strictly positive ε below one.

## Sharp limits over all target orientations

| Rank r of added component | Generic patterns remaining | Most patterns remaining |
|---|---:|---:|
| 0 (unchanged) | 18 | 18 |
| 1–2 | 18 | 18 |
| 3–7 | 9 | 18 |
| 8–28 | 7 | 18 |
| 29–53 | 1 | 18 |
| 54 | 1 | 7 |
| 55 | 1 | 2 |
| 56 | 1 | 1 |

Generic means outside an exceptional set of alignments. Both columns are attainable. The table does not claim every intermediate count is attainable. No probability distribution over placements is assumed.

## Generic counts and earliest losses

Let W be the part of B perpendicular to ran τ, of dimension d=56−r. A pattern with any silent state must be witnessed in W after dropping irrelevant components outside H. Every original state is positive on P, and a silent state must now also avoid the added weight. The all-positive pattern is always available on P.

For a nonempty silent set S let a(S) be the rank of the sum of its original states. Its range contains P and has dimension a(S)−9 on B. The pattern is feasible precisely when adding each state outside S strictly raises the rank. This follows because a finite union of proper subspaces cannot cover the silent kernel. After the transfer apply the same test on W to the compressed matrices.

For a generic d-dimensional W the rank of each compressed sum on W is min(d,a(S)−9). Such a W exists simultaneously for all nonempty S because there are finitely many maximal-rank conditions, each open dense by the nonvanishing of a minor. Every feasible partial pattern with a(S)−9≥d is then lost. For the other feasible partial patterns, each outsider still increases the compressed rank. No placement can introduce an originally impossible pattern because any partial witness in W gives the same pattern before transfer.

For every placement, the rank of the silent sum grows by at most r. Adding an outsider gives at least the old enlarged rank. Thus a pattern survives whenever r is smaller than the least original gain from adding one outsider.

| Active count | Original patterns | a(S) | Minimum gain |
|---|---:|---:|---:|
| 4 | 9 | 62 | 3 |
| 3 | 2 | 57 | 8 |
| 5 | 6 | 36 | 21 |

Rank three is the first possible loss. The target proportional to the projector onto the occupied directions missed by the first pair in PR 399 removes nine patterns. At rank 21 the projector onto ker ρ₁ minus the projector onto ker(ρ₁+ρ₃) fills the directions needed for the first support to contain the third. Silence of the first then implies silence of the third. Generic placements retain all six singleton silences through rank 28. Generic counts are therefore distinct from worst-case guarantees.

A destination can also be identified without choosing a participant. The sum of the six states scaled by 87480 has a simple eigenvalue 4536 with eigenline in B. Moving weight there retains all 18 patterns. Selecting this eigenvalue is still a choice.

## Proof of the maximum

The replay constructs a three-dimensional subspace of B realizing all 18 patterns. Write the six states as G M G†/5832 with G=U+aV+bZ from the inherited coefficients. M is a positive moment matrix of full rank. The script solves for a three-row matrix L satisfying

    L [U V Z] = I₃ ⊗ h,   LP = 0,   LK = 0

for a nonzero row h and K=I−H. Thus on the range of L† the directional weights are a common positive factor times |α+βa+γb|² for arbitrary coefficients. The script checks every silent set by the rank test on rows (1,a,b). The resulting patterns exactly match the original family. Taking the target anywhere in the 53-dimensional orthogonal complement within B preserves all witnesses. Three independent witnesses are necessary since the patterns restricted to the first three labels include each singleton. Applying each state's square root to a putative linear relation proves independence.

At rank 54 only a plane remains in W. Each state's kernel there is either the whole plane, one line, or zero. There are at most six exceptional lines and one ordinary pattern. If the ordinary pattern omits any state there are at most five exceptional lines, leaving room for the all-positive pattern from P as well. Seven patterns are attained on the plane of profiles u+v(a+2b) because all six a+2b values differ. At rank 55 one line remains, allowing one partial pattern plus all-positive, attained with profile a−1. At rank 56 only all-positive survives.

## Interpretation and replay

At rank 53 identical transferred mass can leave 18 patterns or just one depending on orientation. Every rank 54 placement eliminates at least 11. These are exact support statements. They provide no lower bound on detectable effects at finite precision and imply no onset, preferred orientation, or physical accessibility. The next test is whether the 53-direction construction can respect every unitary symmetry of the unlabeled family.

Run python shared_weight.py with Python 3 and SymPy, assertions enabled. The adjacent shared_weight.txt records the exact arithmetic checks. The proof above supplies the general bounds.
