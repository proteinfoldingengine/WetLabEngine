# What the shared direction constrains without activation

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical result and exact controls · Independent review pending

## Every contrast identifies the same orientation

Use the two [Section 4.17 families](../contrast-parts/contrast_parts.md). In their original four-dimensional support let Z=diag(I₂,−I₂). Each input has Tr(Zρᵢ)=0 and commutes with Z. Every function of Z has identical expectation across the family because Z²=I. The original states are unchanged by every unitary exp(iθZ). This is a symmetry statement with no physical process assumed.

Nevertheless every nonzero traceless D in the real state span satisfies

D² − I Tr(D²)/4 = (a²−b²)Z/2,

where a>b>0 are the two block magnitudes computed in Section 4.17. This follows by squaring each Pauli block. Thus a single contrast fixes even the orientation of the common ray by a quadratic expression, independently of the sign of the contrast. Squaring is a calculation in the ambient matrix space. No closure of the original span under products or physical access to squares follows. The same direction appears in both canonical parts, so its direct contribution cancels in their difference.

## Exact constraint without a selected transformation

For any family σᵢ of density matrices with the same contrasts as the original family, σᵢ=ρᵢ+B for a common traceless Hermitian B. Consequently t=Tr(Zσᵢ) is common across i. At exactly this fixed pattern every t from −1/4 through 3/4 is feasible. Zero is interior. The contrast data determine an oriented direction but leave its occupation imbalance undetermined. Changing t does change the full state family, including its weighted center. No preservation of the original spectra is assumed in this comparison.

More generally, compare all embeddings of the contrast pattern at scale λ>0. This is a conditional geometric question. It specifies no physical change. Allow arbitrary common offsets, including coherence between blocks. Write ρᵢ=(I+Xᵢ)/4 with Xᵢ=diag(pσ(uᵢ),−qσ(Tuᵢ)), p=3/4, q=1/4 and σ the Pauli map. The four unit directions and their T images each have weighted mean zero with positive weights (2,3,6,7)/18. Any candidate is (Y+λXᵢ)/4 with a common Hermitian Y of trace four. Its diagonal blocks are (1+t)I₂+σ(h) and (1−t)I₂+σ(k) for some real vectors h,k. Positivity of principal blocks requires

1+t ≥ ‖h+λp uᵢ‖,    1−t ≥ ‖k−λq Tuᵢ‖.

The weighted averages of the squared norms are ‖h‖²+λ²p² and ‖k‖²+λ²q². Thus λp−1 ≤ t ≤ 1−λq. Conversely Y=I+tZ realizes every point of this interval. This proof permits all offsets and only uses the block diagonal representatives to attain the bounds.

The interval closes at λ=2 with t=1/2. At t=0 the ceiling is 4/3. If λ>4/3 and feasible, t is necessarily positive. It is still identical across the inputs and cannot identify a label. No premise demands expansion, and a deterministic channel on the original inputs cannot increase trace distances. The scales are comparisons of configurations.

## Correction to the Section 4.8 evidence note

The original [#421 note](https://github.com/proteinfoldingengine/WetLabEngine/blob/960ecbe1f62ad473d141fb64d083f1d02fc80a71/ResearchHistory/UQCF-GEM/research/physical-bridge/exclusion-scale/exclusion_scale.md) allowed nonuniqueness of the maximizing common lower bound. In finite dimensions that statement was incorrect. The [state exclusion SDP](https://doi.org/10.1103/PhysRevA.89.022336) has strict feasible points H=−I and effects Eᵢ=I/n. Fix any optimal effects summing to identity. Every maximizing H satisfies Σ Tr[(ρᵢ−H)Eᵢ]=0. Each summand is nonnegative and zero trace of a product of positive matrices implies the product vanishes. Hence H=Σ ρᵢEᵢ, independent of any choice of maximizing H. H need not be positive. This establishes uniqueness of the maximal expansion in fixed operator coordinates for every nonconstant finite family. Indeed at λ=1/C an offset B in σᵢ=λρᵢ+B gives H=−B/λ with Tr H=1−C and H≤ρᵢ. Conversely the unique maximizing H gives the endpoint σᵢ=(ρᵢ−H)/C. The earlier interval and contraction results stand.

For these families H=diag((1−p)I₂,(1−q)I₂)/4 and C=1/2. Thus the endpoint is unique even with unrestricted off-diagonal offsets. The result does not select a physical endpoint. A family kept exactly unchanged simultaneously realizes every original distinction and every derived quadratic identity.

Run python shared_direction.py with Python 3 and SymPy, assertions enabled. Compare stdout with shared_direction.txt. The algebra proves the continuum statements. The replay checks the two witnesses, all twelve pairs and representative intervals. No priority claim.
