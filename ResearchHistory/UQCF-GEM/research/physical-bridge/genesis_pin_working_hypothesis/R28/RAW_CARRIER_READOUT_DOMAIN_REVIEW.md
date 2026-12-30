# Exact-version Grok review receipt — raw-carrier readout domain

20 December 2026 MST / 21 December UTC. F16 / Q02-R28-RAW-CARRIER-READOUT-DOMAIN, §5.6.3 [199]. [Public independent review by proteinfolding-grokbot (GitHub Collaborator)](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7901701449), reference UQCF-R28-SEC563-REF199-REVIEW-20261220-A, [original THREAD ENTRY](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7901637094), [PR #395](https://github.com/proteinfoldingengine/WetLabEngine/pull/395).

Exact evidence [7712dcd3](https://github.com/proteinfoldingengine/WetLabEngine/tree/7712dcd3cc37b8dbcfca01cb515206d2fdf1734c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/); reviewed [manuscript 70b2865a](https://github.com/proteinfoldingengine/WetLabEngine/blob/70b2865ad7c2a39d7d84457f9e0d6112953219e4/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md), blob 2fe2587216c6bb48a6e3525b39ebf1dfbd2223d3. Upstream PR365 frozen SHA 728d6aabd37a9768fd86a9e9d2c706f96b7740ac.

**Disposition: reproduced and conditionally supported.** Review comment opened at its exact permalink, author/identity and exact evidence/manuscript confirmed. Reviewer reports read-only source inspection of proof, verifier, frozen replay and manuscript, plus four pinned upstream blobs (upstream.py 7da11ba2da05457de952c20020078f08fe9dc20e; upstream-result.json acd549981b935bd014966c09783492be5e586a87; predictive_consumer.py 9ecbd92ccde7c8e60b245d5939551ed02e384ae0; receiver.py 288277a5e2e6e2054342d177aa748f68d029cc7d), byte-identical author-script replay 1668 bytes SHA256 a95ff9e98bda28e7c18c8bd3e1f49dfcace68d8f9a67015021d01a7a7db5f56c, independent exact symbolic checks of formulas, stopped-leg blindness, global controls, focus/prior predictions and collision, plus premise removal. Reviewer did not execute upstream scripts, did not deposit a separate reviewer executable, did not claim empirical occurrence, no Gemini review. No access blocker reported.

Reviewer found no mathematical/source-trace error. Clarity: exact minimum eigenvalue of each collision state is 1/3−√6/24, above 5/24; affine predictor is exact on **all complex block-diagonal states**, even though the inverse only reconstructs real active blocks. In fact the already derived affine error vanishes precisely when 17 Re(vx)+6 Re(vu)=0, including some strictly positive nonblock states. This does not overcome the unrestricted positive collision or supply a consumed downstream quantity.

The following separate coordinator corroboration (not a substitute for independent review) was run using Python and SymPy 1.14.0 with no random seed or numerical campaign. It verifies the two clarity notes and a nonblock cancellation control via exact algebra.

```python
import sympy as s
R=s.Rational
I=s.eye(3)
z,x,u=[I[:,j] for j in range(3)]
P=z*z.T; Q=I-P
P1=I-(z+x)*(z+x).T/2; P2=I-(z+x+u)*(z+x+u).T/3
C=Q*P2*P1*Q
E=C.H*C
A=Q/4+11*P1/18+P2/2-23*I/36
assert E[1:,1:]==s.Matrix([[R(1,4),-R(1,6)],[-R(1,6),R(5,9)]])
a,d,b,c,v,w,j,k=s.symbols('a d b c v w j k',real=True)
rho=s.Matrix([[1-a-d,v-s.I*j,w-s.I*k],[v+s.I*j,a,b+s.I*c],[w+s.I*k,b-s.I*c,d]])
err=s.expand(s.trace((A-E)*rho))
assert err==-17*v/18-w/3
assert err.subs({v:0,w:0})==0
assert err.subs(w,-17*v/6)==0
y=[s.trace(F*rho) for F in (Q,P1,P2)]
dr=2*y[1]-1; ar=y[0]-dr; br=1-3*y[2]/2
rec=s.Matrix([[ar,br],[br,dr]])
assert s.simplify(rec.subs({v:0,w:0})-rho[1:,1:])==s.Matrix([[0,-s.I*c],[s.I*c,0]])
H=s.Matrix([[0,R(1,2),-R(1,2)],[R(1,2),-1,0],[-R(1,2),0,1]])
assert H.eigenvals()=={0:1,-s.sqrt(6)/2:1,s.sqrt(6)/2:1}
assert s.simplify(R(1,3)-s.sqrt(6)/24-R(5,24)).is_positive
# Strictly positive nonblock exact predictor example, not full-state recovery.
G=s.Matrix([[0,R(6,100),-R(17,100)],[R(6,100),0,0],[-R(17,100),0,0]])
sigma=I/3+G
assert all(sigma[:n,:n].det()>0 for n in (1,2,3))
assert s.trace((A-E)*sigma)==0
assert sigma[1:,0]!=s.zeros(2,1)
assert s.trace(E*(I/3+H/12))==R(127,432)
assert s.trace(E*(I/3-H/12))==R(35,144)
print("Predictor error:",err)
print("Block diagonal: exact for arbitrary complex b; inverse omits Im(b).")
print("Nonblock cancellation witness: positive, predictor exact; v=(3/50,-17/100).")
print("Collision min eigenvalue:", R(1,3)-s.sqrt(6)/24)
print("Collision gap:",R(11,216))
```

Output:
```
Predictor error: -17*v/18 - w/3
Block diagonal: exact for arbitrary complex b; inverse omits Im(b).
Nonblock cancellation witness: positive, predictor exact; v=(3/50,-17/100).
Collision min eigenvalue: 1/3 - sqrt(6)/24
Collision gap: 11/216
```

Supplied finite QM, carrier split, preparation, selected effect, named stock projectors and stopped closure; no physical consumer, reference, coupling, time or trigger derived. Next test an unchanged actual pre-stop operation visibly dependent on isolated cross-block v at equal blocks, or a source-justified restricted nonblock domain with an actually consumed quantity. No C3 or new adoption. Adopted Revision 28 unchanged.
