from itertools import product
from functools import lru_cache
from collections import defaultdict

def test(p,g=None):
    n=len(p); F=(1<<n)-1; init=(F,F)
    children=[sum(1<<j for j in range(1,n) if p[j]==i) for i in range(n)]
    tips=[i for i in range(1,n) if not children[i]]
    assert len(tips)==2
    def moves(s):
        for a in (0,1):
            for v in range(1,n):
                bit=1<<v
                if s[a]&bit and s[1-a]&bit and not s[a]&children[v]:
                    t=list(s); t[a]^=bit; yield (a,v),tuple(t)
    @lru_cache(None)
    def endpoints(s):
        m=list(moves(s))
        assert s[0]|s[1]==F
        assert all(s[a]&1 for a in (0,1))
        assert all(not s[a]&(1<<v) or s[a]&(1<<p[v]) for a in (0,1) for v in range(1,n))
        assert {(1-a,v,t[::-1]) for (a,v),t in m}=={(a,v,t) for (a,v),t in moves(s[::-1])}
        if not m: return {s:1}
        out=defaultdict(int)
        for _,t in m:
            for e,k in endpoints(t).items(): out[e]+=k
        return dict(out)
    first=defaultdict(set); words=0
    assert init==init[::-1] and set(m for m,_ in moves(init))==set(product((0,1),tips))
    for (a,v),t in moves(init):
        assert not t[a]&(1<<v) and t[1-a]&(1<<v)
        for e,k in endpoints(t).items(): first[e].add((a,v)); words+=k
    assert len(first)==4
    assert endpoints(init)=={e:sum(endpoints(t).get(e,0) for _,t in moves(init)) for e in first}
    unlab=defaultdict(set)
    for e,choices in first.items():
        unlab[tuple(sorted(e))].update(choices)
        assert len(choices)==2 and {v for a,v in choices}==set(tips)
        if F in e:
            assert len({a for a,v in choices})==1
        else:
            assert {a for a,v in choices}=={0,1}
    assert len(unlab)==2 and all(len(c)==4 for c in unlab.values())
    if g:
        def grades(mask):
            result=[0]*n
            for v,x in enumerate(g):
                while not mask&(1<<v): v=p[v]
                result[v]+=x
            assert sum(result)==sum(g)
            return result
        fork=next(i for i,c in enumerate(children) if c.bit_count()==2)
        print('named first cuts and possible receiver fork grades:')
        for a,v in sorted(set(m for m,_ in moves(init))):
            print(a,v,sorted({grades(e[1-a])[fork] for e,c in first.items() if (a,v) in c}))
        print('named split endpoint grades:',sorted(tuple(grades(m)[fork] for m in e) for e in first if F not in e))
    return endpoints.cache_info().currsize,words,len(first),len(unlab)

def main():
    total=[0]*4; trees=0
    for n in range(3,7):
        for tail in product(*(range(i) for i in range(1,n))):
            p=(-1,)+tail
            if n-len(set(tail))!=2: continue
            trees+=1
            for i,x in enumerate(test(p)): total[i]+=x
    print('trees:',trees,'states (per tree), complete words, labeled endpoints, unlabeled endpoints:',total)
    print('named:',test((-1,0,1,1,3,2,4),(5,3,4,1,4,2,2)))
    print('all assertions passed')
if __name__=='__main__': main()
