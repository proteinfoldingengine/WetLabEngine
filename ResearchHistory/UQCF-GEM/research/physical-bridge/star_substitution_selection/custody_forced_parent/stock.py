"""Replay the unmodified recursive worker on the two reconstructed realizations."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import json
import sys
from recover import A,B,HERE,LABELS,N,NAMES,PARENTS,R,U,V,children,history,identity_replay,ledger,menu,ranks
sys.path.insert(0,str(HERE.parent/'occupied_sibling'))
from test import stock, verifier

def layout(p,priority):
    kids=children(p)
    visit=[]
    def walk(v):
        visit.append(v)
        return tuple(walk(u) for u in sorted(kids[v],key=priority.index))
    return walk(R),visit

def columns(visit,rows):
    return [sum(1<<i for i,v in enumerate(visit) if z in rows[v]) for z in LABELS]

@lru_cache(None)
def end(tree,q):
    return verifier.model(tree,list(q),len(LABELS))[2]

def panel():
    h=history()
    rows=h[-1]
    result=[]
    for p in PARENTS:
        pi=identity_replay(p,h)
        sole=menu(p,rows)[0][:2]
        aggregate=Counter()
        examples={}
        # Two complete vertex priorities; all 24 palette orders in each.
        for priority in (tuple(range(N)),tuple(reversed(range(N)))):
            tree,visit=layout(p,priority)
            start=columns(visit,rows)
            q=tuple(verifier.profile_check(tree,len(LABELS),start))
            for order in permutations(range(len(LABELS))):
                path=stock.normalize(start,tree,len(LABELS),list(q),order)
                expected=[end(tree,q)[order.index(z)] for z in range(len(LABELS))]
                verifier.path_check(tree,len(LABELS),list(q),path,start,expected)
                loc=dict(pi)
                positives=[]
                edits=[]
                for a,b in zip(path,path[1:]):
                    j,=[j for j in range(len(LABELS)) if a[j]!=b[j]]
                    site=(a[j]^b[j]).bit_length()-1
                    v,z=visit[site],LABELS[j]
                    sig='+' if b[j]>>site&1 else '-'
                    edits.append((v,z,sig))
                    if sig=='-':
                        packet=[orig for (orig,role),u in loc.items() if role==z and u==v]
                        for orig in packet:
                            loc[orig,z]=p[v]
                        if packet:
                            positives.append((v,z))
                assert positives and edits
                aggregate['paths']+=1
                aggregate['first_primitive_is_gain']+=edits[0][2]=='+'
                aggregate['first_original_transfer_is_only_entry_loss']+=positives[0]==sole
                aggregate['entry_loss_is_eventually_executed']+=sole in positives
                tag=str(positives[0]==sole)
                if tag not in examples:
                    # Cross-check transported owners from the real preparation, including intervening gains.
                    physical=[]
                    for st in path:
                        f=[None]*N
                        for i,v in enumerate(visit):
                            f[v]=[j for j in range(len(LABELS)) if st[j]>>i&1]
                        physical.append(f)
                    past=[[[i for i,z in enumerate(LABELS) if z in r] for r in fr] for fr in h[:-1]]
                    audit=ledger(past+physical,children(p))[len(h)-1:]
                    assert [(v,LABELS[z]) for v,z,sgn,units in audit if units]==positives
                    examples[tag]=dict(palette=[LABELS[i] for i in order],vertex_priority=[NAMES[i] for i in priority],
                         first_primitive=(NAMES[edits[0][0]],edits[0][1],edits[0][2]),
                         first_positive=(NAMES[positives[0][0]],positives[0][1]),steps=len(edits))
        result.append(dict(sole_entry_loss=(NAMES[sole[0]],sole[1]),counts=aggregate,examples=examples))
    return result

if __name__=='__main__':
    print(json.dumps(panel(),indent=2,sort_keys=True))
