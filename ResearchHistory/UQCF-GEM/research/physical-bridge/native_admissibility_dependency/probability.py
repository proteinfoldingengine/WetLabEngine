"""Run with assertions enabled. Import also replays earlier joint census."""
from joint import states,actions,act,reach,Counter
from fractions import Fraction
def rank(s): return sum(x.bit_count() for x in s)
def orbits(E,G):
    unseen=set(E)
    sizes=[]
    while unseen:
        t=next(iter(unseen))
        block={act(t,g) for g in G}
        assert block<=unseen
        unseen-=block
        sizes.append(len(block))
    assert len(G)*len(sizes)==sum(act(t,g)==t for g in G for t in E)
    return sizes
stats={key:Counter() for key in ('all','changed','single','terminal')}
for s in states:
    G=[g for g in actions if act(s,g)==s]
    E=reach(s)
    for key,F in [('all',E),('changed',E-{s}),('single',{t for t in E if rank(t)==rank(s)-1}),
                  ('terminal',{t for t in E if rank(t)==4})]:
        sizes=orbits(F,G)
        stats[key][len(sizes)]+=1
        if key=='changed':
            assert (len(sizes)==1)==(rank(s)==5 and any(act(next(iter(F)),g)!=next(iter(F)) for g in G))
            if len(sizes)==1: assert sizes==[2]
        if key=='all': assert (len(sizes)==1)==(rank(s)==4)
for key,h in stats.items():
    print(key,'empty',h[0],'unique',h[1],'multiple',sum(h.values())-h[0]-h[1],'max orbits',max(h))
s=(3,4,4,4)
G=[g for g in actions if act(s,g)==s]
F=sorted(reach(s)-{s})
def valid(weights):
    return sum(weights.values())==1 and all(weights.get(t,0)==weights.get(act(t,g),0) for t in reach(s) for g in G)
assert not valid(dict(zip(F,[Fraction(1,3),Fraction(2,3)])))
assert valid({s:1}) and valid({t:Fraction(1,2) for t in F})
print('asymmetric rejected, idle and fair both accepted')
