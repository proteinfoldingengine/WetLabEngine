"""Coordinator corroboration of [268] Grok rejecting controls, using frozen
effect/evaluation helpers. This is not the reviewer's independent script."""
from pathlib import Path
exec(Path(__file__).with_name("actual_prior_silence.py").read_text().split("# [268] anchor extremum:")[0])
def witness(M):return response(M,P[1]-P[5],px)
def moment(M):
    W=S.Matrix.hstack(*[S.Matrix.hstack(M[i,:3].T,M[i,3:].T) for i in range(6)])
    return simp(W.H*W)
for c,s,expected in [(Q(4,5),Q(3,5),S.Matrix([[Q(67,100),33*S.sqrt(5)/125],[33*S.sqrt(5)/125,Q(797,500)]])),(Q(12,13),Q(5,13),S.Matrix([[Q(1753,2028),33*S.sqrt(5)/169],[33*S.sqrt(5)/169,Q(841,676)]]))]:
    M=fam(Q(1,25));M[1,:]=(c*x.T).row_join(S.sqrt(a/b)*s*x.T)
    eq(response(M,P[1],D0),a);eq(witness(M),c*c);eq(diagnostic(M,B0),Q(17,11200))
    eq(pull(M,G),expected);neq(pull(M,K),tau(K));ck(M.rank()==6)
    fails=[i for i,h0 in enumerate(H) if response(M,h0,B0)!=response(I6,h0,B0)]
    ck(fails==list(range(15)))
    print("N1 c=",c,"witness=",witness(M),"Gram=",pull(M,G),"B0 failures=",fails)
for n,kux in [(Q(1,25),7*S.sqrt(3)/10),(Q(1,841),41*S.sqrt(3)/58)]:
    M=fam(n);m=(14-5*n)/9
    M[2,:]=(S.sqrt(2-m)*u.T).row_join(S.zeros(1,3))
    eq(pull(M,G),S.eye(2));eq(witness(M),1);eq(pull(M,Kzx),S.zeros(2));eq(pull(M,Kzu),S.zeros(2))
    eq(diagnostic(M,B0),0);eq(diagnostic(M,B1),0);ck(M.rank()==5)
    C=moment(M);ck(C.rank()==3);ck(C[:6,:6].rank()==2)
    eq(pull(M,K)[1,0],kux);neq(pull(M,K),tau(K))
    eq(response(M,D,Bi),-kux/2)
    fails=[i for i,h0 in enumerate(H) if response(M,h0,B0)!=response(I6,h0,B0)]
    ck(fails==[11,12])
    print("N2 n=",n,"J=0; ranks M/C/tag0=5/3/2; Kxu=",kux,"gap=",S.simplify(3*eta-kux),"B0 failures=",fails)
kappa=2*S.sqrt(3)/21;delta=2-S.sqrt(2)*(1+kappa)
k=(3+4*ii)*kappa/5; p0=x;r=u;s0=z;q0=k*p0+S.sqrt(1-kappa**2)*s0
g0=S.sqrt(2-delta**2)*p0+delta*s0
F=simp(p(p0)+p(r)+p(g0))
eq((p0.H*q0)[0],k);eq((r.H*q0)[0],0);eq(F.det(),delta**2);eq(S.trace(F),4)
L=simp(F-delta**2/4*I)
for j in (1,2,3):ck(S.simplify(L[:j,:j].det()).is_positive)
for B,ev in [(B0,Q(3,14)),(B1,Q(1,2)-S.sqrt(10)/7)]:
    eq((1-S.sqrt(1-4*B.det()))/2,ev);ck(ev.is_positive)
print("Complex admissible overlap frame geometry control: det=delta^2, trace=4, all three strict Sylvester minors positive. Actual prior eigenvalue checks match.")
print("Exact coordinator assertions including frozen helper checks:",count)
