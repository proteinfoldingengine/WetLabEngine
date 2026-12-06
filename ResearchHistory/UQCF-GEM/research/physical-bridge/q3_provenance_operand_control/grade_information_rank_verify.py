"""P1 original-amount equality oracle, m-leaf exact compatibility rank.

Read-only tests. Uses the pinned archived v16.23 gluer on original
q3 actual first receipt and on separate ANALYTICAL star controls.
No source-grade input or new operation installed in stock q3.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import json
import live_graded_receipt_verify as live

Q = 4
QUARTERS = tuple(F(i,Q) for i in range(Q+1))


def compositions(n,parts):
    if parts==1:
        yield (n,)
        return
    for x in range(n+1):
        for rest in compositions(n-x,parts-1):
            yield (x,)+rest


def source_oracle():
    frames,p,grade,p1=live.prepare()
    f20=frames[1]
    assert f20==[539,615,673,865],f20
    matrix=[]
    for a in QUARTERS:
        global_source=live.source(a)
        views,true=live.projected(grade,p,f20,global_source)
        row=[]
        for b in QUARTERS:
            receiver=tuple(
                b if site==6 else (1-b) if site==5 else F(0)
                for site in views[1]
            )
            assert p1.push_between(p,views[1],
                live.holdings(frames[0])[1],receiver)==(
                    live.projected(grade,p,frames[0],global_source)[1][1]
                )
            out,error=live.read(grade,p,views,live.replace_receiver(true,receiver))
            assert (out is not None)==(a==b),(a,b,error)
            assert error is None if a==b else error=="incompatible overlap sources"
            if out is not None:
                assert out==global_source
            row.append(out is not None)
        matrix.append(row)
    assert len(matrix)==5 and all(sum(row)==1 for row in matrix)
    assert all(matrix[i][j]==(i==j) for i in range(5) for j in range(5))
    # Each equality query eliminates only one distinct value when it says NO.
    # All 5! query orders have a last candidate that can be inferred after
    # four refusals; none finishes with 3 in the worst case.
    worsts=[]
    for order in permutations(range(5)):
        costs=[]
        for secret in range(5):
            # Do not query the last candidate after all earlier are refused.
            answered=False
            for k,guess in enumerate(order[:-1],1):
                if matrix[secret][guess]:
                    costs.append(k)
                    answered=True
                    break
            if not answered:
                assert secret==order[-1]
                costs.append(4)
        worsts.append(max(costs))
    assert len(worsts)==120 and set(worsts)=={4}
    return {
      "first_stock_q3_receipt_frame":20,
      "candidate_grid":[str(x) for x in QUARTERS],
      "original_v16_23_grade_reader_matrix":matrix,
      "accepted":5,
      "refused":20,
      "all_refusal_messages_identical":True,
      "maximum_queries_over_all_120_equality_candidate_orders":4,
      "minimum_worst_case_candidate_queries":min(worsts),
      "ordinary_binary_partition_information_bound_5_values":3,
      "real_continuum_not_exactly_identifiable_by_finitely_many_equality_guesses":True,
      "native_q3_grade_oracle_is_externally_invoked":True
    }


def joint_or_refuse(grade,p,donor_view,donor_grade,receiver_view,receiver_grade):
    try:
        return grade["glue_many"](p,(donor_view,receiver_view),
                                  (donor_grade,receiver_grade),positive=True),None
    except ValueError as exc:
        assert str(exc)=="incompatible overlap sources",str(exc)
        return None,str(exc)


def star_controls(grade):
    outcome=[]
    total_calls=0
    negative_cases=0
    for m in (2,3,4):
        parents=(-1,)+(0,)*m
        U=tuple(range(m+1))
        sources=list(compositions(Q,m))
        candidate_counts=list(compositions(Q,m+1))  # root and all children
        assert len(sources)==comb(Q+m-1,m-1)
        assert len(candidate_counts)==comb(Q+m,m)
        histogram=[]
        positive_cases=0
        per_source=[]
        for source in sources:
            g=(F(0),)+tuple(F(x,Q) for x in source)
            assert sum(g)==1
            by_stage=[]
            for j in range(m+1):
                held=tuple(range(m-j+1))
                donor=grade["push"](parents,U,held,g)
                count=0
                for cand in candidate_counts:
                    candidate=tuple(F(x,Q) for x in cand)
                    out,error=joint_or_refuse(grade,parents,held,donor,U,candidate)
                    total_calls+=1
                    should=all(cand[i]==source[i-1] for i in range(1,m-j+1))
                    assert (out is not None)==should,(m,j,source,cand,error)
                    if out is not None:
                        assert out==candidate
                        assert grade["push"](parents,U,held,out)==donor
                        count+=1
                        positive_cases+=1
                    else:
                        negative_cases+=1
                lost=sum(source[m-j:]) if j else 0
                predicted=comb(lost+j,j)
                assert count==predicted,(m,j,source,count,predicted)
                by_stage.append(count)
            assert by_stage[0]==1
            assert by_stage[-1]==len(candidate_counts)
            per_source.append({"source_quarter_counts":list(source),
                               "accepted_counts_by_deleted_leaves_j":by_stage})
        # Covariance under exchanging a kept and removed sibling site,
        # requiring the donor view to follow the same permutation.
        if m>=2:
            sample=per_source[len(per_source)//2]
            original=(F(0),)+tuple(F(k,Q) for k in sample["source_quarter_counts"])
            swap={i:i for i in U}
            swap[1],swap[m]=m,1
            src_new=tuple(original[swap[i]] for i in U)  # swap involution
            held=tuple(range(m))
            held_new=tuple(swap[i] for i in held)
            for trial in ((F(0),)+tuple(F(k,Q) for k in sample["source_quarter_counts"]),):
                ds=grade["push"](parents,U,held,original)
                d2=grade["push"](parents,U,held_new,src_new)
                r1,_=joint_or_refuse(grade,parents,held,ds,U,trial)
                r2,_=joint_or_refuse(grade,parents,held_new,d2,U,
                                     tuple(trial[swap[i]] for i in U))
                assert (r1 is not None)==(r2 is not None)
                if r1 is not None:
                    assert r2==tuple(r1[swap[i]] for i in U)
        outcome.append({"leaf_count":m,
                        "quarter_grid_initial_sources":len(sources),
                        "quarter_grid_receiver_candidate_grades":len(candidate_counts),
                        "donor_release_stages":m+1,
                        "grade_gluer_calls":len(sources)*len(candidate_counts)*(m+1),
                        "accepted_calls":positive_cases,
                        "rejecting_calls":negative_cases,
                        "every_source":per_source})
    assert total_calls==225+2100+12250
    return {"status":"PASS","quarter_denominator":Q,
            "source_family":"one shared nonnegative extensive site unit, no root source initially",
            "original_v16_23_grade_reader_called_from_external_math_test":True,
            "total_archived_original_grade_reader_calls":total_calls,
            "result_by_leaf_count":outcome}


def negative_signed_control(grade):
    p=(-1,0,0)
    U=(0,1,2)
    dipole=(0,1,-1)
    try:
        grade["glue_many"](p,(U,U),(dipole,dipole),positive=True)
    except ValueError as exc:
        assert "nonnegative" in str(exc)
    else:raise AssertionError("nonnegative grade reader accepted signed negative local")
    assert grade["glue_many"](p,(U,U),(dipole,dipole),positive=False)==dipole
    return True


def main():
    frames,p,gr,p1=live.prepare()
    # Pinned original sources and approved A/B q3 independent verifier
    # are rerun inside live.prepare, and at the actual first receipt below.
    q3=source_oracle()
    family=star_controls(gr)
    assert negative_signed_control(gr)
    return {
      "status":"PASS",
      "scope":"q3 real first grade-read CONTROL plus prepared m-leaf analytic P1 graded covers; neither is native provenance channel",
      "source_blobs":live.BLOBS,
      "original_q3_full_path_and_verifier_rerun":True,
      "original_q3_graded_first_receipt_equality_oracle":q3,
      "analytic_m_leaf_compatibility_fiber_rank":family,
      "original_P1_nonnegative_signed_control_refused":True,
      "no_original_q3_receiver_grade_input_or_operation_derived":True,
      "native_bridge":"NOT_DERIVED",
    }


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
