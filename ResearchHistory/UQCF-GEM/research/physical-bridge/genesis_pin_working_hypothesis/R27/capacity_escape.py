"""Exact R27 controls for private ties and additional capacity. SymPy, assertions on."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from scale_free import K,a,b,S,D,L,Id,f,g,n,zero,score,roots,P,T4,J,f4,g4,n4,m4,Xboth,D4,d
    from intersection_branches import V,B,proj
def plane(i,j):
    A=V[:,[i,j]]
    return s.simplify(A*(A.H*A).inv()*A.H)
C=plane(0,1)-plane(2,3)
c=s.Rational(36,67)
mu=s.Rational(36,103)
assert zero(C-c*(D+L))
assert zero(C-proj(B[:,1]+B[:,2])+proj(B[:,1]-B[:,2]))
print('Plane contrast identity PASS')
assert zero(Xboth*m4) and zero(Xboth-Xboth.H) and s.simplify((Xboth**2).trace())<100
E=J-m4*m4.H
rho=[J/4+sig*Xboth/40 for sig in (1,-1)]
assert zero((rho[0]-rho[1])*m4)
assert zero((E/3+Xboth/40)*m4)
assert s.simplify(rho[0].charpoly().as_expr()-rho[1].charpoly().as_expr())==0
print('Equal spectra, identical added blocks and zero added coherence PASS')
# The common fixed state rho[0] is compared on two different placements.
# An offset by i on the original circle avoids accidental zero plane scores.
A0=S(f4,g4)
sharpX=A0+(1+mu/a)*(Xboth-A0)
assert s.simplify((sharpX**2).trace())<400
sharp=J/4+sharpX/100
ds=score(sharp,D4)
assert ds>0
for j in (0,1):
    old,new=[],[]
    pairs=[]
    for z in roots:
        sign=(-1)**j
        q=n4/2+s.sqrt(3)*z*m4/2
        A=T4**j*f4.row_join(g4).row_join(q)
        Aold=T4**j*f4.row_join(g4).row_join(s.I*z*n4)
        assert zero(A.H*A-Id) and zero(Aold.H*Aold-Id)
        M=sign*A*L*A.H
        H=sign*Aold*L*Aold.H
        new.append(M)
        pairs.append([(Aold*P[k]*Aold.H,A*P[k]*A.H) for k in [1,3]])
        old.append(H)
        assert zero(sign*A*D*A.H-D4) and zero(sign*Aold*D*Aold.H-D4)
        assert s.simplify(score(rho[0],M))==0
        assert score(rho[0],H)!=0 and s.simplify(score(rho[0],H)+d)!=0
        assert s.simplify(score(rho[0],sign*A*C*A.H)-c*d)==0
        assert s.simplify(score(sharp,M)+mu*ds)==0
        assert s.simplify(score(sharp,sign*A*C*A.H)-mu*ds)==0
        # All seven scores, including the two shared endpoints.
        for k,S0 in enumerate(P):
            shift=s.simplify(score(Xboth,A*S0*A.H)/40)
            target={0:sign*d/2,2:-sign*d/2}.get(k,0)
            assert s.simplify(shift-target)==0,(j,k,shift)
    for i,k in [(0,1),(1,2),(2,0)]:
        change=s.simplify(((new[i]*new[k]-old[i]*old[k]).trace())/(2*K**2))
        assert s.simplify(change-3*b*b/8)==0
        # Direct trace-overlap changes for four cross-copy ray pairs.
        vals=[s.simplify((Y*W-X*Z).trace()) for X,Y in pairs[i] for Z,W in pairs[k]]
        assert s.simplify(vals[0]+vals[3]-vals[1]-vals[2]-2*K**2*change)==0
        assert max(map(abs,vals))>=K**2*change/2
    print('Branch',j,'three private ties, all nonendpoint ray shifts zero, plane shifts and sharp bound PASS')
x=s.simplify(d/K)
floor=s.factor(3*a**2*x**2/(2*(1-x**2)))
assert 3*b*b/8>floor>0
print('Normalized pair-contrast Gram increase',3*b*b/8,'required lower bound at x=1/20',floor)
print('PASS')
