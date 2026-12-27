"""Exact outward certificate extending the late cut, with inherited witness controls."""
from fractions import Fraction as Q
from mpmath import iv
from late_separator import interval, lower_bound, point
from certify import block, g_original, square, direction, wide
from calibration import conj
iv.dps=55
M=iv.mpf
A,B=Q(3,4),Q(7,8)
def excluded(a,b):
    v,mid=interval(a,b),interval((a+b)/2)
    mat,_,pivot,rate,shift=block(v)
    if not (pivot>0 and 1-square(mat[1,2])>0 and rate>0):
        return False
    x,y=g_original[2],g_original[3]
    u=mat[2,3]
    antipode=1-square(u)-square(x)-square(y)-2*(u*y*conj(iv,x)).real
    if not antipode < -M(1)/100000:
        return False
    lb=lower_bound(mat,iv.mpc(3,-4)/5,v,shift,mid)
    return lb is not None and lb > M(1)/100000
def valid_cover(rows):
    if not rows:return False
    t=A
    for a,b in rows:
        if a!=t or b<=a: return False
        t=b
    return t==B
def cover():
    rows=[]; todo=[(A,B,0)]
    while todo:
        a,b,d=todo.pop()
        if excluded(a,b): rows.append((a,b));continue
        if d>=14:raise ValueError((str(a),str(b),d))
        m=(a+b)/2;todo.extend([(m,b,d+1),(a,m,d+1)])
    assert valid_cover(rows)
    assert not valid_cover(rows[1:])
    assert not valid_cover(rows+[rows[-1]])
    assert not valid_cover(rows[:1]+rows[2:]+[rows[1]])
    return rows
def witnesses():
    # Inherited reference-320 aligned section: actual frozen table and its certified root width.
    assert any(a==768 for a,_ in wide)
    raw=next(row for a,row in wide if a==768)
    point(interval(A),raw,M(2)/100,True)
    # Ref326's negative sign-switch endpoint belongs to ref327's tilted-connected component.
    from sign_switch import case, lo, hi
    h=-M(1)/100
    case(h)
    q=h*M(3)/16*M([lo.a,hi.b])
    assert -M(1)/2 < q and q<0
    # The tilted witness itself has positive q (not negative); check the exact endpoint bracket.
    from cert_splice import certify, TILTED
    lo2,hi2,_=certify(Q(1),Q(1))
    q2=TILTED[3]*M(3)/16*M([lo2.a,hi2.b])
    assert q2>0
    print("PASS same v=3/4: aligned q<-1/2; switch negative q in (-1/2,0); tilted q>0")
if __name__=="__main__":
    rows=cover()
    print("PASS both phase exclusions [3/4,7/8]:",len(rows),"outward cells",flush=True)
    print("PASS exact coverage and missing/duplicated/substituted order controls",flush=True)
    witnesses()
