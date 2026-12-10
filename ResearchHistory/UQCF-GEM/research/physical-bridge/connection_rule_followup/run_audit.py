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
    ("source_trace", "source_trace/check_source_trace.py", "source_trace/results.json"),
    ("covariant_return", "covariant_environment/check_environment.py", "covariant_environment/results.json"),
    ("independent_return", "independent_check/verify.py", "independent_check/results.json"),
    ("orientation_generation", "orientation_generation/check_orientation.py", "orientation_generation/results.json"),
    ("petz_recovery", "orientation_generation/petz_check.py", "orientation_generation/petz_results.json"),
]

FLOAT_BOUNDS = {
    "supplied_intermediate_transport_error": 1e-12,
    "native_direct_rotation_supplied_target_error": 2e-13,
    "new_native_constructor_composition_max_error": 2e-14,
    "max_absolute_error": 2e-14,
    "max_sign_state_comparison_error": 2e-14,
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
            "all_assertions_passed": parsed.get("all_assertions_passed") is True,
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
        "scope": "Five scoped audits, not the complete inherited foundational stack",
        "comparison": "exact identities and values, bounded named roundoff diagnostics" if portable else "byte-for-byte",
        "floating_diagnostic_bounds": FLOAT_BOUNDS if portable else {},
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
        "complete_inherited_stack": "NOT_RUN_THIS_PACKET",
    }
    (ROOT / "execution_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    return 0 if overall else 1

if __name__ == "__main__":
    raise SystemExit(main())
