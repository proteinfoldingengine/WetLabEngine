"""Symbolic verification with SymPy. Run with assertions enabled."""
from itertools import product
import sympy as s

R, rt, eye = s.Rational, s.sqrt, s.eye
I = eye(3)
J = range(4)
N = [s.Matrix(v)*s.Matrix(v).T/3 for v in
     ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
P = [I-n for n in N]
k = R(3,8)
units = [I[:,i]*I[:,j].T for i,j in product(range(3),repeat=2)]


def zero(a):
    return all(s.simplify(s.expand(x))==0 for x in a)


def lin(a):
    return sum((x*p for x,p in zip(a,P)),s.zeros(3))


def phi(x):
    return k*sum((p*x*p for p in P),s.zeros(3))


def table():
    words = [w for n in range(5) for w in product(J,repeat=n)]
    native = {():I}
    for w in words[1:]:
        p=P[w[-1]]
        native[w]=k*p*native[w[:-1]]*p
    mass={w:s.trace(a)/3 for w,a in native.items()}
    assert len(mass)==341 and min(mass.values())>0
    for w in words[:85]:
        assert sum(mass[w+(j,)] for j in J)==mass[w]
    small=words[:21]
    G=s.Matrix([[3*mass[u+v[::-1]] for v in small] for u in small])
    assert all(G[i,j]==s.trace(native[u]*native[v].T)
               for i,u in enumerate(small) for j,v in enumerate(small))
    block=[small.index(w) for w in ((0,0),(1,1),(2,2),(3,3),(0,1),(0,2))]
    minor=G.extract(block,block).det()
    assert G.rank()==6 and minor==3**6*R(9,2**51)
    for i in J:
        assert native[i,i]==k*native[i,]
        assert phi(native[i,])==R(5,6)*native[i,]+I/24
        a=G[small.index((i,i)),:]-k*G[small.index((i,)),:]
        b=sum((G[small.index((i,j)),:] for j in J),s.zeros(1,21))
        b-=R(5,6)*G[small.index((i,)),:]+G[0,:]/24
        assert zero(a) and zero(b)
    S=s.Matrix.hstack(*(phi(e).reshape(9,1) for e in units))
    assert (6*S-5*eye(9)).rank()==6
    assert all(phi(e+e.T)==R(5,6)*(e+e.T) for e in units if s.trace(e)==0)
    assert S.trace()==6
    print('native words 341, reversed-prefix identities 441, Gram rank 6, minor',minor)
    print('all eight transfer identities, eigenspace dimension 3, map trace 6')

    # Full-rank alternative with the same two-letter table.
    T=[-n+s.I*I/rt(3) for n in N]  # actual operators include sqrt(k)
    for t,n in zip(T,N):
        assert zero(k*t.H*t-(I/8+k*n)) and s.simplify(t.det())!=0
    for e in units:
        assert zero(k*sum((t*e*t.H for t in T),s.zeros(3))-phi(e))
    h={():I}
    for w in words[1:85]:
        t=T[w[-1]]
        h[w]=(k*t*h[w[:-1]]*t.H).expand()
        if len(w)<=2:
            assert s.simplify(s.trace(h[w])/3-mass[w])==0
    for i in J:
        assert s.simplify(s.trace(h[i,i,i])/3)==R(11,256)
        assert mass[i,i,i]==R(9,256)
    print('full-rank alternative matches all 16 pair probabilities, triple repeats 11/256 vs 9/256')
    return native


def comparisons(native):
    x,y=[native[i,0]/s.trace(native[i,0]) for i in (1,2)]
    gram=lambda r:s.Matrix(4,4,lambda a,b:k*s.trace(P[a]*r*P[b]))
    gx,gy=gram(x),gram(y)
    target=[s.diag(45,41,17,17)/120,s.diag(45,17,41,17)/120]
    e0,e1,e2,e3=[eye(4).row(i) for i in J]
    sym,anti=(e1+e2)/rt(2),(e1-e2)/rt(2)
    r,f=rt(60601),rt(16250077)
    z=(r+s.I*rt(55680))/341
    A=(7*e0+174*rt(2)*sym)/r
    B=(174*rt(2)*e0-7*sym)/r
    W=s.Matrix.vstack((14*r*A+2091*e3)/f,(B+z*anti)/rt(2),
                      (B-z*anti)/rt(2),(2091*A-14*r*e3)/f)
    assert zero(W*W.H-eye(4))
    for G,D in zip([gx,gy],target):
        assert zero((W*G*W.H-D).diagonal())
    factors=(f,2*r,2*r,f*r)
    expect=(97179012784,-16*(17*r**2*z**2+270375)/3,
            -16*(17*r**2*z**2+270375)/3,R(350011564863904016,3))
    for i in J:
        det=(factors[i]*lin(W.row(i))).det()
        assert s.simplify(det-expect[i])==0 and s.simplify(det)!=0
    print('exact pair match: (45,41,17,17)/120 and (45,17,41,17)/120, all four invertible')

    a=e1-e2
    b=6*e0+3*e1+3*e2+4*e3
    v,w=(a+b/rt(35))/2,(a-b/rt(35))/2
    c=(e0-e1-e2)/rt(3)
    d=(4*e0+2*e1+2*e2-9*e3)/rt(105)
    M=s.Matrix.vstack(v+c,v-c,w+d,w-d)/rt(2)
    assert zero(M*M.T-eye(4))
    assert zero((M*(gx-gy)*M.T).diagonal()-rt(35)*s.Matrix([[1,1,-1,-1]])/30)
    assert (gx-gy).rank()==2 and (gx-gy)**3==R(35,225)*(gx-gy)
    for i in J:
        det=s.expand(lin(rt(2)*M.row(i)).det())
        u1,u2=((R(10168,99225)*rt(35),R(4052,8505)*rt(3)) if i<2 else
               (-R(472,19845)*rt(35),R(3196,297675)*rt(105)))
        assert s.simplify(det-(u1-(-1)**i*u2))==0 and u1**2!=u2**2
    print('maximum single-label TV sqrt(35)/15, four informative invertible operators')
    for W0 in (W,M):
        delta=(W0.H*W0-eye(4)).applyfunc(s.simplify)
        for e in units:
            assert zero(k*sum((delta[b,a]*P[a]*e*P[b] for a,b in product(J,repeat=2)),s.zeros(3)))
    print('all three alternatives agree on the unread map on all nine matrix units')


if __name__=='__main__':
    comparisons(table())
