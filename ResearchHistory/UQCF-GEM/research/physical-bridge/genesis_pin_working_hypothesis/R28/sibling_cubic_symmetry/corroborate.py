import sympy as s
Q=s.Rational; I=s.I
def simp(x):return s.simplify(s.expand_complex(x))
def gram(V):return (V.H*V).applyfunc(simp)
W=s.ones(5)*Q(1,3)
for j in range(5):W[j,j]=1
for i,j,w in [(0,1,Q(4,5)),(0,2,Q(1,2)),(1,2,Q(2,5)),(3,4,Q(1,9))]:W[i,j]=W[j,i]=w
p=[0,1,2,4,3]
def check(V,kind):
 G=gram(V);S=(V*V.H).applyfunc(simp)
 assert (G.multiply_elementwise(G.conjugate())-W).applyfunc(simp)==s.zeros(5)
 assert (G.extract(p,p)-(G.conjugate() if kind=="anti" else G)).applyfunc(simp)==s.zeros(5)
 assert S.det().simplify()>0
 return simp(s.trace(S**3)),simp(S.det())
h=s.Matrix([1,0,0,0]);a=s.Matrix([2,1,0,0])/s.sqrt(5);y=s.Matrix([1,0,1,0])/s.sqrt(2)
def anti(r):
 v=(1-r)/2+I*s.sqrt(r-(1-r)**2/4)
 b=s.Matrix([1,I,v,s.sqrt((1-r)/r)*v])/s.sqrt(3)
 return check(s.Matrix.hstack(h,a,y,b,b.conjugate()),"anti")
lo,dlo=anti(Q(1,2));hi,dhi=anti(Q(1,4));v,det=anti(Q(1,5))
assert simp(lo-(Q(149,4)+s.sqrt(7)/3))==0 and lo<Q(194,5)
assert simp(hi-(Q(1557,40)+3*s.sqrt(7)/10))==0 and hi>Q(194,5)
assert v==Q(604,15) and det==Q(28,75)
# Whole interval r in [1/4,1/2]: norm |v|^2=r; 4r-(1-r)^2 positive, |w|^2=1-r; anchors span plane and w!=0. Therefore exact full rank/mirror and W for each r, continuity proves target.
u=(1+I*s.sqrt(31))/8;v=(1+I*s.sqrt(7))/4
b=s.Matrix([1,u,v,1])/s.sqrt(3);z=s.Matrix([1,u,v,-1])/s.sqrt(3)
cu,du=check(s.Matrix.hstack(h,a,y,b,z),"unitary")
assert simp(cu-(Q(967,24)+s.sqrt(217)/40))==0
print("Rank-four antiunitary exact W and rank: endpoint cubic values",lo,hi,"straddle 194/5; third",v if False else Q(604,15))
print("Rank-four unitary exact W, rank, swap; cubic",cu)
print("Real-rank premise release: rank-four counterexample follows from IVT, not numerical root.")
