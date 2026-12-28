import numpy as np
from fractions import Fraction as F
import hashlib, json
def check():
    rows=[]
    ks=[0,1,-1,1j,-1j,0.6+0.8j,0.3-0.4j]
    for qf in [F(1,5),F(1,4),F(1,3),F(2,5)]:
        for af,bf in [(F(0),F(1,3)),(F(1,3),F(0)),(F(1,5),F(1,5)),(F(1,4),F(-1,5))]:
            s=(1-qf)**2-(af-qf)**2-bf**2
            if s<=0: continue
            d=s/(1-af**2-bf**2)
            p0=2*qf*d
            q=float(qf); g=complex(af,bf)
            r=np.array([1,0,0],complex)
            b=np.array([np.sqrt(q),np.sqrt(1-q),0],complex)
            z=np.array([np.sqrt(q),(g-q)/np.sqrt(1-q),np.sqrt(float(s)/(1-q))],complex)
            R=np.outer(r,r.conj()); H=np.eye(3)-R
            B=np.column_stack([b,z]); P=B@np.linalg.inv(B.conj().T@B)@B.conj().T; Q=np.eye(3)-P
            diff=H@(b-z); v=H@b-diff*np.vdot(diff,H@b)/np.vdot(diff,diff)
            t=np.linalg.norm(v); w=v/t
            J=np.outer(r,w.conj()); X=J+J.conj().T; Y=1j*(J-J.conj().T)
            E=[Q, P/3, 2*P/3]
            for k in ks:
                results=[]
                for x in [b,z]:
                    rho=np.outer(x,x.conj())
                    a=R@rho@H
                    M=R@rho@R+H@rho@H+k*a+np.conj(k)*a.conj().T
                    assert np.min(np.linalg.eigvalsh(M))>-1e-10
                    assert abs(np.trace(M)-1)<1e-10
                    probs=np.array([np.trace(e@M).real for e in E])
                    n=float(p0)*(1-np.real(k))
                    assert np.allclose(probs,[n,(1-n)/3,2*(1-n)/3],atol=1e-10)
                    xy=np.array([np.trace(X@M).real,np.trace(Y@M).real])/(2*np.sqrt(q)*t)
                    assert np.allclose(xy,[np.real(k),np.imag(k)],atol=1e-10)
                    assert np.allclose(R@M@R+H@M@H,R@rho@R+H@rho@H,atol=1e-10)
                    assert np.isclose(np.trace(M@M).real,1-2*q*(1-q)*(1-abs(k)**2),atol=1e-10)
                    results.append(M)
                rows.append([str(qf),str(af),str(bf),str(k),str(p0)])
            for x in [b,z]:
                rho=np.outer(x,x.conj()); a=R@rho@H
                M0=R@rho@R+H@rho@H
                Mi=M0+1j*a-1j*a.conj().T
                assert np.allclose([np.trace(e@M0) for e in E],[np.trace(e@Mi) for e in E],atol=1e-10)
                assert np.isclose(sum(abs(np.linalg.eigvalsh(Mi-M0)))/2,np.sqrt(q*(1-q)),atol=1e-10)
                assert not np.isclose(np.trace(Y@Mi),np.trace(Y@M0))
            assert np.allclose(Q@B,0,atol=1e-10)
            assert np.isclose(np.vdot(r,Q@r),float(d),atol=1e-10)
    expected=[[str(q),str(a),str(b),str(k),str(2*q*((1-q)**2-(a-q)**2-b*b)/(1-a*a-b*b))] for q in [F(1,5),F(1,4),F(1,3),F(2,5)] for a,b in [(F(0),F(1,3)),(F(1,3),F(0)),(F(1,5),F(1,5)),(F(1,4),F(-1,5))] if (1-q)**2>(a-q)**2+b*b for k in ks]
    assert rows==expected
    for bad in [rows[:-1],rows+[rows[0]],rows[:1]+rows[:1]+rows[2:], [rows[0][:-1]+["99"]]+rows[1:]]:
        assert bad!=expected
    print("matrix and rational records",len(rows))
    print("rejected corrupt universes",4)
    print("canonical sha256",hashlib.sha256(json.dumps(rows,separators=(",",":")).encode()).hexdigest())
if __name__=="__main__": check()
