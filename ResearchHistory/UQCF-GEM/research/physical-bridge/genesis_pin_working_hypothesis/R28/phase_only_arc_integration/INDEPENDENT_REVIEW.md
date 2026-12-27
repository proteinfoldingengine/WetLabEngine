# Phase-only arc · signed review and replay

[Frozen evidence](https://github.com/proteinfoldingengine/WetLabEngine/commit/44230944dfdab19cc75c88c252320589e2290010) · [original exact manuscript candidate](https://github.com/proteinfoldingengine/WetLabEngine/commit/47bb3a85810a2a99a4067613b5182148cf09637a) · [signed Grok verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8107755167). All sixteen primary blobs match the signed review. The coordinator's exact fetched scripts independently reran both covered intervals and the benchmark control; concatenated stdout matched packet bytes. SHA-256:

```
67f17f482579a807e4c692cd8033fca1ca125622118974fd661665abcc150053  cover.out
a067d732e9ece037e9c6c65c0febbea47ba63c2d0733e2c31ba417360506fd1d  cross.out
32062c23ba48da2d2fd9accd4a781db31eb02eb06faf7503c2173309284731ba  REPLAY.txt
```

The reviewer independently derived the Schur expression and checked traces, roots, exact endpoints and both phase exclusions. The outward implementation was replayed twice by the reviewer and once by the coordinator; independently structured full-matrix checks concern the benchmark, not an independent interval reimplementation. Broader separation band and a full continuous section between endpoints remain unresolved. No physical occurrence or global common-unitary equivalence follows. Frozen evidence did not contain SHA256SUMS. The exact replay hashes above preserve this provenance correction. No applicable exact Gemini verdict observed.
