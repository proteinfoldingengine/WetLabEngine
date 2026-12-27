"""Outward proof on two endpoint domains, using normalized rational charts."""
import json
from pathlib import Path
from mpmath import iv
from calibration import adjoint, calibration, conj, determinant, inverse, submatrix

iv.dps = 50
ctx = iv
ell,k,p,q,s,t,ya,yb,za,zb,alpha2,beta,Q,z,L = calibration(iv)
ratio = s/t
c_original = iv.matrix([p-q*ratio,ratio,0,0])
g_original = iv.matrix([p,z,conj(iv,ya),conj(iv,yb)])
span = beta.real/(-beta.imag)-iv.mpf(1)/8
norm = p*p+z*z
table = json.loads(Path(__file__).with_name("coeff.txt").read_text())
unit = iv.mpf(1000000)
wide = json.loads(Path(__file__).with_name("wide_coeff.json").read_text())


def dot(x,y):
    return (adjoint(iv,x)*y)[0,0].real


def square(z):
    return z.real**2+z.imag**2


def block(v):
    kap = iv.mpf(1)/8+v*span
    d_div_v=16*span/(1+kap**2)
    d=v*d_div_v
    u=iv.mpc(1+d,8-d*kap)/9
    B=iv.matrix([[1,q,ell,ell],[q,1,za,zb],[ell,conj(iv,za),1,u],[ell,conj(iv,zb),conj(iv,u),1]])
    P=submatrix(iv,B,[1,2,3],[1,2,3])
    pivot=1-iv.mpf(65)/81-square(za)-square(zb)+2*(za*u*conj(iv,zb)).real
    sigma_rate=d_div_v*t*t*k**4*(1-8*alpha2*kap)/(32*pivot)
    shift_rate=2*d_div_v*(beta.real+beta.imag/8)/9
    return B,P,pivot,sigma_rate,shift_rate


def direction(v, cell):
    if cell >= 16:
        lo, first = wide[cell-16]
        hi, second = wide[cell-15]
        a = (1024*v-lo)/(hi-lo)
        return [(first[i]+a*(second[i]-first[i]))/unit for i in range(4)]
    a=16*v-cell
    return [(table[cell][i]+a*(table[cell+1][i]-table[cell][i]))/unit for i in range(4)]


def displacements(v, root, shape, differentiate=False):
    a,b,c,d=shape
    f=v*(1-v)
    T=f*root
    tangent = iv.matrix([iv.mpc(-a*z,b),iv.mpc(a*p,c)])
    size = dot(tangent,tangent)/norm
    A=1+size*T**2
    fin=1-iv.j*d*T
    delta=iv.matrix([(2*tangent[0]-2*T*size*p)/A,(2*tangent[1]-2*T*size*z)/A,2*iv.j*d*g_original[2]/fin,0])
    if not differentiate:
        return delta
    der=iv.matrix([(2*tangent[0]*(1-size*T**2)-4*T*size*p)/A**2,(2*tangent[1]*(1-size*T**2)-4*T*size*z)/A**2,2*iv.j*d*g_original[2]/fin**2,0])
    return delta,der,T


def certificate(v, cell, width):
    low=iv.mpf(1)-width
    high=iv.mpf(1)+width
    root=iv.mpf([low.a,high.b])
    shape=direction(v,cell)
    B,P,piv,rate,shift=block(v)
    if not (piv>0 and 1-square(za)>0 and rate>0):
        return False
    g=g_original
    def cubic(R):
        D=displacements(v,R,shape)
        return shift+R*(2*dot(D,B*g)+v*(1-v)*R*dot(D,B*D))
    if not (cubic(low)>0 and cubic(high)<0):
        return False
    U=inverse(iv,P)
    def positive_on(root):
        D,der,T=displacements(v,root,shape,True)
        if not 2*dot(der,B*(g+T*D))<0:
            return False
        da=D[1:4,0]
        tail=(B[0:1,1:4]*U*da)[0,0]
        scaled_slack=-2*dot(c_original,D)-T*dot(da,U*da)-(1-v)*root*square(D[0]-tail)/rate
        return scaled_slack > 0
    if positive_on(root):
        return True
    for j in range(8):
        x=low+(high-low)*iv.mpf(j)/8
        y=low+(high-low)*iv.mpf(j+1)/8
        if not positive_on(iv.mpf([x.a,y.b])):
            return False
    return True


def cover(l,r,cell,width,max_depth=15):
    from fractions import Fraction
    def scalar(q):
        return iv.mpf(q.numerator)/q.denominator
    work=[(Fraction(l),Fraction(r),0)]
    leaves=0
    while work:
        a,b,depth=work.pop()
        v=iv.mpf([scalar(a).a,scalar(b).b])
        if certificate(v,cell,width):
            leaves+=1
        else:
            assert depth<max_depth, (cell,a,b)
            mid=(a+b)/2
            work.append((mid,b,depth+1))
            work.append((a,mid,depth+1))
    return leaves


if __name__=="__main__":
    from fractions import Fraction
    assert [a for a,_ in wide] == sorted(set(a for a,_ in wide))
    assert wide[0][0]==0 and wide[-1][0]==896
    left = 0
    for i, ((a,_),(b,_)) in enumerate(zip(wide,wide[1:])):
        left+=cover(Fraction(a,1024),Fraction(b,1024),i+16,iv.mpf(2)/100)
    print("left [0,7/8] certified leaves:",left,flush=True)
    right=0
    for i in range(4,16):
        n=cover(Fraction(i,16),Fraction(i+1,16),i,iv.mpf(1)/100)
        right+=n
        
    print("right [1/4,1] certified leaves:",right,flush=True)
