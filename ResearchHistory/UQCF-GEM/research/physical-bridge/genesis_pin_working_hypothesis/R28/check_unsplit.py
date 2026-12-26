"""Author cross-check for [261], separate from the reviewed script.
Use the four explicit qutrit matrices for each sign. No channel constructor,
adjugate, or imported code from the submitted calculation. Python + SymPy.
"""
import sympy as s
from itertools import product

if not __debug__:
    raise RuntimeError('Enable assertions')
Q, I, Id, Mat = s.Rational, s.I, s.eye(3), s.Matrix
triplet = [Mat([[0,0,0],[0,3,-1],[0,-1,1]])/4,
           Mat([[2,0,-1],[0,0,0],[-1,0,1]])/3,
           Mat([[2,-2,0],[-2,3,0],[0,0,0]])/5]
mid = Mat([[8,-2,-3],[-2,9,-2],[-3,-2,5]])/22
dy = I*Mat([[0,-2,1],[2,0,-1],[-1,1,0]])/s.sqrt(11)
assert (8*triplet[0]+9*triplet[1]+5*triplet[2])/22 == mid
assert dy.charpoly().all_coeffs() == [1,0,-Q(6,11),0]
a = Mat(3,3,s.symbols('a:9'))
t = s.symbols('t',real=True)
k0 = Q(64485,100000)
f = t**3 - 2*t**2 + 74*t/121 - Q(60,1331)
assert f.subs(t,1+k0) < 0 < f.subs(t,1+Q(64486,100000))
assert k0**2/4-Q(1,12) > Q(206,10000)
def tr(x):
    return x.trace().expand()
def ch(x):
    return (x*x-tr(x)*x + (tr(x)**2-tr(x*x)).expand()*Id/2).applyfunc(s.expand)
def moment(x):
    return tr(a*x*a*x)
def deviation(x):
    return (moment(x)-tr(a*x)**2).expand()
def mean(vals):
    return sum(vals[1:],vals[0])/len(vals)
def substitute(expr,B):
    return expr.xreplace(dict(zip(a,B))).expand()

for sign in (1,-1):
    y = mid + sign*dy/2
    states = triplet+[y]
    assert y.charpoly().all_coeffs() == [1,-1,Q(37,242),-Q(15,2662)]
    assert [tr(x*x) for x in states] == [Q(3,4),Q(7,9),Q(21,25),Q(84,121)]
    assert [x.rank() for x in states] == [2,2,2,3]
    W = ch(y) - mean(list(map(ch,triplet))) + ch(dy)/8
    diff = mean(list(map(deviation,triplet))) - deviation(y) - deviation(dy)/8
    assert (diff-2*tr(ch(a)*W)).expand() == 0
    # Cubic roots of (W + I/24) are real. Positive elementary
    # symmetric functions rule out every nonpositive root.
    p = (W+Id/24).charpoly().all_coeffs()
    assert W == W.H and all((-1)**i*x>0 for i,x in enumerate(p))
    assert tr(W)>-Q(1,24)
    for vertex in product((0,1), repeat=3):
        B = s.diag(*vertex)
        assert ch(B).rank() in (0,1,3)
    assert (mean([moment(y),moment(2*mid-y)])-moment(mid)-moment(dy)/4).expand()==0
    bad = Mat([[4,1-I,2-I],[1+I,2,I],[2+I,-I,2]])/6
    if sign<0:
        bad = bad.conjugate()
    assert bad.charpoly().all_coeffs()==[1,-Q(4,3),Q(1,3),0]
    assert [tr(bad*x) for x in states] == [Q(1,3)]*4
    assert substitute(moment(dy),bad)/2==Q(2,33)
    assert substitute(moment(y),bad)>max(substitute(moment(x),bad) for x in triplet)
    print('sign',sign,'polynomial identity, positivity, spectrum, midpoint and reversal passed')
