"""Erase only the distinguished cell from the physical edit word and compare both histories."""
import json
import sys
from collections import Counter,defaultdict
from census import bits,cell,certified,move,packed,prepared,raw_table,verifier,word

def retained(moves,source):
    return [(i,e) for i,e in enumerate(moves) if abs(e)!=source]

def study(source):
    runs=defaultdict(list)
    counts=Counter()
    records={}
    for ident,shape,q,path,fail in source:
        if fail:
            continue
        n=len(verifier.topology(verifier.SHAPES[shape])[0])
        states=tuple(packed(s,n) for s in path)
        moves=tuple(move(a,b) for a,b in zip(states,states[1:]))
        runs[(shape,q,len(path[0]),n),states[0]].append((ident,states,moves))
    for (key,initial),visits in runs.items():
        shape,q,k,n=key
        for bit in bits(initial):
            others=runs.get((key,initial^bit),())
            if not others:
                continue
            for ix,s,x in visits:
                f=next((i for i,z in enumerate(s) if not z&bit),None)
                xx=retained(x,bit)
                for iy,t,y in others:
                    yy=retained(y,bit)
                    counts["all_neighbor_pairs"]+=1
                    first=next((i for i in range(min(len(xx),len(yy))) if xx[i][1]!=yy[i][1]),min(len(xx),len(yy)))
                    equal=(first==len(xx)==len(yy))
                    counts["full_source_cell_erased_word_equal" if equal else "full_source_cell_erased_word_differs"]+=1
                    if f is None:
                        if not equal:
                            counts["different_word_and_source_never_cut"]+=1
                        continue
                    if not equal:
                        i,e=xx[first] if first<len(xx) else (len(x),None)
                        j,h=yy[first] if first<len(yy) else (len(y),None)
                        tag="before_first_cut" if i<f else "after_first_cut"
                        counts["first_projected_disagreement_"+tag]+=1
                        if i>=f and not s[i]&bit and not any(z&bit for z in t[:j+1]):
                            assert s[i]==t[j]
                            counts["first_projected_disagreement_after_cut_and_control_always_absent"]+=1
                            if e and h and cell(bit,n)[1] not in (cell(e,n)[1],cell(h,n)[1]):
                                counts["both_remote_in_strict_projected_disagreement"]+=1
                                tag="strict_remote"
                        if tag not in records:
                            records[tag]=dict(arms=(ix,iy),tree=shape,q=q,source=cell(bit,n),first_loss=f,
                                              first_differing_edits=[word(z,n) if z else "END" for z in (e,h)],
                                              physical_indices=(i,j),initial_plus=raw_table(s[0],n,k),
                                              initial_absent=raw_table(t[0],n,k))
                    if len(t)<f or t[f-1]!=s[f] or any((a&~bit)!=b for a,b in zip(s[:f],t[:f])):
                        continue
                    if x[f:]==y[f-1:]:
                        counts["aligned_identical_suffix"]+=1
                        continue
                    counts["aligned_different_suffix"]+=1
                    if tuple(e for e in x[f:] if abs(e)!=bit)==tuple(e for e in y[f-1:] if abs(e)!=bit):
                        counts["aligned_different_but_same_other_cells"]+=1
                    if y[f-1:]==(bit,-bit)+x[f:]:
                        counts["aligned_absent_arm_exact_two_edit_return_then_same_suffix"]+=1
                    if tuple(e for e in x[f:] if cell(e,n)[1]!=cell(bit,n)[1])==tuple(e for e in y[f-1:] if cell(e,n)[1]!=cell(bit,n)[1]):
                        counts["aligned_different_but_same_other_sites"]+=1
    return dict(counts=counts,examples=records)

if __name__=="__main__":
    kind=sys.argv[2]
    assert kind in ("campaign","prepared")
    print(json.dumps(study(certified() if kind=="campaign" else prepared()),indent=2,sort_keys=True))
