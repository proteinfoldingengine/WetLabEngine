"""Compare the complete physical histories just before and just after a genuine source loss."""
import json
import sys
from collections import Counter,defaultdict

from census import bits,cell,certified,move,packed,prepared,producer,raw_table,verifier,word

def compare(source):
    entries=defaultdict(list)
    counts=Counter()
    kinds=Counter()
    ages=Counter()
    examples={}
    for ident,shape,q,path,failure in source:
        if failure is not None:
            continue
        n=len(verifier.topology(verifier.SHAPES[shape])[0])
        states=tuple(packed(raw,n) for raw in path)
        key=(shape,q,len(path[0]),n)
        entries[key,states[0]].append((ident,states))
    for (key,initial),runs in entries.items():
        shape,q,k,n=key
        children=verifier.topology(verifier.SHAPES[shape])[0]
        for bit in bits(initial):
            quiet=entries.get((key,initial^bit),())
            if not quiet:
                continue
            for ip,path in runs:
                f=next((i for i,x in enumerate(path) if not (x&bit)),None)
                for iq,control in quiet:
                    counts["one_cell_ordered_preparation_pairs"]+=1
                    if f is None:
                        continue
                    counts["factual_first_loss"]+=1
                    j=f-1
                    if len(control)<=j or path[f]!=control[j]:
                        continue
                    counts["same_table_at_first_loss_and_aligned_index"]+=1
                    if any((x&~bit)!=y for x,y in zip(path[:f],control[:f])):
                        continue
                    counts["matched_physical_prefix"]+=1
                    assert all(x&bit for x in path[:f]) and not any(x&bit for x in control[:f])
                    a,b=f,j
                    while a+1<len(path) and b+1<len(control) and path[a+1]==control[b+1]:
                        a+=1
                        b+=1
                    if a+1==len(path) and b+1==len(control):
                        counts["identical_entire_suffix"]+=1
                        continue
                    counts["different_suffix"]+=1
                    ages[a-f]+=1
                    p=move(path[a],path[a+1]) if a+1<len(path) else None
                    m=move(control[b],control[b+1]) if b+1<len(control) else None
                    assert path[a]==control[b] and p!=m
                    strict=all(not (x&bit) for x in control[j:b+1])
                    if strict:
                        counts["source_still_absent_through_divergence"]+=1
                    tags=["distinct_suffix"]
                    if p is not None and m is not None:
                        left,right=cell(p,n)[1],cell(m,n)[1]
                        if cell(bit,n)[1] not in (left,right):
                            tags.append("both_remote")
                            if left==right and not children[left]:
                                tags.append("same_remote_leaf")
                    else:
                        tags.append("end_versus_edit")
                    record=dict(tree=shape,rank=q,source=cell(bit,n),cases=[ip,iq],
                                initial_plus=raw_table(initial,n,k),initial_absent=raw_table(initial^bit,n,k),
                                first_loss_frame=f,matched_control_frame=j,lag=a-f,
                                common=raw_table(path[a],n,k),
                                next_edits=[word(e,n) if e else "END" for e in (p,m)],
                                strict_absence_to_decision=strict)
                    for tag in tags:
                        kinds[tag]+=1
                        if strict:
                            kinds["strict "+tag]+=1
                        score=(not strict,a+b,ip,iq)
                        if tag not in examples or score<examples[tag][0]:
                            examples[tag]=(score,record)
    return dict(counts=counts,delay_to_divergence=ages,divergences=kinds,
                witnesses={k:v[1] for k,v in examples.items()})

if __name__=="__main__":
    mode=sys.argv[2]
    assert mode in ("campaign","prepared")
    print(json.dumps(compare(certified() if mode=="campaign" else prepared()),
                     indent=2,sort_keys=True))
