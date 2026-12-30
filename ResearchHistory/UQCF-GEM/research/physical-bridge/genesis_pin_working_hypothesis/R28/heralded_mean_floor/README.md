# Sharp receiver floor from the success-weighted mean alone

**F16/Q02-R28-HERALDED-MEAN-FLOOR · proposed conditional finite-dimensional quantum result.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/19f104f94ce18b9c2442f14ad8cdf5f36a650558/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/heralded_mean_floor/SCOPE.md). The independently reproduced [full four-preparation criterion](https://github.com/proteinfoldingengine/WetLabEngine/blob/d4a4ea7648a9dd4008dd90950b2efb0e2f010f51/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/heralded_meter/README.md) retains the phase-odd difference and four success rates. Here only a success-weighted mean and two basis rows are retained.

## Statement

Supply one common quantum success operation on the qubit, the basis and two balanced antipodal probes, and a source binary basis readout and a receiver Hermitian contraction Y on separate output factors. Let e and f be the source-error probabilities conditioned on success for basis inputs 0 and 1, and let s0,s1 > 0 be their success rates. Set r=s0/(s0+s1), w=min(r,1−r), G=|1−e−f|. If K+, K− are successful parity means of Z⊗Y and s+, s− are the corresponding success probabilities, use K=(s+K+ + s−K−)/(s0+s1), with a zero-rate term interpreted as zero unnormalized contribution. Use the same instrument and attempted-trial normalization for all contributions. The sharp lower bound on the trace distance of the normalized successful basis receiver states is

    d* = max(0, G − (1−|K|)/(2w)).

Equivalently the largest |K| compatible with any specified trace-distance cap d∈[0,1] is 1−2w max(0,G−d). Every |K| at or below this value is possible. This is a projected data problem: the separately resolved phase-odd data are neither assumed zero nor certified by this formula.

## Proof

Linearity and the equal sums of the two input pairs give s+ + s− = s0 + s1 and K=r k0 + (1−r) k1, with k0,k1 the parity means for normalized successful basis outputs. For each basis input i, write x_i for the receiver mean and z_i for the source readout mean. Then z_0=1−2e and z_1=2f−1. Treat the receiver contraction as the binary measurement with positive effects (I±Y)/2 for this calculation. The source and receiver outcomes Z,Y take signs. The parity is 1−2 times the probability that the signs disagree. This disagreement probability is at least |x_i−z_i|/2, with equality when the two sign distributions are coupled with their same-sign probabilities as large as possible. Thus k_i≤1−|x_i−z_i|, with equality at each allowed x_i. The geometric constraint from trace distance Δ is |x_0−x_1|≤2Δ. Consequently

    r |x_0−z_0| + (1−r)|x_1−z_1| ≥ w max(0, |z_0−z_1|−2Δ).

For a cap d, hold the more heavily weighted mean at its target z_i. Move the more lightly weighted one toward it by max(0, |z_0−z_1|−2d). This stays in [−1,1], attains the triangle inequality and varies the receiver means by at most 2d. Choose the corresponding best parity couplings. A flip of the receiver signs works for negative parity, with the same distance. To reduce the magnitude to any prescribed value in the envelope, stochastically flip its binary receiver outcome with probability between 0 and 1/2, which decreases the receiver distance and preserves the two source errors. More specifically, for d*>0 the construction at d=d* gives the required parity exactly, and for d*=0 the above flip attains all required absolute parities without changing the zero distance.

These tables extend to one quantum instrument: for each orthogonal basis ket i send amplitudes with probabilities s_i P_i(k,y) into |success,k,y,i⟩ and probability 1−s_i into |failure,0,+,i⟩. These output kets have source, receiver and retained outcome/input labels. Column norms are one and their tagged supports are orthogonal, so the full map is an isometry on all superpositions, preserving global information in its complete output. The basis receiver states are binary diagonal, hence their trace distance is exactly half their mean gap. The reduced effect model is diagonal in the input basis and gives back the weighted summary by linearity. This realization supplies the missing phase-odd data as zero; it cannot be used to certify any other separately observed odd data. Equality certifies the reduced summary only.

## Interval certificate

Let the five scalars (s0,s1,e,f,K) range independently in closed, nonempty physical intervals, with both success intervals bounded away from zero. The exact worst-case trace-distance floor uses:

- G_min = dist(1, [e_lo+f_lo, e_hi+f_hi]).
- K_min = dist(0, [K_lo,K_hi]).
- w_min = min(s0_lo/(s0_lo+s1_hi), s1_lo/(s1_lo+s0_hi)).

Substitute G_min, K_min and w_min into the displayed formula. Monotonicity in each input proves the lower bound; the independent endpoints (or interval crossing points) and the attaining model prove sharpness. If K's interval is computed from a raw count ratio sharing the success data, the crossed box is a safe enclosure provided it has joint coverage. Dependence may improve the bound. These are deterministic interval propagation rules. Obtain a defensible joint region for the actual finite-sample data separately.

With success intervals [0.72,0.76], [0.24,0.28], errors [0,0.10] and [0,0.05], and weighted parity [0.70,0.80], the floor is 9/40. The endpoint has s0=19/25, s1=6/25, e=1/10, f=1/20, K=7/10. Conditional joint probabilities in source-then-meter sign order (++,+−,−+,−−) are (9/10,0,0,1/10) and (1/20,0,25/40,13/40). In the balanced case and e+f≤1, the formula simplifies to max(0,|K|−e−f). At e=f=0, the reconstructed perfect-retention inequality is max(0,(|K|−|s0−s1|/(s0+s1))/(1−|s0−s1|/(s0+s1))).

## Controls, assumptions and remaining test

The silent case at e=f=0, s0=3/4, s1=1/4 and K=1/2 remains attainable, while K=3/4 at the same trial rates requires distance 1/2. A zero floor permits silence and does not force it. Identity with an idle receiver and trivial parity yields zero. Global-only routing is not excluded unless the observed summaries clear the threshold for the designated receiver. Source-label exchange and receiver-outcome exchange preserve the symmetric bound; retaining a numerical orientation of an individual row is unnecessary. Source error includes errors over 1/2; the absolute value is required by the all-reversed orientation case.

Run `python3 -B verify.py` using the standard library. Two exact executions matched [REPLAY.txt](REPLAY.txt), SHA-256 `6d3cef630b8410cd9ceff64b13861a93ff8f2b90d29d8055d6200396da70cbf8`. The enumerator covers every row table at each prospective count total and reconstructs the envelope without the analytic expression. The failing first run [log](RED_FIRST.txt) and [script](RED_FIRST_VERIFY.py) preserve an author arithmetic error in the example's second probability row. Correcting that row left the already passing envelope checks and the stated bound unchanged.

No empirical occurrence is presumed or demonstrated. The input basis, instrument, flags, source/receiver identification and measured data are supplied, and the proof exploits standard quantum linearity and binary probabilities. The supplied calibration can certify a receiver consequence within a known occurrence. An observed tuple below the claimed unavoidable bound or an unattainable envelope point would refute the theorem. The next empirical test still requires matched attempted-trial denominators and joint counts at one existing setting. No independent review is claimed in this frozen packet.
