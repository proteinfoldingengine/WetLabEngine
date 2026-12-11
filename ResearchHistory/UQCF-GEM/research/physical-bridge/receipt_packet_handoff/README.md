# Receipt-to-packet handoff

December 11, 2026 (America/Phoenix).

**Original M1 layers generates both lower-cover endpoints and a compensation route without a supplied repaired endpoint. The inspected original callers do not bind an actual accepted loss receipt to it or adopt the appropriate full receiver consequence. Native binding remains NOT_DERIVED.**

This reproduces the exploratory [Part 2 construction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7632196675) and sharpens its live-adoption boundary. It is an unnumbered bounded source trace and twelve-identity diagnostic, not full historical-stack certification.

## Existing source behavior

The original chain is `produce → packet_family(kind='layers') → cover → Path.packet → clip → result`. Two Path objects start at the supplied holding sets. Their computed minimum-cover pairs generate both endpoints internally, and clip produces a connecting route. Packet writes really update each temporary Path's vertices.

The audit passes the accepted v16.26 receipt's adopted root projection and old local cover into that constructor. It passes no repaired endpoint, receiver address, packet pair or gain. Incidence projection, cap transfer, case selection and invocation remain new audit wiring. Internal Path adoption is distinct from the original occurrence's full continuing state.

Snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) binds all originals; [CALLER_AUDIT.md](CALLER_AUDIT.md) traces callers and operands.

## Fixed diagnostic and results

Tree `p=(-1,0,0,0,1,1)`; indexed views are vertex bit masks.

| Quantity | Active | Quiet diagnostic |
| --- | --- | --- |
| Before masks | [1,23,47] | [5,23,43] |
| Source index / lost vertex | 2 / 2 | 0 / 2 |
| Adopted masks | [1,23,43] | [1,23,43] |
| Affected parent | 0 | 0 |
| Local cover / trigger | 1→2 / true | 2→2 / false |
| Global cover | 2→2 | 2→2 |

Six simultaneous view-label bijections transport views and actual source index, giving twelve identities. Source index differs between arms; this is not the older fixed-source matched pair. This diagnostic replaces no earlier structural or coherent quantum quiet family.

Write A=[1,23,47], Z=[1,23,43], B=[1,31,47], E=[1,31,43]. Their root projections are respectively
`({1,2},{1,2},{2})`,
`({1,2},{1},{2})`,
`({1,2},{1,2},{1,2})`,
and `({1,2},{1},{1,2})`.
Full-state overlays of M1 root routes are audit reconstructions.

| Check | Result |
| --- | --- |
| Original atomic and factor verification | All twelve accepted |
| Factor adoption, observed read-only | One atomic call; final state equals receipt.after in all twelve |
| Fully specified original M1 certificate verification | All twelve accepted |
| Active M1 output | A→B→E or reverse, cover 1 throughout |
| Active output orientation | Three forward and three reversed |
| Quiet M1 output | Singleton Z in all six |
| Actual active current state Z occurs in output | No, in all six |
| Actual history A→Z is an output prefix | No |
| Minimal and fully specified producer scientific outputs | Identical except identity metadata |
| Complete native example | Not established |

The abbreviated thread identity reaches the original producer but the original verifier refuses missing metadata (`a`). The separate validation identity supplies `k=3`, floors `[1,1,1]`, and peak 2 without supplying endpoints or a receiver. This is outside historical M1 enumeration (k=4..6, layers cap 3); generic verifier acceptance does not mean historical campaign membership.

Opposite-cap audit controls interchange nontrivial and stationary behavior on common Z. The original route verifier accepts both relative to the supplied cap; it does not authenticate cap provenance from the event. The independent checker rejects false receipt-cap binding. These are counterfactual controls, not authentic substitute histories.

Direct clip still refuses the active terminal peak; supplying the repaired endpoint makes it succeed circularly. M1 advances beyond that limitation by producing both lower endpoints itself.

[PRIMARY.json](primary/results/PRIMARY.json) contains complete outputs. [TRACE.json](primary/results/TRACE.json) preserves read-only calls and internal Path/factor adoption.

## Orientation does not complete live adoption

The authentic old root projection uniquely identifies A among the generated endpoints on this fixture. An analyst can orient the route toward E. The original output consumer does not make this comparison.

Active Z has cover 2; every returned state has cover 1. Thus Z is absent. More generally, an active terminating layers call with input cover above q cannot return that input in its cap-q path. This follows from clip's termination condition and is an interface property, not a general physical no-go.

The compensated route also changes the full event receipt:

| Transition | Local source edit | Local cover | Trigger |
| --- | --- | --- | --- |
| Actual A→Z | View 2: mask 47→43 | 1→2 | true |
| Compensated B→E | View 2: mask 47→43 | 1→1 | false |

Another view has already gained vertex 3 before the second loss. Original atomic/verifier confirm the distinction in all six presentations. The route preserves the local edit identifiers and source-row change, but substitutes a different full occurrence context.

A native pending-request handler could legitimately compensate before accepting its narrower loss receipt. That requires an original enclosing operation with that input contract. Alternatively, a downstream consumer could preserve realized A→Z and execute Z→E. Neither handoff is established by this inspected call graph. The accepted occurrence's origin is not being demanded again.

[Independent proof](independent/PROOF_AND_ADMISSION.md) · [Separate source review](REVIEW.md)

## Bounded caller findings

In the complete fifteen-file v16.54 Python subtree, the sole non-test direct produce caller is campaign.run_shard. It takes prepared campaign identities, verifies outputs and serializes certificates; it does not consume a v16.26 receipt or adopt an M1 endpoint into that occurrence's state.

M9 native is a real full-state adopter, but its parent producer is specifically M6 guards, with supplied targets and fresh canonical descendants. No source connects an authentic loss receipt or M1 result to that adopter. Replacing its producer would be a new composition. These findings are bounded to the inspected sources and imports, not an archive-wide absence claim.

## Verification and publication

Scope was committed and read back before these executions at **254bc28d54d5913bb3c35545c6708d0ea477841a**, disclosing prior exploratory findings. Twenty original source files are preserved; five modules execute scientifically, the rest support source tracing.

The separately authored checker imports neither original producer/verifier nor primary harness. It reconstructs all twelve exact complete records using subset-cover mathematics and a closed-form route calculation. All seventeen deliberate certificate corruptions are rejected; these are integrity checks, not extra physical samples. [Independent result](independent/INDEPENDENT.json) · [Independent review](independent/INDEPENDENT_REVIEW.md)

The runner removes expected results from an isolated copy, regenerates both primary outputs and the independent result, and compares bytes. Its review wrapper binds source/workflow/run identities and supplies the entire frozen packet plus execution evidence to the unchanged Actions-only Gemini client. External acceptance is pending at science freeze and will be recorded in a separate immutable evidence addendum. Prior PR283 acceptance does not transfer.

From repository root:

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/receipt_packet_handoff/verify.py --output-dir receipt_packet_verification
```

Use an initially empty output directory outside the frozen packet.

**Remaining obligation:** identify an unchanged operation that consumes the authentic accepted-loss record and adopts a receiver effect from Z, or natively retains a pending loss and actually executes compensation before accepting its narrower receipt. Trace cap, relation, invocation, orientation and adoption while preserving the declared quiet family.

