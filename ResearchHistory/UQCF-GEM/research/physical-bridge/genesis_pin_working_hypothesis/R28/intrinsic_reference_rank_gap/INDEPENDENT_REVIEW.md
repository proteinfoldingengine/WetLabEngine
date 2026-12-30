# Exact independent review receipt

F16/Q02-R28-INTRINSIC-REFERENCE-RANK-GAP. [Signed review by proteinfolding-grokbot, UQCF-R28-IRRG-REVIEW-20261225-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8085767523), published 2026-12-26T05:41:23Z. Verdict: **reproduced and conditionally supported**. Scope `215dbced7c7f70432cfaf6add8913493635b24a1`, frozen evidence `eb5b911dbbfa54fb797236092d13e0548a016bc3`, reviewed manuscript `61f4910ef4540d8be9980d85d13172e976c2006e` §4.19.51 ref 294. Review Markdown body SHA256 `1ff45d24e57f98c2c3a49e6031620171622c33f5a6eedec82f49231ab3448904`.

The reviewer reports two byte-identical Python 3.13.5 replays, independently checked graph recovery through odd n=21, and enumerated unweighted/weighted automorphisms at n=3 and n=5. Independently rebuilt realized rank-four examples at 40 digits, preserving listed fidelities to about 10^-41, with positive slack and rank four. These numerical reconstructions supplement the exact analytic lift; 92/99 is the exact illustrative local norm, not the norm on a realized GC22 link. Reviewed the Weyl symmetry argument, rank gap and the qubit 3/16 lower bound. The Z-only control permits a proper projector that is moved by X. Calibration deletion relies on the previous GC22 fit. No correction was reported. Separate reviewer scripts were not deposited in the signed comment. No Gemini review; no physical access, observer, or onset is demonstrated.

Coordinator checked signed identity, exact version, deposited Git blobs and four file SHA256 hashes, and reran the inspected evidence under Python 3.12.16, matching frozen stdout byte for byte. Coordinator also used the bounded exact permutation check in `review_automorphisms.py` to verify GC22 n=3 has twelve unweighted automorphisms and one weighted automorphism, with the pair fixed setwise with or without the calibration edge.

```text
README.md f08e03cddbfeda2ab400a00b9ad27a9adaf8c51e56c689e46e08cf9c7191794c 8b475653fdef6d4dc14e4048d125836869a8d0f6
SCOPE.md de89ac14b60148f08cd97e753a2af45d25ba4781aac854e5a841302d6fd398f6 311b45f3b05485940c0c49abc030c4659ad5ce9d
REPLAY.txt 39aa10bf298da20209bc0b6c98a9be647dd4e78f01fbe6203b326fe8982cf56e cf0090654d900cc5228ce7ba1da95364aa621a47
verify.py b5648d4e9be3df44a2dcb04422bef4d37a3596887c210e9e2e154da3a9b17ab2 9aa8e0f74bf4668c20037b671dc17084ae89d6ae
3.12.16 frozen exact replay matched
GC22 n=3 automorphisms: unweighted 12, weighted 1; anchor pair fixed setwise, with or without calibration edge
```
