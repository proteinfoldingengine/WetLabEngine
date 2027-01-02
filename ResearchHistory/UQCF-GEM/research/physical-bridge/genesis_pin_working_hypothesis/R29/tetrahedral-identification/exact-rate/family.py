"""A pair-calibrated family. The two endpoint coefficient pencils need only
be positive after mixing. This file verifies the endpoint jets and finite
interior samples exactly. It uses the opposite sign convention to the proof.
"""
import sympy as p
from sympy import Matrix as V, Rational as Q, I, sqrt, diag

S = [V(v) for v in ((-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1))]
J = p.eye(3)
Z = V([[0,0,1],[0,0,-1],[-1,1,0]])
b2,b3,b6 = sqrt(2),sqrt(3),sqrt(6)
n = -Q(129,500)+2*b3/25
o = -129*b6/1000+21*b2/100
beta = p.expand(20*o/(3*b2))
# h, j, l, m, r, t, lambda
ends = (
    (Q(1599,1400)+36*b3/175,-Q(2691,7000)+24*b3/175,
     Q(543,700)+54*b3/175,-Q(216,875)-8*b3/175,
     -3*b2/20+99*b6/1000,-9*b2/100+69*b6/1000,0),
    (Q(81,200),Q(27,1000)-3*b3/25,Q(9,100),-Q(21,250)+b3/25,
     -9*b2/200+27*b6/500,-39*b2/200+57*b6/500,-3*b6/20+7*b2/20)
)

def M(v):
    a,b,c=v
    return V([[0,c,p.conjugate(b)],[p.conjugate(c),0,a],[b,p.conjugate(a),0]])

def U(d):
    a,b,c=d
    return V([(a-b+b3*c)/sqrt(8),(b-a+b3*c)/sqrt(8),0])

def cay(x):
    # Z**3=-2Z
    return J+(x*Z+x**2*Z**2/2)/(1+x**2/2)

def clean(X):
    return X.applyfunc(p.expand)

def w(s):
    return Q(2,3)*s.cross(U(diag(*s)*Q(3,10)*Z*s))

wm=sum([w(s) for s in S],V.zeros(3,1))/4
K=[2*J]+[M(J[:,i]) for i in range(3)]

def pieces(s,idx):
    a,b,c=s
    h,j,l,m,r,t,L=ends[idx]
    z=Q(3,10)*Z*s
    u=clean(w(s)-s*s.dot(wm)+s*L)
    d1=diag(*s)*z
    d2=n*c*V([1,1,-2])
    h2=V([a*h+b*j,b*h+a*j,c*l])
    v_im=r*c*V([1,-1,0])+t*(a-b)*V([0,0,1])
    return z,u,d1,d2,h2,v_im,c*m

def jet(s,idx):
    z,u,d1,d2,h2,v_im,alpha2=pieces(s,idx)
    g=z+I*u
    p2=clean(U(d2)+beta*Z*U(d1))
    v2=Q(3,32)*Z**2*s-h2/4+I*v_im
    C2=-2*alpha2*J+diag(*d2)+M(h2+I*p2)
    C1=diag(*d1)+M(z/2+I*U(d1))
    assert clean(Q(3,16)*Z*s-z/8+I*u/2-g/2)==V.zeros(3,1)
    assert clean(C1-(g*s.T+s*g.H)/2)==V.zeros(3)
    return clean(C2-g*g.H-s*v2.H-v2*s.T+alpha2*s*s.T),u

def tilt(e):
    # Rationalize the scalar Cayley denominator before assembling entries.
    x=p.expand(beta*e)
    inv=p.radsimp(1/p.expand(1+x**2/2))
    return clean(J+(x*Z+x**2*Z**2/2)*inv)

def block(s,idx,e):
    z,u,d1,d2,h2,v_im,alpha2=pieces(s,idx)
    alpha=Q(1,4)+e**2*alpha2
    h=-s/4+e*z/2+e**2*h2
    d=e*d1+e**2*d2
    C=(Q(1,4)-2*e**2*alpha2)*J+diag(*d)+M(h+I*tilt(e)*U(d))
    v=Q(3,16)*cay(e)*s-h/4+I*(e*u/2+e**2*v_im)
    return V.vstack(V([[alpha]]).row_join(v.H),v.row_join(C)).applyfunc(p.expand)

def act(B,X):
    return clean(sum((B[i,j]*K[i]*X*K[j] for i in range(4) for j in range(4)),V.zeros(3))/6)

def verify():
    e=p.Symbol('e',real=True)
    assert Z.T==-Z and Z**3==-2*Z
    assert (cay(e).T*cay(e)-J).applyfunc(p.cancel)==V.zeros(3)
    assert cay(e).diff(e).subs(e,0)==Z and cay(e).diff(e,2).subs(e,0)==Z**2
    x,y=p.symbols('x y',real=True)
    d=V([x,y,-x-y])
    assert p.expand(2*U(d).dot(U(d))-d.dot(d))==0
    assert sum((s for s in S),V.zeros(3,1))==V.zeros(3,1)
    assert sum((s*s.T for s in S),V.zeros(3))==4*J
    assert sum((Z*s).dot(Z*s) for s in S)==16
    for idx in (0,1):
        a2=0
        ps=[pieces(s,idx) for s in S]
        for column in zip(*ps):
            if isinstance(column[0],p.MatrixBase):
                assert clean(sum(column[1:],column[0]))==V.zeros(3,1)
            else:
                assert p.expand(sum(column))==0
        for s in S:
            a,b,c=s
            L,u=jet(s,idx)
            W=V.hstack(s,V([a,-b,0]),V([a,b,-2*c]))
            D=clean(W.T*L*W)
            assert D.is_diagonal() and W.det()!=0
            if idx==0:
                assert D[0,0]==0 and D[1,1].is_positive and D[2,2].is_positive
            else:
                assert D[0,0].is_positive and D[1,1]==D[2,2]==0
            print('endpoint',idx,tuple(s),'Schur diagonal',tuple(D.diagonal()))
            # n^T K_i n for the four matrices K, before division by sqrt(6).
            v=V([2,*(-2*s/3)])
            assert V([p.trace(B*s*s.T)/3 for B in K])==v
            # Complete the square in the alpha pivot of the 4x4 pencil.
            a2+=Q(16,9)*(s.dot(u)**2+(s.T*L*s)[0])
        Slope=p.expand(Q(9,2)+Q(75,32)*a2/16)
        assert Slope==(Q(21,4)-3*b3/8,Q(51,8))[idx]
        print('endpoint',idx,'limiting ratio',Slope)
    # Verify the output formula as an identity for a generic coefficient matrix.
    h=V(p.symbols('h:3',real=True))
    x=V(p.symbols('x:3',real=True))
    y=V(p.symbols('y:3',real=True))
    t=V(p.symbols('t:3',real=True))
    a=p.Symbol('a',real=True)
    v=3*t/16-h/4+I*y
    C=(Q(3,4)-2*a)*J+diag(*d)+M(h+I*x)
    B=V.vstack(V([[a]]).row_join(v.H),v.row_join(C))
    assert clean(act(B,J)-J/4-M(t)/8+(diag(*d)+M(I*x))/6)==V.zeros(3)
    # Rank, total, all labels and exact repeats at 1/100.
    e=Q(1,100)
    outputs=[]
    rates=[]
    for t in [Q(1,4),Q(3,4)]:
        total=V.zeros(4)
        repeat=0
        G=[]
        for s in S:
            B=clean((1-t)*block(s,0,e)+t*block(s,1,e))
            assert B==B.H
            for i in range(1,5):
                assert p.expand(B[:i,:i].det(method='berkowitz')).is_positive
            total+=B
            F=act(B,J)
            z,u,d1,d2,h2,vim,m=pieces(s,0)
            d=e*d1+e**2*d2
            expected=J/4+M(cay(e)*s)/8-(diag(*d)+M(I*tilt(e)*U(d)))/6
            assert clean(expected-F)==V.zeros(3)
            G.append(F)
            repeat+=p.expand(p.trace(F.T*act(B,F)))
        assert clean(total)==p.eye(4)
        outputs.append(G)
        q=p.expand(Q(3,4)+Q(17,48)-repeat)
        assert (q-Q(68225,100000)).is_positive and (Q(131,192)-q).is_positive
        print('e=1/100, weight',t,'positive definite, q',p.N(q,15))
        rates.append(q)
    assert outputs[0]==outputs[1] and (rates[0]-rates[1]).is_positive
    print('Identical outputs, exact distinct q in the same rounding interval')

if __name__=='__main__':
    verify()
