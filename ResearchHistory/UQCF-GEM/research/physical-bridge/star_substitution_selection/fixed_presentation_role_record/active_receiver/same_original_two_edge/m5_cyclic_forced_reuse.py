"""Original cyclic M5 microcases: forced itinerary and genuine new row consumption."""
from hashlib import sha1
import json
from itertools import combinations
from pathlib import Path
import sys
root=Path(sys.argv[1])
for f,d in (
 ("model.py","a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
 ("mechanisms.py","ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
 ("verifier.py","e19999dfd46cd134d8191a59da7b8bf2cdb74b43"),
 ("universe.py","517ab8e20bc364c106e9a9b3ffaac23dc3a3b258"),
 ("protocol.json","bfdddee9ae99cbb32257f786f9913d2a65b306e6"),
):
    b=(root/f).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==d
sys.path.insert(0,str(root))
from universe import m5
from mechanisms import produce,relocate
from model import Path,state
from verifier import independent_m5,verify_record,covering_number

rotations=[("ABC",[4,2,1]),("BCA",[2,1,4]),("CAB",[1,4,2])]
protocol=json.loads((root/"protocol.json").read_bytes())
def selected(c):
    family,p,rows,ch=c["identity"]
    return (family=="M5" and p["kind"]=="balance" and p["form"]=="cyclic"
            and p["sizes"] in [w for n,w in rotations] and p["d"]==0 and p["extras"]=="P")
orig={tuple(c["identity"][1]["sizes"]):c for c in m5(protocol) if selected(c)}
indep={tuple(c["identity"][1]["sizes"]):c for c in independent_m5(protocol) if selected(c)}
assert orig==indep and len(orig)==3
def own_groups(widths):
    first=0; out=[]
    for n in widths:
        out.append(set(range(first,first+n)));first+=n
    return out
def edges_of(groups):
    owner={x:i for i,g in enumerate(groups) for x in g}
    ans=set()
    for tri in combinations(range(7),3):
        mult=[sum(owner[x]==i for x in tri) for i in range(3)]
        if 3 in mult or any(mult[i]==2 and mult[(i+1)%3]==1 for i in range(3)):
            ans.add(frozenset(tri))
    return ans

result={}
for order,w in rotations:
    case=orig[tuple(w)]
    rec=produce(case)
    assert not verify_record(case,rec)
    assert set(rec["tau"])=={3,4}
    raw=case["identity"][2]
    beginning=set(state(raw))
    gs=own_groups(w)
    numeric_to_physical={x:y for i,g in enumerate(gs)
      for x,y in zip(sorted(g),{"A":[0,1,2,3],"B":[4,5],"C":[6]}[order[i]])}
    m,n=rec["facts"]["balancing"]; p=rec["path"]
    phase_widths=[]
    for move in (m,n):
        ws=list(map(len,gs));phase_widths.append({letter:ws[i] for i,letter in enumerate(order)})
        allowed=[(i,(i+1)%3) for i in range(3) if ws[i]>=ws[(i+1)%3]+2]
        assert allowed==[(move["source"],move["destination"])]
        if move is n:break
        u=move["label"]
        gs[move["source"]].remove(u);gs[move["destination"]].add(u)
    assert m["end"]==n["start"]
    assert [(order[z["source"]],order[z["destination"]]) for z in (m,n)]==[("A","B"),("B","C")]
    live=state(p[n["start"]])
    core=edges_of(gs)
    assert all(live.count(row)==1 for row in core)
    t=n["label"]
    wanted={row for row in core if t in row}
    assert set(n["slots"])=={live.index(row) for row in wanted}
    fresh=(core-beginning)&wanted
    assert len(fresh)==(3 if u==t else 2)
    assert all(live.index(row) in m["slots"] for row in fresh)
    ret=sorted((live.index(x),sorted(x)) for x in fresh)
    hit=ret[0][0]
    pad=next(i for i,r in enumerate(live) if len(r)==7)
    # Worker-only adverse: preserve all unordered rank information by moving the exact triple.
    swapped=list(live);swapped[hit],swapped[pad]=swapped[pad],swapped[hit]
    assert sorted(map(sorted,swapped))==sorted(map(sorted,live))
    clone=lambda:[s.copy() for s in gs]
    trial=Path(swapped)
    changed=relocate(trial,clone(),n["source"],n["destination"],3,True,7)
    assert changed["slots"]==sorted((set(n["slots"])-{hit})|{pad})
    assert sorted(map(sorted,trial.last))==sorted(p[n["end"]])
    # Removing the unique exact value entirely lowers rank to 3 and blocks the worker.
    missing=list(live);missing[hit]=missing[pad]
    assert covering_number(missing)==3
    bad=Path(missing);bg=clone()
    try:relocate(bad,bg,n["source"],n["destination"],3,True,7)
    except RuntimeError as exc:
        assert isinstance(exc.__cause__,StopIteration)
    else:raise AssertionError("missing required row unexpectedly accepted")
    assert len(bad.vertices)==1 and bg==gs
    result[order]=dict(force=phase_widths,movers=[numeric_to_physical[u],numeric_to_physical[t]],
      generated_reused=ret,total_second_rows=len(wanted),edits=len(p)-1,
      dropped_cover=3,swap_from_to=[hit,pad],identity=case["identity"],
      certificate=rec["facts"]["balancing"])
assert [result[o]["movers"] for o,w in rotations]==[[0,0],[0,4],[0,0]]
print(json.dumps(result,sort_keys=True,indent=2))
