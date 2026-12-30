"""GC11 run python3 box.py with verify.py and splice.py in this directory."""
from pathlib import Path
import runpy
from sympy import Matrix, Rational as Q
g=runpy.run_path(str(Path(__file__).with_name('verify.py')))
I,A,d,O,pairs=[g[k] for k in ['I','A','d','O','pairs']]
for B,C in [(A,d*I),(I,O)]:
    X=I.col_join(-C.inv()*B)
    assert all((X.row(i)-X.row(j)).norm()>Q(1,10) for i,j in pairs)
    E=[(i,j) for i,j in pairs if ((i//3==j//3 or j==i+3) if B==A else i<3<=j)]
    def row(i,j):
        R=Matrix.zeros(6,3)
        R[i,:]=X[j,:]
        R[j,:]=X[i,:]
        return R.reshape(1,18)
    J=Matrix.vstack(*(row(i,i) for i in range(6)),*(row(*e) for e in E))
    v=[]
    for k in range(9):
        M=J.extract([r for r in range(15) if r!=k+6],range(18))
        v.append((M*M.T).inv().trace())
    print('maximum trace inverse',max(v))
    assert max(v)<144
    r=Q(1,100)
    t=Q(1,10000)
    assert 12*(3*(2*t+Q(1,100000))+r*r)<r
    assert min(Q(50,303),Q(2,15))*t>Q(1,100000)

    D=X*X.T
    W=J.row_join(Matrix.zeros(15,1))
    for k,(i,j) in enumerate(E):
        if i==0:
            W[6+k,:]=W[6+k,:]*(1-t)
            W[6+k,18]=-1-D[i,j]
    tau=(W*W.T).inv().trace()
    print('full inverse trace',tau)
    assert tau<100
    h=Q(1,500)
    assert 10*(3*Q(1,100000)+6*h*h)<h
    assert all(abs(D[i,j])+2*t+Q(1,100000)<1 for i,j in E)
runpy.run_path(str(Path(__file__).with_name('splice.py')))
print('GC11 PASS')
