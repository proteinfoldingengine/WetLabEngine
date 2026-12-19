"""Exact size of the non-commuting-readout leak for erasing the source chart, in a reduced analog of the PR169
twin structure. k leaf types, each with 2 identical copies; m of them held by chart 0 (source).
History A withdraws chart 0 from one copy of r types 'a'; history B from one copy of r other types 'b'.
S = {chart 0}. Basis of S^c = arrangement y of type labels (each twice; distinct S^c patterns per type, as in PR169).
Basis of S = chart-0 bit string z over 2k leaf positions. Leaf-symmetrized lift as in lemma_validation.py.
Reports ||Tr_{S^c}|A~><B~|||_1 (= Uhlmann fidelity of S^c states; 1 = maximal KL violation, 0 = none)."""
import numpy as np, itertools, json
def state(k,held,split):
    ys=sorted(set(itertools.permutations([t for t in range(k) for _ in (0,1)])))
    yi={y:i for i,y in enumerate(ys)}; v=np.zeros((len(ys),2**(2*k)))
    for y in ys:
        choices=[]
        for t in range(k):
            pos=[p for p in range(2*k) if y[p]==t]
            if t in split: choices.append([(pos[0],),(pos[1],)])
            elif t in held: choices.append([tuple(pos)])
            else: choices.append([()])
        for c in itertools.product(*choices):
            z=sum(1<<(2*k-1-p) for grp in c for p in grp); v[yi[y],z]+=1
    return v/np.linalg.norm(v)
out=[]
for k,m,r in [(2,2,1),(3,2,1),(3,3,1),(4,2,1),(4,3,1),(4,4,1),(4,4,2),(5,5,1),(5,5,2)]:
    held=set(range(m)); A=state(k,held,set(range(r))); B=state(k,held,set(range(r,2*r)))
    assert abs((A*B).sum())<1e-12
    cross=A.T@B   # Tr_{S^c}|A><B| as (z,z') matrix
    out.append(dict(types=k,held_by_source=m,split_types_per_history=r,
                    leak_trace_norm=round(float(np.linalg.svd(cross,compute_uv=False).sum()),9)))
    print(out[-1],flush=True)
json.dump(out,open('twin_analog.out.json','w'),indent=1)
