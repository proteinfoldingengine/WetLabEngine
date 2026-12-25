# Exact phase-odd constraints for antipodal receiver calibration

**F16/Q02-R28-PHASE-ODD-METER · conditional exact finite quantum mechanics.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/a2a9e549883f341f4e533f4e58a6e673e17a86e2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/phase_odd_meter/SCOPE.md). Dependency: [§4.36.4 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ca7457d1a7fc61732a268b80edac55ede3e0530/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/antipodal_meter_certificate/README.md) and [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8061043560). It constrains the mean and leaves the difference of the probe correlations open.

## Exact scalar feasibility

Use one CPTP channel for both basis preparations and both equal-weight antipodal probes, a common calibrated source qubit and receiver contraction Y. If postselection is used, require one normalized channel on these inputs. Define e,f as the basis output error probabilities, D as the signed basis receiver expectation difference divided by two, M as the mean of the two Z_S⊗Y correlations, and L as half their difference. Absorb the probe phase into the input basis. Use source outcome k∈{0,1}, receiver outcome y∈{+1,−1}, and parity h=(-1)^k y. Define masses p=(1−e,e) and q=(f,1−f) for the two basis inputs, indexed by k. Choose unnormalized branch expectations a,b,c,d with |a|≤p0, |b|≤p1, |c|≤q0, |d|≤q1. Require c−b=M−D and a−d=M+D. Let x=(a,b), z=(c,d), and define four pairs of probabilities
```
 P_ky = (p_k + y x_k)/2,   Q_ky = (q_k + y z_k)/2.
 U_h  = sum over (k,y) of parity h of sqrt(P_ky Q_ky).
```
Then (e,f,M,L,D) is feasible **iff** some such diagonal choices satisfy |L|≤2 min(U_+,U_−). This is an exact two-real-variable feasibility test: choose b and a, and eliminate c,d through the two linear constraints. No channel search is needed. For a fixed quadruple e,f,M,L with a nonempty feasible set, minimizing |D| in this test gives the sharp lower bound on receiver trace distance over the stated unrestricted class.

**Necessity.** Pull back the product effects |k⟩⟨k|⊗(I+yY)/2 through the common channel to obtain four positive input effects summing to I. Their diagonal entries are P,Q and their off-diagonals w satisfy |w|≤sqrt(PQ) and sum w=0. The two opposite-phase probes give L=Re sum h w. Therefore the real sums in opposite parity groups cancel, and each has magnitude |L|/2 bounded by its respective U_h.

**Sufficiency and stationarity.** For each parity group choose real off-diagonals proportional to sqrt(PQ) with sum h L/2, using zeros when the denominator vanishes. The four matrices are positive and sum to I. Stacking their square roots with orthogonal environment flags labeled by (k,y) yields an isometry W from the input to a source qubit, binary receiver and environment. Its reduced diagonal classical outputs reproduce the statistics with Y=Z_R. The two reduced receiver states are diagonal, hence their trace distance is |D|. Other channels only establish trace distance ≥|D|. The feasible set is compact. Setting L=0 recovers §4.36.4 exactly. A common phase convention or exchanging probe labels changes no bound. Identity with a constant receiver is quiet. A supplied source-only rotation can have L=24/25 at D=M=0, so a large phase-odd correlation alone cannot certify a receiver record. No physical receiver, interaction, time, or physical initiation follows.

## Strict example where the difference matters

Take e=0, f=1/2, M=L=2/5, hence K+=4/5 and K−=0. The mean-only floor is zero. The input-0 mass on source outcome 1 vanishes. Thus only source outcome 0 contributes to U_h. Here c=2/5−D, and a≥M+D−1/2=D−1/10 from |d|≤1/2. The negative-parity bound implies
```
 4/25 = L² ≤ (1−a)(f−c) ≤ (11/10−D)(1/10+D)
                         = 11/100 + D − D².
```
The first inequality is the determinant bound combined with the complementary parity sum. The second uses f−c≥0. Therefore D≥1/2−1/√5 (>0). At this smaller root choose a=D−1/10, b=0, c=2/5−D, d=−1/2, and w_{0,+}=1/5, w_{0,−}=−1/5, with all other w=0. The negative effect has zero determinant. The positive effect's determinant is (81/100−D²)/4−1/25≥0 because 0<D<1/10. This gives an attained trace-distance floor of 1/2−1/√5. At D=0 even the most favorable allowed a makes the required negative determinant −1/80. The floor for the same e,f,M at L=0 is attained at D=0.

## Reproduction and interpretation

Run `python3 -B verify.py` with SymPy 1.14.0. Two successful runs matched [REPLAY.txt](REPLAY.txt), SHA-256 `d9c26ad3ecfde3318ad0b5f7dee4ad02508bf7002fa239de6857a51270b51be4`. The checker builds explicit Cholesky flags and contracts outputs. The first replay failed the unsimplified matrix-equality assertion. Simplifying that residual alone reproduces the expected output. Conversion to exact rational zeros was precautionary. The retained first script and failure are preserved. [Correction and exact review](https://github.com/proteinfoldingengine/WetLabEngine/blob/f22a290472892cf5131866a546330813712d9d5a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/phase_odd_meter/INDEPENDENT_REVIEW.md). These checks are author verification, separate from independent review. An admissible channel outside the inequalities or a feasible tuple with no realizing dilation would falsify the theorem.

The matched readings constrain receiver capacity even though the mean can conceal it. The phase-odd correlation can also be a source-only effect, so the joint constraints matter. This is a conditional finite model with a supplied apparatus description and no observed physical occurrence. Next: independently calibrate the same physical input/output channel and success probability across the four preparations, then test whether its phase-sensitive data improve the measured lower bound.
