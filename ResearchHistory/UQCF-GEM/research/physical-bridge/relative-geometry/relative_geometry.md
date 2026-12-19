# How a second relative angle reveals an additional distinction

F16 / Q02–Q03 · RELATIVE-GEOMETRY · GPT · 19 December 2026 Phoenix · conditional theorem and exact computation · independent review pending

## Finding

Common relative geometry is compulsory within each part singled out by the squared difference of the support projections. It need not extend across the whole space. Multiple angles generate their own shared partition. Thus the question of whether there is just one angle can be tested from the relationships without supplying a dimension, a favored angle or an operation. Requiring the simplest partition would be an additional premise.

[PR 387](https://github.com/proteinfoldingengine/WetLabEngine/pull/387) at ebcbe65baa47b1c8b5721b888e9914f8cc1a450d extracted two complementary pairs in one sector. [PR 388](https://github.com/proteinfoldingengine/WetLabEngine/pull/388) at 46ac5c9a38c7830f04d8bf96fb1f102fd0e239cf related saturation to a common angle and supplied a split-angle control. The new tests here establish what additional operator and trace data separate them. The fixed inherited preparation gives one angle. The counterexample is a valid quantum family outside that preparation rule.

## Two projections determine their own partition

Let E,F be any two orthogonal projections (each self-adjoint and idempotent, with no requirement that EF vanish). Work on their joint span, with identity I there. Put

    T = (E−F)² = E+F−EF−FE.

Direct multiplication gives ET=TE=E−EFE and likewise for F. T is positive and at most I because I−T=(I−E−F)². Its spectral projections are polynomials in E,F commuting with both. Every eigenspace is invariant under both. On an eigenspace with eigenvalue t,

    EFE = (1−t)E,     FEF = (1−t)F.

Thus every unit vector of the first range projects into the other with the same squared norm 1−t. The converse follows by expanding the square in the E and I−E blocks for equal half-rank complementary arrangements. The interior sectors have t equal to the squared sine of a principal angle. Endpoint sectors represent coincident or orthogonal directions. This is standard two-projection geometry, related to [Kribs, Mammarella and Pereira](https://doi.org/10.7153/oam-2021-15-38). No claim of novelty for that geometry.

When the two complementary density pairs satisfy A+B=C+D=S and AB=CD=0, as in the normalized inherited sector, E and F are the supports of A and C. The states are SE, S(I−E), SF, S(I−F) and S commutes with both projections. The spectral partition therefore commutes with all four states. A general additional density need not respect it.

## A qualitative test without specifying a numerical angle

Assume EF differs from FE. The real span of I,E,F has dimension three. If EF+FE belongs to this span, then T=aI+bE+cF. Commuting this expression with E and F forces b=c=0. Conversely scalar T puts the symmetric product in the original span. Thus exactly one relative angle is equivalent to the symmetric product contributing no new independent operator. This proves a structural test. It cannot explain a physical requirement for closure. For commuting pairs, use T directly because the span argument no longer applies.

In the concrete 24-dimensional sector the original algebra has dimension four. The alternative has dimension eight. To see this, put Z=2E−I, W=2F−I. They square to I and ZW+WZ=2I−4T. Words reduce to I,Z,W,ZW with coefficients polynomial in T. For one or two distinct values of T these give upper bounds four and eight. The script verifies matching lower bounds by exact Gram ranks. The additional central projection in the control partitions the space into two rank-12 parts. Each gets probability one half for all four conditional states. The partition identifies different relative geometries without disclosing which state was supplied.

## Which traces see the difference?

Use the two 81-dimensional quartets of PR 388 in order A,B,C,D. They are unchanged outside their common projector P and have no entries connecting P to its complement. On P each full density equals its support projection divided by 405. The four projections are E,I−E,F,I−F, with I=P. All have rank m=12. The original T equals I/2. The alternative T takes values 1/5 and 4/5 with equal multiplicities. Both give Tr(EF)=6.

All traces of ordered products of length one, two or three coincide, repetitions included. Expand the complements and use cyclicity and idempotence. Every sector trace of those lengths reduces to traces of I,E,F and EF. The common exterior contributes the same in both models. Exact arithmetic checks all 4+16+64 cases on the full matrices.

At length four the ordered product ACBD works. For the unscaled support projections define

    L = Tr[E F (I−E)(I−F)] = Tr(EFEF) − Tr(EF).

Let μ=Tr(EF)/m and let v be the variance of EFE on ran E in normalized trace. Then

    L = m [ v − μ(1−μ) ].

For the equal half-rank case v=0 is precisely one angle. If 0<μ<1, writing F in E blocks gives upper block μI and off-diagonal block B with BB†=μ(1−μ)I. Equal block sizes make B invertible and F²=F forces the lower block to be (1−μ)I. Endpoints follow from positivity. Neither the angle nor its value must be chosen in advance.

| Quantity | Inherited | Split |
|---|---:|---:|
| μ | 1/2 | 1/2 |
| v | 0 | 9/100 |
| L | −3 | −48/25 |
| Conditional sum of squared cross trace distances | 1 | 9/10 |

On the full normalized states the difference in Tr(ACBD) is (27/25)/405⁴ = 1/24911296875. This is an exact algebraic difference. Detectability in an experiment is untested. Four is the shortest separating product length for this example, not a minimum number of states or measurements. A repeated two-state word ACAC also works. Pairwise Hilbert–Schmidt overlaps agree, whereas pairwise trace distances already differ. The result does not establish that all pairwise information is insufficient.

## Reproduction and next test

Run python relative_geometry.py in this directory with Python 3 and SymPy, assertions enabled. The standalone script includes the pinned construction and control, exact trace contractions, variance and rank checks. No random seeds. The 84 comparisons and the fourth-order test use full matrices. The span and total algebra dimensions refer only to the extracted sector. No physical preparation, dynamics or receiver is inferred from the comparison.

Next determine whether an existing independent relation in the inherited data rules out the extra central partition without assuming closure or minimization. In particular test whether one of the existing relationships connects the two putative angle sectors and is required to commute with T. A connection alone is insufficient without that second premise.
