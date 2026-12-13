# Independent source review of the publication pipeline

## Verdict and review boundary

**No unresolved publication-pipeline defect was found in the reviewed revision.** Two concrete failure-path defects were identified during review and corrected before the packet was frozen: incomplete timeout evidence and silently ignored extra entries in the fresh-result directory. The corrected source was reread. This conclusion is a same-model, separately performed source review; it is not a GitHub execution result or an external-model acceptance.

The review read `execution_driver.py`, `audit_integrity.py`, `review_driver.py`, the complete workflow, both unchanged review helpers, `REVIEW_PROMPT.txt`, `README.md`, `PROOF.md`, `ASSEMBLY_CORRECTION.md`, and the mutation driver's isolation logic. It did not rerun the original scientific modules, execute the publication driver, call a review model, or extend the frozen universe. Static byte identities and source-inventory cardinalities were checked. Fresh local preparation and the actual GitHub run remain separate evidence gates.

## Corrected findings

1. **Timeout evidence.** The original driver allowed `subprocess.TimeoutExpired` to escape before saving the interrupted step's partial output. The corrected branch writes the available stdout and stderr, records their identities and the step name with `timed_out=true`, and then propagates failure. The outer `finally` still saves `reproduction.json`. A timeout cannot produce a PASS receipt.
2. **Exact fresh-result membership.** The original extraction filtered `reproduction.iterdir()` with `is_file()`, which could ignore a subdirectory or follow a symlink. The corrected driver first lists every entry and requires each to be a nonsymlink regular file. It then requires exactly the seven declared names and compares the bytes of every file. No extra directory, linked file, or other entry is silently omitted.

These corrections concern execution evidence, not the mathematical scope or the original scientific sources.

## Gates supported by the source

### Exact reproduction and failure behavior

`execution_driver.execute` obtains the committed result bytes from the verified packet. Its frozen set is exactly `ORIGINAL_BASE.json`, `ORIGINAL_CAMPAIGN.json`, `DIAGNOSTICS.json`, `FIXED_CONTROLS.json`, `TRACE.json`, `VERIFICATION.json`, and `REJECTING_CONTROLS.json`. It runs the original-source replay, the separately authored independent reconstruction, and the rejecting controls sequentially into one initially empty result directory. Each successful step must return zero. A shared 120-second deadline bounds these scientific subprocesses.

The driver records both committed and fresh file identities and directly compares their bytes; equal summaries or counts are insufficient. It reinspects the frozen packet afterward and requires its complete documents and integrity receipt to be unchanged. Failure paths retain an explicit failed reproduction receipt. The driver itself does not claim full inherited-stack execution or automatic physical promotion.

The mutation driver copies the checker, source tree, scope, source manifest, and five scientific inputs into a temporary packet. The copied checker resolves its own source root there. Each mutation is restored in `finally`, an exception counts only when its exact type and message equal the intended guard, and a final baseline verification must equal the original baseline. The real scientific input bytes are also compared after the isolated run. No primary or original scientific module is imported by the mutation driver. This supports the stated isolation and intended-guard method; this review does not add a second execution of those controls.

### Source, prospective scope, and executing revision

The source inventory contains **59 records and 59 distinct original paths**. `ASSEMBLY_CORRECTION.md` explicitly preserves the first scope commit and explains the four alias records and single duplicate. Its corrected inventory is the pin `498137240ec2ee525bacf4093a9ff6c5e370e4f3`; the original source snapshot is `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. The pipeline does not substitute the temporary estimate of 58 sources.

`audit_integrity.inspect_packet` rejects packet symlinks, unsafe paths, duplicate source identities, undeclared packet files, and source-directory membership differences. It compares every declared file's byte count, SHA-256 and Git blob identity. In Actions it additionally requires the actual checkout HEAD, declared source SHA and workflow SHA to agree; validates the repository, push event, branch, workflow reference, run ID and attempt; compares packet and infrastructure bytes to that executing commit; checks all 59 original paths against the original Git tree; and compares the scope, source inventory and assembly correction to the corrected prospective commit. Local inspection explicitly leaves the GitHub-only provenance flags false.

The workflow pins the checkout, Python setup and artifact-upload actions. It fetches the two immutable commits, performs integrity checking before scientific execution, performs the fresh execution before model review, and uploads the run directory with `if: always()`. The review credential is supplied only to the review step. Runtime success of those steps is still to be established by the actual run.

### Complete review request and returned model

`review_driver.prompt_bytes` includes every packet document, both exact helper files, the exact workflow, the same-run integrity receipt, and the same-run reproduction receipt. Each input has a byte-count and SHA-256 header. Non-UTF-8 input and a complete prompt exceeding the explicit two-million-byte limit cause failure; there is no truncation or selective omission branch. `input_manifest.json` records all input identities and an empty omissions list.

Before a real model call, the review driver requires Actions provenance, a current integrity receipt equal to the preceding same-run receipt, a passing fresh byte-equality receipt, and matching scope/source/workflow/run/attempt identities. Local preparation is separately labeled and does not read credentials or call a model.

The two legacy helpers are checked against their fixed bytes and imported only from their verified repository paths. The new driver invokes the helper's request/response functions rather than its legacy prompt builder. The helper validates availability of `gemini-3.1-pro-preview`, saves the exact request bytes that it transmits, and has no fallback-model branch. It requires one completed response candidate, a structured verdict, and a returned model identifier equal to the requested model or its version-qualified identifier. The new driver additionally compares the saved request's complete user contents against the constructed prompt, saves the returned model, and reinspects the reviewed input after the response. Acceptance requires an `ACCEPTED` verdict with empty findings, missing-assumptions and counterexample arrays.

### Scientific admission remains separate

The review prompt and README distinguish the original caller-generated small construction from the supplied four-vertex diagnostic endpoints, local adoption from subsequent full-state replay, genuine stopping controls from pathwise-quiet cases, and the bounded constructor-domain exclusion from archive-wide impossibility. They preserve the six-vertex and coherent-quantum quiet obligations and explicitly leave physical binding unproved. The external verdict must give its native-bridge status, complete-example qualification, constructive source analysis, and next obligation; a proposed promotion is not applied automatically.

## Reviewed pipeline identities

These identify the source revision reread after both fixes. A later change to a listed file requires a correspondingly scoped review; the report is not an advance claim about later executions.

| File | Bytes | SHA-256 |
|---|---:|---|
| `execution_driver.py` | 4548 | `0d9bbda2b57f40f26525d084534423f2b3121e60ed5c92b13bae4e1b9e5ac8b0` |
| `audit_integrity.py` | 11622 | `db64e83bcebd4c89aa25fcd4a9733b4edcf267d474d519e44a28345049a193a1` |
| `review_driver.py` | 8424 | `08a99eecd81f27ecda013758d9e879c82edda9f0e229b4892746b5233859e9d6` |
| `.github/workflows/uqcf-native-parent-context.yml` | 2949 | `d1076a7b1b4b7183b33464c5ff5848c102324885ceefdcf5cd6b7abcf9154e81` |
| `REVIEW_PROMPT.txt` | 5534 | `52c49e21e661db344a6b860a7dd66d4881fb37407f47e409db9efa68dbb9c21e` |
| `.github/scripts/uqcf_preparability_review.py` | 9903 | `5df876c5f878f069b4b1bcc31b0d7d0d651ab07feb8ef9b30f4613f06543e6a1` |
| `.github/scripts/uqcf_preparability_integrity.py` | 8570 | `4698601ef060de2bca10331f3f05fd35d01d4b7bee0336d309985195e306f18b` |

The remaining publication requirement is to execute these gates, preserve their actual artifacts, and report their observed outcomes. A passing source review supplies no substitute for the fresh reproduction receipt or the external response.
