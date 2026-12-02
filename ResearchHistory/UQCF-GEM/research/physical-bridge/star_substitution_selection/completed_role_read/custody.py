"""Replay every original token for the matched opposite-route visits."""
import json
from collections import Counter,defaultdict
from route import detect,edit,topology
from slot import cases,custody,verifier

def token_history(path,parents,n,frames):
    tokens=[(label,v) for label,col in enumerate(path[0]) for v in range(n) if col>>v&1]
    owners=[v for _,v in tokens]
    history={}
    for i,state in enumerate(path):
        if i:
            j,v,add=edit(path[i-1],state)
            if not add:
                for t,(label,_) in enumerate(tokens):
                    if label==j and owners[t]==v:
                        owners[t]=parents[v]
        if i in frames:
            assert all(state[label]>>owners[t]&1 for t,(label,_) in enumerate(tokens))
            history[i]=tuple(owners)
    return tokens,history

def main():
    counts=Counter()
    examples={}
    for ident,case in enumerate(cases()):
        spec=case["spec"]
        paths=case["path"]
        st=topology(spec["tree"],tuple(spec["q"]),spec["k"])
        groups=defaultdict(list)
        opposite=[]
        for i in range(1,len(paths)):
            last=edit(paths[i-1],paths[i])
            r=detect(paths[i],last,st)
            if r is None:
                continue
            p,other,b=r
            a,source,_=last
            pair=tuple(sorted((source,other)))
            key=(tuple(paths[i]),p,pair,a,b)
            for idx,receiver in groups[key]:
                if receiver!=other:
                    opposite.append((idx,i,pair,receiver,other,a,b))
            groups[key].append((i,other))
        if not opposite:
            continue
        E=custody(paths)
        frames={t for row in opposite for t in row[:2]}
        tokens,hist=token_history(paths,st[1],len(st[0]),frames)
        for h,i,pair,u,v,a,b in opposite:
            same=hist[h]==hist[i]
            assert same==(E[h]==E[i])
            local=lambda owners:tuple((x,o) for x,o in zip(tokens,owners) if o in pair)
            local_same=local(hist[h])==local(hist[i])
            counts["matched_pairs"]+=1
            counts["same_entire_original_custody"]+=same
            counts["same_original_tokens_and_owners_on_paired_roots"]+=local_same
            nmut=sum(l!=r for l,r in zip(hist[h],hist[i]))
            key=f"entire={same}, root_pair={local_same}"
            examples.setdefault(key,dict(case=ident,indices=[h,i],receivers=[u,v],incoming_loss_label=a,
                common_role=b,table=paths[i],changed_original_tokens=nmut,
                actual_previous_edits=[edit(paths[h-1],paths[h]),edit(paths[i-1],paths[i])],
                actual_next_edits=[edit(paths[h],paths[h+1]),edit(paths[i],paths[i+1])]))
    c=cases()[86]
    path=c["path"]
    parents=verifier.topology(verifier.SHAPES["A"])[1]
    choice={}
    for v in (5,6):
        gain=path[22][:]
        gain[3]|=1<<v
        lost=gain[:]
        lost[2]&=~(1<<v)
        tokens,h=token_history(path[:23]+[gain,lost],parents,7,{22,23,24})
        choice[v]=dict(all_at_outer_root=all(i==0 for i in h[22]),
                       token_count=len(tokens),custody_unchanged=h[22]==h[23]==h[24])
    return dict(counts=counts,examples=examples,case86=choice)

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
