# Independent review and publication receipt

Gemini 3.1 Pro accepted the scoped [v15.14 analysis](V1514_BRANCH_PROVENANCE.md) at science commit `a78a6b96f919739c701bab1ec16008e403d91fad`. The raw request, response and replay are from [run 47710730216, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47710730216) at `39c3da77e8354b15b66ed48b2ee62bf5af422594`. The initial separate audit's byte-exact replay check did not close. [Separate audit run 47710900379, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47710900379) used that original raw artifact without another reviewer call, replayed the pinned science and archive, and compared after normalizing **only** signed zero in numeric output. Independent readback reconstructed the original assembled prompt byte for byte from the immutable science files and observed the same signed-zero-only local replay difference. The archive, proof, verdict, raw packet and scientific numeric values were not changed. Both GitHub artifact ZIP digests and each raw member hash matched the audited manifest.

The scoped acceptance concerns the exact post-selection sector guard, both-branch identity, and the supplied preparation/sector/provenance controls. The review text loosely says a single realized branch contributes zero; more precisely **a passing branch** contributes zero exterior weight in the ideal test, while a rejected branch can contribute positive exterior weight. A vanishing-probability branch contributes zero but is not a successful call. A1 and B1 ordering equivalence here comes from their own disjoint operators, not from B2's separately proved commutation with prior projectors. No necessity of a physical witness of any particular form is established. The verified result does not bind the P1 cut, initiate a native event, or derive quantum information transfer from first principles.

Review artifact ID: 16013530169. Verified publication artifact ID: 16012314268. Verified publication ZIP SHA-256: `3bde7bc33070871d33cdda37e66f6ecfae271c70b3de547d275f2923675c45cd`.

```json
{
  "artifact_sha256": {
    "identity.json": "e6eff690b2dea0e72575f65c00f41372fa9f3869688eb374e7bff17b93d5502d",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "7bf48911dde304d5d172eb7fa7516c285dd68b7fb7f9bad8febc0e1b42e0cbd0",
    "replay.json": "23259eccf267e840a43836b81671bd38cb997e414125db6a4200a52de9f70d2f",
    "request.json": "38da272cca82185936add8c5399c9ed24e0d2b00314cb275d5af867d16bc3555",
    "response.json": "e5be1c3a4705d77255fb384d1afea2f026953ed282cf305a7d7694a032a9083a",
    "review.txt": "156a97744108c258e629f4325eab71510d9ca1bcc9fc08363a46ee385003e46a",
    "v1514_branch_provenance.json": "28934778bacc6df9c23616a70e567fa522d35cb39c098ffdc01158e28dcd18c6",
    "verdict.json": "e5c4e6855f5689964fb10da981c37bc1a8cc3900c1f2240505cd4c5f0628b6e7"
  },
  "audit_attempt": "1",
  "audit_head": "3541df841a09a04a767f71c2c054ebc6c875272c",
  "audit_run_id": "47710900379",
  "local_replay_sha256": "979bfab6207c2956297242fc1232a720a7aa81e3d4bfedd1a189955a16ea3eef",
  "normalized_replay_sha256": "360736f9984118651f35ba182a4516850d83ce92c2bbebd2f20d978faf8db81c",
  "raw_review_replay_sha256": "28934778bacc6df9c23616a70e567fa522d35cb39c098ffdc01158e28dcd18c6",
  "review_attempt": "1",
  "review_head": "39c3da77e8354b15b66ed48b2ee62bf5af422594",
  "review_run_id": "47710730216",
  "review_verdict": "ACCEPTED",
  "review_zip_sha256": "a8b7c0c2606867ce8a1d5f57b469d02e1e6523e75602bdceb57c6e7574e7f8d4",
  "science_sha": "a78a6b96f919739c701bab1ec16008e403d91fad"
}
```
