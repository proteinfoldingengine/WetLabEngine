"""Exact stationary compatibility, stabilizers and competing symmetries."""
from ratio import (plus,minus,p,a,Y,c,h,d,Z,u,v,w,r,check,sqrt,I,Matrix,
                   diag,eye,R,simplify,trace,expand)
from itertools import combinations
P=p*p.T
C=I*(P*a-a*P)/h
E=4*C*C
check('active',E,diag(1,1,0))
W=eye(3)-2*E
U=diag(Matrix([[3,-I],[-I,3]])/sqrt(10),1)
original=Matrix.hstack(plus,minus,diag(I,1,1)*plus,diag(I,1,1)*minus)
def gap(frame,op):
    return simplify(expand((frame[:,0].H*op*frame[:,0]-frame[:,1].H*op*frame[:,1])[0]))
for O in [P,a]:
    F=2*O-eye(3)
    check('reflection',F*F,eye(3))
    check('flip',F.H*C*F,-C)
for O in [P,a,C]:
    check('fixed',W.H*O*W,O)
def comm_rank(ops):
    cols=[]
    for i in range(3):
        for j in range(3):
            m=eye(3)[:,i]*eye(3)[j,:]
            cols.append(Matrix.vstack(*[(m*O-O*m).reshape(9,1) for O in ops]))
    return Matrix.hstack(*cols).rank()
assert comm_rank([P,a,C])==7
for name,frame,ex in [('original',original,[0,0,d]),('interior',U*original,[3*c*d/5,3*d/5,4*d/5])]:
    check('Gram',frame.H*frame,original.H*original)
    check('same phase-independent overlaps',(W*frame).H*(W*frame),original.H*original)
    gaps=[gap(frame,O) for O in (P,a,C)]
    for value,target in zip(gaps,ex): check('contrasts',value,target)
    for j in range(4):
        z=frame[:,j]
        check('fixed state',eye(3)*z,z)
        check('dark weight',(z.H*(eye(3)-E)*z)[0],R(80,621))
        check('reflection overlap',(z.H*W*z)[0],-R(461,621))
    print(name,gaps)
G=(original.H*original).applyfunc(simplify)
for idx in combinations(range(4),3):
    assert simplify(G.extract(idx,idx).det()).is_positive
for i,j in combinations(range(4),2):
    assert simplify(G[i,j]*G[j,i]).is_positive
projectors=[original[:,j]*original[:,j].H for j in range(3)]
assert comm_rank(projectors)==8
print('PASS: any three independent, all overlaps nonzero, commutant dimensions 2 and 1')
