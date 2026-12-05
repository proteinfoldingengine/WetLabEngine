"""Independent verifier: recover exact births by reverse pullback; no producer imports."""
import copy, itertools, json, sys
N='Q R A AX AY B BX BY C T U UX UY V VX VY S SX SY'.split()
P=(0,5,6,1,2,3,4,7)
CH={'Q':'R T S','R':'A B C','A':'AX AY','B':'BX BY','T':'U V',
    'U':'UX UY','V':'VX VY','S':'SX SY'}
CH={p:s.split() for p,s in CH.items()}
PA={c:p for p,row in CH.items() for c in row}
SUR={'Q','R','T','S'}
GOAL=dict(Q=P,R=(0,5,6),A=(0,5),AX=(0,),AY=(5,),B=(0,6),BX=(0,),BY=(6,),C=(5,),
          T=(0,5,6,1),U=(0,5),UX=(0,),UY=(5,),V=(6,1),VX=(6,),VY=(1,),
          S=(1,),SX=(1,),SY=(1,))

def need(ok,reason):
    if not ok:
        raise ValueError(reason)

def decode(frame):
    need(len(frame)==8 and all(type(b) is int and 0<=b<2**19 for b in frame),'bad bitmap')
    return {(n,l) for i,n in enumerate(N) for l,b in zip(P,frame) if (b // (2**i)) % 2}

def expected(high):
    rows={'Q':P,'R':tuple(range(5)),'A':tuple(range(4)),'AX':(0,2),'AY':(3,),
          'B':tuple(range(4)),'BX':(1,2) if high else (2,),'BY':(3,),'C':(4,),
          'T':(0,5,6,7),'U':(0,5),'UX':(0,),'UY':(5,),
          'V':(6,7),'VX':(6,),'VY':(7,),'S':(1,7),
          'SX':(7,) if high else (1,7),'SY':(1,7)}
    return {(n,l) for n,ls in rows.items() for l in ls}

def rank(state,sites):
    for k in range(1,len(sites)+1):
        if any(all(any((v,l) in state for l in K) for v in sites)
               for K in itertools.combinations(P,k)):
            return k
    return None

def pull(moves,frames,when,site,role):
    if (site,role) not in frames[when]:
        return []
    demand={site}
    for v,l,add in reversed(moves[:when]):
        if l != role:
            continue
        if add:
            demand.discard(v)
        elif PA[v] in demand:
            demand.add(v)
    return [n for n in N if n in demand and (n,role) in frames[0]]

def check_one(row,high):
    states=list(map(decode,row['frames']))
    need(states[0]==expected(high),'initial provenance substitution')
    need(states[-1]=={(n,l) for n,ls in GOAL.items() for l in ls},'noncanonical result')
    ranks=[2,2,2,2,2,2,2,1]
    for s in states:
        need(all((PA[n],l) in s for n,l in s if n!='Q'),'broken ancestry')
        need([rank(s,CH[n]) for n in CH]==ranks,'rank violation')
    moves=[]
    for a,b in zip(states,states[1:]):
        d=a^b
        need(len(d)==1,'duplicate or omitted primitive frame')
        n,l=next(iter(d))
        need(n!='Q','changed fixed root')
        moves.append((n,l,(n,l) in b))
    need(len(moves)==row['steps']==(44 if high else 42),'incomplete frame identity')
    need(row['totals']==[sum((n,l) in states[0] for n in N) for l in P],'false global totals')
    need(row['ranks']==ranks and row['peaks']==[0,0,0],'false rank/peak report')
    # Certificate binds each cut to the unique actual membership loss at that site/role.
    for n,idx in [('B',16 if high else 15),('R',32 if high else 30)]:
        vals=[j+1 for j,m in enumerate(moves) if m==(n,1,False)]
        need(vals==[idx],'cut not corresponding to exact loss')
        cp=row['cuts'][n]
        need(cp['step']==idx and cp['receiver']==PA[n],'false event binding')
        need(cp['packet']==pull(moves,states,idx-1,n,1),'false packet provenance')
        prior={str(l):pull(moves,states,idx-1,PA[n],l) for l in P}
        need(cp['prior']==prior,'false receiver prior')
        for offset,key in ((-1,'surface_before'),(0,'surface_after')):
            need(decode(cp[key])=={(s,l) for s,l in states[idx+offset] if s in SUR},'false surface')
    q={str(l):pull(moves,states,len(moves),'Q',l) for l in P}
    s={n:pull(moves,states,len(moves),n,1) for n in ['S','SX','SY']}
    need(row['Q']==q and row['S_home']==s,'false final custody')
    after=16 if high else 15
    need(row['suffix_from_first_cut']==[list(m) for m in moves[after-1:]],'false suffix')
    return q,s,moves[after-1:]

def verify(a,b):
    qa,sa,ma=check_one(a,True)
    qb,sb,mb=check_one(b,False)
    need(a['totals']==b['totals'] and a['frames'][-1]==b['frames'][-1],'nonmatched controls')
    for n,expected_p in [('B',(['B','BX'],['B'])),('R',(['R','A','B','BX'],['R','A','B']))]:
        u,v=a['cuts'][n],b['cuts'][n]
        need(all(u[k]==v[k] for k in ('prior','surface_before','surface_after')),'unmatched receivers')
        need((u['packet'],v['packet'])==expected_p,'incorrect source contrast')
    need(set(qa['1'])^set(qb['1'])=={'BX'} and sa['SX']==[] and sb['SX']==['SX'],'wrong compensation')
    need(all(qa[str(l)]==qb[str(l)] for l in P if l!=1),'uncontrolled change')
    need((sum(map(len,qa.values())),sum(map(len,qb.values())))==(30,29),'wrong scalar totals')
    need(ma.count(('SX',1,True))==1 and [m for m in ma if m!=('SX',1,True)]==mb,'altered matched edit word')

def run(data):
    verify(*data)
    mutations={
      'copied extra original at an onward cut':lambda a,b:a['cuts']['R']['packet'].append('BX'),
      'reset the incoming provenance to relay owner':lambda a,b:a['cuts']['R']['packet'].__setitem__(-1,'R'),
      'substitute same-size packet from wrong origin':lambda a,b:a['cuts']['R']['packet'].__setitem__(-1,'SX'),
      'replace one receiver prior by branch-local copy':lambda a,b:a['cuts']['B']['prior']['1'].append('BX'),
      'erase the compensating receipt':lambda a,b:b['S_home'].__setitem__('SX',[]),
      'use the other valid native transcript':lambda a,b:a.__setitem__('frames',b['frames']),
      'duplicate a frame within the claimed active relay':lambda a,b:a['frames'].insert(16,a['frames'][16]),
      'rebind second cut to a later edit':lambda a,b:a['cuts']['R'].__setitem__('step',33)
    }
    for label,edit in mutations.items():
        a,b=copy.deepcopy(data)
        edit(a,b)
        try:
            verify(a,b)
        except ValueError as e:
            print('REJECT',label,':',e)
        else:
            raise RuntimeError('failed to reject: '+label)
    print('PASS: complete paired paths, rank and canonical tables, exact reverse birth custody, and eight rejecting controls')

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as f:
        run(json.load(f))
