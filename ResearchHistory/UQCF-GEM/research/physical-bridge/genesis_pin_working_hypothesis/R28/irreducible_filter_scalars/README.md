# Irreducible product-conic feasibility from five scalars and an augmented Gram

F16/Q02-R28-IRREDUCIBLE-CONIC-FIVE-SCALAR · conditional exact reduction · 27 December 2026 UTC. This does not decide feasibility for the specific original W and cubic 194/5; it removes the search over complex ray phases and arbitrary factor dimensions in that branch. It does not reduce all feasibility to five free numbers alone: the common filter half-trace is one auxiliary scalar. See the prospective SCOPE.md; dependencies [354–357] in the exact parent da3ae6efb70cb1aa28b10bfc8e91bc7dc30b25b2.

## Domain and theorem

Given a symmetric 5×5 squared-overlap table W, diagonal one and all off-diagonals strictly between zero and one, and desired equal-weight projector-sum cubic H, ask for a complex-rank-three pure-ray realization by five product rays in some finite bipartite representation, both factors varying, every triple independent. This is feasibility for reduced data, not a common isometry of any particular pre-existing complete Gram. A realization in a hypothetical cut of an occupied input space with the same full Gram then has the usual common isometry. Positive filter below is a *mathematical parameterization*, not a supplied or derived physical operation.

Necessary and sufficient: there exist five positive real numbers s_i and t≥1 such that, for i≠j, h_ij=s_i s_j,

A_ij=(1−h_ij+sqrt((h_ij−1)^2+4 h_ij W_ij))/2,
B_ij=1−(1−A_ij)/h_ij.

Set A_ii=B_ii=1, G=2A−11^T, z=s−t1. Require the real symmetric augmented matrix

K = [[G,z],[z^T,t²−1]]

to be PSD and rank at most 3. Define C_ij=(G_ij+z_i(s_j+1)/(t+1))/s_j. The exact additional cubic test is

H = 5+6 sum_{i<j} W_ij + 6 sum_{i<j<k} [ (A_ij+A_jk+A_ki−1)(B_ij+B_jk+B_ki−1)/4 − det(C_{ijk,ijk})/16 ].

All expressions use only the five ray scalars, one common trace scalar, W, and the requested cubic. No orientation, phase, chosen reference ray, actual cut, or actual operation occurs in this feasibility test. Local Bloch rank less than three is included by the rank and PSD condition on K. A reflected solution gives the same scalar test and cubic.

## Necessity

Every triple independent implies any three listed rays span the occupied space. A fourth has all three coefficients nonzero. Let the first and second factor columns for the first three rays have ranks r_A,r_B. The fourth product has coefficient matrix X D Y^T (D invertible diagonal); Sylvester rank gives 1≥r_A+r_B−3. If either rank is one, that factor is constant on the full span, contrary to the domain. Hence both equal two, with both factors' entire occupied local support two-dimensional (not assumed). In their 2×2 matrix space the three-plane is one hyperplane, given by x^T L y=0 on products. If L has rank one its product locus is a union of two two-dimensional slices; five distinct listed rays force at least three in one slice, violating independence. Thus L is invertible and its product locus is the graph y proportional to M x for an invertible complex 2×2 matrix M (solve one linear equation; e.g. use an invertible antisymmetric 2×2 form on L^T x). Polar decomposition removes a common local unitary on y and scalar normalization gives T=M†M positive with det(T)=1. Write T=tI+v·σ, t≥1, |v|²=t²−1. Here t and v are coordinate parameters of a candidate graph; not a Hamiltonian, process or time.

Use unit x_i and Bloch vectors n_i, with s_i=<x_i|T|x_i>=t+v·n_i>0. Normalize y_i=T^{1/2}x_i/sqrt(s_i), after the removable local unitary. The squared wedge identity for normalized qubit rays is |det[x_i,x_j]|²=1−A_ij. Since det(T^{1/2})=1, 1−B_ij=(1−A_ij)/(s_i s_j). W=A B entrywise. The quadratic A²+(h−1)A−hW=0 has one positive and one negative root; the positive root lies strictly between 0 and 1 by evaluation at 0 and 1, and B=W/A is strictly between 0 and 1 by the wedge equation. Therefore A and B are fixed from the s_i. The Bloch dot products are G_ij; the Gram of n_1,…,n_5,v is K, proving PSD/rank.

The normalized y Bloch vector m_j obeys
s_j m_j=n_j+((s_j+1)/(t+1))v.
For instance T^{1/2}=(T+I)/sqrt(2t+2) and expansion using Pauli anticommutators gives the formula, including t=1 where v=0. It follows that C_ij=n_i·m_j. For any three Bloch vectors, their cyclic projector trace is (1+sum pair dots + i det[n_i,n_j,n_k])/4, with consistent orientation. Thus real part is (sum squared ray overlaps−1)/2. The real cyclic trace for the product triple is the product of the two real parts minus the product of the two imaginary parts. The latter is det(N^T M)/16=det C_{ijk,ijk}/16, including rank-deficient triples: no chirality sign choice is needed. Expanding Tr(sum P_i)^3 gives five diagonal terms, six of each two-label overlap, and six real cyclic terms for each distinct triple. This proves the cubic formula. Reflection of n and v reverses both imaginary signs, leaving the cross-determinant invariant; permutations and phase redefinitions leave the result unchanged.

## Sufficiency

Factor real K as a Gram of six vectors in R³, padding with zeros when rank smaller. The first five have unit length and v has norm sqrt(t²−1); their dot products with v are exactly z. Set T=tI+v·σ. Its eigenvalues t±sqrt(t²−1) are strictly positive and multiply to 1, hence s_i are the actual positive expectations. Take pure qubit rays with these n_i and form y_i from the normalized filter above. All squared local overlaps and W follow by the exact wedge identity; C and the cubic follow by the calculation above. The x_i are distinct because A_ij<1; the y_i are distinct because the map is nonsingular. Product rays x_i⊗T^{1/2}x_i are images of x_i⊗x_i under one invertible map on the second factor. All lie in the image of Sym²(C²), dimension three, and every three distinct projective points on the degree-two Veronese conic span it (in a projective chart avoiding all three infinities the 3×3 evaluation matrix is Vandermonde with nonzero determinant). This proves both-factor variation, exact rank three and every triple independent. It constructs a static realization and does not require or select a physical filter.

## Controls and limitations

verify.py checks the analytic formulas on exact rational five-ray families by constructing actual Pauli projectors and multiplying the exact positive square roots, independently of the Bloch scalar cubic formula. It checks distinct ray overlaps, all ten triple ranks, entire product span, every principal minor for PSD, exact cubic and all local overlaps, common reflection, label permutation, rank-two real Gram, identity filter, inconsistent determinant-one normalization, wrong cubic and repeated-local-ray rejection for the invertible graph. These finite examples are not the proof and are not a parameter search. The [356] W-only reducible realization remains valid in its own branch; [357] excludes it only with the original cubic. Constant-factor inclusion is outside this doubly-varying domain and is a stationary identity control. A different projective graph need not preserve the full original complex Gram. To decide the original reduced data, solve or rule out K PSD/rank and the cubic equality jointly for the ten original W. Neither feasibility nor infeasibility is asserted here. No physical initiation, compelled response, actual access, observer, receiver or adoption follows.
