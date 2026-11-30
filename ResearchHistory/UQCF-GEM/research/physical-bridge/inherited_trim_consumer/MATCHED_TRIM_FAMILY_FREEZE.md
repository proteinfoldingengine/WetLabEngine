# Prospective validation freeze: matched-trim cancellation family

Date: 2026-11-30 America/Phoenix.

Status: prospective validation contract after disclosed exploration; no new result is
credited until independent production, independent reconstruction, rejecting controls,
Gemini review, publication audit and immutable readback succeed.

## Previously known exploratory finding

PR #111 comment 7292530117 disclosed an unreviewed inline script and the following
already-known observations: the existing v16.52 archive has 7,236 cases; the script
reported 96 matched trim/helper incidences, all 96 cancellation splices accepted with
the stock peak and endpoint, seven incidences with a first-ever continuously retained
descendant acquisition, and no changed local holding word outside the source root.
Case 4773 was reported as a zero-excursion four-receiver control. These counts and case
identities are exploratory expectations, not preregistered discoveries.

## Frozen resource and domain

- Archive: `demos/v16.52-recursive-ternary-composition/evidence/science/scientific/CERTIFICATE.json.gz`.
- Required archive SHA-256: `374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9`.
- Required case count and order: exactly the 7,236 cases in the archive, byte-bound to
  the unmodified v16.52 `producer.specs()` order.
- Only successful stored paths are candidates. Failed cases remain in the domain and
  are checked but cannot supply an accepted splice.
- No new helper, donor, source, destination, frame or receiver is chosen.

## Frozen matched-incidence contract

For one stored path `P`, a match is an observed top-level deletion of label `y` at
subtree root `a`, followed by a stock `replace_role` call on that same subtree whose
destination is `y`, with at least one proper descendant in the donor support and no
`y` anywhere in the subtree between the deletion and call input. The producer records
the original call dynamically. The checker must reconstruct the call statically from
the entire stored state transition sequence and must not import the producer or its
dynamic capture function.

The cancellation splice removes the deletion step and the call's first re-addition of
`y` at `a`, keeps that bit present in every intervening table, and leaves every other
stored edit in its original order. The splice must pass the unmodified inherited
`verifier.path_check` with the exact stock start, canonical endpoint and peak tuple.

A `fresh_tip` is a proper donor-supported descendant that never holds `y` through the
call input and holds `y` at every stored frame after the call completes. Local holding
words are the duplicate-compressed sequences of exact label sets at each site.

## Frozen outputs

The complete sorted record set contains case index, deletion frame, call frame, source
root, donor, label, donor-supported sites, fresh tips, and stock/splice peaks. The
primary comparisons are:

1. producer and checker reconstruct exactly the same complete record set;
2. every splice is verifier-admitted with identical peak and endpoint;
3. every non-source site's complete local holding word is identical;
4. all fresh-tip cases are reported, not selected after verification.

The previously disclosed 96/7 counts are explicit expected outcomes. A different
count, record identity, rejection, peak, endpoint or non-source word is `REVISE`, not a
reason to change this contract.

## Independence and rejecting controls

The producer may reuse the already-published dynamic call capture in `audit.py`. The
checker must independently scan raw path transitions, simulate the `replace_role`
primitive from the call input, reconstruct all qualifying deletions and splices, and
require exact JSON-record equality. It may use the unmodified inherited verifier as a
separate admission oracle but may not call the campaign producer or `audit.capture`.

The checker must reject at least: a missing record, a duplicated record, a substituted
case identity, a wrong peak, a wrong fresh-tip set, a wrong archive digest, and a
splice with a changed non-source word or invalid primitive sequence.

## Claim boundary and stopping rule

Success establishes a bounded archive theorem: in this exact matched-trim family,
descendant holding histories do not certify that the matched source-root deletion
occurred. It does not prove the result for all contractions, all carriers, simultaneous
cancellations, or non-table state. The literal scheduled stock guard can still require
the vacancy. No software verifier, path log or holding word is promoted to a physical
receiver. Actual-event identification, receiver ownership/access and the native
event/state/record correspondence remain open.

Execute once on GitHub after this freeze. Preserve failures and raw reviewer evidence.
Do not change the domain or expected outcomes after execution.
