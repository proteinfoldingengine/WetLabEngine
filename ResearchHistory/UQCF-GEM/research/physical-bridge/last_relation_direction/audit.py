"""Diagnostic reuse of the actual last ray after balanced commuting weak histories.
No recurrence or event selection derived: the adapter supplies all words and reuse.
"""
import hashlib
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
import numpy as np
import weak_ray as W

raw=Path(__file__).with_name('weak_ray.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
counts=Counter(); maxerr=0.; focus={}
def close(a,b):
    global maxerr
    err=float(np.linalg.norm(np.asarray(a)-np.asarray(b)))
    maxerr=max(err,maxerr); assert err<1e-10,err

def trd(a,b): return float(np.abs(np.linalg.eigvalsh(a-b)).sum()/2)

def run_word(rho, rays, w, eta):
    z=1.; K=np.eye(rho.shape[0],dtype=complex); x=rho.copy(); last=None
    for j in w:
        last,x=W.branch_update(x,rays[j],eta); counts['stock_branch_calls']+=1
        z*=last; K=W.kraus(rays[j],eta)@K
    return z,last,x,K

rng=np.random.default_rng(332)
for d in range(2,7):
  for frame in range(4):
    U=np.eye(d) if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    R=[W.projector(U[:,j]) for j in range(d)]
    for m in range(2,d+1):
      P=sum(R[:m]); I=np.eye(d); rho=I/d
      for k in (1,2,3):
        for eta in (.2,.5,.8):
          A=1+(d-1)*eta; B=1-eta; u=(A/B)**k; alpha=u/(m*u+d-m)
          target=alpha*P+(I-P)/(m*u+d-m)
          z=1/(alpha/A+(1-alpha)/B); zz=B+(A-B)*alpha
          delta=(A-B)*alpha/zz
          records=[]; outputs=[]; reads=[]
          for j in range(m):
            # Same multiset and same initial event 0 for all k>=2; last j varies.
            w=[i for i in range(m) for _ in range(k)]
            w.remove(j); w.append(j)
            if k>=2: assert w[0]==0
            rec=run_word(rho,R,w,eta); records.append(rec); counts['selected_histories']+=1
            wt,last,x,K=rec
            close(x,target); close(last,z)
            # Diagnostic only: supply the actual last projector as another outcome.
            z2,y=W.branch_update(x,R[j],eta); counts['stock_branch_calls']+=1
            close(z2,zz); close(y,(B*target+(A-B)*alpha*R[j])/zz)
            outputs.append(y)
            # Identical common reader (shared first ray for k>=2).
            zr,_=W.branch_update(y,R[0],eta); counts['stock_branch_calls']+=1
            reads.append(zr)
          for i,j in combinations(range(m),2):
            for a,b in zip(records[i],records[j]): close(a,b)
            close(trd(outputs[i],outputs[j]),delta); counts['matched_pairs']+=1
            if i==0: close(reads[i]-reads[j],(A-B)*delta)
            else: close(reads[i],reads[j])
            counts['common_reader_pairs']+=1
          center=sum(outputs)/m
          for y in outputs: close(trd(y,center),delta*(1-1/m)); counts['center_attainment_checks']+=1
          # Same supplied future ray, including a nonorthogonal one: complete equality.
          Q=W.projector(U@(np.ones(d)/np.sqrt(d)))
          zc,xc=W.branch_update(records[0][2],Q,eta); counts['stock_branch_calls']+=1
          for rec in records[1:]:
            za,xa=W.branch_update(rec[2],Q,eta); counts['stock_branch_calls']+=1
            close(za,zc); close(xa,xc); counts['common_future_controls']+=1
          if d==3 and frame==0 and m==2 and k==2 and eta==.5:
            focus=dict(words=['0110','0011'],initial_total_density=records[0][0],last_density=z,
                initial_state=target.diagonal().real.tolist(),alpha=alpha,repeat_density=zz,
                repeat_outputs=[a.diagonal().real.tolist() for a in outputs],trace_distance=delta,
                minimax_radius=delta/2,common_reader_densities=reads,common_reader_gap=reads[0]-reads[1])
print(json.dumps(dict(counts=counts,focus=focus,max_residual=maxerr,source_blob='1fb8d150a2e1373a094346dcceb8886e7b37ae65',scope='Supplied selected orthogonal words, last-ray reuse, and common read; no native invocation, new physical event, or record custody derived.'),indent=2,sort_keys=True))
