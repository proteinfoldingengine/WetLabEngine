"""The exact archived real family and both balanced members.
invariants.py in the same directory verifies all inherited blob IDs.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
with redirect_stdout(StringIO()):
    src = runpy.run_path(str(Path(__file__).with_name("invariants.py")))
same, S, ix, lift, F, D, flip, read, inert, classify, prob, adj = [
    src[key] for key in ("same","S","ix","lift","F","D","flip","read",
                          "inert","classify","prob","adj")]
q = np.sqrt(.5)
I = np.eye(4)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
P,Q = np.kron(Y,Z),np.kron(Z,Y)
same(P@Q,F)
same(Q@P,F)
same(P@P,I)
same(Q@Q,I)
x0,x1,x2,x3 = I
A,B = q*(x0+x3),q*(x1+x2)
tag = q*np.array([0,1,1])
cover = np.diag([1,0,0,1])
s = np.array([int(t.count(3)==1) for t in S])/2
d = np.eye(9)[S.index((3,3))]
probes = [q*(s+sign*1j*d) for sign in (1,-1)]
target = [q*(A+sign*1j*B) for sign in (1,-1)]
j = np.eye(9)[:,ix]
quad = 1j*(np.outer(d,s)-np.outer(s,d))

def stock(u,v):
    return lift(u,v).reshape(9,3,9)[ix]
def output(V,z):
    return np.einsum('ati,i->at',V,z)
def chart(V,z):
    M = output(V,z)
    return M@adj(M)
def distance(rho,sigma):
    return np.linalg.norm(rho-sigma,ord="nuc")/2

V0 = stock(0,1)
def verify(u,v):
    m,n = v,-u
    V = stock(u,v)
    same(V,inert(m,n))
    W = V0.astype(complex)
    for a,g in ((1,P),(2,Q)):
        W[:,a,:] = (m*I-1j*n*g)@W[:,a,:]
        same(read(V,g),j@g@j.T+quad)
    same(W,V)
    same(read(V,F),flip)
    for sign,z,y in zip((1,-1),probes,target):
        M = output(V,z)
        same(M,(m-sign*1j*n)*np.outer(y,tag))
        same(M.T@M.conj(),np.outer(tag,tag))
        same(abs(y)**2,np.ones(4)/4)
        same(P@y,sign*y)
        same(Q@y,sign*y)
        # The leaves separately have maximally mixed terminal marginals.
        L = y.reshape(2,2)
        same(L@adj(L),np.eye(2)/2)
        same(L.T@L.conj(),np.eye(2)/2)
    same(distance(*[chart(V,z) for z in probes]),1)
    return V
six=[verify(u,v) for u,v in [(1,0),(0,1),(.6,.8),(.8,.6),(q,q),(q,-q)]]
for angle in np.arange(101)*2*np.pi/101:
    verify(np.cos(angle),np.sin(angle))
classify("Six archived real lifts",six,(12,3))
classify("Two archived balanced lifts",six[-2:],(11,3))
for V in six[-2:]:
    same(read(V,D),j@D@j.T)
print("Six archived lifts and 101 real angles checked. Both P and Q recover the sign.")
print("Both leaf marginals I/2. Tag identical. Every terminal has probability 1/4.")

# Change the relative phase of the resolution amplitudes.
C = inert(q,1j*q)
same(prob(C),prob(six[-1]))
for z,y in zip(probes,(1j*B,A)):
    same(output(C,z),np.outer(y,tag))
    same(adj(y)@P@y,0)
    same(adj(y)@Q@y,0)
same(np.array([np.trace(cover@chart(C,z)) for z in probes]),[0,1])
print("Complex legal control: both signs have P=Q=0 in expectation. Cover-1 probabilities 0 and 1.")

# Extra flag records whether both were duplicated. Singleton duplicate
# columns use the negative h superposition. Terminal outcomes are unchanged.
L = np.pad(six[-1],((0,0),(0,1),(0,0)))
L[:,:,-1]=0
L[:,3,-1]=.5
same(read(L,I),np.eye(9))
same(prob(L),prob(six[-1]))
same(distance(*[chart(L,z) for z in probes]),0)
outputs = [output(L,z) for z in probes]
same(distance(*[a.T@a.conj() for a in outputs]),1)
print("Independent flags: sign trace distances chart 0, tag 1, global 1.")
print("PASS")
