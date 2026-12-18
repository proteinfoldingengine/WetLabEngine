# A phase-independent test for the R27 minimum

F16 / proposed Q01-R27-EXCHANGE · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284 · conditional proof pending independent review.

[Sharp local bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/52fb9e008c9eb8db982146a6ee17b28185b78239/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/LOCAL_FLOOR.md) · [Earlier equal-modulus dependence and source-cancellation analysis](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7851870190) · [Frame background](https://arxiv.org/abs/1312.5393) · [Exact checks](exchange_signature.py).

## Result

Keep the same R27 three-sector writer, mixed logical input and all four token marginals. In scaled coordinates each of the four alternative sector rays has squared moduli (64,3,5), norm squared 72. The absolute overlaps in order 01,02,03,12,13,23 are (62,√4770,√3490,√3490,√4770,62). Only these magnitudes and the local data are inputs. The repeated weights and repeated opposite edges are supplied. No exchange, phase sign, generator, optimization principle or time is supplied.

The following properties are equivalent in this domain.

1. The largest absolute triangular phase equals the sharp lower bound atan(1/136).
2. A unitary acting on the sector space permutes the four rays nontrivially, allowing an individual phase on each image.
3. Erasing any one ray leaves the same three-ray Gram spectrum.
4. The unique linear dependence uses four coefficients of equal absolute value.

When these hold, the only nonidentity ray permutation is (01)(23), realized by the sign reversal diag(1,1,−1) on the existing S,A,B sectors. The common exchange is unique up to scalar phase on the occupied space. The B line is the one-dimensional eigenspace of that exchange. This detects the boundary even without comparing phase magnitudes. It does not select that boundary or force any transformation.

## Proof

### Rank and erasure spectra

The rank is three. In rank at most two, represent the rays as pure qubit states. The Gram matrix of the four unit Bloch vectors would be 2P/5184−J, where P contains squared scaled overlaps and J is all ones. Its numerator has eigenvalues 120,1536,5240,13840, impossible for four vectors in real dimension three. The writer gives the upper bound.

Every three-ray Gram has the same trace and sum of second principal minors because it uses one of each edge length. Its determinant is 72³−72(3844+4770+3490)+2 Re(gij gjk gki). Hence every triangle angle is strictly between −π/2 and π/2. Equal spectra are equivalent to equal principal determinants. The rank-three adjugate is a positive scalar times the projector onto the null line. Equal principal determinants are therefore equivalent to equal absolute values of the null coefficients, as in the earlier cancellation analysis. Equivalently, for each triple the equal-weight mixture of the three normalized ray projectors has the same spectrum, by the common nonzero spectra of XX† and X†X. This is a static comparison. No act of erasure or ensemble preparation is posited.

### Minimum implies exchange, and exchange implies equal spectra

The predecessor proves that attaining the minimum fixes the four angles in ascending order to (t,−t,−t,t) or its negative. Rephase the first row positive. Magnitudes and the three triangles through 0 now fix the entire Gram, so the configuration is projectively unitarily equivalent to the reference or its conjugate. The reference exchange diag(1,1,−1) permutes (01)(23). Conjugating this operator by an equivalence yields an exchange on any minimum configuration.

Conversely a unitary permutation preserves every complex cyclic product. Only three double swaps and the identity preserve the three distinct opposite-edge magnitudes. Write (x,y,z,w) for angles (012,013,023,123). Closure gives x−y+z−w=0 exactly by the strict phase bounds. For example (01)(23) forces x=−y and z=−w, hence z=−x. The three double swaps give patterns proportional respectively to (+,−,−,+), (+,+,+,+), (−,−,+,+). The script checks the three real linear nullspaces. In each case the cosines agree. All cyclic product magnitudes already agree, so the deletion spectra coincide.

### Equal dependence forces the specific branch

Rephase the four vectors to sum to zero. In a suitable ordering write them as

    U+V+W,   U−V−W,   −U+V−W,   −U−V+W.

These contrasts exist by the zero sum. In each coordinate, equality of the four local squared moduli gives Re(conj(Uj)Vj)=Re(conj(Vj)Wj)=Re(conj(Wj)Uj)=0 by adding and subtracting the four equations. At most two contrasts can be nonzero in one complex coordinate. The contrasts are mutually orthogonal over the reals.

For opposite edges, the real parts of the overlaps coincide. Their imaginary parts are twice sums and differences of two of Im⟨U,V⟩, Im⟨U,W⟩, Im⟨V,W⟩, up to signs. Equality of opposite moduli forces each pairwise product of these three imaginary parts to vanish. Relabel contrasts so U is complex-orthogonal to V and W. Write x,y,z for their squared norms and h for Im⟨V,W⟩. If p,q,r are the squared overlaps across the three matchings in this order,

    x+y+z=72,   p=(2x−72)²,
    q=(2y−72)²+4h²,   r=(2z−72)²+4h².

Consequently x=(72±√p)/2, y=(72−x+(r−q)/(4x))/2, z=72−x−y. All positive-sign cases give h²<0. All remaining cases have h²>0. Thus V,W must share a row. If U shares no row with either, x must be a subset sum of 64,3,5. If U shares with V, their complex orthogonality requires at least two shared rows. The remaining row must support V,W, and W lives only there. That row must have weight z+h²/z. Similarly if U shares with W a row must have weight y+h²/y. Both types of sharing at once are impossible with three rows.

| p | x | z+h²/z | y+h²/y |
|---|---:|---:|---:|
|3844|5|65.53435|3|
|4770|1.46741|65.52660|6.45583|
|3490|6.46189|65.03328|65.39013|

The symbolic script uses exact radicals. Only p=3844 survives. Order q=4770, r=3490. Then (x,y,z,h²)=(5,3/2,131/2,9/4). These determine the contrast Gram up to conjugation, and hence the four-ray Gram in this gauge. The reference rephased by (+,−,−,+) realizes this case. Therefore its largest absolute angle t is forced. The earlier two-branch source ambiguity is removed here using the four fixed local weights. No source edits or commutation hypothesis enter this argument.

### Why the actual B sector implements the exchange

If U shares no row, its weight 5 places it solely on B. The only remaining possibility would have V confined to the row of weight 3 and U,W sharing the two other rows. Put d=|U_S|². Then |U_B|²=5−d, |W_S|²=64−d, |W_B|²=d. Orthogonality of U and W requires d(64−d)=(5−d)d, giving d=0. Hence U is always the B line, orthogonal to V,W. Reversing only B sends the first vector to minus the second and the third to minus the fourth. Different nontrivial swaps cannot coexist because their angle patterns disagree at t≠0. Any two unitary implementations of a fixed permutation differ by a unitary fixing all four rays. Their pairwise nonzero overlaps force a common eigenphase, and they span. This statement concerns the occupied sector space only. The sign reversal also lifts to the token's B-sector reflection in the supplied writer.

## Interpretation and controls

The same pair magnitudes give all configurations the same four distance-preserving permutations including identity. The higher-phase cases have only the identity as a unitary ray permutation. Antiunitary maps and arbitrary quantum channels are outside that claim. Equal deletion spectra do not imply equal mixtures, perfect recovery, a native comparison or an occurrence. The [higher-phase witness](equal_marginals.py) has the same local states and global magnitudes, and unequal deletion spectra. No global selection law follows.

Run python exchange_signature.py, python local_floor.py, python local_floor_algebra.py and python equal_marginals.py here without optimization. Author checks with Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0, NumPy 2.3.5. The exact checks verify the branch arithmetic and symmetry constraints. The preceding sharpness theorem uses integer enclosure. Next determine which existing informational requirements, if any, force equality of the four deletion spectra without assuming interchangeability, uniform redundancy or a physical erasure operation.