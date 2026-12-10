"""Operational response classes, rather than literal method names.

New retrospective diagnostics of unchanged original modules. The paused-frame
intervention is explicitly a supplied counterfactual harness. It is not an
inherited trigger or a claim that every intervened path is a single-packet
certificate. Expected failures are recorded.
"""
from pathlib import Path
import hashlib
import importlib.util
import itertools
import json
import sys

ROOT = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def originals():
    inventory = json.loads((ROOT / "source_inventory.json").read_text())
    for item in inventory["files"]:
        data = (ROOT / item["local"]).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"]
        assert hashlib.sha1(b"blob " + str(len(data)).encode()
                            + b"\0" + data).hexdigest() == item["git_blob"]
    model = load("quotient_original_model", ROOT / "source/model.py")
    old = sys.modules.get("model")
    sys.modules["model"] = model
    try:
        mechanism = load("quotient_original_mechanisms", ROOT / "source/mechanisms.py")
    finally:
        if old is None:
            del sys.modules["model"]
        else:
            sys.modules["model"] = old
    universe = load("quotient_original_universe", ROOT / "source/universe.py")
    verifier = load("quotient_original_verifier", ROOT / "source/verifier.py")
    return model, mechanism, universe, verifier


def primitive_changes(path):
    out = []
    for a, b in zip(path, path[1:]):
        changes = [(i, x, x in rb)
                   for i, (ra, rb) in enumerate(zip(a, b))
                   for x in ra ^ rb]
        assert len(changes) == 1
        out.append(list(changes[0]))
    return out


def finite_quotient_theorem():
    # Every nonempty intervention family over three-row x-availability.
    # Compare exact response partitions, not only their cardinalities.
    mask_universe = tuple(range(8))
    families = pairs = 0
    for family_bits in range(1, 256):
        availability = [a for a in mask_universe if family_bits & (1 << a)]
        probeable = 0
        for a in availability:
            probeable |= 7 ^ a
        signatures = {u: tuple(u & (7 ^ a) for a in availability)
                      for u in mask_universe}
        predicted = {u: u & probeable for u in mask_universe}
        for u, v in itertools.product(mask_universe, repeat=2):
            assert (signatures[u] == signatures[v]) == (predicted[u] == predicted[v])
            pairs += 1
        families += 1
    assert families == 255 and pairs == 16320
    return {"possible_pending_row_masks": 8,
            "possible_availability_interventions": 8,
            "complete_nonempty_intervention_families": families,
            "exact_pairwise_equivalence_checks": pairs}


def name_is_not_semantics(model, verifier):
    # The rebound target here is a supplied diagnostic, not a newly derived
    # native target producer. Different original names can implement one law.
    rows = [frozenset(j for j in range(3) if mask & (1 << j))
            for mask in range(1, 8)]
    count = changed = 0
    for table in itertools.product(rows, repeat=3):
        for x, y in itertools.permutations(range(3), 2):
            packet = model.Path(table)
            packet.packet(x, y)
            target = tuple(row | ({x} if y in row else set()) for row in table)
            joined = model.Path(table)
            joined.join(target)
            assert packet.vertices == joined.vertices
            floors = [len(row) for row in table]
            taus = list(map(model.tau, packet.vertices))
            errors, got = verifier._primitive(packet.vertices, {"a": floors, "k": 3},
                                               min(taus), max(taus))
            assert errors == [] and got == taus
            count += 1
            changed += len(packet.vertices) > 1
    assert count == 2058
    return {"complete_three_label_three_row_cases": count,
            "nonidentity_cases": changed,
            "all_original_packet_join_full_traces_identical": True,
            "target_relation_supplied_in_diagnostic": True,
            "native_target_producer_derived": False}


def potential_mask_fixture(model, mechanism, universe, verifier):
    A = model.state([{1, 2}, {0, 1, 3}, {1, 2}, {0}, {3}])
    floors = [2, 2, 2, 1, 1]
    x = 0
    B = list(A)
    B[0] = B[0] | {x}
    B = model.state(B)
    prepared = list(A)
    prepared[1] = prepared[1] - {x}
    prepared = model.state(prepared)
    arms = []
    for y in (1, 2):
        case = universe.case("M1", "packet", 4, floors, 3, A, [x, y])
        baseline = mechanism.produce(case)
        assert verifier.verify_record(case, baseline) == []
        baseline_path = [model.state(v) for v in baseline["path"]]
        assert baseline_path[1] == B
        assert baseline["tau"] == [3, 3, 2]
        mask = [i for i in range(1, len(A)) if y in A[i] and x not in B[i]]
        potential = [i for i in range(1, len(A)) if y in A[i]]
        assert mask == [2]
        assert potential == ([1, 2] if y == 1 else [2])

        # Pre-entry intervention: two legal original M1 cases, with the same
        # actual source-row gain and the same 3 -> 2 packet contract.
        pcase = universe.case("M1", "packet", 4, floors, 3, prepared, [x, y])
        pre = mechanism.produce(pcase)
        assert verifier.verify_record(pcase, pre) == []
        pre_path = [model.state(v) for v in pre["path"]]
        assert primitive_changes(pre_path)[0] == [0, 0, True]
        assert pre_path[-1][1] == (frozenset({0, 1, 3}) if y == 1
                                   else frozenset({1, 3}))
        assert primitive_changes(pre_path)[1] == ([1, 0, True] if y == 1 else [2, 0, True])
        assert pre["tau"][0] == 3 and pre["tau"][-1] == 2

        # Retain the actual active frame/base, and inject one legal original
        # toggle into current state. This is a counterfactual harness.
        captured = []

        def trace(frame, event, arg):
            if (frame.f_code is model.Path.packet.__code__ and event == "line"
                    and "base" in frame.f_locals and not captured):
                local = frame.f_locals
                path = local["self"]
                if path.last == B and len(path.vertices) == 2:
                    captured.append({"x": local["x"], "y": local["y"],
                                     "base": model.plain(local["base"]),
                                     "next_unvisited_row": 1})
                    path.toggle(1, 0, False)
                    assert local["base"] == A
            return trace

        old_trace = sys.gettrace()
        try:
            sys.settrace(trace)
            mid = mechanism.produce(case)
        finally:
            sys.settrace(old_trace)
        assert len(captured) == 1 and captured[0]["base"] == model.plain(A)
        mid_path = [model.state(v) for v in mid["path"]]
        assert primitive_changes(mid_path)[:2] == [[0, 0, True], [1, 0, False]]
        assert primitive_changes(mid_path)[2] == ([1, 0, True] if y == 1 else [2, 0, True])
        assert mid_path[-1] == pre_path[-1]
        errors, taus = verifier._primitive(mid_path, case["identity"][1], 2, 3)
        assert errors == [] and min(taus) >= 2 and max(taus) <= 3
        certificate_errors = verifier.verify_record(case, mid)
        # Both interleaved paths correctly fail the original single-packet
        # certificate: the external probe deletes an incidence. Endpoint
        # equality alone does not make an interleaved path a packet witness.
        assert "packet deleted an incidence" in certificate_errors
        if y == 1:
            assert certificate_errors == ["packet deleted an incidence"]
        else:
            assert len(certificate_errors) > 1
        arms.append({
            "y": y,
            "baseline_path": baseline["path"],
            "baseline_tau": baseline["tau"],
            "baseline_original_verifier_errors": [],
            "baseline_residual_mask": mask,
            "captured_potential_mask": potential,
            "pre_entry_erasure_path": pre["path"],
            "pre_entry_erasure_tau": pre["tau"],
            "pre_entry_original_verifier_errors": [],
            "pre_entry_next_write_after_source": primitive_changes(pre_path)[1],
            "paused_erasure_path": mid["path"],
            "paused_erasure_tau": taus,
            "paused_frame_capture": captured[0],
            "paused_primitive_guard_errors": [],
            "paused_next_write_after_probe": primitive_changes(mid_path)[2],
            "paused_single_original_packet_certificate_errors": certificate_errors,
            "paused_experiment_is_supplied_counterfactual_harness": True,
        })
    assert arms[0]["baseline_path"] == arms[1]["baseline_path"]
    assert arms[0]["pre_entry_erasure_path"][-1] != arms[1]["pre_entry_erasure_path"][-1]
    assert arms[0]["paused_erasure_path"][-1] != arms[1]["paused_erasure_path"][-1]
    contexts = {"stopped_original_toggle": 0, "active_packet_y1": 3,
                "active_packet_y2": 2}
    # Here bits0,1 denote probe row1 and common receiver row2.
    signatures = {
        key: [u & (3 ^ a) for a in (1, 0)]
        for key, u in contexts.items()
    }
    assert len({s[0] for s in signatures.values()}) == 2
    assert len({tuple(s) for s in signatures.values()}) == 3
    assert len({tuple(signatures[k]) for k in ("active_packet_y1", "active_packet_y2")}) == 2
    next_profiles = {
        key: [next((j + 1 for j in range(2) if mask & (1 << j)), None)
              for mask in values]
        for key, values in signatures.items()
    }
    assert next_profiles == {"stopped_original_toggle": [None, None],
                             "active_packet_y1": [2, 1],
                             "active_packet_y2": [2, 2]}
    return {
        "initial_table": model.plain(A), "floors": floors, "arms": arms,
        "fixed_source_actual_edit": [0, 0, True],
        "baseline_active_context_response_classes": 1,
        "with_probe_active_context_response_classes": 2,
        "including_stopped_toggle_baseline_classes": 2,
        "including_stopped_toggle_with_probe_classes": 3,
        "response_edit_masks_on_two_receiver_rows": signatures,
        "next_write_row_profiles_identity_then_probe": next_profiles,
        "binary_memory_scope": "Relative to stated fixed contexts, x/cursor/current state and admissible query family; not measured program memory or Shannon entropy without a prior.",
    }


def main():
    model, mechanism, universe, verifier = originals()
    result = {
        "status": "PASS",
        "verified_original_sources": 4,
        "response_equivalence": finite_quotient_theorem(),
        "method_names_are_not_required": name_is_not_semantics(model, verifier),
        "potential_mask_witness": potential_mask_fixture(model, mechanism, universe, verifier),
        "native_binding_derived": False,
        "new_physical_trigger_or_preparation_claimed": False,
        "scope": "Exact operational quotient and bounded original-source diagnostics; external interventions and target computation remain supplied.",
    }
    (ROOT / "results.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
