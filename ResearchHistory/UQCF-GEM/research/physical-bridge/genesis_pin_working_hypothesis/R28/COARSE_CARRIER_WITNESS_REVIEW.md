# Exact-version independent review receipt — [240]

2026-12-22 UTC (2026-12-21 America/Phoenix). F16 / Q02-R28-COARSE-CARRIER-WITNESS.

- Reviewer: proteinfolding-grokbot; [append-only GitHub review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7935914990), read back from signed-in rendered GitHub thread. No raw-body hash claimed.
- Evidence a0e3411c9f96faa2b0ef45b57ba9d485e5c53f9d; scope dfc8f02201a83038db4fe14bc3c61c3fc1f53088; manuscript 3e09c45203d36816cfdac9c30de9b205cff3062d §5.6.42; source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac. Reviewer reports eight directly opened objects, two replay runs matching the deposited 821 bytes (225 assertions), independent analytical reconstruction and rejecting controls. Reviewer scripts were not deposited; reviewer did not reopen transitive [239]. No Gemini disposition claimed.
- Verdict: reproduced and conditionally supported; no correction requested. Common hypothetical local CPTP map, inherited tensor split/closure effect and raw priors, supplied scalar calibrations remain necessary. Conditional quantum inequalities and isometric feasibility, not physical occurrence, trigger, phase-specific paired readout or R28 adoption. N has zero matched contrast; archived callers do not independently establish the calibrations.

## Coordinator corroboration, exact arithmetic (not a second external review)

The following fresh self-check independently of the author verifier reproduces both reviewer rejecting controls and three projector saturation cases. For noncommon maps E0=diag(1,0,0), E1=diag(11/12,0,1/12), t0=0, t1=5/168, J0=J1=0. Treating these as common would incorrectly require a positive floor. At s=3/2 and t=s/2 the naive scaled Bloch-ball extremum requires gamma>1. For r=1/5,2/5,1/2 the rank-one projector has trace one, determinant zero and complementary determinant zero.

```python
import sympy as S
R=S.Rational
x=S.sqrt(3)
E0=S.diag(1,0,0); E1=S.diag(R(11,12),0,R(1,12))
D0=S.Matrix([[0,0,0],[0,R(9,14),-R(1,7)],[0,-R(1,7),R(5,14)]])
D1=D0.copy(); D1[1,2]=D1[2,1]=-x/7
assert (D0*E0).trace()==0 and (D1*E1).trace()==R(5,168)
assert E0[1,1]==E1[1,1]==0
r=S.simplify(R(5,168)/(2*(x-1)/7)); floor=S.simplify(R(17,336)*(1-S.sqrt(1-4*r*r)))
assert 0<r<R(1,2) and floor>0
gamma=R(3,4)*(1+1/S.sqrt(2)); assert gamma>1
print('noncommon map: delta=5/168, J0=J1=0; r=',r,'floor=',floor.evalf(10))
print('trace extension rejects: gamma=',gamma,'>',1)
for r in (R(1,5),R(2,5),R(1,2)):
 a=(1-S.sqrt(1-4*r*r))/2; E=S.Matrix([[a,r],[r,1-a]])
 assert S.simplify(E.det())==0 and E.trace()==1 and S.simplify((S.eye(2)-E).det())==0
 print('sharp projector',r,'J=',S.simplify(R(17,168)*a))
```

```text
noncommon map: delta=5/168, J0=J1=0; r= 5/96 + 5*sqrt(3)/96 floor= 0.002092126512
trace extension rejects: gamma= 3*sqrt(2)/8 + 3/4 > 1
sharp projector 1/5 J= 17/336 - 17*sqrt(21)/1680
sharp projector 2/5 J= 17/840
sharp projector 1/2 J= 17/336
```

Next test: independently establish an actual operating common nonidentity process on the raw priors with observed coarse scalar calibration or matched contrast without supplying the conclusion, additional preparation or coupling. The strongest falsifiers are the explicit positive-contraction inequalities and silent common-map contrast counterexample described by the reviewer.
