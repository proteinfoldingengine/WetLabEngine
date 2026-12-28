from itertools import product
import sympy as S
from hashlib import sha256

R=S.Rational; I=S.I; rt=S.sqrt
# Each tuple is (cos theta/2, sin theta/2).
angles=[(1,0),(rt(2+rt(2))/2,rt(2-rt(2))/2),(rt(2)/2,rt(2)/2),(2/rt(5),1/rt(5)),(3/rt(10),1/rt(10))]
dims=(2,2,2,3) # W X A E

def simp(x): return S.simplify(S.expand(x))
def eq(A,B): return A.shape==B.shape and all(simp(x)==0 for x in A-B)
def idx(t,ds):
    n=0
    for v,d in zip(t,ds): n=n*d+v
    return n

def trace(amp,keep):
    ds=[dims[j] for j in keep]; n=S.prod(ds)
    groups={}
    for k,val in amp.items():
        rest=tuple(k[j] for j in range(4) if j not in keep)
        a=groups.setdefault(rest,S.zeros(n,1)); a[idx([k[j] for j in keep],ds)]+=val
    return sum((v*v.conjugate().T for v in groups.values()),S.zeros(n)).applyfunc(simp)

def fixture(a,b,p,swap,phase,rot):
    c=simp(a*a-b*b); s=simp(2*a*b)
    v=[S.Matrix([a,-b]),S.Matrix([b,a])]
    U=S.Matrix([[c,-s],[s,c]]) if rot else S.eye(2)
    amp={}
    for x in range(2):
        xx=x^swap; z=I if x==1 and phase else 1
        amp[0,xx,x,2]=z*rt(p/2)
        for e,j in product(range(2),repeat=2):
            amp[1,xx,j,e]=simp(z*rt((1-p)/2)*U[e,x]*v[e][j])
    return amp,v,c,s,U

def Aconditional(amp,x):
    return (trace({k:v for k,v in amp.items() if k[0]==1 and k[1]==x},[2])).applyfunc(simp)

def gap2(r0,r1):
    d=r0-r1
    return simp(S.trace(d*d)/2)

def witness(amp,v,x,p,swap):
    # O=sum_j |1,v_j><0,u_j|+h.c.  Conditional expectation in normalized X=x sector.
    cross=0
    for j in range(2):
        q=sum(S.conjugate(v[j][a])*amp.get((1,x,a,j),0) for a in range(2))
        cross+=S.conjugate(amp.get((0,x,j,2),0))*q
    return simp(4*S.re(cross))

def run():
    records={}
    for k,p,swap,phase in product(range(5),[R(1,4),R(1,2),R(3,4)],range(2),range(2)):
        a,b=angles[k]; f,v,c,s,U=fixture(a,b,p,swap,phase,False); g,_,_,_,_=fixture(a,b,p,swap,phase,True)
        for h in (f,g):
            assert simp(sum(z*S.conjugate(z) for z in h.values())-1)==0
            assert eq(trace(h,[0,1]),S.kronecker_product(S.diag(p,1-p),S.eye(2)/2))
            assert eq(trace(h,[0,2]),S.kronecker_product(S.diag(p,1-p),S.eye(2)/2))
        for keep in ([0,2],[0,3],[2,3]): assert eq(trace(f,keep),trace(g,keep))
        # Independently derived cross-block formula: WA cross 0; WE cross column e2.
        want=S.zeros(6); want[2,2]=p; want[3,3]=want[4,4]=(1-p)/2
        w=rt(p*(1-p))/2*a
        for j in (3,4): want[j,2]=want[2,j]=w
        assert eq(trace(f,[0,3]),want)
        # Coherent WAE differs unless rotation is identity; diagonal evidence matches.
        F=trace(f,[0,2,3]); G=trace(g,[0,2,3]); assert eq(F,G)==(k==0)
        assert eq(S.diag(*F.diagonal()),S.diag(*G.diagonal()))
        assert eq(F[:6,:6],G[:6,:6]) and eq(F[6:,6:],G[6:,6:])
        ds=[]; fs=[]
        for h,z in ((f,S.Integer(1)),(g,simp(c*c-s*s))):
            r0=Aconditional(h,swap)/( (1-p)/2); r1=Aconditional(h,1^swap)/((1-p)/2)
            assert simp(gap2(r0,r1)-z*z)==0
            fixed=simp((r0[0,0]-r1[0,0])); assert simp(fixed-c*z)==0
            ds.append(str(simp(z*z)));fs.append(str(fixed))
            target_w=simp(2*rt(p*(1-p))*(1 if h is f else c))
            assert all(simp(witness(h,v,x,p,swap)-target_w)==0 for x in range(2))
        if k==1: assert ds==['1','0'] and fs[1]=='0'
        key=(k,str(p),swap,phase); records[key]=(tuple(ds),tuple(fs))
    keys=set(product(range(5),['1/4','1/2','3/4'],range(2),range(2)))
    assert set(records)==keys and len(records)==60
    def validate(rows):
        return len(rows)==len(records) and len(dict(rows))==len(rows) and dict(rows)==records
    rows=list(records.items()); assert validate(rows)
    assert not validate(rows[:-1]); assert not validate(rows[:-1]+[rows[0]])
    assert not validate(rows[:-1]+[((99,'1/2',0,0),rows[-1][1])]); assert not validate(rows[:-1]+[(rows[-1][0],('wrong',))])
    print('60 canonical exact fixtures; every WA, WE, AE marginal matches; full WAE separates nonidentity rotations')
    print('WX/WA products; W-dephased WAE and all diagonal WAE evidence match; normalized pure wholes')
    print('theta=pi/4: D1=1 versus 0; fixed decoder contrast sqrt(2)/2 versus 0')
    print('fixed three-factor witness target-neutral in both alternatives; 4 corrupt record controls rejected')
    print('record digest',sha256(repr(rows).encode()).hexdigest())
    print('No physical occurrence or history tested; exact same never-read whole remains admissible.')

if __name__=='__main__':run()
