"""Compare independently produced results; imports neither scientific checker."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
own=json.loads((root/"independent/RESULT.json").read_text())
structural=json.loads((root/"structural/STRUCTURAL_RESULT.json").read_text())
quantum=json.loads((root/"quantum/RECEIVER_CONTROLS_RESULT.json").read_text())
comparisons=[]


def equal(name,left,right):
    assert left==right, name
    comparisons.append(name)


equal("total_cases",own["structural"]["total"],structural["case_count"])
equal("archive_cases",own["structural"]["checked"]["archive"],structural["archive"]["cases"])
equal("archive_pair_schedule",own["structural"]["archived_pair_schedule_tail_independent"],
      structural["checks"]["all_archive_pair_schedules_match"])
for panel in ("label_permutation","row_rotation"):
    maps={"oriented_endpoints_match":"ordered_endpoints",
          "unordered_endpoints_match":"unordered_endpoints",
          "complete_emitted_path_match":"full_emitted_path",
          "complete_emitted_path_match_up_to_reversal":"full_emitted_path_up_to_reversal"}
    for ours,theirs in maps.items():
        count=sum(own["structural"]["covariance"][panel][arm]["counts"][ours] for arm in ("A","B"))
        equal(panel+":"+ours,count,structural["covariance"][panel]["covariant_counts"][theirs])
for arm in ("A","B","mask","ambiguity"):
    equal("pairs:"+arm,own["structural"]["diagnostic"][arm]["forward_pairs"],
          structural["diagnostics"][arm]["lifecycle"]["packet_pairs"]["0"])
    endpoint=own["structural"]["diagnostic"][arm]["forward_endpoint"]
    equal("probes:"+arm,endpoint[5:7],structural["diagnostics"][arm]["forward_endpoint_probes"])
for ours,theirs in (("H0_mixed","mixed_uniform"),("H1_coherent","pure_uniform")):
    a=own["quantum"]["cases"][ours]; b=quantum["cases"][theirs]
    for key in ("writer_state","carrier","pointer"):
        equal(ours+":"+key,a[key],b[key])
    d=b["masks"]["record_dephase"]; p=b["masks"]["product_marginals"]
    for key,target in (("dephased_state",d["state"]),
                       ("dephased_guard_output",d["guard_output"]),
                       ("dephased_record_marginal",d["masked_record_marginal"]),
                       ("product_state",p["state"]),
                       ("product_guard_output",p["guard_output"]),
                       ("record_dephasing_guard_change_norm_squared",d["guard_response_norm_squared"]),
                       ("record_dephasing_record_marginal_change_norm_squared",d["record_marginal_change_norm_squared"]),
                       ("product_mask_guard_change_norm_squared",p["guard_response_norm_squared"]),
                       ("product_mask_forbidden_coordinate_weight",p["outside_Q_weight"]),
                       ("instrument_branch_probabilities",d["event_probabilities_K_i"])):
        equal(ours+":"+key,a[key],target)
    equal(ours+":fixed_carrier",a["record_dephasing_preserves_complete_carrier"],d["same_complete_carrier_marginal"])
    equal(ours+":valid_Q",a["record_dephasing_preserves_Q"],d["in_Q"])
    equal(ours+":outside_writer_image",a["record_dephasing_outside_intact_writer_image"],not d["in_intact_writer_image"])
equal("basis_size",own["quantum"]["hermitian_basis_elements_checked"],len(quantum["fixed_writer_theorem"]["basis"]))
equal("full_carrier_gap",own["quantum"]["H0_H1_carrier_difference_norm_squared"],quantum["population_only_adverse_control"]["carrier_difference_norm_squared"])
result={"status":"PASS_PRIMARY_INDEPENDENT_AGREEMENT","comparisons":len(comparisons),
        "checked":comparisons,"full_structural_records_compared":own["structural"]["total"],
        "full_quantum_matrices_compared":True,
        "native_binding":"NOT_DERIVED"}
(root/"independent/COMPARISON.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps({"status":result["status"],"comparisons":len(comparisons)},sort_keys=True))
