"""Exact R27 passive refactorization and rank checks. Keep assertions enabled."""
import contextlib,io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from native_link import J,W,Q,H,I,kron,tok,original,check_zero
E=s.eye(9)
starts=[0,1,4]
L=kron(E[:,starts],I)
D=J[:,3:]-L[:,3:]
# Reflection on differences of frames, with scalar sector left fixed.
U=s.eye(27)-2*D*(D.H*D).inv()*D.H
U=U.applyfunc(s.radsimp).applyfunc(s.simplify)
check_zero(U.H*U-s.eye(27))
check_zero(U*J-L)
K=E[:,starts]*E[:,starts].H
check_zero(U*Q*U.H-kron(E-K,I))
for idx in ([0],[1,2,3],[4,5,6,7,8]):
    S=kron(E[:,idx]*E[:,idx].H,I)
    check_zero(U*S-S*U)
print('Unitary frame change, all three sector projectors and transformed exterior verified.')
arms=[J*kron(original[:,j]/s.sqrt(72),I) for j in range(4)]
for j,w in enumerate(arms):
    for k,z in enumerate(arms):
        check_zero((U*w).H*(U*z)-(original[:,j].H*original[:,k])[0]*I/72)
    assert tok(w*w.H/3).rank()==9
    t=(U*w).applyfunc(s.simplify)
    assert tok(t*t.H/3).rank()==1
    check_zero(sum((w[3*i:3*i+3,:]*w[3*i:3*i+3,:].H for i in range(9)),s.zeros(3))-I)
print('All 16 matrix overlaps preserved. Token ranks 9 -> 1 for all four writers.')
algebra=[original[:,j]*original[:,j].H for j in range(4)]
assert s.Matrix.hstack(*[(x*y).reshape(9,1) for x in algebra for y in algebra]).rank()==9
print('Occupied coefficient algebra dimension 9.')
def closure(w):
    return s.Matrix.hstack(*[kron(E,I[:,i]*I[:,j].T)*w for i in range(3) for j in range(3)])
for w in [W,(U*W).applyfunc(s.simplify)]:
    slots=[w[3*i:3*i+3,:] for i in range(9)]
    channel=sum((kron(x,x.conjugate()) for x in slots),s.zeros(9))
    assert channel.rank()==9
    c=closure(w)
    assert c.rank()==3*tok(w*w.H/3).rank()
    print('Pointer channel rank',channel.rank(),'pointer closure dimension',c.rank())
# Direct 729-coordinate check using preceding cut verifier.
with contextlib.redirect_stdout(io.StringIO()):
    from joint_confinement import a,act,flatten,norm
import joint_confinement as cuts
flat=(a*U.T).applyfunc(s.simplify)
check_zero(flat*flat.H-a*a.H)
cuts.Q=kron(E-K,I)
for axes in [(0,),(1,),(2,),(3,),(0,1),(0,2),(0,3)]:
    assert norm(act(flat,flat,axes))==0
print('Fixed old records, refactored fresh pair. All seven cuts zero.')
# Rank-three endpoint, distinct pointer unitaries in distinct token slots.
M=L*s.diag(I,I[:,[1,2,0]],I[:,[2,0,1]])
w3=M*kron(original[:,0]/s.sqrt(72),I)
assert tok(w3*w3.H/3).rank()==3
check_zero((s.eye(27)-M*M.H)*closure(w3))
print('Rank 3 attained with closure inside the occupied space.')
# Same total rank 3, now one sector uses two token directions.
X=I[:,[1,2,0]]
unit=[kron(E[:,0],I), (kron(E[:,1],I)+kron(E[:,2],X))/s.sqrt(2),kron(E[:,4],X*X)]
N=s.Matrix.hstack(*unit)
check_zero(N.H*N-s.eye(9))
wn=N*kron(original[:,0]/s.sqrt(72),I)
assert tok(wn*wn.H/3).rank()==3
assert ((s.eye(27)-N*N.H)*closure(wn)).rank()>0
print('Same total rank 3, sector ranks 1,2,1 give nonzero exterior closure.')
print('PASS')
