# GC18 · No branch has to share a ray label

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC18 · RAOP v1.2 · proteinfolding-gpt · 25 December 2026 · analytic continuation pending independent review. [Pre-replay scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/f7f2618fa90ebe2ff54a86072533b8d67631b039) · [GC17 exact dependency](https://github.com/proteinfoldingengine/WetLabEngine/tree/097872cdccd8eb7a28960a31044f61b8b3390eef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc17) · [challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8080400749). GC17 must be checked as part of the dependency. No independent acceptance assumed.

For any n≥3, make all n branches disjoint. The only data connecting them are two chains of n−1 fidelity comparisons. All n(n+1) rays are distinct. Minimum complex dimension is three. Deleting **any single connecting comparison** suffices for two. Any single label deletion, internal path edge cut or final V-to-pole cut also suffices. This removes both shared endpoint identities. It still buys close alignment with supplied numbers.

## Data and meaning

Keep each GC17 branch exactly as specified there, including the branch 1 gap order. Give each branch separate terminals P_j,R_j. Put

    h=.01/n², γ=.000005 h², η=γ/(8n).
    F(P_j,P_(j+1))=F(R_j,R_(j+1))=cos²(η/2), 0≤j<n−1.

These are strict comparisons, below one. Retain exact expressions, since double precision can round them to one. No other interbranch data. Minimize rank over complex PSD unit-diagonal Gram completions with listed squared magnitudes, all phases and unspecified pairs free, and distinct rays. Independence means needing a vector with nonzero residual beyond a two-dimensional span, certified by the failure of every qubit encoding. This criterion selects neither the residual nor any record. The three-ray controls and known real Gram dimension distinction are as in GC17. This is an existence theorem under a pure-ray model, without a supplied ambient dimension or tensor product.

## Lower bound including finite error

In a qubit each squared magnitude F gives Bloch angle acos(2F−1). Write β_j for the angle between P_j and R_j. GC17 proves that any choice of exact branch fits, even in separate frames, has β spread at least γ. Indeed, nominal indices that differ give spread above h/2. A common index i forces a nonprefix positive displacement at i>0 against a nonpositive displacement on branch zero, while i=0 is excluded by branch zero. But each link changes its endpoint by η. The spherical triangle inequality gives spread ≤2(n−1)η<γ/4. This holds for all phase choices.

Even maximum absolute fidelity error ≤η²/100 is impossible. This error is below 10⁻¹³ h³/n, so GC17's matched-sign estimate bounds each departure from its nominal **exact signed solution** by 10⁶ n·10⁻¹³ h³/(nh)=γ/50. A fitted link angle v has sin²(v/2)≤.26η² and hence v≤π√.26 η<2η by the sine chord bound. The exact spread would be ≤4(n−1)η+2γ/50<γ. This is a one-sided exclusion, of order n⁻¹⁰ in fidelity. It offers no practical noise guarantee and no stability theorem for exact deletion fits.

## Upper bound and inherited cuts

Take GC17's exact rank-three realization at B₁ in the common qubit plus the lifted V on branch 1. Rotate the entire jth branch around global vertical by jη in the Bloch sphere. This is a qubit unitary (relative phase jη in the global vertical basis), extended as identity on the orthogonal third coordinate. P and R start on the equator, so successive copies in each chain have angle exactly η. Every branch fidelity is unchanged. The nonzero orthogonal component of V survives.

For a path edge or final private spoke deletion on branch i, use GC17's corresponding simultaneous qubit fit at B_i before the same rotations. Deleting a path label, including an endpoint, follows by restriction after cutting an incident path edge. Pole deletion follows by restriction after the final spoke cut. Therefore every proper label subset fits in at most two. A surviving strict comparison forces two after each single deletion.

Here are the separation checks for all these operations. Vertical bands are unchanged. In GC17 the common initial P dots of different ordinary vertices differ by at least (.04 sin(.04)−.0004)/n²>.001/n², and the final band has an even larger bound. Pole P dots differ by at least .001/n. Each rotation moves any Bloch vector by at most nη<.00001/n², so these differences cannot vanish. A displaced southern vertex occurs at most once. The lifted ray is outside the common qubit. Equatorial copies within a chain have distinct longitudes and the two chains remain separated by at least 1−nη.

## Every connecting comparison matters

Cut a link between k and k+1. All branches through k admit intact prefix fits at B_(k+1), and all later branches at B_k. Use the preceding rotations jη on both sides. For a missing R link these positions maintain the whole P chain. For a missing P link add h to the longitudes of the whole right group, restoring the R chain since B_(k+1)−B_k=h. In either case reflect all right-hand Bloch vectors through the equatorial plane. Reflection preserves internal dot products and fixes equatorial terminals, so every required comparison holds. No physical reflection is postulated.

The within-group distinctness proof is unchanged since the extra rotation and reflection are common there. All nonterminals in an intact fit are strictly above the equator before reflection. Opposite groups thus cannot collide off the equator. The uncut chain has spacing η. Across the cut the other chain has a longitude offset of magnitude h before the jη changes, with h>nη. P and R bands stay disjoint. This gives a simultaneous distinct qubit fit for every such cut. Removing a whole chain follows by restriction. With both chains intact, regenerating branch 1 to omit 0 restores the GC17 qubit control at B₁ and the same rotations work.

## What proximity means here

An additional analytic control after the initial design replaces all link fidelities by sin²(η/2), close to zero. Negate every odd branch's Bloch vectors, reversing dot signs across links and preserving internal comparisons. On a qubit the antiunitary (a,b) ↦ (−conj b,conj a) induces this antipodal map and extends by conjugating the third coordinate. Thus it also works on the lifted branch. The inverse gives the same lower bound, since GC17 exclusion permits coincidences. The construction still aligns nearly antipodal directions.

No accidental identifications arise. Before negation every qubit vector in the displayed fits has strictly positive first coordinate. Initial terminal dots with global P exceed .5, pole dots are ≥.01 and ordinary and regular V dots exceed .48. A displaced V has A dot >.48 with A within .1 of P by the GC17 azimuth and height bounds. All longitude adjustments are below .002, and equatorial reflection preserves first coordinates. Thus negating one group cannot identify two previously antipodal rays. A lifted V stays outside the qubit.

## Reproduction and limits

Run the [GC17 verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/097872cdccd8eb7a28960a31044f61b8b3390eef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc17/verify.py) as specified there. Then run python3 verify.py here with assertions on Python 3.12.16 and mpmath 1.3.0, compare expected.txt and run sha256sum -c SHA256SUMS. GC18 uses exact rational scale checks and 80-digit numerical reconstruction of 88 individual link cuts and eight complete changed-omission controls for n=3…10, checking retained dots, positive first coordinates and distinctness. The full lift, inherited cuts, error argument and antipodal extension use analytic transfer, without claiming a second finite replay of those constructions here.

The supplied graph, exact pure-state model, tuned comparisons and the two aligned chains are substantial constraints. The full static fit is already a counterexample to any inference of an event. Neither an observer, accessibility, a new physical object nor spontaneous formation of the supplied relationships follows. No generic or priority claim. A complete qubit fit, failure of any stated deletion, or collision in the transfer challenges the corresponding result. Next test whether link fidelities can stay bounded away from both zero and one as n grows, without adding shared labels or losing single-link necessity.
