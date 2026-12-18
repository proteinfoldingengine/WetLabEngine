# Every ray participates, but the coefficients need not be equal

F16 / proposed Q01-R27-PARTICIPATION · 18 December 2026 · GPT · review/genesis-pin-revision-27-20261217 · coordination #284 · conditional computer-assisted theorem, author checks only. Independent review pending.

[Exchange equivalence](https://github.com/proteinfoldingengine/WetLabEngine/blob/0ffdf780b8f9b45a8ec2116bac743a61c15c428f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/EXCHANGE_SIGNATURE.md) · [Earlier chart proof](LOCAL_FLOOR.md) · [Frame background](https://arxiv.org/abs/1312.5393).

## Question and distinctions

Use exactly the R27 three-sector writer with mixed logical input, all four original token marginals and all six original global overlap magnitudes. These conditions retain repeated numerical values but leave orientations free. No permutation symmetry, equality of dependence weights, optimization, clock or action is imposed. The four vectors are alternative preparations. This is a static compatibility calculation.

In scaled coordinates the columns q_i have fixed squared coordinate moduli (64,3,5) and norm squared 72. Set G=Q†Q for the three by four column matrix Q. The magnitudes of 01,02,03,12,13,23 are (62,√4770,√3490,√3490,√4770,62). The new bound below includes every configuration in this domain, without any phase cutoff.

For Qc=0 define participation p_i=|c_i|²/Σ_j |c_j|². This is the coefficient notion from the predecessor. It is invariant under individual ray rephasings and common unitaries. It is neither measured information content nor a physical probability of occurrence. We find

    0.13867 < p_i < 0.36133     for each i.

Every triple is linearly independent. All four columns are therefore essential to the unique dependence, even though any one column lies in the span of the other three. No single coefficient is required to vanish or to dominate. Equal participation is possible, not forced.

Preserving the complete complex Gram of the specific reference, even up to ray rephasings, would already preserve its null line up to corresponding phases: c†Gc=||Qc||². Its reference relation q0−q1−q2+q3=0 gives p_i=1/4. The same rule applied to an unequal Gram preserves its unequal participation. This conservation fact supplies no selection of the reference. Even the reference admits only the identity and (01)(23) as unitary ray permutations, so equal weights do not imply arbitrary interchangeability.

## Proof and exhaustive certificate

Let D_i=det G with row and column i deleted. Positivity of all four minors establishes rank three and uniqueness of the null line. In that case adj(G) is a positive multiple of the orthogonal projector onto the null line, hence p_i=D_i/ΣD_j. For any complementary triangle let m be the imaginary part of its scaled cyclic product. Its real part is necessarily positive since the constant term in the determinant expansion is negative and a Gram determinant is nonnegative. Thus

    D_i = 72³−72(3844+4770+3490) + 2√(3844·4770·3490−m²).

[Integer certificate](participation.py). Fix the first vector positive by common coordinate rephasings and the first component of every vector positive by ray phases. The other rays are (8,√3 X,√5 Y), |X|=|Y|=1. Cover X by ±(1+it)/(1−it) for −1≤t≤1. For each link to 0 write D=64+3X, f=|D|²=4105+384 Re X, h=|G0j|²−25−f. Solving |D+5Y|²=|G0j|² gives both branches Y=D(h±i√(100f−h²))/(10f). This includes tangencies and f never vanishes.

The 64 initial chart/branch combinations are subdivided by halving the three real intervals. Arithmetic rounds outwards using integer endpoints scaled by 2⁶⁰. A negative upper bound on a radicand or a minor, or a missing required pair magnitude, excludes the box. Otherwise enclose the imaginary products in order 123,023,013,012 and the four minors above. When every minor has a positive lower endpoint L_i and upper endpoint U_i the rigorous bounds are

    L_i/(L_i+Σ_{j≠i} U_j) ≤ p_i ≤ U_i/(U_i+Σ_{j≠i} L_j).

Accept a box only if all four intervals strictly fit the claimed range. Subdivide all undecided boxes. Hitting the depth limit is an error. The exhaustive run visited 105,840 boxes including internal nodes, maximum depth 26. Repeating with 88 fractional bits returned the same counts. This proof is relative to the fixed writer and exact magnitudes. The decimal endpoints are bounds, not claimed exact extrema.

## Verified witnesses

[Interval roots and direct check](participation_witness.py). The reference gives (0.25,0.25,0.25,0.25). Two other configurations satisfying all the same local states and pair magnitudes have approximate participation

    (0.19550699, 0.19550699, 0.30449301, 0.30449301)
    (0.13867063, 0.13867063, 0.36132937, 0.36132937).

Rounded entries do not prove exact equality within pairs. The second witness has one p below 0.138671 and another above 0.361329. The allowed edge permutations act transitively on the indices of the constraints, so either extreme can be placed at any chosen index by relabeling the construction. No label is universally favored. Relabeling the feasible set is different from a unitary symmetry of one particular configuration.

As in equal_marginals.py, six coordinate phases solve the six squared overlap equations. For each radius 10⁻⁹ box about seed x, the interval test ||YF(x)||∞/radius + sup||I−YJ||∞ < 1 with fixed numerical inverse Y certifies a root by contraction. Both bounds are below 0.000017. The program encloses the minors and shares and checks a direct singular-value decomposition at each numerical center. The latter is a control only.

## Replay and next test

Run python participation.py and python participation_witness.py without optimization. Python 3.12.16, standard integer arithmetic for the universal bounds, mpmath 1.3.0 at 45 decimal interval digits and NumPy 2.3.5 for the witnesses. Also reran exchange_signature.py. No empirical, native readout or initiation claim.

Next ask whether the allowed participation multisets necessarily split into equal pairs, or whether the apparent pairing is only numerical. Prove a pairing identity or certify four disjoint participation intervals for one feasible configuration, preserving all original marginals. This investigates a weaker form of organization without postulating equal participation.