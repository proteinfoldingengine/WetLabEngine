"""Supplementary test. Run next to compare.py with the pinned tree in checkout/."""
from pathlib import Path
import sys
from fractions import Fraction as Q
from compare import solve
p=Path(__file__).resolve().parent
d=p/'checkout/ResearchHistory/UQCF-GEM/demos'
sys.path[:0]=[str(next(d.glob(v))) for v in ('v15.39-*','v15.40-*')]
import source_axiom_canary as C
import response_generation as R
import response_geometry as W
import incidence_target as B
C.verify_evidence()
R.verify_evidence()
for L in (5,7,9,11):
    N=L*L
    c=R._complex(L)
    g,src,V,steps,add,key,lap,A=solve(L)
    x=tuple(range(N))
    s=tuple(R.centered_source(L,i) for i in x)
    t=Q(1,2048)
    y0={v:g[v]+t*(src[v]+A(src,v)) for v in V}
    def responses(field):
        return tuple(tuple(field[(a-u)%L,(b-v)%L] for a,b in c.faces) for u,v in c.faces)
    f=responses(g)
    y=responses(y0)
    e0=R.boundary_from_face_vector(L,f[0])
    e1=R.boundary_from_face_vector(L,y[0])
    actions=R.load_upstream()[0]
    for i,sig in c.face_loops[c.faces[0]]:
        for sign in (1,-1):
            lift=C.source_lift(c,0,i,sign)
            for law,vec in enumerate([e0,e1]):
                z=C._scale(sign*sig,vec)
                assert C.remote_support_square(c,z,c.faces[0])==Q(2,N*N)
                assert C.remote_commutator_precursor(c,z,c.faces[0])==Q(1,4*N**4)
                assert C._candidate_equation_holds(actions,c,'GLOBAL_BALANCE_COMPLETION',lift,z)==(law==0)
    perm=R.deterministic_permutation(L)
    target=B.construct_incidence_target(R.relabel_support_columns(R.signed_support_B2(L),perm))
    mix=R.relabel_family(R.ResponseFamily('mix',x,s,y),perm)
    w=W.construct_response_geometry(mix.labels,mix.sources,mix.responses)
    assert W.metric_passes(w) and w.neighbors==target.neighbors and len(w.neighbors)==2*N
    assert w.minimum==Q(N-1,2*N)
    for i in x:
        for j in x:
            pair=frozenset((perm[i],perm[j]))
            assert w.work[perm[i]][perm[j]]==2*(f[i][i]-f[i][j])+2*t*(i!=j and pair not in target.neighbors)
    print(L,'OK',len(w.neighbors),'pairs',N**3,'triples',flush=True)
