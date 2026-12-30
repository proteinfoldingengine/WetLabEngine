# F16/Q02-R28-ANCHOR-DIRECTION-RANK
RAOP v1.2 · 23 December 2026 UTC · exact conditional necessary geometry, author replayed; independent review pending; not adopted.

## Result and distinction from prior work

[268] excluded silence using the extra extremal pure-Px calibration; [269] verified that calibration is independent, leaving the witness-free problem open. Without that additional calibration, the existing two faithful prior stock means, global logical Gram and two null signed phase pullbacks already require **rank three of the full common pointer-column span**, and at least rank two for the tag0 span. If the tag0 selected response is silent, its span must be **exactly a plane**, its R0 row pair must have rank one, and at least one of the R3 or R5 row pairs must have a component outside that plane. One of two harmonic-source combinations must itself have rank two with a strictly positive joint determinant bound. These are new necessary restrictions on possible silence, not a proof of positive selected response. They do not derive a receiver or an occurrence.

Dependencies: [268] 842ae66bddf3ef35a3831f484481f92946a51c3b, [269] 35ddf21f071a31d9e44c50be4c280573e0f82b06; reviewed exact versions in #284 comments 7987650104 and 7991054711. Scope 8f30141e002f77aaa1901d8e15a97e9dca9179fb. Retain supplied finite QM, common coefficients M (not assumed invertible), V, six slots xz,xx,xu,uz,ux,uu, three-dimensional pointer factor, positive actual faithful B0,B1, cut, and signed stock and Gram comparisons. No new calibration or physical operation.

## 1. Stock and Gram reduction

As in [268], R_i are the 3×2 transposed logical row pairs of M; tau(M†Eij M)=R_i†R_j. Let a=9/14, b=5/14, D=diag(a,b), eta=1/sqrt(3). The actual B0,B1 span D and Pauli X. The stock mean equalities on D imply weighted squared Frobenius norms ||R1 sqrt(D)||²=a, ||R5 sqrt(D)||²=b, ||R0 sqrt(D)||²=a, ||R3 sqrt(D)||²=b, and Re Tr(D R1†R5)=0. These follow from existing P0,P1,P3,P5 and E15+E51; no pure logical probe is needed. In particular R0,R3 nonzero.

Define weighted harmonic-source combinations A=(3R1/2+eta R5)sqrt(D), B=(3R5/2+eta R1)sqrt(D), and positive 2×2 matrices X=A†A, Y=B†B (X here is a Gram matrix, not the Pauli X in the prior span). Then
- alpha=Tr X=(9/4)a+eta²b; beta=Tr Y=(9/4)b+eta²a.
- alpha+beta=31/12; alpha−beta=23/42.
- Re Tr(A†B)=(3/2)eta(a+b)=sqrt(3)/2.

The actual logical Gram is tau(M†24GM)=24I2, with 24G=diag(1,22,1,1,1,22)+21eta(E15+E51). Put T=[[3/2,eta],[eta,3/2]], H=[[22,21eta],[21eta,22]]. The anchor part is H on the stacked row pairs R1,R5, and the other four row-pair Gram terms are positive. Importantly H−(15/2)T†T=[[21/8,−3eta/2],[−3eta/2,21/8]] is positive definite (both eigenvalues positive). Congruence by the stacked R1 sqrt(D),R5 sqrt(D) gives 24D >= (15/2)(X+Y). Thus F=X+Y has lambda_max(F) <= 24a/(15/2)=72/35, and, given Tr F=31/12, its eigenvalue gap Delta <=643/420.

## 2. Quantitative obstruction to two rank-one harmonic sources

For any 3×2 complex A,B, |Tr(A†B)| is at most the trace norm of B A† (absolute trace bounded by sum of singular values). The two possibly nonzero singular values of B A† have squared sum Tr(XY) and product sqrt(det X det Y): for full column rank this follows from polar decompositions of A,B into isometries times their positive 2×2 factors, and otherwise the product is zero by rank. Therefore
|Tr(A†B)|² <= Tr(XY)+2 sqrt(det X det Y).
The 2×2 trace identity gives
Delta²=(alpha−beta)² + 4 Tr(XY) − 4(det X+det Y)
>= (23/42)²+3−4(sqrt(det X)+sqrt(det Y))².
Together with the upper gap bound this implies
**(sqrt(det X)+sqrt(det Y))² >= 2677/11200 > 0.**
No rank-one-on-both-source solution satisfies even these anchor means and Gram conditions. At least one source has rank two. This rational lower bound is not asserted sharp. It needs neither null phase equation nor Kxu nor the additional extremal witness. A simultaneous rank-one source candidate (or a violated inequality under these premises) is a direct falsifier.

## 3. Necessary pointer rank and exclusion from a silent plane

The zero Kzx and Kzu matrices are (3/2 R1+eta R5)† R0=0, (3/2 R5+eta R1)† R3=0. D is invertible, so range A is perpendicular to nonzero range R0 and range B to nonzero range R3. If all R_i columns lay in a common pointer space of dimension <=2, each of A,B would have rank <=1, contradicting section 2. The total span is therefore exactly dimension three in the supplied pointer factor.

Let P project onto ran R0. Kzx zero implies P R5=−k P R1 with k=3/(2eta), k²=27/4. Write m=||P R1 sqrt(D)||². Orthogonal projection separates the weighted Frobenius inner product; its real total is zero, so
k m = Re Tr(D R1†(I−P)R5) <= sqrt((a−m)(b−k² m)).
Both factors nonnegative. Squaring and cancelling k²m² gives m<=ab/(b+a k²), equivalently m/a<=20/263. Thus R1 has a strictly nonzero contribution outside ran R0, and rank[R0 R1]>=rank R0+1. Exchanging 1,5 and 0,3 gives the analogous fraction <=4/19 for R5 within ran R3. These bounds only use anchor and R0/R3 stock means, real cross stock zero and respective zero harmonics; Gram is not required for them. They do not presume an orientation, orthogonal source rows, purity, or the [268] witness.

Tag0 contains R0 and R1, so its rank is at least two. In [268]'s faithful-B selected diagnostic, exact silence after some common pointer orientation means tag0 span L=ran[R0 R1 R2] dimension <=2. Hence silence requires exactly dimension two with R0 rank one. If R5 is inside L, A is inside L as well; because R0 nonzero lies in L, A has rank <=1. Section 2 forces B rank two, and (since B then spans L) its null harmonic forces nonzero R3 into the orthogonal line outside L. Consequently any silent solution must put R5 or R3 outside L; the third pointer direction cannot live solely in R4. This is a necessary restriction only. No model satisfying every baseline constraint and silence constructed, no proof of universal tag0 rank three. Full coefficient rank remains separate; no claim that rank three of the pointer span implies M invertible.

## 4. Controls, limitations, reproducibility

Exact verifier reconstructs 15 physical 27D stocks from the inherited Hermitian basis, not the compressed expressions, and verifies extracted mean and signed harmonics and G. Identity, [269]'s exact nonextremal t=1/100 (witness 443/450), and common input-pointer permutation satisfy both faithfulness-calibrated stocks, signed pullbacks, Gram, the determinant inequality and range restrictions. A rank-two total-span rejection retains mean stock, Gram and correct oriented Kxu, but fails both required null harmonic pullbacks. An imaginary common-pointer rank-one-anchor control retains the mean stocks on D and Pauli X, including real cross zero, but violates the anchor Gram bound, failing global logical Gram. Prior M0 is silent for both B, has total rank three and tag0 rank two, retains all 15 actual-prior stocks, logical Gram and both null signed harmonics, and satisfies the range bounds; it fails the oriented signed Kxu. Thus these weaker sufficient rank premises do not by themselves establish positivity, and M0 is not a witness-free baseline counterexample to full positivity. The rows/orthogonality conditions and rank bounds are invariant under common input-pointer unitary and consistent logical-coordinate change including D; the named prior and test matrices are supplied.

Two byte-identical exact author runs of 339 assertions each, Python 3.12.16 / SymPy 1.14.0; command python -B anchor_direction_rank.py. Code SHA256 92b350f14344c4ba4ad06967d3411f5f3f1d8d486c2390c2cb5785fc975b4037; stdout SHA256 a55d219e4169ba447518ff9672e09b68594b7fd0fbc7a82f9453fbef10491891. No stochastic search, fitting, numerical campaign or independent physical evidence. Finite tests illustrate the general proof; author replay is not independent review.

Next decisive test: full signed Kxu within the *exact* silent plane with rank-one R0, R1 having at least 243/263 of its weighted mass outside ran R0, and R5 or R3 extending outside the plane. Seek an exact admissible counterexample or exclusion covering every such arrangement. The result establishes global geometric participation but not local consequential availability or a native trigger, receiving operation, interaction, time, gravity, C3, empirical occurrence or adoption. No concrete new cryptographic implication.
