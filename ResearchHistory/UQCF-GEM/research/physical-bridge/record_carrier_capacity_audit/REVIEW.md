# Independent executable review

**Disposition: PASS for the contracted capacity audit, with the reporting clarification below.** No substantive mathematical or executable inconsistency was found. This is an independent review within the current agent team, not an external review or numbered-stage certification.

## Reviewer independence and inspected evidence

The reviewer did not author `replay.py` or `verify_exact.py`. The reviewer authored `RESOLVED_PROOF.md`; that proof is therefore disclosed supporting work, not an independently authored item for this review.

Inspected: `CONTRACT.md`, both proof notes, both executables, `results.json`, `exact_results.json`, `execution.log`, `exact_execution.log`, `exact_minus_O.log`, and the final narrative files `RESULT.md`, `README.md`, and `SOURCE_AUDIT.md`. Source context inspected includes the pinned `record_dilation.py`, `MINIMAL_RECORD_DILATION.md`, and the already-known shared-thread results [7571354119](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571354119) and [7571743390](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571743390), retained in `recent_thread.json`.

The production program validates the actual imported record-dilation bytes against Git blob `2b722dc944b0c36361265fcdc6e37bc2d841067b` before import. Its reported source SHA256 is `de926a541e06dc097a76198cfe672df14530cbc9dfe65e36807b60f8976d47c5`. The exact verifier imports neither that module nor production constructors; it builds the spaces and controls from matrix units and exact radicals.

## Findings

| Contracted question | Review finding |
| --- | --- |
| Resolved quiet preparations | The programs distinguish the actual resolved state `Q/6` from coherent `S/3`. Positivity extends zero entry on `Q/6` to all quiet states. The general trace identity and the carrier-only extension are justified by the proof, rather than a claim to have sampled every channel. |
| Coherent capacity and provenance | The stable-image control fixes `S` pointwise and gives repair 1 with historical-label loss 1/2 on each of three matches. Exact positive slacks support the general bound. The global-pointer obstruction is established in the coherent proof. |
| Weak one-use quietness | Both programs verify the distinct countercontrol, its changed source image, failed global pointer commutation, and second-use match probability 1/2. They do not promote matched-input label retention into global provenance preservation. |
| Joint open channel | All three contracted strengths are trace preserving, fix every `Q`-supported state, and give repair `g` with zero quiet entry. Nontrivial cases are explicitly nonunital. Pointer commutation and the pure-blank reduced-channel identities are checked. |
| Independent ancillary capacity | All twelve contracted `(p,g)` cases are present. Their probabilities are `r=pg` and `a=(1-p)g/2`. The pure-qubit construction and dimension-one obstruction establish the stated minimum within the specified class. The full-rank bound is proved generally and saturated by the selected controls. |
| Symmetry and reuse | All six simultaneous coordinate permutations are checked at each of three strengths, making 18 permutation-strength cases. The strength-one reused-blank control reverses the repair on all three matched inputs. |

The rates called `r` and `a` are probabilities per application. Neither executable calculates a time derivative, an autonomous occurrence probability, or a physical initiation rate. The finite loops match the frozen domain; there is no random search or additional parameter campaign.

The numerical maximum residual is `8.881784197001252e-16`, below the contracted `2e-12`. Exact checks report symbolic equality. A read-only comparison of the saved `E,Q,S,T,U_c,U_w` matrices and all twelve ancillary rows found a largest discrepancy of `2.220446049250313e-16`. This also resolves the possible sign-convention difference between sorted and cyclic antisymmetric bases: the published control matrices agree.

## Execution history and rejecting controls

The run owner records that both normal executables passed their first scientific execution after contract commit `76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5`. The preserved normal logs and outputs report those passes. The expected corrupted-source and Python `-O` rejections are controls, not failed normal scientific runs. Both executables explicitly reject optimized execution before scientific assertions can be bypassed.

The review inspected existing runs and compared saved outputs; it did not rerun either scientific executable or add cases. The documented rejections cover confusion between coherent and resolved preparations, weak and persistent quietness, nonunital and unital dynamics, mixed and pure blanks, source identity, and optimized Python execution.

## Reporting clarification

The exact output flag named `used_pure_blank_is_not_reset_by_the_same_unitary` must be read as **no reset that preserves the repaired carrier**. Literally, the second application does return the ancilla to `|0>`, while returning the carrier to the matched state. The exact matrix assertion and the resolved proof state that reversal correctly. `RESULT.md` and the final README explicitly explain it as well; this clarification leaves the scientific code and recorded outputs unchanged.

## Final narrative consistency

`RESULT.md` correctly separates stable-source preservation, one-use coherent quietness, and quietness under every repeated use of the same unitary. Its positive one-use control is qualified by changed source states, failed global record preservation, and the exact second-use violation. It distinguishes label retention on matched inputs from protection of historical pointer projectors on every input. The probability table agrees with both saved outputs, and the qubit minimality and full-rank no-go retain their operational hypotheses.

`SOURCE_AUDIT.md` accurately identifies the implementation's pointer-first array order despite the source docstring's opposite tensor notation. Its distinction between a dephased pointer matrix and an addressable physical environment is supported by the inspected source. It labels the comparison operations, coupling strength, blank preparation, and physical resource renewal as supplied or unresolved. The final README includes the weak one-use success and second-use failure, as well as the used-blank reversal. The result and README preserve the scoped status and do not promote capacity sufficiency into native initiation.

## Limits of this review

The findings concern the named finite-dimensional operational classes. General bounds depend on their written hypotheses; finite controls alone do not establish them. Full-rank independent ancillary states, pure independent blanks, initially correlated environments, and unrestricted effective channels cannot be interchanged. Supplied controls do not establish their physical availability, choose a nonzero strength, or derive a native launch or resource-renewal mechanism.

This review does not certify the full inherited scientific stack, GitHub Actions, Gemini/external review, merge, or post-merge closure. Supplementary paper arguments in the coherent proof are not additional numerical campaigns. Publication readback remains the publication owner's final check; the reviewed local executable and narrative snapshot is hashed below.

## SHA256 of reviewed snapshot

| File | SHA256 |
| --- | --- |
| `CONTRACT.md` | `2b3f0e2b442c249367601b22e6927241f28932a43de0f074a3e974e8c95474b5` |
| `RESOLVED_PROOF.md` | `5b64e8cf4cde7876f205d132cb05e6708c786e79beacfb2ef470926129afa465` |
| `COHERENT_PROOF.md` | `5656ed123fb3a6f58c0e831ba0f727945bcf049f5a2dd3c0168348ec188031b8` |
| `replay.py` | `fa5c114ab4cadcc16a46a2a51247f6615a39e158e81847dee4f283d307f357f8` |
| `results.json` | `b7c7b5c74c6d1dd7611835d2e376ed80bbb41558b6edf05b374789d7f35e8e32` |
| `execution.log` | `74c5918511cb32eec01b0e309093bc0d2fe263bec5085a61dbca298320db096d` |
| `verify_exact.py` | `968490014ca54ad66da5be923c03154a8d175fa6a424779aba6a9ffcc2d50395` |
| `exact_results.json` | `ec06a5b807d3e243dbb00367e32452680ebaf069282f89fbcf75d7948aeacf4a` |
| `exact_execution.log` | `07773f7edc36eb88af6ef234cda24468fea3e7a719ff2b260f5fa018e25d3f96` |
| `exact_minus_O.log` | `28921ab8fe0d7d834a4a3d78e4dd3fd4bf1163454ac076e6c7433b48fb53bb55` |
| `RESULT.md` | `6750d640342c31dc7c1519c93c839a30ce23e16c37de3c421c290843794d748b` |
| `README.md` | `82f3f81979263d34bec166f7bf497df89fb844d0b4ed566e6ddfd949ee93ccea` |
| `SOURCE_AUDIT.md` | `d51a259b74d4fb88bc03c59fb1441edf0e04ea686d24438ae27e56392a8ba50a` |
