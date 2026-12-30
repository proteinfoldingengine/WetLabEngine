# Both quiet relationships together require three reverse conditional alternatives

**F16/Q02-R28-REVERSE-CONDITIONAL-DISTINCTION — 21 December 2026.** Exact conditional finite-QM theorem; working R28 only. [Exact-check scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/6471e8bb9bb5ab5ea13cfff518e2c0c7ffd895a0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/REVERSE_CONDITIONAL_DISTINCTION_SCOPE.md) discloses analytic steps known before execution. [Ref226](https://github.com/proteinfoldingengine/WetLabEngine/blob/7e30a1429d0b4e0e043b543068b5455da666acb1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/LOCAL_SILENCE_COOPERATION.md), [ref228](https://github.com/proteinfoldingengine/WetLabEngine/blob/cc380165261ff2031412fad4d9bd45d82fe06982/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/MINIMAL_CONDITIONAL_DISTINCTION.md), [ref228 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7927346390).

## Precise question and classification

Keep exactly the same supplied five-leg isometry W from the previous carrier-conditioned theorem, C=3, E=5, orthonormal logical z,x,u. It preserves all global inner products, not local accessibility. Reverse the conditional mathematical class to F=Σ_j A_j⊗B_j, where B_j≥0 and Σ_j B_j=I_E is an arbitrary finite record POVM and 0≤A_j≤I_C are arbitrary complementary carrier effects. No physical implementation, fixed basis, coarse flag, additional copy, extra coupling, ordering or scheduler is inferred. Require W†FW=U=[u], a supplied target on all three logical dimensions. Result: exactly **three** nonzero record alternatives are necessary and sufficient. In contrast to the carrier-conditioned obstruction, neither of the two reverse quiet cross relationships alone entails three. Their simultaneous compatibility is decisive.

## 1. Explicit cross operators and arbitrary complex support lemma

With the carrier-by-record coefficients (f0,…,f4 orthonormal, common real expression of this W),

    Z = z f0^T
    X = (z (f1−f3)^T + x (f1+f4)^T)/2
    Y = (z (f2−f3)^T + x (f2−f4)^T + u (f2+2f4)^T)/3.

These follow from the original five product legs of P0=I−[z], P1=I−[z+x], P2=I−[z+x+u], not a new instrument. Let a=f1−f3, b=f1+f4, c=f2−f3, d=f2−f4. On the record space,

    N = 6 Tr_C(|Wx><Wu|) = a c† + b d†
    L = 3 Tr_C(|Wz><Wu|) = f0 c†.

These are cross operators, not effects or density matrices. They are written using *physical partial trace*, so their transformation by a complex record unitary is conjugation. Unlike ref228's carrier cross, L does not vanish.

If the full target is attained, each positive summand gives zero response on each quiet vector, and each complementary positive summand (I−A_j)⊗B_j gives zero response on u. Expand B_j in its positive eigenbasis; every conditional carrier vector obtained by contracting a record support ket must lie in ker(A_j) for z,x and in the unit-eigenvalue space of A_j for u. These spaces are orthogonal irrespective of whether the B_j are projective, overlap, or are complex. Equivalently, for P_j=supp(B_j), P_j N P_j=P_j L P_j=0. Conversely if those compressed cross operators vanish, the carrier ranges from the quiet record slices are perpendicular to all active carrier slices, so choose A_j as projection on the active range. Then F gives 0 on z,x, 1 on u. Positivity of F and I−F gives the exact logical effect U, including off-diagonal entries. This establishes necessity and sufficiency for every fixed POVM of this class.

## 2. The joint obstruction to two alternatives

Suppose B,I−B work. Set P=supp(B), Q=I−P≤supp(I−B); the two diagonal compressions of N *and* L vanish for P,Q. They are each purely off-diagonal. The Hermitian unitary J=P−Q consequently satisfies JNJ=−N and JLJ=−L, hence J commutes with N†N. From rank-one L=f0c†, PLP=0 means P f0 or P c is zero, and QLQ=0 does the same for Q. Neither f0 nor c is zero; therefore f0 and c lie in opposite J eigenspaces. In particular J c=s c for s=±1.

Here N†N c=5c+4d (the Gram matrices of a,b and c,d are both [[2,1],[1,2]]). Commutation now gives Jd=s d. Thus V=span(c,d) is entirely in the s-eigenspace, and because N maps V onto U_r=span(a,b) (both pairs independent and their Gram matrices invertible), JNJ=−N puts U_r entirely in the opposite eigenspace. Distinct eigenspaces of Hermitian J are orthogonal, but a†c=1. Contradiction. A single alternative would force N=L=0, also impossible. This is not a basis search; it excludes arbitrary complex positive binary POVMs even in an extension by unused record directions.

## 3. Exact attainable three and premise removal

Define a Hermitian unitary J0 by f0↦f0, f1↦f1, f2↦−f2, f3↦−f4, f4↦−f3. Then J0a=b, J0b=a, J0c=−d, J0d=−c, giving J0 N J0=−N. Separating f0 from J0's + space gives three mutually orthogonal projectors

    P0=[f0], P+=[f1]+[f3−f4], P−=[f2]+[f3+f4].

For nonzero ket v, [v]=vv†/||v||². Their compressions of N vanish by the anticommutation and of L by the f0 separation. The conditional carrier effects

    A0=0, A+=[−z+x−2u], A−=[z+x]+[u]

give exactly U. To see the active slices explicitly, on P+ the Y range is span(−z+x−2u), while X has carrier span(z+x), and Z is zero. On P− the Y range is span(z+x,u) and X has carrier span(−z+x), with Z zero. On P0 only Z is present. All logical matrix elements are verified separately.

Removing just the exact z-quiet requirement, without modifying W or its dimensions, permits the binary P0+P+, P− with A+, A−. It yields diag(1/6,0,1) in (z,x,u). I.e. u is distinguished perfectly from x, but z has false positive weight 1/6. This exact contrast is contingent on requiring all logical quiet directions, not a general lower bound on approximate errors. L alone admits binary projectors P0,I−P0; N alone admits the binary J0 projectors. Both can separately be off-diagonal while no binary common decomposition exists. No physical priority or necessary order follows. The stationary identity isometry I_C⊗f0 permits one record alternative with local U, so global information preservation and dimension do not alone imply the threshold.

Local complex unitary re-expression (all objects transported together) conjugates the cross operators and preserves the contradiction and construction. No separately assumed physical reference alignment is established. Embedding E into extra empty dimensions preserves the rank-one and cyclic-vector contradiction, and three alternatives still suffice by adding the unused orthogonal subspace to P0. The exact converse/attainment is not a claim about all separable effects, a communication protocol, final binary answer size, the smaller original [u]/3 effect or actual coherent access. The original software receiver does not invoke these conditional effects, and no independently established occurrence requiring them is identified. Native bridge remains NOT_DERIVED.

## 4. Reproducibility and strongest next test

[Author checker](verify_reverse_conditional_distinction.py) reconstructs W from original projector products; verifies cross contractions separately from explicit full ket-bra carrier trace, ranks and cyclic identity, single-cross controls, three-way and relaxed binary constructions on every matrix unit, stationary identity, complex basis covariance and unused-dimensional extension. [Replay](REVERSE_CONDITIONAL_DISTINCTION_REPLAY.json) Python 3.12.16 / SymPy 1.14.0, 175 deterministic exact checks, two byte-identical outputs, SHA256 40add33ec34c895c32ffed0ba8087765683af2ef162e11da53fdc94ca068874e. Author-only check pending independent challenge. Strongest falsifier: binary record-conditioned effects realizing U for the very same W and both quiet inputs, or an error in the support/commutation argument. The strongest subsequent physical test still needs an actual inherited occurrence independently consuming the relevant joint-record relationships without assuming coherent access, selected test, or new coupling. No original campaign, security claim, C3 work, stage closure or scientific adoption.
