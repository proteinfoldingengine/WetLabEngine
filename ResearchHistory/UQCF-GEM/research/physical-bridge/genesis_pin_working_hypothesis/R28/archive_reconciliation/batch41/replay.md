# Replay and provenance

## December reconstruction

Run from this folder in Python 3 with assertions enabled. The matrix scripts use SymPy 1.14. The other two use only the standard library.

```sh
python3 replay_k10.py | diff -u k10.json -
python3 check_rotation41.py
python3 centers41.py | diff -u centers41.json -
python3 packets41.py /path/to/WetLabEngine | diff -u packets41.json -
```

The first program checks the global support, conditional expectation, atoms, endpoint laws and arbitrary rotation symbolically. The second uses a rational parametrization of the unit circle. The third checks all six center-access controls and 73,500 ordered comparisons including identity refinements. The fourth needs the five historical revisions identified in the program or their exported files. The recovery used the export option. Each of 9 and 16 source occurrences matched the embedded text, length, SHA-256 and Git blob. All ten historical review bindings tested matched. These checks do not independently derive the historical assessment of every source.

## October execution

The [first run](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/38916788563) failed verification. The [corrective run](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/38917243291) passed all six jobs. Both job lists were checked during recovery. The [scientific directory](https://github.com/proteinfoldingengine/WetLabEngine/tree/f62afaebdba109daad1031005af6c3529283bd24/ResearchHistory/UQCF-GEM/research/physical-bridge/analytical_repair) contains producer.py, independent.py and test_verification.py. From a directory holding those three files, run

```sh
python3 producer.py produced.json
python3 independent.py produced.json checked.json
python3 -m unittest -v test_verification
```

Both generated files matched the retained [certificate and independent result](https://github.com/proteinfoldingengine/WetLabEngine/tree/7d1001d33f66badb9b13ffb8bef88fdc174cfb8c/ResearchHistory/UQCF-GEM/research/physical-bridge/analytical_repair/evidence/run-38917243291/repair_verification) byte for byte. The ten tests passed, including nine certificate corruptions. The 26 records do not exercise K10. The 527 inherited tests and 35 infrastructure tests belong to the historical run. This recovery did not rerun those suites.

The two stored review texts in repair_review and repair_publication match byte for byte, SHA-256 76a5bf2bfc1cb902ff84edf93bbe2435c06577ae1ebb9ce3119bbd9fb3071ebb. They provide one piece of reasoning. Historical acceptance and the subsequent [publication readback](https://github.com/proteinfoldingengine/WetLabEngine/blob/24dbac1a7da1a2484dd3d28f66c3b62c7ae632af/ResearchHistory/UQCF-GEM/research/physical-bridge/analytical_repair/FINAL_READBACK.md) do not rule out an untested counterexample. The December work checks selected evidence against its manifest and preserves the earlier reports intact.
