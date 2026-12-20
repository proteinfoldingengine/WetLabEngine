"""Exact tests for the R27 phase comparison. Run with assertions enabled."""
import contextlib, io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from phase_availability import A,B,C,P,L,J,D,allD,clean,h,w,gain,R
kron=s.kronecker_product
sign=s.Matrix([-1,-1,1,1])
G=s.Matrix(4,4,lambda i,j:s.simplify(5184*(P[i]*P[j]).trace()))
assert G==s.Matrix([[5184,3844,4770,3490],[3844,5184,3490,4770],
                    [4770,3490,5184,3844],[3490,4770,3844,5184]])
T=s.Matrix([(C*p).trace().simplify() for p in P])
assert T==h*sign
parity=clean(T*T.T/h**2)
assert parity**2==4*parity and parity.rank()==1
print("Scaled overlaps",G,"relative signs",parity)
M=clean(kron(C,C))
K=A*B-B*A
assert clean(M+kron(K,K)*131**2/384)==s.zeros(9)
U=kron(L,L)
Mr=clean(U*M*U.H)
assert Mr==Mr.conjugate()==Mr.T
assert clean(M**3-M)==s.zeros(9) and M.trace()==0 and (M*M).trace()==4
F=(s.eye(9)+M)/2
delta=s.zeros(9)
for i in range(4):
    for j in range(4):
        pair=kron(P[i],P[j])
        delta+=parity[i,j]*pair/8
        assert s.simplify((F*pair).trace())==(1+parity[i,j]*h**2)/2
assert clean(delta-M*h**2/2)==s.zeros(9)
print("Pair probabilities",(1+h**2)/2,(1-h**2)/2,"sharp gap",h**2)
# Uniform unknown reference class, independent uniform members within it.
means=[(D[:,i]+D[:,i+1])/2 for i in (0,2)]
a,b=means
same=(kron(a,a)+kron(b,b))/2
diff=(kron(a,b)+kron(b,a))/2
assert same-diff==kron(a-b,a-b)/2
tv=sum(map(abs,a-b))/2
assert sum(map(abs,same-diff))/2==tv**2
for i in range(4):
    for j in range(4):
        shared=s.zeros(9,1)
        for m in range(4):
            for n in range(4):
                if m//2==n//2:
                    shared+=kron(allD[m][:,i],allD[n][:,j])/8
        assert shared==(same if parity[i,j]==1 else diff)
        assert sum((d[:,i] for d in allD),s.zeros(3,1))/4==(a+b)/2
print("Class means",a.T,b.T,"sharp uniform shared-class relay gap",tv**2,float(tv**2))
# Arbitrary reference choices within the same class, no prior required.
t=R(3,67)+gain/2
v=w-t*s.ones(1,3)
E=(kron(v,v)+t*(1-t)*s.ones(1,9))/(1-t)
assert min(E)>=0 and max(E)<=1
groups={1:[],-1:[]}
for i in range(4):
    for j in range(4):
        for m in range(4):
            for n in range(4):
                if m//2==n//2:
                    groups[parity[i,j]].append((E*kron(allD[m][:,i],allD[n][:,j]))[0])
gap=min(groups[1])-max(groups[-1])
assert gap==gain**2/(2*(1-t))
print("Arbitrary shared-class relay guaranteed gap",gap,float(gap))
# Fair hidden signs with correlation r, independent nuisance signs.
rho=s.symbols("rho",real=True)
for i in range(4):
    for j in range(4):
        joint=s.zeros(9,1)
        for m in range(4):
            for n in range(4):
                joint+=(1+rho*parity[m,n])*kron(allD[m][:,i],allD[n][:,j])/16
        base=kron(a+b,a+b)/4
        assert clean(joint-base-rho*parity[i,j]*kron(a-b,a-b)/4)==s.zeros(9,1)
print("Symbolic correlation law verified on all 16 ordered pairs")
print("PASS")
