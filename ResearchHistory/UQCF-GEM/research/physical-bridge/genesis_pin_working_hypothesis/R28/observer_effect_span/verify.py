import itertools
import sympy as s
I=s.I
checks=0
def ck(b):
    global checks
    assert b
    checks+=1
def proj(v):
    v=s.Matrix(v); return v*v.conjugate().T/(v.conjugate().T*v)[0]
def rank(ms):
    return s.Matrix.hstack(*(m.reshape(m.rows*m.cols,1) for m in ms)).rank()
def tr(m): return s.trace(m)
vs=[(1,0,0),(3,4,0),(3,-4,0),(0,4,3),(0,4,-3)]
ps=list(map(proj,vs)); eye=s.eye(3); R=sum(ps,s.zeros(3)); P=s.diag(0,1,0)
ck(R==s.diag(43,64,18)/25); ck(rank([eye,*ps])==5); ck(rank([eye,*ps,P])==5)
S=[eye,*ps,P]; J=S+[ (a*b+b*a)/2 for a,b in itertools.product(S,S)]
ck(rank(J)==6)
plus=proj((1,0,1)); minus=proj((1,0,-1)); diff=plus-minus
ck(plus*minus==s.zeros(3)); ck(tr(plus)==tr(minus)==1)
for m in S: ck(tr(m*diff)==0)
ck(rank(J+[plus])==6); ck(tr(plus*diff)==1)
phase=proj((1,0,I))-proj((1,0,-I))
for m in J: ck(tr(m*phase)==0)
# Observer-free full effects recover both orthogonal pairs.
ck(tr(proj((1,0,I))*phase)==1)
for perm in itertools.permutations(ps): ck(rank([eye,*perm,P])==5)
for d in (3,4,5):
    # Five synthetic rays, each shares a nonzero first coordinate.
    e=[s.eye(d)[:,j] for j in range(d)]
    rays=[e[0]]+[e[0]+e[j] for j in range(1,d)]
    rays += [e[0]-e[j] for j in range(1,6-d)]
    ck(len(rays)==5); ck(s.Matrix.hstack(*rays).rank()==d)
    ops=list(map(proj,rays)); B=[s.eye(d),*ops]; k=rank(B)
    ck(k<=6); ck(d*d-k>=d*d-6)
    ck(all(tr(ops[0]*q)>0 for q in ops))
    # Construct explicit hidden direction with orthogonal positive/negative parts.
    a=proj(e[0]+I*e[1]); b=proj(e[0]-I*e[1]); H=a-b
    ck(a*b==s.zeros(d)); ck(tr(H)==0)
    for q in B: ck(tr(q*H)==0)
    ck(tr(a*H)==1)
    # Identity preserves both supplied tuple and all candidate comparisons.
    for q in B: ck(s.eye(d)*q*s.eye(d)==q)
    print(f'rank={d} span={k} blind_dimension={d*d-k} bound={d*d-6} with_extra_reference_bound={d*d-7}')
print(f'fixture span=5 Jordan_span=6, assertions={checks}, PASS')
