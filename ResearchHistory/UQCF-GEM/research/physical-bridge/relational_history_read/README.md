# Earlier event direction as a conditional relational readout

**Status:** GPT-only exploratory mathematical analysis with unchanged original source execution. Native bridge NOT_DERIVED. No Gemini, new independent review, CI, physical experiment or merge.

## Question and source

Continues [PR322](https://github.com/proteinfoldingengine/WetLabEngine/pull/322): can its retained quantum distinction itself provide an operational reference, instead of importing a coordinate axis? Credit the earlier event-geometry and branch-order work. Reviewed latest Part 2 discussion through 7659692024; no later comment was present at the start of this audit. The related [authentic intermediate reference result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7659467161) conditionally recovers a unit-band reference from an actual passage but does not derive custody of the passage. The present quantum test addresses the analogous distinction between deriving a reference mathematically and having an existing live reader of that reference.

Original immutable source 33710b92f7d89e6bdc73c31d49f0fe50c6010c38:
- genesis_covariant_actualization/branch_order.py, Git blob 6f089b7ff2e64a78abed41bf78af42c6307a8f82.
- genesis_covariant_actualization/event_geometry.py, Git blob c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f.
Both original files were recovered, hash-verified, imported and actually executed. The original branch_update and overlap functions were used. This is not a claim that an original caller already composes them or retains the past projector.

## 1. Matched earlier occurrence references

Use the same qutrit and selected history words as PR322: (0,1,2,1,0) and (0,1,0,2,0). The original loss rays are n0=e0, n1=(e0+e1)/sqrt(2), n2=(e0+e1+e2)/sqrt(3), Qj=|nj><nj|, Pj=I-Qj. Both histories have the same initial pin I/3, common prefix (0,1), common final plane P0, and unweighted branch weight 25/108. They give normalized active-plane states A=diag(9/25,16/25) and B=[[8/25,-2/5],[-2/5,17/25]]. Both are full rank on P0. The complete states differ. The source histories are possible selected words supplied for the test, not physically sampled or derived. The Q2 occurrence lies outside their common prefix; no claim that it occurred at the same position in both.

For the existing covariant corank-one qutrit law, the next loss-ray density is 3/2 times (1-Tr(Q rho)) with respect to normalized complex Haar ray measure. Let R be an available rank-one earlier-event reference and t=Tr(R Q), precisely the inherited event_geometry.overlap of the reference ray and the next ray. Put alpha=Tr(R rho). No fitted coordinate axis or optimized eigendirection is chosen.

## 2. Exact relational law

Under the unweighted Haar measure t has Beta(1,2) density 2(1-t). Conditional on t, the average ray projector is t R + (1-t)(I-R)/2, by the stabilizer symmetry of R. Hence the marginal next-event density of the relational overlap is

    f_alpha(t) = (3/2)(1-t)[(1+alpha)+(1-3alpha)t],  0 <= t <= 1.

This is normalized. Its mean is (3-alpha)/8, and Pr(t>1/3)=14/27 - (2/9) alpha. For two input states the density difference is (3/2)(alpha_A-alpha_B)(1-t)(1-3t), whose sign changes once at t=1/3. Integrating its absolute value and halving gives exact TV = (2/9)|alpha_A-alpha_B|. Thus the threshold statistic at 1/3 attains the total variation of the overlap marginal, without tuning the threshold to the history pair.

| Earlier ray | alpha A | alpha B | E[t] A | E[t] B | Pr(t>1/3) A | Pr(t>1/3) B | Marginal TV |
|---|---|---|---|---|---|---|---|
| Q0 | 0 | 0 | 3/8 | 3/8 | 14/27 | 14/27 | 0 |
| Q1 (shared second occurrence) | 9/50 | 4/25 | 141/400 | 71/200 | 323/675 | 326/675 | 1/225 |
| Q2 (present in both histories) | 1/3 | 1/15 | 1/3 | 11/30 | 4/9 | 68/135 | 8/135 |

These are differences of probability distributions (TV), not observed physical signal strengths. Q1 is enough for a nonzero contrast; Q0 alone is not. No new reference direction beyond the old event tuple is used. Nevertheless **access to that actual earlier ray and its association with the continuing operation are supplied**. The original overlap function consumes two explicit projector arguments; no recovered caller was found that natively retains Q1 and invokes this postprocessing after the next actual event. The choice to test all three earlier directions is a diagnostic, not an inherited reference selection rule.

## 3. Executed verification and reference bound

The actual audit applies the original branch_update to the two histories and checks the resulting states. It then integrates the next law using deterministic split Gauss quadrature in Haar ray coordinates. The two independent relative phases are summed over four roots of unity, sufficient to eliminate the off-diagonal terms in the probability density. Four-point quadrature integrates the remaining polynomial in the radial coordinate on each side of 1/3, with four conditional radial nodes. All 3,072 original one-event branch_update calls and corresponding overlap evaluations are compared with the exact law's normalization, mean and tail. The projected weight from branch_update is multiplied by the inherited 3/2 density factor. Quadrature is diagnostic integration, not sampling or autonomous recurrence. In addition, 216 simultaneous-unitary covariance comparisons passed; maximum residual 1.9984014443252818e-15. Original input sources and executed audit are hash-verified.

The complete shared-prefix ray tuple (Q0,Q1) has a stabilizer that preserves span(e0,e1) with one common phase and e2 with an independent phase. Restricted to P0, its twirl removes the off-diagonal coherence. Any subsequent ray-outcome statistic invariant under this stabilizer has the same law on a state and its stabilizer twirl. The two twirled states have trace distance 1/25, and the PR322 whole next named-ray law formula gives TV 1/100 for them. This bounds every one-event statistic using only the shared tuple and invariant under its stabilizer (and is an upper bound, not an achieved stock readout claim). For general arbitrary quantum effects the trace-distance bound is 1/25. Adding Q2 reduces the ray tuple stabilizer to global phases; that mathematical fact does not grant access to the tuple or authorize a measurement.

## 4. State-derived eigenreference is not a native single-copy selector

The two states each have a unique largest eigenvalue and so their principal ray is mathematically well-defined without an external frame. A hypothetical fixed affine operation producing their exact distinct principal projector states must map the equal mixture to the average of the two projectors, which is not a rank-one projector. The explicit Frobenius residual between the mixture's actual principal projector and that average is 0.23668908872170646. Consequently the nonlinear spectral reference map is not a fixed affine quantum channel. More strongly, if an instrument attempts to emit an unambiguous label identifying which of these two unknown full-rank states on the same plane it received, every positive conclusive effect vanishing on one also vanishes on the other: the support is the same. Neither exact nor nonzero unambiguous identification of their distinct eigenreferences follows from a single copy by a fixed instrument. This does not exclude estimation from a supplied ensemble, state-specific control, relational references, or a justified nonstandard physical primitive.

## 5. Disposition

DERIVED conditionally: an actual earlier nonparallel event direction, if retained and available, is sufficient for a covariant statistical readout of part of the consequential distinction in the existing quantum event law. No external spatial axis is needed for this mathematical comparison. The normalized state by itself does not supply an exact operational eigenreference selector in the stated single-copy linear class. The known final support reference is blind to these histories. The positive overlap read is not an inherited live handoff. Selected histories, recurrence, reference access and a separate receiver association remain unearned. No native P1 correspondence or original fixed active/quiet acceptance test is passed or replaced.

Next: search for an original continuing object that already preserves a prior loss ray or equivalent relation as a live operand and an existing consumer that reads it without a separately supplied past-projector argument or new selector. Alternatively prove the obstruction in a precisely stated physically justified class. Require same occurrence, covariance, and the authentic quiet controls. Do not equate knowing the spectral decomposition with acquiring its eigenreference.

## Reproduction

Run python audit.py with NumPy beside the two unchanged original modules. Executed audit Git blob 07c2109b3242bb1e4ea490ea900a5c325d7f1d76; exact local stdout blob dcccdfd622925244638b3dfa36b4e4a957135301. Published audit checked against executed bytes; summary is a compact transcription of that run. Native bridge NOT_DERIVED.
