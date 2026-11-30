"""Test target recovery and premature restarts from the two focal parent holdings."""
from collections import Counter
from itertools import product
import json

import dispatch  # Establish the pinned parent-package import path.
from exchange import run, universe, StockPath


def try_reorder(rows,target):
    path=StockPath(rows)
    try:
        path.reorder(target)
    except StopIteration:
        return False,None
    return True,[[sorted(row) for row in frame] for frame in path.vertices]


def main():
    commands=list(product(range(12),(0,1)))
    targets={key:universe.guard_case(2,4,12,*key,"M6")["identity"][3]["target"] for key in commands}
    fixed=([2,3],[4,5])
    first_only=[key for key,goal in targets.items() if goal[0]==fixed[0]]
    keys=[key for key,goal in targets.items() if tuple(goal[:2])==fixed]
    assert keys==[(7,0)] and len(first_only)==2
    recovered=targets[keys[0]]
    counts=Counter()
    example={}
    histories=Counter()
    for key in commands:
        r,_=run(2,4,*key)
        nodes,frames=r["nodes"],r["nested_path"]
        bounds=r["facts"]["parent_boundaries"]
        for t,f in enumerate(frames):
            if tuple(f[p] for p in nodes[0][:2])==fixed:
                histories[str(key)]+=1
        for step,rows in enumerate(r["path"]):
            if tuple(rows[:2])!=fixed:
                continue
            good,route=try_reorder(rows,recovered)
            matches=good and route==r["path"][step:]
            outcome="correct_suffix" if matches else "different_suffix" if good else "refused"
            counts[outcome]+=1
            example.setdefault(outcome,dict(command=key,parent_step=step,nested_edit=bounds[step]))
            if key!=(7,0):
                counts["nonmatching_actual_target"]+=1
            if key==(7,0) and bounds[step]==124:
                assert matches and len(route)==17
                exact=dict(physical_parent_step=step,complete_remaining_edits=len(route)-1,
                           recovered_from=rows[:2],candidates_one_row=first_only,candidates_two_rows=keys)
    return dict(at_edit_124=exact,full_trajectories_with_same_two_rows=histories,
                restart_outcomes_at_parent_boundaries=counts,examples=example)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
