# Can another record miss every reciprocal distinction?

F16/Q02-R28-INDEPENDENT-RECORD · 24 December 2026 · follow-up to [§§4.19.8–9](../reciprocal_distinction/README.md)

**Yes, even when that record can distinguish every pair of original states.** In the three-state example H the sharp limit for doing so while missing all the derived alternatives is trace distance 1/2. More than 1/2 on any pair forces a visible alternative for at least one endpoint. For pure qubit families excluding their center, any record carrying any information about the original label must distinguish at least one of the alternative pairs.

[General criterion and qubits](SPAN.md) · [Sharp threshold and curve](THRESHOLD.md) · [What a complete pair of subsystems must retain](TWO_SIDES.md) · [Exact checks](verify.py) · [Replay](REPLAY.txt)

## Which distinction?

In H use three normalized rays (0,1,1), (1,0,1), (1,1,0), each divided by √2. In the previous study the first ray gave equal weight to two internally defined orthogonal alternatives. Each of the other rays favored one over the other by 1/√2. Any of the three can be the reference.

We now ask what a separate record can tell apart. Can it distinguish the original preparations? Can it distinguish the reference's two alternatives? The alternatives are mathematical rays on the occupied support. They need never be prepared. The two questions concern different pairs of states.

| Quantity for H | Whole state | Every nonempty proper part in the example |
| --- | ---: | ---: |
| Trace distance between any two different original preparations | √3/2 | 1/2 |
| Trace distance between any reference's two alternatives | 1 | 0 |

These distances differ from the earlier excess overlap 1/√2. They are neither event probabilities nor fractions of information transferred. To obtain the table, represent each basis ray by a string of identical basis labels in two or more factors. The global superposition is preserved exactly. Every partial record loses the relative sign separating the alternatives while retaining which basis label was absent. This is a static joint realization.

## What does independent mean?

We distinguish separate subsystems, which can be correlated, from operators commuting with every original pure state. Requiring such commutation makes blindness automatic within each connected component. A separate subsystem need not meet this stronger condition. Statistical independence of the preparation label would already stipulate that the record contains no label information.

For a given restriction, trace distance tests a difference of states without choosing a physical readout. We quantify over all common restrictions admitting an isometric realization and use explicit examples to establish sharpness. The definitions and the decision to test these alternatives are supplied. No actual operation, measurement, coupling, receiver selection, clock, or creation of a record is inferred. There is no premise requiring a separate subsystem to exist. Exact recovery of everything together remains compatible with complete silence on a specified local comparison.

## Checks and scope

Run `python3 -B verify.py` with SymPy and assertions enabled. Two exact runs gave the linked transcript. The finite examples test the derivations and do not establish the universal claims by themselves. No claim of experimental demonstration or priority.

For context, [Zhu, Hiding and masking quantum information in complex and real quantum mechanics](https://arxiv.org/abs/2010.07843) establishes the possibility of masking real quantum states. [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042) give the trace distance and fidelity bounds used in the complete two-part test. We specify separately which earlier diagnostic is being tested and prove our thresholds below.
