from fractions import Fraction as F
from itertools import product
# Gaussian integers exactly represented as pairs of Python ints.
Z=(0,0); O=(1,0); I=(0,1)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def gs(xs):
    s=Z
    for x in xs: s=add(s,x)
    return s
def mm(a,b): return tuple(tuple(gs(mul(a[i][k],b[k][j]) for k in range(2)) for j in range(2)) for i in range(2))
def trace(a): return add(a[0][0],a[1][1])
def dagger(a): return tuple(tuple(conj(a[j][i]) for j in range(2)) for i in range(2))
# A=2P. Independent rank-one computation uses unnormalized spinors u,
# A = 2 u u† / (u†u), with exact integer factors 1 or 2.
spinors={'Z+':(O,Z),'Z-':(Z,O),'X+':(O,O),'X-':(O,(-1,0)),'Y+':(O,I),'Y-':(O,(0,-1))}
mat={'Z+':(( (2,0),Z),(Z,Z)), 'Z-':((Z,Z),(Z,(2,0))), 'X+':((O,O),(O,O)), 'X-':((O,(-1,0)),((-1,0),O)), 'Y+':((O,(0,-1)),(I,O)), 'Y-':((O,I),((0,-1),O))}
def dot(a,b): return gs(mul(conj(x),y) for x,y in zip(a,b))
def spin_trace(labels):
    us=[spinors[x] for x in labels]; factor=1; result=O
    for i,u in enumerate(us):
        factor*=2//dot(u,u)[0]
        result=mul(result,dot(u,us[(i+1)%len(us)]))
    return result[0]*factor,result[1]*factor
frame=[]
for axis,w in [('Z',F(1,2)),('X',F(1,3)),('Y',F(1,6))]:
    frame.append((axis+'+',w)); frame.extend([(axis+'-',w/4)]*4)
n=len(frame); labels=[x[0] for x in frame]; weights=[x[1] for x in frame]
for i,j in product(range(2),repeat=2):
    assert tuple(sum(w*mat[l][i][j][k]/2 for l,w in frame) for k in range(2)) == ((1,0) if i==j else (0,0))
words=list(product(range(n),repeat=2)); B={w:mm(mat[labels[w[1]]],mat[labels[w[0]]]) for w in words}
def expected(w,z):
    a,b=w;c,d=z
    return spin_trace([labels[b],labels[a],labels[c],labels[d]])
records={(w,z):trace(mm(B[w],dagger(B[z]))) for w,z in product(words,repeat=2)}
def validate(rows):
    seen=set()
    for key,val in rows:
        assert key not in seen and key[0] in B and key[1] in B and val==expected(*key)
        seen.add(key)
    assert seen==set(product(words,repeat=2))
validate(records.items())
assert all(records[w[::-1],z[::-1]]==conj(v) for (w,z),v in records.items())
assert all(records[w,z]==conj(records[z,w]) for w,z in records)
def prob(w): return weights[w[0]]*weights[w[1]]*records[w,w][0]/32
m1=[sum(prob((i,j)) for j in range(n)) for i in range(n)];m2=[sum(prob((j,i)) for j in range(n)) for i in range(n)]
assert m1==m2==[w/2 for w in weights] and sum(m1)==1
order=sorted(range(n),key=lambda i:m1[i],reverse=True); a,b,c=order[:3]
assert m1[a]>m1[b]>m1[c]>m1[order[3]]
def tri(ws,phase=None):
    out=O; scalar=F(1,32**3)
    for k,w in enumerate(ws):
        z=ws[(k+1)%3]; val=records[w,z]
        if phase: val=mul(mul(phase[k],val),conj(phase[(k+1)%3]))
        out=mul(out,val);scalar*=weights[w[0]]*weights[w[1]]
    return tuple(scalar*x for x in out)
ws=[(a,b),(a,c),(a,a)]; rev=[w[::-1] for w in ws]
t1,t2=tri(ws),tri(rev);assert t1[1]!=0 and t2==(t1[0],-t1[1])
phases=[O,I,(-1,0),(0,-1)]
for ps in product(phases,repeat=3): assert tri(ws,ps)==t1 and tri(rev,ps)==t2
for k in range(n):
    for perm in [list(range(k,n))+list(range(k)),list(reversed(list(range(k,n))+list(range(k))))]:
        ranks=sorted(range(n),key=lambda i:m1[perm[i]],reverse=True)
        aa,bb,cc=[perm[i] for i in ranks[:3]]
        assert tri([(aa,bb),(aa,cc),(aa,aa)])==t1
# Tied positive weights defeat unique selection; real rays lack imaginary phase.
assert len(set([F(1,3)]*3))==1
real=['Z+','Z-','X+','X-']; assert all(spin_trace(x)[1]==0 for x in product(real,repeat=4))
# Observer-free carrier: sum w_i P_i=I (checked); unital trace-preserving implies I/2 after either slot.
rows=list(records.items()); failures=0
for damaged in [rows[1:],rows+[rows[0]],[(rows[0][0],(999,0))]+rows[1:]]:
    try: validate(damaged)
    except AssertionError: failures+=1
assert failures==3
print('words',len(words),'entries',len(records),'total',sum(m1))
print('top marginal weights',m1[a],m1[b],m1[c])
print('raw triangles',t1,t2)
print('conditional triangles',tuple(x/m1[a]**3 for x in t1),tuple(x/m1[a]**3 for x in t2))
print('phase controls',64,'permutation controls',2*n,'real trace controls',4**4,'rejected corruptions',failures)
