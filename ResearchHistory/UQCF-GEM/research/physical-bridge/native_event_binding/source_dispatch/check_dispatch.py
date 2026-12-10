"""Execute exact inherited loss-clearance callers and their causal controls.

No scientific function is patched. The supplied root transition and tree are
explicit premises; this does not derive their physical preparation or coupling.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sys

from source_setup import original_modules

ROOT = Path(__file__).resolve().parent


def plain(rows):
    return [sorted(r) for r in rows]


def to_masks(rows, k):
    return [sum(1 << v for v, row in enumerate(rows) if x in row) for x in range(k)]


def to_rows(masks, count):
    return tuple(frozenset(x for x, mask in enumerate(masks) if mask & (1 << v))
                 for v in range(count))


def differences(a, b):
    return [(i, x, x in b[i]) for i in range(len(a)) for x in sorted(a[i] ^ b[i])]


def main():
    with original_modules() as (modules, objects):
        model, mechanisms, universe, verifier, inherited = modules
        # Original full M9 case: this is an original historical generator input.
        case = universe.guard_case(2, 3, 6, 1, 1, "M9")
        result = mechanisms.produce(case)
        errors = verifier.verify_record(case, result)
        assert errors == []
        nested = [model.state(x) for x in result["nested_path"]]
        parent = [model.state(x) for x in result["path"]]
        rec = result["facts"]["clearance"][0]
        assert rec == {"child": 10, "x": 4, "y": 2, "start": 1, "end": 3}
        first = nested[rec["start"]:rec["end"] + 2]
        assert [differences(a,b) for a,b in zip(first, first[1:])] == [
            [(12, 2, True)], [(12, 4, False)], [(10, 4, False)]
        ]
        assert first[0][10] == {2,3,4} and first[0][11] == {3} and first[0][12] == {4}
        assert first[-1][10] == {2,3} and first[-1][11] == {3} and first[-1][12] == {2}
        parent_only = list(first[0])
        parent_only[10] = parent_only[10] - {4}
        premature_errors = verifier.verify_nested(
            [plain(first[0]), plain(parent_only)],
            result["nodes"], result["targets"], 5)
        assert premature_errors == ["native nesting"]

        event_rows = []
        boundaries = result["facts"]["parent_boundaries"]
        for step, (a,b) in enumerate(zip(parent, parent[1:])):
            i, x, add = differences(a,b)[0]
            child = result["nodes"][0][i]
            before = nested[boundaries[step]]
            active = set().union(*(before[v] for v in result["nodes"][child]))
            unused = sorted(before[child] - active)
            changes = [differences(u,v)[0] for u,v in
                       zip(nested[boundaries[step]:boundaries[step+1]],
                           nested[boundaries[step]+1:boundaries[step+1]+1])]
            expected_clear = not add and x in active
            assert (len(changes)>1) == expected_clear
            assert changes[-1] == (child,x,add)
            assert all(edit[0] in result["nodes"][child] for edit in changes[:-1])
            event_rows.append({
                "parent_step":step, "child":child, "label":x, "add":add,
                "active_descendant_labels":sorted(active),
                "unused_parent_labels":unused, "clearance_required_by_original_branch":expected_clear,
                "committed_nested_edits":[list(e) for e in changes],
            })

        # The original pre-M9 caller accepts a root transition directly.
        # Access through the unchanged loaded module's global namespace.
        clear_role, inherited_hashes = inherited.load_clearance()
        lift = clear_role.__globals__["lift_root_path"]
        data = clear_role.__globals__["data"]
        tree = (((),()),(),(),())
        targets_sequence = (2,2)
        nodes, targets, widths = data(tree,targets_sequence)
        assert nodes == [[1,4,5,6],[2,3],[],[],[],[],[]]
        initial = model.state([range(5),{2,3,4},{3},{4},{2},{3},{2}])
        source_before = tuple(initial[i] for i in nodes[0])
        source_after = (frozenset({2,3}),*source_before[1:])
        root_path = [source_before,source_after]

        def execute(start, supplied_path=root_path, order=range(5)):
            trace=[]
            path=lift(to_masks(start,5),tree,targets_sequence,supplied_path,list(order),trace)
            states=[to_rows(m, len(nodes)) for m in path]
            assert verifier.verify_nested([plain(s) for s in states],nodes,targets,5)==[]
            return states,trace

        positive, positive_trace = execute(initial)
        assert [differences(a,b) for a,b in zip(positive,positive[1:])] == [
            [(3,2,True)],[(3,4,False)],[(1,4,False)]
        ]
        assert positive_trace == [{"kind":"fixed_root_clearance","child":1,"x":4,"y":2}]
        assert positive[-1][3] == {2}

        # Same whole root transition, different current descendant relation:
        # x is absent below, so the original caller makes only the root loss.
        quiet_start=list(initial);quiet_start[3]=frozenset({2});quiet_start=tuple(quiet_start)
        quiet,quiet_trace=execute(quiet_start)
        assert quiet_trace == [] and len(quiet)==2
        assert differences(quiet[0],quiet[1]) == [(1,4,False)]
        assert quiet[-1][2:]==quiet_start[2:]

        # Same whole root event and same unused replacement, but x now lives
        # in the other leaf. The original live reader retargets the clearance.
        swapped=list(initial);swapped[2],swapped[3]=swapped[3],swapped[2];swapped=tuple(swapped)
        retargeted,retarget_trace=execute(swapped)
        assert [differences(a,b) for a,b in zip(retargeted,retargeted[1:])] == [
            [(2,2,True)],[(2,4,False)],[(1,4,False)]
        ]
        assert retargeted[-1][3] == {3}

        # Same receiving state, loss of unused parent label: actual quiet loss.
        unused_after=(frozenset({3,4}),*source_before[1:])
        unused,unused_trace=execute(initial,[source_before,unused_after])
        assert unused_trace == [] and len(unused)==2
        assert unused[-1][2:]==initial[2:]

        unchanged,no_trace=execute(initial,[source_before])
        assert unchanged==[initial] and no_trace==[]

        # Retention control: original gain leaves its operand in current
        # parent support while the receiver stays unchanged. A later fixed
        # loss of 4 consumes that live spare. A fresh caller needs no earlier
        # frame or full root-path history; the two calls concatenate exactly
        # to the original single-call trace.
        compact=list(initial);compact[1]=frozenset({3,4});compact=tuple(compact)
        compact_roots=tuple(compact[v] for v in nodes[0])
        retention=[]
        for a in (1,2):
            gained=(compact_roots[0]|{a},*compact_roots[1:])
            lost=(gained[0]-{4},*gained[1:])
            gain_states,gain_trace=execute(compact,[compact_roots,gained])
            assert gain_trace==[] and len(gain_states)==2
            assert gain_states[-1][2:]==compact[2:]
            whole,whole_trace=execute(compact,[compact_roots,gained,lost])
            # This new call receives only the present native state and the
            # same literal loss event -4 represented by its legal next roots.
            present=gain_states[-1]
            present_roots=tuple(present[v] for v in nodes[0])
            fixed_loss=(present_roots[0]-{4},*present_roots[1:])
            suffix,suffix_trace=execute(present,[present_roots,fixed_loss])
            assert gain_states+suffix[1:]==whole
            assert suffix_trace==whole_trace==[
                {"kind":"fixed_root_clearance","child":1,"x":4,"y":a}]
            assert suffix[-1][3]=={a}
            erased,erase_trace=execute(present,[present_roots,compact_roots])
            assert erased[-1]==compact and erase_trace==[]
            try:
                execute(erased[-1],[compact_roots,
                    (compact_roots[0]-{4},*compact_roots[1:])])
            except Exception as exc:
                assert type(exc).__name__=="ConstructionFailure"
                assert str(exc)=="root deletion below minimum"
                rejection={"exception_type":type(exc).__name__,"message":str(exc)}
            else:
                raise AssertionError("Erased spare unexpectedly admits fixed loss")
            retention.append({
                "earlier_gain_label":a,
                "common_initial_state":plain(compact),
                "original_gain_path":[plain(s) for s in gain_states],
                "receiver_unchanged_during_gain":True,
                "later_fixed_parent_loss_label":4,
                "fresh_call_suffix":[plain(s) for s in suffix],
                "fresh_call_trace":suffix_trace,
                "fresh_call_uses_no_previous_frame_or_path":True,
                "two_call_concatenation_equals_original_whole_path":True,
                "erasure_path":[plain(s) for s in erased],
                "erasure_is_unused_parent_loss_and_keeps_receiver_unchanged":True,
                "loss_after_erasure_rejected":rejection,
                "rejection_is_not_claimed_as_physical_idleness":True,
            })

        # Purely adverse candidate: attempting the actual source mutation
        # first breaks the inherited nesting invariant.
        wrong=list(initial);wrong[1]=wrong[1]-{4}
        wrong_errors=verifier.verify_nested([plain(initial),plain(wrong)],nodes,targets,5)
        assert wrong_errors==["native nesting"]

        # The unused parent label is unique; no ordering tie is doing the work.
        active=set().union(*(initial[i] for i in nodes[1]))
        assert initial[1]-active == {2}
        order_checks=0
        for order in itertools.permutations(range(5)):
            states,tr=execute(initial,order=order)
            assert states==positive and tr==positive_trace
            order_checks+=1
        relabel_checks=0
        for permutation in itertools.permutations(range(5)):
            mapping=dict(enumerate(permutation));inverse={v:k for k,v in mapping.items()}
            renamed=lambda rows:tuple(frozenset(mapping[x] for x in row) for row in rows)
            states,tr=execute(renamed(initial),[renamed(source_before),renamed(source_after)])
            restored=[tuple(frozenset(inverse[x] for x in row) for row in st) for st in states]
            assert restored==positive
            assert tr == [{"kind":"fixed_root_clearance","child":1,"x":mapping[4],"y":mapping[2]}]
            relabel_checks+=1

        # More than one valid endpoint exists if other descendants may also
        # change. This legal longer route is not claimed as native execution.
        alternative=[initial]
        for vertex,label,add in [(2,2,True),(2,3,False),(3,3,True),(3,4,False),(1,4,False)]:
            state=list(alternative[-1]);state[vertex]=state[vertex]|{label} if add else state[vertex]-{label}
            alternative.append(tuple(state))
        assert verifier.verify_nested([plain(s) for s in alternative],nodes,targets,5)==[]
        assert alternative[-1][2]=={2} and alternative[-1][3]=={3}
        assert alternative[-1] != positive[-1]

        full={"case":case,"result":result,"original_verifier_errors":errors}
        serialized=json.dumps(full,indent=2,sort_keys=True)+"\n"
        (ROOT/"full_original_run.json").write_text(serialized)
        answer={
            "status":"PASS",
            "source_objects_verified":objects,
            "current_source_files_verified":5,
            "inherited_source_hashes":inherited_hashes,
            "original_binding_and_verifier_git_reads":"Executed unchanged against exact sparse Git objects; no subprocess or scientific-function adapter",
            "full_original_M9":{
                "case_parameters":{"h":2,"q":3,"r":6,"shift":1,"reverse":1},
                "original_verifier_errors":errors,
                "parent_vertices":len(parent),"nested_vertices":len(nested),
                "clearance_count":len(result["facts"]["clearance"]),
                "record_sha256":hashlib.sha256(serialized.encode()).hexdigest(),
                "first_clearance":rec,
                "first_clearance_nested_prefix":[plain(s) for s in first],
                "premature_parent_deletion_rejected":premature_errors,
                "events":event_rows,
            },
            "direct_inherited_lift":{
                "tree":tree,"targets":targets,"nodes":nodes,
                "parent_before":plain(source_before),"parent_after":plain(source_after),
                "initial":plain(initial),"positive_path":[plain(s) for s in positive],
                "positive_event_trace":positive_trace,
                "same_parent_event_quiet_path":[plain(s) for s in quiet],
                "same_parent_event_quiet_trace":quiet_trace,
                "same_parent_event_retargeted_path":[plain(s) for s in retargeted],
                "same_parent_event_retargeted_trace":retarget_trace,
                "same_receiver_unused_loss_path":[plain(s) for s in unused],
                "same_receiver_unused_loss_trace":unused_trace,
                "no_parent_transition_no_change":True,
                "two_event_retention_controls":retention,
                "premature_parent_deletion_rejected":wrong_errors,
                "unique_replacement_label":2,
                "all_120_order_inputs_same_path":order_checks,
                "all_120_label_renamings_same_restored_path":relabel_checks,
                "legal_longer_alternative_path":[plain(s) for s in alternative],
                "uniqueness_from_nesting_alone_claimed":False,
            },
            "logical_scope":{
                "native_existing_event_to_clearance_dispatch":True,
                "descendant_change_necessary_given_legal_parent_loss_and_nesting":True,
                "parent_loss_occurrence_itself_derived":False,
                "required_parent_path_and_tree_given":True,
                "nested_clearance_precedes_corresponding_parent_mutation":True,
                "physical_time_or_source_causality_inferred":False,
                "M1_gain_binding_derived":False,
                "quantum_binding_derived":False,
            },
        }
        (ROOT/"results.json").write_text(json.dumps(answer,indent=2,sort_keys=True)+"\n")
        print(json.dumps(answer,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
