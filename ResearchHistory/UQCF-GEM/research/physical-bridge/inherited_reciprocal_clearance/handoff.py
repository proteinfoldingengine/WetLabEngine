"""Verify the exact parent primitive enabling the next stock swap."""
from exchange import run, StockPath, verifier
import json


def probe(rows, target):
    route = StockPath(rows)
    try:
        route.reorder(target)
    except StopIteration:
        return False, [[sorted(row) for row in frame] for frame in route.vertices]
    return True, [[sorted(row) for row in frame] for frame in route.vertices]


def main():
    rec, spans = run(2,4,7,0)
    target, parents = rec["identity"][3]["target"],rec["path"]
    frames,nodes = rec["nested_path"],rec["nodes"]
    assert [72,76,7,11] in spans and [76,80,8,11] in spans
    assert rec["facts"]["parent_boundaries"][76] == 124
    def heads(f):
        return [f[p] for p in nodes[0]]
    count = []
    for t in (121,122,123,124):
        rows = heads(frames[t])
        assert next(i for i,r in enumerate(rows) if r != target[i])==8
        options = [i for i in range(9,len(rows)) if rows[i]==target[8]]
        ok,path = probe(rows,target)
        if t < 124:
            assert options == [] and not ok and path == [rows]
        else:
            assert options == [11] and ok and path==parents[76:]
        count.append(dict(frame=t,child36=frames[t][36],parent11=rows[11],
                          candidates=options,completed=ok,probe_edits=len(path)-1))

    # Keep child 36's received label but restore the removed parent incidence.
    frozen = [v.copy() for v in frames[124]]
    frozen[34] = sorted(frozen[34] + [1])
    assert frozen==frames[123]
    assert not verifier.verify_nested([frames[124],frozen],nodes,rec["targets"],len(frozen[0]))
    assert probe(heads(frozen), target) == (False,[heads(frozen)])

    # Try the same parent deletion while its former holder still contains 1.
    blocked = [v.copy() for v in frames[122]]
    blocked[34].remove(1)
    errs = verifier.verify_nested([frames[122],blocked],nodes,rec["targets"],len(blocked[0]))
    assert any("nesting" in e for e in errs)
    assert set(blocked[36]) - set(blocked[34]) == {1}

    # Replay on a stationary target and record exactly what the stock lookup reads.
    # The changed target here is a supplied alternative, outside the registered arm.
    current = heads(frames[124])
    assert probe(current,current) == (True,[current])
    steps = []
    for t in range(117,133):
        (v,old,new), = [(v,a,b) for v,(a,b) in enumerate(zip(frames[t-1],frames[t])) if a!=b]
        steps.append([t,v,old,new])
    assert all(f[27] == [2] for f in frames[128:])
    return dict(case=[2,4,7,0], target_row_8=target[8],probes=count,events=steps,
                premature_parent_deletion_errors=errs,restored_parent_blocks=True,
                stationary_alternate_target_noop=True,third_retains_through_return=True,
                terminal_frame=len(frames)-1)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
