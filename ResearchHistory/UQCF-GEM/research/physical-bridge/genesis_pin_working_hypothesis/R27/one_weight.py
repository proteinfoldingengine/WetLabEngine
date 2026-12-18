"""One retained sector weight, freely varying fourth-ray phases. Run without -O."""
from mpmath import iv
from itertools import combinations
import numpy as np
iv.dps=45
R,C=iv.mpf,iv.mpc
def cj(x):return C(x.real,-x.imag)
def sq(x):return x.real**2+x.imag**2
p=[iv.sqrt(R(x)/72) for x in (64,3,5)]
u,v,w=[R(x)/72 for x in (64,3,5)]
a=iv.sqrt(4770)/72;b=iv.sqrt(3490)/72;r=R(62)/72
A0=12*(b*b+r*r-2*b*r*23/iv.sqrt(530))
B0=(a-b)**2*72/20
d=[iv.sqrt(x) for x in (1-A0-B0,A0,B0)]
seeds={
(2,0):[-3.230560972805458, 1.416364866194565, 0.48978855833088064, -0.9500246671969061, 2.268652059020035, 2.3807470665359864, 0.23360812972831485],
(2,1):[-0.02686421231199351, 3.1599539129765266, 1.5713948729691756, 3.0411433829758336, -1.6613899314746619, 3.2284016068951367, 2.8665146892182625],
(0,0):[-1.5705876245522294, 3.0504431661560316, -3.141390130761839, 0.002658306512292218, -1.6448559741144297, -0.05244580927403676, -2.2298519223274242],
(0,1):[-1.5705881758365023, 3.0504362877831612, 0.0001991348044682145, 3.1442419457528894, -1.6448558606234411, -0.05245324337695375, 0.2725533993883668],
(0,2):[-1.5809007473032521, -3.0727757286246002, 3.0403948354567345, -3.0373796797845376, -1.6391470706150904, 0.03998482216250439, -0.2351429656776462],
(1,0):[-1.5024151608686354, 0.2548757987957319, -2.5039888994292565, 1.033333900582983, -2.2939549688525345, -2.365614200898585, -1.820036252241321],
(1,1):[4.7123981556531325, -0.09380783374946466, -0.00020566351414305053, -3.144249085924604, 4.638123632080708, -3.1966916480515533, 0.2725534020167303],
(1,2):[-1.5721756238220421, -0.0265626253741018, -6.162398067907807, -3.2534394705532566, 4.637527338324119, 3.0708909897515744, 0.1900444468782318],
}
def dot(x,y):return sum(cj(a)*b for a,b in zip(x,y))
def system(k,l,t):
 i,j=[o for o in range(3) if o!=k]
 Q=[p.copy() for _ in range(3)]+[d.copy()]
 D=[[[0]*3 for _ in range(4)] for _ in range(7)]
 m,n=[o for o in range(3) if o!=l]
 h=iv.sqrt(1-p[l]**2)
 Q[k][m]=h*iv.cos(t[6]);Q[k][n]=h*iv.sin(t[6])
 D[6][k][m]=-Q[k][n];D[6][k][n]=Q[k][m]
 for c in range(6):
    z=(j,k,3)[c//2];o=c%2+1
    f=C(iv.cos(t[c]),iv.sin(t[c]))
    Q[z][o]*=f
    D[6][z][o]*=f
    D[c][z][o]=C(0,1)*Q[z][o]
 edges=list(combinations(range(4),2))
 G=[dot(Q[x],Q[y]) for x,y in edges]
 L,M,N=G[0],G[3],G[1]
 assert (L*M*cj(N)).real>0
 F=[sq(g)-z**2 for g,z in zip(G,(r,a,b,b,a,r))]+[(L*M*cj(N)).imag-R(155)/31104]
 columns=[]
 for Z in D:
    H=[dot(Z[x],Q[y])+dot(Q[x],Z[y]) for x,y in edges]
    h,m,n=H[0],H[3],H[1]
    columns.append([2*(cj(g)*z).real for g,z in zip(G,H)]+[((h*M+L*m)*cj(N)+L*M*cj(n)).imag])
 return iv.matrix(F),iv.matrix(columns).T
for (k,l),seed in seeds.items():
 x=[R(str(y)) for y in seed]
 width=R('1e-9')
 F,J=system(k,l,x)
 _,H=system(k,l,[y+R([-1,1])*width for y in x])
 Y=iv.matrix(np.linalg.inv([[float(t.mid) for t in row] for row in J.tolist()]).tolist())
 E=iv.eye(7)-Y*H
 ratio=max(abs(t).b for t in Y*F)/width+max(sum(abs(E[i,j]) for j in range(7)).b for i in range(7))
 print(k,l,float(ratio.b))
 assert ratio<1
assert set(seeds)=={(k,l) for k in range(3) for l in range(3)}-{(2,2)}
L=(a+b)/2
J=v*A0
cosine=(L**2+J-u*(1-A0-B0))/(2*L*iv.sqrt(J))
assert -1<cosine<1
center=iv.sqrt(sq(C(u,-v)*L/(u+v)+(b-a)/2))
radius=iv.sqrt(2*u*v/(u+v)*(1-B0-L**2/(u+v)))
assert center-radius<r<center+radius
print('2 2 circle',float((center-radius).mid),float(r.mid),float((center+radius).mid))
