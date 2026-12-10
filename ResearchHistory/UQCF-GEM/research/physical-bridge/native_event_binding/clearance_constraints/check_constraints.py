"""Exhaustive local clearance graph, with unchanged original guard checks.

The parent transition and ancestry are explicit premises. Edit-count minimality
is a diagnostic, not a postulate that physical evolution minimizes this count.
"""
from collections import deque
from pathlib import Path
import hashlib
import itertools
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "source_dispatch"))
from source_setup import original_modules

PALETTE = 5
START = (28, 8, 16)  # parent {2,3,4}; leaf A {3}; leaf B {4}
PARENT_END = 12      # {2,3}


def labels(mask):
    return frozenset(j for j in range(PALETTE) if mask & (1 << j))


def plain(rows):
    return [sorted(row) for row in rows]


def main():
    # This independently specified initial state is the direct four-child lift
    # fixture, not a source_dispatch result imported as its own expected answer.
    initial = tuple(map(frozenset, (
        range(5), {2,3,4}, {3}, {4}, {2}, {3}, {2}
    )))
    nodes = [[1,4,5,6],[2,3],[],[],[],[],[]]
    targets = {0:2,1:2}
    checks = 0

    def check(condition):
        nonlocal checks
        assert condition
        checks += 1

    def embed(state):
        rows = list(initial)
        for pos, mask in zip((1,2,3),state):
            rows[pos] = labels(mask)
        return tuple(rows)

    def exact_interior(state):
        return not (state[1] & state[2])

    with original_modules() as (modules, objects):
        model, mechanisms, universe, verifier, inherited = modules
        states = []
        for p,a,b in itertools.product(range(1,32),repeat=3):
            if p.bit_count()<2 or (a|b)&~p:
                continue
            candidate=(p,a,b)
            if not verifier.verify_nested([plain(embed(candidate))],nodes,targets,PALETTE):
                states.append(candidate)
        states.sort()
        check(START in states)

        def graph(domain, boundary_exact):
            domain=set(domain)
            adjacency={v:[] for v in sorted(domain)}
            for v in adjacency:
                for coordinate in range(3):
                    for bit in range(PALETTE):
                        w=list(v);w[coordinate]^=1<<bit;w=tuple(w)
                        if w not in domain:
                            continue
                        # Inherited lift checks exact interior after every
                        # parent step; intermediate descendant edits may use
                        # the weaker global deviation allowance in this graph.
                        if coordinate==0 and boundary_exact and not exact_interior(w):
                            continue
                        check(not verifier.verify_nested(
                            [plain(embed(v)),plain(embed(w))],nodes,targets,PALETTE))
                        adjacency[v].append(w)
                adjacency[v].sort()
            return adjacency

        graphs={
            "exact_interior_everywhere":graph(
                [v for v in states if exact_interior(v)],True),
            "guarded_intermediate_exact_parent_boundaries":graph(states,True),
        }
        universes={}
        answers={}
        native=[(28,8,16),(28,8,20),(28,8,4),(12,8,4)]
        alternative=[(28,8,16),(28,12,16),(28,4,16),
                     (28,4,24),(28,4,8),(12,4,8)]

        for name,adj in graphs.items():
            distance={START:0};count={START:1};previous={}
            queue=deque([START])
            while queue:
                v=queue.popleft()
                for w in adj[v]:
                    if w not in distance:
                        distance[w]=distance[v]+1
                        count[w]=count[v]
                        previous[w]=v
                        queue.append(w)
                    elif distance[w]==distance[v]+1:
                        count[w]+=count[v]
            goals=sorted(v for v in adj if v[0]==PARENT_END and exact_interior(v))
            check(goals==[(12,4,8),(12,8,4)])
            minimum=min(distance[v] for v in goals)
            best=[v for v in goals if distance[v]==minimum]
            check(minimum==3 and best==[(12,8,4)])
            check(count[best[0]]==1)
            trace=[best[0]]
            while trace[-1]!=START:
                trace.append(previous[trace[-1]])
            trace.reverse()
            check(trace==native)
            check(distance[(12,4,8)]==5)
            check(all(b in adj[a] for a,b in zip(alternative,alternative[1:])))
            # Every admissible parent loss of label 4 requires its descendants
            # to be clear already. This checks the entire local edge universe.
            parent_losses=[]
            for a,nexts in adj.items():
                for b in nexts:
                    if a[0]^b[0]==16 and a[0]&16 and a[1:]==b[1:]:
                        check(not ((a[1]|a[2])&16))
                        parent_losses.append((a,b))
            ordered=sorted(adj);indices={v:i for i,v in enumerate(ordered)}
            edges=sorted((indices[a],indices[b]) for a in ordered for b in adj[a])
            universe={"states":[list(v) for v in ordered],"directed_edges":edges}
            encoded=json.dumps(universe,sort_keys=True,separators=(",",":")).encode()
            universes[name]=universe
            answers[name]={
                "states":len(ordered),"directed_edges":len(edges),
                "reachable_states":len(distance),
                "goal_states":[list(v) for v in goals],
                "goal_distances":[distance[v] for v in goals],
                "shortest_path_counts_to_goals":[count[v] for v in goals],
                "minimum_edits":minimum,
                "unique_shortest_path":[list(v) for v in trace],
                "legal_five_edit_alternative":[list(v) for v in alternative],
                "parent_4_loss_edges_checked":len(parent_losses),
                "universe_sha256":hashlib.sha256(encoded).hexdigest(),
            }

        # Directly compare the unique minimum with the unmodified old caller.
        clear_role, hashes = inherited.load_clearance()
        lift = clear_role.__globals__["lift_root_path"]
        masks=[sum(1<<v for v,row in enumerate(initial) if x in row) for x in range(5)]
        parent_before=tuple(initial[v] for v in nodes[0])
        parent_after=(frozenset({2,3}),*parent_before[1:])
        event_trace=[]
        got=lift(masks,(((),()),(),(),()),(2,2),
                 [parent_before,parent_after],list(range(5)),event_trace)
        rows=[tuple(frozenset(x for x,m in enumerate(frame) if m&(1<<v))
                    for v in range(7)) for frame in got]
        check(rows==[embed(v) for v in native])
        premature=(12,8,16)
        errors=verifier.verify_nested([plain(initial),plain(embed(premature))],
                                      nodes,targets,5)
        check(errors==["native nesting"])
        # The boundary-exact condition matters: without it the weak nested
        # guard accepts an endpoint in which both leaves hold 3 (cover 1).
        weak_goal=(12,8,8)
        weak_path=[(28,8,16),(28,8,24),(28,8,8),weak_goal]
        check(not verifier.verify_nested(
            [plain(embed(v)) for v in weak_path],nodes,targets,5))
        check(not exact_interior(weak_goal))
        check(all(tuple(v)!=weak_goal for v in answers[
            "guarded_intermediate_exact_parent_boundaries"]["goal_states"]))
        result={
            "status":"PASS","assertions":checks,
            "original_source_objects":objects,
            "inherited_source_hashes":hashes,
            "initial_native_rows":plain(initial),
            "nodes":nodes,"targets":targets,
            "scope":"All local parent+two-leaf states over the fixed five-label palette, all other native rows fixed; every admitted edge checked by original verify_nested. Parent boundaries have exact interior.",
            "graphs":answers,
            "original_lift_matches_unique_minimum":True,
            "premature_parent_loss_rejected":errors,
            "weak_guard_only_wrong_endpoint_is_admitted":True,
            "weak_guard_only_wrong_endpoint_fails_exact_interior":True,
            "necessity":"Accepted legal parent loss of x requires every descendant to stop holding x before the parent mutation.",
            "minimality":"Unique three-incidence path only under the stated fixed fixture, exact endpoint and unit edit-count cost. A different legal endpoint exists via five edits.",
            "physical_minimization_postulate_claimed":False,
            "source_event_occurrence_or_ancestry_derived":False,
        }
        (HERE/"universes.json").write_text(
            json.dumps(universes,sort_keys=True,separators=(",",":"))+"\n")
        (HERE/"results.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        print(json.dumps(result,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
