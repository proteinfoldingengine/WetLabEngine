"""Prospectively scoped two-arm replay of unchanged v16.26 receipt functions.

No receiver callback or native dispatcher is added. The original independent
verifier checks each returned receipt. A separately authored checker compares
the full receipts to a fresh finite-set reconstruction.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source/v16.26"
SOURCE_COMMIT = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
SCOPE_COMMIT = "af020b6d128c489ef7b7e8a26a94932e62dafad1"
EXPECTED = {"engine.py":"c10ac57f988a439144e21898bd2b33ece0838a9b",
            "verify.py":"91cd1e507e955683e744fbdbb0745cac19d66cb3"}
PARENTS = (-1,0,1,1)
BEFORE = {
    "active": ((0,1,2,3),(0,1,2),(0,1,3)),
    "quiet": ((0,1,3),(0,1,2),(0,1,3)),
}


def sources():
    identity = {}
    for name, expected in EXPECTED.items():
        raw = (SOURCE/name).read_bytes()
        blob = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        if blob != expected:
            raise ValueError("Original source identity mismatch: "+name)
        identity[name] = {"git_blob":blob,"sha256":hashlib.sha256(raw).hexdigest(),
                          "bytes":len(raw),"source_commit":SOURCE_COMMIT}
    return identity


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_json(path, value):
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")


def main(out):
    if sys.flags.optimize:
        raise ValueError("Assertions must remain enabled")
    original = sources()
    engine = load("receipt_original_engine", SOURCE/"engine.py")
    verifier = load("receipt_original_verifier", SOURCE/"verify.py")
    parsed = ast.parse((SOURCE/"engine.py").read_text())
    factor_node = next(n for n in parsed.body if isinstance(n,ast.FunctionDef) and n.name=="factor")
    consumed = sorted({n.slice.value for n in ast.walk(factor_node)
        if isinstance(n,ast.Subscript) and isinstance(n.value,ast.Name) and n.value.id=="d"
        and isinstance(n.slice,ast.Constant) and isinstance(n.slice.value,str)})
    assert consumed == ["after"]
    result = {"schema_version":1,"status":"PASS","source_commit":SOURCE_COMMIT,
              "scope_commit":SCOPE_COMMIT,"source_identities":original,"arms":{},
              "observations":{},"factor_receipt_fields_consumed":consumed}
    traces = {}
    for arm, before in BEFORE.items():
        receipt = engine.atomic(PARENTS,before,0,3)
        atomic_verdict = verifier.verify_atomic(receipt)
        endpoint = (tuple(v for v in before[0] if v != 3),*before[1:])
        calls = []
        adopted = []
        engine_path = (SOURCE/"engine.py").resolve()

        def profile(frame, kind, value):
            if Path(frame.f_code.co_filename).resolve()!=engine_path:
                return
            name = frame.f_code.co_name
            if kind == "call" and name == "atomic":
                d = frame.f_locals
                calls.append({"function":"atomic","parent_caller":frame.f_back.f_code.co_name,
                              "index":d["index"],"leaf":d["leaf"],
                              "before":[list(y) for y in d["before"]]})
            if kind == "return" and name == "factor":
                d = frame.f_locals
                adopted.append({"function":"factor",
                    "current":[list(y) for y in d["cur"]],
                    "last_atomic_after":d["steps"][-1]["after"]})

        sys.setprofile(profile)
        try:
            factored = engine.factor(PARENTS,before,endpoint)
        finally:
            sys.setprofile(None)
        factor_verdict = verifier.verify_factor(factored)
        assert factored["steps"] == [receipt]
        assert len(calls)==1 and calls[0]["parent_caller"]=="factor"
        assert calls[0]["index"]==0 and calls[0]["leaf"]==3
        assert adopted == [{"function":"factor","current":receipt["after"],
                            "last_atomic_after":receipt["after"]}]
        expected_tau = (1,2) if arm=="active" else (2,2)
        assert (receipt["tau_before"],receipt["tau_after"])==expected_tau
        assert receipt["trigger"] is (arm=="active")
        assert receipt["parent"]==1
        assert receipt["before"][1:]==receipt["after"][1:]
        assert receipt["before"][0]!=receipt["after"][0]
        result["arms"][arm] = {"atomic":receipt,"factor":factored}
        result["observations"][arm] = {
            "original_atomic_verifier_return":list(atomic_verdict),
            "original_factor_verifier_return":factor_verdict,
            "source_event_nonidentity":True,"parent_derived_from_input_array":1,
            "receiving_views_unchanged":True,"factor_adopted_after":True,
            "factor_internal_atomic_calls":1,
            "duplicate_indexed_views":len(set(before))<len(before),
        }
        traces[arm] = {"calls":calls,"adoption":adopted}
    assert result["arms"]["active"]["atomic"]["before"][1:]==result["arms"]["quiet"]["atomic"]["before"][1:]
    assert result["arms"]["active"]["atomic"]["after"][1:]==result["arms"]["quiet"]["atomic"]["after"][1:]
    assert sources()==original
    result["source_unchanged_after_execution"] = True
    result["native_bridge_status"] = "NOT_DERIVED"
    result["disposition"] = "CONDITIONAL_PRODUCER_ONLY"
    result["scope"] = {
        "accepted_occurrence_is_input":True,
        "parent_array_is_input_native_relation":True,
        "factor_endpoint_is_supplied":True,
        "harness_is_not_a_native_dispatcher":True,
        "quiet_diagnostic_replaces_no_previous_quiet_family":True,
        "quiet_duplicate_views_outside_original_distinct_view_enumeration":True,
        "known_static_predictions_not_new_theorem":True,
        "physical_milestone":False,
    }
    out.mkdir(parents=True,exist_ok=True)
    write_json(out/"PRIMARY.json",result)
    write_json(out/"FACTOR_TRACE.json",traces)
    print(json.dumps({"status":"PASS","arms":2,"original_atomic_verifications":2,
        "original_factor_verifications":2,"receiving_views_changed":0,
        "native_bridge_status":"NOT_DERIVED"},sort_keys=True))


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,default=ROOT/"receipt_results")
    main(parser.parse_args().output_dir)
