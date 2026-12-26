"""Python 3. Check exact integer coordinates and all relations. Optional NumPy replay."""
from itertools import combinations
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
points=[tuple(map(int,s.split())) for s in (root/'events.txt').read_text().splitlines()]
assert len(points)==380 and all(len(p)==4 for p in points)
def gap(p,q):
    return 4*(q[0]-p[0])**2-sum((a-b)**2 for a,b in zip(p[1:],q[1:]))
C=set()
for i,j in combinations(range(380),2):
    assert points[i][0]<points[j][0]
    g=gap(points[i],points[j])
    assert g!=0
    if g>0:C.add((i,j))
assert len(C)==34825
print('72010 exact comparisons, 34825 relations, no cone ties')
A=[286,273,260,256,229]
W=[192,149,140,111,180,212,189,204,171,200]
S=set(A+W)
assert len(S)==15
expected=set()
for w,(a,b) in zip(W,combinations(A,2)):
    expected.update([(w,a),(w,b)])
    print(w,'->',a,b)
assert {(i,j) for i,j in C if i in S and j in S}==expected
print('induced pair pattern: 20 relations, 85 incomparable pairs')
if '--archive' in sys.argv:
    import causal_slice_lorentzian_metric_verifier as v
    cfg=v.SliceLorentzConfig()
    t,x,keep=v.generate_events(cfg)
    assert keep.all() and cfg.c==2 and cfg.seed==337
    assert points==[tuple(int(float(a)*2**53) for a in (s,*p)) for s,p in zip(t,x)]
    M=v.build_causal_matrix(cfg,t,x,keep)
    assert C==set(zip(*M.nonzero()))
    print('pinned generator and all matrix entries match')
