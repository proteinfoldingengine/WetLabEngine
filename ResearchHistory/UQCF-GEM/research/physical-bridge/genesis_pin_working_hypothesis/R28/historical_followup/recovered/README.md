# Recovered receiver studies and chart control

The [twelve-entry review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895618564) independently verified the arguments for 35 and 36. It kept both entries partial because the historical JSON files were missing. The original packages now supply those files. Their historical wording about pending review describes the time of authorship.

## Original evidence from December 19, 2026

| Entry | Original record | Retrieved files | Verification anchor |
|---|---|---|---|
| 35 | [Receiver capacity](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878630421) | [Proof and instructions](35/README.md) · [Script](35/audit.py) · [Output](35/results.json) · [Figure](35/joint-capacity-hidden-by-pairs.png) | [Manifest](35/MANIFEST.sha256) |
| 36 | [Readout locality](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878712440) | [Proof and instructions](36/README.md) · [Script](36/audit.py) · [Output](36/results.json) · [Figure](36/joint-local-readout-bound.png) | [Manifest](36/MANIFEST.sha256) |

The SHA-256 digests of the retrieved JSON match the original public handoffs. All four original manifest entries passed for each study. The source archives were `holonomy-receiver-capacity-audit.zip` (SHA-256 `2b151c8e042d6074f92a4a03c4eb0dcd28020f97eafd597a181c6bd54cad9184`) and `collective-readout-locality-audit.zip` (SHA-256 `d03931735aa5c2f54b212e75150e7a36eeda24addef52b6a68c21f9b11901680`).

To check the supplied files, run `sha256sum -c MANIFEST.sha256` in each original directory. To test regeneration, copy only its audit.py to a separate empty directory and run `python -B audit.py`. Compare both outputs to the original directory. Our replay used CPython 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8, single-thread BLAS and PYTHONHASHSEED=0. Both JSON and PNG files for both entries matched byte for byte.

Entry 35 includes 23 states, 11,385 conditional controls and a 1,001-point path. The path is chosen and numerical. Entry 36 includes 20 weights, 1,314 measurement controls and 301 noisy Bell parameters. The single-copy bounds assume the specified cut and measurement class. Physical availability remains an independent assumption.

## Reference 104 and the original dense control

The original [twin_analog.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/02_noncommuting_readout/twin_analog.py), blob `12dcd28b458d21ebed508eaf98b933df25208ce1`, ran unchanged to completion with CPython 3.12.16 and NumPy 2.5.5 on an isolated run with about 5 GiB available at launch. OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS were set to 1, PYTHONHASHSEED to 0. Run `python -B twin_analog.py` in an empty scratch copy. [All nine cases](104/twin_analog.stdout.txt) completed. The [regenerated output](104/twin_analog.out.json) matches the [original](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/02_noncommuting_readout/twin_analog.out.json) byte for byte. Its Git blob is `f4cc2c300da0bce777cbfde9eb9b04129534ee96` and SHA-256 is `4e528f10a034c945d8168f8b42cbd219e84ddfcd62b0d10e183d7a9700ccf45a`. A separate [memory-efficient calculation](../twin_check.py) reproduces the nine norms.

This addresses a previously interrupted demonstration. The manuscript uses the fixed three-source comparison only. Timed sweeps, unarchived variant suffixes, the full search and draft-wide validation remain separate. These are coordinator findings, with independent dispositions recorded in the shared thread.
