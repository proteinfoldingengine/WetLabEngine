"""Exact finite checks. Python 3.10+ standard library only."""
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from itertools import product, combinations
from pathlib import Path
from hashlib import sha256
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
parent = Path(__file__).resolve().parents[1] / "boundary" / "check.py"
assert sha256(parent.read_bytes()).hexdigest() == "1f249a25e5c704c3e1490f9304fd35216d7538c9f097606e743687fad8970deb"
sys.path.insert(0, str(parent.parent))
from check import blocks, support, sparse_dot

ids = list(range(1, 34))
l, r = sorted(blocks(ids, [(i, i+1) for i in range(1, 33) if i!=16]), key=len)
l, r = sorted(l), sorted(r)
pairs = list(product(l,r))
rays = support(l,r)
norms = [sparse_dot(v,v) for v in rays]
su,sv = norms[2],norms[1]
a,b = Q(su,su+sv),Q(sv,su+sv)
n = {i:Q(i*i,su+sv) for i in ids}
maskL = sum(1<<i for i in l)
assert len(pairs)==272 and (a,b)==(Q(8,67),Q(59,67))

# Gaussian rational arithmetic for unambiguous complex comparisons.
one=(Q(1),Q(0))
zero=(Q(0),Q(0))
def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def conj(x):
    return x[0],-x[1]
def phase(k):
    return (Q(1-k*k,1+k*k),Q(2*k,1+k*k))
def norm2(x):
    return x[0]**2+x[1]**2
def dist2(x,y):
    return norm2((x[0]-y[0],x[1]-y[1]))

def erase(i,m,weights):
    if not (m>>i)&1:
        return None, zero
    z=one
    for j,w in weights.items():
        if (m>>j)&1:
            z=mul(z,w)
    return m^(1<<i),z

def audit_phases():
    patterns=[
        ('commuting',[one]*16,[one]*17),
        ('sign',[(-1,0)]*16,[one]*17),
        ('imaginary',[(0,1)]*16,[one]*17),
        ('complex',[(Q(3,5),Q(4,5))]*16,[one]*17),
        ('single change',[(-1,0)]+[one]*15,[one]*17),
        ('varying',[phase(i) for i in l],[phase(j) for j in r])]
    rects=checks=0
    mixed=0
    W={**rays[1],**rays[2]}
    for name,wl,tr in patterns:
        w,t=dict(zip(l,wl)),dict(zip(r,tr))
        q={}
        assert all(norm2(x)==1 for x in wl+tr)
        # On the four unnormalized support rays check constant images up to
        # coefficients i or j, with the partner string held fixed.
        for group,twist in [(l,t),(r,w)]:
            for ray in rays:
                reference=None
                for i in group:
                    image={}
                    for m,c in ray.items():
                        out,z=erase(i,m,twist)
                        if out is not None:
                            image[out]=mul(z,(Q(c,i),0))
                    if reference is None:
                        reference=image
                    assert reference==image
        for i,j in pairs:
            m=(1<<i)|(1<<j)
            # Only the ij component of the doubly occupied ray survives.
            jfirst,z=erase(j,m,w)
            ifirst,h=erase(i,m,t)
            vac1,x=erase(i,jfirst,t)
            vac2,y=erase(j,ifirst,w)
            assert vac1==vac2==0
            xy,yx=mul(x,z),mul(y,h)
            q[i,j]=mul(xy,conj(yx))
            assert xy==mul(q[i,j],yx)
            assert q[i,j]==mul(w[i],conj(t[j]))
            assert dist2(xy,yx)==2*(1-q[i,j][0])
            assert a*b*Q(rays[3][m]**2,norms[3])==n[i]*n[j]
            checks+=1
            # On W, evaluate both matrix elements with a right adjoint.
            # A right creation on an empty bit uses the conjugate erasure
            # coefficient on its image. Only the i ket can survive.
            def mixed_expect(order):
                total=zero
                for start,c in W.items():
                    current=start
                    amp=one
                    for op in order:
                        if op=='A':
                            current,g=erase(i,current,t)
                            if current is None:
                                break
                        else:
                            if (current>>j)&1:
                                break
                            current |= 1<<j
                            _,g=erase(j,current,w)
                            g=conj(g)
                        amp=mul(amp,g)
                    else:
                        weight=Q(c*W.get(current,0),su+sv)
                        total=tuple(s+weight*y for s,y in zip(total,amp))
                return total
            ref=mixed_expect('AB')
            alternative=mixed_expect('BA')
            assert ref==(Q(i*j,su+sv),0)
            assert alternative==mul(conj(q[i,j]),ref)
            mixed+=1
        for i,k in combinations(l,2):
            for j,h in combinations(r,2):
                assert mul(q[i,j],q[k,h])==mul(q[i,h],q[k,j])
                rects+=1
        # On the double ray, test each original edge after one opposite
        # lowering, removing the known factors i*j from the amplitudes.
        def double_image(first,second,weights,other):
            result={}
            for m,c in rays[3].items():
                mid,x=erase(first,m,weights)
                if mid is None:
                    continue
                end,y=erase(second,mid,other)
                if end is not None:
                    assert end not in result
                    result[end]=mul((Q(c,first*second),0),mul(x,y))
            return result
        preserved=0
        for side,first,weights,other in [(l,r[0],w,t),(r,l[0],t,w)]:
            images=[double_image(first,k,weights,other) for k in side]
            preserved+=sum(x==y for x,y in zip(images,images[1:]))
        assert preserved==sum(x==y for v in [wl,tr] for x,y in zip(v,v[1:]))
        assert (preserved==31)==(len(set(q.values()))==1)
        print(name,'| distinct ratios',len(set(q.values())),'| equalities preserved',preserved,'/ 31')
    print('Pair checks',checks,'rectangle checks',rects)
    print('Aligned state, exact mixed-order comparisons',mixed)

def audit_no_scalar():
    # One control which keeps N_j, but B_j can now change left occupations.
    # Right erasure also flips all left bits. Evaluate both orders directly.
    for i,j in pairs:
        totals=[Q(0),Q(0)]
        for k,ray in enumerate(rays):
            weight=[a*b,b*b,a*a,a*b][k]/norms[k]
            xy,yx={},{}
            for m,c in ray.items():
                if (m>>j)&1:
                    out=(m^(1<<j))^maskL
                    if (out>>i)&1:
                        xy[out^(1<<i)]=c
                    if (m>>i)&1:
                        yx[out^(1<<i)]=c
            assert sparse_dot(xy,yx)==0
            totals[0]+=weight*sparse_dot(xy,xy)
            totals[1]+=weight*sparse_dot(yx,yx)
        assert totals==[(1-n[i])*n[j],n[i]*n[j]] and min(totals)>0
    print('Opposite occupation may change: orthogonal nonzero orders for 272 pairs')

def audit_family():
    # Exact weighted four-ray states. Central minor saturation supplies
    # c^2 for each chosen double occupation, avoiding irrational rounding.
    count=0
    for k in range(101):
        d=a*k/100
        diag=[d,b-d,a-d,d]
        assert min(diag)>=0 and sum(diag)==1
        assert (diag[2]+d,diag[1]+d)==(a,b)
        bound=(a-d)*(b-d)
        for scale in [Q(0),Q(1,3),Q(1)]:
            z2=scale**2*bound
            overlap2=z2/(a*b)
            discriminant=(a-b)**2+4*a*b*overlap2
            assert 0<=overlap2<=1 and 0<=1-2*d
            assert (1-2*d)**2>=discriminant
            assert ((1-2*d)**2==discriminant)==(z2==bound)
            if overlap2==1:
                assert d==0
            count+=1
    print('Feasible occupation and overlap cases',count)
    # Coherent superposition of the two singly occupied support rays.
    # The relative coefficient is real positive in this control.
    W={**rays[1],**rays[2]}
    assert sum(z*z for z in W.values())==su+sv
    for i,j in pairs:
        for index in (i,j):
            out={m^(1<<index):Q(z,index) for m,z in W.items() if m>>index&1}
            assert out=={0:1}
        assert not any((m>>i)&(m>>j)&1 for m in W)
    print('Exact alignment: both orders vanish on all 272 pairs')
    print('At d=0 the incoherent mixture also has zero double action')
    with localcontext() as ctx:
        ctx.prec=40
        for value in ['0','0.90','0.99','0.999','1']:
            c=Decimal(value)
            ab=Decimal((a*b).numerator)/(a*b).denominator
            ratio=2*(1-c*c)/(1+(1-4*ab*(1-c*c)).sqrt())
            print('Alignment',value,'| max squared difference / independent maximum',format(ratio,'.9f'))

if __name__=='__main__':
    audit_phases()
    audit_no_scalar()
    audit_family()
    print('PASS')
