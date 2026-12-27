"""Exclude both real values of the relative anchor phase on a closed band."""
from fractions import Fraction
from mpmath import iv
from calibration import bound
from certify import block,g_original,norm,wide,table

iv.dps=50
def enc(v):
    return iv.mpf(v.numerator)/v.denominator

def negative_on(v):
    B,*_=block(v)
    u=B[2,3]
    a,b=g_original[2],g_original[3]
    # Antipode minor on a,b,y.
    rank_minor=1-abs(u)**2-abs(a)**2-abs(b)**2-2*(u*b*iv.mpc(a.real,-a.imag)).real
    if not rank_minor < -iv.mpf(1)/5:
        return False
    try:
        low,target=bound(iv,B,g_original,0,norm)
    except AssertionError:
        return False
    return low-target > iv.mpf(5)/1000

def run():
    assert all(row[3]<0 for _,row in wide)
    assert all(row[3]>0 for row in table[4:])
    pending=[(Fraction(3,8),Fraction(7,16),0)]
    n=0
    while pending:
        a,b,depth=pending.pop()
        if negative_on(iv.mpf([enc(a).a,enc(b).b])):
            n+=1
            continue
        assert depth<16,(a,b)
        c=(a+b)/2
        pending.extend([(a,c,depth+1),(c,b,depth+1)])
    print("phase sign sectors separated on [3/8,7/16]; certified leaves:",n)

if __name__=="__main__":
    run()
