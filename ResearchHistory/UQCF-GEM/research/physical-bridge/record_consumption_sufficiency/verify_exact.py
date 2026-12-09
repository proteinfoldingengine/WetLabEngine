"""Independent exact proof of one-use record consumption by the archived writer.

No production or archived numerical module is imported. All matrices and
positive square roots are reconstructed with SymPy and exact arithmetic.
"""
from __future__ import annotations
import json
from math import isqrt
from pathlib import Path
import sympy as s

if not __debug__:
    raise RuntimeError('Run without -O; exact assertion gates must be enabled.')

def clean(a):
    return a.applyfunc(s.simplify)

def eq(a,b,label):
    assert clean(a-b)==s.zeros(*a.shape), (label,clean(a-b))

def sqrt2(a):
    eq(a,a.H,'Hermitian square-root input')
    determinant=s.simplify(a.det()); trace=s.simplify(s.trace(a))
    assert determinant>0 and trace>0
    if a[0,1]==0 and a[1,0]==0:
        root=s.diag(s.sqrt(a[0,0]),s.sqrt(a[1,1]))
        eq(root*root,a,'positive diagonal root square')
        return root
    root=clean((a+s.sqrt(determinant)*s.eye(2))/s.sqrt(trace+2*s.sqrt(determinant)))
    eq(root*root,a,'principal root square')
    return root

def handoff(m):
    a=sqrt2(m.H*m)
    v=clean(m*a.inv())
    eq(v.H*v,s.eye(2),'polar factor unitary')
    n=clean(v*sqrt2(s.eye(2)-m.H*m))
    w=m.col_join(n)
    eq(w.H*w,s.eye(2),'handoff isometry')
    return w

def dephase(h):
    return s.diag(h[:2,:2],h[2:,2:])

def erase(h):
    return s.diag(s.trace(h[:2,:2])*s.eye(2)/2,h[2:,2:])

def matrix_strings(a):
    return [[str(s.simplify(a[i,j])) for j in range(a.cols)] for i in range(a.rows)]

def interval_add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def interval_multiply(a,b):
    products=[x*y for x in a for y in b]
    return (min(products),max(products))

def interval_inverse(a):
    assert a[0]>0
    return (1/a[1],1/a[0])

def root_interval(a,denominator=10**15):
    assert a[0]>0
    def floor_root(q):
        q=s.Rational(q)
        value=isqrt(int(q.p)*denominator**2//int(q.q))
        return s.Rational(value,denominator)
    lo=floor_root(a[0]); hi=floor_root(a[1])+s.Rational(1,denominator)
    assert lo**2<=a[0] and hi**2>=a[1]
    return lo,hi

def positive_gap_interval():
    # Enclose the explicitly derived gap with rational interval arithmetic.
    singleton=lambda q:(s.Rational(q),s.Rational(q))
    r2=root_interval(singleton(2)); r7=root_interval(singleton(7)); r11=root_interval(singleton(11))
    den=root_interval(interval_add(singleton(43),interval_multiply(singleton(12),r11)))
    term1=interval_multiply(interval_add(singleton(23),interval_multiply(singleton(6),r11)),interval_add(r7,singleton(-1)))
    term1=interval_multiply(term1,interval_inverse(interval_multiply(singleton(60),den)))
    difference=interval_add(r2,(-r11[1],-r11[0]))
    term2=interval_multiply(interval_add(singleton(16),interval_multiply(singleton(6),r11)),difference)
    term2=interval_multiply(term2,interval_inverse(interval_multiply(singleton(s.Rational(135,2)),den)))
    result=interval_add(singleton(s.Rational(1,20)),interval_add(term1,term2))
    assert result[0]>0
    return result

def main():
    r=s.Rational; eye=s.eye(2)
    rho=s.diag(r(4,5),r(1,5)); quarter_turn=s.Matrix([[0,-1],[1,0]])
    m1=s.diag(s.sqrt(r(7,8)),s.sqrt(r(2,3)))
    m2=s.diag(s.sqrt(r(1,2)),s.sqrt(r(11,12)))*quarter_turn
    w1,w2=handoff(m1),handoff(m2)
    h1,h2=clean(w1*rho*w1.H),clean(w2*rho*w2.H)
    c1=s.diag(r(7,10),r(2,15)); c2=s.diag(r(1,10),r(11,15)); d=s.diag(r(1,10),r(1,15))
    f1=s.diag(s.sqrt(7)/10,s.sqrt(2)/15); f2=s.diag(r(1,10),s.sqrt(11)/15)
    eq(h1[:2,:2],c1,'record block 1'); eq(h2[:2,:2],c2,'record block 2')
    eq(h1[2:,2:],d,'successor 1'); eq(h2[2:,2:],d,'successor 2')
    eq(h1[:2,2:],f1,'cross block 1'); eq(h2[:2,2:],f2,'cross block 2')
    assert s.trace(c1)==s.trace(c2)==r(5,6)
    eq(erase(h1),erase(h2),'same complete restriction erasure')

    m0=s.Matrix([[r(1,2),-r(1,3)],[0,r(2,3)]])
    v0=s.Matrix([[7,-2],[2,7]])/s.sqrt(53)
    din=sqrt2(eye-m0.H*m0); dout=sqrt2(eye-m0*m0.H)
    local=dout.row_join(m0).col_join((-v0*m0.H).row_join(v0*din))
    eq(local.H*local,s.eye(4),'fixed-order local writer unitary')
    q=s.diag(1,1,0,0)
    effect=(eye-m0*m0.H).row_join(dout*m0).col_join((m0.H*dout).row_join(m0.H*m0))
    eq(local.H*q*local,effect,'Heisenberg effect block form')
    denominator=s.sqrt(43+12*s.sqrt(11))
    p1=r(7,12)+(23+6*s.sqrt(11))*s.sqrt(7)/(60*denominator)+2*(16+6*s.sqrt(11))*s.sqrt(2)/(135*denominator)
    p2=r(8,15)+(23+6*s.sqrt(11))/(60*denominator)+2*(16+6*s.sqrt(11))*s.sqrt(11)/(135*denominator)
    # Verify scalar responses directly from block expectations. Expanding all
    # sixteen output entries is unnecessary and caused slow first attempts.
    for c,f,p in [(c1,f1,p1),(c2,f2,p2)]:
        block_trace=s.trace((eye-m0*m0.H)*c)+s.trace(m0.H*m0*d)+2*s.trace(m0.H*dout*f)
        assert s.simplify(block_trace-p)==0
    gap=p1-p2
    gap_formula=r(1,20)+(23+6*s.sqrt(11))*(s.sqrt(7)-1)/(60*s.sqrt(43+12*s.sqrt(11)))+2*(16+6*s.sqrt(11))*(s.sqrt(2)-s.sqrt(11))/(135*s.sqrt(43+12*s.sqrt(11)))
    assert s.simplify(gap-gap_formula)==0
    interval=positive_gap_interval()
    assert s.simplify(s.trace(effect*(h1-h2))-gap_formula)==0
    eq(dout*m0,m0*din,'defect intertwining')
    active_trace=s.trace(m0.H*(c1-c2)*m0)-2*s.trace(m0.H*(f1-f2)*din)
    assert s.simplify(active_trace+gap_formula)==0
    # Unit trace follows exactly from both input traces and L*L=I.
    assert s.trace(h1)==s.trace(h2)==1

    pd1=s.simplify(s.trace((eye-m0*m0.H)*c1)+s.trace(m0.H*m0*d))
    pd2=s.simplify(s.trace((eye-m0*m0.H)*c2)+s.trace(m0.H*m0*d))
    assert pd1==r(7,12) and pd2==r(8,15) and pd1-pd2==r(1,20)
    dephased_delta=clean(v0*m0.H*(c1-c2)*m0*v0.H)
    expected_delta=s.Matrix([[r(187,1060),r(2,265)],[r(2,265),-r(12,53)]])
    eq(dephased_delta,expected_delta,'exact dephased successor contrast')
    assert s.trace(dephased_delta)==-r(1,20)
    eq(local*(erase(h1)-erase(h2))*local.H,s.zeros(4),'erasure kills all contrast')
    assert s.trace(q*(h1-h2))==0
    eq(effect[:2,:2],eye-m0*m0.H,'Heisenberg record block')
    assert effect[:2,:2]!=s.trace(effect[:2,:2])*eye/2

    return {
        'status':'PASS','method':'independent exact SymPy reconstruction; no production imports',
        'contract_commit':'c8a243f87d70207d93a7201d0cb32a2e5bdcb32e','sympy_version':s.__version__,
        'current_restriction_equal':True,'record_mass':'5/6','successor_block':matrix_strings(d),
        'full_record_weights':[str(p1),str(p2)],'full_record_weight_gap_exact':str(gap_formula),
        'full_record_weight_gap_decimal':str(s.N(gap,20)),
        'rigorous_gap_interval':{'lower':str(interval[0]),'upper':str(interval[1]),'lower_decimal':str(s.N(interval[0],20)),'upper_decimal':str(s.N(interval[1],20)),'positive':True},
        'same_fixed_writer_unitary':True,'effect_formula_exact':True,
        'full_successor_trace_contrast_exact':str(-gap_formula),
        'full_successor_unequal_certified_by_nonzero_trace':True,
        'dephased_record_weights':[str(pd1),str(pd2)],'dephased_record_weight_gap':'1/20',
        'dephased_successor_contrast':matrix_strings(dephased_delta),
        'identity_writer_scalar_gap':'0','complete_restriction_erasure_output_equal':True,
        'heisenberg_effect_outside_current_algebra':True,
        'scope':'One common supplied inherited cross-sector writer and current restricted reader; no autonomous invocation, native destination, or new event law claimed.'
    }

if __name__=='__main__':
    result=main(); payload=json.dumps(result,indent=2,sort_keys=True)+'\n'
    Path(__file__).with_name('exact_results.json').write_text(payload)
    print(payload,end='')
