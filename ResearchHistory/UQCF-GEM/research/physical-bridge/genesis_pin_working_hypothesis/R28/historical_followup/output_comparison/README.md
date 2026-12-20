# Why the outputs for 103 and 112 differ

The [nine-study review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895449441) found two output hashes it could not reproduce. This coordinator check reproduces both sets of fingerprints. It complements the [controlled comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895475999). The independent reviewer determines the final disposition.

| Original ID | NumPy 2.3.5, full original fingerprint | NumPy 2.5.5, alternate output | Changed values | Largest absolute change |
|---|---|---|---|---|
| 103 | [9,791 bytes](103.stdout.json) | [9,794 bytes](103.numpy255.json) | [Two smallest singular values](103.diff.json) | 5.259 × 10⁻¹⁸ or less |
| 112 | [9,091 bytes](112.stdout.json) | [9,091 bytes](112.numpy255.json) | [Four mismatch values and their extrema](112.diff.json) | 4.997 × 10⁻¹⁶ or less |

For 103 all 162 words, rank profiles, phase witnesses and bounds agree. The ranks are determined by the modular certificates. For 112 every exact coefficient and all eight rank tests agree. The historical verdict `SYSTEMATIC_MISMATCH` describes the two mathematical procedures studied. Both environments return that same verdict. Changing the installed NumPy distribution suffices here to reproduce all differences. This test does not identify which internal routine or bundled library accounts for the rounding.

## Reproduce the comparison

Use [the original inputs](../evidence.json) for 103 and 112. The three modules for 100, 102 and 103 are provided as [exact Git blobs](../helpers/) for convenience. The v16.54 and v15.56 materials have separate archive provenance. The three modules do not require the historical demos archive.

Use CPython 3.12.16 with SymPy 1.14.0. Set OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and OMP_NUM_THREADS to 1 and PYTHONHASHSEED to 0. Change only the NumPy distribution between runs. Run `python -B audit.py` for 103 and `python -B access_audit.py pruning_response.py` for 112 in separate directories, saving all of stdout. Two executions per study per version returned identical bytes within each environment.

The 2.3.5 output for 103 has the original [summary](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/result-summary.json) SHA-256 `71f1ba947c72cbb87c968745a6b2a1508514496fd9a927ca61fcc339f8cdc761`. For 112 the [original summary](https://github.com/proteinfoldingengine/WetLabEngine/blob/3a3804ed4cff9df0421566e1d8afeb3181b0193f/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_access_consumer/results_summary.json) records stdout Git blob `2e000188a0f0938bdf918c0446c258e1630f4d59`. Both complete comparison files reproduce those pins.

Run `python compare.py 103 103.numpy255.json` and `python compare.py 112 112.numpy255.json` or substitute your own captured stdout. The tool checks each reference fingerprint and reports all differing floats as path, reference, candidate and absolute change. It returns 0 for identical bytes, 1 for differing bytes with identical JSON structure and exact fields, and 2 for invalid data or a structural or exact-field mismatch. The comparison applies no automatic acceptance threshold. Tests included a changed certificate word, type change, deleted key, duplicate key, infinite value and floating-point perturbation.
