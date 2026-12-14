"""Trace the terminal path on the original loss-pointer/carrier pair."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m = run.m
P,Q = m.p0,m.eye-m.p0
H = m.p2 @ m.p1 @ P
lift = lambda op: np.kron(m.eye,op)
prob = lambda eff,state: float(np.trace(eff @ state).real)
U = run.unitary
pass_gate = lift(P)
effective = U.conj().T @ pass_gate @ U
goals = (m.p1,m.p2,P)
target = sum(np.kron(m.proj(e),goal) for e,goal in zip(m.eye,goals))
errors=[]
def check(a,b):
    error=float(np.linalg.norm(a-b))
    assert error<1e-10,error
    errors.append(error)

for mixer in (m.routes['archived'],U):
    check(mixer.conj().T @ pass_gate @ mixer,target)
for i,goal in enumerate(goals):
    embedding=np.kron(m.eye[:,i:i+1],m.eye)
    check(embedding.conj().T @ effective @ embedding,goal)

data={}
for name,source in run.conditions.items():
    incoming=m.act(U,source)
    terminal=m.act(lift(H),incoming)
    pieces=[m.act(lift(k),incoming) for k in m.legs]
    split=pieces[3]+pieces[4]
    weight=float(np.trace(terminal).real)
    check(np.trace(split),weight)
    # Other paths survive identically, and the first K2 hit is stopped.
    common=pieces[0]+pieces[1]
    extra=prob(effective,terminal-split)
    check(prob(pass_gate,terminal-split),0)
    check(prob(pass_gate,m.act(U,common+terminal))-prob(pass_gate,m.act(U,common+split)),extra)
    check(common+split,sum(pieces[i] for i in (0,1,3,4)))
    hit=lift(m.legs[2].conj().T @ m.legs[2])
    sector=[prob(np.kron(m.proj(e),goal),terminal-split) for e,goal in zip(m.eye,goals)]
    check(sum(sector),extra)
    data[name]=dict(terminal_weight=weight,pass_coherent=prob(effective,terminal),
       pass_pooled=prob(effective,split),difference_per_input=extra,
       sector_contributions=sector,second_K2_difference=prob(hit,m.act(U,terminal-split)))

    diff=terminal-split
    clicks=[]
    for step in range(6):
        joint=m.act(U,diff)
        clicks.append(prob(hit,joint))
        diff=sum(m.act(lift(m.legs[i]),joint) for i in (0,1,3,4))
    def native_hits(rho):
        mass=float(np.trace(rho).real)
        return mass*np.array(run.rounds(rho/mass,"repeat",6))
    omitted=native_hits(common+terminal)
    pooled=native_hits(common+split)
    check(omitted-pooled,clicks)
    check(pooled,run.rounds(source,"repeat",7)[1:])
    data[name]['subsequent_first_hit_differences']=clicks
    data[name]['round_three_first_hit']=[float(omitted[1]),float(pooled[1])]
check(data['opening_focus']['difference_per_input'],-1/330)
check(data['quiet_perp']['pass_coherent']/data['quiet_perp']['terminal_weight'],1)
check(data['quiet_perp']['pass_pooled']/data['quiet_perp']['terminal_weight'],.5)
check(data['quiet_perp']['sector_contributions'][0],5/688)
check(U.conj().T @ hit @ U @ pass_gate,pass_gate @ U.conj().T @ hit @ U)
assert data['quiet_in_plane']['subsequent_first_hit_differences'][1]>.001
print(json.dumps(dict(actual_inputs=data,checks=len(errors),max_residual=max(errors)),indent=2))
