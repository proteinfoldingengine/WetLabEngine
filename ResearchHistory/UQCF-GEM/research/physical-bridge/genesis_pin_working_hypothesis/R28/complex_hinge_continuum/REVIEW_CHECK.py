from mpmath import iv
from verify import chart


def review_controls():
    iv.dps = 75
    ell,k,p,q,s,t,ya,yb,za,zb,x,B,Q = chart(iv)
    real,imag = B.real,B.imag
    max_u = iv.sqrt(iv.mpf(65))*iv.mpc(real,-imag)/abs(B)
    assert max_u.imag > iv.mpf(6)
    assert max_u.real > iv.mpf(4)
    u0=iv.mpc(1,8)
    maximum=iv.mpf(2)/3*(B*(max_u-u0)).real
    at_real_axis=iv.mpf(2)/3*(B*(iv.sqrt(iv.mpf(65))-u0)).real
    assert maximum-at_real_axis > iv.mpf(1)/2
    D0 = 1-iv.mpf(65)/81-abs(za)**2-abs(zb)**2+2*(za*u0*iv.mpc(zb.real,-zb.imag)/9).real
    cutoff=2*(p-q*s/t)*t*t*k**4*(1-x)/(32*D0)
    low=lambda beta: (1+beta*beta)*(real+imag/8)/(9*(2*p+Q.real-beta*Q.imag))
    assert (low(iv.mpf(1)/2)<cutoff) and (low(iv.mpf(2))>cutoff)
    print("PASS maximizer has positive imaginary part; beta=2 fails the left-endpoint necessary bound")


if __name__ == "__main__":
    review_controls()
