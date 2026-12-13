"""Reconstruct frame boundaries from indexed physical edits, independently of stock call tracing."""
from collections import Counter
from functools import lru_cache
import gzip
import hashlib
import itertools
import json
from pathlib import Path

here=Path(__file__).resolve().parent
demos=here.parents[2]/"demos"
if not demos.is_dir():
    demos=here.parent/"demos"
leaf=(); binary=(leaf,leaf); ternary=(leaf,leaf,leaf); a=(ternary,leaf,leaf)
trees=dict(A=a,F=(ternary,ternary,leaf),G=(ternary,ternary,ternary),H=(a,ternary,binary),J=((ternary,leaf),(leaf,ternary),ternary))


@lru_cache(None)
def shape(tree):
    kids=[];regions={}
    def build(branch):
        v=len(kids);kids.append([])
        for sub in branch:kids[v].append(build(sub))
        regions[v]=list(range(v,len(kids)))
        return v
    build(tree)
    return kids,regions


def moves(path):
    edits=[]
    for prev,curr in zip(path,path[1:]):
        [(label,bit)]=[(z,x^y) for z,(x,y) in enumerate(zip(prev,curr)) if x!=y]
        assert bit.bit_count()==1
        edits.append((label,bit.bit_length()-1,bool(curr[label]&bit)))
    return edits


def widths(kids,ranks):
    w={}
    for u in reversed(range(len(kids))):
        a=[w[c] for c in kids[u]]
        if not a:w[u]=1
        elif ranks[u]==1:w[u]=max(a)
        elif ranks[u]==len(a):w[u]=sum(a)
        else:w[u]=max(max(a),(sum(a)+1)//2)
    return w


def disjoint_calls(roles,k):
    # Slot owners stay fixed; labels fill the canonical slots by replacements or exchanges.
    slots=[(c,z) for c,row in roles for z in row]
    owners=[c for c,z in slots];labels=[z for c,z in slots];calls=[]
    def put(i,new):
        calls.append((owners[i],labels[i],new));labels[i]=new
    def exchange(i,j):
        left,right=labels[i],labels[j];put(i,right);put(j,left)
    for i in range(len(labels)):
        if labels[i]==i:continue
        if i not in labels:put(i,i);continue
        j=labels.index(i)
        if owners[j]!=owners[i]:exchange(i,j)
        else:
            other=next(n for n,c in enumerate(owners) if c!=owners[i])
            exchange(i,other);exchange(j,other);exchange(i,other)
    assert labels==list(range(len(labels))) and len(labels)<=k
    return calls


def analyze(cases):
    records=[];tot=Counter({name:0 for name in ("same_child_label_pairs","continuous_matches","with_descendant_writes","with_first_acquisition","with_retained_first_acquisition")});witness=[];modes=Counter()
    for idx,case in enumerate(cases):
        s=case["spec"];tree=trees[s["tree"]];kids,regions=shape(tree)
        rank=dict(zip((i for i,cs in enumerate(kids) if cs),s["q"]))
        t=next((i for i in sorted(rank) if len(kids[i])==3 and rank[i]==2),None)
        children=kids[0]
        if t not in children:continue
        path=case["path"];k=s["k"];w=widths(kids,rank)
        earlier=children[:children.index(t)]
        ex=moves(path);start=0;end=len(ex);guards=[]
        if rank[0]==1:
            prefix=[(z,c,True) for c in children for z in range(k) if not path[0][z]&(1<<c)]
            assert ex[:len(prefix)]==prefix;start=len(prefix)
        else:
            assert rank[0]==len(children)
            roles=[(c,[z for z,m in enumerate(path[0]) if m&(1<<c)][:w[c]]) for c in children]
            for c,old,new in reversed(disjoint_calls(roles,k)):
                region=regions[c]
                used=[i for i in region if path[end][new]&(1<<i)]
                assert used and not any(path[end][old]&(1<<i) for i in region)
                segment=[(new,i,True) for i in used]+[(old,i,False) for i in reversed(used)]
                begin=end-len(segment)
                assert begin>=0 and ex[begin:end]==segment
                if c in earlier:guards.append([begin,c,old,new])
                end=begin
            guards.reverse()
        owner={v:c for c in children for v in regions[c]}
        segment=ex[start:end]
        order=[children.index(owner[v]) for _,v,_ in segment]
        assert order==sorted(order)
        boundary=start+sum(owner[v] in earlier for _,v,_ in segment)
        cuts=[[i,c,z] for i,(z,c,add) in enumerate(segment,start+1) if c in earlier and not add]
        records.append([idx,t,boundary,cuts,guards])
        tot["screened"]+=1;tot["prior_trims"]+=len(cuts);tot["cases_with_prior_trims"]+=bool(cuts)
        tot["cases_with_prior_trims_and_later_guard_on_earlier_child"]+=bool(cuts and guards)
        for cut,c,label in cuts:
            before,post=path[cut-1:cut+1];mask=sum(1<<v for v in regions[c])
            assert before[label]&mask==1<<c and post[label]&mask==0 and any(m&(1<<c) for m in post)
            for g,h,donor,z in guards:
                if (c,label)!=(h,z):continue
                tot["same_child_label_pairs"]+=1
                if any(frame[z]&mask for frame in path[cut:g+1]):continue
                assert cut<=boundary<=g
                used=[v for v in regions[c] if path[g][donor]&(1<<v)]
                assert used and path[g+1][z]&(1<<c)
                restored=path[g].copy();restored[z]|=1<<c
                assert restored[z]&mask==1<<c
                targets=[v for v in used if v!=c]
                fresh=[v for v in targets if all(not f[z]&(1<<v) for f in path[:g+1])]
                retained=[v for v in fresh if all(f[z]&(1<<v) for f in path[g+1+used.index(v):])]
                anchor_hits=[v for v in kids[t] if path[boundary][z]&(1<<v)]
                assert not anchor_hits
                overlaps=[(u,v,j) for u,v in itertools.combinations(kids[t],2) for j in range(k)
                          if all(path[boundary][j]&(1<<w0) for w0 in (u,v))]
                assert overlaps
                tot["continuous_matches"]+=1;tot["guard_restorations_occupied"]+=1
                tot["with_descendant_writes"]+=bool(targets);tot["with_first_acquisition"]+=bool(fresh)
                tot["with_retained_first_acquisition"]+=bool(retained);modes[s["mode"]]+=1
                witness.append(dict(case=idx,cut=cut,source=c,label=z,anchor_site=t,anchor_frame=boundary,
                                    anchor_options=overlaps,guard=g,donor=donor,used=used,fresh=fresh,retained=retained))
    observed=json.loads((here/"paths.json").read_text())
    assert records==observed
    return dict(counts=dict(tot),modes=dict(modes),matches=witness)

def prepared():
    data=json.loads((here/"witness.json").read_text())
    state=[set(range(6)),{3},{0,1,2},{0},{1},{4,5},{4},{4},{5}]
    regions={1:[1],2:[2,3,4],5:[5,6,7,8]}
    def masks():
        return [sum(1<<v for v,s in enumerate(state) if z in s) for z in range(6)]
    frames=[masks()]
    def edit(c,x,add):
        assert (x not in state[c])==add
        if add:state[c].add(x)
        else:state[c].remove(x)
        frames.append(masks())
    edit(2,2,False)
    assert state[6]&state[7]=={4} and not (state[6]|state[7])&state[8]
    for c,old,new in [(7,4,5),(8,5,4)]:
        edit(c,new,True);edit(c,old,False)
    calls=disjoint_calls([(1,[3]),(2,[0,1]),(5,[4,5])],6)
    boundaries=[]
    for c,x,y in calls:
        used=[v for v in regions[c] if x in state[v]]
        assert all(y not in state[v] for v in regions[c])
        boundaries.append([len(frames)-1,c,x,y])
        for v in used:edit(v,y,True)
        for v in reversed(used):edit(v,x,False)
    assert frames==data["path"] and boundaries==data["guards"]
    assert data["first_anchor_frame"]==1 and data["guard_frame"]==29 and data["first_receipt_frame"]==31
    control=[f[:] for f in frames[1:30]]
    for f in control:f[2]|=4
    assert control==data["control"] and control[-1]==frames[30]
    assert data["splice"]==control+frames[31:]
    assert all(f[2]&16 for f in frames[31:]) and all(not f[2]&16 for f in frames[:31])
    return dict(factual_edits=len(frames)-1,omission_edits=len(control)-1,splice_edits=len(data["splice"])-1)

if __name__=="__main__":
    cert=demos/"v16.52-recursive-ternary-composition/evidence/science/scientific/CERTIFICATE.json.gz"
    blob=cert.read_bytes()
    assert hashlib.sha256(blob).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    report=analyze(json.loads(gzip.decompress(blob))["cases"])
    report["prepared_reconstruction"]=prepared()
    print(json.dumps(report,sort_keys=True,separators=(",",":")))
