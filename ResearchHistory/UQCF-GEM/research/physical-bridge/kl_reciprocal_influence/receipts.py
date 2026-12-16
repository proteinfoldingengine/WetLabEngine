"""Count deletion footprints from the actual factor/atomic functions.
The selected terminal is a probe argument, never a generated destination.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
with redirect_stdout(StringIO()):
    tests = runpy.run_path(str(Path(__file__).with_name("leaves.py")))
S, lift, L, legal, same, base = (tests[k] for k in ("S","lift","L","legal","same","base"))
stock = base["stock"]
atomic, rows = stock["a"], stock["rows"]
parents = (-1,0,0)
pairs = []
for s in S:
    for t in stock["T"]:
        if t not in legal[s]:
            continue
        receipt = atomic.factor(parents,rows(s),rows(t))
        trace = receipt["steps"]
        for step in trace:
            assert step == atomic.atomic(parents,step["before"],step["index"],step["leaf"])
        removed = tuple(sorted(d["leaf"] for d in trace))
        assert removed == tuple(i+1 for i,x in enumerate(s) if x==3)
        flag = 2*int(1 in removed) + int(2 in removed)
        col = L.reshape(9,4,9)[S.index(t),:,S.index(s)]
        same(col,np.eye(4)[flag]*2**(-len(removed)/2))
        pairs.append((s,t,flag))
assert len(pairs) == 16
print("16 legal input-terminal pairs. Positive four-flag amplitudes use the recorded leaf set exactly.")
print("Total withdrawals replayed:",sum(int(f).bit_count() for s,t,f in pairs))
for t in stock["T"]:
    labels = {f:s for s,q,f in pairs if q == t}
    assert set(labels) == set(range(4))
    print(t,"source by flags 00,01,10,11:",[labels[f] for f in range(4)])
    for sign in (1,-1):
        M = lift(2**-.5,sign*2**-.5).reshape(9,3,9)
        vecs = np.array([M[S.index(t),:,S.index(labels[f])] for f in range(4)])
        probs = np.sum(abs(vecs)**2,axis=1)
        same(probs,np.array([1,.5,.5,.25]))
        assert np.linalg.matrix_rank(vecs)==3
        conditional = vecs/np.sqrt(probs[:,None])
        same(abs(conditional@conditional.T),np.array([[1,0,0,0],[0,1,0,2**-.5],[0,0,1,2**-.5],[0,2**-.5,2**-.5,1]]))
        # Decode each singleton and blank perfectly. Never guess both.
        effects = abs(conditional[:3]@conditional.T)**2
        same(np.sum(effects,axis=0),1)
        correct = np.r_[np.diag(effects[:,:3]),0.]
        same(correct.mean(),.75)
        same(correct@probs/probs.sum(),8/9)
print("Both balanced stock lifts, each terminal: rank 3, same absolute Gram matrix.")
print("Sharp optimum for tag readout given the terminal: uniform footprints 3/4, uniform charts 8/9.")
print("Four flags: exact 4/4 for every terminal. Software fields alone do not assert physical storage.")
print("PASS")
