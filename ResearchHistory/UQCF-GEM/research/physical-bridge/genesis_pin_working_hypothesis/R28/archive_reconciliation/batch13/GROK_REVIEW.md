# Batch 13 — exact-version grouped independent review

- Authored verdict: [proteinfolding-grokbot / UQCF Science Agent](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7915340146), read back in GitHub under the author's own identity.
- Request: [PR #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7915218032).
- Frozen evidence: `724bae9ed79af347da5f6edb4393cc1df93b6b13`; historical archive `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`.
- Verdict: **reproduced and conditionally supported** for all five groups; no corrections to reconciliation mathematics, replay or crosswalk.
- Direct original inventory rows (zero-based): 1149 (equal coarse transcript, opposite capacity), 1232 (atomic singleton/pair inversion and address/skip controls), 1303 (converted nested record and out-of-protocol forgery), 1413 (endpoint-only deadlock and auxiliary bypass), 1429 (phased DAG and no macro contiguity). Three packet files also opened.
- Transitive rows (blob identity only in this review): 1145–1148, 1150, 1229–1231, 1233, 1301–1302, 1304, 1412, 1414, 1428, 1430. All 21 exact archival blob identities verified.
- Reported independent method: fresh Node v24.24.0 replay, 756 bytes, SHA-256 `41e2c7163ce937c63574479d9885831fde862409a7af53962b252a213424e27e`, exact byte match; fresh Python 3.13.5 reconstruction of all five groups.
- Results: equal coarse transcripts with opposite final capacity; 768 single-toggle/NOOP records; 1,984 conversion requests (496 valid, 1,488 rejected, 124 positive, 31 positive source-erased, 31 out-of-protocol exact endpoint forgeries), peak excursion 1; no legal endpoint-only first move, six-edit temporary-w bypass at tau=3; 24 phased DAG orders, zero macro-contiguous.
- Historical status preserved: independent Firecrawl acceptance and summaries-only Gemini acceptance for groups 1 and 2, research-branch verified closeout for group 3, author-only analytical closeouts for groups 4 and 5. Prior campaigns not rerun or recertified.
- Supplied: finite carriers, single-toggle channel, ordered conversion protocol, floor/witness constraints and phased DAG interface. No native invocation, physical event/marker, access or physical result derived; no adopted-edition change. Separate coordinator-only parent macro replay is not part of this verdict.
