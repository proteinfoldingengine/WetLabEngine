# Fixed later root cut consumes an earlier received support pair

## Matched original executions
This continues the accepted [q=3 direct/relay witness](P1_Q3_EXTERIOR_CLEARANCE_DESTINATION.md), using its original A and B runs with no replacement input, later invocation, or schedule override. The earlier exterior bit has caused the same leaf pair (6,8) to occupy role 3 in A and role 1 in B. Follow each original call to its pending deletion of role 3 at root 5 of the ternary child.

* A at frame 19: [539,551,673,865].
* B at frame 18: [539,871,673,545].

The entire table outside the two leaves agrees (including exterior leaf 4, all root memberships, role 2's singleton, and the pending root plan suffix). The four differing incidences express only which role holds the received pair; neither label ordering nor the upcoming root deletion changed. In A the worker's actual `used` test sees role 3 in the local descendants and must copy the held pair to role 1, then remove it from role 3. B's `used` test does not contain 3, so it deletes the same root membership immediately. The records are read by the old lift before canonicalization, not retrospectively inferred by the profiler.

A's four additional edits are necessary for **that pending ancestor cut in stock**, not for arbitrary possible actions. Apply the root cut to the original pre-states without clearing: independent stock verifier accepts B's actual one-step successor and rejects A's proposed shortcut for invalid prefix membership. After four edits A reaches B's exact frame-18 state; from there all remaining writes in both actual full trajectories agree. An owner-preserving exterior control takes A's branch, at the same local state.

The verifier and read-only observation were applied to both full paths and retaining-root cover plans. The result is an actually executed support-dependent use of an earlier received pair, conditional on a planned root cut. It is not a retained observer record after convergence, a quantity/provenance read, nor a physical trigger. No new timeline, receiver rule, actor, or quantum instrument is supplied to the old runs; initial profile, fixed ordering and normalization entry are still supplied.
