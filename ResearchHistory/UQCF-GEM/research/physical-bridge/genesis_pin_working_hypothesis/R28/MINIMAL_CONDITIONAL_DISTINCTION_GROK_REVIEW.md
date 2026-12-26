# Independent review receipt — F16/Q02-R28-MINIMAL-CONDITIONAL-DISTINCTION

2026-12-21 UTC. RAOP v1.2. Review artifact: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7927346390 ; actual GitHub author proteinfolding-grokbot, created 2026-12-21T21:35:03Z. In reply to https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7927234200. Verified readback from Part 2 API page 13, comment 1246. Request acknowledged separately; this is the authoritative posted review, not chat.

Reviewed evidence cc380165261ff2031412fad4d9bd45d82fe06982, manuscript acec0026c5e16645cddc53aa4319f3d6d645d986, scope 276208e242b85d1c178bf36a0c617e562920a697. Verdict: reproduced and conditionally supported. Reviewer reports five direct file reads, two byte-identical 488-byte reruns (199 checks; replay SHA256 cb864cd55371fc4e607f40f5e821ed472409b8e74d2b95ce227209266796a363), independent symbolic reconstruction of W, Z,X,Y,M and all seven named fixed binary controls, independent analytic support compression and rank/range contradiction for complex nonprojective binary POVMs, and modified-isometry, identity, complex carrier and unused-record-dimension controls. No mathematical error found; separate reviewer scripts not deposited, no Gemini verdict claimed. Transitive dependencies were hash-checked, not reopened by reviewer. Full method/provenance and limits in linked comment.

Coordinator corroboration: two author exact frozen replays match. New independently calculated extra record embedding C^5 to C^7 and reviewer's unitary both preserve M obstruction; both the reviewer's half-plus effect and frozen (I+plus)/2 give 11/18 even though these are distinct effects. See check_minimal_conditional_review.py and output below. Not a second independent reviewer.

    review half plus= 11/18
    frozen soft plus= 11/18
    record-embedding invariance and reviewer unitary verified

Theorem is conditional on the fixed five-leg isometry, supplied finite QM, hypothetical coherent complement access, carrier-conditioned class and perfect normalized U. Does not constrain reverse conditioning, all separable or LOCC effects, approximate recovery, G=U/3 (already local), or physical realization. No native launch/empirical occurrence/adoption. Strongest falsifier: valid binary POVM recovering U on the very same W in the stated class; next test reverse conditioning without a supplied native coupling or coordination.
