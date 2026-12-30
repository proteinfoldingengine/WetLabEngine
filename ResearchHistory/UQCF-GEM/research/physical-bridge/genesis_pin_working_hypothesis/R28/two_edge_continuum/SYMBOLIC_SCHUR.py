import sympy as s
S,A,c,t,D,h,jr,ji,u,v=s.symbols("sigma A c t delta b j_real j_imag w_real w_imag",real=True)
j=jr+s.I*ji
w=u+s.I*v
B=s.Matrix([[S,A*S+w+D*j],[A*S+s.conjugate(w+D*j),A*A*S+2*D*(A*jr+c/t)-D*D*h]])
form=2*S*D*c/t-2*A*S*u-S*D*D*h-((u+D*jr)**2+(v+D*ji)**2)
assert s.expand(B.det()-form)==0
print("PASS exact symbolic two-entry Schur determinant sign and cross terms")
