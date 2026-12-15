"""R25 continuation. Run python replay.py with NumPy and SciPy."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from itertools import permutations, combinations
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError('Enable assertions')
errors=[]
def check(a,b):
    errors.append(float(np.linalg.norm(np.asarray(a)-b)))
    assert errors[-1]<2e-12,errors[-1]
def td(a,b):
    return np.linalg.norm(a-b,ord='nuc')/2
def reduce(rho,keep):
    order=list(keep)+[i for i in range(3) if i not in keep]
    m=3**len(keep)
    return np.trace(rho.reshape([3]*6).transpose(order+[i+3 for i in order]).reshape(m,27//m,m,27//m),axis1=1,axis2=3)
def move(M,y):return M@y@M.conj().T
def word(t):return np.eye(27)[np.ravel_multi_index(t,(3,3,3))]
def rotate(t):return t[1:]+t[:1]
def change(t,e):
    i,j=e
    w=list(t); w[i],w[j]=w[j],w[i]
    return tuple(w)
def coherence(t,angle):
    L=np.exp(1j*angle)*np.outer(word(rotate(t)),word(rotate(rotate(t))))
    return L+L.conj().T
sites=range(3)
edges=list(combinations(sites,2))
words=list(permutations(sites))
base=sum(np.outer(word(t),word(t)) for t in words)/6
swaps={e:np.eye(27).reshape([3]*6).swapaxes(*e).reshape(27,27) for e in edges}
H=sum(swaps.values())
times=[0,.001,.127,np.pi/6,.8,np.pi/3,1.41,2*np.pi/3]
U=[expm(-1j*s*H) for s in times]
angles=[0,np.pi/4,np.pi/2,-np.pi/3]
for S in swaps.values():check(move(S,H),H)
for r in words:
 for edge in edges:
    t=change(r,edge)
    for angle in angles:
        X=(coherence(r,angle)-coherence(t,angle))/6
        Y,Z=base+X,base-X
        for y in (Y,Z):
            check(np.linalg.eigvalsh(y),[0]*23+[1/6,1/6,1/3,1/3])
            check(np.diag(np.diag(y)),base)
            for group in [(0,),(1,),(2,),*edges]:
                check(reduce(y,group),reduce(base,group))
        check(td(Y,Z),2/3)
        for s,u in zip(times,U):
            y,z=move(u,Y),move(u,Z)
            check(td(y,z),2/3)
            k=2*(1-np.cos(3*s))*np.cos(angle)/9
            for i in sites:
                diff=reduce(y-z,(i,))
                pred=k*np.diag(np.eye(3)[r[i]]-np.eye(3)[t[i]])
                check(diff,pred)
                check(reduce(y,(i,)),np.eye(3)/3+pred/2)
                check(td(reduce(y,(i,)),reduce(z,(i,))),abs(k) if i in edge else 0)
        if angle==0:
            # Remove one direct edge, preserving the other two.
            for omit in edges:
                M=H-swaps[omit]
                u=expm(-1j*np.pi/3*M)
                if r==words[0] and edge==(0,1):
                    print('omit',omit,'local distances at pi/3',np.round([td(reduce(move(u,Y),(i,)),reduce(move(u,Z),(i,))) for i in sites],9))
            # A single pair term cannot change any one-site marginal of the difference.
            for M in swaps.values():
                u=expm(-1j*.38*M)
                for i in sites:check(reduce(move(u,Y-Z),(i,)),0)
            # Curvature is a sum of cross terms between distinct swaps.
            def comm(h,a):return h@a-a@h
            for i in sites:
                check(reduce(comm(H,Y-Z),(i,)),0)
                check(reduce(-comm(H,comm(H,Y-Z))/2,(i,)),np.diag(np.eye(3)[r[i]]-np.eye(3)[t[i]]))

# Writer check in token row, token column, pointer order.
I=np.eye(3)
V=np.vstack([3*np.outer(I[j],I[i])+7*(i==j)*I for i in sites for j in sites])/np.sqrt(216)
check(V.T@V,I)
slot=np.kron(np.diag(np.eye(9)[1]),I)
def phase(sign):
    return move(np.eye(27)+(sign*1j-1)*slot,V@V.T/3)
Y,Z=phase(1),phase(-1)
check(reduce(Y,(0,1)),reduce(Z,(0,1)))
for i in sites:check(reduce(Y-Z,(i,)),0)
for s,u in zip(times,U):
    for i,sign in enumerate([-1,0,1]):
        check(reduce(move(u,Y-Z),(i,)),sign*7*np.sin(3*s)/162*np.diag([1,-1,0]))
# No postselection. The stopped instrument contains the tag-0 effect |z><z|.
# Check a nontrivial later contact into fresh qutrits at every site.
for edge in edges:
    r=words[0]; t=change(r,edge)
    X=(coherence(r,0)-coherence(t,0))/6
    u=expm(-1j*np.pi/3*H)
    swap=np.eye(9).reshape([3]*4).swapaxes(0,1).reshape(9,9)
    mix=expm(-1j*np.pi/4*swap)
    for i in sites:
        gap=reduce(move(u,2*X),(i,))
        fresh=np.trace(move(mix,np.kron(gap,I/3)).reshape([3]*4),axis1=0,axis2=2)
        check(fresh,gap/2)
        check(td(fresh,np.zeros((3,3))),2/9 if i in edge else 0)
print('Writer slot control peak TV 7/162. Added partial-swap receiver peak TV 2/9.')
print('6 words x 3 site pairs x 4 phases x 8 parameters')
print('Full checks',len(errors),'maximum residual %.3g'%max(errors))
print('Peak single site TV 4/9. Matched pooled single-site state I/3.')
print('PASS')
