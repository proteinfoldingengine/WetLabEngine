"""Check all relabelings and the support obstruction with exact arithmetic."""
from itertools import permutations,product
from fractions import Fraction as F
from scan import children,two,replay,show

def test():
    p=(-1,0,0,1,3)
    root=((0,1,3),(0,1,2,3),(0,1,3,4))
    domains=set()
    codomains=set()
    runs=0
    for perm in permutations(range(1,5)):
        g=(0,)+perm
        par=[-1]*5
        for i in range(1,5):
            par[g[i]]=g[p[i]]
        par=tuple(par)
        # Find the sole nonroot leaf adjoining the root, independently of names.
        mark,=[j for j in range(1,5) if par[j]==0 and j not in par]
        for order in permutations(range(3)):
            r=tuple(tuple(sorted(g[i] for i in root[k])) for k in order)
            holder,=[i for i,row in enumerate(r) if mark in row]
            def marked_loss(s,t):
                return s[holder]!=t[holder]
            first=replay(par,r)
            assert len(first)==2
            X,=[x for x in first if not marked_loss(r,x)]
            Y,=[x for x in first if marked_loss(r,x)]
            assert len(replay(par,X))==len(replay(par,Y))==2
            for u in first:
                for mid in children(par,u):
                    replay(par,mid)
            a,b=two(par,X),two(par,Y)
            assert a.keys()==b.keys() and len(a)==2
            def next_bit(z):
                t,=replay(par,z)
                return marked_loss(z,t)
            A,=[z for z in a if next_bit(z)]
            B,=[z for z in a if not next_bit(z)]
            assert (a[A],a[B],b[A],b[B])==(2,1,1,2)
            assert children(par,A)==children(par,B)
            assert not replay(par,children(par,A)[0])
            # Every renamed block is disjoint within the fixed tree.
            for v in (X,Y):
                assert (par,v) not in domains
                domains.add((par,v))
            for v in (A,B):
                assert (par,v) not in codomains
                codomains.add((par,v))
            runs+=1
            if runs==1:
                for name,z in zip("RXYABT",(r,X,Y,A,B,children(par,A)[0])):
                    print(name,show(z))
    assert not domains & codomains
    print("tree and row renamings",runs,"disjoint blocks, all receipts verified")
    H=((2,1),(1,-2))
    for i,j in product(range(2),repeat=2):
        assert sum(H[k][i]*H[k][j] for k in range(2))==5*int(i==j)
    probs=[F((H[0][0]+s*H[0][1])**2,10) for s in (1,-1)]
    assert probs==[F(9,10),F(1,10)]
    print("marked next withdrawal, supplied coherent control",*probs)
    print("dephased",F(4+1,10),"raw normalized column overlap",F(4,5))
    # A three-row unmarked chain needs its swapped history as well.
    q=(-1,0,1,2,3)
    def row(i):
        return tuple(range(i+1))
    def state(i,j):
        return row(i),row(j),row(4)
    x,y,z=state(2,2),state(1,3),state(3,1)
    assert set(replay(q,state(2,3)))=={x,y}
    assert set(replay(q,state(3,2)))=={x,z}
    outs=[set(two(q,u)) for u in (x,y,z)]
    assert outs[1]&outs[2]=={state(1,1)}
    assert outs[0]==outs[1]|outs[2]
    assert [len(children(q,state(i,j))) for i,j in [(1,1),(2,0),(0,2)]]==[2,1,1]
    # Both mirror columns must avoid the central output under covariance.
    assert outs[1]-{state(1,1)}=={state(0,2)}
    assert outs[2]-{state(1,1)}=={state(2,0)}
    print("unmarked chain mirror obstruction verified")
if __name__=="__main__":
    test()
