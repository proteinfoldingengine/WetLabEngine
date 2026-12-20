# Overlap can eliminate every alternative while preserving the original

F16 / Q02–Q03 · 19 December 2026 Phoenix · Analytical deduction and exact census · Independent review pending

## General answer

Let any admissible quantum configuration supply several overlapping restrictions. Preservation of each restriction must accept that restriction itself. The original configuration witnesses simultaneous feasibility of all of them, even when their operators fail to commute. Forgetting labels or permitting extra correspondences cannot remove this witness. If no overlap correspondence has any meaning, there is no test for whether two local demands concern the same object. Neither case forces a conflict. This extends the identity observation in [PR 417](https://github.com/proteinfoldingengine/WetLabEngine/pull/417).

Two independently supplied local descriptions might fail to possess a global extension even if they agree on their intersection. For example, two Bell-pure marginals AB and BC share a maximally mixed B, yet purity of AB forces factorization across AB and C. They cannot both occur as those marginals of one state. This familiar marginal obstruction rejects a proposed joint description. It cannot force an already-existing joint configuration to leave itself. The example introduces tensor factors for illustration only.

## Concrete boundary test

Take the six normalized columns (1,a,b) with a in {1,i,(3+4i)/5} and b in {+i,−i}, in product order, and their projectors ρᵢ. Compare with arbitrary density matrices σᵢ in the same three-dimensional operator coordinates. For the computational test only, preserving a pair means σᵢ−σⱼ = ρᵢ−ρⱼ. This condition and the shared labels are additional structure. They do not follow from distinctness. No dynamics is assumed.

For a graph of preserved pairs, Δᵢ = σᵢ−ρᵢ must be constant on each connected component by subtraction. Hence alternatives on any component are precisely common traceless Hermitian shifts H satisfying ρᵢ+H ≥ 0 for all vertices there. H=0 is always allowed. If two flexible pair structures share a label, the two sets of allowed shifts must intersect at zero and may intersect only there.

Every pair here is distinct and nonorthogonal. Writing D=ρᵢ−ρⱼ, its positive and negative parts have equal trace d<1. D₊+(1−d)τ and D₋+(1−d)τ have the required difference for every density τ. Thus every pair permits a continuum of alternatives, including ones moving both endpoints.

## Exact triple test

From [PR 415](https://github.com/proteinfoldingengine/WetLabEngine/pull/415), the zero shift is unique exactly when positive matrices Eᵢ sum to I with Eᵢρᵢ=0 on the component. Briefly, such matrices give Σ Tr(Eᵢ(ρᵢ+H))=0. Positivity forces EᵢH=0 individually and then H=0. If there is no certificate, minimizing Σ Tr(Eᵢρᵢ) over positive Eᵢ summing to I gives a strictly positive optimum. The dual maximizes Tr Y with Hermitian Y ≤ ρᵢ. Strict feasibility on both sides gives equality. Then H = (Tr Y)τ−Y is admissible for every density τ and at least one choice is nonzero.

For three unit vectors with squared overlaps x,y,z, use their Gram matrix G and its comparison matrix K with diagonal one and off-diagonals −|Gᵢⱼ|. This uses the standard connection between state exclusion and positive Gram decompositions, see [Johnston, Russo and Sikora](https://indico.global/event/548/contributions/15773/attachments/4874/7569/TC15_talk_Johnston.pdf). The needed cases admit a direct proof.

A certificate decomposes G into positive matrices each supported on at most two labels by sandwiching Eᵢ between the columns and their adjoints. Replacing each off-diagonal entry by its negative magnitude preserves positivity on two labels. Each edge can occur in only one of the three summands, giving K positive semidefinite. Thus det K = 1−x−y−z−2√(xyz) must be nonnegative. For the 14 rejected triples even 1−x−y−z is negative.

For the six accepted triples x,y,z are 1/9,1/9,5/9 in some order. The determinant (6−2√5)/27 is strictly positive. The replay constructs w=K⁻¹1 and verifies its entries are positive. For each pair i,j take the Gram off-diagonal Gᵢⱼ and diagonal entries |Gᵢⱼ|wⱼ/wᵢ + 1/(2wᵢ) and its i,j reverse. The three positive blocks sum to G. In these cases the column matrix V is invertible. Congruence by V⁻¹ gives E via (V⁻¹)† block V⁻¹, with the omitted label assigned to each block. Their sum is I and each annihilates its omitted state.

## Results

Every triple admits three choices of overlapping two-edge paths. They have the same common-shift condition. Of the 60 paths, 18 force only the original triple and 42 permit change. None is inconsistent. The fixed triples are 123, 124, 134, 136, 234 and 245. No privileged pair was chosen to obtain the census.

Four exact differences are necessary and sufficient to fix the entire six-label family with a suitable choice. With fewer than four edges at least one component is a singleton or a flexible pair. With four edges, fixing all six requires two disjoint rigid triples. Only 136 and 245 work together. Each has three spanning paths, giving nine minimum choices and one unordered partition. Labels are for display. The grouping is invariant under a consistent relabeling. This does not select one of the nine paths or prescribe any physical subdivision.

## Scope control

Replacing each ρᵢ by (ρᵢ+I/3)/2 changes all six states. Every signed pair score against every test is halved, so the entire zero/nonzero distinction pattern remains unchanged. This control does not retain the original directional participation patterns. The four-edge rigidity result depends on preserving operator differences exactly. The no-conflict conclusion does not.

Run python overlap_rigidity.py with Python 3 and SymPy and assertions enabled. The adjacent text records exact checks. Run python overlap_plot.py with Matplotlib to reproduce the figure. No physical initiation or literature priority is claimed.
