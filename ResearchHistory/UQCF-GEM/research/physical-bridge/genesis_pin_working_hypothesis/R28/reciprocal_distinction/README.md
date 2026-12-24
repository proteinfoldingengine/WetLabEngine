# Can a state be balanced where its partner cannot?

F16/Q02-R28-RECIPROCAL-DISTINCTION · 24 December 2026 · working follow-up to [§§4.19.5–6](../intrinsic_center/README.md)

**Yes, as a property of the relationships already present.** Take the pure states from the center study. Whenever a state fails to commute with the family's least-pure mixture, that state defines two alternatives it weights equally. At least one *different* state in the family weights them unequally. Exchange their roles and the same statement holds for the other state's own alternatives. No one has to nominate the pair in advance.

**A physical change remains unproved.** Both differences can hold in a completely stationary family. Neither partner has to receive a message. The calculation identifies a particular mathematical comparison. No premise says that nature performs it, that an observer can access it or that the two partners are different subsystems.

[Derivation and sharp bounds](PROOF.md) · [Exact recovery and controls](RECOVERY.md) · [Exact verifier](verify.py) · [Expected output](REPLAY.txt)

## The three-state comparison

Use the three rays (0,1,1), (1,0,1), (1,1,0), each divided by √2, called H in the center study. Pick any row as the reference. The other two rows give identical results. The entries below are squared overlaps. Their sum includes the space outside the two alternatives.

| State compared | Positive alternative | Negative alternative | Outside both | Positive minus negative |
| --- | ---: | ---: | ---: | ---: |
| Reference itself | 50% | 50% | 0% | 0 |
| Either other member | 72.86% | 2.14% | 25% | 1/√2 ≈ 0.7071 |

The exact two entries in the second row are 3/8 ± 1/(2√2). The 70.71 percentage point difference is a geometric fact about that row. It is neither the chance of an event nor the ability to distinguish the two other members from one another.

The earlier centered triple L has exactly the same pair overlaps as H. Every score in L vanishes. A single pair examined in isolation cannot supply this distinction. The family fixes the comparison through its common mixture. Only pair traces and real triple traces, allowing repeated indices, are required for pure inputs.

## What was assumed?

A finite family of density matrices in a common finite-dimensional quantum model, the trace, and ordinary convex mixtures. The inference from center exclusion and the two-way theorem use pure inputs. No preparation, physical mixture, ordering, external orientation, coupling, detector, auxiliary system, or dynamical law enters the proof. Exact recovery is a separate test of robustness.

## Reproduction and scope

Run `python3 -B verify.py` with SymPy and assertions enabled. The script certifies the minimizing mixtures by first variation, checks the trace identities, independently constructs spectral projectors for the main examples and tests both equality and failure of stronger claims. The all-family results rest on the proofs. No claim of historical priority, empirical confirmation, or physical initiation.

The [previous derivation](../intrinsic_center/PROOF.md) establishes the center test. For background on the trace invariants see [Oszmaniec, Brod and Galvão (2024)](https://doi.org/10.1088/1367-2630/ad1a27). For context on reversible quantum descriptions see [Koashi and Imoto (2002)](https://doi.org/10.1103/PhysRevA.66.022318) and [Shirokov (2013)](https://doi.org/10.1070/SM2013v204n08ABEH004337). The specific contrasts and bounds below are derived here.
