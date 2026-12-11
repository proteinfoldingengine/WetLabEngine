# Exact receiver and masking controls

## Result

The prospective quantum panel passed **75 exact matrix checks and three original source-identity checks, 78 checks in total**, after publication and readback of the prospective contract at commit `4d51835b3b789c8746f3453617562a76365f9dd5`. It identifies which comparisons can hold the declared receiver fixed. It does **not** find a native producer that binds an accepted occurrence to a consumer or adopts that consumer's output. Native binding remains **NOT_DERIVED**.

The declared receiver is the carrier subsystem C. Its complete density matrix is held fixed under the two masking interventions. The record subsystem R is reported separately; record dephasing changes its marginal, while the product-marginal intervention preserves it. Neither intervention is an original producer-to-consumer handoff.

The two main conclusions are complementary:

- Changing only the logical input H of an intact, fixed writer cannot change its joint output while preserving the complete carrier marginal.
- A supplied operation on the record can change that joint state while preserving the carrier. A valid such operation may create a conditional response, remain quiet, or leave the intact writer image. Consequently, one cannot assume that masking a relation removes a response.

## Fixed writer and a complete receiver

The original implementation stacks the three coordinate-plane Kraus matrices. In its actual record-first ordering,

\[
V|j\rangle=r_j\otimes|j\rangle,\qquad
r_j=\frac1{\sqrt2}\sum_{i\ne j}|i\rangle.
\]

The vectors have inner product 1 on the diagonal and 1/2 otherwise. For any Hermitian input H,

\[
Y(H)=VHV^\dagger,
\qquad
\rho_C(H)=\operatorname{Tr}_R Y(H)
=\frac{H+\operatorname{diag}H}{2}.
\]

The diagonal of the carrier equals the diagonal of H; each off-diagonal entry is halved. Therefore

\[
H=2\rho_C-\operatorname{diag}\rho_C.
\]

This proves injectivity and fixes the joint intact output uniquely from the complete carrier marginal when V is fixed. The executable checks both identities on all nine elements of a Hermitian matrix basis. By linearity, the general identity does not depend on a sampled set of density matrices.

This statement is restricted to the intact image of this one V. It does not cover changed writers, record postprocessing, or a receiver whose permitted observables are only a proper subset of the full carrier algebra. It is not a theorem that arbitrary joint states with the same marginal must be equal.

## Matching populations is weaker than matching the receiver

The two fixed logical inputs are

\[
H_0=I_3/3,\qquad H_1=J_3/3,
\]

where J has every entry equal to one. Their carrier outputs are

\[
\rho_{C,0}=I_3/3,\qquad
\rho_{C,1}=(I_3+J_3)/6.
\]

Both have populations 1/3 and the same record marginal. Both yield probability 1/3 for every original coordinate event with Kraus operator \(K_i=P_i/\sqrt2\). Nevertheless, their complete carrier states differ:

\[
\|\rho_{C,1}-\rho_{C,0}\|_2^2=1/6.
\]

An H-only comparison based only on populations or those event probabilities would hide this local coherence difference. It cannot be reported as a comparison with the complete receiver held fixed.

## The two masks have different admissibility

Let Q be the six-dimensional exclusion projector, supported on coordinates \(|i\rangle_R|j\rangle_C\) with \(i\ne j\). Both intact writer states are supported in Q. Let \(S=VV^\dagger\), and retain the complete supplied channel

\[
C_S(X)=SXS+(I-S)X(I-S).
\]

Both outcomes are included. Every intact writer state is fixed by this channel.

| Input and declared intervention | Complete carrier unchanged? | Record marginal unchanged? | Probability outside Q | Intact writer image? | \(\|C_S(X)-X\|_2^2\) |
| --- | --- | --- | ---: | --- | ---: |
| H0, record dephasing | Yes | No | 0 | No | 0 |
| H1, record dephasing | Yes | No | 0 | No | 1/12 |
| H0, product of marginals | Yes | Yes | 1/3 | No | 1/27 |
| H1, product of marginals | Yes | Yes | 1/3 | No | 35/432 |

All four masked states are positive and normalized. All preserve the original coordinate-event probabilities 1/3. The last two are nevertheless rejected as masks within Q: equality of receiver state and event probabilities does not repair their forbidden matching-coordinate support. Their conditional channel responses are retained as adverse controls, not counted as valid Q-domain evidence.

### Record dephasing

The declared operation is

\[
\Delta_R(X)=\sum_i (|i\rangle\langle i|\otimes I)
X(|i\rangle\langle i|\otimes I).
\]

It preserves Q and the complete carrier marginal. For both test inputs it changes the record marginal by squared Hilbert–Schmidt distance 1/6. It therefore is not a comparison with both marginals fixed.

For H0, the result is \(Q/6\), which commutes with S and stays quiet under \(C_S\). It is outside the intact writer image even though it remains quiet. Thus “outside the writer image” is not equivalent to “activates this channel.”

For H1, the result is still a valid Q-supported state with the same complete carrier as its intact predecessor. It has a nonzero response under the supplied channel, with squared norm 1/12. The intact predecessor had zero response. In this arm, masking **creates** the conditional response. This is the opposite of treating every mask as an erasure that must suppress an effect.

These statements do not assert a measured native readout. The norm is an exact diagnostic of the computed state change. Nor does this calculation supply the absent native call of the channel.

### Product of marginals

The second declared intervention replaces a joint state by \(\rho_R\otimes\rho_C\). Both uniform-population test inputs have record and carrier diagonal entries 1/3. Their product therefore assigns probability

\[
\sum_i (\rho_R)_{ii}(\rho_C)_{ii}=3(1/3)^2=1/3
\]

to the forbidden matching coordinates. Preserving both marginals and the accepted carrier-event probabilities is insufficient to preserve the original joint domain.

## What is and is not inherited

The matrices V and the sharp-face family are defined in the pinned original source. This checker uses an exact transcription of those definitions and verifies the original Git blob identities. It does not import or execute the archived scientific modules. It does not attach an operator, reader, callback or successor state to their returns.

The original `phase_gauge` constructs a new Kraus tuple from one caller-supplied phase per record branch. Varying those phases can preserve the carrier while changing the joint writer relation, but that constructor does not derive its phase tuple from an earlier accepted event. The existing static source audit did not find an eligible original call chain that establishes that relation and adopts a further state-changing response. The present finite controls do not expand that bounded source conclusion into an absence theorem.

The next eligible positive candidate still needs an original producer of the retained relation, an original consumer that reads it, and an original adoption of the output under the declared occurrence. A supplied mask and supplied sharp channel are diagnostic controls, not that missing chain.

## Reproduction and evidence

Run from this directory:

```sh
python check_receiver_controls.py
```

The dependency is SymPy 1.14.0. The script checks the three original source identities, uses exact matrices, and writes `RECEIVER_CONTROLS_RESULT.json`. That result includes all check names, both logical inputs, intact states, both masks, spectra, guard outputs, partial traces, admissibility and the source scope. `receiver_controls.log` records the successful first execution. No failed scientific execution was discarded.

The independent checker is separately authored. The combined packet records its comparison; this primary report does not imply external Gemini/Grok acceptance, full inherited-stack CI, integration, merge or post-merge certification.

Primary source definitions:

- [Original record writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py)
- [Original sharp-face constructor](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py)
- [Original branch-phase constructor](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/writer_gauge.py)
