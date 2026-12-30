"""WFA independent scalar Gram and spectral construction. No generator imports."""
from pathlib import Path
import itertools,sys
import numpy as np
from math import sqrt
eps=1e-8
def geometry(s):
    f=1 if s==0 else (15+1j*sqrt(31))/16
    g=sqrt(.4)*f
    G=np.array([[1,sqrt(.8),sqrt(.5)],[sqrt(.8),1,g],[sqrt(.5),np.conj(g),1]])
    c=(sqrt(65)-5)*(1+9j/sqrt(15))/16
    a=np.array([1,(2+c)/sqrt(5),1/sqrt(2)-sqrt(2)*(1+1j*sqrt(15))*c/8])/sqrt(3)
    if s==-1:G=G.conj();a=a.conj()
    X=np.linalg.cholesky(G).conj().T
    u=np.linalg.solve(X.conj().T,a)
    q=np.vdot(u,u).real
    assert np.max(abs(abs(a)**2-1/3))<eps and 1/3<q<1
    assert abs((99+1j*sqrt(199))/300-q)<1-q
    return X,u/sqrt(q)
def expected():
    lines=[]
    for s in [1,0,-1]:
        X,r=geometry(s)
        R=2*np.outer(r,r.conj())-np.eye(3)
        for i,j in itertools.product(range(3),repeat=2):
            if i==j:continue
            k=3-i-j
            for t in [5,4,3,0]:
                w=np.empty(3);w[i],w[j],w[k]=2,1,t
                D=(X*w)@X.conj().T/(3+t)
                vals,U=np.linalg.eigh(D)
                active=[]
                for val,z in zip(vals,U.T):
                    if abs(np.vdot(z,r))>eps and all(abs(v-val)>eps for v in active):
                        active.append(val)
                a=int(np.linalg.norm(R@D-D@R)>eps)
                for b in [1,0]:
                    lines.append((s,b,i,j,k,t,2+int(t>0),len(active),a))
    assert len(lines)==144 and len(set(z[:6] for z in lines))==144
    return ['WFA 700058c513d18ac52b8aaced75a20e778eb6ae2b 144']+['|'.join(map(str,l)) for l in sorted(lines)]
data=expected()
def verify(raw):
    if raw!=('\n'.join(data)+'\n').encode():raise ValueError('noncanonical')
verify(Path(sys.argv[1]).read_bytes())
print('144 independently reconstructed rows')
for label,changed in [
 ('missing',data[:-1]),('duplicate',data+[data[-1]]),
 ('substitution',data[:-1]+[data[1]]),
 ('invalid t',data[:1]+['|'.join(data[1].split('|')[:5]+['-1']+data[1].split('|')[6:])]+data[2:]),
 ('wrong value',data[:1]+[data[1][:-1]+str(1-int(data[1][-1]))]+data[2:]),
 ('provenance',['WFA wrong 144']+data[1:]),
 ('coverage',[data[0][:-3]+'143']+data[1:])]:
    try:verify(('\n'.join(changed)+'\n').encode())
    except ValueError:print('REJECT',label)
    else:raise AssertionError(label)
