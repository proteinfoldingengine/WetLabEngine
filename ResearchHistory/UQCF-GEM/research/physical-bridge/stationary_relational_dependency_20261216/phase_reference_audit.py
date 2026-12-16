"""Replay the phase-reference audit. Python 3 with NumPy, no network or extra data."""
import os
for env in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[env] = "1"
from itertools import combinations
import numpy as np

rng = np.random.default_rng(16122026)
residual = {}
def check(label, x, y=0):
    err = float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    assert np.isfinite(err) and err < 2e-11, (label, err)
    residual[label] = max(err, residual.get(label,0.0))

def dag(x):
    return x.conj().T

def outer(x):
    return np.outer(x,x.conj())

def dist(delta):
    return np.abs(np.linalg.eigvalsh(delta)).sum()/2

def partial(x,d,axes):
    keep = list(axes)
    order = keep + [i for i in range(3) if i not in keep]
    n,m = d**len(keep), d**(3-len(keep))
    arr=x.reshape([d]*6).transpose(order+[i+3 for i in order])
    return np.trace(arr.reshape(n,m,n,m),axis1=1,axis2=3)

def prob(m,x):
    return np.einsum('ij,ji->',m,x).real

def lift_b(x,d):
    return np.kron(np.eye(d),np.kron(x,np.eye(d)))

def model(d):
    u=np.zeros((d,d,d,d),complex)
    for i in range(d):
        for k in range(d):
            u[i,i,k,k]=1/np.sqrt(d)
    v=u.transpose(2,1,0,3).reshape(-1,d)
    u=u.reshape(-1,d)
    P,Q=u@dag(u),v@dag(v)
    wm=(u-v)/np.sqrt(2-2/d)
    wp=(u+v)/np.sqrt(2+2/d)
    M=wm@dag(wm)
    K=M+wp@dag(wp)
    Id=np.eye(d**3)
    S=Id.reshape(d,d,d,-1).transpose(2,1,0,3).reshape(d**3,-1)
    N=(Id-S)/2-M
    check('common kernel',P@(Id-K))
    check('common kernel',Q@(Id-K))
    check('odd null',N@N,N)
    check('odd null',K@N)
    check('odd null rank',np.trace(N),d*d*(d-1)/2-d)
    return P,Q,M,N,Id,S

def basis(d,a,b,c):
    out=np.zeros(d**3,complex)
    out[(a*d+b)*d+c]=1
    return out

def wedge(d,i,j,b):
    return (basis(d,i,b,j)-basis(d,j,b,i))/np.sqrt(2)

def change(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(z)[0]

# Audit the earlier coherent and incoherent cases with both AC and B reads.
def earlier(d):
    m=d-1
    P,Q,M,N,I,S=model(d)
    a=sum(wedge(d,i,0,i) for i in range(1,d))/np.sqrt(m)
    n=sum(wedge(d,i,0,i+1 if i%2 else i-1) for i in range(1,d))/np.sqrt(m)
    check('sectors',M@a,a)
    check('sectors',N@n,n)
    mix=(outer(a)+outer(n))/2
    base=outer((a+n)/np.sqrt(2))
    finals=outer((-a+n)/np.sqrt(2))
    for k in [(0,),(1,),(2,),(0,1),(1,2),(0,2)]:
        check('old state distances',dist(partial(base-finals,d,k)),0.5 if k in [(0,),(2,)] else 1)
    for k in [(1,),(0,2)]:
        read=partial(base,d,k)*(m/2)
        check('old projectors',read@read,read)
        check('mix',prob(read,partial(mix,d,k)),0.5)
        for phi in np.linspace(0,2*np.pi,33):
            x=outer((np.exp(1j*phi)*a+n)/np.sqrt(2))
            check('old read probabilities',prob(read,partial(x,d,k)),(1+np.cos(phi))/2)
            for F in [P,Q]:
                check('old Bell scores',prob(F,x),(1-1/d)/4)
    for op in (P,Q,M):
        check('old dephased scores',prob(op,mix),prob(op,base))

# A positive bound for ALL extensions consistent with the indicated data.
def trial(data,d,x,J,h,phi,exact=True):
    P,Q,M,N,I,S=data
    p,q=prob(P,x),prob(Q,x)
    w,t=prob(M,x),prob(J,M@x@M)
    eps=max(0,prob(J,x))
    lower=(np.sqrt(max(0,p))-np.sqrt(max(0,q)))**2/(2-2/d)
    check('weight inequality',max(0,lower-w))
    check('support inequality',max(0,w*(h-1)/(d-1)-t))
    U=I+(np.exp(1j*phi)-1)*M
    check('unitarity',dag(U)@U,I)
    check('exchange',U@S,S@U)
    y=U@x@dag(U)
    observed=prob(J,y)
    bnd=4*np.sin(phi/2)**2*lower*max(h-1,0)/(d-1)
    check('near-empty bound',max(0,max(0,np.sqrt(bnd)-np.sqrt(eps))**2-observed))
    if exact:
        check('empty support',J@x)
        check('coherence cancellation',J@M@x@N@J,-J@M@x@M@J)
        check('response',observed,4*np.sin(phi/2)**2*t)
        check('exact lower bound',max(0,bnd-observed))
        dephased=M@x@M+(I-M)@x@(I-M)
        check('dephased response',prob(J,U@dephased@dag(U)),2*t)
    return p,q,w,t,observed,bnd

def rank_checks():
    n=0
    for d in range(3,7):
        data=model(d)
        for r in range(1,d-1):
            h=d-r
            R=np.diag([1.]*r+[0.]*h)
            J=lift_b(np.eye(d)-R,d)
            X=sum(3*basis(d,i,i,d-1)+basis(d,d-1,i,i) for i in range(r))/np.sqrt(10*r)
            for phi in [0,np.pi/2,np.pi,1.173]:
                p,q,w,t,obs,bnd=trial(data,d,outer(X),J,h,phi)
                check('saturation',obs,bnd)
                check('input scores',[p,q],[.9*r/d,.1*r/d])
                if d==3 and phi==np.pi:
                    check('qutrit',[p,q,w,t,obs],[.3,1/30,.1,.05,.2])
                n+=1
            for rep in range(5):
                V=change(d)
                B=lift_b(V@R@dag(V),d)
                z=rng.normal(size=(d**3,4))+1j*rng.normal(size=(d**3,4))
                z=B@z
                x=z@dag(z)/np.linalg.norm(z)**2
                phi=rng.uniform(0,2*np.pi)
                trial(data,d,x,data[4]-B,h,phi)
                noisy=.99999*x+.00001*data[4]/(d**3)
                trial(data,d,noisy,data[4]-B,h,phi,False)
                n+=2
            # The frame change is applied jointly to A, B, C and to the physical effect.
            V=change(d)
            G=np.kron(V,np.kron(V.conj(),V))
            p,q,w,t,obs,bnd=trial(data,d,outer(G@X),G@J@dag(G),h,np.pi)
            check('basis change',obs,bnd)
            n+=1
    return n

def controls():
    d=3
    data=model(d)
    J=lift_b(np.diag([0,1,1]),d)
    for sign,expected in [(1,0),(-1,1)]:
        x=(basis(d,0,0,1)+sign*basis(d,1,0,0))/np.sqrt(2)
        rec=trial(data,d,outer(x),J,2,np.pi)
        check('equal scores',[rec[0],rec[1],rec[4]],[1/6,1/6,expected])
    # Only one initially empty direction, so unequal scores need not populate it.
    x=sum(outer((3*basis(d,i,i,2)+basis(d,2,i,i))/np.sqrt(10)) for i in [0,1])/2
    z=trial(data,d,x,lift_b(np.diag([0,0,1]),d),1,np.pi)
    check('one empty level',[z[0],z[1],z[4]],[.3,1/30,0])
    # The two opposite relative signs and their mixture have identical AB, BC marginals.
    # Here the two terms have different end values, so tracing either end eliminates the cross term.
    x,y=basis(d,0,0,1),basis(d,1,0,0)
    alternatives=[outer((3*x+s*y)/np.sqrt(10)) for s in [1,-1]]+[.9*outer(x)+.1*outer(y)]
    for alt,expect in zip(alternatives,[.2,.8,.5]):
        for pair in [(0,1),(1,2)]:
            check('same original pairs',partial(alt-alternatives[0],3,pair))
        z=trial(data,d,alt,J,2,np.pi)
        check('sharp qutrit values',z[4],expect)

def matched_four():
    d=4
    P,Q,M,N,I,S=model(d)
    def state(s):
        x=(wedge(d,1,0,1)+s*wedge(d,2,3,2))/np.sqrt(2)
        y=(wedge(d,2,0,2)-s*wedge(d,1,3,1))/np.sqrt(2)
        return (outer(x)+outer(y))/2
    x,y=state(1),state(-1)
    delta=x-y
    for k in combinations(range(3),2):
        check('all pairs initially equal',partial(delta,d,k))
    def e(i,j):
        return wedge(d,i,j,0).reshape(d,d,d)[:,0,:].ravel()
    # Fixed positive-eigenvalue read for phase pi/2, independent of the sign.
    T=sum(outer((e(i,0)+sign*1j*e(i,3))/np.sqrt(2)) for i,sign in [(1,1),(2,-1)])
    swap=np.eye(16).reshape(4,4,16).transpose(1,0,2).reshape(16,16)
    check('invariant AC read',swap@T@swap,T)
    for phi in np.linspace(0,2*np.pi,33):
        U=I+(np.exp(1j*phi)-1)*M
        diff=U@delta@dag(U)
        check('four-level global preservation',dist(diff),1)
        for i in range(3):
            check('all singles matched',partial(diff,d,(i,)))
        ac=partial(diff,d,(0,2))
        check('four-level distance',dist(ac),2*abs(np.sin(phi))/3)
        check('four-level fixed read',prob(T,ac),2*np.sin(phi)/3)
        for a in (x,y):
            check('four-level prepared symmetry',S@a@S,a)
            for F in (P,Q):
                check('four-level Bell scores',prob(F,U@a@dag(U)),1/8)
        deph=M@delta@M+(I-M)@delta@(I-M)
        check('matched phase removal',partial(U@deph@dag(U),d,(0,2)))


def consequence():
    # A fixed center phase on its predefined empty subspace, between the same two reflections.
    P,Q,M,N,I,S=model(3)
    J=lift_b(np.diag([0.,1.,1.]),3)
    U=I-2*M
    V=I-2*J
    overall=U@V@U
    check('sequence unitary',dag(overall)@overall,I)
    check('sequence symmetry',overall@S,S@overall)
    x,y=basis(3,0,0,1),basis(3,1,0,0)
    for t in np.linspace(0,2*np.pi,33):
        vec=(3*x+np.exp(1j*t)*y)/np.sqrt(10)
        check('coherent pair swap',overall@vec,(3*y+np.exp(1j*t)*x)/np.sqrt(10))
        check('omit center phase',U@U@vec,vec)
        check('center alone',V@vec,vec)
        check('sequence pair scores',[prob(F,outer(overall@vec)) for F in (P,Q)],[1/30,.3])
    check('quiet control',overall@(x+y),x+y)
    plus=(3*x+y)/np.sqrt(10)
    minus=(3*x-y)/np.sqrt(10)
    for v,expect in [(plus,.2),(minus,.8)]:
        check('center spectrum',np.linalg.eigvalsh(partial(outer(U@v),3,(1,))),[0,.2,.8])
        check('second pass',(np.vdot(U@v,V@U@v)).real,1-2*expect)
    # Same action on the active space, distinct extensions to its complement.
    for phi in [0,0.37,np.pi/2,np.pi]:
        for gamma in [0,0.37,np.pi/2,np.pi]:
            gate0=I+(np.exp(1j*phi)-1)*M
            gate_alt=gate0+(np.exp(1j*gamma)-1)*N
            check('completion unitary',dag(gate_alt)@gate_alt,I)
            check('same action on K',(gate_alt-gate0)@(P+Q))
            for v,scale in [(plus,.2),(minus,.8)]:
                out=outer(gate_alt@v)
                check('completion law',prob(J,out),scale*np.sin((phi-gamma)/2)**2)
                if phi==gamma:
                    check('unchanged B',partial(out-outer(v),3,(1,)))
    # Same final read of AB/BC for the two signs does not consume the sign itself.
    # If the first reflection is followed by a partial center phase, the relative phase is measurable for conjugate inputs.
    Vhalf=I+(1j-1)*J
    gate=U@Vhalf@U
    check('partial unitary',dag(gate)@gate,I)
    for sign in (1,-1):
        v=(3*x+sign*1j*y)/np.sqrt(10)
        check('matched partial response',[prob(F,outer(gate@v)) for F in (P,Q)],
              [(0.5+sign*0.3)/3,(0.5-sign*0.3)/3])

if __name__ =="__main__":
    for d in (3,5,7,9):
        earlier(d)
    count=rank_checks()
    controls()
    matched_four()
    consequence()
    print("PASS. Earlier model, rank bound, controls, matched example, coherent use and extensions.")
    print("Rank-bound cases including rotations and noise:",count)
    print("Largest absolute residual: %.3g" % max(residual.values()))
    print("Qutrit center probabilities at pi: 0.2, 0.8 and 0.5.")
    print("Four-level AC trace distance at pi/2: 2/3.")
