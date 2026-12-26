from itertools import permutations
from mpmath import iv
from verify import chart

iv.dps=75
l,k,p,q,s,t,ya,yb,za,zb,_,B,Q=chart(iv)

def conjugate(z):
    return iv.mpc(z.real,-z.imag)

def gram(u,delta=0,w=0):
    edge=p*q+s*t-delta
    return [[1,p+w,q,l,l],[p+conjugate(w),1,edge,ya,yb],
            [q,edge,1,za,zb],[l,conjugate(ya),conjugate(za),1,u/9],
            [l,conjugate(yb),conjugate(zb),conjugate(u)/9,1]]

def trace_cube(rows):
    return sum(rows[i][j]*rows[j][k]*rows[k][i]
               for i in range(5) for j in range(5) for k in range(5)).real

def principal_det(rows,n):
    out=iv.mpc(0,0)
    for perm in permutations(range(n)):
        term=iv.mpc(1,0)
        for i,j in enumerate(perm):
            term*=rows[i][j]
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        out+=(-1)**inversions*term
    return out.real

v=iv.mpf(851)/2048
kap=1/iv.mpf(8)+(B.real/(-B.imag)-1/iv.mpf(8))*v
d=(16*kap-2)/(1+kap*kap)
u=iv.mpc(1+d,8-d*kap)
change=iv.mpf(1)/200
start=trace_cube(gram(iv.mpc(1,8)))
E=trace_cube(gram(u,change))-start
L=2*p+Q.real-q*change-Q.imag/2
J=iv.mpf(5)/4
eta=E/(3*(L+iv.sqrt(L*L-2*J*E/3)))
w=-eta*iv.mpc(1,iv.mpf(1)/2)
new=gram(u,change,w)
assert all(principal_det(new,n)>0 for n in range(1,6))
assert abs(trace_cube(new)-start)<iv.mpf("1e-65")
assert iv.mpf("0.00859566")<eta*(2*p-J*eta)<iv.mpf("0.00859567")
loss=change*(2*(p*q+s*t)-change)
assert iv.mpf("0.00985")<loss<iv.mpf("0.00986")<iv.mpf("0.01247922")
print("PASS two-edge point: positive definite and exact cubic; both edge losses below 0.01247922")
