"""Original q3 four-edit role-copy vs P1 original-unit grade: exact diagnostics.

No role-owned grade invented as a stock operand. Diagnostic role sums are
external observables whose failure of conservation distinguishes incidence
copying from a P1 site-origin transfer.
"""
from fractions import Fraction
from pathlib import Path
import importlib
import json
import sys
import verify as original_control


def local_role_amounts(masks, grade):
    return [sum((a for site,a in grade.items() if mask & (1 << site)),
                Fraction(0)) for mask in masks]


def site_holder_counts(masks, sites):
    return {s:sum(bool(m & (1 << s)) for m in masks) for s in sites}


def tostring(q):
    return str(q)


def run():
    baseline=original_control.run()
    assert baseline["status"]=="PASS"
    root=Path(__file__).resolve().parents[3]
    demo=root/"demos/v16.53-four-child-boundary"
    sci=root/"research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge"
    sys.path.insert(0,str(demo))
    sys.path.insert(0,str(sci))
    try:
        p=importlib.import_module("producer")
        v=importlib.import_module("verifier")
        original=importlib.import_module("p1_q3_exterior_clearance_destination")
        replay=original.run(root/"demos")
        a,b=replay["present"]["path"],replay["absent"]["path"]
        before=a[19]
        assert before==[539,551,673,865] and b[18]==[539,871,673,545]
        whole=a[19:24]
        assert len(whole)==5 and whole[-1]==b[18]
        assert v.path_check((((),()),(),((),(),()),()),4,[3,2,2],a,
                            [369,23,171,513],[23,363,161,513])==1

        # Original source and destination roles are 3 and 1. Match all FOUR
        # unmodified primitive actions, including their add/delete polarity.
        signed=[]
        for u,w in zip(whole,whole[1:]):
            changes=[(role,site,bool(w[role] & (1<<site)))
                     for role,(x,y) in enumerate(zip(u,w))
                     for site in range(10) if bool(x&(1<<site))!=bool(y&(1<<site))]
            assert len(changes)==1,changes
            signed.append(list(changes[0]))
        assert signed==[[1,6,True],[1,8,True],[3,8,False],[3,6,False]]

        parents=original_control.rooted_parent(p.layout((((),()),(),((),(),()),())))
        assert parents[6]==parents[8]==5
        # Both leaves have EXACTLY the same root-to-leaf shape and role
        # incidence at the prestate; their names/order were supplied.
        assert all(bool(before[role]&(1<<6))==bool(before[role]&(1<<8))
                   for role in range(4))
        counts=[site_holder_counts(H,(6,8)) for H in whole]
        assert counts==[{6:1,8:1},{6:2,8:1},{6:2,8:2},
                        {6:2,8:1},{6:1,8:1}]

        cases=[]
        for a_weight in (Fraction(0),Fraction(1,4),Fraction(1,2),
                         Fraction(3,4),Fraction(1)):
            g={6:a_weight,8:1-a_weight}
            # P1 grade is extensive on SITES, independent of role supports.
            assert sum(g.values(),Fraction(0))==1
            pushed=original_control.push_grade(g,set(range(10))-{6,8},parents)
            assert pushed=={5:Fraction(1)}
            by_role=[local_role_amounts(frame,g) for frame in whole]
            role1=[r[1] for r in by_role]
            role3=[r[3] for r in by_role]
            gross=[sum(r,Fraction(0)) for r in by_role]
            # Independent second calculation uses site-first multiplicity.
            secondary=[sum((g[s]*num for s,num in holders.items()),Fraction(0))
                       for holders in counts]
            assert gross==secondary
            assert role1==[0,a_weight,1,1,1]
            assert role3==[1,1,1,a_weight,0]
            assert gross==[1,1+a_weight,2,1+a_weight,1]
            clone_frames=[19+i for i,mass in enumerate(gross) if mass>1]
            cases.append({
                "source_weight_site6":str(a_weight),
                "source_weight_site8":str(1-a_weight),
                "original_total":1,
                "coarse_P1_at_site5":1,
                "hypothetical_role1_mass":[tostring(x) for x in role1],
                "hypothetical_role3_mass":[tostring(x) for x in role3],
                "incidence_role_total_mass":[tostring(x) for x in gross],
                "site_holder_weighted_total":[tostring(x) for x in secondary],
                "frames_with_role_total_above_one":clone_frames,
                "stock_support_path_equal":True,
            })

        assert cases[0]["frames_with_role_total_above_one"]==[21,22]
        assert cases[-1]["frames_with_role_total_above_one"]==[20,21,22]
        assert all(case["incidence_role_total_mass"][2]=="2" for case in cases)
        return {
            "status":"PASS",
            "scope":"actual stock four support edits; P1 site-grade diagnostic only; not native grade transport",
            "original_source_blobs":original_control.BLOBS,
            "A_cut_frame":19,
            "cut_root_child":5,
            "live_source_pair":[6,8],
            "source_role":3,
            "destination_role":1,
            "actual_signed_clearance_edits":signed,
            "actual_frames":[list(x) for x in whole],
            "leaf_role_support_symmetry_at_input":True,
            "per_site_role_holder_counts":counts,
            "fractional_grade_cases":cases,
            "all_exact_grade_ratios_retract_to_same_parent_unit":True,
            "no_original_P1_site_contraction_during_clearance":True,
            "native_role_grade_operand_present":False,
            "intrinsic_nonneg_integral_swap_equivariant_singleton_section":False,
            "symmetric_real_split_exists_but_does_not_reconstruct_pure_origins":True,
            "original_q3_path_verifier_accepts":True,
        }
    finally:
        sys.path.pop(0)
        sys.path.pop(0)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
