# Batch 88 · Does quantum overlap rule out doing nothing?

**No.** Take the qubit rays |0⟩ and |+⟩=(|0⟩+|1⟩)/√2. Their squared overlap is 1/2. The same pair, with every relation intact and no event, satisfies those data. Even when expressed as a channel, identity preserves both states. Nonorthogonality restricts what any common readable output could say. It does not produce an output.

## Two recovered checks

[1910 · Availability](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/AVAILABILITY.md) rules out a perfectly readable constituent flag on the displayed nonorthogonal cross-group preparations under one deterministic channel. [1960 · Local access](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/LOCAL_ACCESS.md) separates a protected global encoding from access at a fixed physical pointer. We use only those distinctions. Neither gives a measurement event. For background on inconclusive outcomes see [Herzog and Bergou, Physical Review A 70, 022302](https://doi.org/10.1103/PhysRevA.70.022302). No novelty claim is made for state discrimination.

## A universal restriction, without choosing an instrument

Take finite-dimensional density operators ρ and σ. Nonorthogonality means Tr(ρσ)>0, not necessarily a nonzero intersection of the support subspaces. Every common finite complete measurement has at least one outcome with positive probability on both. Otherwise sum the effects of all outcomes possible for ρ. This effect equals identity on the support of ρ and annihilates the support of σ, which forces orthogonality. Here zero expectation of a positive operator on a state means it annihilates that state's support, by the spectral decomposition. Conversely orthogonal supports allow perfect separation by projection. Include all failure outcomes. A side label identifying the input would change the hypothesis.

This quantifies over possible tests. It specifies none and asserts no occurrence. In particular, preserving two nonorthogonal quantum states is different from writing two perfectly readable classical names.

## Exact conditional test for the Batch 87 setting

Now **supply** the [Batch 87](../batch87/README.md) finite family of rooted views, their encoding ρ_X and the availability of one common complete classical readout with view labels. No other input label is available. A safe output A at X satisfies B(X) ⊆ A ⊆ X, where B is the minimum safe view. Every intermediate A is in the family and B(A)=B(X). Write P(X,A)=Tr(ρ_X M_A) for the output law. Characterize output laws, not unique physical instruments. Where specified, P²=P means fresh re-encoding of the output label for the second pass. It is not repetition on a disturbed post-measurement state.

**1. Feasibility.** A safe readout exists exactly when states with different minima have orthogonal supports. Their safe labels are disjoint, so necessity follows above. For sufficiency project onto the mutually orthogonal spans of states grouped by minimum, outputting that minimum. Assign unused space arbitrarily to a valid label. This law is already idempotent. If feasibility fails there is no forced readout.

**2. How often could a given nonminimal label A survive unchanged?** Assume feasibility. Let F_A be the span of supports of all inputs X for which A is forbidden. Let Π project onto its orthogonal complement. Without requiring idempotence, the exact maximum of P(A,A) is

q_A = Tr(ρ_A Π).

Any allowed effect for A annihilates F_A, hence is bounded above by Π. Within the sector of B(A), split off the orthogonal complement of F_A in that sector for output A and send the rest to B(A). Leave all other sectors minimal. This attains the bound because F_A contains the other sectors. Thus an input can sometimes keep its label even when it cannot always keep it.

**3. Repeatable output law.** With P²=P the maximum is one if q_A=1, and zero otherwise. Indeed for each fixed input the first and second outputs have equal distributions, and the second is a subset of the first. Equal expected cardinalities imply equality almost surely. Thus every label ever output is absorbing. When q_A=1 the projection construction above is idempotent since A and every minimum are absorbing.

Consequently, among feasible encodings, the minimal law is the only safe idempotent law exactly when each nonminimal A is nonorthogonal to some input forbidding A. Just one nonorthogonal smaller neighbor per reducible view suffices, as in Batch 87. It is not necessary. With common minimum ∅ and a chain ∅, a, ab, use states |0⟩, |+⟩, |−⟩ in that order. The top is orthogonal to its immediate predecessor yet overlaps the empty view. The two nonminimal labels are both blocked. Here ∅ abbreviates the root-only view.

## Controls

- Two views with common minimum 0, encoded by |0⟩ and |+⟩ respectively. The larger label has q=1/2, achieved by the |1⟩ effect. Reapplying this output law reduces its survival probability to 1/4. Requiring idempotence forces q's attainable replacement to zero. Yet the underlying quantum identity is still possible.
- Replace the first state by I/2. The same Tr(ρσ)=1/2 gives q=0 even without idempotence because the forbidden support fills the space. This compares the trace product, not all state invariants.
- Orthogonal encodings of two views permit exact copying as well as the minimal rule when both have the same minimum. If the two minima differ and the inputs are nonorthogonal, no safe readout exists.
- A constant minimum output can ignore the quantum input. A forced classical output law therefore does not imply quantum disturbance, information transfer to an independent relationship, a physical trigger or time.

## Reproduction

Run python3 check.py with assertions enabled. The three families in order are a chain, two independent optional tips and a fork under an optional stem. Every graph is realized by commuting states uniform on a private coordinate per input plus one shared coordinate per incident edge. The replay checks projection witnesses, the idempotence test for those witnesses and the implication from immediate-neighbor coverage. It does not enumerate all measurements. The proof handles general mixed states.

```
views | graphs, unique minimal law under idempotence, immediate-neighbor coverage
[0, 1, 3, 7] [64, 21, 8]
[0, 1, 2, 3] [64, 35, 12]
[0, 1, 3, 5, 7] [1024, 375, 96]
```
