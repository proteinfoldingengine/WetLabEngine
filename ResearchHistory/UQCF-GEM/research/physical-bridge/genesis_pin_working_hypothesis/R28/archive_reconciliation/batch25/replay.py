"""Bounded new coordinator diagnostics of archived X21-X25; not inherited upper conversion."""
import itertools as it, json, random, math
from collections import Counter
from functools import lru_cache
def mk(s): return sum(1<<(int(x)-1) for x in s)
def mask(c): return sum(1<<x for x in c)
@lru_cache(None)
def choices(k,t): return tuple(mask(c) for c in it.combinations(range(k),t))
def tau(R,k):
    for t in range(1,k+1):
        if any(all(a&h for a in R) for h in choices(k,t)):return t
    raise AssertionError(R)
def cover_list(R,k,t): return [h for h in choices(k,t) if all(a&h for a in R)]
def degrees(R,k): return [sum(bool(a&(1<<i)) for a in R) for i in range(k)]
def validate(R,fs,k,lo,hi=None):
    assert all(a.bit_count()>=f and a<(1<<k) for a,f in zip(R,fs))
    v=tau(R,k);assert v>=lo and (hi is None or v<=hi),(R,v,lo,hi)
    return v
def edits(R,i,target,stats,fs,k,lo=3,hi=None):
    for op in (target&~R[i], R[i]&~target):
        for bit in choices(k,1):
            if op&bit:
                R[i]^=bit;v=validate(R,fs,k,lo,hi)
                stats['moves']+=1;stats['max_tau']=max(stats['max_tau'],v)
    assert R[i]==target
def relabel(R,perm):
    return [sum(1<<p for i,p in enumerate(perm) if a&(1<<i)) for a in R]
def assign(Q,fs,guard,group):
    # full compatible token assignment, explicit target guard placement
    r=len(Q);dest=[None]*r;unused=set(range(r))
    for t,s in zip(guard,group): assert dest[s] is None and Q[t].bit_count()>=fs[s];dest[s]=t;unused.remove(t)
    for t in sorted(unused,key=lambda t:Q[t].bit_count()):
        s=next(i for i in range(r) if dest[i] is None and fs[i]<=Q[t].bit_count())
        dest[s]=t
    assert sorted(dest)==list(range(r));return dest
def full_swaps(Q,fs,dest,k):
    now=Q[:];tokens=list(range(len(Q)));st={'moves':0,'max_tau':4}
    for j in sorted(range(len(Q)),key=lambda i:(-fs[i],i)):
        i=tokens.index(dest[j])
        if j==i:continue
        a,b=now[i],now[j];u=a|b
        assert b.bit_count()>=fs[i] and a.bit_count()>=fs[j]
        edits(now,i,u,st,fs,k,3,4);edits(now,j,u,st,fs,k,3,4)
        edits(now,i,b,st,fs,k,3,4);edits(now,j,a,st,fs,k,3,4)
        tokens[i],tokens[j]=tokens[j],tokens[i]
    assert tokens==dest and now==[Q[t] for t in dest];return now,st
def lower(E,T,fs,I,J,k):
    assert len(I&J)<=1 and tau([E[i] for i in I],k)>=3 and tau([T[i] for i in J],k)>=3
    R=E[:];st={'moves':0,'max_tau':4}
    for i in [*sorted(J-I),*sorted(J&I),*sorted(set(range(len(E)))-J)]:edits(R,i,T[i],st,fs,k)
    assert R==T and tau(R,k)==4
    return st
def compact(E,fs,k):
    R=E[:];H=cover_list(R,k,4)[0];st={'moves':0,'max_tau':4}
    for i,a in enumerate(E):
        bit=(a&H)&-(a&H);target=bit
        for p in choices(k,1):
            if p&a and target.bit_count()<fs[i]:target|=p
        edits(R,i,target,st,fs,k,4,4)
    return R,st
def trial(Q,fs,guard,k,grade=None,mode='graded',seed=1):
    rng=random.Random(seed);perm=list(range(k));rng.shuffle(perm)
    # source is a relabeled, compatible permutation of full hub, then optional safe expansion
    dest=assign(Q,fs,[],[]);E=relabel([Q[t] for t in dest],perm)
    for i in range(len(E)):
        for b in choices(k,1):
            if not E[i]&b:
                T=E[:];T[i]|=b
                if tau(T,k)==4:E=T;break
    E,prep=compact(E,fs,k)
    eligible=[i for i,f in enumerate(fs) if grade is None or f<=grade]
    if mode=='coupled':
        x=next(x for x in range(k) if any(E[i]&(1<<x) for i in eligible) and degrees(E,k)[x]>=2)
        O=[i for i,a in enumerate(E) if a&(1<<x)]
        Olo=[i for i in O if i in eligible]
        if len(Olo)>=2: group=Olo[:2]+[next(i for i in range(len(E)) if i not in Olo[:2] and (i in O or len(O)==2))]
        else:group=Olo+[next(i for i in eligible if i not in O),next(i for i in O if i not in Olo)]
    else:
        x=max(range(k),key=lambda x:sum(bool(E[i]&(1<<x)) for i in eligible))
        out=[i for i in eligible if E[i]&(1<<x)];assert len(out)>=len(guard)-1
        group=out[:len(guard)-1];group+=[next(i for i in eligible if i not in group)]
    I={i for i,a in enumerate(E) if not a&(1<<x)}
    dest=assign(Q,fs,guard,group);T,sw=full_swaps(Q,fs,dest,k);lo=lower(E,T,fs,I,set(group),k)
    return {'compaction_moves':prep['moves'],'swap_moves':sw['moves'],'lower_moves':lo['moves'],'lower_max_tau':lo['max_tau'],'overlap':len(I&set(group))}
def wide(b):return [((1<<(b+1))-1)^(1<<i) for i in range(b+1)]+[((1<<b)-1)<<(b+1),((1<<b)-1)<<(2*b+1)]
L=list(map(mk,['123','145','167','246','257','347','356']));R=[127^l for l in L]
def expand(R,t):return [sum(((1<<t)-1)<<(i*t) for i in range(8) if a&(1<<i)) for a in R]
def grouped():
    G=list(map(mk,['123','145','246','257','367']))
    groups=[(['126','127','167'],'345'),(['234','235','345'],'167'),(['156','256'],'347')]
    gd={mk(c) for c in ['123','126','127','156','147','167','234','246','247','235','256','257','345','347','356']}
    assert set(cover_list(G,7,3))==gd and tau(G,7)==3
    out=[]
    for n in [15,14]:
        gg=groups+([(['147','247'],'356')] if n==14 else [])
        seen=set();T=G[:]
        for cs,r in gg:
            rr=mk(r);T.append(rr)
            for c in cs:assert not (rr&mk(c));seen.add(mk(c))
        T += [127^c for c in sorted(gd-seen)]
        assert tau(T,7)==4 and len(T)==n and all(a&mk('1234') for a in T)
        out.append(T)
    return G,out
def main():
    z={}
    cases=[]
    for b in range(2,7):
        Q=wide(b);k=3*b+1;fs=[b if i%2==0 else b-1 for i in range(len(Q))]
        assert tau(Q,k)==4 and tau([Q[0],*Q[-2:]],k)==3
        cases.append([b,k,trial(Q,fs,[0,len(Q)-2,len(Q)-1],k)])
    z['X21_wide_access']=cases
    cases=[]
    for b in range(2,10):
        t=math.ceil(b/4);Q=expand(R,t)+[((1<<b)-1)<<(7*t)];k=7*t+b
        assert tau(Q,k)==4 and tau([*Q[:3],Q[-1]],k)==3
        cases.append([b,t,k])
    z['X21_small_modules']=cases
    E=list(map(mk,['2345','1345','1245','1235','1234','6789']))+[(1<<9)|(1<<10)|(1<<11)]
    assert tau(E,13)==4 and sum(a.bit_count() for a in E)==27 and max(degrees(E,13))==4
    z['X21_budget_control']={'S':27,'M':4,'D_max':2,'Dk_max':26}
    # weighted X22 B, actual missed colorful choices all floor-four subsets of ten labels
    blocks=[7,56,448];cs=[a|b|c for a in choices(10,1) if a&blocks[0] for b in choices(10,1) if b&blocks[1] for c in choices(10,1) if c&blocks[2]]
    counts=[sum(not a&c for c in cs) for a in choices(10,4)]
    assert len(cs)==27 and max(counts)==8
    z['X22_cube']={'blockers':len(counts),'choices':len(cs),'max_missed':max(counts),'three_bound':24}
    # placement masks for 7 slots all two-or-more capable and at least one outside low; isolate no-outside-low cases
    n=0;fail=0
    for Lm in range(128):
        if Lm.bit_count()<2:continue
        for O in range(128):
            if O.bit_count()<2:continue
            outside=[i for i in range(7) if O>>i&1]; low=[i for i in range(7) if Lm>>i&1]
            feasible=any(len({a,b,c})==3 and sum(not O>>i&1 for i in (a,b,c))<=1 for a,b in it.combinations(low,2) for c in range(7))
            if O&Lm:assert feasible;n+=1
            else: assert not feasible;fail+=1
    z['X22_mask_placement']={'positive':n,'no_capable_outside_rejected':fail}
    Q=[*wide(4)[:5],mk('678'),(1<<8)|(1<<9)|(1<<10)];fs=[4]*5+[3,3];assert tau(Q,11)==4
    # private high family on 6 labels, using independent core permutation; actual union stages keep full 3/4
    Q12=Q[:];E=Q12[:];E[:5]=[(a&~1)|(1<<11) if a&1 else a for a in E[:5]]
    assert tau(E,12)==tau(Q12,12)==4;st={'moves':0,'max_tau':4};now=E[:]
    for i in range(5):edits(now,i,now[i]|Q12[i],st,fs,12,3,4)
    for i in range(5):edits(now,i,Q12[i],st,fs,12,3,4)
    assert now==Q12
    z['X22_private_union']=st
    coupled=[]
    for lowcore in [1,2]:
        F=Q[:];F[0]=mk('234');floors=[3,4,4,4,4,3,3]
        if lowcore==2:F[1]=mk('345');floors[1]=3
        assert tau(F,11)==4
        x=2;O=[i for i,a in enumerate(F) if a&(1<<x)];I=set(range(7))-set(O)
        low=[i for i in O if floors[i]==3];assert len(low)==lowcore
        if lowcore==1:group=[low[0],5,next(i for i in O if floors[i]==4)]
        else:group=[*low,next(i for i in O if i not in low)]
        D=assign(Q,floors,[5,6,0],group);T,swap=full_swaps(Q,floors,D,11)
        lo=lower(F,T,floors,I,set(group),11)
        coupled.append({'outside_capable':lowcore,'overlap':len(I&set(group)),'swap_moves':swap['moves'],'lower_moves':lo['moves'],'lower_max_tau':lo['max_tau']})
    z['X22_coupled_paths']=coupled
    # X23 Fano complement module incl. blocks
    F=R+[l|128 for l in L];assert tau(F,8)==4 and tau(R,8)==3 and all(a&mk('1248') for a in F)
    z['X23_eight_module']={'triples':len(choices(8,3)), 'missed_by_at_least_one':sum(any(not a&h for a in F) for h in choices(8,3)), 'full_tau':4,'guard_tau':3}
    assert tau(expand(F,2),16)==4 and tau(expand(R,2),16)==3
    Q=wide(3)+[mk('12358')];fs=[3]*6+[5];assert tau(Q,10)==4
    z['X23_high_padding']={'S':23,'M':max(degrees(Q,10)),'grade_trials':[trial(Q,fs,[0,4,5],10,grade=3,seed=i) for i in range(4)]}
    G11=list(map(mk,['145','167','246','257','347','356']))
    Q13=G11+list(map(mk,['4567','236','234','135','1346','1256','127']))
    assert len(cover_list(G11,7,3))==11 and tau(Q13,7)==4
    z['X23_grouped']={'covers':len(cover_list(G11,7,3)), 'triples':sum(a.bit_count()==3 for a in Q13)}
    # X24 equality pair partition: two size-4 blocks must meet once; their difference gives incompatible vertex partner parity
    fours=choices(7,4);three=choices(7,3);poss=0
    for b,c in it.combinations(fours,2):
        if (b&c).bit_count()!=1:continue
        poss+=1
        for v in choices(7,1):
            if bool(b&v)^bool(c&v):assert all(3+2*j!=6 for j in range(4))
    z['X24_pair_partition']={'four_block_pairs':math.comb(len(fours),2),'single_intersection_candidates':poss,'feasible_pair_partitions':0,'capacity':21,'high_incidence_required':24,'high_incidence_available':20}
    Q=list(map(mk,['123','124','134','234','567','568','578','678','1235']))
    assert tau(Q,8)==4 and sum(a.bit_count() for a in Q)==28
    z['X24_mixed_control']={'tau':4,'degrees':degrees(Q,8),'S':28}
    # X25 4-triple guard exhaustion (monotonic restriction also rules out larger roots)
    pair=choices(7,2);ct=0
    for g in it.combinations_with_replacement(three,4):
        assert any(all(a&h for a in g) for h in pair);ct+=1
    G,Qs=grouped();z['X25_minimum_guard']={'four_triple_multisets':ct,'three_covers':[''.join(str(i+1) for i in range(7) if h&(1<<i)) for h in cover_list(G,7,3)]}
    cases=[]
    for Q in Qs:
        fs=[a.bit_count() for a in Q];assert len(Q) in [14,15]
        cases.append({'r':len(Q),'small':fs.count(3),'S':sum(fs),'trials':[trial(Q,fs,list(range(5)),7,grade=3,seed=i) for i in range(8)]})
    z['X25_full_hubs']=cases
    z['scope']='New bounded diagnostics: exact witnesses, covers, original-floor compaction, compatible full swaps and LOWER paths only; inherited A/M/O1/F/J/AE/X15 full implementations and campaigns not rerun. Lower paths may exceed four.'
    print(json.dumps(z,sort_keys=True,indent=2))
if __name__=='__main__':main()
