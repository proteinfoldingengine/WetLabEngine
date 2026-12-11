# Receipt-to-packet caller audit

## Scope and outcome

The source inspected is the complete 15-file Python subtree
`ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/` at
`0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. The frozen PR283 manifest binds its
individual paths and bytes.

**A real endpoint-producing operation exists. The inspected subtree does not
bind an actual v16.26 loss receipt to that operation or adopt its replacement
path into the actual receipt's full state.** This is a bounded source finding,
not an archive-wide absence or physical impossibility theorem.

This follows up the new Part 2 endpoint-free construction:
<https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7632196675>.
It does not repeat the earlier direct-`clip` refusal as if that excluded the
enclosing `layers` construction. New replay scope:
`254bc28d54d5913bb3c35545c6708d0ea477841a`.

## 1. The inherited endpoint producer is substantive

`mechanisms.py`, `packet_family`, lines 24–36:

1. The supplied current root rows become `a`.
2. Each of two legs starts as `Path(a)`.
3. While a leg's cover exceeds the supplied cap `p['q']`, `cover(leg.last)`
   computes an original minimum-cover witness. The first or last ordered pair
   from that witness is passed to the original `Path.packet`.
4. Both lower endpoints are therefore constructed internally from `a` and the
   cap. No endpoint argument is used in this branch.
5. The first leg is reversed, joined to the second, and passed to original
   `clip`. The clipped path is returned through `result`.

Thus `produce → packet_family(kind='layers') → cover → Path.packet → clip`
is an existing source call chain. A manual use of that public interface is a
conditional invocation of real code, not a newly written packet implementation.
The actual-source association, cap source, family selection, invocation,
orientation and adoption still require separate provenance.

The four direct `packet` call sites are exactly:

| Caller | Lines | Operand source |
| --- | --- | --- |
| `packet_family`, `packet` case | mechanisms.py 14 | `identity[3]` supplied pair |
| `packet_family`, `double_packet` case | mechanisms.py 17 | `identity[3]` supplied pair list |
| `packet_family`, `layers` case | mechanisms.py 31 | First/last ordered pair of the computed minimum cover |
| `shadow` | model.py 101 | Caller-supplied pair, or first two labels of computed minimum cover |

`Path.packet` (model.py 70–73) retains its operands while `toggle` (45–52)
commits each changed state into that Path object's `vertices`. These internal
commits deserve credit. They do not identify the constructed Path with the
original receipt's full continuing state.

## 2. The original upstream source is a campaign identity

`mechanisms.produce` (325–336) unpacks the already supplied identity and selects
M1 when its family tag equals `'M1'`. The M1 `layers` case is selected by the
already supplied `p['kind']`.

In the inspected subtree, the only non-test direct caller of `produce` is
`campaign.run_shard` at campaign.py 101. Its input comes from the explicitly
enumerated, independently reconstructed and frozen campaign cases (65–101).
The M1 producer enumeration in `universe.m1` (30–54) makes singleton-root/tail
configurations and supplies the M1/layers tags, cap 3, and prescribed peak. It
does not consume an actual v16.26 event receipt.

The new six-vertex receipt construction uses different inputs and caps 1 or 2;
it is outside that original M1 enumeration. This does not invalidate a directly
checked new input to the unchanged function. It must be labelled a new bounded
test, with its own declared inputs and verification, rather than original
campaign coverage.

No imported v16.26 producer, nor literal receipt field `trigger`, `tau_before`
or `tau_after`, appears in the full 15-file subtree. This absence is additional
source evidence, not a claim that every semantically equivalent representation
in every possible source file has been excluded.

## 3. Original output consumers verify and preserve route certificates

`campaign.run_shard` passes the result into original `verify_record` (101),
serializes it (104), and accumulates mechanism diagnostics (105–110). It does
not use an M1 endpoint as a new native tree/view state or call another physical
consumer with it.

The test callers (`tests/test_task2.py`, `test_task3.py`, `test_review.py`)
generate identities, inspect outputs, and test verifier rejection. They are
tests of route constructors, not an original event-to-receiver dispatcher.

`publication.py` reconstructs/verifies archived identities and records and
counts mechanism witnesses, including layer and nested-path facts.
`preserve.py` archives those artifacts. File publication is actual evidence
adoption but is not receiver-state adoption under the declared scientific
interface. `development.py` runs and records unit tests.

The source has a genuine full-state path consumer in M9 `native`
(mechanisms.py 296–322). Its producer is fixed to `guards(parentcase)` with
family M6 (299–300), not to M1/layers. It constructs fresh canonical nodes,
supports and current masks (301–306), executes `clear_role` as required, and
adopts root changes into `current` (307–318). The current code does not take an
arbitrary old native tree, authentic loss receipt, or an M1 path and bind them
to this consumer. Changing that parent call or supplying such an adapter
would be a new composition.

`inherited_binding.load_clearance` (13–34) reads the pinned v16.53 source and
loads `clear_role`. This is the only source-named imported scientific writer
outside the v16.54 subtree. It provides no reverse invocation from v16.26
receipts into M1. Its actual returned callable is `module.clear_role`, not an
event dispatcher or M1 path adopter. No further imported native consumer of
the M1 result is named by this call graph.

## 4. A replacement path is not rooted at its actual peak input

Let `a` be the input state to a terminating active M1/layers invocation, with
`tau(a)>q`. In `clip` (model.py 104–115), the loop terminates only when every
returned state has cover at most `q`. Therefore **the original peak input `a`
is absent from the returned path**, since its cover exceeds `q`.

In the reported active receipt fixture, the adopted projection is Z, with
cover 2 and old cap 1. The generated cap-1 path connects two internally
constructed endpoints and excludes Z. Identifying its endpoint with a desired
post-loss repair does not establish that a live state advanced from Z to that
endpoint. Likewise, orienting the path so that its first endpoint equals the
actual old projection gives a precommit compensation certificate; it cannot
retroactively establish that the compensation already occurred before an
accepted loss.

Two routes remain open in principle:

- An original consumer authenticates the receipt, chooses the proper endpoint
  and adopts a source-event-preserving update from the current state.
- An original enclosing transition binds the event as its pending internal
  step and actually executes the compensation and loss in the required order.

Neither is implemented by the inspected M1 caller/consumer chain. The cause of
an already accepted occurrence is not being demanded again; what is missing
is its typed association with a native continuation.

## 5. Original verifier scope

`verifier._verify_record` (416 onward) requires a complete M1 identity including
`p['k']`, `p['a']`, `p['q']` and `choice['peak']`. The minimal identity quoted in
the exploratory thread is sufficient for `produce` but is not sufficient for
`verify_record`. A new bounded replay can supply explicitly declared palette,
floor and peak metadata to check the unchanged output under the original
verifier; those verification parameters must be disclosed.

`_full_trace_contract` (713–727) independently reconstructs both ordered legs
and the prescribed clipping. It tests route construction, including its
orientation, and does not convert the route into an event-bound execution.
Reversing an output path as a diagnostic is therefore distinct from claiming
the unchanged original producer emitted that orientation.

## Key source identities

| File | Git blob |
| --- | --- |
| mechanisms.py | ab3541cba29d5e1ebd4fe6c56128daf020c1a81f |
| model.py | a4a6407990c36084ab3b6e8e7da9022a4f9d63a8 |
| universe.py | 517ab8e20bc364c106e9a9b3ffaac23dc3a3b258 |
| campaign.py | 734503b5c127f3085758099aee75d6aa837f6b7c |
| verifier.py | e19999dfd46cd134d8191a59da7b8bf2cdb74b43 |
| inherited_binding.py | 528d40b034d670b1ace3c4d75d84d62df3cef923 |

All exact paths and SHA-256 digests are in the preserved source manifest.
