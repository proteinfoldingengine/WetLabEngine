# Can qualitative dependence force distinguishability curvature?

F16 / Q02–Q03 · 19 December 2026 · Analytical results and exact controls · Independent review pending

## Verdict

For finite families in finite dimensions, exact participation possibilities together with every equality and inequality of identity between mixtures still allow a commuting realization. Here inequality of identity only means two mixtures are distinct. No ordering of distances is implied. A separate positive result holds for distinct pure states. If even one label cannot participate by itself, at least one distinguishability curve must have a genuinely curved interval. Purity is an additional qualitative premise. It does not follow from the participation list.

Use the [PR 410 criterion](https://github.com/proteinfoldingengine/WetLabEngine/pull/410) at ac662203b1b52c61fffd78331b968805d7944b06. For three states A,B,C the three cyclic curves

    f_A(t) = ‖A − (1−t)B − tC‖₁/2,  0 ≤ t ≤ 1,

are all finite piecewise linear exactly when [A−B,B−C]=0. Curvature here means failure of finite piecewise linearity, not curvature of spacetime. In finite dimensions these curves are piecewise analytic with finitely many pieces (the eigenvalues are algebraic functions of t), so a nonpolygonal convex curve contains a strictly curved interval. No single mixture weight or distance value is chosen. The mixture rule and trace norm still define the question.

## Negative result for mixed realizations

A directional participation pattern lists the states with positive expectation on a nonzero vector. Every finite union of such patterns is attainable. Within the span of their witnesses, avoid the finitely many proper kernel subspaces for the active labels. All other labels stay silent.

For each nonempty pattern take one rank-one projector onto a witness. Append positive definite matrices spanning the whole Hermitian space. Such a spanning set exists because the positive definite cone has interior. Scale this finite list by a common small positive number so that its sum is strictly below I, then append I minus the sum. Call the resulting matrices Eₖ. No physical measurement is made or assumed available. These auxiliary matrices construct a second mathematical realization.

Replace each state ρᵢ by the diagonal matrix with entries Tr(Eₖρᵢ). These are normalized positive matrices. The coordinates realize every old nonempty pattern. Additional positive definite coordinates only give the all-active pattern, which already exists. Every directional pattern of the new family is a union of coordinate patterns, hence an old pattern. The encoding is injective on Hermitian matrices because the Eₖ span. Thus it preserves and reflects every real linear identity, including all coincidences of normalized mixtures. All encoded differences commute.

This is a static existence argument allowing a different dimension. It makes no claim to preserve metric values, state purity, the full set of available physical tests or reversible quantum equivalence. Injectivity on the image is weaker than physical recoverability.

## A sharp purity result

For three distinct pure states, the differences commute if and only if the underlying rays are mutually orthogonal.

If normalized representatives a,b,c are independent, put the three columns in V. Expanding [A−B,B−C] gives [A,B]−[A,C]+[B,C]. This has form V M V†, where the off-diagonal entries of M are the pairwise inner products with appropriate signs. A left inverse of V shows that vanishing requires all three inner products to vanish. Conversely orthogonal projectors commute.

If the three distinct rays are dependent, their span is a plane. On this plane the pure states are distinct points on the Bloch sphere. A line meets the sphere in at most two points. Thus the two difference vectors are independent, and the two Pauli operators do not commute. Moreover the trace distance along each of the three mixtures is half the Euclidean length of a vector moving along a line missing the origin. All three curves are strictly convex throughout the interval. The plane is a consequence of dependence, not a selected ambient dimension.

For any finite family of at least three distinct pure states, every triple has only polygonal curves exactly when all rays are mutually orthogonal. A forbidden singleton means that ray lies in the span of the others. More generally choose an inclusion-minimal linearly dependent subfamily, of size m. Its graph of nonorthogonal pairs is connected, since separate orthogonal components would split a dependence into smaller ones. A connected graph has at least m−1 edges. Every triple containing one of those edges has noncommuting differences. This proof uses no specified strengths or angles. The condition is sufficient, not necessary. The pure-state premise is the usual extremality of a quantum state under convex mixing, not mere membership among the vertices of the listed states' convex hull.

## Exact application to the six-label pattern list

Use the affine witnesses of [PR 400](https://github.com/proteinfoldingengine/WetLabEngine/pull/400) and the 18 patterns of [PR 401](https://github.com/proteinfoldingengine/WetLabEngine/pull/401). Build six pure states from normalized columns (1,a,b) for a in {1,i,(3+4i)/5} and b in {i,−i}. These are alternative realizations of the pattern list. The original mixed states have not been assumed pure.

| Check | Pure realization | Diagonal realization |
|---|---:|---:|
| Nonempty patterns | 18 | 18 |
| Inclusion-minimal patterns | 11 | 11 |
| Span rank of density operators | 6 | 6 |
| Triples with noncommuting differences | 20 | 0 |
| Occupied dimension | 3 | 28 |

Two triples of rays are dependent. Each of those two triples has three strictly convex curves. The replay checks every triple. The 28 coordinates give a convenient construction without any minimality claim. Replacing each pure state by its tensor product with I₂/2 gives another mixed realization that retains all the curvatures, since tensoring a Hermitian difference by a positive unit-trace factor preserves its trace norm. Its directional patterns are unchanged by union closure.

## Strength and limits

For rays (1,0), (1,s), (1,−s) with s>0, normalize the columns. The squared distance of the first state from a mixture of the other two is

    s²(s²+(1−2t)²)/(1+s²)².

This is strictly curved in distance for each positive s, although the entire distance profile can shrink uniformly to zero. No lower bound on distance scale or specific measurement, interaction, time or law of activation follows.

Run python curvature_origin.py with Python 3 and SymPy, assertions enabled. The adjacent text records exact checks. General proofs above are analytical. No priority claim is made.
