"""Replay the stock recursive normalizer on named trees; names only track measurements."""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE/'normalizer'),str(HERE/'atomic')]
import producer, verifier, engine, verify

def leaf(name):
    return (name,())

def star(name,labels,rows):
    rows[name]=frozenset(labels)
    children=[]
    for pos,x in enumerate(labels):
        key=f'{name}.{pos}'
        rows[key]=frozenset([x]);children.append(leaf(key))
    return name,tuple(children)

def disjoint(name,labels,rows):
    """Bounded-arity tree of disjoint singleton leaves. Aggregate its actual holdings."""
    rows[name]=frozenset(labels)
    if len(labels)==1:return leaf(name)
    if len(labels)<=4:return star(name,labels,rows)
    mid=len(labels)//2
    return name,(disjoint(name+'L',labels[:mid],rows),disjoint(name+'R',labels[mid:],rows))

def fixture():
    rows={}
    # Actual raw arrangement just before the final loss in the preceding receiver experiment.
    inner=(star('U',[2,1,2,3],rows),star('V',[0,0,2,4],rows),star('R',[0,1,1,5],rows))
    rows['R']=rows['R']|{2}
    rows['H']=frozenset(range(6))
    outside=(star('A',[6,0],rows),star('B',[6,1,2],rows))
    rows['G']=frozenset(range(7))
    return ('G',(('H',inner),)+outside),rows

def family(m):
    rows={}
    uv=list(range(2*m))
    ur=list(range(2*m,4*m))
    vr=list(range(4*m,6*m))
    source=[uv+ur,uv+vr,ur+vr]
    inner=tuple(disjoint(n,ls,rows) for n,ls in zip(('U','V','R'),source))
    rows['R']=rows['R']|{0}
    rows['H']=frozenset(range(6*m))
    common=list(range(6*m,7*m))
    outside=tuple(disjoint(n,labels,rows) for n,labels in
                  [('A',common+list(range(2*m))),('B',common+list(range(2*m,4*m)))])
    rows['G']=rows['H']|set(common)
    return ('G',(('H',inner),)+outside),rows

def layout(tree):
    names=[];parents=[]
    def walk(node,parent):
        name,kids=node;v=len(names);names.append(name);parents.append(parent)
        return tuple(walk(c,v) for c in kids)
    shape=walk(tree,-1)
    return names,parents,shape

def encode(names,rows,palette):
    return [sum(1<<i for i,n in enumerate(names) if x in rows[n]) for x in palette]

def held(frame,node,palette):
    return frozenset(x for x,z in zip(palette,frame) if z>>node&1)

def run(tree,rows,palette=None,check=True):
    names,parents,tree_shape=layout(tree)
    palette=sorted(rows[names[0]]) if palette is None else list(palette)
    assert set(palette)==rows[names[0]] and len(palette)==len(set(palette))
    raw=encode(names,rows,palette)
    prof=verifier.profile_check(tree_shape,len(raw),raw)
    nodes,targets,width=producer.data(tree_shape,prof)
    path=producer.normalize(raw,tree_shape,len(raw),prof)
    if check:
        goal=verifier.model(tree_shape,prof,len(raw))[2]
        verifier.path_check(tree_shape,len(raw),prof,path,raw,goal)
    end={n:held(path[-1],v,palette) for v,n in enumerate(names)}
    return dict(end=end,steps=len(path)-1,width={names[v]:w for v,w in width.items()},
                profile={names[v]:val for v,val in targets.items()},path=path,names=names,palette=palette)

def cuts(tree,rows):
    names,parents,_=layout(tree)
    palette=sorted(rows[names[0]])
    views=[[i for i,n in enumerate(names) if x in rows[n]] for x in palette]
    available=[]
    for j,vs in enumerate(views):
        for v in vs:
            try:rec=engine.atomic(parents,views,j,v)
            except ValueError:continue
            assert verify.verify_atomic(rec)==(rec['delta_h'],rec['trigger'])
            after=dict(rows);after[names[v]]=after[names[v]]-{palette[j]}
            assert rec['after']==[[i for i,n in enumerate(names) if x in after[n]] for x in palette]
            available.append((names[v],palette[j],after,rec))
    return available

def pairs(rows):
    return tuple(len(rows[a]&rows[b]) for a,b in (('H','A'),('H','B'),('A','B')))
