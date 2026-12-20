# Collective identity and relative trace distances

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical counterexample and exact controls · Independent review pending

## What is being preserved?

Compare lists of density matrices by asking which combinations are positive. Use even the strongest version of this test on their linear spans. For every auxiliary size m and arbitrary Hermitian coefficient matrices Hᵢ of size m, require that Σ Hᵢ ⊗ ρᵢ is positive semidefinite for one list exactly when it is for the other. This is complete order equivalence of the marked spans. In particular, both signs test zero, so all linear dependencies agree. The coefficient trace rule is identical since each state has trace one. The auxiliary matrices are mathematical tests, with no physical auxiliary system assumed. This is one precise reading of collective identity. Full physical reversibility is a different requirement.

## Four states with the same complete order, individual spectra and collective score

Use the four unit directions uᵢ from [#424](../complement-uniqueness/complement_uniqueness.md), namely x,y,z and −(2,3,6)/7. Write σ for the Pauli vector map. Take p=3/4 and q=1/4. Set v=(1,−1,−1)ᵀ and M=(2I−vvᵀ/3)/√3. For T=I or M set

ρᵢ(T) = [(I+pσ(uᵢ)) ⊕ (I−qσ(Tuᵢ))]/4.

These blocks display the matrices for a static comparison. No restriction of access to a factor is imposed. T=I is the earlier family up to reordering the coordinates. Since MᵀM=(4I−vvᵀ)/3 and |vᵀuᵢ|=1, all four transformed vectors have unit length. Every state in either list has eigenvalues 1,3,5,7 divided by 16. Both weighted centers with weights w=(2,3,6,7) divided by 18 are I/4. These weights certify a relationship of the example.

For either T define Φ_T by effects (I±σ(eⱼ))/6 and corresponding output projectors (I∓σ(Teⱼ))/2 for the three coordinate axes eⱼ. Summing the effect scores times these projectors gives Φ_T(I)=I and Φ_T(σ(u))=−σ(Tu)/3. The map is completely positive. At every matrix size each effect gives a positive matrix of scores on positive inputs, tensored with a positive projector. Thus the second block is always a completely positive image of the common first block. Positivity of every matrix combination is decided entirely by that first block. This proves the all-size claim algebraically. The map is a proof certificate within each list, not an asserted implementation between lists.

For the [exclusion score](../exclusion-tree/exclusion_tree.md) a feasible common lower bound is H=[(1−p)I ⊕ (1−q)I]/4. Effects Fᵢ=wᵢ[(I−σ(uᵢ)) ⊕ (I+σ(Tuᵢ))]/18 sum to identity because Σ wᵢuᵢ=0. They annihilate the corresponding ρᵢ−H. Hence C=1−Tr H=1/2 in both lists.

## What changes?

For d=uᵢ−uⱼ, trace distance is (p‖d‖+q‖Td‖)/4 since each Pauli block has eigenvalues of opposite sign and equal magnitude. The first three distances start equal. For pairs 12 and 13 the new to old ratio is (3+√(2/3))/4. For pair 23 it is (3+√(4/3))/4. The first ratio is below one and the other exceeds one. There are four distinct distance values originally and five afterward. Relabeling cannot repair this failure. No common scaling works. The exact replay prints every edge. The same proof works for 0<p<1 with q=p/3.

## A sufficient condition that isolates the gap

For a real Hermitian span S define b_S(D) as the infimum of Tr(P+Q) over D=P−Q with positive P,Q in S. Order and trace on the span determine this number. Always b_S(D) ≥ ‖D‖₁ by the triangle inequality. If D₊ and D₋ belong to S then equality follows by taking them as the decomposition. Conversely the minimum is attained in finite dimension by compactness of a bounded trace sublevel when a decomposition exists. Equality forces P to live on the strictly positive spectral space of D and Q on the strictly negative space by testing against sign(D), so P=D₊ and Q=D₋. The contrasts considered here always have a decomposition.

Thus if both spans contain the positive and negative parts of each pair difference, order and trace already enforce every distance exactly. This condition concerns only existing contrasts and is sufficient rather than required for an accidental match. In the two examples the span consists of blocks A ⊕ Φ_T(A). The two blocks always have equal traces. The positive part of a nonzero pair contrast instead has block traces p‖d‖/4 and q‖Td‖/4, which differ since ‖T‖ ≤ 2/√3 and p=3q. This locates the missing positive directions explicitly.

A channel taking the first list to the second would enlarge distance 23, and a reverse channel would enlarge 12. Neither exists for the stated correspondence. Positive trace-preserving maps on full matrices contract Hermitian trace norm by applying them to the two spectral parts. See [Pérez-García et al.](https://arxiv.org/abs/math-ph/0601063) and [Heinosaari et al.](https://arxiv.org/abs/1205.0641) for related contractivity and map extension problems. The counterexample addresses static identity, with no dynamics, initiation or priority claim.

Run python identity_order.py with Python 3 and SymPy, assertions enabled. Compare stdout with identity_order.txt. The proof covers arbitrary matrix sizes. The replay checks the finite certificates and all six distances.
