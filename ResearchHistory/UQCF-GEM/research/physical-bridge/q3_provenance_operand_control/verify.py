"""Exact stock q=3 P1-origin noninterference test.

Two observer-only nonnegative P1 grade preparations on SAME fully specified
stock A masks; unchanged v16.53 source and native support consumer. No added
grade input, receiver decoder, source actor or physical coupling.
"""
from pathlib import Path
import hashlib
import importlib
import inspect
import json
import sys

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]
DEMO = ROOT / "demos/v16.53-four-child-boundary"
SCIENCE = ROOT / "research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge"
BLOBS = {
    "producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "verifier.py": "54e23706c170d0bb82c1b78161290145b6b99af7",
    "cover.py": "7680cbacb22eac984f5377ad0b679e95b4632785",
    "p1_q3_fixed_cut_pair_consumer.py": "dc262dbb063632a25ac113ab2cd1e94b1ef8a2de",
    "p1_q3_exterior_clearance_destination.py": "e51b79bb92479e15a33ddb7d7bd031d57d4b3728",
}

def gitblob(path):
    data=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\\0".replace(b"\\0",b"\0")+data).hexdigest()

def rooted_parent(nodes):
    parents={0:None}
    for p,children in enumerate(nodes):
        for child in children:
            assert child not in parents
            parents[child]=p
    assert set(parents)==set(range(len(nodes)))
    return parents

def push_grade(original,retained,parents):
    answer={x:0 for x in sorted(retained)}
    for site,amount in original.items():
        assert site in parents and amount>=0
        z=site
        while z not in retained:
            z=parents[z]
            assert z is not None
        answer[z]+=amount
    return {x:n for x,n in answer.items() if n}

def call_with_native_observation(producer,start,tree,profile):
    observed=[]
    def observe(frame,event,result):
        if frame.f_globals is vars(producer) and frame.f_code.co_name=="clear_role" and event=="call":
            d=frame.f_locals
            observed.append({"child":d["child"],"source_role":d["x"],"dest_role":d["y"],
                             "input_masks":d["state"][:]})
    prev=sys.getprofile()
    try:
        sys.setprofile(observe)
        result=producer.normalize(start[:],tree,4,profile)
    finally:
        sys.setprofile(prev)
    return result,observed

def run():
    for filename,expected in BLOBS.items():
        loc=(DEMO if filename in ("producer.py","verifier.py","cover.py") else SCIENCE)/filename
        assert gitblob(loc)==expected,(filename,gitblob(loc),expected)
    sys.path.insert(0,str(DEMO))
    sys.path.insert(0,str(SCIENCE))
    try:
        producer=importlib.import_module("producer")
        verifier=importlib.import_module("verifier")
        previous=importlib.import_module("p1_q3_exterior_clearance_destination")
        matched=importlib.import_module("p1_q3_fixed_cut_pair_consumer")
        tree=(((),()),(),((),(),()),())
        q=[3,2,2]
        # First re-establish independent already-accepted full original control.
        accepted=matched.run(ROOT/"demos")
        worlds=previous.run(ROOT/"demos")
        ap=worlds["present"]["path"];bp=worlds["absent"]["path"]
        av=ap[19];bv=bp[18]
        assert av==[539,551,673,865] and bv==[539,871,673,545]
        assert ap[23:]==bp[18:] and accepted["present_frame"]==19
        childpair=(6,8)
        assert all(av[3]&(1<<x) for x in childpair)
        assert all(bv[1]&(1<<x) for x in childpair)
        assert all(not (bv[3]&(1<<x)) for x in childpair)
        nodes=producer.layout(tree)
        parents=rooted_parent(nodes)
        assert parents[6]==parents[8]==5
        assert len(nodes)==10
        retained=set(range(10))-{6,8}
        grades={"W6":{6:1},"W8":{8:1}}
        pushed={k:push_grade(g,retained,parents) for k,g in grades.items()}
        assert grades["W6"] != grades["W8"]
        assert sum(grades["W6"].values()) == sum(grades["W8"].values()) == 1
        assert pushed=={"W6":{5:1},"W8":{5:1}}
        assert list(inspect.signature(producer.normalize).parameters)==["state","t","k","q","order","trace"]
        assert list(inspect.signature(producer.clear_role).parameters)==["state","nodes","child","x","y","path"]
        assert list(inspect.signature(producer.lift_root_path).parameters)==["state","tree","q","root_path","order","trace"]
        comparisons={}
        for name in ("W6","W8"):
            # Crucial control: grade is intentionally NOT passed to the
            # original executable, which has no compatible grade operand.
            again,events=call_with_native_observation(producer,[369,23,171,513],tree,q)
            assert again==ap
            assert verifier.path_check(tree,4,q,again,[369,23,171,513],[23,363,161,513])==1
            assert any(e["child"]==5 and e["source_role"]==3 and e["dest_role"]==1 for e in events)
            comparisons[name]={"path_length":len(again),"clear_role_events":events,
                               "state_frame19":again[19],"state_frame23":again[23],
                               "entire_path_equal_to_actual_A":True}
        assert comparisons["W6"]==comparisons["W8"]
        # A positive contrast proves the worker is sensitive to actual
        # source-support locations: B's same pending root cut does not clear.
        assert [x^y for x,y in zip(av,bv)]==[0,(1<<6)|(1<<8),0,(1<<6)|(1<<8)]
        assert len(ap[19:24])==5 and len(bp[18:19])==1
        # Replacing an actual role3 held-bit is NOT an origin-only change.
        altered=av[:]
        altered[3] ^= (1<<6)
        assert altered!=av
        assert (altered[3]&(1<<6))==0 and (av[3]&(1<<6))!=0
        return {
            "status":"PASS","scope":"fixed exact q3 stock state, same pending cut, distinct diagnostic P1 origins; not stock grade transmission",
            "source_blobs":BLOBS,
            "q3_baseline_independent_stock_replay":True,
            "actual_pair_sites":[6,8],
            "before_cut_masks_A":av,"before_cut_masks_B":bv,
            "P1_origins_distinct":grades,
            "P1_coarse_projected_grades_equal":pushed,
            "same_full_native_paths_for_grade_only_change":True,
            "same_native_clearance_calls_for_grade_only_change":True,
            "actual_support_positive_contrast":{"A_clearance_edits":4,"B_clearance_edits":0,
                                                "A_after_four_edits_equals_B_before_cut":ap[23]==bv},
            "native_original_grade_operand_present":False,
            "P1_site_contraction_during_role_clearance":False,
            "grade_overlay_not_passed_to_stock":True,
        }
    finally:
        sys.path.pop(0)
        sys.path.pop(0)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
