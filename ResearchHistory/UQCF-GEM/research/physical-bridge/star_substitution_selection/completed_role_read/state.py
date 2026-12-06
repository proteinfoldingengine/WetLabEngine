"""Predict a peer from the current holdings and typed original custody, without a preceding edit."""
import json
from collections import Counter
from custody import token_history
from route import edit,holdings,sites,topology
from slot import cases,custody,run,verifier

def main():
    counts=Counter()
    classes=Counter()
    examples={}
    for ident,case in enumerate(cases()):
        spec=case["spec"]
        tree=verifier.SHAPES[spec["tree"]]
        path=case["path"]
        E=custody(path)
        q=tuple(verifier.profile_check(tree,spec["k"],path[0]))
        ch,parents,ranks,width=topology(spec["tree"],q,spec["k"])
        changes=[edit(a,b) for a,b in zip(path,path[1:])]
        crosses=[]
        run(case,crosses)
        reference={(c["calls"][0]["end"],c["calls"][0]["parent"]):c["calls"][1] for c in crosses}
        hits=set()
        counts["stock_exchanges"]+=len(reference)
        for idx,raw in enumerate(path):
            counts["frames"]+=1
            qualified=0
            for p,r in ranks.items():
                children=ch[p]
                if len(children)!=r:
                    continue
                rows=[holdings(raw,v) for v in children]
                if any(len(s)!=width[v] for s,v in zip(rows,children)):
                    continue
                shared=[(children[i],children[j],a&b) for i,a in enumerate(rows) for j,b in enumerate(rows[:i]) if a&b]
                if len(shared)!=1 or len(shared[0][2])!=1:
                    continue
                u,v,roles=shared[0]
                b,=roles
                missing=holdings(raw,p)-set.union(set(),*rows)
                positive=[t for t in (u,v) if E[idx][b]>>t&1]
                native=(idx,p) in reference
                if native:
                    classes[f"absent roles {len(missing)}, positive children {len(positive)}"]+=1
                counts["compact_single_overlap_frames_times_parents"]+=1
                if len(missing)!=1:
                    continue
                counts["holdings_only_candidates"]+=1
                counts["holdings_only_at_actual_boundary"]+=native
                if len(positive)!=1:
                    continue
                a,=missing
                target,=positive
                source=v if target==u else u
                qualified+=1
                hits.add((idx,p))
                counts["static_candidates"]+=1
                counts["static_true_cross_boundaries"]+=native
                counts["other_child_has_zero_original_grade"]+=not bool(E[idx][b]>>source&1)
                support=[w for w in sites(ch,target) if raw[b]>>w&1]
                expected=[(a,w,True) for w in support]+[(b,w,False) for w in reversed(support)]
                observed=changes[idx:idx+len(expected)]
                counts["next_gain_matches"]+=bool(observed) and observed[0]==expected[0]
                counts["whole_edit_set_matches"]+=sorted(expected)==sorted(observed)
                counts["ordered_word_matches"]+=expected==observed
                counts["terminal_candidates"]+=not observed
                if not native or observed!=expected:
                    examples.setdefault("mismatch",dict(case=ident,frame=idx,parent=p,expected=expected,observed=observed))
                if "two_leaf_restorations" not in examples and not ch[target] and not ch[source]:
                    records=[]
                    for tip in (target,source):
                        gain=raw[:]
                        gain[a]|=1<<tip
                        loss=gain[:]
                        loss[b]&=~(1<<tip)
                        alt=path[:idx+1]+[gain,loss]
                        if verifier.profile_check(tree,spec["k"],loss)!=list(q):
                            break
                        peaks=verifier.path_check(tree,spec["k"],list(q),alt,case["start"],loss)
                        tok,owners=token_history(alt,parents,len(ch),{idx,idx+2})
                        moved=[t for t,s,e in zip(tok,owners[idx],owners[idx+2]) if s!=e]
                        records.append(dict(tip=tip,peaks=peaks,canonical=loss==path[-1],state=loss,moved=moved))
                    if len(records)==2:
                        examples["two_leaf_restorations"]=dict(case=ident,frame=idx,parent=p,table=raw,entry_ranks=q,
                            shared=b,missing=a,target=target,other=source,alternatives=records,
                            current_positive_token_supports=E[idx])
            counts["frames_with_competing_static_parents"]+=qualified>1
        counts["missed_native_boundaries"]+=len(set(reference)-hits)
    return dict(counts=counts,reference_classes=classes,examples=examples)

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
