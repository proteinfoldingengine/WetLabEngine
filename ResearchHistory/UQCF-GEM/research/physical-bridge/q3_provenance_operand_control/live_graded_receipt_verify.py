"""Original q3 receiver's *conditional* P1 compatible grade during live copy.

Only original v16.23 glue_many and v16.25 push_between are used.
The original q3 native worker NEVER reads these diagnostic grade values.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import hashlib
import json
import sys

import copy_grade_verify

# Import the already archived exact P1 reader, not a newly authored decoder.
ROOT=Path(__file__).resolve().parents[3]
SCIENCE=ROOT/"research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge"
sys.path.insert(0,str(SCIENCE))
from p1_joint_grade_reader_boundary import v23_grade_functions, load

DEMO=ROOT/"demos"
ENGINE23=DEMO/"v16.23-overlap-descent/engine.py"
ENGINE25=DEMO/"v16.25-pruning-refinement-closure/engine.py"
LOADER=ROOT/"research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/p1_joint_grade_reader_boundary.py"

BLOBS={
    "v16.23 grade engine":"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",
    "v16.25 P1 engine":"e9c576a2590c8e16812f1b3fa0436111e3648f1c",
    "original grade loader":"219b7731dcad82062d5366aceb70a99c7efca852",
}

RATIOS=(F(0),F(1,4),F(1,2),F(3,4),F(1))
U=tuple(range(10))


def gitblob(path):
    d=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\0"+d).hexdigest()


def holdings(frame):
    return tuple(tuple(i for i in U if m&(1<<i)) for m in frame)


def prepare():
    for path,key in ((ENGINE23,"v16.23 grade engine"),
                     (ENGINE25,"v16.25 P1 engine"),
                     (LOADER,"original grade loader")):
        assert gitblob(path)==BLOBS[key],(key,gitblob(path))
    base=copy_grade_verify.run()
    assert base["status"]=="PASS"
    frames=base["actual_frames"]
    assert frames[0]==[539,551,673,865]
    assert frames[-1]==[539,871,673,545]
    assert base["actual_signed_clearance_edits"]==[
       [1,6,True],[1,8,True],[3,8,False],[3,6,False]]
    parents=[-1,0,1,1,0,0,5,5,5,0]
    assert len(parents)==10
    # Exact original tree and prefixes, no inferred site ordering.
    assert holdings(frames[0])[1]==tuple(i for i in U if 551&(1<<i))
    gr=v23_grade_functions(ENGINE23)
    p1=load("q3_live_p1_original_engine",ENGINE25)
    return frames,tuple(parents),gr,p1


def coefficients(view,values):
    return {i:F(z) for i,z in zip(view,values) if z}


def source(a):
    return tuple(a if i==6 else (1-a) if i==8 else F(0) for i in U)


def projected(gr,p,frame,g):
    vs=holdings(frame)
    vals=tuple(gr["push"](p,U,v,g) for v in vs)
    return vs,vals


def read(gr,p,vs,values):
    try:
        ans=gr["glue_many"](p,vs,values,positive=True)
        return ans,None
    except ValueError as exc:
        assert str(exc)=="incompatible overlap sources",str(exc)
        return None,str(exc)


def replace_receiver(vals,new):
    x=list(vals)
    x[1]=new
    return tuple(x)


def main():
    frames,p,gr,p1=prepare()
    outcomes=[]
    for a in RATIOS:
        g=source(a)
        snapshots=[projected(gr,p,f,g) for f in frames]
        true_glue=[]
        for vs,vals in snapshots:
            joined,error=read(gr,p,vs,vals)
            assert error is None and joined==g
            for v,w in zip(vs,vals):
                assert gr["push"](p,U,v,g)==w
                assert p1.push_between(p,U,v,g)==w
            true_glue.append(joined)
        (old_v,old_w),(v20,w20),(v21,w21),(v22,w22),(v23,w23)=snapshots
        # Current receiver row holds only ancestor5 before first arrival.
        assert coefficients(old_v[1],old_w[1])=={5:F(1)}
        assert coefficients(v20[1],w20[1])==({5:1-a,6:a} if 0<a<1 else ({5:F(1)} if a==0 else {6:F(1)}))
        assert coefficients(v21[1],w21[1])==({6:a,8:1-a} if 0<a<1 else ({8:F(1)} if a==0 else {6:F(1)}))
        assert w21[1]==w22[1]==w23[1]
        assert p1.push_between(p,v20[1],old_v[1],w20[1])==old_w[1]
        assert p1.push_between(p,v21[1],old_v[1],w21[1])==old_w[1]

        accepted20=[]
        for b in RATIOS:
            cand=tuple(b if site==6 else (1-b) if site==5 else F(0) for site in v20[1])
            assert p1.push_between(p,v20[1],old_v[1],cand)==old_w[1]
            ans,err=read(gr,p,v20,replace_receiver(w20,cand))
            assert (ans is not None)==(a==b),(a,b,err)
            if ans is not None:
                assert ans==g
                accepted20.append(str(b))
        assert accepted20==[str(a)]

        accepted21=[]
        grid21=[]
        for b,c in product(RATIOS,RATIOS):
            if b+c>1:continue
            grid21.append((b,c))
            cand=tuple(b if site==6 else c if site==8 else (1-b-c) if site==5 else F(0) for site in v21[1])
            assert p1.push_between(p,v21[1],old_v[1],cand)==old_w[1]
            ans,err=read(gr,p,v21,replace_receiver(w21,cand))
            assert (ans is not None)==(b==a and c==1-a),(a,b,c,err)
            if ans is not None:
                assert ans==g
                accepted21.append([str(b),str(c)])
        assert len(grid21)==15
        assert accepted21==[[str(a),str(1-a)]]

        # P1 loss push and original zero-insertion gain: no grade read.
        vs_prev,values_prev=snapshots[0]
        blind_read=[]
        blind_receiver=[]
        for i,(vs_now,truth_now) in enumerate(snapshots):
            if i:
                changed,=[j for j in range(len(vs_now)) if vs_now[j]!=vs_prev[j]]
                v_old,v_new=vs_prev[changed],vs_now[changed]
                values=list(values_prev)
                if len(v_new)<len(v_old):
                    values[changed]=p1.push_between(p,v_old,v_new,values[changed])
                else:
                    before=dict(zip(v_old,values[changed]))
                    values[changed]=tuple(before.get(site,F(0)) for site in v_new)
                    assert p1.push_between(p,v_new,v_old,values[changed])==values_prev[changed]
                values_prev=tuple(values)
                vs_prev=vs_now
            ans,error=read(gr,p,vs_now,values_prev)
            blind_read.append({"frame":19+i,"accepted":ans is not None,
                               "reconstructed":coefficients(U,ans) if ans is not None else None,
                               "refusal":error})
            blind_receiver.append(coefficients(vs_now[1],values_prev[1]))
            expected=(True,a==0,False,a==0,True)[i]
            assert (ans is not None)==expected,(a,i,blind_read[-1])
            if i==4:
                assert coefficients(U,ans)=={5:F(1)}
            if i>=1:
                assert blind_receiver[-1]=={5:F(1)}
        assert blind_receiver[0]=={5:F(1)}

        outcomes.append({
          "source_fraction_at_site6":str(a),
          "source_fraction_at_site8":str(1-a),
          "true_receiver_grade_frame19":{str(k):str(v) for k,v in coefficients(old_v[1],old_w[1]).items()},
          "true_receiver_grade_frame20":{str(k):str(v) for k,v in coefficients(v20[1],w20[1]).items()},
          "true_receiver_grade_frame21":{str(k):str(v) for k,v in coefficients(v21[1],w21[1]).items()},
          "accepted_receiver_candidates_at20":accepted20,
          "accepted_receiver_candidates_at21":accepted21,
          "tested_receiver_candidates_frame20":len(RATIOS),
          "tested_receiver_candidates_frame21":len(grid21),
          "original_glue_common_source_every_stock_frame":True,
          "zero_gain_blind_sequence":[{"frame":z["frame"],"accepted":z["accepted"],
                                       "reconstructed":({str(k):str(v) for k,v in z["reconstructed"].items()} if z["reconstructed"] is not None else None),
                                       "refusal":z["refusal"]} for z in blind_read],
          "zero_gain_receiver_grade_constant":True,
          "one_stock_path_independent_of_source_fraction":True
        })
    return {
      "status":"PASS",
      "scope":"original stock membership frames; archived P1 grade reader externally invoked, not native q3 operand",
      "source_blobs":BLOBS,
      "actual_stock_signed_edits":[[1,6,True],[1,8,True],[3,8,False],[3,6,False]],
      "tested_source_fractions":[str(a) for a in RATIOS],
      "same_q3_original_masks_and_native_clearance_for_all_sources":True,
      "joint_reader_positive_common_source_reconstruction":True,
      "candidate_lift_unique_given_donor_grade_and_old_receiver_marginal":True,
      "p1_zero_extension_fails_then_erases_source_identity":True,
      "no_original_q3_grade_read_or_transfer_is_derived":True,
      "cases":outcomes
    }


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
