"""Independent numeric regression by direct partial trace. NumPy 2.3.5."""
import numpy as np
from itertools import permutations
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(20261227)
tol=1.e-10
def unit(d):
    x=rng.standard_normal((d,d))+1j*rng.standard_normal((d,d))
    return np.linalg.qr(x)[0]
def half(m):
    return np.linalg.svd(m,compute_uv=False).sum()/2
def drop(m,j):
    return np.trace(m.reshape((2,)*6),axis1=j,axis2=3+j).reshape(4,4)
def inspect(u):
    assert np.linalg.norm(u.conj().T@u-np.eye(8))<tol
    h=u@h0@u.conj().T
    assert abs(half(h)-1)<tol
    ds=[half(drop(h,k)) for k in (2,1,0)]
    for x,y,z in permutations(ds):
        assert x+np.sqrt(y*y+y*z+z*z)>=2/3-tol
    # Reconstruct the two-body contribution without using spin reversal.
    rs=[]
    for k,d in zip((2,1,0),ds):
        g=drop(h,k)
        i=np.eye(2)/2
        a=np.trace(g.reshape(2,2,2,2),axis1=1,axis2=3)
        b=np.trace(g.reshape(2,2,2,2),axis1=0,axis2=2)
        r=half(g-np.kron(a,i)-np.kron(i,b))
        assert r<=d+tol
        rs.append(r)
    for x,y,z in permutations(rs):
        assert x+np.sqrt(y*y+y*z+z*z)>=2/3-tol
    tw=np.kron(drop(h,2),np.eye(2)/2)
    err=half(h-tw)
    assert err>=1-ds[0]-tol
    assert np.linalg.norm(sum(p@h@p.conj().T for p in paulis)/4-tw)<tol
    assert max(half(h-p@h@p.conj().T) for p in paulis)>=4*err/3-tol
    return ds
# Construct via singlet amplitudes rather than the correlation expansion.
v=np.array([0,1,-1,0])/np.sqrt(2)
Q=np.kron(np.outer(v,v),np.eye(2))
h0=(np.eye(8)-Q)/6-Q/2
paulis=[np.kron(np.eye(4),p) for p in
        [np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1])]]
swap=np.eye(8).reshape((2,)*6).swapaxes(1,2).reshape(8,8)
for _ in range(256):
    inspect(unit(8))
    # C-only independent basis check for arbitrary changes on AB and C.
    a=unit(4)
    u=np.kron(a,unit(2))
    prod=inspect(u)
    assert abs(prod[0]-1)<tol
    if _==0:
        print("product case 1 (rounded distances):",*(f"{x:.6f}" for x in prod))
        assert prod[1]>tol and prod[2]>tol
    f=u@h0@u.conj().T
    assert np.linalg.norm(f-np.kron(drop(f,2),np.eye(2)/2))<tol
    ds=inspect(np.kron(a,np.eye(2))@swap)
    assert ds[0]<tol and max(ds[1:])>=2/(3*np.sqrt(3))-tol
for t in np.linspace(0,np.pi/2,101):
    u=np.eye(8,dtype=complex)
    r=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
    u[4:,4:]=np.kron(np.eye(2),r)
    assert np.allclose(inspect(u),[(1+max(1,2*np.cos(t)))/3,0,0],rtol=0,atol=tol)
print("seed 20261227, atol 1e-10: 256 global, 256 product, 256 AB-silent, 101 controlled cases passed")
