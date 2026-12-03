"""Follow the actual writer calls and replay an identical full physical state."""
import gzip
import json
import sys
from test import verify_nested, CERT,SOURCE,TREE,Q,NODES,stock,table,columns,constellation,check_path
from swap import custody
from pathlib import Path


def audited(src,tree,q,order,sites):
    entries=[]
    def profile(f,event,_):
        if event!="call" or f.f_code not in (stock.replace_role.__code__,stock.clear_role.__code__):
            return
        a=f.f_locals
        dst=a["y"]
        sub=a["child"]
        if f.f_code is stock.clear_role.__code__:
            descendants=stock.vertices(a["nodes"],sub)[1:]
            entries.append(dict(worker="clear_role",parent=sites[sub],x=a["x"],y=dst,
                                source_sites=[sites[t] for t in descendants if a["state"][a["x"]] & (1<<t)],
                                destination_occupied=[sites[t] for t in descendants if a["state"][dst] & (1<<t)]))
            return
        caller=f.f_back
        stack=[]
        while caller and not (caller.f_code.co_name=="child_call" and caller.f_code.co_filename==stock.__file__):
            stack.append(caller.f_code.co_name)
            caller=caller.f_back
        assert caller and "cross" in stack
        outer=caller.f_locals
        parent=outer["c"]
        labels,vs=outer["labels"],outer["vs"]
        n=a["nodes"]
        local=a["current"]
        entries.append(dict(worker="replace_role",parent=sites[parent],tip=sites[vs[sub]],x=labels[a["x"]],y=labels[dst],
                            source_sites=[sites[vs[t]] for t in n[0] if local[a["x"]] & (1<<t)],
                            destination_occupied=[sites[vs[t]] for t in n[0] if local[dst] & (1<<t)]))
    previous=sys.getprofile()
    try:
        sys.setprofile(profile)
        path=stock.normalize(src,tree,len(src),q,order)
    finally:
        sys.setprofile(previous)
    assert path==stock.normalize(src,tree,len(src),q,order)
    return path,entries


def main():
    doc=json.load(gzip.open(SOURCE/CERT))
    r=next(r for r in doc["records"] if r["identity"]==["N","C",[3,2],3,"reversal","compact"])
    p,calls=audited(r["start"],stock.TREES["C"],r["q"],range(3),list(range(7)))
    assert p==r["path"]
    assert any(x["worker"]=="replace_role" and x["tip"]==2 and x["y"]==0 and x["destination_occupied"]==[3] for x in calls)
    # Independent runs at the common boundary distinguish transfer by overlap and by a gap.
    pair=json.loads((Path(__file__).resolve().parent/"swap.json").read_text())["longest_custody_matched_suffix"]
    full,_,focal,_,c,k=constellation()
    nodes=full["nodes"]
    base=full["nested_path"][0]
    controls=[]
    end_owners=[]
    suffix_owners=[]
    for arm in pair["paths"]:
        m,order=arm["physical_sites"],arm["palette"]
        def decode(raw):
            frame=[s[:] for s in base]
            for t,row in zip(m,table(raw,len(m))):
                frame[t]=row
            return frame
        goal=stock.canonical(TREE,k,Q,order)
        assert decode(goal)==pair["same_fine_end"]
        original,tr=audited(columns([base[t] for t in m],k),TREE,Q,order,m)
        check_path(original,goal)
        frames=[decode(s) for s in original]
        i=arm["frame"]
        assert frames[i]==pair["same_fine_start"]
        suffix_owners.append([custody(frames[:j+1],nodes) for j in (i,i+4)])
        end_owners.append(custody(frames,nodes))
        restarted=stock.normalize(original[i],TREE,k,Q,order)
        check_path(restarted,goal)
        first=[decode(s) for s in restarted[:5]]
        assert first==frames[i:i+5]
        seq=[sum(c in f[t] for t in nodes[focal]) for f in first]
        assert seq==arm["occupancy"]
        branch_calls=[a for a in tr if a["parent"]==focal]
        last=branch_calls[-2:]
        assert all(a["worker"]=="replace_role" for a in last) and len(last[0]["destination_occupied"])==1
        # Reuse the original second leg at two legal states that differ only at its sibling.
        second=last[1]
        leg_traces=[]
        for offset in (0,2):
            seed=frames[i+offset]
            current=columns(seed,k)
            writes=[]
            stock.replace_role(current,nodes,second["tip"],second["x"],second["y"],writes)
            replay=[seed]+[table(w,len(nodes)) for w in writes]
            assert not verify_nested(replay,nodes,full["targets"],k)
            assert all(replay[0][t]==s[t] for s in replay[1:] for t in range(len(nodes)) if t!=second["tip"])
            if offset==2:
                assert replay==frames[i+2:i+5]
            leg_traces.append([s[second["tip"]] for s in replay])
        assert leg_traces[0]==leg_traces[1]
        controls.append(dict(occupancy=seq,first_writer=last[0],second_writer=last[1],
                             second_leg_tip_rows_before_or_after_first=leg_traces[0],
                             restart_first_four_edits_identical=True,original_steps=len(original)-1,
                             restart_steps=len(restarted)-1))
    assert suffix_owners[0]==suffix_owners[1] and end_owners[0]==end_owners[1]
    return dict(archive_identity=r["identity"],original_writer_calls=calls,matched_calls=controls,
                equal_owners_at_swap_and_four_edits_later=True,equal_final_owners=True)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
