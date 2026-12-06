"""One frozen clean invocation, literal omission, and a separate admissibility control."""
from copy import deepcopy
import json
from replay import p, v, observe

tree=((),((),()),((),(),()))
q=[3,2,2];k=6
rows=[list(range(k)),[3],[0,1,2],[0],[1],[4,5],[4],[4],[5]]
start=[sum(1<<i for i,row in enumerate(rows) if z in row) for z in range(k)]
nodes=p.layout(tree)


def main():
    path=p.normalize(start,tree,k,q)
    _,_,endpoint=v.model(tree,q,k)
    peak=v.path_check(tree,k,q,path,start,endpoint)
    sole=[(c,z) for c in range(1,9) for z in rows[c] if len(rows[c])>1
          and all(z not in rows[t] for t in nodes[c])]
    assert sole==[(2,2)] and path[1][2]==1 and path[0][2]==5
    obs=observe(dict(start=start,path=path),tree,q,5,k)
    assert obs["cuts"]==[(1,2,2)] and obs["anchor"]==1
    assert (29,2,3,2) in obs["guards"]
    for f in path[:2]:
        assert v.profile_check(tree,k,f)==q
        assert [z for z in range(k) if sum(bool(f[z]&(1<<i)) for i in (6,7,8))>=2]==[4]
        assert all(f[4]&(1<<i) for i in (6,7))
    assert all(f[2]==1 for f in path[1:30]) and path[30][2]==5
    assert [i for i,f in enumerate(path) if f[2]&(1<<4)]==list(range(31,len(path)))
    assert v.profile_check(tree,k,path[29])==q
    stock=p.__file__
    from pathlib import Path
    src=Path(stock).read_text()
    line="  for j in labels[w[c]:]:change(j,c,False)"
    assert src.count(line)==1
    replacement="""  for j in labels[w[c]:]:
   if t==FOCAL and c==2 and j==2:
    SKIPPED.append(current[:])
   else:change(j,c,False)"""
    ns={"FOCAL":tree,"SKIPPED":[]}
    exec(compile(src.replace(line,replacement),"<omit-first-cut>","exec"),ns)
    guards=[];original=ns["replace_role"]
    def keep_call(current,table,c,x,y,out):
        if table==nodes:guards.append((len(out)-1,c,x,y,current[:]))
        return original(current,table,c,x,y,out)
    ns["replace_role"]=keep_call
    try:ns["normalize"](start,tree,k,q)
    except ns["ConstructionFailure"] as exc:
        assert str(exc)=="role destination occupied"
        control=exc.path
    else:raise AssertionError("unoccupied guard")
    def restored(f):
        f=f[:];f[2]|=1<<2;return f
    assert ns["SKIPPED"]==[start] and control==[restored(f) for f in path[1:30]]
    assert [(n+1,c,x,y) for n,c,x,y,_ in guards]==obs["guards"][:9]
    assert guards[-1]==(28,2,3,2,control[-1])
    assert v.profile_check(tree,k,control[-1])==q
    probe=control[-1][:];write=[]
    try:p.replace_role(probe,nodes,2,3,2,write)
    except ValueError as err:assert str(err)=="role destination occupied" and not write and probe==control[-1]
    else:raise AssertionError("late guard didn't refuse")
    # Extra, post-prediction history control: drop both the contraction and the source re-add.
    splice=control+path[31:]
    assert control[-1]==path[30] and v.path_check(tree,k,q,splice,start,endpoint)==peak
    assert all(f[2] & (1<<2) for f in splice)
    def word(seq,c):
        out=[]
        for f in seq:
            h=[z for z in range(k) if f[z]&(1<<c)]
            if not out or h!=out[-1]:out.append(h)
        return out
    assert all(word(path,c)==word(splice,c) for c in range(9) if c!=2)
    return dict(start=start,path=path,control=control,first_anchor_frame=1,guard_frame=29,
                first_receipt_frame=31,sole_legal_initial_cuts=sole,peak=peak,receiver_word=word(path,4),
                splice=splice,guards=obs["guards"],omission_guard_inputs=guards)
if __name__=="__main__":print(json.dumps(main(),separators=(",",":"),sort_keys=True))
