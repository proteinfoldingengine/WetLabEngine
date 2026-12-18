"""Break every phase tie along continuous families. Run without -O."""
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
seeds=[
(2,0,False,[0.7763220540100407, 2.611432765661323, 2.556852635085536, 5.309494226471434, 1.7614987911189408, 3.5317320601104516, -4.332951806870315]),
(2,1,False,[-4.395067505108475, -1.7920173898873462, 2.6548759920486056, -1.9331925900064093, 1.6625505885204441, 3.3194406148175792, 2.9333853068823887]),
(2,2,False,[1.5997587199094765, 4.3152114671391235, 0.3905050997250546, 1.0664635165395449, -4.6363206086436, 3.1402733066208652, 0.3063842281023508]),
(0,0,False,[1.704822892516343, -2.7041004212598696, -0.8422801481881335, 1.3928480786605741, 0.8974331486936986, 0.9689942002195068, -1.9209262110555665]),
(0,1,False,[4.706358682846794, -3.282609957260617, 1.1812963365388802, 1.0729907870938367, 0.33024895776809604, 1.1586355568364184, 2.916915855850004]),
(0,2,False,[-1.574512441424442, -3.2678442360752866, -1.2023286738833439, 1.985668168366051, 0.04489374851741146, -1.1750903551190137, 0.3037649921805234]),
(1,0,False,[0.8617882386273923, 0.9730679124503276, -1.2239740281219371, 6.612090084374278, 4.2641945735138815, 2.4791740834217064, -0.6325797805083643]),
(1,1,False,[0.34189048364580293, 1.1564818894469544, 4.193951185620916, -2.0894694023075324, -1.6677138586049314, -3.3379115059197284, 0.20409246929447913]),
(1,2,False,[-1.555315791986511, -0.19587091219051092, -4.799069328102097, -5.014654398431378, 2.81717606870035, -2.1186746469638806, 3.4090089089524387]),
(0,2,True,[1.5696646853865828, -3.125463594720091, -3.0707038755966605, -3.0629257931341574, 1.644645067586447, 0.061644870870112806, -0.22830311913710027]),
(1,2,True,[-4.711204031874445, 0.07258231228158633, -9.496368130492447, -0.07404652664808095, -4.638191410039107, -3.1066589203587873, 2.9425748145079855]),
]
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
 U,V=G[5],G[2]
 loops=[L*M*cj(N),L*G[4]*cj(V),N*U*cj(V),M*U*cj(G[4])]
 assert all(z.real>0 and 0 not in z.imag for z in loops)
 if full_sign:
    assert loops[0].imag*loops[1].imag<0 and loops[0].imag*loops[3].imag>0
    assert loops[0].imag*loops[2].imag<0


 F=[sq(g)-z**2 for g,z in zip(G,(r,a,b,b,a,r))]+[(L*M*cj(N)+N*U*cj(V)).imag]
 columns=[]
 for Z in D:
    H=[dot(Z[x],Q[y])+dot(Q[x],Z[y]) for x,y in edges]
    h,m,n=H[0],H[3],H[1]
    columns.append([2*(cj(g)*z).real for g,z in zip(G,H)]+[((h*M+L*m)*cj(N)+L*M*cj(n)+n*U*cj(V)+N*H[5]*cj(V)+N*U*cj(H[2])).imag])
 return iv.matrix(F),iv.matrix(columns).T,loops
for k,l,full_sign,seed in seeds:
 x=[R(str(y)) for y in seed]
 width=R('1e-6')
 epsilon=R('1e-9')
 F,J,_=system(k,l,x)
 F[6]-=R([-1,1])*epsilon
 _,H,loops=system(k,l,[y+R([-1,1])*width for y in x])
 for i,j in [(0,2),(1,3)]:assert loops[i].imag*loops[j].imag<0
 for i in (0,2):
    for j in (1,3):
      assert abs(abs(loops[i].imag)-abs(loops[j].imag))>R('0.0005')
 Y=iv.matrix(np.linalg.inv([[float(t.mid) for t in row] for row in J.tolist()]).tolist())
 E=iv.eye(7)-Y*H
 ratio=max(abs(t).b for t in Y*F)/width+max(sum(abs(E[i,j]) for j in range(7)).b for i in range(7))
 print(k,l,full_sign,float(ratio.b))
 assert ratio<1
assert len(seeds)==11 and len(set((k,l) for k,l,_,_ in seeds))==9
