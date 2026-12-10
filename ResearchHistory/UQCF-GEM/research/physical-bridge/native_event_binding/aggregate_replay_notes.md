# Aggregate replay

Run from this packet directory:

~~~sh
python reproduce.py --output-dir ../native_event_binding_replay
~~~

Only standard-library Python and git are required. The output directory must be empty or nonexistent and outside the packet. If the option is omitted, the harness creates a persistent temporary evidence directory and prints its location. Each suite has a configurable timeout, defaulting to 300 seconds.

The four suites are:

1. source_dispatch/check_dispatch.py
2. clearance_constraints/check_constraints.py
3. intervention/check_intervention.py
4. theory/check_response_quotient.py

All science executes in a temporary copy. The committed original packet is never used as a writable working directory. The harness deletes the copied expected outputs before each suite, so stale result files cannot produce a false passing replay. Assertions remain enabled, and bytecode generation is disabled.

If MANIFEST.json exists, the harness verifies its exact file universe, lengths and SHA-256 values in the original packet and temporary copy, before and after execution. The manifest format is a JSON object with a files array of entries containing path, bytes and sha256. The manifest itself, __pycache__ contents and files with the suffix .pyc are excluded from that universe. An absent manifest is reported as absent rather than claimed to have passed a hash check.

The harness requires exit code zero and exact status "PASS" in each regenerated primary result. It also checks the original M9 producer status, the empty independent-verifier error list and the linked certificate digest, and validates the clearance-universe identities and digests against their primary result.

Six files must reproduce byte for byte, with no numeric tolerances:

- The four suite results.json files.
- source_dispatch/full_original_run.json.
- clearance_constraints/universes.json.

Evidence stays outside the packet: each suite's stdout, stderr and JSON receipt; copies of all regenerated result files; the manifest verification receipt; the aggregate run_results.json; and runtime metadata. Runtime metadata can reflect the local Python/Git versions; the scientific comparisons are exact bytes.

This verifies the four scoped retrospective suites. It does not supply physical event occurrence, ancestry, a quantum binding, external review acceptance or completion of the historical foundational stack.
