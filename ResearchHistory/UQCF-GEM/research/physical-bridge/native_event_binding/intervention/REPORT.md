# Original packet, fixed target, and the point at which the relation is captured

Date: 2026-12-10.

**Result:** The posted analytical packet-versus-join challenge was reproduced by executing the unchanged original Python modules. A single receiver-membership addition is already a sufficient distinguishing preparation for the specified pair of operations. The same change made after the packet captures its original rows does not change the packet's eligible receiver set.

The source therefore consumes **a relation captured at activation, together with the live test of whether the incoming label is already present**. It does not continuously reacquire the role membership from the current receiver table.

All 175 local assertions pass. These are original-code control tests, not a new native event producer or a structural-to-quantum identification.

## 1. Source and credit

The general trace-identity observation and four-incidence receiver-swap control were previously posted analytically in [PR270 comment 7597127453](https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7597127453). This packet credits that result and adds execution of the unchanged Python code, a one-incidence probe, and an explicit before/after-capture control.

The four source modules are copied without alteration from authority commit:

`0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

Their repository directory is `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/`.

| Source | Git blob |
| --- | --- |
| model.py | a4a6407990c36084ab3b6e8e7da9022a4f9d63a8 |
| mechanisms.py | ab3541cba29d5e1ebd4fe6c56128daf020c1a81f |
| universe.py | 517ab8e20bc364c106e9a9b3ffaac23dc3a3b258 |
| verifier.py | e19999dfd46cd134d8191a59da7b8bf2cdb74b43 |

The test recomputes each Git blob and SHA-256 before importing it. The producer's model is supplied to its original import; the independent original verifier imports neither that model nor its mechanism implementation.

The fixtures are new diagnostics using the generic original API. They are not historical campaign records. No archived source body was edited.

## 2. Why the complete baseline traces are identical

Fix original rows \(A\), incoming label \(x\), and relation label \(y\). Let \(B=M_{x\leftarrow y}(A)\) be the original packet endpoint.

The original packet visits rows in order. Its only nonredundant edit on a row is addition of \(x\), exactly when \(y\in A_i\) and \(x\notin A_i\).

Now run the different original routine `Path.join(B)` from \(A\). Each row difference \(B_i\setminus A_i\) is either empty or the singleton \(\{x\}\), under exactly that same condition. The join completes its additions in the same row order. Since \(A_i\subseteq B_i\), it has no deletions.

Consequently,

\[
\operatorname{Trace}(\operatorname{packet}(A,x,y))
=
\operatorname{Trace}(\operatorname{join}(A,B)).
\]

This statement holds for every legal finite input of those methods, including redundant/no-change rows. It is a direct consequence of the unchanged method definitions. The baseline executions below confirm it on the operative test fixtures.

The equality does not identify the event's operation from a passive trace. It also does not make literal method names a physical requirement: if two implementations agree on every permitted response observation, no extra name bit is needed for that objective. The following interventions distinguish the specific captured-relation and fixed-target contexts.

## 3. Executed version of the posted receiver-swap challenge

Let

\[
A=(\{1,2,3\},\{1,5,6\},\{2,4,6\},\{3,4,5\},\{0\}),
\]

with source row 0, receivers 1, 2 and 3, and spectator row 4. The floors are \((3,3,3,3,1)\). Set \(x=0,y=1\). The packet and the join to its fixed endpoint have the identical baseline source-first path.

Exchange labels 1 and 2 in receivers 1 and 2 only. This preparation changes four incidences. The source, the incoming \(x\), the held \(y\), and the join's fixed baseline target remain unchanged.

The actual unchanged original executions give:

| Operation after receiver preparation | Primitive edits | Cover counts |
| --- | --- | --- |
| Packet | source +0; receiver 2 +0 | 3,3,2 |
| Fixed-target join | source +0; receiver 1 +0; receiver 1 +1; receiver 2 +2; receiver 1 −2; receiver 2 −1 | 3,3,2,2,2,2,2 |

The packet passes the complete original packet verifier. The join passes the original primitive, floor and 2–3 cover guard. It is correctly rejected if falsely submitted as the intervened packet: its endpoint is different and it deletes incidences.

The identical actual first source gain is preserved. The fixed target used by the join is still an input to that alternative context; its existence is not presented as native for this event.

## 4. A one-incidence probe suffices

For a smaller probe, keep the same \(A\) and set \(y=2\). On the unperturbed input, both operations write source +0 and then receiver 2 +0. Fix the join target to that baseline endpoint.

Before either operation starts, add label 2 to receiver 1:

\[
A_1=\{1,5,6\}\longmapsto\{1,2,5,6\}.
\]

This changes exactly one incidence, leaves the source untouched and preserves all original width floors.

| Operation | Original-code continuation | Cover counts |
| --- | --- | --- |
| Packet on the prepared rows | source +0; receiver 1 +0; receiver 2 +0 | 3,3,2,2 |
| Join to the fixed baseline target | source +0; receiver 2 +0; receiver 1 −2 | 3,3,2,2 |

The first actual source edit is the same in both. On this presentation, their next incoming-label write already distinguishes them. The packet's full original verifier accepts it. The join passes its primitive/floor/band contract and again correctly fails the packet endpoint certificate.

The change is minimal in incidence-Hamming cost for this specified comparison: zero preparation change gives the equal baseline traces, while cost one suffices. It is not a universal optimal experimental-design theorem or a statement that arbitrary unknown programs can be identified from one probe.

All 24 source-first presentations of the other four rows preserve the endpoint distinction after undoing the presentation permutation. In 12 of them, the immediately next \(x\) write differs. In the other 12, both first write receiver 2, but the packet later also writes receiver 1. Thus endpoint discrimination is presentation independent within that source-first set; the immediately-next-write discriminator has an ordering condition.

## 5. Timing changes what this probe establishes

The original method begins with:

~~~python
base = self.last if original is None else original
for i, row in enumerate(base):
    if y in row:
        self.toggle(i, x, True)
~~~

Each `toggle` constructs a new current tuple. It does not mutate the held `base` tuple. Eligibility therefore remains a property of the captured rows, whereas whether an \(x\) write is redundant is tested against the current row.

To check this directly, the diagnostic pauses the actual original packet frame immediately after its source gain. A trace callback invokes the unchanged original `toggle` to insert the same external edit, receiver 1 +2. It does not replace the packet body or assign a different `base`. The source trace, the externally imposed edit and the subsequent native edits remain separately identified in the result.

The original active packet then writes only receiver 2 +0. It does not write receiver 1, because receiver 1 lacked \(y=2\) in the captured base. The extra current label 2 remains present.

Running the same after-source intervention inside the original fixed-target join also leaves receiver 2 as its next \(x\) recipient. The join subsequently removes the externally added 2 to restore its target.

| Intervention and observation | Packet \(x\)-recipient set, excluding source | Fixed-target join \(x\)-recipient set |
| --- | --- | --- |
| No intervention | {2} | {2} |
| Receiver 1 +2 before activation | {1,2} | {2} |
| Receiver 1 +2 after the base is captured and source written | {2} | {2} |

The last row concerns \(x\)-writes. The complete outputs still differ because the join removes the external label and the packet retains it.

The combined paths, including the labelled external edit, pass the original primitive/floor/2–3 guard. They are not claimed to be uninterrupted executions satisfying the original single-packet endpoint certificate.

Two restart controls identify the consumed object exactly:

- Starting a fresh original packet at the intervened midway table, without supplying an old base, writes receiver 1 and receiver 2.
- Starting there with `original=A` writes only receiver 2 and reproduces the exact held-frame suffix.

These restarts are diagnostic comparisons. They do not derive or add a native restart rule.

## 6. Consequence for the native-rule search

The new result makes the binding question more specific:

> Which original relation is captured for the event, and when does that capture become part of the active operation?

A receiver preparation applied before activation can alter the captured relation. Altering the current receiver after capture does not retroactively change it. That distinction is consistent with retention: a physical theory may legitimately retain a previous relation. No requirement of continuous rereading is imposed here.

Conversely, a successful pre-entry intervention does not establish that the source gain causes the receiver write or that the packet reads a newly generated source record. The packet already has its base and operands before that gain. The code uses the captured \(y\)-eligibility relation and the current \(x\)-absence test. Both are relevant to any minimal sufficient continuation state.

This packet derives no physical event-to-operation binding, no quantum implementation of the relation, and no probability law. Its result is a discriminating, originally executed source control with an explicit intervention-timing boundary.

## 7. Reproduction

Run `python check_intervention.py` in this directory. Standard-library Python is sufficient. `source_inventory.json` pins all four included original modules. `results.json` retains all operative paths, exact edit lists, cover counts, packet-certificate rejections and the active-frame observations; `run.stdout` and `run.stderr` retain the local execution.

The result is deterministic and all 175 assertions passed. No external publication or review acceptance is claimed by this subtask.
