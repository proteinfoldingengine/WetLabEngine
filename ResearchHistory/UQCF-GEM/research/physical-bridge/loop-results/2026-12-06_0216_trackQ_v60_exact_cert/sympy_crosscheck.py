"""Independent second exact check of the dual certificates with sympy Rational matrices (not Fraction loops)."""
import json, itertools, sympy as sp
import mechanisms as M
C=itertools.combinations
certs=json.load(open('exact_certificates.json')); ok=True
for key,cert in certs.items():
    s=cert['sizes']; k=sum(s)
    core={frozenset(t) for t in M.group_core(M.group_parts(s),3,True)}   # inherited v16.54 core (independent of cert_verify's core_of)
    T=[frozenset(t) for t in C(range(k),3)]; P=list(C(range(k),2)); Q=list(C(range(k),4))
    A=sp.Matrix([[1 if set(p)<=t else 0 for t in T] for p in P]); Qm=sp.Matrix([[1 if t<=set(q) else 0 for t in T] for q in Q])
    b=sp.Matrix([sum(1 for t in core if set(p)<=t) for p in P]); c=sp.Matrix([0 if t in core else 1 for t in T])
    g=lambda d,keys:sp.Matrix([sp.Rational(d.get(",".join(map(str,kk)),'0')) for kk in keys])
    lam=g(cert['lambda'],P); mu=g(cert['mu'],Q); nu=g(cert['nu'],[sorted(t) for t in T])
    red=A.T*lam-Qm.T*mu+nu-c
    dual_feas=all(v>=0 for v in red) and all(v>=0 for v in mu) and all(v>=0 for v in nu)
    B=(lam.T*b)[0]-sum(mu)+sum(nu)
    x=sp.Matrix([1 if t in core else 0 for t in T])
    primal=(A*x==b) and all(v>=1 for v in Qm*x)
    good=dual_feas and B==0 and primal; ok&=good
    print(key,'dual_feasible',dual_feas,'bound',B,'core_primal_feasible',primal,'->',good)
print('SYMPY CROSSCHECK ALL OK:',ok)
