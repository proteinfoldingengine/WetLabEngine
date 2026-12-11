# Workspace recovery record

During packaging on 2026-12-11, the shared execution workspace disappeared. Commands succeeded from /, but the task directory no longer existed. No new scientific module had been executed, and no external review of this screen had started.

The review scope and original-source manifest had already been committed and read back at 58cc031ac0d3ddaec7187a61c48ac55322179d73. Those exact bytes were restored without modification.

All 103 distinct original Git blobs were recovered through the GitHub connector. They restored all 118 manifested paths. Every recovered path was checked against the frozen byte count, SHA-256 and Git blob identity. Original sources remained unchanged. The two existing review-client helper files were also restored from their pinned retrieved bytes.

The report manuscripts and review infrastructure were reconstructed from the source findings and review record available in the active conversation. They are new final text versions, not claimed byte-identical copies of lost draft manuscripts. Earlier draft hashes do not certify these reconstructed texts. The same-model review notes explicitly retain their scope and qualifications.

The external reviewer receives the actual final frozen packet, including this recovery record, all unchanged original sources, corrected manuscripts and infrastructure. Local preparation and the subsequent Actions integrity check apply freshly to these bytes. The workflow also compares originals with the pinned source Git tree and the source manifest with the frozen scope commit.

This incident changed packaging provenance, not the scientific source snapshot or acceptance criterion. No previously reported scientific execution is reconstructed or attributed to the new packet.
