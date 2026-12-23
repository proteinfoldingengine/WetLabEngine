# When does another record help?

[Independent review and limits](GROK_REVIEW.md) · [Decisions by source](review-status.json) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7978125726)

**Nine recovered studies from the stopped receiver.** A third occupied record restores a small guaranteed distinction if the change between successive phase increments is bounded below 120°. If the permitted change reaches 120°, even an arbitrarily long collection of aligned earlier records can fail. This is a conditional mathematical result for the model described below.

[Challenge for independent review](challenge.md) · [Pinned texts](sources.json) · [Program manifest](manifest.json) · [Two-run results](replay.json)

## The original evidence

**[2937 · Changing the phases without changing the recorded outcomes](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_phase_alignment/README.md)** A 120° slip can make settlement and continuation indistinguishable to a reader with no calibrated common basis. Resolving trusted labels asks a different question.

**[3146 · When the final record can move freely](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/two_record_frame_drift/README.md)** Allowing a general change of the final ray by 30° can erase the two-record guarantee. This is a bound on a ray angle. The 120° comparison uses a relative phase on two tags.

**[3000 · Settlement from label equality](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/resolved_label_history/README.md)** Seeing three distinct labels rules out continuation in the quiet model. At three writes this certifies settlement with probability 1/32 per initial x on fully occupied paths, or 7/32 when vacuum suffixes also count.

**[2995 · When first-use calibration stops predicting later calls](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/renewal_calibration/README.md)** A direction unoccupied before the first contact gains weight 7/348. Even preserving the global hit effect can leave later first-hit probabilities undetermined.

**[2996 · An invisible phase sign](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/renewal_phase_sign/README.md)** A law and its complex conjugate give the same resolved word probabilities on the stated input support. A coherent first record and a later label can distinguish them jointly.

**[2938 · Using a record before discarding it](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/record_return_phase/README.md)** A supplied operation mixing four miss labels, followed by a joint correction, changes the later hit rate without a separate first-record readout. Dephasing first removes the contrast.

**[2992 · A relative sign without an exposed label](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/relational_renewal_phase/README.md)** An earlier signed contact leaves a phase reference on the surviving pair. The next sign can change a later click even when the individual sign distributions agree.

**[3175 · A weak outcome converts an earlier correlation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/weak_event_phase_transfer/README.md)** A resolved weak event converts a real joint correlation into a conditional phase-sensitive signal. An unread average cancels that signal.

**[3137 · What a physical token delivers](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/token_orientation_delivery/README.md)** Reversing the token association preserves both marginals before the exchange. The following ordinary receiver misses the difference. A further weak read on the pointer can detect it.


## Deductions during recovery

These calculations were developed after reading the originals. They are exploratory extensions, separate from historical authorship and review.

1. **[Three occupied records](three.md).** With a constant unknown phase increment during each run, a joint comparison guarantees about 52.731% accuracy with equal conditional priors. If both alternatives share the same increment, the optimum is 515/976. The all-occupied sector occurs with probability 1/4 per initial x. A positive worst-case advantage does not ensure an error-free answer.
2. **[How much change is tolerable?](drift.md)** For three or more occupied records, the last two increments can differ by as much as a fixed bound strictly below 120°. The proof gives a positive guarantee and a matching impossibility threshold. The bound on accuracy away from that threshold is sufficient. The [aligned-prefix control](final_slip.md) shows why adding more records alone can fail.
3. **[Which phase reaches a click?](sign.md)** Exact arithmetic recovers the third-hit law, the best two-read contrast and the coefficients transferring a relative sign into a later probability. These signed laws agree on the specified word frequencies. Batch 46 imposed a stronger equality on entire resolved branch maps.
4. **[What does the token read establish?](orientation47.md)** The original four-depth null for the calibrated repeat extends to every finite resolved word. The pointer-only read still responds when the input pair is replaced by the product of its marginals. The earlier correlation-dependent read then goes silent.

The connection to the hypothesis is precise. Availability can depend on a relation between successive records, even if an absolute phase is unknown. The experiments supply the record access, contact schedule and readout. They leave open whether the physical system provides that relation or starts the next contact.

## Reproduce

Use Python 3.12 with NumPy 2.3.5 and SymPy 1.14.0. Set BRIDGE to the [physical-bridge directory at the pinned revision](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge). The first command verifies the nine texts, 21 scripts including dependencies, and nine original JSON outputs. Two fresh runs matched the frozen bytes with 5,265 reported checks per pass. The strict switch can be omitted for a structural comparison with absolute floating tolerance 10⁻¹².

```bash
export OPENBLAS_NUM_THREADS=1
python -B check_stock47.py "$BRIDGE" --strict-bytes
python -B check_three.py "$BRIDGE"
python -B check_drift.py
python -B final_slip.py
python -B orientation47.py
python -B stock_control47.py "$BRIDGE"
python -B sign47.py
```

The [three-record tests](three.json) use 57 symbolic checks and 816 comparisons against the original writer. The [drift checks](drift.json) test the exact bound and 4,116 phase settings. The remaining outputs cover [aligned prefixes](final_slip.json), [orientation](orientation47.json), [complex controls](stock_control47.json) and [signed calls](sign47.json). The universal claims depend on the proofs.

The [provisional count](provisional-screening.json) records the state before either review. The [screening receipt](status.json) follows the Batch 46 decisions.
