"""Run with Python, numpy, scipy and mpmath. Keep assertions enabled."""
import contextlib, io, runpy
from pathlib import Path
import numpy as np
from scipy.linalg import expm
here=Path(__file__).resolve().parent
src=here if (here/'verify.py').exists() else here.parent/'fixed_pairwise_receiver_paths'
for filename in ('verify.py','second.py'):
    with contextlib.redirect_stdout(io.StringIO()):
        m=runpy.run_path(str(src/filename))
    print(filename)
    # Guard order (+0,+3,-0,-3,u0,u3). J embeds all guarded record inputs with carrier z.
    J=np.vstack([np.eye(2),np.eye(2),np.zeros((2,2))])/np.sqrt(2)
    emb=m['embed']
    W=m['W']
    for i in range(3):
        sl=slice(15*i,15*i+15)
        H=m['H'][sl,sl]
        G=emb.conj().T@H@emb
        goal=m['T'][sl,3*i:3*i+3]
        V=G.copy()
        V[4,5]=V[5,4]=0
        def err(B):
            return np.linalg.norm(expm(-1j*B)@W-goal,2)
        cut=H+emb@(V-G)@emb.conj().T
        assert err(H)<1e-11
        if i:
            assert err(cut)<1e-11
            continue
        L=G[4:5,:2]
        b=G[5,4]
        assert np.linalg.norm(G[5]@J)<1e-12
        np.testing.assert_allclose((G@G@J)[5],b*L[0]/np.sqrt(2),atol=1e-11)
        for j in range(4):
            np.testing.assert_allclose(J.T@(np.linalg.matrix_power(G,j)-np.linalg.matrix_power(V,j))@J,0,atol=1e-10)
        diff=J.T@(np.linalg.matrix_power(G,4)-np.linalg.matrix_power(V,4))@J
        np.testing.assert_allclose(diff,abs(b)**2*(L.conj().T@L)/2,atol=1e-9)
        print('return moment norm',np.linalg.norm(diff,2))
        print('endpoint error original, cut',err(H),err(cut))
        assert err(cut)>.01
        B=m['drives'][0]
        off=B-np.diag(np.diag(B))
        paircut=H-2*np.pi*emb@np.kron(np.eye(3),off)@emb.conj().T
        print('full pair off-diagonal deletion error',err(paircut))
        assert err(paircut)>.01
        for q in [0,.01,.1,.25,.5,1]:
            out=emb.conj().T@expm(-1j*q*H)@W[:,1]
            print('q',q,'spare tag0,tag3',*abs(out[4:])**2)
            if q==.25:assert abs(out[5])**2>1e-4
            if q==1:assert np.linalg.norm(out[4:])<1e-11
        # Changing the phase of the isolated leaf edge is a basis change fixing every input and target.
        for phase in np.arange(1,8)*np.pi/4:
            P=np.eye(6,dtype=complex);P[5,5]=np.exp(1j*phase)
            assert err(H+emb@(P@G@P.conj().T-G)@emb.conj().T)<1e-11
print('PASS')
