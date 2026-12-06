"""Exact (fractions.Fraction, standard library only) verifier for Qv60 dual certificates.

LP (maximise off-core weight), variables x_T for all C(k,3) triples T of {0..k-1}:
    maximise  sum_{T not in core} x_T
    s.t.      for every pair p: sum_{T>=p} x_T = w_p   (w_p = pair count of the core)
              for every quartet q: sum_{T<=q} x_T >= 1  (guard)       [omitted if guard=False]
              0 <= x_T <= 1
Certificate (lam free on pairs, mu >= 0 on quartets, nu >= 0 on triples) is valid iff for every T
    sum_{p<=T} lam_p - sum_{q>=T} mu_q + nu_T >= c_T      (c_T = 1 off core, 0 on core)
and then, for every feasible x (weak duality),  objective <= B := sum_p lam_p w_p - sum_q mu_q + sum_T nu_T.
With the core itself exactly feasible (checked here) and B == 0, the maximum equals 0 exactly.
"""
import json, itertools
from fractions import Fraction as F
C = itertools.combinations

def core_of(sizes):
    groups=[];s=0
    for n in sizes: groups.append(list(range(s,s+n))); s+=n
    core={frozenset(e) for g in groups for e in C(g,3)}
    for j in range(3):
        for e in C(groups[j],2):
            for z in groups[(j+1)%3]: core.add(frozenset((*e,z)))
    return core

def setup(sizes):
    k=sum(sizes); core=core_of(sizes)
    T=[frozenset(t) for t in C(range(k),3)]
    P=[frozenset(p) for p in C(range(k),2)]
    Q=[frozenset(q) for q in C(range(k),4)]
    w={p:sum(1 for t in core if p<=t) for p in P}
    return k,core,T,P,Q,w

def check_core_feasible(sizes, guard=True, w_override=None):
    k,core,T,P,Q,w=setup(sizes)
    if w_override: w=w_override
    x={t:(1 if t in core else 0) for t in T}
    if any(sum(x[t] for t in T if p<=t)!=w[p] for p in P): return False
    if guard and any(sum(x[t] for t in T if t<=q)<1 for q in Q): return False
    return True

def check_cert(cert, guard=True, w_override=None):
    """Return dict(ok, bound, reasons). Pure Fraction arithmetic."""
    sizes=tuple(cert['sizes']); k,core,T,P,Q,w=setup(sizes)
    if w_override: w=w_override
    pk=lambda s:",".join(map(str,sorted(s)))
    lam={p:F(cert['lambda'].get(pk(p),'0')) for p in P}
    mu={q:F(cert['mu'].get(pk(q),'0')) for q in Q} if guard else {q:F(0) for q in Q}
    nu={t:F(cert['nu'].get(pk(t),'0')) for t in T}
    reasons=[]
    if any(v<0 for v in mu.values()): reasons.append('mu<0')
    if any(v<0 for v in nu.values()): reasons.append('nu<0')
    for t in T:
        lhs=sum(lam[p] for p in P if p<=t)-sum(mu[q] for q in Q if t<=q)+nu[t]
        if lhs<(1 if t not in core else 0):
            reasons.append('dual-infeasible at triple '+pk(t)); break
    B=sum(lam[p]*w[p] for p in P)-sum(mu.values())+sum(nu.values())
    if B>0: reasons.append('bound>0')
    return dict(ok=not reasons,bound=B,reasons=reasons)

if __name__=="__main__":
    import sys,copy
    certs=json.load(open('exact_certificates.json'))
    allok=True; report={}
    for key,cert in certs.items():
        s=tuple(cert['sizes']); r=check_cert(cert)
        cf=check_core_feasible(s)
        k_,core_,T_,P_,Q_,w_=setup(s)
        sum_ok=(sum(w_.values())==3*len(core_))   # sum of pair equalities: 3*sum_T x_T = 3|core|, so sum_T x_T=|core|
        ok=r['ok'] and cf and r['bound']==0 and sum_ok
        allok&=ok
        report[key]=dict(exact_dual_bound=str(r['bound']),pair_sum_equals_3core=sum_ok,core_feasible=cf,reasons=r['reasons'],certified_max_equals_0=ok,
                         n_lambda=len(cert['lambda']),n_mu=len(cert['mu']),n_nu=len(cert['nu']))
        print(key,'bound',r['bound'],'core_feasible',cf,'->','CERTIFIED max=0 exactly' if ok else 'REJECT '+str(r['reasons']),flush=True)
    # mutation controls
    mut={}
    for key,cert in certs.items():
        s=tuple(cert['sizes'])
        # M1: drop guard from the constraint set (mu forced to 0): certificate must be rejected
        m1=check_cert(cert,guard=False)
        # M2: perturb one mu entry downwards by 1 (exact) ; if it has none, perturb a lambda
        c2=copy.deepcopy(cert); kk=next(iter(c2['mu'])) ; c2['mu'][kk]=str(F(c2['mu'][kk])-1)
        m2=check_cert(c2)
        # M3: perturb one pair count w by +1 (wrong data)
        k,core,T,P,Q,w=setup(s); w2=dict(w); w2[P[0]]+=1
        m3=check_cert(cert,w_override=w2)
        m3['core_feasible']=check_core_feasible(s,w_override=w2)   # 'max=0' claim also needs the core (or any point) feasible
        # M4: drop the guard from the problem AND check that the pair-only core-complement feasible integer witness exists is
        #     shown elsewhere (c.py MILP); here: reject
        mut[key]=dict(drop_guard_rejected=not m1['ok'],drop_guard_reasons=m1['reasons'],
                      perturb_mu_rejected=not m2['ok'],perturb_mu_reasons=m2['reasons'],
                      perturb_w_rejected=not (m3['ok'] and m3['bound']==0 and m3['core_feasible']),perturb_w_core_feasible=m3['core_feasible'],perturb_w_bound=str(m3['bound']))
        print(key,'mutations rejected:',mut[key]['drop_guard_rejected'],mut[key]['perturb_mu_rejected'],mut[key]['perturb_w_rejected'])
    allmut=all(v['drop_guard_rejected'] and v['perturb_mu_rejected'] and v['perturb_w_rejected'] for v in mut.values())
    # equal-width control: no certificate with bound 0 can exist since an exact feasible point with off-core weight>0 exists.
    # Exact witness: the Z2 reversal of the cyclic core (within-group triples kept, cyclic pairs reversed), checked exactly.
    eq={}
    for s in [(2,2,2),(3,3,3)]:
        k,core,T,P,Q,w=setup(s)
        groups=[];a=0
        for n in s: groups.append(list(range(a,a+n))); a+=n
        rev={frozenset(e) for g in groups for e in C(g,3)}
        for j in range(3):
            for e in C(groups[j],2):
                for z in groups[(j-1)%3]: rev.add(frozenset((*e,z)))
        x={t:(1 if t in rev else 0) for t in T}
        pair_ok=all(sum(x[t] for t in T if p<=t)==w[p] for p in P)
        guard_ok=all(sum(x[t] for t in T if t<=q)>=1 for q in Q)
        off=sum(1 for t in rev if t not in core)
        eq[str(s)]=dict(pair_counts_exact=pair_ok,guard_ok=guard_ok,offcore_weight=off)
        print('equal-width exact witness',s,eq[str(s)])
    summary=dict(all_7_certified=allok and len(certs)==7,all_mutations_rejected=allmut,per_width=report,mutation=mut,equal_width_witness=eq)
    json.dump(summary,open('exact_verify_report.json','w'),indent=1,sort_keys=True)
    print('ALL 7 CERTIFIED:',summary['all_7_certified'],'ALL MUTATIONS REJECTED:',allmut)
