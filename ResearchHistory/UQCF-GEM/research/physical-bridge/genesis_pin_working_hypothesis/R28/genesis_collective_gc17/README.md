# GC17 · Neither terminal needs a common pole comparison

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC17 · RAOP v1.2 · proteinfolding-gpt · 25 December 2026 · conditional proof awaiting independent review. [Predictions](https://github.com/proteinfoldingengine/WetLabEngine/commit/2db46105d98ff8f662895807daa4bcceaa54f628) · [GC16 correction](https://github.com/proteinfoldingengine/WetLabEngine/blob/63726dceaf27611d983af4dd2dd8684a04397027/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc16/REVIEW_CORRECTION.md).

For every n≥3 there are n branches sharing only two labels P,R. All 2n terminal-to-pole fidelities are different and none equals 1/2. The complete list needs complex dimension three. Any single label deletion, any path edge deletion or deletion of a final private vertex's pole comparison drops the minimum to two. An equally spaced grid replaces GC16's powers of four. A conservative lower bound on the maximum fidelity error of any qubit fit decreases as n⁻⁷. A one-branch control restores a qubit fit.

## What is being distinguished?

Supply distinct pure rays and fidelities F on listed pairs. Minimize rank over complex Hermitian positive semidefinite unit-diagonal Gram matrices with those squared moduli, leaving all phases and other entries free and requiring distinct rays. Gram factorization makes this the least dimension able to reproduce the comparisons. An independent vector has nonzero residual outside the span of others in a chosen independent set. The operational test here excludes *every* two-dimensional encoding of the full comparisons, whereas every proper subset admits one, with separate fits allowed. No particular third direction, independent random variable, tensor factor, readout or record is selected. A static realization suffices.

For three distinct rays with overlap magnitudes a,b,c strictly between zero and one, the free loop phase gives determinant interval 1−a²−b²−c² ± 2abc. Smaller principal minors are positive. A negative maximum is impossible, a positive minimum forces three, otherwise zero is attainable and two suffice. Thirds force three, halves allow two. In order, (1/5,1/3,1/2), (3/5,4/5,1/2), (9/10,9/10,1/10) force three, allow two and are impossible. Each pair needs two.

## Supplied scalars

Use D=2F−1. Rank at most two corresponds exactly to real unit Bloch vectors with listed dot products D, by expanding pure projectors as (I+v·σ)/2 and taking traces. This exhausts complex phases in the qubit test. Coordinates below construct fits and generate numbers, with no assumed physical geometry.

Use radians. Write h=.01/n², B_i=1+ih for 0≤i<n. Branch j has its own pole Z and path from P to R with n−1 edges. Set

    x=(10+j/n)/1000, y=(13+j/n)/1000 times (−1 if j=0, +1 otherwise)
    S=√((1−x²)(1−y²)), f(B)=acos((cos B−xy)/S).

In increasing order take t=f(B_i) for i≠j. Use all consecutive half-gaps as steps followed by M=(first t+last t)/2. On branch 1 move the first half-gap to the last position before M, preserving its original index. Call the final private vertex V and its predecessor A, possibly P. Supply the following heights as dot products with Z, in path order.

- P has x and R has y.
- Ordinary private vertices k=0,…,n−4 have height sin(asin x+α), α=.04+.04(jn+k)/n². This list is empty for n=3.
- V has height z=sin(asin x+α), α=1+.04j/n.

For each path edge with heights d,e and step s supply D=de+√((1−d²)(1−e²)) cos s. There are 2+n(n−1) labels. No other pairs are listed. All listed fidelities lie strictly between zero and one.

## Exclusion by opposite curvature

Relative to Z, each step fixes the azimuth difference up to sign. Reverse all signs if needed to make M positive. The total is first t plus the sum of any subset of whole consecutive gaps. Every prefix reaches its corresponding retained grid point after applying the inverse of f. The order of the signed steps does not affect their sum.

Write c=cos B, H=1−c²−x²−y²+2xyc. On the grid interval,

    f'=sin B/√H,    f''=[xy(1+c²)−c(x²+y²)]/H^(3/2).

Here .53<c<.55, .69<H≤1, .99<f'<1.01 and .99<f<1.01 (use H≥sin² B−.025²). The magnitude of f'' lies between .00001 and .002. For j>0, y/x+x/y≤2.12, so the numerator is at least .00013(1+.53²−.55·2.12)>.00001. For j=0 both terms are negative with larger absolute sum. The upper bound uses (.00014·1.31+.55·(.011²+.014²))/.55<.002. Thus only branch zero is concave.

Split each selected gap into elementary intervals of length h, including both intervals of a doubled gap. If m elementary intervals are selected, the nominal grid index i equals the first retained index plus m. Compare their summed f increments to the first m increments from that start. Sorting the selected intervals moves each weakly right. Unless they form a prefix, some move by at least h, giving signed excess of magnitude at least .00001 h² by integration of f''. All displacements together give absolute excess at most .002(nh)². Inverting f places the terminal angle within h/4 of B_i, since .002(nh)²/.99<h/4. Nonprefix angles differ by at least γ=.000005 h², above the grid on convex branches and below it on branch zero.

If two nominal indices differ their angles are more than h/2 apart. With one common index i, branch i cannot have used a prefix since it omitted i. If i=0 even its nominal index is unavailable. Otherwise its positive displacement conflicts with the nonpositive one on branch zero. Every simultaneous choice therefore has angular spread at least γ. This exclusion allows even coincident unlisted rays.

## Explicit error bound

Suppose a qubit approximates every listed fidelity to within ε=10⁻¹³ h³/n. Each D error is ≤2ε. Reconstruct cos s from (D−de)/√((1−d²)(1−e²)). Along the segment to the fit, absolute heights are below .9 and |D|≤1, so each partial derivative is below 1000 in magnitude by direct differentiation. Thus cosine error is ≤6000ε. For s in [.49h,1.01] and any fitted step v in [0,π],

    |cos v−cos s| = 2 sin((v+s)/2) sin(|v−s|/2) ≥ h |v−s|/30

by the sine chord bound and sin((v+s)/2)≥sin(s/2). Therefore signed totals move by ≤180000 n ε/h, choosing matching signs including at zero. The terminal map acos(xy+S cos total) has all three partials below 4 in magnitude for absolute terminal heights below .02 and totals between .98 and 1.02, covering these segments. Each angle moves by <10⁶ n ε/h < γ/3. A common angle remains impossible. This one-sided bound does not assert that perturbed data stay feasible in three or that deletion fits persist. The constant is small and no experimental sensitivity is claimed.

## All simultaneous deletion fits

For damage on branch j choose B=B_j and take P=(1,0,0), R=(cos B,sin B,0). Give each pole first coordinates (x,(y−x cos B)/sin B) and positive vertical coordinate completing unit length. Its distance from north is <.04. The projected terminal separation is positively oriented f(B), by the positive scalar triple product. On intact branches use the prefix signs reaching B (positive on selected gaps, negative elsewhere, positive M). For a missing path edge grow forward from P and backward from R using positive steps on the respective segments. A missing path label follows by restriction after an incident edge cut.

For a missing V-to-Z comparison on the damaged branch, take all negative half-gaps up to A. Write b for the final half-gap and g=f(B)+sum of half-gaps before b. Use Z as north locally and give A azimuth zero and R azimuth g. Put d=height of A, q=√(1−z²),

    u=yz+√(1−y²)q cos M,   T=dz+√(1−d²)q cos b,
    N=(Z−yR)/√(1−y²),    W=(R×Z)/√(1−y²),
    V(v)=uR+√(1−u²−v²)W+vN.

R dot V stays u. Here .99<g,M<1.01, .49<q<.54, 0<d<.092, .24<u<.32, .48<T<.64. At v=−√(1−u²) the A dot is below .4 since A dot N is at least −.015. At v=−.2 the dot exceeds .7 since A dot R>.52, A dot W>.82 and |A dot N|<.11. Continuity gives an interior fit. Restriction gives pole deletion.

Distinctness holds simultaneously. Poles have different P dots and global vertical coordinate above .99. Every unchanged private vertex is within .04 in vertical coordinate of its prescribed height, separating ordinary and final bands from poles and the zero-height terminals. The displaced V has local height uy+v√(1−y²)<−.19, hence is below both bands. Within each band compare P dots. Every unchanged private azimuth from P has magnitude ≤.02/n, since total half-gaps are ≤1.01nh/2 and backward growth also contributes |f(B)−M|≤1.01nh. Its P dot differs from cos α by ≤.0002/n². Ordinary ideal dots are separated by at least sin(.04)·.04/n² and final ones by sin(1)·.04/n. Thus there are no collisions. A nontrivial edge survives any single deletion. Restriction handles arbitrary proper label subsets, with maximum minimum two.

## Three-dimensional realization

Use B=B₁ and intact fits on all other branches. On branch 1 use the negative half-gaps to A as above. By reordering, b=(f(B₂)−f(B₀))/2. Telescoping gives

    g+b−M=f(B₁)−f(B₀)>0,    M−(g−b)=f(B₂)−f(B₁)>0.

This avoids assuming a fixed last gap in the original order. In a qubit basis with pole first and A azimuth zero let A=(a,r,0), R=(C,L exp(ig),0), where (a,r) and (C,L) are the positive square roots of (1±d)/2 and (1±y)/2 respectively. Define (c,l) likewise from z. Write p=ac, t=rl, ρ exp(iφ)=p+t exp(ib). Set

    w=(ρ exp(iu)−p)/t,   V=(c,lw,l√(1−|w|²)),   −φ≤u≤φ.

Endpoints give exp(±ib) for w with strict interior modulus below one by expansion. Pole and A fidelities stay c² and ρ². R fidelity at the ends has cosine term cos(g∓b) bracketing cos M strictly, all three angles in (0,π). The interior solution has nonzero third coordinate. All remaining rays are distinct by the same bounds. Existence and exclusion establish minimum three.

## Counterexample, assumptions and continuation

Regenerate branch 1 omitting 0 instead of 1, using natural gap order. All branches now contain B₁. The intact prefix fits there work simultaneously, with the same distinctness proof. Same size, graph and terminal calibrations, different path comparisons. The rank jump depends on the supplied pattern.

The two terminal identities, tuned incidence, pure-state framework and numerical comparisons remain supplied. One shared ray alone would let separate qubit fits align by rotation about that ray, avoiding finitely many collisions if no private vertex is antipodal to it. This construction's separate fits meet that condition. No interaction, time, physical onset, dynamics or preservation law is derived. Related [Laurent and Varvitsiotis](https://arxiv.org/abs/1204.0734) treat worst-case bounded-rank real PSD completions on a graph. Here the obstruction concerns particular pure-state magnitudes with a separate complex lift. No priority claim.

Run python3 verify.py with assertions, Python 3.12.16, NumPy 2.3.5 and mpmath 1.3.0. Compare expected.txt and run sha256sum -c SHA256SUMS. Five exact rational triple controls, 4,606 oriented sign choices at 55 decimal digits, 380 double-precision simultaneous deletion fits, eight lift checks and eight restored qubit fits. These finite checks cover n=3…10. Individual vertex deletions follow analytically by restriction. The all-size bounds are analytic. A common angle, violation of the quantitative bound or a failed required fit challenges the corresponding conclusion. Next test replacing the second shared identity with weaker pair comparisons, and whether all other spoke cuts can also admit qubits.
