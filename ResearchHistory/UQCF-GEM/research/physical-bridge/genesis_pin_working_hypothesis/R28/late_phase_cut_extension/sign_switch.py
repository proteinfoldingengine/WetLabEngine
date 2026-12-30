"""Exact sign switch inside one later fiber; no contact across different v asserted."""
from mpmath import iv
from certify import block, c_original, displacements, dot, g_original, inverse, square
M=iv.mpf
iv.dps=50
v=M(3)/4
lo,hi=M(97)/100,M(103)/100
B,P,pivot,rate,shift=block(v)
U=inverse(iv,P)
assert pivot>0 and rate>0 and 1-square(B[1,2])>0

def case(h):
    shape=[M(-532549)/1000000,M(-706160)/1000000,M(-519471)/1000000,h]
    def cubic(r):
        D=displacements(v,r,shape)
        T=v*(1-v)*r
        return shift+r*(2*dot(D,B*g_original)+T*dot(D,B*D))
    assert cubic(lo)>0 and cubic(hi)<0
    for i in range(8):
        a,b=lo+(hi-lo)*i/8,lo+(hi-lo)*(i+1)/8
        r=M([a.a,b.b])
        D,derivative,T=displacements(v,r,shape,True)
        assert 2*dot(derivative,B*(g_original+T*D))<0
        tail=(B[0:1,1:4]*U*D[1:4,0])[0]
        slack=-2*dot(c_original,D)-T*dot(D[1:4,0],U*D[1:4,0])
        slack-=(1-v)*r*square(D[0]-tail)/rate
        assert slack>0

if __name__=="__main__":
    for k in range(-8,8):
        a,b=M(k)/800,M(k+1)/800
        case(M([a.a,b.b]))
    print("PASS continuous opposite-sign splice at fixed v=3/4, across H in [-1/100,1/100]")
