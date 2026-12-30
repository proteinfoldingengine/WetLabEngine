"""Coordinator corroboration of the review's new exact root enclosure, not reviewer code."""
import sympy as s
x=s.symbols('x')
f=s.Poly(673256696640*x**5-531873911648*x**4+68685280240*x**3-3184689764*x**2+60893608*x-403381,x,domain=s.QQ)
assert f.is_irreducible and f.discriminant()>0
seq=[f,f.diff()]
while not seq[-1].is_zero:
    r=-seq[-2].rem(seq[-1])
    if r.is_zero: break
    seq.append(r)
assert len(seq)==6
def V(at):
    signs=[]
    for p in seq:
        if at in (-s.oo,s.oo):
            z=s.sign(p.LC())*((-1)**p.degree() if at==-s.oo else 1)
        else: z=s.sign(p.eval(at))
        if z: signs.append(z)
    return sum(a!=b for a,b in zip(signs,signs[1:]))
l=s.Rational(508383095779,10**14); h=s.Rational(508383095781,10**14)
a=s.Rational('0.005083830957797350712679'); b=s.Rational('0.005083830957797350712698')
for lo,hi in [(l,h),(a,b)]:
    v=[V(y) for y in [-s.oo,0,3*lo,3*hi,s.oo]]
    assert v==[5,5,5,4,0] and f.eval(3*lo)<0<f.eval(3*hi)
    print('Sturm variations:',v,'interval',str(lo),str(hi))
print('quintic irreducible; exact Sturm counts establish five distinct positive roots')
