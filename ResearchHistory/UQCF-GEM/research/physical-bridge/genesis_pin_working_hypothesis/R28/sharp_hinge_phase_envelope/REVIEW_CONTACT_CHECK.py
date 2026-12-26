from verify import chart
import mpmath as mp


def line_circle_check():
    mp.mp.dps=70
    ell,k,p,q,s,t,ya,yb,za,zb,x0,B,Q=chart(mp)
    v0=mp.mpf(1)/8
    b=-Q.imag
    for v in [mp.mpf(1)/100,mp.mpf(1)/4,mp.mpf(851)/2048,mp.mpf(3)/4,mp.mpf(99)/100]:
        kap=v0+(B.real/(-B.imag)-v0)*v
        d=(16*kap-2)/(1+kap*kap)
        u=mp.mpc(1,8)+d*mp.mpc(1,-kap)
        pivot=mp.matrix([[1,za,zb],[za.conjugate(),1,u/9],[zb.conjugate(),u.conjugate()/9,1]])
        A=p-q*s/t
        norm=mp.matrix([[q,ell,ell]])
        D=A*(1-(norm*pivot**-1*norm.H)[0].real)
        e=d*(B.real+kap*B.imag)/9
        c=2*(p-D)+Q.real
        S=mp.sqrt(c*c+b*b)
        normal=(e-c*D)/S
        tangent=mp.sqrt(D*D-normal*normal)
        center=mp.mpc(D,0)+normal*mp.mpc(c,b)/S
        first=center+tangent*mp.mpc(-b,c)/S
        second=center-tangent*mp.mpc(-b,c)/S
        closed=e*e/(e*c+b*b*D+b*mp.sqrt(2*e*c*D+b*b*D*D-e*e))
        tol=mp.mpf("1e-61")
        assert abs(first.real-closed)<tol and first.imag>0
        assert abs(c*first.real+b*first.imag-e)<tol
        assert abs(abs(first-D)-D)<tol
        assert second.real>first.real
        print(mp.nstr(v,12),mp.nstr(2*(p-D)*first.real,15),mp.nstr(2*(p-D)*second.real,15))
    print("PASS independent line-circle projection, directly inverted Gram pivot and adverse larger-loss contact")


if __name__=="__main__":
    line_circle_check()
