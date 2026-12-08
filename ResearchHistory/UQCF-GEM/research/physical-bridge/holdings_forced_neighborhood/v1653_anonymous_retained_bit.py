"""A source-reset receiver leaf witness in the original v16.53 rank-three caller."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json,sys
root=next(x for x in Path(__file__).resolve().parents if (x/"demos").is_dir())
sys.path.insert(0,str(root/"demos"/"v16.53-four-child-boundary"))
import producer as p
import verifier as v

L=(); T=((L,L,L),(L,L),(L,L),L); Q=[3,1,2,2]; P=tuple(range(5))
N,_,W=p.data(T,Q); CHILDREN=N[0]; SOURCE,_,R,_=CHILDREN
U,V=N[R]; OUTSIDE=~((1<<U)|(1<<V))
START=([799,97,161,2051,1281],[799,99,161,2051,1281])
END=v.model(T,Q,len(P))[2]

def s(f,c): return {j for j,a in enumerate(f) if a>>c&1}
def stock(a,O):
    log=[]
    path=p.normalize(a,T,len(P),Q,O,log)
    assert v.path_check(T,len(P),Q,[[f[j] for j in O] for f in path],[a[j] for j in O],END)==1
    assert [row['child'] for row in log if row['kind']=='recursive_call' and row['parent_exact']]==CHILDREN*2
    cuts=[(i,next(iter(x))) for i,(f,g) in enumerate(zip(path,path[1:])) if (x:=s(f,R)-s(g,R))]
    return path,cuts,[(e["x"],e["y"]) for e in log if e["kind"]=="fixed_root_clearance" and e["child"]==R]

def middle(A,B):
    a,b=[x[0] for x in (A,B)]
    if len(A[1])!=len(B[1]) or [x for _,x in A[1]]!=[x for _,x in B[1]]: return
    if not A[2] or not B[2]:return
    (i,x),(j,x2)=[y[1][-1] for y in (A,B)]
    (d,u),(e,vv)=[y[2][-1] for y in (A,B)]
    if not(x==x2==d==e and u!=vv):return
    F,G=a[i-2],b[j-2]
    if any((f^g)&OUTSIDE for f,g in zip(F,G)):return
    for y,k,z in ((a,i,u),(b,j,vv)):
        f=y[k-2]
        if s(f,R)-(s(f,U)|s(f,V))!={z}:return
        assert s(f,V)=={x}
        assert s(y[k-1],V)=={x,z}
        assert s(y[k],V)=={z}
        assert s(y[k+1],R)==s(f,R)-{x}
    ca,cb=[sorted(t.bit_count() for t in f) for f in (F,G)]
    return dict(pre_cut=[F,G],cut=x,adds=[u,vv],column_cardinalities=[ca,cb],
                provably_anonymous_distinction=ca!=cb)

def run():
    assert CHILDREN==[1,5,8,11] and [U,V]==[9,10]
    assert W[0]<=len(P)
    assert [(j,a^b) for j,(a,b) in enumerate(zip(*START)) if a!=b]==[(1,1<<SOURCE)]
    assert all(s(START[0],k)==s(START[1],k) for k in [R,U,V])
    vals=[stock(a,P) for a in START]
    for expected, (path,cs,rep) in zip(((1,2),(2,1)),vals):
        assert [x for i,x in cs]==[0,3,4]
        assert rep==[(0,expected[0]),(4,expected[1])]
        i=cs[0][0]
        assert [s(f,U) for f in path[i-2:i+1]]==[{0},{0,expected[0]},{expected[0]}]
        assert all(s(f,U)=={expected[0]} for f in path[i:cs[-1][0]-1])
        # Following the union guard requires the new possession to be added as
        # a real primitive step, not simply relabeling an output.
        j=cs[-1][0]
        try:v.path_check(T,len(P),Q,path[:j-1]+path[j:],path[0],END)
        except v.InterfaceNotPreserved as exc:assert str(exc)=='nonprimitive move'
        else:raise AssertionError('missing actual receiver write accepted')
    f=middle(*vals)
    assert f and f['provably_anonymous_distinction'] and f['column_cardinalities']==[[2,3,4,6,8],[2,4,4,5,8]]
    A,B=f['pre_cut']
    assert s(A,R)==s(B,R)=={1,2,4} and s(A,V)==s(B,V)=={4}
    assert s(A,U)=={1} and s(B,U)=={2}
    assert f['adds']==[2,1]
    assert vals[0][0][-1]==vals[1][0][-1]==END
    counts=Counter()
    first_diff=0
    for O in permutations(P):
        a,b=[stock(z,O) for z in START]
        assert a[0][-1]==b[0][-1]
        first_diff+=a[2]!=b[2]
        row=middle(a,b)
        counts['anonymous_diff' if row and row['provably_anonymous_distinction'] else
               'matched_local_only' if row else 'no_matched_local_contrast']+=1
    return dict(witness=f,counts=counts,total=120,any_clearance_trace_different=first_diff,final=END)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
