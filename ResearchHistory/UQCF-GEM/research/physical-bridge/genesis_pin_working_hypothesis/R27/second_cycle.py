import sympy as S
s,t=S.symbols('s t',real=True)
I=S.I
h=S.sqrt(18497)
a,b,r=S.sqrt(4770)/72,S.sqrt(3490)/72,S.Rational(62,72)
A=S.radsimp(72*12*(b*b+r*r-2*b*r*23/S.sqrt(530))).simplify()
B=S.radsimp(72*(a-b)**2*72/20).simplify()
target=[72-A-B,A,B]
print(target,flush=True)
P=[64,3,5]
G=S.Matrix([[72,62,69+3*I,59+3*I],[62,72,59+3*I,69+3*I],[69-3*I,59-3*I,72,62],[59-3*I,69-3*I,62,72]])
R=G[:3,:3];v=G[:3,3]
assert R.det()==7680 and R[:2,:2].det()>0
def norm(x):return S.expand(x*x.conjugate())
branches=[v]
for k in range(3):
 pair=[i for i in range(3) if i!=k]
 m=S.expand((R.extract([k],pair)*R.extract(pair,pair).inv()*v.extract(pair,[0]))[0])
 assert m!=0
 c=S.cancel(m*v[k].conjugate()/m.conjugate())
 vv=v.copy();vv[k]=c
 assert norm(c)==norm(v[k]) and S.expand((vv.H*R.inv()*vv)[0])==72
 print('missing',k,'center',m,'reflected',c)
 if c!=v[k]:branches.append(vv)
assert len(branches)==3
D=(1+s*s)*(1+t*t)
Z=S.Matrix([(1-I*s)*(1-I*t),(1+I*s)*(1-I*t),(1-I*s)*(1+I*t)])
field=S.QQ.algebraic_field(h)
def poly(expr):return S.Poly(S.expand(expr),t,s,domain=field)
def proj(p,f):return p.resultant(f)
def infinity(p,f):
 for x,y in [(s,t),(t,s)]:
    def leading(g):
        assert g.degree(x)<=2
        return S.Poly(g.as_expr().coeff(x,2),y,domain=field)
    assert leading(p).gcd(leading(f)).degree()==0
 assert p.coeff_monomial(t**2*s**2)!=0
count=0
for l,w in enumerate(P):
 p=poly(R.det()*D-w*(Z.T*R.adjugate()*Z.conjugate())[0])
 X,Y=[P[d] for d in range(3) if d!=l]
 U,V=[target[d] for d in range(3) if d!=l]
 for branch,vv in enumerate(branches):
    g=R.row_join(vv).col_join(vv.H.row_join(S.Matrix([[72]])))
    z=list(Z)+[S.expand((Z.T*R.inv()*vv)[0])]
    f=poly(w*norm(z[3])-target[l]*D)
    infinity(p,f)
    rf=proj(p,f)
    def cross(i,j):
        # |gij - w conj(zi) zj / D|^2 times D, using f=0 for ray 3.
        y=S.expand(g[i,j].conjugate()*z[i].conjugate()*z[j])
        offset=w*target[l]-X*U-Y*V if j==3 else w*w-X*X-Y*Y
        return poly((norm(g[i,j])+offset)*D-w*(y+y.conjugate()))
    diag0=poly(2*X*Y*D);diag3=poly(2*U*V*D)
    for k in range(3):
        i,j=[a for a in range(3) if a!=k]
        d,e,f3=cross(i,j),cross(i,3),cross(j,3)
        q=diag0**2*diag3+2*d*e*f3-diag0*(e**2+f3**2)-diag3*d**2
        common=rf.gcd(proj(p,q))
        print('sector,branch,ray',l,branch,k,S.factor(common.as_expr()),flush=True)
        while common.degree()>0:
            common=common.exquo(S.Poly(s*s+1,s,domain=field))
        assert common.degree()==0
        count+=1
assert count==27
