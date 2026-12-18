# Exact pairing of dependence weights in the R27 writer

F16 / proposed Q01-R27-PAIR-ALL · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284. Conditional computer-assisted theorem. Author checks only. Independent review pending.

[Predecessor bounds and witnesses](https://github.com/proteinfoldingengine/WetLabEngine/blob/d57a9c5a1e4073bfa8f62f4be9139296576061f2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/PARTICIPATION.md) · [Prior antiunitary sufficient condition and existence witness](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7852505134) · [Unitary exchange test](EXCHANGE_SIGNATURE.md).

## Theorem and scope

Keep the R27 three-sector writer, mixed logical input, all four original token marginals and six overlap magnitudes. The four alternative preparations have scaled vectors q_i=(8,√3 X_i,√5 Y_i), with both phases of unit modulus. In order 01,02,03,12,13,23 the squared scaled overlaps are 3844,4770,3490,3490,4770,3844. The repeated data are supplied. No equality of dependence weights or symmetry of the vectors is assumed. The earlier participation proof gives rank three and a unique dependence Σ c_i q_i=0. Normalize p_i=|c_i|²/Σ|c_j|². Then

    p0=p1, p2=p3, p0+p2=1/2.

This is an exact statement. It includes the fully equal case. The paired edges have the middle overlap magnitude 62/72. The p_i are squared coefficient shares, not measurement probabilities. All relabelings carry the conclusion along with the edge data. No dynamical consequence or universal law is asserted.

## Reduction

Use common coordinate rephasings and individual ray phases so that (X0,Y0)=(1,1). Write P,Q,R for the two angular coordinates of rays 1,2,3, modulo 2π. For a difference of coordinates the squared overlap is

    F(x,y)=4130+384 cos x+640 cos y+30 cos(x−y).

Thus F(P)=F(R−Q)=3844, F(Q)=F(P−R)=4770 and F(R)=F(P−Q)=3490. We prove that every solution satisfies one of the following two tests.

### Case A. Common displacement

Let d=P−Q−R. Then F(Q+d)=F(Q) and F(R+d)=F(R). When the rows of mean gradients along the two segments form a nonsingular matrix, d=0 using the principal displacement. This is checked by interval enclosures described below. With d=0 the antiunitary

    J(v)=diag(1,exp(i P_x),exp(i P_y)) conjugate(v)

exchanges 0 with 1 and 2 with 3. Applying J to the dependence gives the conjugated, permuted coefficient vector. Uniqueness and normalization imply equal magnitudes within each pair. This is the sufficient condition from the earlier thread. An antiunitary is conjugate-linear. Its existence is a static symmetry and does not give a physical unitary gate.

### Case B. Near the reference

The enclosure certifies P=(x,π+y), R−Q=(x',π+y') with each deviation below 0.1 in absolute value, since each relevant cosine exceeds 0.996. Also Q=(α,β) with |sin α|>0.99 and cos β>0.99. The first overlap equation gives

    640(1−cos y)+30(1−cos(x−y))=384(1−cos x).

Hence |y|≤|x| and likewise |y'|≤|x'|. The second overlap compares Q to Q+(x'−x,y'−y) by evenness of F. The third compares Q+(0,π)+(x',y') to Q+(0,π)−(x,y). Along both segments the first coordinate stays within 0.35 of the same signed π/2, and the second within 0.35 of 0 or π. Thus the first partial derivative has constant sign and magnitude ≥384 cos(0.35)−30>320. The second has magnitude ≤640·0.35+30=254. Integrating gives

    320 |x'−x| ≤ 254 |y'−y|,   320 |x'+x| ≤ 254 |y'+y|.

Squaring and adding forces x=x'=y=y'=0. The B-sector sign flip therefore exchanges both pairs. In fact q0−q1=exp(−iβ)(q2−q3), so all four shares equal 1/4. No small-angle approximation is used. The numerical angle bounds follow from cos(0.1)<0.996 and cos(0.15)<0.99.

## Exhaustiveness and second check

The two scripts reuse the [integer chart construction](PARTICIPATION.md). Each ray uses X=±(1+it)/(1−it), −1≤t≤1, with both Y branches from its required overlap with ray 0. For D=64+3X, f=|D|², h=|g0i|²−25−f, they are Y=D(h±i√(100f−h²))/(10f). All 64 initial chart combinations are included. Only interval impossibility of a radicand or a remaining squared overlap discards a box. No balanced or unbalanced phase inputs are fixed. Undecided boxes are subdivided along all three real chart coordinates. A depth-limit hit is a failing run.

[Mean-gradient certificate](pairing.py). Require positive real parts of the two displacement factors so |d_j|≤2|sin d_j|. The sine of each starting coordinate is enlarged by this displacement bound, and the sine of the difference by the sum of the bounds. This encloses each entry of the integrated gradients because sine is 1-Lipschitz. A determinant interval excluding zero proves Case A. The run visited 66,160 boxes through depth 13. Of the closed boxes 1,096 used Case A and 602 Case B. Others were infeasible or subdivided.

[Algebraic certificate](pairing_algebra.py). Replaces the mean-gradient test with a finite-difference identity. Put D=exp(i d_x), E=exp(i d_y) and exclude −1 from both factor enclosures before applying the test. For T=Q,R with factors v,w and g=v conjugate(w), the two entries of a row are

    384 Im[v(D+1)] + 30 Im[g(D+1) conjugate(E)],
    640 Im[w(E+1)] − 30 Im[g conjugate(E+1)].

The row annihilates (tan(d_x/2),tan(d_y/2)) by F(T+d)=F(T), using D−1=i tan(d_x/2)(D+1) and D conjugate(E)−1=(D−1)conjugate(E)+conjugate(E)−1. A determinant interval excluding zero forces d=0. The run visited 50,352 boxes through depth 13, closing 892 by Case A and 602 by Case B. Both implementations gave identical respective counts at 60 and 88 fractional bits. They share charts and the reference proof, so this is cross-checking, not independent review.

## Removing one local state breaks pairing

[Exact countercontrol](pairing_release.py). Keep the first three reference vectors, hence their exact loop t=atan(1/136), and all six original magnitudes. Release only the fourth local marginal. Normalize rays and rephase the first row positive. With r=62/72, a=√4770/72, b=√3490/72 let G be the initial Gram with entries g01=r, g02=a, g12=b exp(it). Set the fourth overlap column to v=(b,a exp(ix),r exp(iy)), x=2 atan(1/2000), y=2 atan(s), −0.008≤s≤−0.0075. The squared norm v†G⁻¹v of the uniquely reconstructed fourth vector crosses 1. The script checks opposite endpoint signs exactly. At a root the four phases are t,x,y,t+y−x. Their magnitudes obey 0<x<t<|t+y−x|<|y|<0.016. Thus the four positive complementary Gram determinants are all distinct, since they have the same constant term and positive cosine coefficient. The shares are these determinants divided by their sum. All four shares differ. A relabeling preserving the six probability data can place the freed marginal at any index.

## Interpretation and replay

This proves that keeping all four marginal constraints matters for exact pairing. The observed equal pairs cannot be attributed to rounding. The constraints do not force equal participation across the two pairs, physical implementation of a swap, a channel or an event. The previous higher-phase examples obey the conjugate-linear condition. At the minimum the distinct unitary exchange is available. A symmetry on the four rays need not be accessible to any receiver.

Run python pairing.py, python pairing_algebra.py, python pairing_release.py and python participation_witness.py without optimization. Python 3.12.16, standard integers for enclosures, SymPy 1.14.0 for the removal certificate, mpmath 1.3.0 and NumPy 2.3.5 for prior witness replay. Next test whether the paired share can vary continuously or belongs to a finite set by isolating roots on the reduced four-angle locus. Independent checks should target chart coverage, the Case B inequalities, and the determinant signs.