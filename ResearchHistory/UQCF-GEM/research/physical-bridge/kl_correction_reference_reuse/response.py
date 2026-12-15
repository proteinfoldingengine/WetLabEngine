"""Run python3 response.py (tested with NumPy 2.3.5). Source layout as in pins.json.
The stock file must be in ./stock or in ../native_admissibility_dependency.
The shared atomic source may be in ./stock or in ../kl_leaf_access/stock.
"""
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

import numpy as np

if not __debug__:
    raise RuntimeError('Run without -O')
base = Path(__file__).resolve().parent
# Recreate the original relative import paths without changing either source.
with TemporaryDirectory() as td:
    for name, pin in json.loads((base/'pins.json').read_text()).items():
        relative = pin['path'].split('/physical-bridge/')[1]
        src = base/'stock'/name
        data = (src if src.exists() else base.parent/relative).read_bytes()
        assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == pin['blob']
        dest = Path(td)/relative
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_bytes(data)
    with redirect_stdout(StringIO()):
        stock = runpy.run_path(str(Path(td)/'native_admissibility_dependency/reversible.py'))
print('Both blobs verified. Stock reversible tests passed.')
S, D, lift, ready, ket, G = (stock[k] for k in ('S','D','lift','ready','ket','G'))
M = lift(0,1)
I = np.eye(len(D))
U = I-(ready-M)@(ready-M).T  # exactly the stock inverse construction at u=0,v=1
def same(a,b):
    assert np.max(np.abs(a-b)) < 1e-12
same(U@U,I)
same(U@ready,M)
P = np.column_stack([ket(s,0) for s in ((3,1),(1,3))])
Y = U@P
same(Y,np.column_stack([ket((1,1),e) for e in (1,2)]))
# Turn the basiswise predicate "can A withdraw x?" into a supplied diagonal effect.
def allowed(s):
    try:
        stock['a'].atomic((-1,0,0),stock['rows'](s),0,1)
    except ValueError as exc:
        assert str(exc) in ('leaf','same union')
        return False
    return True
effect = np.diag([float(allowed(s)) for s,e in D])
def read(z):
    return np.real(np.diag(z.conj().T@effect@z))
same(read(P),[1,0])
same(read(Y),[0,0])
print('Fixed inputs (3,1) and (1,3). Both corrected charts AA. Orthogonal tag states.')
print('theta | fixed inverse P(A can withdraw x) | absolute gap | aligned inverse')
for theta,label in ((0,'0'),(np.pi/8,'pi/8'),(np.pi/4,'pi/4'),(np.pi/2,'pi/2')):
    c,s = np.cos(theta),1j*np.sin(theta)
    T = np.array([[1,0,0],[0,c,s],[0,s,c]])
    R = np.kron(np.eye(len(S)),T)
    V = R@U
    same(V.conj().T@V,I)
    for g in G:
        same(V@g,g@V)
    # Check all 81 chart matrix units after discarding the auxiliary.
    L = (V@ready).reshape(9,3,9)
    def channel(x):
        return np.einsum('ati,btj->abij',x,x.conj())
    same(channel(L),channel(M.reshape(9,3,9)))
    B = V@P
    same(B.conj().T@B,np.eye(2))
    same(read(B),[0,0])
    z = U@B
    same(z,P@T[1:,1:])
    same(read(z),[c*c,abs(s)**2])
    same(V.conj().T@B,P)
    x,y = read(z)
    print(f'{label} | {x:.9f}, {y:.9f} | {abs(x-y):.9f} | 1, 0')
    if label=='pi/4':
        same(abs(z[:,0])**2,abs(z[:,1])**2)
        same(z.conj().T@z,np.eye(2))
print('PASS. All diagonal tests blind at pi/4 after the fixed inverse. Decoded states still orthogonal.')
