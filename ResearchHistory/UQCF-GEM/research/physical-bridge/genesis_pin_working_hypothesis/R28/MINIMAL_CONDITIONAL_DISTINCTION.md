# Three conditional alternatives are necessary for the entire preserved distinction

**F16 / Q02-R28-MINIMAL-CONDITIONAL-DISTINCTION, 21 December 2026.** Exact conditional finite-dimensional quantum mathematics, working R28 only; not adopted science. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/276208e242b85d1c178bf36a0c617e562920a697/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/MINIMAL_CONDITIONAL_DISTINCTION_SCOPE.md), [ref226 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/7e30a1429d0b4e0e043b543068b5455da666acb1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/LOCAL_SILENCE_COOPERATION.md), [independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7925991576). This is a fixed one-use coherent dilation, not the varying-carrier encodings of ref225/227.

## Question and result

Can the whole normalized surviving distinction U=[u], with zero response on S=span(z,x), be exactly realized using at most two carrier-conditioned complementary effects? Supply the original five-leg isometry W on C⊗E, the mathematical availability of both factors, and the restricted class of scalar effects

    F = sum_{j=1}^m A_j ⊗ B_j,   A_j >= 0, sum_j A_j=I_C,   0 <= B_j <= I_E.

The A_j form an arbitrary finite POVM on the original three-dimensional carrier (not required rank-one, orthogonal, or real). No new copies, supplied fine flag or repeated original instrument, no fixed basis, and no required physical timing. The B_j are arbitrary positive record effects. We derive that the minimum number of nonzero carrier alternatives for W†FW=U is exactly **three**. This is not the size of the final binary answer, a lower bound on arbitrary separable effects, or a claim about the reverse conditioned class. A physical realization of even this restricted class would require access/coordination, which the archived source does not derive.

## 1. The carrier support compression criterion

Write the vectors Wz, Wx, Wu as coefficient matrices Z,X,Y in carrier-by-record coordinates (transpose the contracted row to get a record ket). The five legs come from P0=I−[z], P1=I−[z+x], P2=I−[z+x+u]; see ref226 and the original [receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py). The column formulas in ref226 give

    Z = z f0^T,
    X = (z(f1−f3)^T + x(f1+f4)^T)/2,
    Y = (z(f2−f3)^T + x(f2−f4)^T + u(f2+2f4)^T)/3.

The isometry maintains every input inner product, not necessarily accessibility by each factor. Set M=6 Y X†, where the irrelevant scale six produces integer entries. Direct contraction gives

    M = [[1,0,0],[0,−1,0],[0,2,0]],     Y Z†=0.

For any A_j let P_j be its support projection. If W†FW=U, then each positive term makes zero contribution on every quiet input, and each complementary positive term A_j⊗(I−B_j) makes zero contribution on u, because sum of those terms is I−F. Equivalently the record slices of Z and X with coefficient vectors in ran(P_j) belong to ker(B_j), and those of Y belong to the eigenvalue-one space of B_j. This follows by expanding in an orthonormal positive-eigenvalue basis of A_j; all weighted squared norms vanish individually. The two record spaces must be orthogonal. Thus

    P_j M P_j = 0    and    P_j Y Z† P_j = 0.

These are also sufficient branchwise, since one can choose B_j as the orthogonal projector onto the span of the Y slices (or onto the complement of all quiet slices). The expectation of F is then zero on both quiet vectors and one on u; positivity of F and I−F removes every off-diagonal term on the input, giving exact equality of effects. No choice of feature order was assumed in deriving the constraints.

## 2. Why two alternatives are impossible

If there were two, A and I−A, choose P=supp(A), Q=I−P. Then Q≤supp(I−A), so PMP=QMQ=0. In the extreme P=0 or I this would force M=0, impossible. Thus P and Q have ranks one and two in some order. Denote the rank-one block by R, the other by T=I−R.

M must be entirely off-diagonal relative to R⊕T: M=RMT+TMR. Since M has rank two, both summands have rank one. Their ranges lie in orthogonal blocks, so ran(R)⊂ran(M). Applying the same reasoning to M† gives ran(R)⊂ran(M†). This is not a condition on real vectors only. The original M has

    ran(M)=span(z, x−2u),     ran(M†)=span(z,x),
    ran(M) ∩ ran(M†)=span(z).

Therefore R=[z]. But [z] M [z]=[z]≠0. Contradiction. One alternative also fails. This proof excludes *all* binary POVMs, including partially overlapping support and nonprojective effects, by derived support projection rather than a sampled basis search. The obstruction is the simultaneous quiet/nonquiet joint-slice geometry, not fewer available labels, ambient dimensions, or a stipulated particular comparison basis.

## 3. Exact attainment and premise removal

Three alternatives suffice by ref226: choose P_±=[z±x], P_u=[u], whose compressed M blocks vanish, and B_j project onto the corresponding Y slices. This is the same separable perfect effect from ref226, with exactly three carrier alternatives, and no new coupling is inferred.

The fixed named binary projectors and nonprojective examples in the exact verifier are additional diagnostic controls; the theorem is the analytic contradiction, not an inference from their numerical maxima. For each fixed A choose B as complement of the span of the quiet slices. This is the sharp quiet-safe probability for that A, since all such B satisfy 0≤B≤that projector. The output table is not a global approximate optimum over A.

A premise-removal construction changes Y's u row from (f2+2f4)^T/3 to sqrt(5) f2^T/3, keeping Z,X fixed. It keeps unit norm, orthogonality, the original three-dimensional carrier and five-dimensional record spaces, and the diagonal entries of M, but deletes its off-diagonal element: M'=diag(1,−1,0). This is a different isometry, not a second representation of the original fixed unread channel. Now P=[z+x], Q=I−P give PMP=QMQ=0 and a binary conditional realization succeeds. Hence neither global information preservation, carrier dimension, nor the diagonal slice norms alone entail the three-alternative threshold. The stationary identity isometry W_I=I⊗f0 has a local perfect U effect and also permits a binary conditional representation. Neither null model is excluded by finite QM.

Unitary changes of carrier basis conjugate M; changing the environmental basis leaves M unchanged. Range intersection and its nonzero compression are invariant. This statement does not supply alignment or operational access. The archived receiver computes weights and first-hit continuation on the original carrier; the full coherent dilation and these conditional effects are not executed by it. The original smaller positive effect G=U/3 can be realized by a single local record outcome, so three is compulsory only for perfect normalized U under this exact class. No claim of a trigger, physical receiver, realized information flow, native time or entropy cost. No general security implication is claimed.

## Verification and next test

[Exact author verifier](verify_minimal_conditional_distinction.py) rebuilds the five legs, calculates cross operators by coefficient multiplication and separately by explicit partial-trace contraction, checks the two ranges and their intersection, and reproduces every control on the nine matrix units. Named controls include binary soft/full-support effects, the different isometry, stationary identity, and complex carrier/record re-expression. All symbolic, deterministic, no sampling or new original campaign. The theorem is analytic; the verifier is a reproducible author check, not independent review. Strongest falsifier: a valid two-outcome carrier POVM and two record effects yielding exactly U on the same W, or incorrect range intersection/support lemma. Next decisive test: whether the other conditioning orientation has the same threshold, and whether an actual inherited source occurrence independently realizes any of the relevant conditional relational support tests. No C3; no scientific closure or adoption.

[Deterministic replay](MINIMAL_CONDITIONAL_DISTINCTION_REPLAY.json): Python 3.12.16, SymPy 1.14.0, 199 exact checks, twice byte-identical SHA256 cb864cd55371fc4e607f40f5e821ed472409b8e74d2b95ce227209266796a363. Initial unexpanded symbolic checker stopped for runtime inefficiency before any result; replaced symbolic expansion and used a rational complex unitary in the same prospectively specified covariance control. No failed assertion or initial scientific verdict was observed. Named fixed binary maxima: z 2/3, x 8/9, u 23/27, plus 7/9, minus 25/27, soft plus 11/18, both-full 5/9; none is universal binary optimum. Three alternatives, modified-isometry binary, stationary binary, and complex covariance give exactly one.
