"""Recount the archived 02 and 03 lemma checks in the occupied subspace.
Pass the path to kl_chart_model_tests_2026-12 at commit 66a31a33.
The full zero rows omitted from both codewords contribute zero to every block.
"""
from contextlib import redirect_stdout, chdir
from pathlib import Path
from tempfile import TemporaryDirectory
import ast
import hashlib
import io
import json
import shutil
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")
root = Path(sys.argv[1]).resolve()
paths = [root/"02_noncommuting_readout", root/"03_multichart_search"]
def read(p,d):
    data=p.read_bytes()
    assert hashlib.sha256(data).hexdigest()==d, p
    return data.decode()

def trimmed(code,dims,S):
    axes=list(S)+[i for i in range(len(dims)) if i not in S]
    h=int(np.prod([dims[i] for i in S]))
    mats=[v.reshape(dims).transpose(axes).reshape(h,-1) for v in code]
    occupied=np.logical_or.reduce([m.any(axis=1) for m in mats])
    mats=[m[occupied] for m in mats]
    return {(i,j):a@b.conj().T for i,a in enumerate(mats) for j,b in enumerate(mats)}

for folder in paths:
    read(folder/'kl_checker.py','f4086349607450b0800f6af83b89cf5b4ad4fca3d45d409f0d3c1c5d90c5309b')
f,g=paths
v=read(f/'lemma_validation.py','e3df24d276f1860560fb62ce2b6b4d062b99d13e4494ea608b1ca56ad46cfec7')
vo=read(f/'lemma_validation.out.json','62fea82011de7a06a842a0fabc0eb345c4cf784ca82c55f9c450ff0067ad6931')
mu=read(g/'lemma_mu_validation.py','2e7948f1cb46e2a28f63e0bebcc6c610d3810d18bf7f81ac6a69e1903e0ae382')
arch=read(g/'lemma_mu_validation.out.json','9b10654b4d0f9a16776bb83c12ac25e785531ced769783912f60757a7a13ba13')
log=read(g/'lemma_mu_validation.log','c3a37fc606c247bc52b827bcfdaec8a8eb2ae24889dba0d083142c859f4e687a')
read(g/'kl_criterion.py','37fe490011cd7734c8dc93ed04a0184b750d2600b2dcf7018a75d1ca63796386')
def checkpoints(text):
    return [(int(l.split()[0]),ast.literal_eval(l[l.index('{'):l.rindex('}')+1]))
            for l in text.splitlines() if '{' in l]
with TemporaryDirectory() as tmp, chdir(tmp):
    for name in ['kl_checker.py','kl_criterion.py']:
        shutil.copyfile(g/name,name)
    sys.path.insert(0,tmp)
    import kl_checker
    # Check against direct, uncompressed traces on the 3-bit basis,
    # including a case where the two occupied row sets are disjoint.
    from itertools import combinations
    for i,j in combinations(range(8),2):
        pair=[np.eye(8)[i],np.eye(8)[j]]
        for S in ([0],[1],[2],[0,2],[0,1,2]):
            A=kl_checker.reduced_blocks(pair,[2]*3,S)
            B=trimmed(pair,[2]*3,S)
            rows=(A[0,0]+A[1,1]).diagonal()!=0
            assert all(np.array_equal(A[key][rows][:,rows],B[key]) for key in A)
    kl_checker.reduced_blocks=trimmed
    capture=io.StringIO()
    with redirect_stdout(capture):
        exec(compile(v,'lemma_validation.py','exec'),{})
    assert capture.getvalue()==vo
    print('02: matching XOR table and all 496 erasures in 40 seeded pairs')
    stop='while inst<24 and time.time()-t0<1500:'
    assert mu.count(stop)==1
    capture=io.StringIO()
    with redirect_stdout(capture):
        exec(compile(mu.replace(stop,'while inst<22:'),'lemma_mu_validation.py','exec'),{})
    assert len(checkpoints(log))==22 and checkpoints(capture.getvalue())==checkpoints(log)
    assert Path('lemma_mu_validation.out.json').read_text()==arch
    print('03: all 22 recorded checkpoints match, excluding elapsed time')
    print('03:',json.loads(arch))
    # Observe the original numerical oracle for settings that the combinatorial
    # rule leaves unclassified. Preserve the 22-instance historical cut.
    from collections import Counter
    verdicts, undecided = [], []
    def record(n, S, pred, r):
        cls='pass' if r['kl_holds'] else ('diag' if r['diagonal_readout_violation'] else 'offdiag')
        verdicts.append((n,cls))
        if pred=='unresolved' and n < 22:
            assert cls=='offdiag' and r['noncommuting_only']
            undecided.append(r['max_entry_dev'])
    marker="if pred=='unresolved':"
    assert mu.count(marker)==1
    observed=mu.replace(stop,'while inst<24:').replace(marker,'record(inst, S, pred, r)\n            '+marker)
    with redirect_stdout(io.StringIO()):
        exec(compile(observed,'lemma_mu_validation.py','exec'),{'record':record})
    prefix=Counter(v for n,v in verdicts if n<22)
    continuation=Counter(v for n,v in verdicts if n>=22)
    assert prefix==dict(diag=94,offdiag=29,**{'pass':31})
    assert continuation==dict(diag=8,offdiag=3,**{'pass':3})
    assert Counter(undecided)=={round(1/12,12):10,round(1/6,12):6,0.25:2}
    print('03: 18 previously unclassified settings, all off diagonal',sorted(Counter(undecided).items()))
    print('03: first 22',dict(prefix),'additional 2 (new)',dict(continuation))
