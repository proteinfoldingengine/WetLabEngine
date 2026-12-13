# Publication audit — frozen PR 355–362 review

Date: 2026-12-13 America/Phoenix.

## Frozen inputs

The review packet pins PRs 355–362 at their exact heads, from `1cb526840ef90b0f00dccafd82a09c64ae39c89d` through `d81ded36b5754202ac600fadf0d2f66e4bc72801`. The packet SHA-256 is `bc1e52fae028432cc382e840841100f2df256368fc5de69ff8ae9c0543bf4767`. The workflow definition and frozen local replay material are at `ec9c4b2ff8ebd9440b6edcee2841bcb598637e01`.

## Execution receipts

- GitHub Actions run 49138546487 completed successfully on attempt 1.
- Independent replay job 151157867924 completed successfully.
- Gemini review job 151158096001 completed successfully with model `gemini-3.1-pro-preview`.
- Review artifact 16686611197 SHA-256: `15ea8abd689c953de36eeade692a82e16a23bc29b63eea38ea5e3a80d189b40d`.
- Replay artifact 16686173927 SHA-256: `8358dba48f1aa75a8b53bd9888277439d4890468051ab81710aca5b79b221ac9`.

## Published evidence

- `review-manifest.json` SHA-256: `7e02e7136b656e0be8479dfa3100795bd4ae46a9b18db6adcef651951eda9d77`.
- `verdicts.json` SHA-256: `3dcb1f9f494817333b1d02ac6d45c73238282f1790324bc18b74649e70ad5b41`.
- `raw-response.json` SHA-256: `9ddb1e76677933a12569267b1e16b05b4e94d1d8f890f81b3fff16fff6b0f289`.
- `replay-report.json` SHA-256: `8ec3feaffc1e8350408d2c6e29d7f8553972634c3c2c6a4b0e190d22db67f4b3`.
- Complete hashes and numeric receipt identifiers are in `HASHES.json`.

The replay report records byte equality for every frozen deterministic output selected by the workflow and a passing manuscript cross-reference check. The Gemini response returned ACCEPTED for each of PRs 355–362, with separate derivation, assumptions and scope. No objections were returned.

## Scope audit

These verdicts accept the frozen conditional mathematics at its stated premises. They do not derive a native caller, autonomous initiation, target selection, the forward-only access restriction, a probability law for actual occurrence, or delivery to an initially uninformed receiver. PR357 remains a provisional working hypothesis. The Path-A native bridge remains NOT_DERIVED.

The earlier run 49132633395 reviewed only two PR358 claims and returned a terse ACCEPTED record; it is preserved under `../pr358/` but is not used alone as the whole-packet review. Run 49138546487 is the whole-packet review record.

No default branch or authoritative research branch merge is performed by this publication.
