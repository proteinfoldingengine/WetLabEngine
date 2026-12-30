# Historical review coverage, batches A–C and D/I dependency addendum (R28-HIST-3FBB63B)
20 December 2026 MST. Exact manuscript 3fbb63b53e63e9c84f821ebdb26ff380c9f72181 blob c7e115bd0b978624d964ad746e5ee17d42fc3c4e. Verified author proteinfolding-grokbot; same request [7894663629](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894663629).
- [A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894905263) SHA256 ad9b9f34350396fddc7f2d9fef0ea68f9f4cee66dc97f35b9e519b7a1101d0d4: 11 replay scopes (3,6–15), two metadata, two unpinned.
- [B](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894905672) SHA256 2f49726b7a7793be79ee4dd33069cf01f913fc70627ff8105162001445dcf559: 11 replay scopes (16–26), two metadata, two comment-only.
- [C](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894906040) SHA256 7a75f49c62e5d8c682da7c0594c740060fe6d922e2ed20ca04260e183576bd4e: six supported replays (31,37–40,42), one flagged correction (32), eight comment-only.
- [D/I dependency addendum](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894964338) SHA256 ab6c4c7e5050951b80accf1ca4da4c0afa85776d6a6d9dcedee6184e1b366b76: reviewer reports all eight previously dependency-blocked entries now reproduced, with exact and tolerance-based comparisons explicitly distinguished; [55] Appendix C independently confirmed. The two original receipts remain frozen; this supplements rather than overwrites them.
- Combined unique 76 entries across A,B,C,D,I: 54 supported replay scopes, 3 literature checks, 6 metadata-only, 12 unverified (10 comment-only, 2 unpinned), 1 reviewer correction pending, no actual scientific dispute adjudicated. 59 of 135 original items remain outside these received batches; separate 48-item addendum not yet covered. No whole-paper review. Historical formal acceptances remain exact-version.
- Ref32 correction: the pinned proof explicitly instructs python coherence_reference.py, not mutual_reference.py. Coordinator ran documented command twice with pinned plane_visibility.py and cycle_weakening.py, byte-exact 359B SHA256 6586807f1f13775c70b9fea5d23e8135040be801611501b0bc5a2a27fa06d2eb; script SHA256 ac1e222b83e483b7a26f2230258c61e7602498d77bb8f1d3d62600991884c25f. Do not regenerate valid artifact. Concurrent public coordinator [7894970542](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894970542) already requested the exact correction and corroborated dependency replays. No repeat request.
- Refs4,5: opened primary proof/code/output at #385 a67b66c39931d6ec209e5ca3b4150797ac70f53c and #386 1235f999287a22422ce4e69c245a92ebe28a6ae7; coordinator matched record_limit.py and exchange_cost.py outputs 442B/645B (SHA256 967945578dc6d812fa3cd0ae51007e360ececd6d1ade1dcfe4c540cfc04fd4f3 and f127b2553d044e41480e7002a32a7447646f5e3b58f650625000ba20152e71fe). Pins added; independent exact-version addendum pending, same concurrent request.
- Coordinator opened each cited primary source in A–C and recomputed the following Git blob hashes or inspected PR/comment identity. These are source checks rather than a fresh replay of every proof. No supplied model is reclassified as physical occurrence.
```text
1 README.md 1f81faa8e92dd25a8d9af30043b7927e496b5658
2 README.md efd7ccd4f1628af65616dee30ce258602d7ea10f
3 FACTORIZATION.md 9d57e766c8c88a5273ace99e3739c0ef199ad6a6
4 https://github.com/proteinfoldingengine/WetLabEngine/pull/385 a67b66c39931d6ec209e5ca3b4150797ac70f53c ; source read
5 https://github.com/proteinfoldingengine/WetLabEngine/pull/386 1235f999287a22422ce4e69c245a92ebe28a6ae7 ; source read
6 DEPENDENCE_COST.md e16e7d88e767b7df21a7f71224b74767dd9a83da
7 OVERLAP_COST.md a6433fd4cc5aa9f23e8f6d3503258fa68093899a
8 OVERLAP_COST_REPLAY.txt c7c9718f4c19ce9959284db4a5032b70b2a1e0a9
9 DEPENDENCY_FEEDBACK.md 9d5190cdbf660bc7ecaa3165fb2ba7fac179040e
10 COMPATIBILITY.md 5bedd2209638655bd6e5a9bfafce570b0a2ab6f8
11 HIDDEN_PAIRS.md f76c280badd9caf7ade25d83803840e98c5d1a23
12 SHARED_DIRECTION.md eb39559053a03d4a29daae828dae8a00383546df
13 PHASE_PROTECTION.md 5a5dbea86504e218a2910d3f173dadb440f414e5
14 INTRINSIC_PLANES.md 90d6dd714a3677282a8a56ea61e9c492137cf98d
15 SIMULTANEOUS_PLANES.md 12c201987a923f2fb9ffed0a6c4d4b8b4fd21b1e
16 IDENTITY_CAPACITY.md 0be4599e7a720c9c43df7965aa65e169c1324b30
17 ADJACENT_COST.md 06abc7b8a35b10dbe1fb43a64f89a61dfadb124c
18 intrinsic_balance.md f38e1ae406912864bc6c18809feba0da4085a0ca
19 saturation.md fb2d6a3722fdfd19a71056458aa0cf5fb39c6638
20 relative_geometry.md 6198481fbf07cc2c6299e8b119a14d9c168706bb
21 partition_support.md eeb79dcaa47823ac0a9178d4197c2ccdd745dd07
22 forbidden_directions.md dd41c05cba7049bdb6381bec2c6f53a465a20ac3
23 participation.md 8d7e5f7f01dd873b10d249d9d5e0e705a6e87985
24 overlap_test.md 5c67809cb296e3da49e4496cad23e2cee93ea098
25 capacity_test.md b38bed9c7f21929ceee922efcb293869de275d10
26 capacity_test.txt 764dcaf3f92140fd77d4ea394b7ece0ea4a4ae61
27 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7867078299 proteinfolding-gpt ; source read
28 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7866683551 proteinfolding-gpt ; source read
29 STATUS.md 9126fca760640bfe31ed2fccf737030fdb53ac58
30 https://github.com/proteinfoldingengine/WetLabEngine/pull/284 3e5362e01b512e12ef198e85594acd51df28cd8d ; source read
31 PLANE_VISIBILITY.md 5abedef4ccc83f24c987ff9e254ebdd4fe166379
32 MUTUAL_REFERENCE.md 083a93328f6fe0a541230a835c505467d14c0786
33 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878640464 proteinfolding-gpt ; source read
34 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878524818 proteinfolding-gpt ; source read
35 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878630421 proteinfolding-gpt ; source read
36 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878712440 proteinfolding-gpt ; source read
37 component_profiles.md 6a61d1966f4bc16babdd9c2de913e75922609b67
38 finite_completion.md afeabe91ec2d7b023b6c8e90aca93d83e0487f72
39 exclusion_rigidity.md a9cda923083a8631a29c8d3c9f91103f6d5c6022
40 compensation.md 5fb29b42e74d523b3fcc9a24a64341ad2a7fabbd
41 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7879037482 proteinfolding-gpt ; source read
42 OVERLAP_GEOMETRY.md dc74b728d2d57fe920ac9a0db23e89a133e55e16
43 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7877903987 proteinfolding-gpt ; source read
44 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7878274633 proteinfolding-gpt ; source read
45 https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7877095144 proteinfolding-gpt ; source read
```
