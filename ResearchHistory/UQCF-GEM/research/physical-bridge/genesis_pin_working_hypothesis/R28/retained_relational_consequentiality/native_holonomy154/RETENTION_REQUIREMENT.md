# §154 — matched-map family and retention requirement (auxiliary exact extension)

Status: derived mathematical extension of the existing conditional model; not an independently reviewed physical result. This follows the already documented §154 collision. The arithmetic checks below were exploratory, not prospectively preregistered. No new physical record, interaction, trigger, time, or law is assumed.

## Twelve history distinctions on a common selected map

Use the original projectors and route convention of [§154](https://github.com/proteinfoldingengine/WetLabEngine/blob/67b6d1fcf86dc4497ab111e0061343708d6ee96e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/CONTINUATION.md). Let A=01012102020 and B=01202010120. Both have the full selected amplitude M whose active block is [[5/36,-8/27],[-1/9,10/27]], det=1/54, and both start and end at P0. Their windings are 0 and +2. Each has respectively 4, 2 and 4 undirected crossings of edges 01, 12 and 02.

For k=0,...,11, concatenate k B blocks and 11−k A blocks, identifying the shared boundary P0 at each junction. Every 110-edge word has the same selected amplitude M^11, the same complete selected CP map, identical visit counts and identical undirected edge counts. They differ in even winding residue 2k modulo 24. Because neighboring normal overlaps are nonzero, each selected transfer is invertible on its source plane; the active composite never vanishes.

For any distinct j,k, append the *same* closed continuation of winding −2k (2k reverse triangle loops) to both histories. Their continued selected maps are still equal. In the original Kato closure law, the resulting holonomies have angles 0 and (j−k)π/6 modulo 2π. The first has full qutrit commutant dimension 9; the second has dimension 3, except the π rotation with dimension 5. Thus each pair has a common permitted continuation whose calculated closure algebra differs. The same record/query state cannot represent both if it must reproduce the exact result after every such continuation. This gives at least twelve distinguishable logical cases on this matched-map family, even though there are only three immediate commutant-dimension classes. Counts and the immediate dimension class are insufficient update statistics.

This is a requirement on an already existing accessible record *if* the original closure rule is to be predicted and updated exactly; it is not a proof of a native record, a lower bound on physical qubits, or a prescription for storing a route. In particular no guaranteed deterministic physical read or autonomous transition is established by postselection. The original closure code still takes the supplied ordered list.

## Where the carrier does and does not retain distinctions

Original source: [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/predictive_consumer.py) (blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0), [atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/atomic_actualization.py) (blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c), [closure_descent.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/closure_descent.py) (blob b9d4f093c7bf84e2c6f94d9694972adeca1fa070).

With the same I/3 input, the five-projector prefixes 01012 and 01202 both reach P2 but have selected weights 19/72 and 37/162. Original P0 expectation on their respective normalized states is 89/114 versus 209/222. Thus an earlier contrast exists before the selected maps coalesce. Inserting a probe is not a derived nondisturbing write.

For comparison, use the original sharp two-outcome completion K=P, J=I-P from minimal_face_path(P,1), and the unread channel D_P(X)=PXP+(I-P)X(I-P). In the following *different, unread experiments*, execute the eleven supplied projectors of A or B with no postselection. Exact final original projector expectations are:

| Input | A: (P0,P1,P2) | B: (P0,P1,P2) |
|---|---|---|
| I/3 | (2/3,2/3,2/3) | (2/3,2/3,2/3) |
| P0/2 | (655/972,163/243,491/729) | (73/108,163/243,109/162) |
| e1 | (317/486,160/243,476/729) | (35/54,160/243,53/81) |
| e2 | (169/243,166/243,506/729) | (19/27,166/243,56/81) |

The P0/2 P0 contrast is −1/486; e2 P0 contrast −2/243. The I/3 baseline stays stationary because each unread channel is unital. The e1/e2 fixtures are original active basis vectors; changing preparation is a control, not a native event. Thus equality of the selected CP map does not imply equality of its sequence of unread completions. The final unread ensemble retains a trace of the *supplied protocol* for these controls, not evidence that the particular selected trajectory has an accessible record of its winding. Furthermore, any canonical state-level absorbing completion defined solely by M and I−M* M (as in predictive_consumer.py) is identical for A and B; it cannot distinguish the route. Neither the unread ensemble nor an M-only completion supplies the missing selected-branch custody.

These results were independently recalculated using integer arithmetic on 6P_i and 6(I−P_i). For selected prefix W, scale the product by 6^|W|; weights use the squared denominator and the original I/3 factor. For unread W, scale each channel by 36, so absolute trace-normalized expectations have denominator 6·36^|W|·Tr(X) for the unnormalized integer input X. The exact proof above is the principal extension; the controls do not claim a complete archived Python runtime replay. Next test a genuinely inherited, coexisting intermediate relationship for whether it carries and subsequently consumes the needed route contrast without adding a history register, new read or selection rule.
