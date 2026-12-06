"""Exact compatibility-fiber census as source role3 gives up sites8 then6.

Uses original archived v16.23 overlap grade reader, original v16.25 P1
push and the pinned real q3 primitive membership frame sequence.
No P1 grade input to the original membership normalizer is added.
"""
from fractions import Fraction as F
from itertools import product
import json
import live_graded_receipt_verify as live

RATIOS=live.RATIOS
U=live.U


def decode(view,x):
    return {str(k):str(v) for k,v in live.coefficients(view,x).items()}


def main():
    frames,p,grade,p1=live.prepare()
    assert len(frames)==5
    out=[]
    all_options=[(b,c) for b,c in product(RATIOS,RATIOS) if b+c<=1]
    assert len(all_options)==15
    total_calls=0
    for a in RATIOS:
        original=live.source(a)
        views0,truth0=live.projected(grade,p,frames[0],original)
        assert live.coefficients(views0[1],truth0[1])=={5:F(1)}
        cases=[]
        for offset,frame in ((2,frames[2]),(3,frames[3]),(4,frames[4])):
            views,truth=live.projected(grade,p,frame,original)
            assert set((5,6,8))<=set(views[1])
            accepted=[]
            reconstructs=[]
            for b,c in all_options:
                candidate=tuple(
                    b if site==6 else c if site==8 else (1-b-c) if site==5 else F(0)
                    for site in views[1]
                )
                assert all(k>=0 for k in candidate)
                assert p1.push_between(p,views[1],views0[1],candidate)==truth0[1]
                answer,error=live.read(grade,p,views,live.replace_receiver(truth,candidate))
                total_calls+=1
                if offset==2:
                    should_accept=(b==a and c==1-a)
                elif offset==3:
                    should_accept=(b==a and c<=1-a)
                else:
                    should_accept=True
                assert (answer is not None)==should_accept, (a,offset,b,c,error)
                if answer is not None:
                    expected=tuple(
                       b if site==6 else c if site==8 else (1-b-c) if site==5 else F(0)
                       for site in U
                    )
                    assert answer==expected,(a,offset,b,c,answer,expected)
                    accepted.append([str(b),str(c)])
                    reconstructs.append(decode(U,answer))
            want=1 if offset==2 else (int((1-a)*4)+1 if offset==3 else 15)
            assert len(accepted)==want,(a,offset,accepted)
            assert ([str(F(0)),str(F(0))] in accepted)==(
                False if offset==2 else a==0 if offset==3 else True)
            cases.append({"frame":19+offset,
                         "tested_candidate_receiver_grades":len(all_options),
                         "compatible_receiver_grade_count":len(accepted),
                         "compatible_receiver_grade_pairs_b6_c8":accepted,
                         "joint_reconstructions":reconstructs,
                         "donor_original_grade_at_frame":decode(views[3],truth[3])})
        out.append({"source_fraction_at_site6":str(a),
                    "source_fraction_at_site8":str(1-a),
                    "frame_compatible_fibers":cases})
    assert total_calls==225
    assert [[c["compatible_receiver_grade_count"] for c in line["frame_compatible_fibers"]]
            for line in out]==[[1,5,15],[1,4,15],[1,3,15],[1,2,15],[1,1,15]]
    return {
      "status":"PASS",
      "original_grades_are_external_diagnostics":True,
      "archived_joint_reader_is_only_invoked_in_test":True,
      "same_real_q3_four_edit_support_trace_for_all_origins":True,
      "exact_archived_grade_glue_calls":total_calls,
      "stage_21_unique_current_compatible_source_grade":True,
      "stage_22_receiver_grade_fiber_exposes_lost_site8_amount":True,
      "stage_23_every_candidate_compatible_but_not_originally_determined":True,
      "P1_grade_bearing_native_receipt_derived":False,
      "cases":out
    }


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
