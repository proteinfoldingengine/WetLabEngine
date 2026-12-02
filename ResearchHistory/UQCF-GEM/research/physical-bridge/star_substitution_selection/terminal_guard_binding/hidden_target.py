"""Test compressed target information at the unchanged guard worker's coexistence boundary."""
from collections import Counter, defaultdict
from itertools import permutations, combinations
import json
from join import TARGET, produce


def freeze(frame):
    return tuple(tuple(row) for row in frame)


def study():
    groups=defaultdict(list)
    counts=Counter()
    reference,_=produce(TARGET,2)
    joined=reference["path"][22]
    for target in sorted(set(permutations(tuple(row) for row in TARGET))):
        for shift in range(6):
            record,errors=produce(target,shift)
            if errors:continue
            g=record["facts"]["parent_record"]["facts"]
            assert not g["layers"] and record["path"]==g["preliminary_path"]
            if record["path"][-1]==joined:
                counts["runs_terminating_at_old_coarse_join"]+=1
            i=g["coexist_end"]
            bound=record["facts"]["parent_boundaries"][i]
            groups[(shift,tuple(map(freeze,record["nested_path"][:bound+1])))].append(
                (target,i,record["path"][i:],tuple(map(freeze,record["nested_path"][bound:]))))
    examples={}
    for (shift,history),runs in groups.items():
        counts["prefix_classes"]+=1
        if len(runs)>1:counts["multiple_target_classes"]+=1
        assert len(runs)==6 and len({x[0] for x in runs})==6
        guard={(i+shift)%6 for i in range(3)}
        assert len({tuple(target[i] for i in range(6) if i not in guard) for target,*_ in runs})==1
        assert len({tuple(sorted(target[i] for i in guard)) for target,*_ in runs})==1
        for ra,rb in combinations(runs,2):
            ta,ia,pa,fa=ra
            tb,ib,pb,fb=rb
            assert ia==ib and pa[0]==pb[0] and fa[0]==fb[0]
            if len(pa)==1 or len(pb)==1 or set(pa[0][5])!={2,4}:continue
            def lost(path):
                return any(4 in p[5] and 4 not in q[5] for p,q in zip(path,path[1:]))
            la,lb=lost(pa),lost(pb)
            if la==lb:continue
            if (4 in ta[5])==(4 in tb[5]):continue
            counts["continuing_pairs_opposite_4_fate_and_target"]+=1
            differing=[k for k in range(len(ta)) if ta[k]!=tb[k]]
            if len(differing)!=2:continue
            counts["such_pairs_with_target_transposition"]+=1
            overlap=0
            for a,b in zip(fa,fb):
                if a!=b:break
                overlap+=1
            if overlap==min(len(fa),len(fb)):continue
            def edit(before,after):
                v,=[v for v in range(len(before)) if before[v]!=after[v]]
                x,=set(before[v])^set(after[v])
                return [v,x,"+" if x in after[v] else "-"]
            key="two_continuations"
            if key not in examples:
                examples[key]=dict(shift=shift,targets=[ta,tb],transposed_slots=differing,
                    coexist_parent_step=ia,common_parent_rows=pa[0],common_focal_tips=fa[0][17:19],
                    coexist_primitive_edits=len(history)-1,
                    identical_primitive_prefix_edits=len(history)-1+overlap-1,
                    next_edits=[edit(fa[overlap-1],fa[overlap]),edit(fb[overlap-1],fb[overlap])],
                    loses_4_from_coexistence=[la,lb], remaining_parent_edges=[len(pa)-1,len(pb)-1])
    return dict(counts=counts,examples=examples)

if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
