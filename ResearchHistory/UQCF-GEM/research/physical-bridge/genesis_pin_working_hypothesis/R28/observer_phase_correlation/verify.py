import sympy as s
from itertools import combinations

# Fixed-v binary dilation control; not the full Haar instrument.
phases=[1,-1,s.I,-s.I,(3+4*s.I)/5,(3-4*s.I)/5]
# Ensure rational exact values, including Python integer entries.
phases=list(map(s.sympify,phases))
counts=dict(states=0,pairs=0,endpoints=0)
for d in (3,4,9):
    v=s.eye(d)[:,0]; w=s.eye(d)[:,1]
    Q=v*v.H; P=s.eye(d)-Q
    W=s.kronecker_product(P,s.Matrix([1,0]))+s.kronecker_product(Q,s.Matrix([0,1]))
    assert W.H*W==s.eye(d)
    J0=s.kronecker_product(s.eye(d),s.diag(1,0)); J1=s.eye(2*d)-J0
    def marginals(T):
        A=s.Matrix(d,d,lambda i,j:sum(T[2*i+k,2*j+k] for k in range(2)))
        B=s.Matrix(2,2,lambda i,j:sum(T[2*k+i,2*k+j] for k in range(d)))
        return A,B
    for a,b in [(s.Rational(3,5),s.Rational(4,5)),(s.Rational(5,13),s.Rational(12,13)),(s.sqrt(2)/2,s.sqrt(2)/2),(s.S.One,s.S.Zero),(s.S.Zero,s.S.One)]:
        states=[]
        for z in phases:
            u=a*v+b*z*w
            R=s.simplify((s.eye(d)-u*u.H)/(d-1)); T=s.simplify(W*R*W.H)
            A,B=map(s.simplify,marginals(T)); D=s.simplify(J0*T*J0+J1*T*J1)
            assert s.simplify(W.H*T*W-R)==s.zeros(d)
            assert A==s.simplify(P*R*P+Q*R*Q)
            assert B==s.diag((d-2+a*a)/(d-1),b*b/(d-1))
            states.append((z,R,T,A,B,D));counts['states']+=1
        for x,y in combinations(states,2):
            z,R,T,A,B,D=x; zz,RR,TT,AA,BB,DD=y
            assert (A,B,D)==(AA,BB,DD)
            delta=s.simplify(T-TT); dr=s.simplify(R-RR)
            q=s.simplify(a*a*b*b*(z-zz)*s.conjugate(z-zz)/(d-1)**2)
            assert s.simplify(s.trace(delta*delta)-2*q)==0
            assert s.simplify(s.trace(dr*dr)-2*q)==0
            # Exact rank-two certificate: Hermitian traceless matrix, rank <= 2,
            # squared trace = 2q, so trace distance is sqrt(q).
            assert delta==delta.H and s.trace(delta)==0
            assert delta.rank()==(0 if q==0 else 2)
            assert s.simplify(J0*delta*J0+J1*delta*J1)==s.zeros(2*d)
            counts['pairs']+=1
            if a*b==0: counts['endpoints']+=1; assert q==0
            if d==9 and a==b and z==1 and zz==-1: assert q==s.Rational(1,64)
print(counts)
print('PASS: joint distance preserved; both marginals and flag-dephased joint state collide; inverse recovers input; d=9 extremal distance 1/8.')
