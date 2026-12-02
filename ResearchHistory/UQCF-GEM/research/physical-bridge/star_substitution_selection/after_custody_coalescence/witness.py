"""Check exact original locations and the birth, retention and consumption of the new holding."""
import json
from panel import case_at, run, Trace, ledger, compare, losses

TARGET = [[3,4],[0,1,2,3,4],[0,1,2,3,4],[2,4],[0,1],[2,3]]


def owners(record):
    frames = record["nested_path"]
    nodes = record["nodes"]
    parents = {c:v for v,children in enumerate(nodes) for c in children}
    loc = {(site,x):site for site,row in enumerate(frames[0]) for x in row}
    history = [dict(loc)]
    edits = ledger(frames,nodes)
    for v,x,sign,origins in edits:
        if sign=="-":
            assert sorted(o for (o,z),at in loc.items() if z==x and at==v)==list(origins)
            for o in origins:
                loc[o,x]=parents[v]
        history.append(dict(loc))
    return history,edits


def study():
    arms=[]
    records=[]
    tracks=[]
    snap=[]
    words=[]
    for shift,cut,read,leaf in ((2,28,36,17),(4,36,44,18)):
        case=case_at(0,tuple(range(5)),shift)
        case["identity"][3]["target"]=TARGET
        record,errors=run(case)
        assert not errors
        records.append(record)
        traj=Trace(0,tuple(range(5)),shift,record)
        traj.seen=losses(traj)
        words.append(traj)
        path=record["nested_path"]
        loc,edits=owners(record)
        tracks.append(loc)
        bounds=record["facts"]["parent_boundaries"]
        snap.append(bounds)
        start,stop=bounds[cut],bounds[cut+1]
        reader=bounds[read]
        assert all(0 not in path[start][i] for i in (17,18))
        assert [e[:3] for e in edits[start:stop]]==[(leaf,0,"+"),(leaf,2,"-"),(16,2,"-")]
        assert edits[stop-1][3]==((16,) if shift==2 else ())
        other_tip, = set(record["nodes"][16]) - {leaf}
        assert all(0 in frame[leaf] and 0 not in frame[other_tip] for frame in path[stop:reader+1])
        assert [e[:3] for e in edits[reader:bounds[read+1]]]==[(leaf,2,"+"),(leaf,0,"-"),(16,0,"-")]
        assert edits[reader+1][3]==() and loc[reader][16,2]==0
        arms.append(dict(shift=shift,coalescing_parent_cut=cut,primitive_interval=[start,stop],
                         writer_edits=edits[start:stop],read_parent_edge=read,reader_interval=[reader,bounds[read+1]],
                         reader_edits=edits[reader:bounds[read+1]],marked_tip=leaf,
                         marked_states_through_read=reader-stop+1,original_units=len(loc[0])))
    a,b=records
    assert a["nested_path"][0]==b["nested_path"][0]
    a0,b0=28,36
    before=[t[s[n]] for t,s,n in zip(tracks,snap,(a0,b0))]
    assert [k for k in before[0] if before[0][k]!=before[1][k]]==[(16,2)]
    assert [d[16,2] for d in before]==[16,0]
    for i in range(22, len(a["path"])):
        assert a["path"][i]==b["path"][i+8]
        l,r=tracks[0][snap[0][i]],tracks[1][snap[1][i+8]]
        assert sorted(k for k in l if l[k]!=r[k])==([(16,2)] if i<=28 else [])
    def compressed(states):
        return [m for i,m in enumerate(states) if i==0 or states[i-1]!=m]
    tails=[t[s[n+1]:] for t,s,n in zip(tracks,snap,(a0,b0))]
    assert compressed(tails[0])==compressed(tails[1])
    hits=compare(*words)
    assert [h["boundaries"] for h in hits]==[[29,37],[36,44],[37,45]]
    return dict(target=TARGET,arms=arms,common_parent_edges=len(a["path"])-23,
                differing_original_before=[16,2],postcut_owner_maps_identical_at_all_parent_boundaries=True,
                distinct_successive_postcut_owner_maps=len(compressed(tails[0])),recipient_reads=hits)

if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
