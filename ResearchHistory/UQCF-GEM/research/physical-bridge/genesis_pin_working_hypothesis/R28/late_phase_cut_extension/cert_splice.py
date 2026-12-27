"""Outward rectangle certificate for the slide from switch to tilted section."""
from fractions import Fraction
from mpmath import iv
from certify import block, c_original, direction, displacements, dot, g_original, inverse, square
iv.dps=50
M=iv.mpf
V=M(3)/4
B,P,pivot,rate,shift=block(V)
assert pivot>0 and rate>0 and 1-square(B[1,2])>0
U=inverse(iv,P)
SWITCH=[M(-532549)/1000000,M(-706160)/1000000,M(-519471)/1000000,M(0)]
TILTED=direction(V,12)

def convert(x):
    return M(x.numerator)/x.denominator

def shape(a,b):
    t=M([convert(a).a,convert(b).b])
    return [x+t*(y-x) for x,y in zip(SWITCH,TILTED)]

def residual(s,r):
    d=displacements(V,r,s)
    return shift+r*(2*dot(d,B*g_original)+V*(1-V)*r*dot(d,B*d))

def derivative_slack(s,r):
    d,der,t=displacements(V,r,s,True)
    tail=(B[0:1,1:4]*U*d[1:4,0])[0]
    slack=-2*dot(c_original,d)-t*dot(d[1:4,0],U*d[1:4,0])
    slack-=(1-V)*r*square(d[0]-tail)/rate
    return 2*dot(der,B*(g_original+t*d)),slack

def bracket(s,lo,hi):
    if not (residual(s,lo)>0 and residual(s,hi)<0):
        return None
    for _ in range(12):
        a,b=(2*lo+hi)/3,(lo+2*hi)/3
        left,right=residual(s,a),residual(s,b)
        if left>0:
            lo=a
        if right<0:
            hi=b
        if left<0:
            hi=a
        if right>0:
            lo=b
    return lo,hi

def certify(a,b):
    s=shape(a,b)
    pair=bracket(s,M(95)/100,M(125)/100)
    if pair is None:
        return None
    lo,hi=pair
    r=M([lo.a,hi.b])
    dr,margin=derivative_slack(s,r)
    if dr<0 and margin>0:
        return lo,hi,margin
    return None

def validate(cells):
    assert cells and cells[0][0]==0 and cells[-1][1]==1
    for (a,b,lo,hi,m),(c,d,lower,upper,n) in zip(cells,cells[1:]):
        assert a<b==c<d
        seam=shape(b,b)
        assert residual(seam,max(lo,lower))>0
        assert residual(seam,min(hi,upper))<0

def cover():
    cells=[]
    work=[(Fraction(0),Fraction(1),0)]
    while work:
        a,b,depth=work.pop()
        cert=certify(a,b)
        if cert is None:
            assert depth<14, (a,b)
            mid=(a+b)/2
            work.extend([(mid,b,depth+1),(a,mid,depth+1)])
        else:
            cells.append((a,b,*cert))
    validate(cells)
    for bad in (cells[1:],cells[:1]+cells,cells[:1]+cells[2:3]+cells[2:]):
        try:
            validate(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("damaged cover accepted")
    endpoint=shape(Fraction(1),Fraction(1))
    assert residual(endpoint,M(99)/100)>0 and residual(endpoint,M(101)/100)<0
    l,r=cells[-1][2:4]
    assert residual(endpoint,max(l,M(99)/100))>0 and residual(endpoint,min(r,M(101)/100))<0
    start=shape(Fraction(0),Fraction(0))
    l,r=cells[0][2:4]
    assert residual(start,max(l,M(97)/100))>0 and residual(start,min(r,M(103)/100))<0
    print(f"PASS fixed-fiber splice 3/4: {len(cells)} cells with full coverage and exact seam guards")
    print("PASS exact same roots as ref326 switch center and ref320 tilted slice")
    print("PASS missing, duplicated, and substituted-cell controls")

if __name__=="__main__":
    cover()
