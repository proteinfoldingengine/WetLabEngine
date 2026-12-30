# Can the latest outcome replace the state?

**Conditional result from the recovery.** In the specified repeated quantum instrument, a classical simulation can keep the normalized state. Can it keep only the latest ray instead? In dimension two it can. In dimension three even the best prediction rule based only on the second ray misses the true three-ray law by **1/16 in total variation**, provided the first two outcomes have the correct joint law. This comparison assumes the instrument and three calls. It supplies no physical occurrence law.

## Two earlier statements about conditioning

[Row 3078](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/selective_record_consumer/RESULT.md) corrects an overextension already withdrawn in [row 1703, section 4](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/constructions/record_access/CONSTRUCTION.md). Count this correction once. A fixed product of trace-preserving channels preserves equality of receiver marginals. A selected source branch can instead condition an existing correlation. For fair h, the pair (h, h XOR s) has the same individual distributions at either s. Conditioning on h reveals opposite receiver bits. Averaging h restores identical receiver marginals.

The four-qubit example uses a supplied connection. Before the common inverse calibration, A1 carries fair h, A2 and B1 are zero, and B2 has Bloch coordinate X = (−1)^(h XOR s). Pull these states back through the three base unitaries in reverse order. The base unitaries act locally across A and B, so the two entire initial B marginals remain equal. On the prescribed forward path A1 has weight 1/2 per h. The base B2 unitary preserves B1 sectors, so the intermediate B1=0 branch has conditional weight one. The B1=1 branch cannot be selected. Cancelling the last inverse then leaves the controlled rotation exp[−i(3/5)(−1)^h Y]. The Z expectation is −(−1)^s sin(6/5) on both branches. The binary output contrast in total variation is therefore sin(6/5). Fixing the controller to one sign instead gives zero contrast after averaging h. The common inverse preparation, branch association, access and order are all supplied.

[Row 2797](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/quantum_record_access_review/RESULT.md) uses a different consumer. In complex dimension d ≥ 2 put r = d−1 and let Pᵤ remove the ray u. With normalized Haar measure on rays, each call has branch density (d/r) Pᵤ ρ Pᵤ. Starting from I/d, u is uniform and leaves Pᵤ/r. For t = |⟨u,v⟩|², the next density is

    q(v | u) = d(r−1+t)/r².

This depends on u although the instrument receives no first label. The average retained state is I/d, hence v alone is uniform. The source's one-copy accessible information follows by refining effects to rank one. Each refined likelihood is d(1−t)/r with t distributed as Beta(1,r) under the product of the marginals. Its likelihood-weighted mean log is log(d/r) − 1/d nats. Indeed x = 1−t has likelihood-weighted density d x^(d−1) and mean log x equal to −1/d. All rank-one measurements attain the bound, and coarsening cannot increase information. A finite adaptive transcript with independent apparatus is also a measurement on the one copy. A classical process storing the full normalized state reproduces all the conditional statistics.

## New comparison using three calls

Fix the true joint distribution of the first two rays (u,v). A competitor may use any probability kernel K(dw | v) to generate w, with no further dependence on u. The kernel may change with the call number or put probability on individual rays. The distance is between complete triples. A test on a triple has access to all three outcomes. Neither competitor nor test is an extra operation within the source model.

For d = 2 the projection Pᵥ has rank one. Whenever the branch is possible the state after v is Pᵥ regardless of history. Repeating the pair rule is exact at every depth.

For d ≥ 3 let z = Pᵥu / √(1−t), a unit vector in the r-dimensional range of Pᵥ. The t=1 exception has zero probability. Write S = ⟨w,Pᵥ w⟩ and X = |⟨z,w⟩|² / S when S > 0. The true conditional state after (u,v) and the state used by the adjacent-pair predictor are respectively

    ρᵤᵥ = [Pᵥ − (1−t) |z⟩⟨z|] / (r−1+t),       ρᵥ = Pᵥ/r.

The second formula is the conditional average of the first, since the unread first call preserves I/d. The corresponding third-ray densities differ by

    p(w | u,v) − q(w | v) = d(1−t) S (rX−1) / [r²(r−1+t)].

This sign can be tested by projecting the first and third rays perpendicular to the middle one and comparing the squared overlap of the normalized projections with 1/r.

**Upper bound.** Choose K equal to the adjacent-pair rule q. Integrate the positive density difference above. Under uniform w, S and X are independent with E[S] = r/d and X distributed as Beta(1,r−1). These distributions follow by normalizing independent complex Gaussian coordinates. The squared magnitudes before normalization are independent exponentials, and the direction within the projected space is uniform independent of its length. Thus

    E[(rX−1)₊] = ∫ from 1/r to 1 of r(1−x)^(r−1) dx = ((r−1)/r)^r.

Multiplying by the true pair density q(v | u) cancels r−1+t. Under independent uniform u and v, E[1−t] = r/d. Multiplying both factors r/d with d²/r⁴ gives the total variation distance

    D = ((r−1)/r)^r / r².

**Matching lower bound for every kernel.** Use the same test X > 1/r. If S=0, accept randomly with probability c = ((r−1)/r)^(r−1). Under any competitor, conditional on v and w the direction z remains uniform in the range of Pᵥ. Indeed the true pair density depends only on t, and under the competitor w is conditionally independent of u given v. The test accepts with probability c for every such kernel, including one always returning w=v. Against q the test takes exactly the positive part just integrated, so it accepts the true process with probability c+D. The same gap D therefore holds against every competitor. No kernel can bring the distance below D.

For d = 3 the test accepts the true process with probability 9/16 and any such competitor with probability 1/2. With equal prior probabilities for the true process and a competitor, this single test achieves optimal worst-case accuracy 17/32. The diagnosis concerns memory beyond the latest observed ray. A classical simulation carrying additional state remains possible. The argument does not supply three observations to a physical reader or establish that any operation must take place.

## Can a longer fixed window of observed rays suffice?

For d ≥ 3, no finite window suffices for exact prediction at every depth. Fix k ≥ 1. Start with u followed by k identical copies of v perpendicular to u. After the first two calls the normalized state is the projector onto the complement of their span divided by d−2. Every further projection Pᵥ leaves this state unchanged. At the next ray w = u the full-history density is d/r.

If only the last k outcomes are used, the first outcome must be averaged out. The first unread call preserves I/d. The k copies of v alone leave Pᵥ/r, giving next density (d/r)(1−1/r) at w = u. Every normalization in these calculations is strictly positive. Although exact repetitions have zero measure, both density formulas are continuous on an open neighborhood of this example. The strict difference therefore holds on a set of positive probability for each fixed k. Any kernel matching the complete joint law from the last k outcomes would have to agree almost everywhere with the conditional law given those outcomes. This contradicts the difference.

This analytic corollary gives no uniform gap as k grows. A hidden state that is updated after each call can still reproduce the process.

## Reproduction

Run `python -B conditional.py` with SymPy. The [309 exact checks](conditional.py) reconstruct the selected bit, the final controlled rotation, the corank-one outcome law and the projection test. Exact integrations and finite controls complement the general proof. [Results](conditional.json) describe new checks during recovery. The script does not execute the old adaptive software.
