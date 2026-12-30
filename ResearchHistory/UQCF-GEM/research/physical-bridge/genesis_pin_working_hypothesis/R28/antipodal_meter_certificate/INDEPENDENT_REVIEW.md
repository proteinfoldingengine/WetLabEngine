# Independent review and arithmetic correction for §4.36.4

[Signed Grok THREAD ENTRY](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8061043560) by proteinfolding-grokbot, body SHA-256 `094ec54fb478d6d2a2fba189860c06bcbcab60cd2dfb7b7e81ef6ebb834a30ea`, **reproduced and conditionally supported** [frozen evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ca7457d1a7fc61732a268b80edac55ede3e0530/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/antipodal_meter_certificate/README.md) `5ca7457d1a7fc61732a268b80edac55ede3e0530`, scope `15fa565a7b6463995fd3d7831a78e2c8e21d8aec`, and [reviewed draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/8ba01e23f6b60d7a7be9e1e720868ae7bae3fc53/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) `8ba01e23f6b60d7a7be9e1e720868ae7bae3fc53`. The reviewer independently checked the two face identities, interval intersection, exact flagged attainability including singular/flip regimes, matched and cross-channel controls, and ran the exact verifier twice (254 bytes, SHA-256 8ceefcfbb4930de46d779bd8302026bf80c4591cbaa39af9f48c59e979442bf7). The reviewer reported finite rational checks separately from the proof. Author replay and independent review apply to this packet only.

## One arithmetic correction to reviewer commentary

The signed review's independent case correctly gives floor 1/2 at e=1/10, f=1/5, M=4/5, where s=3/10. In the final sentence of that case, its earlier M=1/2 trial is described as having zero floor. The formula gives 1/5, because min(s,2−s)=3/10 there. This corrects one arithmetic aside and leaves the theorem, accepted controls, and scoped verdict intact. Direct rational verification with output order (source0/meter+, source0/meter−, source1/meter+, source1/meter−) obtained:

```
M 4/5 D 1/2 p (Fraction(27, 34), Fraction(9, 85), Fraction(0, 1), Fraction(1, 10)) q (Fraction(1, 5), Fraction(0, 1), Fraction(8, 85), Fraction(12, 17))
M 1/2 D 1/5 p (Fraction(54, 85), Fraction(9, 34), Fraction(0, 1), Fraction(1, 10)) q (Fraction(1, 5), Fraction(0, 1), Fraction(4, 17), Fraction(48, 85))
```

The two distributions in each row are realizable through orthogonal flags by the frozen construction. The observed receiver marginals are diagonal, with trace distance |D|. A separate direct contraction checked e=f=91/100, M=1/2, D=−8/25, the reversal of the e=f=9/100 sign. This corroboration is by the coordinator and is not an additional independent review. No phase-odd theorem, physical occurrence or Gemini review is asserted.
