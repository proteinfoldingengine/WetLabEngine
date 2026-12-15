"""Two uses of one fixed unitary, with no reset. Compare extensions with the same first isometry."""
import runpy
import numpy as np
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    src=runpy.run_path(str(Path(__file__).with_name('response.py')))
U,G,M,ready,S,D,I,ket,effect,same=(src[key] for key in
    ('U','G','M','ready','S','D','I','ket','effect','same'))
def columns(states):
    return np.column_stack(states)
def exchange(a,b):
    # Swap two orthogonal ordered sets of columns, identity on complement.
    same(a.T@b,np.zeros((a.shape[1],b.shape[1])))
    same(a.T@a,np.eye(a.shape[1]))
    same(b.T@b,np.eye(b.shape[1]))
    return I-(a-b)@(a-b).T
def chart(z,w):
    return z.reshape(9,3)@w.reshape(9,3).conj().T
term=np.diag([float(3 not in s) for s,e in D])
P=columns([ket(s,0) for s in ((3,1),(1,3),(3,2),(2,3),(3,3))])
Y=U@P
same(term@Y,Y)
same(term@P,0)
leaf,holder=G
chars=[(1,1),(1,-1),(-1,1),(-1,-1)]
proj=[(I+a*leaf)@(I+b*holder)/4 for a,b in chars]
invariant=proj[0]
# No terminal with a blank tag is available: all four stay fixed on the first use.
available=term-ready@ready.T@term
rem=available-Y@Y.T
rank=lambda x:int(np.linalg.matrix_rank(x,tol=1.e-9))
ranks=lambda mat:[rank(Q@mat) for Q in proj]
print('Symmetry order (leaf, holder): ++,+-,-+,--')
print('Damaged inputs',ranks(P),'available outputs',ranks(available),'remaining',ranks(rem))
assert ranks(P)==[2,1,1,1] and ranks(available)==[2,2,2,2] and ranks(rem)==[0,1,1,1]
# Change only the extension outside the ready input space. A tag keeps the distinction.
groups=[((3,1),(1,3)),((3,2),(2,3))]
states=[(ket(x,e)+ket(y,e))/np.sqrt(2) for x,y in groups for e in (1,2)]
hide=exchange(P[:,:4],columns(states))@U
# Attain the exact 2/5 mean exit bound. Each nontrivial sign character
# in the source goes to its remaining terminal line, while ++ returns to P.
def line(mat):
    u,s,v=np.linalg.svd(mat,full_matrices=False)
    assert rank(mat)==1
    return u[:,0]
a=columns([line(Q@P) for Q in proj[1:]])
b=columns([line(Q@rem) for Q in proj[1:]])
minimal=exchange(a,b)@U
for label,L,goal in [('stock',U,1),('tag only for the pair',hide,1),('least mean exit',minimal,.4)]:
    same(L.T@L,I)
    for g in G:same(L@g,g@L)
    same(L@ready,M)
    second=L@L@P
    same(second.T@second,np.eye(5))
    same(term@second@(P.T@invariant@P),0)
    probs=np.diag(second.T@(I-term)@second)
    same(probs.mean(),goal)
    x,y=second[:,:2].T
    td=np.linalg.norm(chart(x,x)-chart(y,y),ord='nuc')/2
    px,py=x@effect@x,y@effect@y
    print('%s: exit %.3f, pair chart distance %.3f, withdrawal %.3f %.3f' %
          (label,probs.mean(),td,px,py))
    if L is hide:
        same(chart(x,y),0)
        same(chart(x,x),chart(y,y))
        same(np.array([px,py]),[.5,.5])
    if L is U:
        same(td,1)
        same(np.array([px,py]),[1,0])
# The projector onto at least one legal atomic withdrawal needs no
# identification of the particular leaf chosen for the diagonal effect.
stock=src['stock']
def any_move(s):
    rows=stock['rows'](s)
    for i in (0,1):
        for x in rows[i][1:]:
            try:stock['a'].atomic((-1,0,0),rows,i,x)
            except ValueError as exc:
                assert str(exc)=='same union'
                continue
            return 1
    return 0
available_move=np.diag([any_move(s) for s,e in D])
same(available_move,I-term)
bound=np.array([.25,.25,.25,.25,1.])
same(np.diag(P.T@invariant@P),bound)
for L in (U,hide,minimal):
    same(available_move@L@ready,0)
    z=L@L@P
    values=np.diag(z.T@available_move@z)
    assert np.min(values-bound)>-1e-12
    if L is minimal:same(values,bound)
print('Sharp legal-move probabilities after reuse, one duplicated leaf x4 then both:',values)
print('PASS')
