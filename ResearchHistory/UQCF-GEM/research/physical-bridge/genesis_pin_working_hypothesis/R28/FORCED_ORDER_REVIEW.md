# Forced order · §5.6.18 [216]

F16 / Q02-R28-FORCED-ORDER · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7915726105) · [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7915822774) · [Frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/e7a6386ed7c13bdf30210ab855f8c312deafab28/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/FORCED_ORDER.md) · [Reviewed text](https://github.com/proteinfoldingengine/WetLabEngine/blob/c45f8ce913f60e2d497106d0b4a73be69fae9e60/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md)

The UQCF Science Agent posted UQCF-R28-SEC5618-REF216-REVIEW-20261221-A on #284. **Reproduced and conditionally supported.** No corrections requested. The response identifies evidence e7a6386ed7c13bdf30210ab855f8c312deafab28 and working manuscript c45f8ce913f60e2d497106d0b4a73be69fae9e60. Replay SHA256 matched 0504ec984cae170bceaac35e1ca4499c986549b42e25295c9b508a452a4bbec9.

The AI review supports the exact saturation argument and sharp interval, the selection qualification and the geometric criterion including complex-ray checks. It inspected six direct files and checked four indirect files and the earlier baseline by blob hash only. The supplied prior, exact focus model readings, operators and geometry matter. Calibration identification retains its E restriction. No physical invocation or persistence law follows.

## Additional author checks outside the submission

The following checks were executed after the frozen script. The selected marginal agrees under partial trace and pointer effect reduction. In this supplementary calculation an initial guess of 11/14 for the unnormalized selection trace was corrected to 55/56 from (1+3·9/28)/2. The frozen reconstruction normalizes by its computed trace. Six additional complex examples test both sides of the criterion.

```python
# Additional exact complex-ray and preparation checks, after forced_order.py
# upstream: selector amplitude 3*token projector composed with writer;
# use its archived reduction from joint.py, tracing after pointer operation
q=(z+x)/s.sqrt(2)
kq=(I+P(q))/s.sqrt(2)
Y=act(k(kq,I),raw)
eq(old(Y)/s.trace(Y),M)
eq(old(Y),old(k(kq.H*kq,I)*raw))
assert s.trace(Y)==R(55,56)
def unit(v): return clean(v/s.sqrt((v.H*v)[0]))
a0=unit(z+s.I*x)
for t0 in [1,2,3]:
    b0=unit(a0+(t0+s.I)*u)
    W=I-P(a0)
    R0=W*b0
    R2=sc((R0.H*R0)[0])
    eq(S*R0,R0)
    eq(P(R0)/R2-(P(b0)-P(a0)),P(a0)+P(u)-P(b0))
    b1=unit((t0+s.I)*z+x+(1-s.I)*u)
    G=s.Matrix.hstack(a0,b1)
    assert s.Matrix.hstack(a0,b1,z).det()!=0
    Q0=clean(I-G*(G.H*G).inv()*G.H)
    hh=clean(S*W*b1)
    yy=clean(Q0*hh)
    dd=sc((hh.H*yy)[0])
    assert dd>0
    rr=clean(b1-yy*(hh.H*b1)[0]/dd)
    assert sc((hh.H*rr)[0])==0 and tr(P(b1)-P(a0),P(rr))>0
print('complex-ray controls and old focus reduction PASS')
```
