"""Independent symbolic checks for block trace and complex square completion."""
from sympy import I, Matrix, expand, symbols, trace, simplify

x,y,z,w=symbols("x y z w",real=True)
B=Matrix([[1,2,I/3,-I/5],[2,1,(2+I)/7,2*I/9],
          [-I/3,(2-I)/7,1,(3+2*I)/8],[I/5,-2*I/9,(3-2*I)/8,1]])
g=Matrix([x+I*y,z+I*w,(2+I)/11,(3-I)/9])
G=B.row_join(g).col_join(g.H.row_join(Matrix([[1]])))
n=(g.H*g)[0]
for k,t in [(2,1+2*n),(3,1+3*n+3*(g.H*B*g)[0])]:
    assert expand(trace(G**k)-trace(B**k)-t)==0
H=Matrix([[3,(1+I)/5],[(1-I)/5,1]])
u=Matrix([1+I,2-I])
f=g[:2,0]
shift=f+H.inv()*u
assert simplify((f.H*H*f+f.H*u+u.H*f+u.H*H.inv()*u-shift.H*H*shift)[0])==0
print("PASS independent symbolic block traces and Hermitian square completion")
