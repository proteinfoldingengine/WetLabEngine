# Exact receiver calibration with unequal heralding success

**F16/Q02-R28-HERALDED-METER · conditional finite quantum mechanics.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/ea0af893253f1415ecdbaa32bb400495b076fb00/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/heralded_meter/SCOPE.md). This extends [§4.36.5](https://github.com/proteinfoldingengine/WetLabEngine/blob/ba60b818959021c17a48b7cab6ff044991190e11/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/phase_odd_meter/README.md), independently reproduced in [8062331607](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8062331607).

## Conditions and exact criterion

Supply one trace-nonincreasing completely positive success operation at one instrument setting, a source qubit with fixed basis, an observed receiver contraction Y, and inputs 0,1,+,−. The two probes are balanced and antipodal, expressed in their common real input plane. Let s0,s1,s+,s−∈(0,1] be the success rates for those inputs, e,f∈[0,1] be successful source basis-error probabilities, and K+,K−∈[−1,1] be the successful Z_S⊗Y expectations. Define
```
 T = (s+−s−)/2,  M = (s+ K+ + s− K−)/2,  L = (s+ K+ − s− K−)/2.
```
Let D be half the signed receiver expectation difference *between the two normalized successful basis outputs*. Put p=(s0(1−e),s0 e), q=(s1 f,s1(1−f)). Choose branch expectations a,b,c,d bounded in modulus by p0,p1,q0,q1 respectively and satisfying
```
 a−b+c−d = 2 M,   (a+b)/s0 − (c+d)/s1 = 2 D.
```
For source outcome k and receiver outcome y∈{±1}, set P_ky=(p_k+y x_k)/2 and Q_ky=(q_k+y z_k)/2 with x=(a,b), z=(c,d). Let U_h be the sum of sqrt(P_ky Q_ky) over h=(-1)^k y. The reported tuple with D is feasible if and only if, for some such branch choices,
```
 s+ + s− = s0 + s1,
 |T + L| ≤ 2 U_+,  |T − L| ≤ 2 U_−,
 T² ≤ (1−s0)(1−s1).
```
The diagonal search has two real variables: choose a,b, then solve the two linear equations for c,d (s1>0). A nonempty feasible set gives the sharp floor on the trace distance of the normalized successful basis receiver states, by minimizing |D|. The minimizing set is compact. Global information is preserved in the realizing full isometry, including its failure and discarded registers. No such preservation is inferred for the detected outputs alone.

**Necessity.** Pull back the four commuting source/meter product effects on the successful output through the instrument. Their diagonal entries are P,Q. Their real off-diagonals sum to T, and their parity-weighted real sum is L. Therefore the two sign-class sums are (T+L)/2 and (T−L)/2. Effect positivity bounds the terms by sqrt(PQ). The complementary failure effect has diagonal 1−s0,1−s1 and real off-diagonal −T, giving the last bound. The imaginary parts can only tighten the separate determinant limits, so no assumption about them is needed.

**Sufficiency.** Allocate each real sign-class sum proportionally to sqrt(PQ) inside that class, using zero when its capacity is zero. The four effects are then positive. Add the single real failure effect with the stated diagonals and off-diagonal −T; the five positive effects sum to I. Stack their square roots with orthogonal outcome flags to obtain an isometry. Record each successful (k,y) as a source basis state and binary receiver basis state. Label failure separately. The two successful receiver marginals are diagonal, so their trace distance is |D|. For other realizations trace distance is at least the observed |D| by contraction. The construction certifies the exact observable-data region, even for a physical instrument with an unobserved imaginary success component.

## Denominators decide the inference

A diagonal filter with success probabilities (s0,s1)=(3/4,1/4) and constant receiver has e=f=0, s+=s−=1/2 and K+=K−=1/2, but D=0. A second realization with all four success probabilities 1/2 and the same reported conditional errors and correlations forces and attains D=1/2 by the prior theorem. Omitting success denominators makes the two conclusions indistinguishable. Conversely unequal success does not imply silence: for the first success probabilities and e=f=0, K+=K−=1 saturates the signed branch bounds and forces D=1. The other controls include identity, probe reversal when T≠0, and a rejected tuple with all four success rates between zero and one but negative failure determinant −1/64.

If all four success rates coincide, division by their common value recovers the §4.36.5 feasibility region for these sampled data. Four equal rates do not establish true success constancy on the full Bloch sphere: a purely imaginary off-diagonal success term can survive. An additional quadrature supplies that separate test. This distinction avoids imposing full-sphere normalization for the restricted observable-data question.

## Empirical boundary

Pryde et al. explicitly discuss input-dependent success in the strong optical arrangement, ideal balancing attenuation in the weak arrangement, and coincidence-based characterization. The final article's Table I concerns the strong measurements, while Fig. 2(c) shows weak-setting proxies. The inspected article does not give the matched success denominators, both opposite-phase correlations and both conditional basis-error rates for one weak setting needed for the present criterion. Detector coincidence rates and modeled attenuation cannot substitute for preparation-specific attempted-trial denominators. The method gives a test for the reported apparatus if matched raw data become available. No new experiment or initiation is inferred. [Publisher version](https://doi.org/10.1103/PhysRevLett.92.190402) · [author-hosted final PDF](https://quantum.info/andrew/publications/2004/ndqnd.pdf).

Run `python3 -B verify.py` with SymPy 1.14.0. Two exact direct isometry/flag contractions matched [REPLAY.txt](REPLAY.txt), SHA-256 `81e8aacf3df0439e8e51abfd96041781ae7336baf831aa9ae4cb0e3352ba3706`. No independent verdict is claimed in this frozen packet. Falsifier: a valid same-instrument tuple outside the region or a passing tuple that cannot be realized with the stated dilation. Next: obtain matched weak-setting preparation totals and successful source/meter outcome counts for the four inputs and test the resulting region with uncertainty intervals.
