# Screening Batch 85

[Inventory](https://github.com/proteinfolding-grokbot/retained-atlas/blob/0299aa5ada51e083584468e6a0f875bc8ef3be84/docs/research-documents.json) · [Changes](status.json) · [Ledger](ledger.json)

Screened 693 distinct content groups across 749 locations, totaling 77,223,981 bytes of distinct source material. These are 664 Markdown documents and 29 PDF files. This pass supplies no independent review credit. It excludes rows 455 and 537 (placeholder text) and 1365, 1366 and 1833 (failed exports). Related material cannot authenticate missing originals.

For each index in rows.json concatenate the inventory collection root with the document path. Download the original bytes as ROW.md or ROW.pdf. Run `python screen.py cache research-documents.json` here with Poppler pdftotext. The script verifies byte lengths and Git blob identities. It reads Markdown as UTF-8 and examines PDF text only. Figures and equations may be missing from text extraction. Counts can vary with extractor version.

Ledger columns are row, Git blob, bytes, extracted characters, and four overlapping regex counts in script order. 231 records mention possible challenges, 209 mention revisions, 451 mention assumptions and 10 mention missing material or placeholders. These are follow-up cues. No claim is validated by a hit or cleared by its absence. The separate [RD-8 analysis](README.md) awaits independent review.
