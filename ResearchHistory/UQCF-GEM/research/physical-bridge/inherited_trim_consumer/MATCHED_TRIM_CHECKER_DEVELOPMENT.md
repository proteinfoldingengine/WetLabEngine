# Matched-trim checker development record

Date: 2026-11-30 America/Phoenix.

This note preserves adverse local preflight evidence before the prospectively frozen
GitHub execution.  None of these local runs is credited as the campaign result.

1. The first checker draft attempted to delimit the outer transport phase with
   successful-case `trace` records.  The frozen archive does not store those traces;
   it reconstructed zero records against the disclosed 96-record producer output and
   stopped on exact-record inequality.
2. The second draft scanned raw one-bit deletions but initially counted donor cleanup
   inside `replace_role` as source trims.  It reconstructed 8,355 records, including
   5,109 records marked fresh, and stopped on exact-record inequality.  This was a
   checker defect, not evidence against the scientific claim.
3. The corrected checker recognizes an outer `replace_role` solely from the complete
   stored transition sequence: the source is a direct child of the global root, all
   donor incidences in that subtree are added to the destination in preorder, and the
   same donor incidences are removed in reverse order.  It separately excludes those
   reverse-half removals before recognizing a direct-child `change(..., add=False)`
   as a source trim.  It does not import the campaign producer, the stock producer or
   `audit.capture`; the inherited independent verifier remains the admission oracle
   permitted by the freeze.

The corrected local preflight reproduced the disclosed 96 records and seven
fresh-tip records exactly under a second hash seed and passed the eight frozen
rejecting controls.  That preflight only tests the frozen implementation.  Scientific
credit requires the later single GitHub execution, independent Gemini review,
publication audit and immutable readback.
