"""Predict the receiving subtree from its retained width, then replay original paths."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys
from rank_dispatch import edit


def leaf(name):
    return name, ()


def layout(named_tree):
    nodes = []
    def visit(t):
        name, children = t
        nodes.append(name)
        return tuple(visit(c) for c in children)
    return visit(named_tree), nodes


def packet(wide, branches, left, right):
    siblings = {key: (key, tuple(leaf(n) for n in row)) for key,row in (("A",left),("B",right))}
    siblings["S"] = leaf("S")
    tree = ("K", tuple(siblings[n] for n in branches))
    supports = {"K": tuple(range(7)), "S": (0,), "A": (1,2,3), "B": (4,5,6)}
    for key,first in (("A",1),("B",4)):
        for i in range(3):
            supports[key+str(i)] = (first+i if key == wide else first,)
    return tree,supports


def run(p, v, tree, supports, palette):
    shape,nodes = layout(tree)
    initial = [sum(1<<i for i,n in enumerate(nodes) if x in supports[n]) for x in palette]
    profile = v.profile_check(shape,len(palette),initial)
    path = p.normalize(initial,shape,len(palette),profile)
    v.path_check(shape,len(palette),profile,path,initial,v.model(shape,profile,len(palette))[2])
    return nodes,path


def audit_disjoint(nodes,path,palette,wide):
    moves = []
    for before,after in zip(path,path[1:]):
        n,j,gain = edit(before,after)
        if palette[j] == 0:
            moves.append((nodes[n],gain))
    roots = [(n,gain) for n,gain in moves if n in ("S","A","B")]
    assert ("S",False) in roots
    first = next(n for n,gain in roots if gain)
    terminal = [n for i,n in enumerate(nodes) if path[-1][palette.index(0)] & (1<<i)]
    assert set(terminal) & {"S","A","B"} == {wide}
    assert sum(n in terminal for n in (wide+"0",wide+"1",wide+"2")) == 1
    return first, roots, terminal


def enclosing(p,v,wide,orders,global_palette):
    branch_order = ("S","A","B")
    named,supports = packet(wide,branch_order,("A0","A1","A2"),("B0","B1","B2"))
    central_shape,central_nodes = layout(named)
    local_palette = [4,1,0] + [x for x in global_palette if x < 7 and x not in (4,1,0)]
    _,local = run(p,v,named,supports,local_palette)
    for (marker,spare),order in zip(((4,7),(1,8),(0,9)),orders):
        root,selector,extra = "O"+str(marker),"M"+str(marker),"E"+str(spare)
        children = (leaf(selector),named,leaf(extra))
        named = root,tuple(children[i] for i in order)
        supports.update({root:range(spare+1),selector:(marker,),extra:(spare,)})
    nodes,path = run(p,v,named,supports,global_palette)
    start = nodes.index("K")
    assert nodes[start:start+len(central_nodes)] == central_nodes
    mask = (1<<len(central_nodes))-1
    projected = [[(state[global_palette.index(x)]>>start)&mask for x in local_palette] for state in path]
    locations = [i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)] == local]
    assert len(locations) == 1
    first,_,terminal = audit_disjoint(central_nodes,local,local_palette,wide)
    final = [name for i,name in enumerate(nodes) if path[-1][global_palette.index(0)] & (1<<i)]
    return dict(first=first,central_exit=terminal,full_exit=final,central_frames=[locations[0],locations[0]+len(local)-1],primitive_edits=len(path)-1)


def cover_control(p,v):
    # One rank-two fork and three leaves. The first label is initially absent at A,B,C.
    branches = {"A": ("A",(leaf("A0"),leaf("A1"))), **{k:leaf(k) for k in "BCD"}}
    supports = {"K": range(4), "A":(1,2), "A0":(1,), "A1":(2,), "B":(1,), "C":(2,), "D":(0,)}
    destinations = Counter()
    for order in permutations("ABCD"):
        tree = "K",tuple(branches[n] for n in order)
        nodes,path = run(p,v,tree,supports,(0,1,2,3))
        changes = [edit(a,b) for a,b in zip(path,path[1:])]
        transfers = [(nodes[u], nodes[w]) for (u,j,add),(w,k,gain) in zip(changes,changes[1:])
                     if j == k == 0 and not add and gain and nodes[u] in branches and nodes[w] in branches]
        receiver = next(n for n in order if 0 not in supports[n])
        goal = next(n for n in order if not path[-1][0] & (1<<nodes.index(n)))
        if goal == receiver:
            assert not transfers
            destinations["already_at_goal"] += 1
        else:
            assert transfers[0] == (goal,receiver)
            destinations[receiver] += 1
    return destinations



def two_payloads(p,v):
    counts = Counter()
    nested = []
    for wide in "AB":
        for cargo in (0,7):
            other = 7-cargo
            prefix = (4,1,cargo,2,5)
            for order in permutations(("S","A","B")):
                for left in permutations(("A0","A1","A2")):
                    for right in permutations(("B0","B1","B2")):
                        named,supports = packet(wide,order,left,right)
                        supports.update(K=range(8),S=(0,7))
                        for rest in permutations((3,6,other)):
                            palette = prefix+rest
                            nodes,path = run(p,v,named,supports,palette)
                            j = palette.index(cargo)
                            final = {n for i,n in enumerate(nodes) if path[-1][j] & (1<<i)}
                            assert final & {"S","A","B"} == {wide}
                            assert sum(wide+str(i) in final for i in range(3)) == 1
                            assert path[-1][palette.index(other)] == 1
                            counts[wide,cargo] += 1
            # Full calls bind all five priorities from unique shared labels in successive parents.
            for reverse in (False,True):
                named,supports = packet(wide,("S","A","B"),("A0","A1","A2"),("B0","B1","B2"))
                supports.update(K=range(8),S=(0,7))
                labels = list(range(13))
                if reverse:
                    labels.reverse()
                local_palette = list(prefix)+[x for x in labels if x<8 and x not in prefix]
                center,local_path = run(p,v,named,supports,local_palette)
                for extra,marker in enumerate(prefix,8):
                    root,selector,unused = "P"+str(extra),"M"+str(extra),"E"+str(extra)
                    children = (leaf(selector),named,leaf(unused))
                    named = root,children[::-1] if reverse else children
                    supports.update({root:range(extra+1),selector:(marker,),unused:(extra,)})
                nodes,path = run(p,v,named,supports,labels)
                start = nodes.index("K")
                assert nodes[start:start+len(center)] == center
                mask = (1<<len(center))-1
                projected = [[(raw[labels.index(x)]>>start)&mask for x in local_palette] for raw in path]
                offsets = [i for i in range(len(path)-len(local_path)+1) if projected[i:i+len(local_path)] == local_path]
                assert len(offsets)==1
                end = offsets[0]+len(local_path)-1
                stored = {x:[n for i,n in enumerate(nodes) if path[end][labels.index(x)] & (1<<i) and n in center]
                          for x in (0,7)}
                assert stored[other]==["K"] and wide in stored[cargo]
                nested.append(dict(wide=wide,cargo=cargo,reverse=reverse,center_exit=end,stored=stored,
                                   full_edits=len(path)-1))
    return dict(runs=[dict(wide=w,cargo=c,runs=n) for (w,c),n in sorted(counts.items())],enclosing=nested)


def main(demos):
    sys.path.insert(0,str(demos / "v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    counts = Counter()
    examples = {}
    for wide in "AB":
        for order in permutations(("S","A","B")):
            for left in permutations(("A0","A1","A2")):
                for right in permutations(("B0","B1","B2")):
                    tree,supports = packet(wide,order,left,right)
                    for rest in permutations((2,3,5,6)):
                        palette = (4,1,0)+rest
                        nodes,path = run(p,v,tree,supports,palette)
                        first,route,terminal = audit_disjoint(nodes,path,palette,wide)
                        counts[wide,first] += 1
                        examples.setdefault((wide,first),dict(nodes=nodes,palette=palette,path=path,cargo_route=route,terminal=terminal))
    assert sum(counts.values()) == 10368
    nested = []
    for wide in "AB":
        for shape_orders,palette in [(((0,1,2),)*3,list(range(10))),
                                     (((2,1,0),)*3,list(reversed(range(10)))),
                                     (((1,2,0),(2,0,1),(0,2,1)),[8,4,0,3,9,6,5,7,1,2])]:
            nested.append(dict(wide=wide,orders=shape_orders,palette=palette,**enclosing(p,v,wide,shape_orders,palette)))
    return dict(first_hops=[dict(wide=w,first=f,runs=n) for (w,f),n in sorted(counts.items())],
                examples=[dict(wide=w,first=f,**row) for (w,f),row in sorted(examples.items())],
                enclosing=nested, two_payloads=two_payloads(p,v), rank_three_cover=cover_control(p,v))


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
