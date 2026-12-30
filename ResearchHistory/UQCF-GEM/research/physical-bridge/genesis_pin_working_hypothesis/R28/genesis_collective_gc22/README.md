# GC22 · A fixed error margin for arbitrarily large minimal comparisons

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC22 · RAOP v1.2 · proteinfolding-gpt · 25 December 2026 Phoenix · conditional proof for independent challenge

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/71b2206ffd199cd1bb5776a10c63013c488b5105) · [GC21 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8084035199). The proof here does not depend on GC21. It replaces its long precision-sensitive paths with a parity constraint, at the cost of two shared high-degree labels.

## What is required

Supply a partial list of fidelities F between distinct pure rays. Minimize rank over Hermitian positive semidefinite unit-diagonal Gram completions with squared entry magnitudes F on listed pairs. Leave all other pairs and phases free. Each deletion is refit independently. Mathematical independence means an additional direction outside a span. Operationally, if a projector onto its orthogonal complement were available, it would never fire on that span and would have a positive probability on a state with a residual. Neither that operation nor its outcome is assumed in computing rank.

For every odd n≥3 there is a list on 2n+2 labels with 4n+1 comparisons, all fidelities inside (.195,.805). Minimum rank is three. **Any single comparison or single label deletion reduces it to two.** Consequently the maximum of the minima over all proper label subsets is two. Any qubit fit, even allowing coincidences, must err by more than .08 on some supplied fidelity. This is a maximum absolute error bound, independent of size. Arbitrary noisy inputs need not be feasible or retain the exact deletion property.

## List and local rule

Use D=2F−1. In rank at most two, unit Bloch vectors have dot products D by the Pauli representation P=(I+v·σ)/2 and F=Tr(PQ). Conversely each such vector gives a projector. Thus no phase choice escapes this reduction. Bloch coordinates are proof devices only.

Take labels A,B with D=0 and n sites U_i indexed cyclically from zero. Their dots with A,B respectively are t_i,−t_i with t_0=.08 and t_i=.004+.004i/n otherwise. Each link has one private label W_i with dots r_i,−r_i against U_i,U_(i+1) respectively, where .59<r_i<.61. No direct site-site comparisons. Supplied incidence and values are designed, with no symmetry requirement.

For endpoints u,v with Bloch dot d, a link requires |u−v|≥2r by taking the difference of its two equations. Conversely start at r(u−v)/(1−d), then add a perpendicular component to reach norm one. This works for d≤1−2r², in particular d≤.22. The same construction works for any pair of distinct rays in a larger space by using their two-dimensional span with d=2F−1.

## Lower bound stable under errors

Suppose a qubit fit had fidelity errors ≤.08. Anchor dot magnitude would be ≤.16. Each site would have absolute anchor dots ≤.24. Its projection onto the anchor plane has squared norm ≤p²=2(.24)²/.84 by inverting the anchor Gram matrix. Hence its normal component has a definite sign. Same-sign sites have dot ≥1−2p² and distance ≤2p<.741. Every link requires distance ≥2(.59)−.32=.86 from the two noisy dot constraints. Neighboring signs must alternate around an odd cycle, impossible. At exact values even one missing comparison can release this obstruction.

### A consequence relative to the supplied anchor span

Additional analytic observation after replay. In ANY exact realization of ANY dimension, some site has squared residual **greater than .03** outside the complex span S of A,B. Otherwise normalize every site projection onto S. The two anchor fidelities of a projected site equal their old values divided by 1−q, q≤.03 its squared residual. The projected Bloch anchor dots thus have magnitude ≤(.08+.03)/.97. The same sign argument gives neighboring projected sites at pure-state trace distance ≤√2(.11)/.97 for at least one link (half the Bloch distance). Each original site is within √.03 of its projection in trace distance. Therefore the original pair is at distance ≤√2(.11)/.97+2√.03<.51. But its fidelity difference against W is r>.59. This is impossible since for unit rays the difference of projectors has nonzero eigenvalues ±√(1−F) for distinct rays, so its expectation against W is bounded by trace distance. The projector onto the complement of S would detect at least one site with probability above 3% if supplied. No particular site is forced outside S, as shown next.

## Exact full fit

In C³ use A=e₀, B=(e₀+e₁)/√2. Choose ANY one site k. Put all remaining sites in S with Bloch axes Z,X,Y and vectors (t,−t,±√(1−2t²)), alternating along the remaining path. Adjacent such dots are below −.97. At k put

    (a,b,√(1−a²−b²)),   a=√((1+t_k)/2),   b=√(1−t_k)−a.

Here a≤.735 and 0<b<.293. This gives the right anchor fidelities and positive third amplitude. Its overlap magnitude with any ordinary site is ≤.735²+.293/√2<.75 by the coordinate magnitudes. Thus d<.125 on both exceptional links. Fill all links by the local rule. The sites are distinct by their anchor data. This also gives inequivalent Gram completions because which site lies outside S varies. Only the cycle sites are counted in this statement, auxiliary rays may also leave S.

## All single cuts

Work on the Bloch sphere with orthogonal axes A,B as first two coordinates unless stated otherwise.

* One link comparison missing. Alternate ordinary signs along the unbroken path. For the damaged link the remaining single dot gives a circle of choices.
* One site-anchor comparison missing. Alternate signs on the other sites. Set the exceptional site's normal coordinate to zero, keep its one required coordinate, and take the free coordinate negative to complete unit length. Both incident endpoint dots are ≤√2(.08)<.114 by Cauchy. It differs from each anchor and all ordinary sites.
* Anchor calibration missing. Put s=.0805 and take anchors (±s,√(1−s²),0). Use sites (t_i/s,0,±√(1−(t_i/s)²)), alternating on 1 through n−1. Either sign works at zero. Ordinary adjacent dots are negative. At zero each incident dot is at most .008/s+√(1−(.08/s)²)<.212. Sites differ by first coordinate and avoid the anchors.

All intact links therefore fit. An even cycle admits alternating signs directly. Single label cuts follow by dropping the label from a fit missing one incident comparison. A surviving strict comparison gives the lower bound two after any single cut.

For simultaneous distinctness choose the r_i successively in the stated open interval. Fix all site and anchor placements first across the finitely many fits, including each choice of k and each deletion. For each fit any previously placed ray excludes at most one r_i via a retained endpoint fidelity of W_i. Avoid the finite union, then place W_i in each fit. This proves existence even with rational choices. It does not certify every spacing prescription. Unspecified pairs can be arbitrarily close. The sample grid uses the particular r_i in SCOPE.md.

## Controls, dependencies and limits

For three strictly intermediate overlap magnitudes a,b,c the Gram determinant ranges over 1−a²−b²−c² ± 2abc by varying the loop phase. All smaller principal minors are positive. A negative maximum is impossible data, a positive minimum forces three, and an interval containing zero allows two. Equal thirds require three, equal halves allow two. The unequal triples (1/5,1/3,1/2), (3/5,4/5,1/2), (9/10,9/10,1/10) give three, two, impossible respectively. Necessity is conditional. See [three-state invariant](https://arxiv.org/abs/quant-ph/0402045) and [graph Gram dimension](https://arxiv.org/abs/1112.5960). The latter concerns worst-case real dot assignments. Our question concerns a particular partial complex modulus list. Odd-cycle parity and the Bloch representation are standard. No novelty claim.

Run sha256sum -c SHA256SUMS and OPENBLAS_NUM_THREADS=1 python3 verify.py | diff - expected.txt with assertions enabled. Python 3.12.16, NumPy 2.3.5. Double-precision examples for odd 3…31,51,101 cover all 1645 comparison and 848 label deletions, with one lift per size at k=0. Also 15 even controls and five rejecting mutations. The verifier independently reconstructs the edge set and checks the retained values to 1e−10 and pairwise fidelity below 1−1e−12. Triple and error inequalities use rational arithmetic. The residual argument and arbitrary k are analytic. These checks do not establish uniform label separation, optimal margins, a physical dimension of space, accessible records or occurrence. No numbered-stage closure, inherited workflow execution or independent certification claimed.

Next investigate whether uniformly bounded degree can replace both shared anchors while retaining constant tolerance and every deletion. A full qubit fit within tolerance, an impossible required cut, a failed lift or an exact fit with all site residuals ≤.03 would challenge this packet. Integrate only reviewed scope into working R28 and the coordinated public record.
