"""Run the unchanged normalizer in presentations with identical physical endpoints."""
from collections import Counter, defaultdict
from itertools import permutations
import json
from pathlib import Path
import sys
from test import edited_site, TREE, Q, NODES, stock, columns, table, constellation, check_path, verify_nested
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"clearance_order_and_custody"))
from grade import ledger


def custody(frames,nodes):
    parent={t:p for p,ts in enumerate(nodes) for t in ts}
    owner={(v,z):v for v,row in enumerate(frames[0]) for z in row}
    for v,z,sign,orig in ledger(frames,nodes):
        if sign=="-":
            for unit in orig:
                assert owner[unit,z]==v
                owner[unit,z]=parent[v]
    return tuple(sorted(owner.items()))


def shortest(prefix, end, nodes, focal, tips, c, targets, k):
    before=prefix[-1]
    start_roles={v:before[v][0] for v in tips}
    edits=[(t,z,z in end[t]) for t in tips for z in sorted(set(before[t])^set(end[t]))]
    assert len(edits)==4
    counts=Counter()
    owners=set()
    accepted=0
    for order in permutations(edits):
        walk=[before]
        for t,z,add in order:
            f=walk[-1][:]
            f[t]=sorted(set(f[t])|{z} if add else set(f[t])-{z})
            walk.append(f)
        if verify_nested(walk,nodes,targets,k):
            continue
        assert walk[-1]==end
        accepted+=1
        retained=tuple(z for z in sorted(start_roles.values()) if all(any(z in f[t] for t in tips) for f in walk))
        counts[retained]+=1
        owners.add(custody(prefix+walk[1:],nodes))
    assert accepted==6 and sorted(counts.values())==[1,1,4] and len(owners)==1
    return dict(verified_shortest=accepted,retained_roles={str(key):n for key,n in counts.items()},
                distinct_final_owner_maps=len(owners))


def run_panel():
    full,old,focal,_,c,k=constellation()
    nodes=full["nodes"]
    base=full["nested_path"][0]
    groups=defaultdict(dict)
    local_groups=defaultdict(dict)
    grade_groups=defaultdict(dict)
    history_groups=defaultdict(dict)
    best=None
    all_traces=defaultdict(list)
    counts=Counter()
    examples={}
    for po in permutations(old):
        for palette in permutations(range(k)):
            # Align physical terminal tips across presentations with the same parent target.
            nominal=table(stock.canonical(TREE,k,Q,palette),len(NODES))
            mapped=[0]
            for v,p in zip(NODES[0],po):
                tips=NODES[v]
                physical=nodes[p][:]
                if nominal[tips[0]]>nominal[tips[1]]:
                    physical.reverse()
                mapped.extend([p]+physical)
            src=columns([base[t] for t in mapped],k)
            path=stock.normalize(src,TREE,k,Q,palette)
            check_path(path,columns(nominal,k))
            v=mapped.index(focal)
            t,u=NODES[v]
            changes=[edited_site(a,b) for a,b in zip(path,path[1:])]
            last=max((i for i,t0 in enumerate(changes,1) if t0 in NODES[0]),default=0)
            local=[i for i in range(last+1,len(path)) if changes[i-1] in (t,u)]
            if len(local)!=4 or not path[-1][c] & (1<<v):
                continue
            i=local[0]-1
            assert local==list(range(i+1,i+5))
            def physical(state):
                f=[r[:] for r in base]
                for s,row in zip(mapped,table(state,len(mapped))):
                    f[s]=row
                return f
            def freeze(f):
                return tuple(tuple(s) for s in f)
            before=physical(path[i])
            end=physical(path[-1])
            e=physical(path[i+4])
            seq=[sum(bool(s[c] & (1<<tip)) for tip in (t,u)) for s in path[i:i+5]]
            mode="overlap" if 2 in seq else "gap"
            assert seq==([1,2,2,2,1] if mode=="overlap" else [1,1,0,1,1])
            counts[mode]+=1
            descriptor=dict(parent_order=po,palette=palette,physical_sites=mapped,frame=i,
                  local_before=[before[j] for j in [focal]+nodes[focal]],
                  local_after=[e[j] for j in [focal]+nodes[focal]],occupancy=seq)
            # Same complete physical end and state at the beginning of the four edits.
            key=(freeze(end),freeze(before))
            groups[key].setdefault(mode,descriptor)
            prefix=[physical(s) for s in path[:i+1]]
            history=tuple(map(freeze,prefix))
            history_groups[(key,history)].setdefault(mode,descriptor)
            ownership=custody(prefix,nodes)
            grade_groups[(key,ownership)].setdefault(mode,descriptor)
            for other_mode,other_desc,other_history,other_owner in all_traces[key]:
                if other_mode==mode or other_owner!=ownership:
                    continue
                common=0
                for a,b in zip(reversed(history),reversed(other_history)):
                    if a!=b:
                        break
                    common+=1
                if best is None or common>best["identical_suffix_frames"]:
                    best=dict(identical_suffix_frames=common,identical_full_prefix=other_history==history,
                              same_all_original_owners=True,paths=[other_desc,descriptor],
                              same_fine_start=key[1],same_fine_end=key[0])
            all_traces[key].append((mode,descriptor,history,ownership))
            localk=(freeze(end),tuple(tuple(before[j]) for j in [focal]+nodes[focal]))
            local_groups[localk].setdefault(mode,descriptor)
            if mode=="overlap" and not examples:
                examples["shortest"]=shortest(prefix,e,nodes,focal,nodes[focal],c,full["targets"],k)
    def doubles(buckets):
        matched=[(k,d) for k,d in buckets.items() if len(d)==2]
        if not matched:
            return dict(groups=0)
        k,pair=matched[0]
        return dict(groups=len(matched),example=pair,common_end=k[0],common_before=k[1])
    assert {key for key,d in groups.items() if len(d)==2}=={key for (key,_),d in grade_groups.items() if len(d)==2}
    return dict(c=c,classified=dict(counts),whole_state_matches=doubles(groups),
                focal_state_matches=doubles(local_groups),
                original_owner_matched_groups=sum(len(d)==2 for d in grade_groups.values()),
                complete_history_matched_groups=sum(len(d)==2 for d in history_groups.values()),
                longest_custody_matched_suffix=best,**examples)


if __name__=="__main__":
    print(json.dumps(run_panel(),indent=2,sort_keys=True))
