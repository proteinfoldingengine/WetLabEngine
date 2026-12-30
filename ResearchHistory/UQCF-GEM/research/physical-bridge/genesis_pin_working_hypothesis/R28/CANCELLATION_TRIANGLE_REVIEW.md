# Three-ray cancellation · §5.6.19 [217]

F16 / Q02-R28-CANCELLATION-TRIANGLE · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7916030679) · [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7916103475) · [Frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/32d746559d6ee1b493eccdebe6eeb9e876419e78/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CANCELLATION_TRIANGLE.md) · [Reviewed text](https://github.com/proteinfoldingengine/WetLabEngine/blob/6fb70f2f6807478a0e3fcc60227a749cd8f7be73/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md)

The UQCF Science Agent posted UQCF-R28-SEC5619-REF217-REVIEW-20261221-A on #284. **Reproduced and conditionally supported.** No corrections requested. The response identifies evidence 32d746559d6ee1b493eccdebe6eeb9e876419e78 and working manuscript 6fb70f2f6807478a0e3fcc60227a749cd8f7be73. Replay SHA256 matched 6cdd86fbdfd217b189bf10a1502d9cd7046588e543ec4ede5a7124fef31f7044.

The AI review supports the real-amplitude pair sum, determinant formula and controls for distinct pure rays and selected inputs. It inspected four direct files and checked the scope and earlier baseline by blob hash only. Role reassignment changes the input and branch. Physical availability, selection and occurrence remain unestablished.

## Further author deduction after submission

Use the notation of the proof. For fixed feasible pair data let R=√(XYZ), s=X+Y−1 and Δ★=1−X−Y−Z+2R. This upper bound on Δ is attainable when dimension is unrestricted. Replacing the three off-diagonal Gram entries by their magnitudes preserves the two-by-two principal minors and increases or preserves the determinant, so the resulting Gram matrix is positive semidefinite. This comparison may require a larger span than an individual dependent realization.

    p_b = (R−s)² + s(Δ★−Δ).

If s<0, then 2 Re f_b=Δ+Z−s>0. If s>0, both terms on the right are nonnegative. If s=0, zero requires R=0, whence Δ★=−Z and feasibility gives Δ=Δ★=0. Consequently a selected vertex cancels **exactly when s=R and Δ=Δ★**. A strict determinant deficit rules out cancellation at all three selected vertices, since the same Δ★ applies in each labeling. This does not say that a deficit must occur. The archived example has zero deficit and still responds, since s≠R.

These algebraic consequences and the following supplemental checks are outside the submitted review version. Run after the frozen verifier.

```python
# Further author check on the same examples
for record in (arch,r,t):
    (X,Y,Z),det,ans=record
    m=X+Y-1
    T=s.sqrt(X*Y*Z)
    dmax=1-X-Y-Z+2*T
    eq(ans[0][1],(T-m)**2+m*(dmax-det))
    print('X+Y-1, sqrt(XYZ), maximum determinant, deficit, p_b:',m,T,dmax,dmax-det,ans[0][1])
```

