"""Independent checks for the Genesis Pin Revision 24 review, 15 December 2026.
Run with Python 3.10+ and NumPy. No network or repository is needed.
This is new arithmetic for a review, separate from the eight source replays.
Repository github.com/proteinfoldingengine/WetLabEngine
Manuscript 78aecd3afff70921a4129a8ec7a4bf487cc9e199, lines 338-361 and 381-394
Model 4d83e1ac5113e0869873733a5ed47fac323c151a, phase_exchange_response
Quiet receiver in discussion #284, comments 7735016014 and 7735790301.
The matrices below use token matrix units (row major z,x,u), rather than
the nine Hermitian coordinates. The two projectors named Q in the manuscript
are different. Here they are called phase and outside.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np

def close(a, b=0, tol=3e-12):
    np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def pure(v):
    return np.outer(v,v.conj())

def unit(v):
    return v / np.linalg.norm(v)

def bracket(h,y):
    return h@y-y@h

kron = np.kron
I=np.eye(3)
z,x,u=I
e=np.eye(27)
J=np.eye(27)
# For normalized |q>, v=(2|q><q|-I/3)/sqrt(3) in the matrix-unit basis.
# The intact writer V has block ij = (|j><i| + 7 delta_ij I/3)/sqrt(24).
V=np.vstack([(np.outer(I[j],I[i])+(7/3)*(i==j)*I)/np.sqrt(24)
             for i in range(3) for j in range(3)])
close(V.T@V,I)
traceless=kron(np.eye(9)-pure(I.ravel()/np.sqrt(3)),I)
outside=J-V@V.T
accept=traceless@outside
close(accept@V)
close(V.T@traceless@V,I/9)

def branch(q):
    p=pure(q)
    token=(2*p-I/3).ravel()/np.sqrt(3)
    filt=(I+p)/np.sqrt(2)
    close(token.conj()@token,1)
    b=kron(token[:,None],filt)
    close(V.T@b, filt@filt/3)
    return b

def score(legs):
    # Success probability and conditional squared overlap for a maximally
    # entangled qutrit + untouched spectator. Token outputs are discarded.
    a=np.vstack(legs).reshape(-1,3,3)
    prob=np.vdot(a,a).real/3
    val=np.sum(abs(a.trace(axis1=1,axis2=2))**2)/(9*prob)
    return prob,val

def marginals(v):
    s=v.reshape(9,9)/np.sqrt(3)
    return s@s.conj().T,s.T@s.conj()

def receiver():
    # Ray z represents any ray by covariance. For the rotationally averaged
    # input with fixed x the numerator is minimal by convexity.
    m=accept@branch(z)
    close(m.T@m,np.diag([124/81,151/324,151/324]))
    close(score([m]),[133/162,961/1064])
    for t in [0,1709/4485,1]:
        rho=np.diag([t,(1-t)/2,(1-t)/2])
        prob=np.trace(rho@m.T@m)
        fid=sum(abs(np.trace(rho@a))**2 for a in m.reshape(-1,3,3))/prob
        close(fid,((49+39*t)/72)**2/prob)
        close(prob/(.5+1.5*t),(151+345*t)/(162+486*t))
        if 0<t<1:
            close(fid,11934/13225)
        print(f'  x = {t:.8f}, success given ray = {prob/(.5+1.5*t):.8f}, fidelity given success = {fid:.8f}')
    # New phase control on the intact writer, without a ray measurement.
    for phi in [0,np.pi/8,np.pi/2,np.pi,2*np.pi]:
        w=(J+(np.exp(1j*phi)-1)*traceless)@V
        for new,old in zip(marginals(w),marginals(V)):
            close(new,old)
        close(accept@w,(8/9)*(np.exp(1j*phi)-1)*traceless@V)
        prob=np.linalg.norm(accept@w)**2/3
        close(prob,256/729*np.sin(phi/2)**2)
        if prob>1e-13:
            close(score([accept@w])[1],0)
        print(f'  phase / pi = {phi/np.pi:.3f}, click = {prob:.8f}')
    close(score([accept@traceless@V,accept@(J-traceless)@V]),[128/729,0])

# Token |u><x| paired with z, token |z><x| paired with u, token |x><u| paired with z.
a,b,c=e[21],e[5],e[15]
G=pure((a-b)/np.sqrt(2))
phase=pure(a)+pure(c)
close(G@V)
close(phase@V)
Gfull,Qfull=kron(G,I),kron(phase,I)
# Original input before resolution, with earlier carrier retained.
n=unit(z+x+u)
raw=np.array([[9,-np.sqrt(12)],[-np.sqrt(12),5]])/14
axes=np.column_stack([kron(x,n),kron(u,z)])
# Real tag-3 effect in the archived stopped read.
p0,p1,p2=[I-pure(unit(r)) for r in (z,z+x,z+x+u)]
leg=(I-p0)@p2@p1@p0
effect=leg.T@leg
close(effect[1:,1:],[[1/4,1/6],[1/6,1/9]])

def resolved(q):
    w=kron(branch(q),I)@axes
    return w@raw@w.conj().T  # unnormalized, includes Born density

def reduced(y):
    return np.einsum('aijabj->ib',y.reshape(9,3,3,9,3,3))

def compare(y, orders, expected):
    plus=minus=y
    coeff=[]
    for j in range(1,5):
        plus=(-1j/j)*bracket(Gfull+Qfull,plus)
        minus=(-1j/j)*bracket(Gfull-Qfull,minus)
        d=plus-minus
        local=reduced(d)
        coeff.append([np.linalg.norm(d),np.linalg.norm(local),np.trace(local@effect).real])
    coef=np.array(coeff)
    first=tuple(int(np.flatnonzero(abs(col)>1e-10)[0]+1) for col in coef.T)
    if first!=orders:
        raise AssertionError((first,orders))
    close(coef[orders[2]-1,2],expected)
    print('  leading orders (joint, pointer, tag 3)',first,
          'tag-3 leading coefficient',format(coef[orders[2]-1,2],'.12g'))
    return coef

def ensemble():
    # The squared coordinates of a Haar ray in C^3 are uniform on the simplex.
    # Five phases per relative angle kill nonconstant harmonics through order 4.
    # Averaging leaves polynomials of degree <=4 in the squared coordinates.
    # Map simplex to a square, Jacobian 1-s. Four Gauss nodes per axis suffice.
    nodes,weights=np.polynomial.legendre.leggauss(4)
    grid=list(zip((1+nodes)/2,weights/2))
    roots=np.exp(2j*np.pi*np.arange(5)/5)
    mean=np.zeros((81,81),complex)
    for s,ws in grid:
        for t,wt in grid:
            v=np.sqrt([s,(1-s)*t,(1-s)*(1-t)])
            for r in roots:
                for h in roots:
                    mean+=(2*(1-s)*ws*wt/25)*resolved(v*[1,r,h])
    close(np.trace(mean),1)
    return mean

def exchange_span():
    # Finite Fourier sums check the two harmonics in the review's proof.
    # This tests the linear span step. Analyticity and connectedness are
    # mathematical arguments, not claims that sampling proves a theorem.
    roots=np.exp(2j*np.pi*np.arange(7)/7)
    first=sum(r*(branch(unit(z+r*x))@u) for r in roots)/len(roots)
    mixed=sum(r**2*h.conjugate()*(branch(unit(z+r*x+h*u))@x)
              for r in roots for h in roots)/len(roots)**2
    close(first,b/np.sqrt(6))
    close(mixed,2*(a+b)/(9*np.sqrt(6)))
    print('Exchange span: both harmonics verified')

def range_certificate():
    # Optional stronger case: B commutes also with the intact range projector.
    # Reduce Gaussian integers modulo 1009 with i -> sqrt(-1) in that field.
    # A nonzero modular minor is a nonzero minor over the complex numbers.
    from itertools import product
    prime=1009
    root=next(n for n in range(prime) if n*n%prime==prime-1)
    ident=np.eye(3,dtype=np.int64)
    blocks=[3*np.outer(ident[j],ident[i])+7*int(i==j)*ident
            for i in range(3) for j in range(3)]
    v=np.vstack(blocks)  # 3 sqrt(24) V
    scaled=v@v.T       # 216 times intact projector
    close(scaled/216,V@V.T)
    columns=[]
    for labels in product(range(5),repeat=3):
        # Entries of the unnormalized q are 0, +1, -1, +i or -i.
        q=np.array([0,1,-1,root,-root],dtype=np.int64)[list(labels)]
        qc=np.array([0,1,-1,-root,root],dtype=np.int64)[list(labels)]
        norm2=sum(t!=0 for t in labels)
        if not norm2:
            continue
        proj=np.outer(q,qc)%prime
        tok=(6*proj-norm2*ident).ravel()
        filt=norm2*ident+proj
        for j in (1,2):
            columns.append(np.kron(tok,filt[:,j])%prime)
    def rank_mod(matrix):
        mat=matrix.copy()%prime
        rank=0
        for j in range(mat.shape[1]):
            pivots=np.flatnonzero(mat[rank:,j])
            if len(pivots)==0:
                continue
            k=rank+int(pivots[0])
            mat[[rank,k]]=mat[[k,rank]]
            mat[rank]=(mat[rank]*pow(int(mat[rank,j]),-1,prime))%prime
            mat[rank+1:]=(mat[rank+1:]-mat[rank+1:,j,None]*mat[rank])%prime
            rank+=1
            if rank==mat.shape[0]:
                break
        return rank
    vectors=np.array(columns).T
    ranks=rank_mod(vectors),rank_mod(np.hstack([vectors,scaled@vectors]))
    if ranks!=(26,27):
        raise AssertionError(ranks)
    print('Modular rank lower bounds, original and with intact projection',ranks)

def onset():
    y=resolved(unit(z+x))
    close(np.trace(y),55/56)
    y/=np.trace(y)
    close(bracket(Qfull,y))
    close(np.linalg.norm(bracket(Qfull,bracket(Gfull,y))),np.sqrt(2/165))
    print('Focused ray')
    compare(y,(2,3,4),-1/1980)
    w=resolved(n)
    w/=np.trace(w)
    print('Equal three-component ray')
    compare(w,(1,1,2),131/26244)
    mean=ensemble()
    print('Born-weighted resolved ensemble')
    close(np.trace(Qfull@mean),1/135)
    compare(mean,(1,2,2),17/34020)

if __name__=='__main__':
    print('Quiet receiver and reversible phase control')
    receiver()
    onset()
    exchange_span()
    range_certificate()
    print('PASS')
