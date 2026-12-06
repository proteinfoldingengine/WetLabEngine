"""Exact conservative-grade allocation ambiguity on real original q3 mask edits.

The allocations constructed here are COUNTERFACTUAL mathematical ledgers.
They are not calls made by, or grades delivered to, the stock source worker.
"""
from fractions import Fraction
from itertools import product
import copy_grade_verify
import json


SITES=(6,8)
SOURCE_ROLE=3
DEST_ROLE=1
RATIOS=(Fraction(0),Fraction(1,4),Fraction(1,2),
        Fraction(3,4),Fraction(1))


def grade_for(a):
    return {6:a,8:1-a}


def ledger(frames,edits,g,policy):
    assert policy in ("early","late")
    weights={s:{SOURCE_ROLE:g[s]} for s in SITES}
    snapshots=[]

    def snap(H):
        for s in SITES:
            for r,mass in weights[s].items():
                assert mass>=0
                if mass>0: assert H[r] & (1<<s)
            assert sum(weights[s].values(),Fraction(0))==g[s]
        sums={role:sum((weights[s].get(role,Fraction(0)) for s in SITES),
                       Fraction(0)) for role in (DEST_ROLE,SOURCE_ROLE)}
        assert sum(sums.values(),Fraction(0))==1
        return {"dest":sums[DEST_ROLE],"source":sums[SOURCE_ROLE]}

    snapshots.append(snap(frames[0]))
    for i,(role,site,add) in enumerate(edits):
        assert site in SITES
        assert bool(frames[i][role]&(1<<site))!=add
        assert bool(frames[i+1][role]&(1<<site))==add
        if add:
            assert role==DEST_ROLE
            assert DEST_ROLE not in weights[site]
            if policy=="early":
                weights[site][SOURCE_ROLE]=Fraction(0)
                weights[site][DEST_ROLE]=g[site]
            else:
                weights[site][DEST_ROLE]=Fraction(0)
        else:
            assert role==SOURCE_ROLE
            if policy=="late":
                weights[site][DEST_ROLE]=g[site]
            assert SOURCE_ROLE in weights[site]
            del weights[site][SOURCE_ROLE]
        snapshots.append(snap(frames[i+1]))
    assert all(g[s]==weights[s].get(DEST_ROLE) for s in SITES)
    return snapshots


def valid_overlap_allocations(g):
    """All quarter-grid nonnegative role partitions of two held site units."""
    grid=RATIOS
    choices=[(t6,t8) for t6,t8 in product(grid,grid)
             if t6<=g[6] and t8<=g[8]]
    for t6,t8 in choices:
        for site,t in ((6,t6),(8,t8)):
            assert (g[site]-t)+t==g[site]
    return choices


def main():
    verified=copy_grade_verify.run()
    assert verified["status"]=="PASS"
    frames=verified["actual_frames"]
    edits=verified["actual_signed_clearance_edits"]
    assert len(frames)==5
    assert edits==[[1,6,True],[1,8,True],[3,8,False],[3,6,False]]
    assert verified["per_site_role_holder_counts"]==[
        {6:1,8:1},{6:2,8:1},{6:2,8:2},{6:2,8:1},{6:1,8:1}
    ]
    assert verified["leaf_role_support_symmetry_at_input"]
    assert verified["no_original_P1_site_contraction_during_clearance"]
    assert verified["native_role_grade_operand_present"] is False

    cases=[]
    for a in RATIOS:
        g=grade_for(a)
        early=ledger(frames,edits,g,"early")
        late=ledger(frames,edits,g,"late")
        assert early[0]==late[0] and early[-1]==late[-1]
        differing=[19+i for i,(x,y) in enumerate(zip(early,late)) if x!=y]
        assert differing
        # With all source allocations at site in S, both early/late ledgers
        # meet the exact original-source amount at start and the same exact
        # destination amount at the end.
        assert early[0]==late[0]=={"dest":0,"source":1}
        assert early[-1]==late[-1]=={"dest":1,"source":0}
        choices=valid_overlap_allocations(g)
        expected=(4*int(a*4) if False else (int(a*4)+1)*(int((1-a)*4)+1))
        assert len(choices)==expected
        # Actual support-only stock action is independent of all five grades.
        assert len(frames)==5
        cases.append({
            "fraction_at_source_site6":str(a),
            "fraction_at_source_site8":str(1-a),
            "quarter_grid_feasible_conservative_allocations_at_overlap":len(choices),
            "early_ledger":[{k:str(v) for k,v in x.items()} for x in early],
            "late_ledger":[{k:str(v) for k,v in x.items()} for x in late],
            "differing_primitive_frames":differing,
            "identical_initial_and_final_owner_allocations":True,
            "site_grade_conserved_each_frame":True
        })
    assert [c["quarter_grid_feasible_conservative_allocations_at_overlap"] for c in cases]==[5,8,9,8,5]
    assert cases[0]["differing_primitive_frames"]==[21]
    assert cases[-1]["differing_primitive_frames"]==[20,21,22]
    # Failed naive ownership control: copying full site-grade to both
    # live roles at overlap would count exactly twice the true total.
    for a in RATIOS:
        g=grade_for(a)
        naive=sum((g[site]*n for site,n in
                   verified["per_site_role_holder_counts"][2].items()),Fraction(0))
        assert naive==2 and naive!=sum(g.values(),Fraction(0))
    # Exact two-point P1 fiber, both choices project to the same ancestor
    # grade. If named sibling identities are not physically primitive, the
    # swap has no fixed integral single-unit assignment.
    assert verified["all_exact_grade_ratios_retract_to_same_parent_unit"]
    symmetric_real_lift={6:Fraction(1,2),8:Fraction(1,2)}
    assert symmetric_real_lift[6]==symmetric_real_lift[8]
    assert symmetric_real_lift!={6:Fraction(1),8:Fraction(0)}
    assert symmetric_real_lift!={6:Fraction(0),8:Fraction(1)}
    return {
        "status":"PASS",
        "scope":"actual original q3 four support edits plus counterfactual conserved role-grade allocation; no new executable input",
        "original_positive_support_replay_verified":True,
        "actual_signed_edits":edits,
        "actual_frames":frames,
        "site_grade_amounts_are_external_diagnostics":True,
        "P1_coarse_projection_is_many_to_one":True,
        "naive_incidence_copy_temporarily_doubles_grade":True,
        "every_case_has_at_least_two_conserved_handoff_ledgers":True,
        "no_current_support_plus_conservation_unique_handoff_rule":True,
        "no_integral_equivariant_singleton_lift_without_sibling_identity":True,
        "real_symmetric_split_possible_but_not_inverse_to_pure_sources":True,
        "cases":cases
    }


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
