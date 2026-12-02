"""Substitute one stale captured operand at an original cross-child read."""
import json
import sys
from collections import Counter
from functools import lru_cache
from slot import cases,chain,custody,physical,producer,run,verifier

def intervene(case,cross_index,side,stale):
    idx=-1
    saved=None
    fired=0
    def observe(f,event,arg):
        nonlocal idx,saved,fired
        if event!="call" or f.f_code.co_filename!=producer.__file__:
            return
        loc=f.f_locals
        if f.f_code.co_name=="cross":
            idx+=1
            if idx==cross_index:
                flat=loc["flat"]
                slot=loc["j" if side else "i"]
                frames=chain(f)
                j=next(k for k in frames[0].f_locals["P"] if physical(frames,k,0)[0]==stale)
                assert j!=flat[slot]
                saved=(f,flat,slot,flat[slot])
                flat[slot]=j
        elif saved and f.f_code.co_name=="replace" and f.f_back is saved[0]:
            _,flat,slot,prior=saved
            flat[slot]=prior
            saved=None
            fired+=1
    spec=case["spec"]
    prev=sys.getprofile()
    try:
        sys.setprofile(observe)
        try:
            path=producer.normalize(case["start"],verifier.SHAPES[spec["tree"]],spec["k"],spec["q"])
            error=None
        except producer.ConstructionFailure as exc:
            path=exc.path
            error=str(exc.original)
    finally:
        sys.setprofile(prev)
        if saved:
            _,flat,slot,prior=saved
            flat[slot]=prior
    assert fired==1
    return path,error

@lru_cache(100000)
def profile(tree,raw):
    try:
        return tuple(verifier.profile_check(tree,len(raw),list(raw)))
    except ValueError:
        return None

def admission(case,path):
    spec=case["spec"]
    tree=verifier.SHAPES[spec["tree"]]
    assert path[0]==case["start"]
    for i,raw in enumerate(path):
        p=profile(tree,tuple(raw))
        if p is None or sum(abs(a-b) for a,b in zip(p,spec["q"]))>1:
            return i
        if i and sum((a^b).bit_count() for a,b in zip(raw,path[i-1]))!=1:
            return i
    return None

def first_loss(e,E):
    x=e["src"]
    return [v for n,v in enumerate(reversed(e["used"])) if E[e["overlap"]+n][x]>>v&1]

def main():
    counts,outcomes=Counter(),Counter()
    examples={}
    focal=[]
    for n,case in enumerate(cases()):
        crosses=[]
        run(case,crosses)
        E=custody(case["path"])
        counts["crosses"]+=len(crosses)
        counts["cases"]+=1
        for cross in crosses:
            for side,read in enumerate(cross["reads"]):
                writer=read["writer"]
                if writer is None:
                    continue
                peer=cross["calls"][1-side]
                prev=writer["src"]
                assert writer["root"]!=peer["root"] and writer["dst"]==peer["dst"]
                counts["postwrite_peer_reads"]+=1
                peer_first=first_loss(peer,E)
                writer_first=first_loss(writer,E)
                counts["peer_calls_cutting_originals"]+=bool(peer_first)
                counts["peer_original_losses"]+=len(peer_first)
                counts["both_writer_and_peer_cut_originals"]+=bool(peer_first and writer_first)
                counts["zero_grade_writer_then_peer_original_loss"]+=bool(peer_first and not writer_first)
                path,error=intervene(case,cross["sequence"],side,prev)
                start=peer["start"]
                base=case["path"]
                assert path[:start+1]==base[:start+1]
                invalid=admission(case,path)
                if len(path)==start+1:
                    assert error
                    effect="no peer edit"
                else:
                    expected=base[start][:]
                    expected[prev]|=1<<peer["used"][0]
                    assert path[start+1]==expected and path[start+1]!=base[start+1]
                    effect="changed peer gain"
                if invalid is not None:
                    result="inadmissible path"
                elif error:
                    result="admitted prefix, failed call"
                elif path[-1]!=base[-1]:
                    result="admitted path, different endpoint"
                else:
                    result="verified original endpoint"
                if result=="verified original endpoint":
                    spec=case["spec"]
                    tree=verifier.SHAPES[spec["tree"]]
                    verifier.path_check(tree,spec["k"],spec["q"],path,case["start"],base[-1])
                    counts["verified_endpoint_with_factual_peer_original_loss"]+=bool(peer_first)
                tag=effect+" / "+result
                outcomes[tag]+=1
                first_step_ok=len(path)>start+1 and (invalid is None or invalid>start+1)
                counts["admitted_changed_peer_gain"]+=first_step_ok
                counts["admitted_changed_peer_gain_with_factual_original_loss"]+=bool(first_step_ok and peer_first)
                row=dict(case=n,cross=cross["sequence"],read_side=side,prior_writer=writer,read=read["role"],
                         stale=prev,peer=peer,peer_first_originals=peer_first,writer_first_originals=writer_first,
                         baseline_at_peer=base[start],alternative_first=path[start+1] if len(path)>start+1 else None,
                         factual_first=base[start+1],admission_first_failure=invalid,construction_failure=error,
                         result=tag,final_matches=path[-1]==base[-1],prefix_equal_through=start)
                examples.setdefault(tag,row)
                if first_step_ok and peer_first:
                    examples.setdefault("admitted first gain before factual original loss",row)
                if peer_first and writer_first:
                    examples.setdefault("both original losses",row)
                if peer_first and not writer_first:
                    examples.setdefault("zero-grade writer to peer original",row)
                if n==5894 and (read["site"]==8 or peer["root"]==8) and peer["parent"]==7:
                    focal.append(row)
    return dict(counts=counts,outcomes=outcomes,examples=examples,focal=focal)

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
