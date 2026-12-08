# M1 receiver guard: independent review and verified evidence

Gemini 3.1 Pro preview returned **ACCEPTED** on science `99c2d99a61e022c0cf0218fc6f8796ee3b2b5874`; workflow and workflow Git OID `8d195f156587fcaec280557593b5aad076967823`; [Actions run 47816110959](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47816110959), attempt 1. Both the review and separate replay/publication audit jobs concluded success. No counterexamples or missing assumptions recorded.

| Evidence | SHA-256 |
| --- | --- |
| [Review ZIP 16056159842](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47816110959/artifacts/16056159842) | `e11423b05e39381e4d1715e76d55374e2eba437a6b383158debf729624f0cee9` |
| [Publication ZIP 16057094188](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47816110959/artifacts/16057094188) | `00c62de5df0190ec7bbb5094b63bf924b78e7da5098aa5a70e9e723e3d9d340f` |
| Raw model response | `55cb9fbaaf1ec619a9db8d87ab14f6d1c19e245b80f480586e48a9e68141b51e` |
| Exact prompt | `f9fc623608b9d5bbaa381127415a0fca4427d72033c621e10f15ec8093a0a2f2` |

Both downloaded ZIPs matched GitHub’s digests. Every review member matched the separate publication manifest. Pin hashes, locally reproduced replay bytes, reconstructed prompt and exact request, model identity, raw single completed candidate and parsed verdict were independently verified. 98 verifier-passing traced arms and bounded direct cover checks (680 tables; 1,368 ordered-pair cases).

In the original M1 ascending leg, the first packet's write to an identical-start receiver makes it suppress an otherwise identical second write. A matched receiver-only membership intervention reverses suppression while leaving the current minimum-cover family unchanged. The normal form explains why what the receiver reads **does not select the second packet**: within a leg its sequence is determined entirely by the lex-least initial cover; the packet target stays fixed. The proof assumes pair membership in a minimum cover for the bijection (not arbitrary supplied pairs). This is actual in-call local membership use; both receivers finish with the same membership. No source-authenticated custody, physically justified event, unique lasting geometry or quantum transfer was derived.
