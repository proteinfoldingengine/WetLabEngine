"""Static commutator contrast, exact checks. Run python -B R27/third.py."""
from ratio import (plus,minus,p,a,Y,c,h,d,Z,u,v,w,r,check,sqrt,I,Matrix,
                   diag,eye,R,simplify,trace,kron)
from sympy import factor,expand
P=p*p.T
X=Matrix([[0,1],[1,0]])
T=diag(1,-1)
C=diag(Y,0)/2
check('commutator',I*(P*a-a*P),h*C)
for e in (P,a):
    check('anticommutes',(2*e-eye(3))*C+C*(2*e-eye(3)),0*C)
check('square',4*C*C,diag(1,1,0))
vectors=[diag(alpha,1,1)*z for alpha in (1,I) for z in (plus,minus)]
frame=Matrix.hstack(*vectors)
def val(z,e):return simplify(expand((z.H*e*z)[0]))
def contrast(frame,e):return simplify(val(frame[:,0],e)-val(frame[:,1],e))
V=diag(Matrix([[3,-I],[-I,3]])/sqrt(10),1)
# The mean active Bloch vector of the alpha=0 inputs lies in the real plane.
mx=2*sqrt(v)*u/r
mz=v-(u**2+w**2)/r**2
M=(mx*X+mz*T)/sqrt(mx**2+mz**2)
U=V.conjugate()*diag(M,1)
for j,Q in enumerate((V,U)):
    check('common unitary',Q.H*Q,eye(3))
    f=Q*frame
    check('Gram',f.H*f,frame.H*frame)
    check('P contrast',contrast(f,P),3*c*d/5)
    check('A contrast',contrast(f,a),3*d/5)
    check('third sign',contrast(f,C),(-1)**j*4*d/5)
    for i in (0,1):
        for e in (P,a):
            check('individual',val(f[:,i],e),val((V*frame)[:,i],e))
    print('signed C',contrast(f,C))
# Reconstruct the missing axis from all four preparations.
def bloch(z):return Matrix([val(z,diag(e,0)) for e in (X,Y,T)])
B=Matrix.hstack(*map(bloch,vectors))
check('independent preparations',B[:,:3].det()**2,(2*d*mz*(mx-d))**2)
assert mz!=0
def reconstruct(f):
    rows=[]
    for e in (a,P):
        samples=Matrix([[2*val(f[:,i],e)-val(vectors[i],diag(1,1,0)) for i in range(4)]])
        row=(samples[:,:3]*B[:,:3].inv()).applyfunc(simplify)
        check('fourth',row*B,samples)
        rows.append(row.T)
    t,q=rows
    axis=t.cross(q)/h
    return simplify((axis.T*(B[:,0]-B[:,1]))[0]/2)
for Q in (V,U):
    check('recovered sign',reconstruct(Q*frame),contrast(Q*frame,C))
# Relax the fixed N direction. Equal individual P,A, zero C, same overlap.
p0=(u+v)**2+w**2
f=(sqrt(p0)-v)/r
m=simplify(1-v-f**2)
overlap=R(31,36)
q=simplify(1-(1-overlap**2)/(2*m*(1-m)))
assert (1-abs(q)).is_positive
phase=q+I*sqrt(1-q**2)
s=Matrix([sqrt(v),f,sqrt(m)])
t=Matrix([sqrt(v),f,sqrt(m)*phase])*((1-m+m*phase.conjugate())/overlap)
check('phase modulus',phase*phase.conjugate(),1)
z=Matrix.hstack(s,t)
check('matched pair',z.H*z,frame[:,:2].H*frame[:,:2])
for i in (0,1):
    for e in (P,a):
        check('fixed probability',val(z[:,i],e),val(frame[:,i],e))
    check('zero individual commutator',val(z[:,i],C),0)
print('PASS: fixed individual probabilities, three-input reconstruction, relaxed control')
# Relaxing fixed N also permits identical P,A responses for all four and opposite C.
# Express input states in the normalized S,A,B coordinates and embed into L,F,N.
for sign in (1,-1):
    Q=Matrix([[0,sqrt(u)/r,sqrt(w)/r],
              [0,sign*sqrt(w)/r,-sign*sqrt(u)/r],[1,0,0]])
    check('free isometry',Q.H*Q,eye(3))
    f=Q*frame
    check('free Gram',f.H*f,frame.H*frame)
    for i in range(4):
        check('free A',val(f[:,i],a),u)
        check('free P',val(f[:,i],P),u*v+(1-v)*w)
    check('free sign',contrast(f,C),sign*2*sqrt(u*w))
print('PASS: opposite contrasts, identical readouts on all four when N can move')
