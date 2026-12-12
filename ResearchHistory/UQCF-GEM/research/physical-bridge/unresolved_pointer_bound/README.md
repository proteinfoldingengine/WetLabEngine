# Unresolved first-event pointer: exact limit of subsequent system-only conditioning

Status: GPT-only bounded theorem and original-source replay. Native bridge NOT_DERIVED. No Gemini, new external review, CI or physical experiment.

## Motivation and source

Continues [PR325](https://github.com/proteinfoldingengine/WetLabEngine/pull/325), which retains a selected first-outcome pointer through complete system reconvergence. It supplies the first pointer's selection, availability and later association. Here leave that pointer coherent and unresolved. Can later operations restricted to the system produce a definite original-basis pointer label without another pointer selection?

Original weak_ray.py and record_dilation.py from archive 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, blobs 1fb8d150a2e1373a094346dcceb8886e7b37ae65 and 2b722dc944b0c36361265fcdc6e37bc2d841067b, imported and executed unchanged. The finite orthogonal instrument, pointer Hilbert factor, Kraus stacking, and original label basis remain supplied diagnostic resources, not a native occurrence writer or physical subsystem derivation. The diagnostic initial system state is I/d.

## Exact bound

Let d>=2, 0<eta<1, and Q_j be a complete orthogonal rank-one resolution of I on the system. Define a=sqrt(1+(d-1)eta), b=sqrt(1-eta), and the finite normalized weak Kraus operators K_i=(a Q_i+b(I-Q_i))/sqrt(d). The original Kraus-stacking isometry maps a system eigenvector of Q_j to v_j tensor that same eigenvector, with pointer vector

    v_j = [b*ones + (a-b)*e_j]/sqrt(d).

The original unresolved joint state for I/d is therefore

    J = (1/d) sum_j |v_j><v_j| tensor Q_j.

Each v_j is normalized. Consider any subsequent completely positive trace-nonincreasing selected operation on the system alone with nonzero success effect E, 0<=E<=I. This includes an entire finite adaptive branch, or a coarse selected outcome with multiple Kraus amplitudes. The normalized pointer conditional on that branch is

    R_E = sum_j w_j |v_j><v_j|,
    w_j = Tr(E Q_j)/Tr(E).

For the original pointer-label read, its probability is exactly

    p(i|E) = (1-eta)/d + eta * Tr(E Q_i)/Tr(E).

Consequently all labels remain possible:

    (1-eta)/d <= p(i|E) <= [1+(d-1)eta]/d < 1.

This bound is sharp: a subsequent filter with E=Q_i attains the upper bound. It prepares the pure pointer v_i, not the exact original label e_i. Even postselecting arbitrarily many subsequent system-only weak events cannot exceed the ceiling. For a finite word of invertible weak amplitudes, E is positive definite and all bounds are strict. The theorem concerns the hypothetical original-basis pointer measurement distribution; it does NOT assert that an unresolved first label already occurred. It does not exclude a separate actual pointer measurement, joint operations, a different instrument, a different initial preparation, or another native record architecture.

Unselected trace-preserving operations on the system leave the pointer marginal unchanged. This follows by tracing the system and using completeness of the Kraus operators. Thus neither a deterministic system-only operation nor arbitrarily favorable conditioning can substitute for a definite original pointer selection within this model.

## Actual execution

The audit uses original W.projector, W.kraus, D.isometry_from_kraus, D.pointer_state, D.pointer_probabilities, D.fourier_matrix; the system-only action on the joint state is an explicit diagnostic tensor adapter, not an existing inherited caller. For dimensions 2..6, four common frames, three strengths (1/8,1/2,7/8), and symmetric input I/d:
- 60 original isometries and initial joint-state decompositions;
- 240 sharp-effect bound attainments;
- 960 arbitrary complex rank-varying filter tests;
- 7,200 subsequent selected words of lengths 1..4, using two original basis-ray Kraus operators and one extra noncommuting ray;
- 60 unselected continuation checks;
- 7 additional focused qutrit conditioning checks.

All 8,407 conditional effect checks pass; maximum numerical residual 1.802290226558236e-15. Finite adaptive multiple-Kraus generality follows from the analytical effect proof, not an enumeration of all instruments. These are supplied mathematical test operations, not sampled events or proof of recurrence.

In d=3 at eta=1/2, n repetitions of the selected system outcome 0 give

    p(0|n) = 1/6 + (1/2) * 4^n/(4^n+2).

The purity tends to one, while p(0|n) tends only to 2/3. In the sharp-effect limit, the original Fourier-basis reader returns probabilities (8/9,1/18,1/18). This confirms that purity is not the original-label actuality criterion. Neither read basis is derived physically.

## Disposition

Derived in the stated supplied record model: a precise, attained ceiling on original-label certainty for every nonzero system-only selected continuation. Ruled out: interpreting later conditioning, even perfect pointer purification, as retroactively selecting the original event in this basis. Prior selected-pointer result remains valid as a conditional construction; this audit does not erase a pointer already selected in PR325. A genuine event-owned record writer and reader, the native association, a distinct physical receiver, and original fixed active/quiet controls remain open.

Next: seek an inherited operation that creates an actual consequential distinction on a continuing relational object, not one that postselects an unresolved label into apparent history. Do not add a pointer measurement, control wire, outcome register or basis as a new physical mechanism. No claim that exact full-history labels are necessary for all future interaction.

Reproduce with python audit.py (NumPy). All remote blobs read back and matched the executed files: audit.py 30987fa95ac803f37f3997647210148ed4760093, result.json 595e39c0b4d89708fac615c599eed07fc497f1f0, original dependencies as above. No Gemini or independent review. Native bridge NOT_DERIVED.
