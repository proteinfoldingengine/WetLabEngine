"""Bounded replay of the original supplied v15.14/v15.15 continuation.

This observer does not change archived functions or construct a new consumer.
The source-verification scope was committed at
32d2d52f3ffa2b9d2711aa32c2f7d9b62d43f220 before this replay. The concrete original
default schedule, fixture, outcome script and original wrong=True control are
declared below; this is not a newly preregistered finite-universe theorem.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source"
MODEL = SOURCE / "demos/v15.15-coherent-records"
SOURCE_SHA = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
SCOPE_SHA = "32d2d52f3ffa2b9d2711aa32c2f7d9b62d43f220"
SCHEDULE = ("A1", "A2", "B1", "B2")
RECORDS = "1001"
TOL = 1e-11
SIGNAL_MIN = 1e-4


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def verify_sources():
    manifest = json.loads((ROOT / "SOURCE_MANIFEST.json").read_text())
    assert manifest["source_commit"] == SOURCE_SHA
    for item in manifest["files"]:
        raw = (ROOT / item["local_path"]).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        assert len(raw) == item["bytes"]
        assert hashlib.sha256(raw).hexdigest() == item["sha256"]
        assert blob == item["git_blob"]
    return len(manifest["files"])


def source_index():
    index = []
    for rel in ("coherent_records.py", "baseline/adaptive.py", "baseline/vendor/v1513.py"):
        path = MODEL / rel
        raw = path.read_text()
        parsed = ast.parse(raw)
        for node in ast.walk(parsed):
            if isinstance(node, ast.FunctionDef) and node.name in {
                "initial_state", "event_unitary", "projector", "schedules", "missing",
                "enabled", "instrument", "advance", "run", "controller_gate",
                "copy_gate", "event_gate", "encoding", "initial_joint"}:
                index.append({"source": path.relative_to(SOURCE).as_posix(),
                    "function": node.name, "first_line": node.lineno,
                    "last_line": node.end_lineno,
                    "parameters": [arg.arg for arg in node.args.args],
                    "calls": sorted({ast.unparse(call.func) for call in ast.walk(node)
                                     if isinstance(call, ast.Call)})})
    return sorted(index, key=lambda item: (item["source"], item["first_line"]))


def run(out):
    assert sys.flags.optimize == 0, "Run without -O"
    source_count = verify_sources()
    import numpy as np
    sys.path.insert(0, str(MODEL))
    m = importlib.import_module("coherent_records")
    prior = m.prior
    assert tuple(prior.EVENTS) == SCHEDULE
    assert SCHEDULE in prior.schedules()
    assert m.verify_baseline()["adaptive.py"] == "44a87e4cc5bcf531ef7798aadab5d9dbba3482cb"
    assert prior.verify_vendor() == "95d0303d617422d74e61ae017f0354233ec9454b"

    trace, adoption_checks = [], []
    phase = ""
    last_returned_frame = None
    selected = {"start", "run", "advance", "instrument", "encoding", "event_gate",
                "controller_gate", "copy_gate"}

    def profile(frame, kind, value):
        nonlocal last_returned_frame
        filename = Path(frame.f_code.co_filename).resolve()
        if kind not in ("call", "return") or frame.f_code.co_name not in selected:
            return
        if not filename.is_relative_to(MODEL):
            return
        data = frame.f_locals
        item = {"phase": phase, "kind": kind, "function": frame.f_code.co_name,
                "source": filename.relative_to(SOURCE).as_posix()}
        for key in ("event", "wrong", "outcome"):
            if key in data and type(data[key]) in (str, bool, int):
                item[key] = data[key]
        if "realized_reads" in data:
            item["realized_reads"] = dict(data["realized_reads"])
        if "frame" in data and hasattr(data["frame"], "records"):
            item["input_records"] = list(data["frame"].records)
            if kind == "call" and frame.f_code.co_name == "advance":
                adoption_checks.append(data["frame"] is last_returned_frame)
        if kind == "return" and hasattr(value, "records"):
            item["returned_records"] = list(value.records)
            if frame.f_code.co_name in ("start", "advance"):
                last_returned_frame = value
        caller = frame.f_back
        if caller is not None:
            call_path = Path(caller.f_code.co_filename).resolve()
            item["caller"] = {"function": caller.f_code.co_name,
                "source": call_path.relative_to(SOURCE).as_posix()
                    if call_path.is_relative_to(SOURCE) else "audit.py"}
        trace.append(item)

    phase = "classical_original"
    sys.setprofile(profile)
    try:
        frames = prior.run(SCHEDULE, RECORDS)
        phase = "coherent_original"
        stages = m.encoding(SCHEDULE)
        phase = "coherent_original_wrong_controller"
        wrong = m.encoding(SCHEDULE, wrong=True)
    finally:
        sys.setprofile(None)

    # Checks are observations of unchanged original outputs, not live callbacks.
    checks, diagnostics = {}, {}
    def bounded(name, value, threshold=TOL):
        diagnostics[name] = float(value)
        checks[name] = bool(value <= threshold)
        assert checks[name], (name, value)
    def signal(name, value):
        diagnostics[name] = float(value)
        checks[name] = bool(value > SIGNAL_MIN)
        assert checks[name], (name, value)

    checks["run_adopts_exact_returned_snapshot"] = bool(adoption_checks and all(adoption_checks))
    assert len(adoption_checks) == 4 and checks["run_adopts_exact_returned_snapshot"]
    assert len(frames) == len(stages) == len(wrong) == 5
    assert frames[-1].records == tuple(zip(SCHEDULE, map(int, RECORDS)))
    checks["original_actual_record_sequence_completed"] = True
    assert frames[-1].control_bit == 1
    checks["B2_consumes_actual_prior_A1_value_one"] = True

    calls = [item for item in trace if item["kind"] == "call"]
    class_reads = [item["realized_reads"] for item in calls
        if item["phase"] == "classical_original" and item["function"] == "instrument"
        and item.get("event") == "B2"]
    assert class_reads == [{"A1": 1, "B1": 0}]
    checks["profile_observed_actual_instrument_reads"] = True
    coherent_reads = [item["realized_reads"] for item in calls
        if item["phase"] == "coherent_original" and item["function"] == "instrument"
        and item.get("event") == "B2"]
    assert len(coherent_reads) == 16
    assert {tuple(sorted(item.items())) for item in coherent_reads} == {
        (("A1", a), ("B1", b)) for a in (0, 1) for b in (0, 1)}
    checks["coherent_controller_contains_both_prior_values"] = True

    rho = prior.base.initial_state()
    adopted_error = prefix_error = branch_error = mass_error = state_error = 0.0
    for i, stage in enumerate(stages):
        if i:
            adopted_error = max(adopted_error, float(np.linalg.norm(
                stage["W"] - m.event_gate(SCHEDULE[i-1]) @ stages[i-1]["W"])))
        if i < 4:
            prefix_error = max(prefix_error, float(np.linalg.norm(stage["V"] - wrong[i]["V"])))
        k = m.branch_operator(SCHEDULE[:i], RECORDS)
        memory = 0
        for q, event in enumerate(SCHEDULE):
            if event in SCHEDULE[:i]:
                memory |= int(RECORDS[q]) << (3-q)
        block = stage["V"][memory*16:(memory+1)*16]
        branch_error = max(branch_error, float(np.linalg.norm(block-k)))
        tau = block @ rho @ block.conj().T
        mass = float(np.trace(tau).real)
        mass_error = max(mass_error, abs(mass-frames[i].mass))
        state_error = max(state_error, prior.base.distance(tau/mass, frames[i].rho))
    bounded("all_four_original_W_updates_adopt_previous_W", adopted_error)
    bounded("wrong_control_prefix_identical_before_B2", prefix_error)
    bounded("record1001_original_branch_operator_matches_coherent_block", branch_error)
    bounded("record1001_mass_matches_original_run_at_each_prefix", mass_error)
    bounded("record1001_state_matches_original_run_at_each_prefix", state_error)

    idx = int(RECORDS, 2)
    good_block = stages[-1]["V"][idx*16:(idx+1)*16]
    bad_block = wrong[-1]["V"][idx*16:(idx+1)*16]
    signal("original_wrong_controller_changes_record1001_branch_map",
           m.choi_difference(good_block, bad_block))
    bad_tau = bad_block @ rho @ bad_block.conj().T
    bad_mass = float(np.trace(bad_tau).real)
    assert bad_mass > 0
    signal("original_wrong_controller_changes_record1001_mass",
           abs(bad_mass-frames[-1].mass))
    bounded("definite_record1001_normalized_final_state_still_matches_wrong_control",
            prior.base.distance(bad_tau/bad_mass, frames[-1].rho))
    good_joint = stages[-1]["V"] @ rho @ stages[-1]["V"].conj().T
    bad_joint = wrong[-1]["V"] @ rho @ wrong[-1]["V"].conj().T
    signal("original_wrong_controller_changes_coherent_fixture",
           np.linalg.norm(good_joint-bad_joint))

    # Preserved earlier record support is weaker than complete-state quietness.
    record_error = 0.0
    for frame in frames:
        p = prior.base.record_projector(frame.done, RECORDS)
        record_error = max(record_error, float(np.linalg.norm(p @ frame.rho @ p-frame.rho)))
    bounded("earlier_actual_records_preserved_in_state_support", record_error)
    u = prior.instrument("B2", {"A1":1,"B1":0})
    comm_error = max(float(np.linalg.norm(u @ prior.base.projector(q,b)
        -prior.base.projector(q,b) @ u)) for q in range(3) for b in (0,1))
    bounded("B2_controller_preserves_previous_record_projectors", comm_error)
    signal("complete_current_state_changes_under_original_B2",
           prior.base.distance(frames[-2].rho, frames[-1].rho))

    assert source_count == verify_sources()
    checks["all_original_source_bytes_unchanged_after_execution"] = True
    result = {"schema_version":1, "status":"PASS", "source_commit":SOURCE_SHA,
        "scope_commit":SCOPE_SHA,
        "inputs":{"schedule":list(SCHEDULE),"actual_records":RECORDS,
            "initial_state":"unchanged v15.13 initial_state() fixture",
            "control":"unchanged v15.15 encoding(schedule, wrong=True)"},
        "counts":{"verified_source_files":source_count,"adopted_classical_frames":4,
            "coherent_stages":5,"coherent_B2_original_instrument_calls":16,
            "profile_records":len(trace),"checks":len(checks)},
        "tolerances":{"zero_bound":TOL,"positive_signal_min":SIGNAL_MIN},
        "checks":checks,
        "supplied_boundaries":{"event_identity_and_qubit_slot":"EVENTS.index(event)",
            "memory_slot":"same EVENTS index in copy_gate",
            "dependencies":{k:list(v) for k,v in prior.READS.items()},
            "carrier":"four system qubits and four diagnostic record qubits",
            "initial_state_and_blank_register":"source fixture and initial_joint",
            "B2_strengths":[0.6,-0.6],
            "schedule_and_invocation":"explicit caller inputs"},
        "quiet_scope":"Earlier record projectors/support preserved; no complete-state quiet family or qutrit quiet-family correspondence derived.",
        "control_scope":"Original diagnostic wrong=True violates intended A1-to-B2 control association; not asserted admissible under the unchanged intended instrument.",
        "response_scope":"The definite record1001 normalized final system state matches under the wrong control; its branch weight/map and the full coherent fixture differ. B1 is a declared prerequisite; only A1's value chooses the additional rotation.",
        "novelty_scope":"Replays previously traced supplied architecture; not a new producer discovery.",
        "native_bridge_status":"NOT_DERIVED"}
    out.mkdir(parents=True, exist_ok=True)
    write_json(out/"RESULT.json",result)
    write_json(out/"CALL_TRACE.json",trace)
    write_json(out/"SOURCE_INDEX.json",source_index())
    print(json.dumps({"numpy_version":np.__version__,
        "python_version":sys.version.split()[0],"values":diagnostics,
        "scope":"Diagnostic floating values; logical RESULT uses fixed inequalities."},
        indent=2, sort_keys=True, allow_nan=False), file=sys.stderr)
    print(json.dumps({"status":result["status"],"counts":result["counts"],
        "native_bridge_status":result["native_bridge_status"]},sort_keys=True))


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,default=ROOT/"results")
    run(parser.parse_args().output_dir)
