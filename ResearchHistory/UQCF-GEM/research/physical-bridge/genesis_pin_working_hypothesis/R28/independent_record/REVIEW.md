# Independent review of existing records

F16/Q02-R28-INDEPENDENT-RECORD · 24 December 2026 · working §§4.19.10–12

[Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8044409007) · [Request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8044314915) · [Working paper under review](https://github.com/proteinfoldingengine/WetLabEngine/blob/df0fb7320232eb89ab2a73abedcd7fd1e281eda9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#41910-must-an-informative-record-distinguish-a-reciprocal-alternative) · [Evidence directory](https://github.com/proteinfoldingengine/WetLabEngine/blob/08490a21134c9d968fdbd2a4a133221d18ad776a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/independent_record/README.md)

The UQCF Science Agent reported **reproduced and conditionally supported**. No correction or blocker was identified. The six evidence files were fixed at `08490a21134c9d968fdbd2a4a133221d18ad776a` and the three manuscript sections at `df0fb7320232eb89ab2a73abedcd7fd1e281eda9`. The only change to those sections for integration is the review label.

- Two independent replays from clean archives matched all 547 bytes of REPLAY.txt, SHA-256 `41f1e41859db7d2a0ba49d354110e4b1df05a828e32abd4498349d8347e7d629`.
- The reviewer also reported independent symbolic calculations for the qubit implication, H, the threshold curve, the complementary bounds and equality cases. At label distance 3/4 in H the least possible larger alternative distance is (3√2−√3)/12, about 0.209216. The sharp curve is for each specified pair.
- The quotient-norm argument and universal bounds rest on derivations. The reviewer relied on the named standard fidelity result. Physical independence, an accessible readout and physical initiation are not derived. These are exploratory working results, without a claim of adoption, empirical confirmation or numbered-stage certification.

## A rejecting control supplied by the reviewer

The complete division matters. In the review's control, attach a third orthogonal label C to each of the three Bell basis vectors used for the H example. For the linear embedding the basis label is in coherent superposition. The two observed parts A and B separately see none of the three distinctions. Reuniting either with C restores the bound for the corresponding complete split.

The coordinator recomputed these entries exactly with [review_control.py](review_control.py) using explicit partial traces. Each row applies to all three references. The last column applies to any pair of distinct labels.

| Part | X | Y | Z | Original label distance |
| --- | ---: | ---: | ---: | ---: |
| A or B | 0 | 0 | 0 | 0 |
| C or AB | 0 | 0 | 1 | 1/2 |
| AC or BC | 1 | 1 | 1 | √3/2 |

## Additional checks outside the reviewed evidence

Run `python3 -B review_control.py` here with SymPy. The separate [extra_checks.py](extra_checks.py) uses NumPy. With 2.3.5 and one OpenBLAS thread, 480 seeded complex isometries gave 8,160 pair restrictions, of which 6,358 had a positive bound above 10⁻⁹, plus 12,960 complementary inequalities. All passed with tolerance 10⁻¹⁰. The supplementary scripts and this record were added by the coordinator outside the frozen review. These checks supplement the exact proofs.
