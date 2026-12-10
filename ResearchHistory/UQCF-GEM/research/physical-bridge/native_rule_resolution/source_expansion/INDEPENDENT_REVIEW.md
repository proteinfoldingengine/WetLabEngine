# Independent review: original packet continuation

Date: 2026-12-10.
Reviewer: the writer/inverse investigation agent, separately from the source-expansion author.
Source snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

## Verdict

**PASS for the stated conditional software continuation and its scoped controls. No material implementation error found in `check_packet_handoff.py`. The physical event-to-packet association remains unproved.**

The unchanged original call really performs the two primitive gains. The original primitive also performs the same first gain without a second gain. Those are compatible results: the packet is an existing operative continuation, while a source gain alone does not identify that continuation as the required one.

The result should be described as **an existing packet reusing its retained incoming operand**, with a one-bit sufficient distinction for this two-arm example. The operand is supplied before the first write. This experiment does not show the first write creating a new record or causing a second write independently of the already-active packet.

## Reviewed scope and execution

I read `REPORT.md`, `check_packet_handoff.py`, the relevant exact original implementations in `model.py`, `mechanisms.py`, `universe.py`, and `verifier.py`, and Section 2 of `GENERAL_PARENT_CONNECTIVITY.md`. I checked the packet call sites, production dispatcher, primitive verifier, packet endpoint verifier, and the final verifier wrapper. The original verifier does not import the producer's model or mechanism implementation.

I ran:

```sh
python check_packet_handoff.py
python independent_packet_checks.py
```

Both completed with exit code 0 and empty standard error. The first run reproduced `PASS`, 42 matching source identities, the two distinct receiver endpoints, and all 48 row-permutation endpoint checks. The supplemental review script traced the original active packet frame, reproduced the exact remaining suffix from the common current state plus the arm bit, and verified each primitive-only prefix against the original floor and covering-number guards.

The review outputs are `independent_packet_handoff.stdout`, `independent_packet_handoff.stderr`, `independent_packet_checks.json`, `independent_packet_checks.stdout`, and `independent_packet_checks.stderr`. No archived source module was changed. The supplied script rewrites its own deterministic result JSON as designed.

The source identity check recomputes each cached file's Git blob and SHA-256 against the supplied inventory. This review did not independently refetch that commit or establish an external publication acceptance. It did not rerun the historical campaign. Report Section 5's other source routes are outside this packet-specific behavioral verdict; checking their bytes is not an independent behavioral replication of all those routes.

## 1. Positive continuation is present in the original source

`Path.packet(x,y,original=None)` fixes `base` on entry, loops through its rows, and invokes the original `toggle(i,x,True)` on each row containing `y`. `toggle` appends an actual successor to `vertices`; subsequent `Path.last` reads that successor. `mechanisms.packet_family` calls this method as part of the original `produce` dispatcher.

For the new diagnostic, let the row order be `(T,S,U,V)` and set `y=2`. The arms are:

| Property | Arm x=0 | Arm x=1 |
| --- | --- | --- |
| Initial T | {1,2} | {0,2} |
| Initial S,U,V | {2}, {0}, {1} | {2}, {0}, {1} |
| First primitive | T gains 0 | T gains 1 |
| Intermediate table | ({0,1,2},{2},{0},{1}) | ({0,1,2},{2},{0},{1}) |
| Second primitive in the same call | S gains 0 | S gains 1 |
| Final S | {0,2} | {1,2} |

The original independent verifier accepts both paths. Each has covering numbers `(3,3,2)` and preserves floors `(2,1,1,1)`. Both gains are legal individual incidence changes, not an instantaneous set-union substitution.

The additional tracing check observes the original packet function at the common intermediate table, after source index 0 has been visited. Its local `x` remains 0 or 1 as appropriate. Its `base` remains the respective original table; it also retains `y` and the current iteration context. The unmodified caller then executes the receiver gain. Consequently, equal intermediate incidence tables do not imply equal entire executing-program states.

This supports the report's correction to a table-only argument. It does not invalidate a theorem whose state was explicitly only the current incidence table.

## 2. The primitive-event control answers the right narrower question

For each arm separately, the unchanged `Path.toggle(0,x,True)` reproduces the exact first transition of that arm's packet. It ends at the common table and leaves receiver S equal to `{2}`. The supplemental review invokes the original `_primitive` verifier on each such prefix: no errors, covering numbers `(3,3)`, and the same floor and band requirements are satisfied.

Thus the adverse control retains an actual nontrivial source event. It is not an idle-event replacement. The distinction under test is the active operation context: standalone primitive versus a primitive inside an already-active packet.

“Same source event” here means the primitive control matches its corresponding packet arm. The x=0 and x=1 arms themselves contain different label gains. The control does not claim otherwise.

The control is appropriately a legal primitive prefix, not a falsely declared completed packet. The complete-packet verifier would correctly require its receiver endpoint. Therefore it shows that the first gain alone does not force packet completion; it does not show that a packet may violate its own continuation contract.

## 3. Row-order claim is correct as qualified

The 24 permutations of four row positions in each of the two arms give 48 accepted paths. Floors are permuted with their row roles. Undoing the row permutation gives the same endpoint as the corresponding reference arm.

This follows from the source rule itself: for fixed base and operands, the eligible per-row additions commute. Reordering presentation does not change which original rows contain `y` or their final incidence sets.

It does change the sequence of primitive writes. When S is presented first, the receiver gain precedes the source gain. The report and script explicitly test and disclose this fact. Accordingly, row-order robustness supports the receiver's final effect, not a source-before-receiver temporal law or a derived causal direction.

## 4. One-bit sufficiency is valid only with its stated context

With the common intermediate table, `y=2`, the remaining operation, and row context held fixed, two exact continuation outputs must remain distinguishable. Any deterministic sufficient memory therefore needs at least two possible states. A bit encoding `x=0` versus `x=1` attains that bound for this example.

The supplemental test makes sufficiency constructive using the unchanged original method: initialize `Path` with the common intermediate table and invoke `packet(x,2)`. The resulting vertices equal the original path's suffix exactly. The already-completed source addition is skipped by the existing membership check; the receiver gets the retained `x`. No pre-event table is supplied to this restart.

This is a worst-case binary capacity of one bit for this specified two-arm continuation. It is not a Shannon-entropy statement without an input prior, a universal packet-memory bound, or a bound on arbitrary labels, row domains, event stages, or operation types.

The original program has not been compressed to one bit. The executing frame retains `base`, and `Path.vertices` retains earlier table states. In this test the two `base` values differ. The report acknowledges these larger resources. Its parsimony result is that full historical reconstruction is unnecessary for the tested remaining action, not that the original allocation already erases history.

## 5. Supplied correspondence and physical scope remain explicit

The rule selects every row containing the supplied role label `y`. It therefore has a concrete structural receiver domain once its operands and table are given. The production case supplies the pair `x,y`; the campaign enumerates pairs; state-derived `shadow` and `layers` routes use their declared cover and order conventions. These are actual existing constructors and callers.

What is not established is a rule binding an independently accepted atomic event to that packet activation, pair, row domain, or physical carrier/record. No external first-call cosmology is needed if the accepted event is already typed as packet activation. Conversely, if the accepted event is only a single root gain, silently retyping it as a packet would add the missing premise.

The source packet demonstrates shared-operand continuation. Both writes can be understood as consequences of the same active operation; the first write is not read to recover `x`. This distinction is especially necessary because the order control can put the receiver write first.

Repeated completed packets being unchanged is correct incidence idempotence. It is not the all-coherent-quiet quantum condition, the definite-outcome-label condition, a locality theorem, or an initiation law. The packet test does not claim any of those. The labels T and S in this diagnostic are row names and should not be conflated with the qutrit projectors T and S in the separate quantum construction.

## 6. Direct-call census and new-fixture limits

The AST census finds four syntactic `.packet(...)` calls across the 15 Python files in the cached v16.54 subtree: three in `mechanisms.py`, one in `model.py`. The result is useful for the declared direct-call scope. It does not rule out aliases, reflection, indirect dispatch, or callers elsewhere in the repository.

The diagnostic has k=3 and was constructed for this investigation. The historical `universe.m1` generator enumerates t=4,5,6. The generic source method and the elementary packet theorem admit the k=3 example, and the original generic verifier accepts it. These facts do not make it a replay or member of the historical enumerated campaign. The report states this limitation correctly.

## Final assessment

The conditional advance is real and reproducible: a previously existing active operation retains a distinction and uses it in a subsequent legal receiver write. Its actual-source-event control narrows the remaining issue to operation typing and correspondence. No material bug or contradiction was found in that result. The strongest justified conclusion remains conditional software continuation; a native physical rule supplying and using the connection has not yet been derived by this packet evidence.
