# Independent source review: existing v15.14/v15.15 continuation

Reviewer: separate same-model source-audit agent. This is an independently inspected source review within the current assistant team, not an external Gemini review or a new physical derivation.

## Verdict

**The narrow positive interpretation is supported.** The original v15.14/v15.15 implementation contains a genuine retained-record continuation, including a coherent version. The original execution consumes its previously produced object and does not require a new audit dispatcher to achieve that continuation. This corroborates a known conditional architecture; it does not derive the architecture's physical connection.

I inspected `coherent_records.py`, its frozen `baseline/adaptive.py`, the original README and tests, and the new observational `audit.py`. I independently checked all 12 archived files against both the Git blob and SHA-256 hashes in `legacy_coherent/SOURCE_MANIFEST.json`. Source commit: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. I did not rerun an additional numerical campaign.

## What actually produces and consumes the relation

In the classical route, `adaptive.run` assigns the exact return from `advance` to its next `f` (line 128). `advance` reads the previous frame's actual `records`, extracts precisely the keys in `READS[event]`, resolves `instrument(event, reads)`, applies the selected branch, appends the accepted outcome and returns a new immutable snapshot (lines 99–117). For `B2`, the resolver reads the earlier `A1` value and chooses the extra rotation with extent `+0.6` or `-0.6` (lines 77–96). The actual `B2` outcome is not passed into the instrument resolver. Thus the code is not choosing its operation from a favorable future outcome.

The accepted outcome is an input to `advance`; it is validated, then used to choose the projector in the selected branch. Accepting that outcome is consistent with the present research question. Requiring this demonstration also to explain why that outcome occurred would add a different requirement. Event identity, the declared event family and the association to its physical coordinate are still supplied.

In the coherent route, `controller_gate('B2')` constructs blocks from both retained `A1` values across the quantum memory sectors. It does not first select a classical `A1` outcome. `event_gate` composes the original controller with the original copy gate. `encoding` then repeatedly executes `w = event_gate(event, wrong) @ w` (line 85), adopting the previous coherent encoding into the next one. The isometry `V` is the first 16 columns of the resulting unitary, corresponding to the supplied blank memory input. This is a real inherited coherent continuation.

## Current state before B2 and control interpretation

For the declared schedule `A1,A2,B1,B2` and accepted record word `1001`, the current classical frame before `B2` retains `A1=1`, `A2=0`, `B1=0`. The resolver receives `{'A1': 1, 'B1': 0}`. `B1` is a prerequisite; its value does not choose the extra rotation. Only `A1` chooses its sign. The earlier record support is explicitly checked before a new snapshot is returned.

The original `wrong=True` option swaps the `A1` value used for `B2`. All earlier prefixes are identical, and the altered continuation is a useful sensitivity check. However, the source itself labels that option `REJECTED_SWAPPED_CONTROLLER_COMPARISON`. It violates the intended declared instrument. It is **not** an admissible alternative under the unchanged intended law and must not be used as a member of an admissible-world set such as `W_E`.

The new observational result correctly distinguishes response types: the selected `1001` branch has a different mass and labeled branch map under the swapped controller, and the complete coherent output differs. Its normalized final classical system state nevertheless agrees. A report claiming a distinct normalized receiver state for this specific selected word would overstate the evidence.

## Supplied boundary and quiet scope

The source supplies `READS`, the event-to-system-coordinate mapping, the event-to-memory-coordinate mapping, the two finite controller strengths, the system/record factorization, the initial fixture and blank registers, and a compatible schedule plus invocation. `encoding` checks schedule membership; it does not derive which compatible schedule or event must occur.

The coherent model uses four system qubits and four diagnostic record qubits: a 16-dimensional system, 16-dimensional memory and 256-dimensional joint space. Its retained-record invariants are not the earlier rank-three writer quiet family inside the nine-dimensional qutrit record–carrier space. Preserving earlier record projectors or their support is weaker than fixing every full coherent quiet state. No cross-domain quiet-family correspondence has been established, so no quiet-family migration should be inferred.

## Relation to the 27-module call census

The earlier zero-caller finding was scoped to `genesis_covariant_actualization` at commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. These legacy demos lie outside that directory and are therefore compatible with the bounded census. The census resolves direct named/imported AST calls, not arbitrary runtime dispatch or all repository callers. The broader positive route demonstrates why that scope must stay explicit.

**Conclusion:** source-backed retained coherent continuation is present within the declared legacy architecture. Native physical event-to-domain/operation binding remains **NOT_DERIVED**; the new packet should present the replay as corroboration and precise source recovery, without a new-physics or archive-wide absence claim.
