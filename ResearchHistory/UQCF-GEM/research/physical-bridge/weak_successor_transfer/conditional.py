"""Independent conditional-continuation checks; exact relations in accompanying proof."""
import numpy as np, json
from scipy.stats import qmc
from scipy.special import ndtri
from pathlib import Path
rng=np.random.default_rng(351)
T=np.array([[1/np.sqrt(2),0],[0,1/np.sqrt(3)],[-.5,-1/3]])
D=T.T@T; w,U=np.linalg.eigh(D); R=T@((U*w**(-.5))@U.T)
v=np.array([[1,1],[1j,-1j]])/np.sqrt(2)
N=0; maxerr=0.; qmcerr=0.; checks=0
for d in (3,4,5):
    enc=R if d==3 else np.eye(d)[:,:2]
    z=ndtri(np.clip(qmc.Sobol(2*d,scramble=True,seed=351).random_base2(14),1e-15,1-1e-15)).reshape(-1,d,2)
    q=z[:,:,0]+1j*z[:,:,1]; q/=np.linalg.norm(q,axis=1,keepdims=True)
    for eta in (.25,.5,.8):
        b=np.sqrt(1-eta); a=np.sqrt(1+(d-1)*eta)
        for case in range(12):
            A=enc.astype(complex)
            for n in range(1,7):
                x=rng.normal(size=d)+1j*rng.normal(size=d); x/=np.linalg.norm(x)
                A=(b*np.eye(d)+(a-b)*np.outer(x,x.conj()))@A
                y=A@v; p=np.sum(abs(y)**2,axis=0); y/=np.sqrt(p)[None,:]
                Delta=np.outer(y[:,0],y[:,0].conj())-np.outer(y[:,1],y[:,1].conj())
                direct=np.abs(np.linalg.eigvalsh(Delta)).sum()/2
                g=np.sqrt(np.linalg.det(A.conj().T@A).real)
                pred=g/np.sqrt(p.prod()); maxerr=max(maxerr,abs(direct-pred)); N+=1
                assert direct>0 and abs(direct-pred)<1e-10
                # One next full Haar likelihood distribution, no acceptance subset.
                f=d*eta*np.einsum('ni,ij,nj->n',q.conj(),Delta,q).real
                tv=np.mean(abs(f))/2; err=abs(tv-eta*direct/2);qmcerr=max(qmcerr,err);checks+=1
                assert err<.005
out={'conditional_formula_checks':N,'maximum_formula_residual':maxerr,'next_law_qmc_checks':checks,'rays_per_check':len(q),'max_next_law_quadrature_error':qmcerr,'scope':'Selected common histories are mathematical diagnostics; normalized phase-pair differences remain positive for all finite histories by invertibility. QMC integrates the entire next-ray law.'}
print(json.dumps(out,indent=2)); Path('conditional_result.json').write_text(json.dumps(out,indent=2)+'\n')
