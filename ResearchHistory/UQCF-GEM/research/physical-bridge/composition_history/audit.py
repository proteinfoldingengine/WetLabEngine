"""Actual v16.25 producer/verifier; compare endpoint certificates to ordered one-edit histories."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import copy, hashlib, json
import engine25 as E
import verify25 as V
PINS={'engine25.py':'e9c576a2590c8e16812f1b3fa0436111e3648f1c','verify25.py':'bbb47439b66d7a1af5f099858d0cc968c234a057'}
for n,sha in PINS.items():
    b=Path(__file__).with_name(n).read_bytes();assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==sha

def masks(z):return [sum(1<<c for c in y) for y in z]
def views(p,z):return tuple(tuple(c for c in range(len(p)) if m>>c&1) for m in z)
def profile(p,z):
    ans=[]
    for v in range(len(p)):
        ch={i for i,x in enumerate(p) if x==v}
        ans.append(min((len(H) for k in range(1,len(z)+1) for H in combinations(z,k) if ch<=set().union(*map(set,H))),default=0) if ch else 0)
    return ans

def legal(p,z):
    return [(s,c) for s,y in enumerate(z) for c in y if c and not any(p[x]==c for x in y) and sum(c in w for w in z)>1]
def drop(p,z,e):
    assert e in legal(p,z);s,c=e;return tuple(tuple(x for x in y if i!=s or x!=c) for i,y in enumerate(z))
def cert(p,z,w):
    d=E.certify_refinement(p,z,w);V.verify_case(d);return d

def endpoint_mid(d):
    return tuple(tuple(next(r['mid'] for r in d['composition'] if r['view']==i)) for i in range(len(d['before'])))

def audit_pair(p,z,a,b,C,detail=False):
    x=drop(p,z,a);y=drop(p,z,b);w=drop(p,x,b);assert w==drop(p,y,a)
    # Four genuine one-incidence mathematical refinements, each verified by original v16.25 verifier.
    first_a=cert(p,z,x);first_b=cert(p,z,y);second_b=cert(p,x,w);second_a=cert(p,y,w)
    assert endpoint_mid(first_a)==x and endpoint_mid(first_b)==y
    assert endpoint_mid(second_b)==w and endpoint_mid(second_a)==w
    ca=cert(p,z,w);cb=cert(p,z,w);assert ca==cb
    C['endpoint_certificates_verified']+=2;C['one_step_certificates_verified']+=4;C['squares']+=1
    m=endpoint_mid(ca);qa,qx,qy,qw=map(lambda f:profile(p,f),(z,x,y,w))
    ta=(qx[p[a[1]]]>qa[p[a[1]]],qw[p[b[1]]]>qx[p[b[1]]]);tb=(qy[p[b[1]]]>qa[p[b[1]]],qw[p[a[1]]]>qy[p[a[1]]])
    if {a:ta[0],b:ta[1]}!={b:tb[0],a:tb[1]}:C['different_local_trigger_attribution']+=1
    if max([1]+qa)==max([1]+qw) and {a:ta[0],b:ta[1]}!={b:tb[0],a:tb[1]}:C['masked_different_trigger_attribution']+=1
    if a[0]==b[0]:
        C['same_view_squares']+=1;assert m in (x,y);C['stock_mid_matches_exactly_one_history']+=1
    else:
        C['different_view_squares']+=1;assert m==w;C['stock_mid_skips_both_actual_first_steps']+=1
    # The actual first step can replace every midpoint, without changing direct/staged values.
    for actual in (x,y):
        d=copy.deepcopy(ca)
        for r in d['composition']:r['mid']=list(actual[r['view']])
        V.verify_case(d);C['actual_midpoint_substitutions_accepted']+=1
    # Per-basis inconsistent midpoints: two different actual global prefixes mixed within one view.
    # Pick the changed view of a; its root basis uses x, all other basis rows use y.
    s=a[0];d=copy.deepcopy(ca)
    for r in d['composition']:
        r['mid']=list(x[r['view']] if r['view']==s and r['basis']==0 else y[r['view']])
    assert len({tuple(r['mid']) for r in d['composition'] if r['view']==s})==2
    V.verify_case(d);C['inconsistent_per_basis_midpoints_accepted']+=1
    if detail:
        # Invalid midpoint and grade controls, rejected by original verifier.
        for change in ('invalid_mid','wrong_direct'):
            bad=copy.deepcopy(ca)
            if change=='invalid_mid':bad['composition'][0]['mid']=[]
            else:bad['composition'][0]['direct'][0]='999'
            try:V.verify_case(bad)
            except ValueError:C['invalid_controls_rejected']+=1
            else:raise AssertionError(change)
        return dict(parents=p,start=masks(z),orders=[list(a),list(b)],intermediates=[masks(x),masks(y)],end=masks(w),stock_mid=masks(m),profiles=[qa,qx,qy,qw],triggers=[ta,tb],basis_mids=[{'view':r['view'],'basis':r['basis'],'mid':r['mid']} for r in d['composition']],endpoint_certificate=ca)

def main():
    total=Counter();domains=[]
    for p,k in [((-1,0,0,0),3),((-1,0,0,2),3),((-1,0,0,0,2),2)]:
        C=Counter();L=E.legal_subviews(p,tuple(range(len(p))))
        for z in product(L,repeat=k):
            if set().union(*map(set,z))!=set(range(len(p))):continue
            C['initial_states']+=1
            for a,b in combinations(legal(p,z),2):
                x=drop(p,z,a);y=drop(p,z,b)
                if b not in legal(p,x) or a not in legal(p,y):continue
                audit_pair(p,z,a,b,C)
        total.update(C);domains.append(dict(parents=p,views=k,counts=dict(C)))
    # The latest agent's masked common-prestate two-order identity collision.
    p=(-1,0,0,0,2,0,5,5);z=views(p,(111,183));C=Counter()
    witness=audit_pair(p,z,(0,1),(0,2),C,True)
    assert witness['intermediates']==[[109,183],[107,183]] and witness['end']==[105,183]
    assert witness['triggers']==[(True,False),(True,False)]
    # Preserve the original fixed active/quiet, separately: single-step composition records retain the different fine endpoints.
    p0=(-1,0,0,0,1,1);a=views(p0,(1,23,47));b=views(p0,(5,23,43));x=drop(p0,a,(2,2));y=drop(p0,b,(0,2));assert x==y
    da=cert(p0,a,x);db=cert(p0,b,y);assert da!=db and endpoint_mid(da)==endpoint_mid(db)==x
    fixed=dict(active=masks(a),quiet=masks(b),after=masks(x),profiles=[profile(p0,a),profile(p0,b),profile(p0,x)],certificates_differ=da!=db,global_strict=[da['strict'],db['strict']])
    return dict(pins=PINS,counts=dict(total),domains=domains,masked_witness=witness,masked_witness_counts=dict(C),fixed_controls=fixed,scope='Unchanged v16.25 producer and independent original verifier executed; one-incidence legal steps and local trigger attribution reconstructed separately, not stock v16.26 atomic/receipt verifier. Endpoint certificate is not a live event record or receiver operation.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),sort_keys=True,indent=2))
