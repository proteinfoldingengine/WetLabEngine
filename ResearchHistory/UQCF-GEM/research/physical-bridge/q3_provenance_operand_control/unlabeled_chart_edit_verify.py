"""An unlabeled one-incidence change determines a support edit type, NOT its grade history.

Imports unchanged original q3 worker, independent verifier, v16.25 exact
P1 push and v16.23 joint gluer. Tests every full original A/B/N primitive
frame, all 24x24 independent role presentations of the disputed edit,
and a strict W1/W2 grade jump countermodel.

The grade, temporal pairing and call are external audit data; NO grade is
passed to the historical q3 membership worker.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import hashlib
import importlib
import json
import sys


ROOT=Path(__file__).resolve().parents[3]
PRE=ROOT/"research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge"
DEMO=ROOT/"demos"
FILES={
    PRE/"p1_q3_original_amount_custody_gap.py":"21835b7d0a5022b51c30e84fd0947b17e2a1cfa5",
    PRE/"p1_joint_grade_reader_boundary.py":"219b7731dcad82062d5366aceb70a99c7efca852",
    DEMO/"v16.25-pruning-refinement-closure/engine.py":"e9c576a2590c8e16812f1b3fa0436111e3648f1c",
    DEMO/"v16.23-overlap-descent/engine.py":"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",
}
P=(-1,0,1,1,0,0,5,5,5,0)
U=tuple(range(10))


def blob(path):
    raw=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()


def uncolored_change(before,after):
    """No indexing or reference to role number, original worker or grades."""
    old=list((Counter(before)-Counter(after)).elements())
    new=list((Counter(after)-Counter(before)).elements())
    assert len(old)==len(new)==1,(before,after,old,new)
    a,b=old[0],new[0]
    bit=a^b
    assert bit>0 and bit&(bit-1)==0,(a,b)
    site=bit.bit_length()-1
    return {"old_support":a,"new_support":b,"changed_site":site,
            "kind":"gain" if b&bit else "loss"}


def view(mask):
    return tuple(v for v in U if mask & (1<<v))


def witness_grades(gl,source,masks):
    views=tuple(view(m) for m in masks)
    vals=tuple(gl["push"](P,U,v,source) for v in views)
    joint=gl["glue_many"](P,views,vals,positive=True)
    assert joint==tuple(F(x) for x in source)
    return views,vals


def run():
    for path,sha in FILES.items():
        assert blob(path)==sha,(str(path),blob(path),sha)
    sys.path.insert(0,str(PRE))
    try:
        stock=importlib.import_module("p1_q3_exterior_clearance_destination")
        gap=importlib.import_module("p1_q3_original_amount_custody_gap")
        reader=importlib.import_module("p1_joint_grade_reader_boundary")
        p1=reader.load("q3_unlabeled_exact_p1_original",DEMO/"v16.25-pruning-refinement-closure/engine.py")
        gl=reader.v23_grade_functions(DEMO/"v16.23-overlap-descent/engine.py")

        tracks=stock.run(DEMO)
        original_gap=gap.run(ROOT)
        assert original_gap["windows"]["A"]["window_unprotected"]==[19]
        assert original_gap["windows"]["B"]["window_unprotected"]==[]
        assert original_gap["windows"]["N"]["window_unprotected"]==[20]

        coverage={}
        for arm,key in (("A","present"),("B","absent"),("N","owner_preserving_control")):
            path=tracks[key]["path"]
            observed=[uncolored_change(a,b) for a,b in zip(path,path[1:])]
            assert len(observed)==len(path)-1
            for (a,b),event in zip(zip(path,path[1:]),observed):
                assert sum((x^y).bit_count() for x,y in zip(a,b))==1
                match=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
                assert len(match)==1
                i=match[0]
                assert event["old_support"]==a[i]
                assert event["new_support"]==b[i]
            duplicate_states=sum(any(v>1 for v in Counter(x).values()) for x in path)
            coverage[arm]={"primitive_edits":len(observed),
                           "all_uncolored_single_edit_differences_unique":True,
                           "frames_with_duplicate_support_types":duplicate_states,
                           "losses":sum(z["kind"]=="loss" for z in observed),
                           "gains":sum(z["kind"]=="gain" for z in observed)}

        A=tracks["present"]["path"]
        pre,post=A[18],A[19]
        assert pre==[539,551,673,881] and post==[539,551,673,865]
        target=uncolored_change(pre,post)
        assert target=={"old_support":881,"new_support":865,"changed_site":4,"kind":"loss"}

        # Every independent presentation of the pre/post arrays produces
        # the same intrinsic observed support edit. Swapping rows between
        # snapshots is a presentation change in the observer, NOT a legal
        # alternative stock history.
        all_perms=list(permutations(range(4)))
        count=0
        for x in all_perms:
            a=tuple(pre[i] for i in x)
            for y in all_perms:
                b=tuple(post[i] for i in y)
                assert uncolored_change(a,b)==target
                count+=1
        assert count==576

        # Inherited original P1 push is defined on the uniquely inferred
        # nested chart values, but continuity is not a consequence of the
        # matching alone.
        fine=view(target["old_support"])
        coarse=view(target["new_support"])
        assert set(coarse)<set(fine)
        assert 6 in coarse and 8 in coarse and 4 not in coarse
        assert set(fine)-set(coarse)=={4}

        base=tuple(F(10) for _ in U)
        after=list(base)
        after[6]+=F(1)
        after[8]+=F(2)
        after[5]-=F(3)
        after=tuple(after)
        assert all(v>0 for v in after) and sum(base)==sum(after)
        before_grade=p1.push_between(P,U,fine,base)
        restricted=p1.push_between(P,fine,coarse,before_grade)
        independent=p1.push_between(P,U,coarse,base)
        mutated=p1.push_between(P,U,coarse,after)
        assert restricted==independent
        assert restricted!=mutated
        before_dict=dict(zip(fine,before_grade))
        restricted_dict=dict(zip(coarse,restricted))
        mutated_dict=dict(zip(coarse,mutated))
        assert restricted_dict[6]==F(10) and mutated_dict[6]==F(11)
        assert restricted_dict[8]==F(10) and mutated_dict[8]==F(12)
        assert before_dict[6]==before_dict[8]==F(10)

        # The original W1/W2 checker verifies the FULL A trajectory with
        # the strictly positive grade jump at the unique disputed step.
        ambient=[base]*19+[after]*(len(A)-19)
        checked=gap.check(A,ambient)
        # PR228's W1/W2 checker returns an ambient 10-site grade vector,
        # whereas the archived v16.25 push returns one entry per retained
        # chart site. Compare on the SAME retained coordinates.
        assert tuple(checked[18][3][v] for v in fine)==before_grade
        assert tuple(checked[19][3][v] for v in coarse)==mutated
        for t in (18,19):
            src=base if t==18 else after
            views,grades=witness_grades(gl,src,A[t])
            assert grades[3]==p1.push_between(P,U,views[3],src)
        # Non-jumping true P1 ambient assignment also satisfies full
        # W1/W2 with W3 on this same support edit.
        stable=gap.check(A,[base]*len(A))
        assert tuple(stable[18][3][v] for v in fine)==before_grade
        assert tuple(stable[19][3][v] for v in coarse)==restricted

        # W2 ensures identical retained support types have identical grades
        # on a compatible same-time cover. A positive incompatible changed
        # duplicate is refused by the archived existing joint grade reader.
        duplicate_example=(fine,fine)
        vals=(before_grade,tuple(F(x)+(F(1) if v==0 else F(0))
                                 for v,x in zip(fine,before_grade)))
        try:
            gl["glue_many"](P,duplicate_example,vals,positive=True)
        except ValueError as e:
            assert str(e)=="incompatible overlap sources",str(e)
        else:
            raise AssertionError("different grades on identical charts passed")

        return {"status":"PASS",
                "scope":"consecutive unordered support TABLES supplied; no intrinsic event occurrence or original-grade stock input",
                "original_sources_git_blobs":{str(path.relative_to(ROOT)):sha for path,sha in FILES.items()},
                "original_q3_paths_and_independent_verifier_replayed":True,
                "unordered_primitive_edit_census":coverage,
                "A18_A19_uncolored_support_delta":target,
                "all_independent_pre_post_role_permutations":count,
                "unique_changed_SUPPORT_type_without_role_index":True,
                "continuing_physical_chart_and_grade_UNEARNED":True,
                "inherited_P1_restriction_available_on_inferred_nested_views":True,
                "strict_positive_W1_W2_countermodel_jumps_at_A18_A19":True,
                "countermodel_changed_receiver_source_leaf6_from_to":[str(restricted_dict[6]),str(mutated_dict[6])],
                "countermodel_changed_receiver_source_leaf8_from_to":[str(restricted_dict[8]),str(mutated_dict[8])],
                "W1_W2_does_not_force_inherited_P1_restriction_even_when_chart_type_matched":True,
                "stable_preparation_satisfies_W1_W2_and_W3":True,
                "original_joint_grade_reader_rejects_incompatible_identical_chart_grades":True,
                "original_stock_never_reads_edited_chart_P1_grade":True,
                "native_bridge":"NOT_DERIVED"}
    finally:
        sys.path.pop(0)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
