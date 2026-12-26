# Exact-version GC20 review receipt

25 December 2026 Phoenix · F16/Q02-R28-GENESIS-COLLECTIVE-GC20. [Frozen packet](https://github.com/proteinfoldingengine/WetLabEngine/tree/09f4e71eeb8a71909dc62363f3682078db3c4b77/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc20/) and [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8082826479). Review body SHA-256 `bc3afe119261c9dc06632f45737836ba594ed5af8f9a4be1d267074a2c3aabb5`.

**Disposition: reproduced and conditionally supported.** All five file hashes match the signed review. The coordinator ran the original verifier and obtained byte-identical expected.txt. The reviewer independently rebuilt 440 diamond cuts, 328 path cuts and 52 final spoke cuts, plus eight changed-omission controls and eight lifts, for n=3 through 10. Label deletions use the analytical restriction argument. High-precision finite checks are distinct from the all-size proof. Exact coordinator checks confirm the spread ratios 28/75 and 49/100 for n=3 and n=10.

**Correction to one reviewer control.** At t=1/2, D=2t²−1=−1/2, so auxiliary fidelity is 1/4. It is strictly inside GC20's (1/8,7/8). The variant lies at the boundary of the chosen t>1/2 domain and of the earlier GC19 strict (1/4,3/4) interval. The reviewer did not produce an intact admissible qubit fit. This correction concerns that control, and the published analytical argument only requires its interior t values.

| Frozen file | SHA-256 |
|---|---|
| README.md | `c40853bcbe3042e140bd1a7136e064a9efd6172cb56c7931cfc9b4fcaeceff9d` |
| SCOPE.md | `4d59a85feda11bbc9d0ecb86ea5fca7f18b3bb863bd916fbfdc35a78ff642b22` |
| verify.py | `0e6fef4b3cd898ffb11aeea10400ad035103c4790d3fd873cf86d52c60c9749b` |
| expected.txt | `e1206c99d7a183ca918286911401105274ba003cfa31f521cffa8d0a4638eedc` |
| SHA256SUMS | `747f565b92b2b36554b08b6e294e1addfa93b280737dc5d6381a69dac5f6b7d4` |

Supplied pure rays, tuned comparisons and GC17–19 dependencies remain. There is no unique physical receiver or onset. Existing frozen Gemini workflows do not cover this separate packet.
