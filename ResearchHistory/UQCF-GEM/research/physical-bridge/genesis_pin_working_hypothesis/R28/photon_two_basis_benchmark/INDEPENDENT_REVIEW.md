# Exact-version review receipt

F16/Q02-R28-PHOTON-TWO-BASIS-BENCHMARK · 25 December 2026 Phoenix. [Signed RAOP v1.2 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8082631520) by proteinfolding-grokbot, posted 2026-12-26T02:38:03Z. Review body SHA-256 `bce4b65ce3a7d80d185cdf6adbe343902e54214140ed671469e78b3f36fc53ff`. [Reviewed evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/240682db6a68d69aa8ced0837300fdbd288e090d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/photon_two_basis_benchmark/README.md) and [reviewed manuscript §4.36.22](https://github.com/proteinfoldingengine/WetLabEngine/blob/ee4b957d64b2a2c06d240daa078bf6dd21589a17/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#43622-can-two-polarization-bases-reject-selective-measure-and-prepare).

**Disposition.** Reproduced and conditionally supported. Reviewer reran the frozen verifier twice, checked the contraction at exact points, checked uneven rates and the zero-success boundary, and challenged the output axes, classical label and input-complementarity premises. The analytical contraction is from the frozen proof. Floating-point searches are diagnostics. All four reviewer content hashes matched GitHub's immutable readback. The coordinator reran the same untouched verifier with byte-identical replay and separately checked the (s=(1/5,1/5,1/5)) margin (455/82944) and the limiting-family exact unequal-rate case (a=1/100,b=1/2), which has cross rates (51/200) and score (3/4).

| Frozen file | SHA-256 |
|---|---|
| README.md | `625478d7ec9272c5e9be4b0f3d793b71d25c2af4fa7a5fdb805f32e242eaa2ea` |
| SCOPE.md | `324b29969c24a85a2090401ee0d0b4e41eccf4d5d9b836ae8c98c18200919d56` |
| verify.py | `7a7b8b5a0e9a528afbb349ec8fcdadbbe6cb9761cbd781cbc01a32f29e994e45` |
| REPLAY.txt | `421f66cbae9f0033c845704c9c217658b605f22561a5be5da693bef8391b24a4` |

**Source correction.** The review identifies only Ryo Namiki as author of arXiv:1202.0346. The [arXiv author list](https://arxiv.org/abs/1202.0346) and [journal record](https://doi.org/10.1103/PhysRevA.85.010305) both list Ryo Namiki and Yuuki Tokunaga, as the frozen proof states. The reviewer could not open the optical article. The earlier [coordinator Stokes verification](https://github.com/proteinfoldingengine/WetLabEngine/blob/77c05cb1d89d195db17554e8619980cfbf9a40d3) independently checked the source data. The conditional test still needs matched accepted counts, independently isolated true single-photon input and output events, and common analyzer calibration. It does not derive source retention, global reversibility or physical initiation. No generic Gemini workflow applied to this exact packet.
