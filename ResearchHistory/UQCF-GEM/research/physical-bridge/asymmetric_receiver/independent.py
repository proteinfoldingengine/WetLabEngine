"""Independent physical reconstruction of the receiver rule and the focal primitive trace."""
from collections import Counter
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path

def all_maps():
    parent=[-1,0,0,4,2,0,5,5,5,4,4]
    maps=[];ranked=[]
    for narrow in (3,9,10):
        p=parent[:];p[narrow]=2
        maps.append(p)
        if narrow!=10:ranked.append(p)
    return sorted(maps),sorted(ranked)

def focal():
    sites=[0,1,2,3,4,9,10,5,6,7,8]
    held={0:set(range(6)),1:{3},2:{0,1,2},3:{0},4:{0,1},9:{0},10:{1},5:{4,5},6:{4},7:{4},8:{5}}
    children={0:[1,2,5],2:[3,4],4:[9,10],5:[6,7,8]}
    sole=[(w,z) for w in sites[1:] for z in held[w] if len(held[w])>1 and
          all(z not in held[t] for t in children.get(w,[]))]
    assert sole==[(2,2)]
    def frame():
        return [sum(1<<i for i,w in enumerate(sites) if z in held[w]) for z in range(6)]
    path=[frame()]
    def edit(w,z,add):
        assert (z not in held[w])==add
        if add:held[w].add(z)
        else:held[w].remove(z)
        path.append(frame())
    for w in (3,4):
        for z in (0,1,2):
            if z not in held[w]:edit(w,z,True)
    for w,excess in ((3,(1,2)),(4,(2,)),(2,(2,))):
        for z in excess:edit(w,z,False)
    cut=len(path)-1
    assert held[6]&held[7]=={4} and not (held[6]|held[7])&held[8]
    for w,x,y in ((7,4,5),(8,5,4)):
        edit(w,y,True);edit(w,x,False)
    # Regions in preorder. Keep the correspondence between ordered slots and owners.
    regions={1:[1],2:[2,3,4,9,10],5:[5,6,7,8]}
    owners=[1,2,2,5,5];labels=[3,0,1,4,5];reads=[]
    def put(i,y):
        c=owners[i];x=labels[i];used=[w for w in regions[c] if x in held[w]]
        assert all(y not in held[w] for w in regions[c])
        reads.append((len(path)-1,c,x,y,used))
        for w in used:edit(w,y,True)
        for w in reversed(used):edit(w,x,False)
        labels[i]=y
    def exchange(i,j):
        x,y=labels[i],labels[j];put(i,y);put(j,x)
    for i in range(5):
        if labels[i]==i:continue
        if i not in labels:put(i,i);continue
        j=labels.index(i)
        if owners[j]!=owners[i]:exchange(i,j)
        else:
            t=next(t for t in range(5) if owners[t]!=owners[i]);exchange(i,t);exchange(j,t);exchange(i,t)
    [(before,c,donor,_,used)]=[r for r in reads if r[1]==2 and r[3]==2]
    restored=1<<sites.index(2)
    corridor=[f[:] for f in path[cut+1:before+1]]
    for f in corridor:f[2]|=restored
    control=path[:cut]+corridor
    assert control[-1]==path[before+1]
    splice=control+path[before+2:]
    return dict(sites=sites,cut=cut,readdition=before+1,donor=donor,guard_subtree=used,
                path=path,splice=splice,peak=[1,1,1])

def enumerate_domain():
    counts=Counter();h=sha256()
    for outer,src,wide,star,labels in product(permutations((1,2,5)),permutations((3,4)),
                             permutations((9,10)),permutations((6,7,8)),permutations(range(6))):
        start=sum({1:1,2:2,5:2}[w] for w in outer[:outer.index(2)])
        offset=labels.index(2)-start
        end=[3,4,wide[0]] if offset==0 else [4,wide[1]] if offset==1 else []
        cohort=outer.index(2)<outer.index(5) and labels.index(2)>max(labels.index(0),labels.index(1))
        h.update(bytes([int(cohort),sum(1<<i for i,w in enumerate((3,4,9,10)) if w in end)]))
        if cohort:
            counts["cohort"]+=1
            if end:
                assert outer==(1,2,5) and labels.index(2)==2 and offset==1
                counts["positive"]+=1
                counts["endpoint "+",".join(map(str,sorted(end)))]+=1
    return counts,h.hexdigest()

if __name__=="__main__":
    d=json.loads(Path(__file__).with_name("paths.json").read_text())
    counts,h=enumerate_domain();maps,ranked=all_maps();f=focal()
    expected=dict(counts=counts,digest=h,maps=maps,ranked=ranked,focal=f,
                  checks={'continuous 4':288,'continuous 9':144,'continuous 10':144,
                          'first 9':144,'first 10':144,'narrow never after trim':288})
    def check(test):
        if test!=expected:raise ValueError("physical evidence mismatch")
    check(d)
    mutations=[{**d,"ranked":ranked[:1]}, {**d,"digest":"0"},
               {**d,"counts":{**counts,"positive":counts["cohort"]}},
               {**d,"checks":{**d["checks"],"first 4":288}},
               {**d,"focal":{**d["focal"],"guard_subtree":[2,3,10]}}]
    for changed in mutations:
        try:check(changed)
        except ValueError:continue
        raise AssertionError("accepted altered record")
    print(json.dumps(dict(rejected_controls=len(mutations),presentations=103680,cohort=counts['cohort'],positive=counts['positive'],
        no_retained_descendant=counts['cohort']-counts['positive'],compatible_parent_maps=len(maps),
        compatible_ranked_maps=len(ranked),physical_endpoint_digest=h,
        first_acquisition_at_wide_branch=0,first_acquisition_at_grandchild=counts['positive'],
        cut_frame=f['cut'],source_readd_frame=f['readdition'],path_edits=len(f['path'])-1,
        splice_edits=len(f['splice'])-1),indent=2,sort_keys=True))
