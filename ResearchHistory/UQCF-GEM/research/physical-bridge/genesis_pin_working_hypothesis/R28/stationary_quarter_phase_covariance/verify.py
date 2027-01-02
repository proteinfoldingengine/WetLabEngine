import numpy as np
from fractions import Fraction as F
from itertools import product

def I(n): return np.eye(n,dtype=complex)
def diag(*xs):
    n=sum(len(x) for x in xs); z=np.zeros((n,n),complex); j=0
    for x in xs: z[j:j+len(x),j:j+len(x)]=x; j+=len(x)
    return z
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); angles=[(5,0),(3,4),(0,5)]
def norm(x): return int(np.sum(x.real*x.real+x.imag*x.imag))
checks=cases=0
def ck(x):
    global checks
    assert x; checks+=1
for p,b,w in product(range(4),range(4),range(3)):
    k=p+b; n=k+w
    if not n: continue
    K=np.diag([1]*p+[-1]*b); J=Z
    G=diag(np.kron(J,K),np.kron(Z,I(w)))
    links=[diag(np.kron(M,I(k)),np.zeros((2*w,2*w))) for M in (X,Y)]+[diag(np.zeros((2*k,2*k)),np.kron(X,I(w)))]
    S=np.zeros((k,k),complex)
    for i in range(min(p,b)): S[i,p+i]=S[p+i,i]=1
    S=np.kron(I(2),S); P=S@S
    Zf=diag(np.kron(I(2),np.diag([1j]*p+[1]*b)),I(2*w))
    Zhalf=Zf@Zf
    for (c,s),(e,f) in product(angles,repeat=2):
        V=diag(5*(I(2*k)-P)+c*P+1j*s*S,e*I(2*w)+1j*f*np.kron(X,I(w)))
        B=np.kron(I(2),V); A=-B.conj().T; U=diag(A,B); m=4*n
        Zfull=np.kron(I(4),Zf); Hfull=np.kron(I(4),Zhalf); GG=np.kron(I(2),G)
        rho=diag(4*I(m),I(m)); ck(np.array_equal(U@U.conj().T,25*I(2*m))); ck(np.array_equal(U@rho@U.conj().T,25*rho))
        for R in links:
            R=np.kron(I(4),R); ck(np.array_equal(U@R,R@U)); ck(np.array_equal(Zfull@R,R@Zfull))
        ck(np.array_equal(Zfull@rho,rho@Zfull)); ck(np.array_equal(Zf@G,G@Zf))
        q=F(norm(GG@A-A@GG)+norm(GG@B-B@GG),200*m)
        qf=F(2*min(p,b)*s*s,25*n); qs=F(w*f*f,25*n); ck(q==qf+qs)
        D=F(sum(norm(A@T@B.conj().T-25*W) for T,W in [(I(m),I(m))]+[(np.kron(M,G),-np.kron(M,G)) for M in (X,Y,Z)]),2500*m)
        ck(D==1-q)
        overlap=np.trace(U.conj().T@Zfull@U@Zfull.conj().T); ck(overlap.imag==0); ck(F(int(overlap.real),50*m)==1-qf)
        half=np.trace(U.conj().T@Hfull@U@Hfull.conj().T); ck(half.imag==0); ck(F(int(half.real),50*m)==1-2*qf)
        ck(F(2)-2*abs(F(int(overlap.real),50*m))==2*qf)
        # Reverse sign convention on fixed grading: quarter phase inverse gives same defect.
        ck(np.trace(U.conj().T@Zfull.conj().T@U@Zfull)==overlap)
        # Simultaneous reverse-coordinate relabel, exact conjugation invariant.
        rev=lambda T:T[::-1,::-1]; ck(np.trace(rev(U).conj().T@rev(Zfull)@rev(U)@rev(Zfull).conj().T)==overlap)
        ck(q<=F(w,n)+qf); cases+=1
print('cases',cases,'assertions',checks)
print('full fixed transport: quarter defect 2, half defect 0; identity defect 0')
