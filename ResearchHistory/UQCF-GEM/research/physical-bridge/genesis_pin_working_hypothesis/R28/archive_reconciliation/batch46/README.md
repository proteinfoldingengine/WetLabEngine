# Can every resolved outcome hide a perfect distinction?

[Independent review and limits](GROK_REVIEW.md) · [Decisions by source](review-status.json) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7978125726)

The archive asks how a receiver could use an existing record. A stronger question follows. If we knew exactly what the receiver returned on every input, would that determine what reached it? In this finite model a pair of orthogonal states can have identical outputs on every resolved branch.

[New proof and controls](phase.md) · [Independent challenge](challenge.md) · [Screening](status.json)

## What the original investigations established

**[1839 · failure route test](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/failure_route_test/README.md)** On quiet_x the original transport V and calibrated coupling U agree on the next pass probability, 24/41. The hit probabilities are 4/41 and zero. A gate-preserving unitary on the carrier alone cannot align two independent passed directions.

**[1840 · failure subspace rotation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/failure_subspace_rotation/README.md)** Using the whole failure subspace, the transport and the first ordered loss effect reconstructs the calibrated amplitudes there. Restricting the construction to the occupied support can leave both pass and hit probabilities unchanged while shifting the joint state by about 0.06115 in trace distance on opening_focus.

**[2831 · receiver gate reuse](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/receiver_gate_reuse/README.md)** With no intervening mixer the next receiver produces the same resolved outputs whether the preceding terminal split was omitted or made and pooled. A different first test can detect the lost cross term.

**[3135 · terminal mixer path](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/terminal_mixer_path/README.md)** The calibrated mixer before the next gate exposes the terminal distinction on reached states. The next hit remains unchanged, but the third-call first-hit probability on quiet_in_plane changes from about 0.04103 pooled to 0.04212 coherent.

## What the recovery adds

The [proof](phase.md) classifies the channels that give the same complete resolved outputs for every input. It uses the first and last branch maps to constrain all five. The [exact calculation](phase46.json) constructs a reached pair that can be separated perfectly before the receiver resolves the labels. Access to the coherent record changes the test. These are exploratory deductions from the earlier model, without a claim of historical priority or a new law of interaction.

The apparatus, calibration, access and sequence are given. In particular the extra coupling used to reveal the sign is an intervention in the calculation. The stock repeat contains a read between contacts. The origin of the first contact remains open.

## Reproduce the comparison

Use a [physical-bridge checkout at the frozen commit](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge) for BRIDGE. The [source map](sources.json) pins the original texts. The [manifest](manifest.json) pins 16 Python files and four reference outputs.

```bash
python -B check_stock46.py "$BRIDGE" --strict-bytes
python -B phase46.py
```

The [archive replay](replay.json) used Python 3.12.16 and NumPy 2.3.5. All four outputs matched byte for byte in each of two fresh runs, with 149 reported checks per pass. Omit the strict switch for a comparison allowing absolute floating differences up to 10⁻¹². The [separate symbolic test](phase46.py) uses SymPy 1.14.0. Its 76 checks complement the proof.
