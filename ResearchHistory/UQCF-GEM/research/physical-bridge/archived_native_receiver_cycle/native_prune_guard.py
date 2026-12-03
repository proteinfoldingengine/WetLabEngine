"""Trace the stock transfer guard, check one-edit enabling cuts and audit original archive windows."""
from hashlib import sha1
from itertools import permutations
from pathlib import Path
from unittest.mock import patch
import gzip
import json
import sys

from forced_relay_cut import all_atoms, encode
from rank_dispatch import edit, load
from recursive_exchange import physical_edits
from width_selected_destination import leaf, run


def fixture(arm, order):
    tree = "J", tuple((n,(leaf(n+"L"),leaf(n+"R"))) for n in order)
    s = {"J":(0,1,2), "A":(0,), "B":(1,), "C":(2,), "D":(0,1)}
    for n in order:
        s[n+"L"] = s[n+"R"] = (s[n][0],)
    s["DR"] = {"base":(0,1),"remove_0":(1,), "remove_1":(0,)}[arm]
    return tree,s


def admitted(v,shape,profile,state):
    try:
        q = v.profile_check(shape,len(state),state)
    except v.InterfaceNotPreserved:
        return False
    return sum(abs(a-b) for a,b in zip(q,profile)) <= 1


def views(state, n):
    return [[i for i in range(n) if mask >> i & 1] for mask in state]


def trial(p,v,cover,atom,av,arm,order,palette,focal=False):
    tree,s = fixture(arm,order)
    shape,names,parents,_ = encode(tree,s)
    original = cover.reconfigure
    calls, tables, roots_at_loop = [], [], []
    def monitor(start,target,capacities,priorities):
        def watch(frame,event,arg):
            if event!="call" or frame.f_globals is not cover.__dict__:
                return
            f = frame.f_locals
            if frame.f_code.co_name=="transfer":
                x = f["x"]
                if not calls:
                    assert [f["owners"][j] for j in priorities] == owners
                    assert [frame.f_back.f_locals["goals"][j] for j in priorities] == goals
                calls.append((palette[x],order[f["j"]],order[f["owners"][x]]))
        owners = [next(i for i,b in enumerate(start) if j in b) for j in priorities]
        goals = [next(i for i,b in enumerate(target) if j in b) for j in priorities]
        tables.append(([order[i] for i in owners],[order[i] for i in goals]))
        roots_at_loop.extend([{palette[j] for j,i in enumerate(owners) if i!=k} for k in range(4)])
        old = sys.getprofile()
        try:
            sys.setprofile(watch)
            return original(start,target,capacities,priorities)
        finally:
            sys.setprofile(old)
    with patch.object(cover,"reconfigure",monitor):
        _,path = run(p,v,tree,s,palette)
    assert len(tables)==1
    assert bool(calls)==(tables[0][0]!=tables[0][1])
    report = dict(arm=arm,order="".join(order),palette=palette,calls=calls)
    if not focal:
        return report
    moves=physical_edits(path,names,palette)
    q=v.profile_check(shape,3,path[0])
    expected = [] if arm=="remove_0" else [(0,"C","B")]
    assert calls==expected
    assert tables[0][0]==["B","A","A"]
    assert tables[0][1]==(["B","A","A"] if arm=="remove_0" else ["C","A","A"])
    def upper(state):
        return [{j for j,z in zip(palette,state) if z>>names.index(n)&1} for n in order]
    vertex = next(i for i,state in enumerate(path) if upper(state)==roots_at_loop)
    first=path[vertex]
    B=names.index("B")
    direct=first.copy()
    direct[0] |= 1<<B
    assert not admitted(v,shape,q,direct)
    legal, enabling = [], []
    for rec in all_atoms(atom,av,parents,views(first,len(names))):
        cut=[sum(1<<i for i in row) for row in rec["after"]]
        proposal=cut.copy()
        proposal[0] |= 1<<B
        label,site = rec["index"],names[rec["leaf"]]
        legal.append((site,label))
        if admitted(v,shape,q,cut) and admitted(v,shape,q,proposal):
            enabling.append((site,label))
    assert enabling==[("C",0)]
    gain=("B",0,True)
    if calls:
        assert moves[vertex:vertex+4]==[("C",0,False),gain,("BL",0,True),("BR",0,True)]
        swapped = path[:vertex+1]+[direct]+path[vertex+2:]
        try:
            v.path_check(shape,3,q,swapped,path[0],path[-1])
        except v.InterfaceNotPreserved as exc:
            assert "excursion" in str(exc)
        else:
            raise AssertionError("receiver-first path admitted")
    else:
        assert gain not in moves
        assert ("C",0,False) in moves[vertex:]
    at_end=[[j for j,z in enumerate(path[-1]) if z>>names.index(n)&1] for n in ("B","BL","BR")]
    assert at_end==([[1]]*3 if arm=="remove_0" else [[0]]*3)
    at_A=[j for j,z in enumerate(path[-1]) if z>>names.index("A")&1]
    assert at_A==[0] and (at_A==at_end[0])==bool(calls)
    bsites={names.index(n) for n in ("B","BL","BR")}
    return dict(**report, profile=q,owners=tables[0][0],goals=tables[0][1],boundary=vertex,
                physical_upper=[sorted(z) for z in upper(first)], B_history=[m for m in moves[:vertex] if names.index(m[0]) in bsites],
                B_entry=[sorted(j for j,z in enumerate(first) if z>>site&1) for site in sorted(bsites)],
                all_legal_cuts=sorted(legal),enabling=enabling,endpoint_A=at_A,endpoint_B=at_end,edits=moves)


def deletions(raw,children):
    seen=0
    multiple=0
    for mask in raw:
        multiple |= seen&mask
        seen |= mask
    return [(i,j) for j,mask in enumerate(raw) for i,cs in enumerate(children)
            if i and (mask & multiple) >> i & 1 and not any(mask>>c & 1 for c in cs)]


def archive(p,v,atom,av,reference):
    doc=p.produce()
    data=gzip.compress((json.dumps(doc,sort_keys=True,separators=(",",":"))+"\n").encode(),mtime=0)
    blob=sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert blob=="9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e"
    assert v.verify(doc)["status"] == "VERIFIED"
    records=[]
    occurrences={}
    paths=0
    for idx,row in enumerate(doc["records"]):
        if row["identity"][0] not in ("R","N"):
            continue
        tree,k,q,path = row["tree"],row["k"],row["q"],row["path"]
        ch=p.layout(tree)
        parents=[-1]*len(ch)
        for i,cs in enumerate(ch):
            for c in cs:parents[c]=i
        v.path_check(tree,k,q,path,path[0],v.model(tree,q,k)[2])
        paths+=1
        for i,state in enumerate(path):
            key=(repr(tree),k,tuple(q),tuple(state))
            move=edit(state,path[i+1]) if i+1<len(path) else None
            occurrences.setdefault(key,[]).append((idx,i,move))
            if not move or move[2] or deletions(state,ch)!=[move[:2]]:
                continue
            site,j,_=move
            after=path[i+1]
            receipt, = all_atoms(atom,av,parents,views(state,len(ch)))
            assert (receipt["leaf"],receipt["index"])==(site,j)
            assert [sum(1<<n for n in r) for r in receipt["after"]]==after
            measured=v.profile_check(tree,k,state)
            fresh=p.normalize(state,tree,k,measured)
            v.path_check(tree,k,measured,fresh,state,v.model(tree,measured,k)[2])
            nxt=edit(after,path[i+2]) if i+2<len(path) else None
            peer=bool(nxt and nxt[0]!=site and nxt[1:]==(j,True))
            commutes=None
            if peer:
                assert after[j]==1 and not deletions(after,ch)
                alternate=state.copy()
                alternate[j]|=1<<nxt[0]
                splice=path[:i+1]+[alternate]+path[i+2:]
                try:
                    v.path_check(tree,k,q,splice,path[0],path[-1])
                    commutes=True
                except v.InterfaceNotPreserved:
                    commutes=False
            records.append(dict(row=idx,frame=i,cut=(site,j),next=nxt,peer=peer,
                                persists_to_endpoint=bool(peer and path[-1][j]>>nxt[0]&1),
                                receiver_first_admitted=commutes,restart_repeats_cut=len(fresh)>1 and fresh[1]==after,
                                before=state,after=after,key=key))
    collisions=[]
    for r in records:
        key=r.pop("key")
        choices=occurrences[key]
        if len({e[2] for e in choices})>1:
            collisions.append(choices)
    index, = [i for i,r in enumerate(doc["records"]) if r["identity"]==["R",3,[0],[1],[2],[0,1]]]
    flat=doc["records"][index]
    moved=physical_edits(flat["path"],["J","A","B","C","D"],list(range(3)))
    assert moved==[e for e in reference["edits"] if e[0] in ("A","B","C","D")]
    pos=moved.index(("C",0,False))
    pre=flat["path"][pos]
    alternatives=[]
    for rec in all_atoms(atom,av,[-1,0,0,0,0],views(pre,5)):
        cut=[sum(1<<i for i in row) for row in rec["after"]]
        write=cut.copy()
        write[0] |= 1<<2
        if admitted(v,flat["tree"],flat["q"],cut) and admitted(v,flat["tree"],flat["q"],write):
            alternatives.append((rec["leaf"],rec["index"]))
    assert set(alternatives)=={(3,0),(4,0)}
    return dict(blob=blob,complete_paths=paths,records=records,state_collisions=collisions,
                flat_reference=dict(index=index,enabling=alternatives,edits=moved))


def main(demos):
    root=demos/"v16.26-consistency-increment-law"
    atom=load("native_guard_atomic",root/"engine.py")
    av=load("native_guard_verify",root/"verify.py")
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    import cover
    arms=("base","remove_0","remove_1")
    refs=[trial(p,v,cover,atom,av,arm,"ABCD",(0,1,2),True) for arm in arms]
    for key in ("physical_upper","B_history","B_entry"):
        assert all(r[key]==refs[0][key] for r in refs)
    panel=[trial(p,v,cover,atom,av,arm,order,palette) for order in permutations("ABCD")
           for palette in permutations(range(3)) for arm in arms]
    history=archive(p,v,atom,av,refs[0])
    return dict(reference=refs,panel=panel,archive=history)


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),indent=2))
