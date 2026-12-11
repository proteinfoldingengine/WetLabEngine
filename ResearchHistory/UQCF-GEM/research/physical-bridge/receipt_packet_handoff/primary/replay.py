#!/usr/bin/env python3
"""Disclosed audit composition of unchanged v16.26 and M1 code.

No native dispatcher, direction choice, or full-state adoption is supplied.
Scientific execution requires the externally committed prospective scope.
"""
import argparse
import copy
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PARENTS = [-1, 0, 0, 0, 1, 1]
MASKS = {"active": [1, 23, 47], "quiet": [5, 23, 43]}
SOURCE = {"active": 2, "quiet": 0}
LEAF = 2
CHILDREN = [1, 2, 3]
REPAIR_MASKS = [1, 31, 43]

def serial(value):
    return json.dumps(value, indent=2, sort_keys=True) + "\n"

def normalized(value):
    if isinstance(value, dict):
        return {str(k): normalized(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return [normalized(v) for v in sorted(value)]
    if isinstance(value, (tuple, list)):
        return [normalized(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    raise TypeError(type(value).__name__)

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

def source_check(source_root):
    manifest = json.loads((source_root / "SOURCE_MANIFEST.json").read_text())
    result = []
    for row in manifest["files"]:
        data = (source_root / row["file"]).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if digest != row["sha256"] or blob != row["git_blob"]:
            raise ValueError("original source mismatch: " + row["file"])
        result.append({"file": row["file"], "sha256": digest, "git_blob": blob})
    return manifest["source_commit"], result

def permuted_views(masks, permutation):
    out = [None] * len(masks)
    for old, mask in enumerate(masks):
        out[permutation[old]] = [v for v in range(len(PARENTS)) if mask & (1 << v)]
    return out

def projection(views, children):
    return [[i for i, view in enumerate(views) if child in view] for child in children]

def audit_lift_root_projection(views, rows):
    """Diagnostic reconstruction only; no claim of a native full-state adopter."""
    answer = [set(view) for view in views]
    for child, holders in zip(CHILDREN, rows):
        for index, view in enumerate(answer):
            if index in holders:
                view.add(child)
            else:
                view.discard(child)
    return [sorted(view) for view in answer]

class Observe:
    """Read-only profiling; it neither replaces nor calls scientific logic."""
    def __init__(self, model, mechanisms):
        self.files = {str(Path(model.__file__).resolve()): "model.py",
                      str(Path(mechanisms.__file__).resolve()): "mechanisms.py"}
        self.selected = {"Path.__init__", "Path.packet", "Path.toggle", "Path.join",
                         "Path.extend", "clip", "shadow", "produce", "packet_family", "result"}
        self.events = []
        self.pending = {}
        self.objects = {}
        self.object_count = 0

    def current(self, obj):
        return normalized(obj.vertices[-1]) if hasattr(obj, "vertices") else None

    def __call__(self, frame, event, arg):
        filename = str(Path(frame.f_code.co_filename).resolve())
        name = frame.f_code.co_qualname
        if filename not in self.files or name not in self.selected or event not in ("call", "return"):
            return
        loc = frame.f_locals
        if event == "call":
            item = {"kind": "call", "function": name, "source": self.files[filename],
                    "line": frame.f_code.co_firstlineno}
            if "self" in loc:
                obj = loc["self"]
                if name == "Path.__init__":
                    self.object_count += 1
                    self.objects[id(obj)] = "path_" + str(self.object_count)
                item["path_object"] = self.objects[id(obj)]
                item["before"] = self.current(obj)
            names = {"Path.__init__": ("rows",), "Path.packet": ("x", "y", "original"),
                     "Path.toggle": ("i", "x", "add"), "Path.join": ("target",),
                     "Path.extend": ("vertices",), "clip": ("vertices", "q"),
                     "shadow": ("rows", "pair"), "produce": ("c",), "packet_family": ("c",),
                     "result": ("c", "path", "facts", "status", "events")}[name]
            item["arguments"] = {key: normalized(loc[key]) for key in names if key in loc}
            call_id = len(self.events)
            item["call_id"] = call_id
            self.events.append(item)
            self.pending[id(frame)] = call_id
        else:
            item = {"kind": "return", "call_id": self.pending.pop(id(frame)),
                    "function": name, "source": self.files[filename], "returned": normalized(arg)}
            if "self" in loc:
                item["path_object"] = self.objects[id(loc["self"])]
                item["after"] = self.current(loc["self"])
                if name == "Path.packet":
                    item["retained_base"] = normalized(loc["base"])
            self.events.append(item)

def profiled_produce(mechanisms, model, case):
    observer = Observe(model, mechanisms)
    before = copy.deepcopy(case)
    old_profiler = sys.getprofile()
    try:
        sys.setprofile(observer)
        result = mechanisms.produce(case)
    finally:
        sys.setprofile(old_profiler)
    return normalized(result), observer.events, case == before

def profiled_factor(engine, parents, before, after):
    events = []
    filename = str(Path(engine.__file__).resolve())
    def observe(frame, event, arg):
        if str(Path(frame.f_code.co_filename).resolve()) != filename:
            return
        name = frame.f_code.co_name
        if name not in ("factor", "atomic") or event not in ("call", "return"):
            return
        loc = frame.f_locals
        entry = {"kind": event, "function": name, "source": "engine.py"}
        if event == "call":
            names = ("raw", "before", "after") if name == "factor" else ("raw", "before", "index", "leaf")
            entry["arguments"] = {key: normalized(loc[key]) for key in names}
        else:
            entry["returned"] = normalized(arg)
            if name == "factor":
                entry["final_working_state"] = normalized(loc["cur"])
                entry["step_count"] = len(loc["steps"])
        events.append(entry)
    old = sys.getprofile()
    try:
        sys.setprofile(observe)
        answer = engine.factor(parents, before, after)
    finally:
        sys.setprofile(old)
    return answer, events

def clip_control(model, path, q):
    try:
        answer, layers = model.clip([model.state(vertex) for vertex in path], q)
        return {"outcome": "returned", "path": normalized(answer), "layers": normalized(layers)}
    except AssertionError as exc:
        return {"outcome": "raised", "exception": "AssertionError", "message": str(exc)}

def run_case(engine, original_verify, model, mechanisms, route_verify, arm, permutation):
    before = permuted_views(MASKS[arm], permutation)
    source = permutation[SOURCE[arm]]
    receipt = engine.atomic(PARENTS, before, source, LEAF)
    factor, factor_trace = profiled_factor(engine, PARENTS, before, receipt["after"])
    receipt_verification = {"atomic": normalized(original_verify.verify_atomic(receipt)),
                            "factor": original_verify.verify_factor(factor)}
    before_projected = projection(receipt["before"], CHILDREN)
    after_projected = projection(receipt["after"], CHILDREN)
    q = receipt["tau_before"]
    case_minimal = {"identity": ["M1", {"kind": "layers", "q": q}, after_projected, {}]}
    output_minimal, trace, unchanged = profiled_produce(mechanisms, model, case_minimal)
    case_validation = {"identity": ["M1", {"kind": "layers", "q": q, "k": 3, "a": [1, 1, 1]},
                                    after_projected, {"peak": receipt["tau_after"]}]}
    output_validation = normalized(mechanisms.produce(case_validation))
    path = output_minimal["path"]
    before_indices = [i for i, state in enumerate(path) if state == before_projected]
    after_indices = [i for i, state in enumerate(path) if state == after_projected]
    if len(path) == 1:
        direction = "stationary"
    elif before_indices == [0]:
        direction = "forward"
    elif before_indices == [len(path) - 1]:
        direction = "reverse"
    else:
        direction = "unresolved"
    controls = {
        "direct_clip": clip_control(model, [before_projected, after_projected], q),
        "default_shadow": normalized(model.shadow(model.state(after_projected))),
        "ordered_shadow": normalized(model.shadow(model.state(after_projected), (permutation[1], permutation[2]))),
        "reverse_shadow": normalized(model.shadow(model.state(after_projected), (permutation[2], permutation[1]))),
    }
    if arm == "active":
        supplied_endpoint = projection(permuted_views(REPAIR_MASKS, permutation), CHILDREN)
        controls["supplied_endpoint_clip"] = {
            "supplied_endpoint": supplied_endpoint,
            "result": clip_control(model, [before_projected, after_projected, supplied_endpoint], q),
        }
        oriented = path if direction == "forward" else list(reversed(path))
        compensated_before = audit_lift_root_projection(receipt["before"], oriented[-2])
        compensated = engine.atomic(PARENTS, compensated_before, source, LEAF)
        expected_after = audit_lift_root_projection(receipt["before"], oriented[-1])
        controls["compensated_loss"] = {
            "harness_oriented_path": oriented,
            "receipt": compensated,
            "original_verifier": normalized(original_verify.verify_atomic(compensated)),
            "matches_reconstructed_endpoint": compensated["after"] == expected_after,
            "same_edit_identifiers": (compensated["index"], compensated["leaf"])
                                     == (receipt["index"], receipt["leaf"]),
            "same_typed_receipt": compensated == receipt,
            "status": "audit orientation and full-state reconstruction; no native adopter",
        }
    swapped_case = copy.deepcopy(case_validation)
    swapped_case["identity"][1]["q"] = 3 - q
    swapped_output = normalized(mechanisms.produce(swapped_case))
    controls["swapped_cap"] = {
        "case": swapped_case, "output": swapped_output,
        "route_verifier_errors": route_verify.verify_record(swapped_case, swapped_output),
        "cap_matches_receipt": swapped_case["identity"][1]["q"] == receipt["tau_before"],
        "status": "unauthenticated-cap audit counterfactual",
    }
    record = {
        "key": {"arm": arm, "permutation": list(permutation)},
        "receipt": receipt, "factor_receipt": factor, "receipt_verification": receipt_verification,
        "projection": {"parent": receipt["parent"], "children": CHILDREN,
                       "before": before_projected, "after": after_projected},
        "case_minimal": case_minimal, "output_minimal": output_minimal,
        "minimal_route_verifier_errors": route_verify.verify_record(case_minimal, output_minimal),
        "case_validation": case_validation, "output_validation": output_validation,
        "route_verifier_errors": route_verify.verify_record(case_validation, output_validation),
        "same_scientific_output": {k: v for k, v in output_minimal.items() if k != "identity"}
                                  == {k: v for k, v in output_validation.items() if k != "identity"},
        "input_case_unchanged": unchanged,
        "audit_analysis": {"before_indices": before_indices, "after_indices": after_indices,
                           "direction": direction, "native_orientation_performed": False,
                           "native_full_state_adoption_performed": False},
        "controls": controls,
    }
    return normalized(record), {"key": record["key"], "events": trace, "factor_events": factor_trace}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope-commit", required=True)
    ap.add_argument("--source-root", type=Path, default=HERE)
    ap.add_argument("--output-dir", type=Path, required=True)
    args = ap.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.scope_commit):
        raise ValueError("scope commit must be an immutable 40-hex Git identifier")
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise ValueError("output directory must be absent or empty")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    commit, identities = source_check(args.source_root)
    engine = load("receipt_original_engine", args.source_root / "source/v16.26/engine.py")
    original_verify = load("receipt_original_verify", args.source_root / "source/v16.26/verify.py")
    model = load("model", args.source_root / "source/v16.54/model.py")
    mechanisms = load("receipt_original_mechanisms", args.source_root / "source/v16.54/mechanisms.py")
    route_verify = load("receipt_original_route_verify", args.source_root / "source/v16.54/verifier.py")
    records, traces, failures = [], [], []
    for permutation in itertools.permutations(range(3)):
        for arm in ("active", "quiet"):
            try:
                record, trace = run_case(engine, original_verify, model, mechanisms, route_verify, arm, permutation)
                records.append(record)
                traces.append(trace)
                if record["route_verifier_errors"] or not record["same_scientific_output"] or not record["input_case_unchanged"]:
                    failures.append({"key": record["key"], "reason": "original validation or input preservation failed"})
            except Exception as exc:
                failures.append({"key": {"arm": arm, "permutation": list(permutation)},
                                 "exception": type(exc).__name__, "message": str(exc)})
    doc = {
        "schema": "receipt-packet-route-primary/v1", "scope_commit": args.scope_commit,
        "source_commit": commit, "source_identities": identities,
        "domain": {"parents": PARENTS, "before_masks": MASKS, "source_indices": SOURCE,
                   "lost_leaf": LEAF, "permutations": [list(p) for p in itertools.permutations(range(3))],
                   "permutation_convention": "old view index i becomes permutation[i]", "record_count": 12},
        "records": records, "failures": failures,
        "scope": {"cross_version_composition": "audit wiring", "route_constructor": "unchanged original M1 layers",
                  "original_campaign_reproduced": False, "complete_native_example_qualified": False,
                  "native_bridge_status": "NOT_DERIVED"},
    }
    (args.output_dir / "PRIMARY.json").write_text(serial(doc))
    (args.output_dir / "TRACE.json").write_text(serial({
        "schema": "receipt-packet-readonly-profile/v1", "scope_commit": args.scope_commit,
        "instrumentation": "read-only sys.setprofile; no original function replaced", "records": traces}))
    print(json.dumps({"records": len(records), "failures": len(failures), "complete_native_example_qualified": False}, sort_keys=True))
    return 1 if failures or len(records) != 12 else 0

if __name__ == "__main__":
    raise SystemExit(main())
