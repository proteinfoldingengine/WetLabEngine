# GC14 and GC15 exact review receipts

The reviewed proof versions are frozen at the commit IDs below. The coordinator checked the five Git blobs and every SHA256SUMS entry per packet and replayed the frozen verifier with CPython 3.12.16. Both frozen outputs matched byte for byte with empty stderr. The independent reviewer additionally rebuilt selected geometry. Neither review covers a physical occurrence or changes adoption.

## GC14

Evidence `26ee58a799a59e6f8e4269d7bfedad895946b33f`. Scope `24912c016cde8c63ccbfad85a7913c4c0cc1de79`. Review disposition reproduced and conditionally supported. [Review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8078595200), body SHA256 `4dc5c331c0404fb0f99a52720682f63c92e25ba5137753c2078036c39f147c30`. Replay SHA256 `8f416d2f2d0d6669224d1948cc313167c3a633a6cecb4f4be13fc508891659aa`.

## GC15

Evidence `6ad16c214849bf71aa251c2dbac6c2fe882a2a50`. Scope `7c38d8b6c842c749268cf6b7c17b9683996af2fd`. Review disposition reproduced and conditionally supported. [Review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8078776024), body SHA256 `1086995285bd4b6f636eeb20cc5af691ac1f4ad0ca1077093f2fb5e6c99e8109`. Replay SHA256 `6cffff4b420553860a90297c2d9023dd9376b82432c12e06d7db8dec81195d53`.

GC14 rebuilt distinct cuts through r=7, with the r=8 rebuild unfinished; GC15 rebuilt distinct cuts through r=6. Both author scripts checked through r=8 with the stated narrower finite coverage. Analytic proofs carry the general claims.
