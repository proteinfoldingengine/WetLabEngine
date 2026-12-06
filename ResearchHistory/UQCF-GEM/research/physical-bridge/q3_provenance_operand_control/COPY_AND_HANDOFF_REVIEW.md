# Independent adversarial model review: q3 P1 source-copy and handoff ambiguity

**Date:** 2026-12-06 America/Phoenix. **Result:** Gemini 3.1 Pro Preview **ACCEPTED** the scoped [COPY_AND_HANDOFF_RESULT.md](COPY_AND_HANDOFF_RESULT.md) argument, with explicit limitations and a named symmetry premise. This is an **AI independent argument review and reproducibility audit**, not human peer review, a physical experiment, or a proof that the Genesis Pin exists.

## Pinned science and source

- Immutable author science commit: `256540c01dcaa0266a0c30c440524aeee2b655a7`
- Immutable review workflow commit: `97d5025bb0d01a3b7ff983ab854b0a5e77ae9c06`
- [Original GitHub Actions review + audit run 47670416110, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47670416110)
- `gemini-3.1-pro-preview`, requested and returned model both matched.
- Prompt SHA-256 `01fa196c85263c88863939f57c875fc91957ed0f53e4596b5d805dcbd572337a`; raw response SHA-256 `0b7b2ad291586d3f48be59b0672356a91b05efc391b3ebe24e47c10b69be29a6`.
- [Review runner script](https://github.com/proteinfoldingengine/WetLabEngine/blob/research/uqcf-q3-provenance-operand-control-20261206/.github/scripts/uqcf_q3_p1_handoff_review.py) and [workflow](https://github.com/proteinfoldingengine/WetLabEngine/blob/research/uqcf-q3-provenance-operand-control-20261206/.github/workflows/uqcf-q3-p1-handoff-review.yml). The runner compared exact source files byte-for-byte to the pinned science commit before re-running all three original-source tests and reconstructing the reviewer request.

## Independently checked and accepted findings

1. The old q3 `clear_role` operation really performs the four membership changes in the fixed A frame19–23: add role1@site6, add role1@site8, remove role3@site8, remove role3@site6. The original v16.53 source and independent historical verifier were pinned and replayed.
2. For an extensive original site-grade `g_a=a e6+(1-a)e8`, summing its full grade over every active role produces the exact **nonconserving diagnostic** sequence `1,1+a,2,1+a,1`. That is invalid double-counting of overlapping role views if read as *exclusive custody*, **not a physically measured clone or a quantum no-cloning violation**.
3. Two explicit **counterfactual** nonnegative ownership allocations (handoff when the new role first receives membership versus when the old role later releases it) both conserve every original site unit, match the same stock support transcript and same endpoints, and differ during overlap. Thus support+conservation do not uniquely determine grade handoff semantics.
4. All quarter-grid counts `5,8,9,8,5` of conserved role allocations at the simultaneous overlap were accepted, together with the all-real interval proof.
5. P1 nearest-retained-ancestor pushforward maps both pure e6/e8 sources to e5. The **nonexistence of a deterministic integral equivariant singleton lift** assumes source leaves6 and8 are interchangeable under the **uncolored** symmetry. If site labels/slot indices are instead taken as native physical identities, that symmetry is broken; any such asymmetry must be explicitly stated as a premise, not derived by this theorem.

The review's `counterexamples` section describes the **successful rejecting controls** for incorrect automatic-custody/unique-handoff hypotheses, not counterexamples refuting the scoped theorem. The review's `missing_assumptions` names the **conditional leaf-label symmetry premise**, which is now deliberately highlighted above rather than hidden.

## Strict provenance limits acknowledged

- The grade `g` and exclusive-owner allocation `w` are post-hoc mathematical diagnostics. The historical q3 worker neither accepts nor updates them. It genuinely consumes retained **membership support**, not P1 original-site identity.
- The exclusive-owner w constraint is not interchangeable with a compatible P1 cover of overlapping grade views. Shared views can legitimately report the same global unit; their marginal amounts cannot be summed as disjoint physical inventories.
- The stock support-copy step does not itself carry a unique original-unit custody record through a physically justified handoff. No original provenance-aware native reader, autonomous initial act, quantum measurement or emergent geometry law is established.
- Review disposition `native_bridge_status=NOT_DERIVED`; user-science claim remains draft/unmerged pending any further human/domain review.

## Immutable artifact audit

The review job and separate audit job both completed **SUCCESS** in run 47670416110, original reviewer output preserved unchanged. Both original artifact ZIPs were independently downloaded, hashed, and compared with the respective Actions uploader digests:

- Review evidence ZIP artifact **15996113042**, size **83019 bytes**, SHA-256 `508953b2dbf4990c775ae0391120ca5c2e3f38a243f7bdad3e3b243b823f4b12`.
- Publication audit ZIP artifact **15996732229**, size **836 bytes**, SHA-256 `5a2189ec9086f613253dfb1f0db017a8cd4e997f1bb848f36336fe2295e44ea6`.
- Audit `publication.json` binds original science commit, workflow git OID, run ID and attempt, with exact SHA-256 of every raw reviewer artifact. The crucial hashes include `verdict.json` `36c8a2dbbbd5323c898159c6210f39dc4cc1df74b277bf01ab67413a46b1e5c3`, `response.json` `0b7b2ad291586d3f48be59b0672356a91b05efc391b3ebe24e47c10b69be29a6`, `request.json` `4cf9e763db2ad5fb139dab30c99ea601075114adf0c7e88434096364eb0dc28b`, `q3-grade-copy.json` `8d869e88b6331d07ca279dcd49585ca858db336124fc34c054c79d78511cb228` and `q3-handoff-ambiguity.json` `cf89f49871d95dd2cc1da50630733bf464fe261e4d2dbdfb555673c604c966b4`.

**Failure history:** The first new independent-review workflow attempt [47670271845](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47670271845) failed BEFORE contacting Gemini due to a reviewer harness looking for a diagnostic flag in the wrong JSON output. It preserved a sanitized KeyError artifact. The reviewer harness alone was corrected and rerun without changing any pinned science files, producing the accepted fully audited result above. The earlier grade-copy experimental assertion failure [47669762182](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47669762182) and subsequent corrected successful run [47669791857](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47669791857) remain separately visible.

**Scientific disposition:** finite conditional mathematical result REPRODUCED + independent AI reviewed with explicit assumptions; **original-grade-to-native-consumer physical bridge NOT_DERIVED**, scientific_breakthrough=false. Draft PR #230 should remain unmerged until domain-appropriate review and provenance audit.
