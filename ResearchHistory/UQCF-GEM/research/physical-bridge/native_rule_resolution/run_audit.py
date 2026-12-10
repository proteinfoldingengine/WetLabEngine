"""Run the scoped retrospective packet and compare deterministic result bytes."""
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TASKS = [
    ("independent_packet", "source_expansion/independent_packet_checks.py", "source_expansion/independent_packet_checks.json"),
    ("packet_handoff", "source_expansion/check_packet_handoff.py", "source_expansion/packet_handoff_results.json"),
    ("live_rules", "source_expansion/check_live_rules.py", "source_expansion/results.json"),
    ("one_use", "writer_inverse/check_one_use.py", "writer_inverse/results.json"),
    ("axioms", "axioms/check_axioms.py", "axioms/results.json"),
    ("strictness", "strictness/check_strictness.py", "strictness/results.json"),
]

FLOAT_BOUNDS = {
    "source_max_absolute_error": 2e-13,
    "native_pinch_max_error": 2e-13,
    "native_two_pinch_merge_max_error": 2e-13,
}
FLOAT_EQUAL_TOLERANCES = {
    "changed_supplied_projectors_change_output_distance": 2e-15,
}

def compare_portable(before, after, key=""):
    """Keep every identity and exact value; separately bound named roundoff diagnostics."""
    if type(before) is not type(after):
        return False
    if isinstance(before, dict):
        return before.keys() == after.keys() and all(
            compare_portable(before[k], after[k], k) for k in before
        )
    if isinstance(before, list):
        return len(before) == len(after) and all(
            compare_portable(a, b, key) for a, b in zip(before, after)
        )
    if type(before) is float and key in FLOAT_BOUNDS:
        bound = FLOAT_BOUNDS[key]
        return all(math.isfinite(x) and 0 <= x < bound for x in (before, after))
    if type(before) is float and key in FLOAT_EQUAL_TOLERANCES:
        return all(math.isfinite(x) for x in (before, after)) and abs(before-after) <= FLOAT_EQUAL_TOLERANCES[key]
    return before == after

def main():
    logs = ROOT / "execution"
    logs.mkdir(exist_ok=True)
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    portable = "--portable" in sys.argv[1:]
    assert all(arg == "--portable" for arg in sys.argv[1:]), "Unknown argument"
    rows = []
    for name, script, result in TASKS:
        path = ROOT / result
        before = path.read_bytes()
        run = subprocess.run(
            [sys.executable, str(ROOT / script)],
            cwd=ROOT / Path(script).parent,
            env=env, capture_output=True, check=False, timeout=180,
        )
        (logs / (name + ".stdout")).write_bytes(run.stdout)
        (logs / (name + ".stderr")).write_bytes(run.stderr)
        after = path.read_bytes()
        parsed = json.loads(after)
        exact_values = compare_portable(json.loads(before), parsed)
        row = {
            "name": name, "script": script, "result": result,
            "returncode": run.returncode,
            "all_assertions_passed": (parsed.get("all_assertions_passed") is True or parsed.get("status") == "PASS"),
            "scientific_result_bytes_reproduced": before == after,
            "exact_results_and_bounded_roundoff_reproduced": exact_values,
            "result_sha256": hashlib.sha256(after).hexdigest(),
            "stdout_sha256": hashlib.sha256(run.stdout).hexdigest(),
            "stderr_sha256": hashlib.sha256(run.stderr).hexdigest(),
        }
        row["pass"] = (
            run.returncode == 0 and row["all_assertions_passed"]
            and (exact_values if portable else before == after)
        )
        rows.append(row)
        print(name + (" PASS" if row["pass"] else " FAIL"), flush=True)
    overall = all(row["pass"] for row in rows)
    result = {
        "scope": "Six scoped audits, not the complete inherited foundational stack",
        "comparison": "exact identities and values, bounded named roundoff diagnostics" if portable else "byte-for-byte",
        "floating_diagnostic_bounds": FLOAT_BOUNDS if portable else {},
        "floating_value_absolute_tolerances": FLOAT_EQUAL_TOLERANCES if portable else {},
        "all_passed": overall, "checks": rows,
    }
    (ROOT / "run_results.json").write_text(json.dumps(result, indent=2) + "\n")
    import numpy
    import sympy
    metadata = {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "numpy": numpy.__version__, "sympy": sympy.__version__,
        "physical_initiation_derived": False,
        "prospectively_registered": False,
        "external_review_for_this_packet": "PENDING",
        "packet_continuation_located": True,
        "physical_event_to_packet_binding_derived": False,
        "complete_inherited_stack": "NOT_RUN_THIS_PACKET",
    }
    (ROOT / "execution_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    return 0 if overall else 1

if __name__ == "__main__":
    raise SystemExit(main())
