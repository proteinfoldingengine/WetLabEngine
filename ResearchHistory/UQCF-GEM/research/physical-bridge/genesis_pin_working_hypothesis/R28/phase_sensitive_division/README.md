# Same pairwise distances, different existence of a complementary division
F16/Q02-R28-PHASE-DIVISION · 24 December 2026 · provisional follow-up to #586, not a substitute for its pending independent supplement.

## Scope and result

Within finite complex Hilbert-space quantum mechanics, the **same** complete unordered transition-probability table and the same minimum convex-hull purity do not determine whether there exists a nontrivial exhaustive two-factor division invariant as an unordered pair under all unitary symmetries of the original rays. This is a matched analytic counterexample on occupied dimension four. We do not choose a physical partition, transformation, receiver, event, accessibility, measurement or clock. We supply the candidate class and the covariance criterion (as in frozen [#586 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c3e747c7b99edfdb3caaaa2e8a1b56486fb81d0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_division/PROOF.md)). The negative member is that packet's five-ray example; we reprove its obstruction here. The positive member is new in this test. The result does not imply that full phase data always suffice for a unique division or that no other criterion exists.

A candidate pair is two mutually commuting unital full matrix subalgebras of End(H), each of matrix size at least two, mutual commutants, generating End(H). In dimension four this is a pair of two M2 factors. Matrix units give equivalent coordinates H=C² tensor C². An unordered invariant pair need not have separately fixed labeled sides.

## Matched two families

Write e0,e1,e2,e3 for an orthonormal basis, omega=(-1+i sqrt(3))/2. Family N comprises

    (e0+omega^j e1)/sqrt(2), j=0,1,2;
    (e0+e2)/sqrt(2), (e0+e3)/sqrt(2).

All rays span dimension four; all ten squared overlap magnitudes equal 1/4.

For family P, use coordinates t=|00>, s=|11>, z_j=(omega^j |01>+omega^(-j) |10>)/sqrt(2). Set eta=(-3+4i)/5 (modulus one). The five rays are

    x_j=sqrt(2/3) t+sqrt(1/3) z_j, j=0,1,2;
    y=sqrt(3/8) t+sqrt(5/8) s,
    y'=sqrt(3/8) t+sqrt(5/8) eta s.

The z_j have pair inner product -1/2 and sum zero. x_j span t and the two-dimensional z-plane; adding y gives full dimension four. Each x distinct pair has inner product 1/2; each x with y or y' has inner product 1/2. The y,y' inner product is 3/8+(5/8)eta=i/2. Norms are one. Hence both families have precisely the same full probability table; no missing label, dimension, marginal, receiver, or arbitrary truncation is used.

For either family M=(sum P_i)/5 minimizes Tr M² over their convex hull. For any weights w_i summing to 1, Tr (sum w_i P_i)^2=1/4+(3/4)sum w_i², minimized at equal weights with p=2/5. As the probabilities agree, the entire weight-dependent purity function agrees, not merely its minimum. The two families are not projectively unitary equivalent: the first three of N are dependent; every first-three x in P is independent, and all three-ray triples of P have strictly positive principal determinant (real positive triple product gives 1/2, purely imaginary triple product gives 1/4, using det G3=1−3/4+2Re product). N possesses a zero determinant triple.

## N: no invariant pair

U=diag(1,omega,1,1) cycles the first three rays, fixes the other two, and has eigenvalue multiplicities 3+1. Its order modulo phase is three. If a complete unordered two-factor pair were invariant under U, its induced permutation could not exchange two factors (the permutation order divides three). Thus U preserves each. Every automorphism of M2 is inner: after removing a first-side unitary implementing the automorphism, the remaining unitary commutes with that algebra and belongs to the second factor. Consequently U must be a product of two 2x2 unitaries in those coordinates. U³ scalar implies each local cube scalar. Up to phase, local eigenvalue ratios are omega^a, omega^b with a,b in {0,1,2}. Product exponents are 0,a,b,a+b modulo 3. Both a,b zero give scalar; exactly one nonzero gives multiplicities 2+2; both nonzero give three distinct eigenvalues. No 3+1. This contradicts U's spectrum in every choice of coordinates. There is no invariant division by this criterion.

## P: an invariant pair, but not uniquely

Let G be the full complex Gram matrix, after arbitrary individual ray phase choices. The oriented triangle products G_ij G_jk G_ki and edge magnitudes are invariant under rephasing. For P the only nonreal triangle products are the triangles containing the special pair y,y', with oriented value i/8 or -i/8; all others have value 1/8. Any projective permutation preserving the full complex relations must preserve the family of three nonreal triples, whose common unordered edge is {y,y'}. It must fix that edge pointwise: reversing the edge reverses the oriented triangle sign with ANY x. Hence every projective symmetry acts only by permuting x_0,x_1,x_2. Conversely every such permutation preserves G exactly, so is induced by a unitary since the vectors span. Since every edge overlap is nonzero, any two projective unitaries inducing the same permutation differ only by global scalar (a fixing unitary has equal eigenphases on nonorthogonal eigenvectors). Thus the full projective group consists of six permutations, no hidden phases or symmetries.

R=diag(1,omega) tensor diag(1,omega²) fixes t,s and cycles z_j; actual qubit swap S fixes t,s and reflects z_j to z_-j. These realize the full six-element group. R is product-local, S exchanges factors, so the displayed unordered exhaustive pair is preserved by every symmetry. This is an existence witness, not an input partition for the criterion.

Moreover D=diag(i,1,1,1) commutes with both generators. Conjugating both factors by D yields another invariant pair for the same ray set. The first-factor raising matrix unit |0><1| tensor I is mapped to a matrix with distinct coefficients i and 1 on its two second-coordinate transitions. It belongs to neither original factor. Thus the two unordered pairs differ; a continuously variable phase in place of i yields nonuniqueness. We establish existence against N's obstruction, not unique identification in P. Requiring each factor to be fixed separately rather than allowing exchange would be a different test; no conclusion under that stronger requirement is asserted.

## What the magnitudes omit

For both families all 120 permutations preserve the probability table. For P precisely six preserve the full triangle invariants; swapping y and y' passes magnitude-only checks but reverses the i/8 triangle. So pairwise probabilities, rank, number of rays and even the entire mixture purity function cannot decide covariance-compatible existence. The complex relational phases matter. The two matched families differ in further information: if a_i=Tr(P_i M), v_i=Tr(P_i M²)−a_i² and V=(sum v_i)/5, then the exact values in N are v=(1/50,1/50,1/50,9/200,9/200), V=3/100, while P has v=(1/20,1/20,1/20,3/100,3/100), V=21/500. Every v is positive; neither is a scalar-center or zero-incompatibility escape. We are NOT matching the full spectrum of M, third moments or all Gram triangle products.

The analytic proof spans all candidate pairs for N via the spectral constraint and all ray symmetries for P via triple-product signs. The finite exact [verification](verify.py), [recorded result](REPLAY.txt) and [prospective check contract with known analytic predictions](TEST_PLAN.md) establish the stated identities with no random sample or large numerical campaign. The same configurations can stay stationary; global information remains exactly represented with no operation specified. No physical selection, measurement, native interaction or time follows. The state-derived term is a necessity for reconstructing the stipulated mathematical candidate criterion from the relational data, not an assertion that complex phases cause a physical split.

Classification: exact conditional mathematical counterexample; author replay only, independent review pending. Strongest falsifier: exhibit a compatible pair for N or a full ray symmetry of P not generated projectively by R and S; or find an error in the shared probability/purity calculation. Next: test whether a strictly smaller phase-invariant supplement (e.g. a subset of oriented triangles) can decide existence/uniqueness within these families, without supplying an outcome or subsystem.
