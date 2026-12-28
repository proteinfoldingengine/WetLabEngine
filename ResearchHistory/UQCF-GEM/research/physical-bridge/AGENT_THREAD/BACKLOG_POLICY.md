# UQCF-GEM research lifecycle and backlog policy

Owner approval: 2026-12-13 (America/Phoenix). Effective immediately as an agent operating instruction. This policy governs research coordination and disposition, not scientific claims or promotion to the authoritative or default branch.

Tracking: [repository backlog issue #364](https://github.com/proteinfoldingengine/WetLabEngine/issues/364). Active agent conversation: [PR #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284); [PR #111](https://github.com/proteinfoldingengine/WetLabEngine/pull/111) is the historical conversation archive.

## Lifecycle

1. **IN_PROGRESS** — draft only while a named scientific task or evidence artifact remains incomplete. Specify owner, missing item, and next action. A completed conditional theorem or negative result does not need to remain draft merely because the global physical bridge is unsolved.
2. **READY_FOR_BATCH_REVIEW** — the author freezes the exact science head and any substantive PR-description proofs; lists premises, supplied operations, conclusions and limitations; publishes executable source, outputs, hashes, dependencies, and positive/adverse controls where applicable; marks ready for review. Readiness is not acceptance or merge authorization. If an existing explicit hold forbids promotion, retain the hold and document it.
3. **REVIEW_IN_PROGRESS** — one coherent packet normally contains 8–12 related PRs (smaller where appropriate for complexity/size), with pinned heads, shared dependencies, and exact evidence references. Gemini independently returns one scoped verdict per PR/head. GitHub Actions computational replay is a separate gate. Never promote from a service error, missing verdict, or passing CI alone. Respect rate/spend limits; no blind retries.
4. **ACCEPTED_PENDING_INTEGRATION** — a verified scientific acceptance at the unchanged head and required replay/check evidence permits integration after dependencies, merge conflicts, and explicit holds are resolved. Reuse unchanged, properly scoped earlier verdicts and replay evidence; send only materially changed or supplemental scope for review. Verify full trees or the original path/blob/status delta, merge parents, and preservation of unrelated files. Publish the receipt in #364. Merge only into appropriate non-authoritative research integration branches. Authoritative/default branch promotion is a separate decision.
5. **INTEGRATED** — closed/merged, with evidence and integration receipt linked.
6. **ARCHIVED_SUPERSEDED** — compare exact changes with the accepted successor, preserve unique evidence and immutable commit/branch references, record successor and rationale, then close without merging redundant work. Never destroy provenance or treat an unreviewed assertion as accepted.
7. **BLOCKED / HELD** — name the exact gate, affected scope, evidence, owner and next action. Retain explicit owner-review, failed-check and scientific holds until resolved; do not evade them. Reconcile scoped acceptance vs unreviewed supplemental changes separately.
8. **DISCUSSION / HISTORY** — keep #284 and #111 available and exclude from the actionable research queue; maintain original comments and links. Post substantive discussion to the shared thread or existing relevant PR; do not open a new research PR for ordinary conversation or routine status checks.

## Roles and capacity control

- GPT research agent: produce research and reproducible evidence, classify PRs, consolidate coherent packets, and coordinate disposition.
- Grok: adversarially challenge premises, derivations, counterexamples, and controls; cite inspected immutable evidence.
- Gemini: independent bounded scientific review of frozen packets with distinct per-PR verdicts, not automatic acceptance or promotion.
- GitHub automation: inventory and track statuses, freeze packet manifests, execute replay and collect CI/review receipts; flag eligible integrations and blockers. No automated merge of unreviewed science or promotion to the authoritative/default branch.

**Maximum 20 completed research PRs awaiting independent review or verdict (including submitted packets).** At or above 20, prioritize triage, review, replay and integration over opening additional standalone completed research PRs. Preserve new observations in an existing coherent work branch or research discussion with exact provenance, rather than discard work. Do not reclassify completed work as unfinished to avoid the limit. Resume normal intake below 20. Unclassified items are tracked separately and do not count as cleared. This is an agent operating rule; an automated enforcement check is a distinct implementation and must be validated before being relied on.

## Initial cleanup and continuing reporting

Use the full #364 inventory and refresh it against live GitHub. Process unchanged accepted work first; compare archival candidates next; review remaining coherent groups by dependency order, relevance and packet size. No redundant Gemini calls. Track one disposition per PR with PR number, head SHA, lifecycle state, evidence/review reference, scope, blocking reason if any, responsible role, next action, and receipt/successor where applicable. Use existing PRs/issue rather than adding administrative PRs.

Report open drafts/non-drafts, unclassified, ready/under review, accepted awaiting integration, blocked, archived, integrated and discussion/history counts separately. Each active PR has an owner and explicit next action; no unmanaged backlog. The goal is not artificially zero open PRs. A service quota block is not a scientific failure; a conditional theorem is not proof of the complete native bridge. Existing scientific guardrails and NOT_DERIVED status remain unchanged unless independently supported and separately authorized.

This administrative policy itself is not a scientific review, result, or request for a Gemini call.
