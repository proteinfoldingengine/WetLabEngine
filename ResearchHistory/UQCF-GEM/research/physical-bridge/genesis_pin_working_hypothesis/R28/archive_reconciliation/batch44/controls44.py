"""Prospective checks for the Batch 44 controls. Use Python 3 with NumPy."""
from itertools import product
from pathlib import Path
from math import comb
import contextlib
import hashlib
import io
import json
import sys
import numpy as np

def check(a, b):
    np.testing.assert_allclose(a, b, atol=1e-12, rtol=0)

def outer(x):
    return np.outer(x, x.conj())

def stock_test(root):
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_text())
    for src in manifest["files"]:
        if hashlib.sha256((root/src["path"]).read_bytes()).hexdigest() != src["sha256"]:
            raise ValueError(src["path"])
    sys.path.insert(0, str(root/"stopped_record_correction"))
    with contextlib.redirect_stdout(io.StringIO()):
        import record_correction as m
    o, _, _, _, f = m.record
    E = outer((o + f)/np.sqrt(2))
    Z = np.eye(5) - 2*outer(o)
    V = m.two @ m.writer
    W = np.kron(Z, np.eye(3)) @ V
    check(V.conj().T @ V, np.eye(3))
    check(W.conj().T @ W, np.eye(3))
    for c, k in zip(V.reshape(5,3,3), W.reshape(5,3,3)):
        for i,j in product(np.eye(3), repeat=2):
            unit = np.outer(i, j)
            check(c@unit@c.conj().T, k@unit@k.conj().T)
    def yes(writer, effect):
        out = []
        for sign in (1,-1):
            col = (writer @ (m.z+sign*m.x)/np.sqrt(2)).reshape(5,3)
            out.append(np.trace(effect @ col @ col.conj().T).real)
        return out
    check(yes(V,E), [9/16,1/16])
    check(yes(W,E), [1/16,9/16])
    check(yes(W,Z@E@Z), [9/16,1/16])
    return dict(branch_matrix_units=45, original=["9/16","1/16"],
                physical_flip=["1/16","9/16"], co_transformed=["9/16","1/16"])

def period_test():
    # Four orthogonal length-eight factors, repeated along each axis.
    r = np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]])
    r = np.tile(r, (1,2))
    lam = np.array([0,1,1,2])
    assert np.array_equal(r @ r.T, 8*np.eye(4, dtype=int))
    assert np.array_equal(np.roll(r,1,1)+np.roll(r,-1,1)-2*r, -2*lam[:,None]*r)
    assert np.array_equal(r.sum(axis=1),[8,0,0,0])
    fields = {axes for axes in product(range(4),repeat=6) if sum(lam[list(axes)])==6}
    assert len(fields) == comb(12,6) == 924
    for axes in fields:
        for block in ((0,), (1,), (2,3), (4,5)):
            assert any(t and j not in block for j,t in enumerate(axes))
    # Independent construction by choosing 6 of 12 binary coordinates.
    from itertools import combinations
    assert fields == {tuple(2*(2*i in S)+(2*i+1 in S) for i in range(6))
                      for S in combinations(range(12),6)}
    return dict(orthogonal_fields=len(fields), signed_fields=2*len(fields))

def angles():
    o, one, two, three, f = np.eye(5)
    z,x = np.eye(2)
    c = 1/np.sqrt(2)
    a,d,b = c*(one-three), c*(one+three), c*(one+f)
    s,A,B,D,F = [np.kron(h,k) for h,k in [(o,z),(a,z),(b,x),(d,z),(f,z)]]
    v,w = c*(A+B), c*(A-B)
    initial = np.column_stack((v,D,F,w))
    def diff(y):
        joint = np.outer(y,s) + np.outer(s,y.conj())
        return joint.reshape(5,2,5,2).trace(axis1=1,axis2=3)
    for k in range(24):
        theta = k*np.pi/12
        phase = np.exp(1j*theta)
        sn = np.sin(theta) if k%12 else 0.
        t = abs(sn)/np.sqrt(1+2*sn*sn)
        q = t*(d+f+1j*a/sn) if sn else 1j*a
        check(np.linalg.norm(q),1)
        E = outer(c*(o+q))
        check(E@E,E)
        check(np.trace(E@diff(v)),0)
        U = np.eye(10)+(np.column_stack((D,F,phase*A,B))-initial)@initial.T
        check(U.conj().T@U,np.eye(10))
        check(U@s,s)
        for h in (z,x):
            check(U@np.kron(two,h),np.kron(two,h))
        y = v
        for j,h in enumerate((d,f,phase*a)):
            y = U@y
            check(y,np.kron(h,z))
            R = diff(y)
            check(R,np.outer(o,h.conj())+np.outer(h,o))
            check(np.diag(R),0)
            check(np.linalg.norm(R,ord="nuc"),2)
            check(np.trace(E@R),t)
            demo = outer(c*(o+(d+f+1j*a)/np.sqrt(3)))
            check(np.trace(demo@R),(1 if j<2 else sn)/np.sqrt(3))
        # Convex bound in the real subspace perpendicular to a.
        weights = np.array([sn**2,sn**2,1])/(1+2*sn**2)
        check(np.linalg.norm(weights @ np.array([d,f,1j*sn*a])),t)
    return dict(angles=24, tagged_outputs=72, original="0", quarter_turn="1/sqrt(3)")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    result = dict(angles=angles(), fields=period_test())
    if len(sys.argv)>1:
        result["stock"] = stock_test(Path(sys.argv[1]).resolve())
    print(json.dumps(result, indent=2))
