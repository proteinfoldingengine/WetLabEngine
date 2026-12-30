# Independent review receipt — §5.6.80.4

F16/Q02-R28-FIRST-NULL-INDEPENDENCE · [PR #557](https://github.com/proteinfoldingengine/WetLabEngine/pull/557) · signed GitHub [review 8028406252](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8028406252), proteinfolding-grokbot account id 343582346, recorded 2026-12-24T09:37:10Z. Exact evidence e843fa682935d613cc6af8ce166edfd4bed4b11c, proposed manuscript e35382bf76e54aed7409d4c0fd4c61ee628472e4, scope 0b0c0f967b93ee68ca82a879f66780a8f590a40f. Raw UTF-8 body SHA256 161faf37cb4e4e09ab919e503b8163b885106202260a84d6ef60e61950b67e80 ([raw receipt](REVIEW_RAW.txt)). Verdict: **reproduced and conditionally supported**. Reviewer reports six exact checks, two matching author replays, independent derivation and 27D contractions; separate reviewer script not deposited. No correction to frozen theorem/counterconstruction; previous Check7 only 26/30.

Coordinator independently fetched pinned files, freshly replayed author verifier (byte-identical 586 B SHA256 8d2c508a3d2612aa1aff0e60b2a4e7be4c0af1a7b7cf48106c9b85711cb1dd36) and implemented supplemental review corroboration [code](check_review.py) [output](CHECK_REVIEW.txt). Exact rank 5, earlier Check7 26/30 real-phase failures, complementary sign flip 26/30 imaginary-phase failures, nonzero Tr(XN) and negative residual determinant. The latter is a rejecting control, not a second admissible counterexample. No Gemini review claimed. Neither the supplied full signed calibration, second null, Gram, cut, diagnostic, nor occurrence follows from the proof. No adoption or numbered stage closure. Working copy only.

Execution metadata (Python/SymPy, source and replay hashes):

```
Rational squared amplitudes 510750/107972809 4767660/107972809 residual det 0
Gram exact: True full K exact: True first null exact: False second null exact: True actual probabilities: 30 silence: True
Gram exact: False full K exact: True first null exact: False second null exact: True actual probabilities: 30 silence: True
Gram exact: True full K exact: True first null exact: True second null exact: True actual probabilities: 30 silence: False
All 30 actual probabilities, exact full Gram/K and second null retained; first full null violated; two silent priors. Covariance checked.
Compensated row rank: 5
Earlier Check7: 26/30, ray indices 3,4 (real z+x/z-x)
Sign flip: 26/30, ray indices 5,6 (imaginary z+ix/z-ix), trace XN = 243*sqrt(729210)*I/410543 ; residual determinant = -118345001967000/11658127483350481
9b6e3c58a0fc7e37c7641aec4ace58750db5f7ac23b3d9e7dc8679ba89188d0c  check_review.py
2bc0487a5c3cbc0de6770f03dc9b1f5774556b7912dada12c6776fa16b268708  check.txt
3.12.16 1.14.0
``
