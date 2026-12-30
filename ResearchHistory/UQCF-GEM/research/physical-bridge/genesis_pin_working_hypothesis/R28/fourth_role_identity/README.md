# Must the fourth role be the same in every context?

F16/Q02-R28-FOURTH-ROLE-IDENTITY · AI research · 30 December 2026 UTC

**No for this example.** The four triangular descriptions of [working §5.10.14.42](https://github.com/proteinfoldingengine/WetLabEngine/blob/834dc7b9bb5a0ea2d5cd2b744808e819b34e735b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5101442-which-three-edges-expose-the-conflict) can coexist on one unchanged quantum state. They require at least six assignments of operators to named roles. Six suffice. If any three roles have the same operators wherever they appear, the fourth has three distinct versions. Even the rays that describe those three versions in either block are separated by a positive, exact distance. No role is inherently singled out.

## Data and scope

Use the full-support two-block example in [#763](https://github.com/proteinfoldingengine/WetLabEngine/pull/763) and [#764](https://github.com/proteinfoldingengine/WetLabEngine/pull/764). A role is a label 0,1,2 or 3. A face F_k contains the three roles other than k. On a face write V_i = A_i ⊕ B_i with unitary 2 × 2 blocks. The pair ij specifies entry magnitudes in X = A_j A_i† and Y = B_j B_i† and the complex ratio Y/X entry by entry. These data are unchanged by a common block-diagonal right unitary on a face and by a diagonal left phase D_i ⊕ D_i at each of its roles. We allow the existing freedoms on each face. Additional moments between different faces are unspecified.

Both complete labeled Bloch Gram matrices G,H of §5.10.14.41 are retained as the templates for lifts. Each face must realize its three prescribed pair classes, hence its Gram restrictions. Its lift can be extended to the omitted label in the corresponding template. That unused label does not count as an occurrence. Requiring the omitted label of one such extension to be an actual operator from another face is a stronger premise. We test this explicitly below.

The normalized frame U(z) has rows (1,z), (−conj(z),1) divided by √(1+|z|²). Use z = (0,1+i,1−i,2i) in the first block and w = (0,2,−1+i,1+i) in the second. For edges 01,02,03,12,13,23 use the phase triples (t,u,v) = (1,1,1), (1,1−i,1), (1,1,1), (3−4i,2+i,13−9i), (1,1−i,1−i), (3+4i,13−9i,2+i). The target phase in row r, column s is the phase of t conj(v)^r u^s.

Each block's orientation bit denotes whether its frames are conjugated. This exhausts the possibilities up to common right frames and row phases. Indeed the Bloch vectors of first rows with the fixed Gram are related by an orthogonal transformation. A proper rotation is a qubit unitary on rays. Conjugation supplies the other orientation. The remaining row is the orthogonal complement, up to phase. With that choice fixed the residual row potentials obey phase(R X / Y)[r,s] = f_j(r) conj(f_i(s)), where R is the target ratio. Propagate these equations or merge their connected components. The unique orientations in order F₀,F₁,F₂,F₃ are 00,10,11,01. None works on all four faces. [seed.py](seed.py) checks the four possibilities on each of the 64 edge subsets.

## A. Exactly six assignments suffice

Count distinct pairs (role label, operator) among the twelve appearances. This count does not measure physical copies. Four assignments would give the excluded common table. Five would split only one label into two versions. Two of its three faces would have to use the same version. Together those faces cover all three incident edges, and the opposite face supplies the remaining edges. That again gives a common table.

**How to align a pair.** Suppose two faces overlap on i,j. For the first block their two overlap matrices have the same entry magnitudes. For a dense 2 × 2 unitary the cross ratio of diagonal to off-diagonal products is the negative real number −|X₀₀|²/|X₀₁|². Thus the entrywise quotient between the faces has unit moduli and cross ratio one. It factors into row and column phases, so D_j X D_i† matches the reference. The same phases match Y since the supplied Y/X agrees. Let V′ denote the rephased face. Right multiply the entire new face by V′_i† V_i of the shared role, where V_i is the reference operator. This aligns both i and j exactly and leaves the new face's pair classes unchanged. Along a tree of faces one can repeat the construction.

Choose any reference face and attach the other three along its three edges. This shares the reference roles in all their appearances. The fourth role must have three different operators by the lower bound. The assignment counts are 1,1,1,3. A path also works. For example align ABC to ABD on AB, attach ACD to ABC on AC, and BCD to ABD on BD. This shares A and B throughout and gives counts 1,1,2,2. A further merger would contradict the lower bound.

**Exhaustion.** Give the three appearances of each role a partition coded in increasing omitted-label order as 000,001,010,011 or 012. For each of the 625 patterns enumerate a choice of one class per role. If some choice has every pair co-occurring in at least one face, that choice would give the forbidden full table. At costs four, five and six the pattern counts are 1,12,58 and this test rejects 1,12,42. The 16 survivors at cost six map bijectively to the four stars and twelve paths on the four **faces**, joining faces if they share both common operators. [verify.py](verify.py) compares exact key sets and constructs every survivor, checking all actual equality patterns. This is a different graph from the spanning trees of role constraints in §5.10.14.42. No classification at larger costs is asserted.

## B. The fourth role is forced to differ once the other three are shared

Let d be the role omitted by the reference face F_d. For k ≠ d let F_k contain d and the two shared anchors i,j. Consider one block with template Gram K and native unit Bloch vectors u₀,…,u₃. Fix coordinates using F_d. All eight three-vector Gram determinants in the two templates are strictly positive. In particular each pair of anchors is independent.

Compare the orientation bit of F_k to that of F_d in this block. An orthogonal map fixing u_i and u_j pointwise is either the identity or the reflection through their span. The relative determinant, given by the two orientation bits, decides which. Thus the vector v_k representing d on F_k is u_d if the bits agree. Otherwise, writing A for the two columns u_i,u_j,

    v_k = 2 A (Aᵀ A)⁻¹ Aᵀ u_d − u_d.

This holds for **every** completion with the stated three identities. The orientation test uses the ordered template labels. A change of common frame, including an overall reflection of coordinates, cannot change these distances. The row phases also cancel in the first-row projectors. In fact, once the two block rays are fixed, a fourth operator with those rays is fixed up to the allowed paired left phase. In each block the orthogonal second row is fixed up to phase. The dense ratio to a fixed anchor forces both blocks' diagonal phase changes to agree.

In each block, one occurrence uses u_d and two are reflections. No plane contains u_d, and the two reflecting planes are distinct. The reflected vectors cannot agree because their nonzero displacements from u_d lie along distinct normal lines. Thus even one block distinguishes all three occurrences. Equivalently the missing inner product against the omitted anchor k changes precisely when the orientation bit changes. The three relative bit pairs are 01,10,11 in some order. **Four of six** omitted-anchor inner products disagree with the templates. Those extra products are diagnostic comparisons in the aligned description. They are not supplied joint data. Insisting they all match would make this identification inconsistent.

**Exact size.** Write P_k for the rank-one projector onto the conjugate of the first row of the fourth operator in the block on F_k. With trace distance D(P,Q) = ‖P−Q‖₁/2, the traceless difference has opposite eigenvalues. Hence

    D(P_k,P_l)² = Tr((P_k−P_l)²)/2 = |v_k−v_l|²/4.

All 4 choices of d, 2 blocks and 3 pairs give the following exact range, with both endpoints attained:

    8/25 ≤ D² ≤ 8/9.

For d = 3 the pair F₀,F₂ gives 8/25 in both blocks. In particular the sharp lower bound on D is 2√2/5. The [full table](REPLAY.txt) is computed from explicit aligned operators and independently from rational Gram coordinates. These are distances between representing rays, not changes in the global density. The bound is conditional on three shared roles. In the path patterns there is no such triple.

## What remains stationary?

All the constructed operators are fixed on the same four-dimensional carrier, and all commute with ρ = diag(3/8,3/8,1/8,1/8). The density is identical as a matrix. Each operator is unitary, so conjugation, if considered, has an inverse on every matrix by associativity. The entire list and all its chosen mixed moments can remain fixed without any application of a map. Identity and silent sector phases alone are background controls and do not solve the prohibited common table.

There is no demand here for a clock, interaction, receiver, physical transformation or separate physical instances. The four individual face descriptions use the original data. Keeping the same operator for all four roles everywhere is impossible in the model, and relaxing that demand permits an unchanged description. Neither result establishes a physical event. The fixed templates, block model, pair conventions and use of context labels remain supplied. No literature priority, adoption or numbered closure is claimed.

**Next test.** If three identities are fixed, which existing comparisons can distinguish the three forced versions of the fourth without importing an omitted cross-context product or selecting a preferred reference face? A completion matching all pair classes with a smaller count, or a gauge giving coincident fourth rays under the shared triple, would falsify the corresponding conclusion.

[Scope](SCOPE.md) · [Controls and reproduction](CONTROLS.md) · [Original check](seed.py) · [Combined check](verify.py) · [Output](REPLAY.txt)
