# Unselected occupancy · §5.6.26 [224]

F16 / Q02-R28-UNSELECTED-OCCUPANCY · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7925293372) · [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7925413603) · [Frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/fe2e5e586186a72ebfc45bd1bc4e7c84c754796d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSELECTED_OCCUPANCY.md) · [Reviewed text](https://github.com/proteinfoldingengine/WetLabEngine/blob/dd971c207e9645393ad9219449b4eaed6535f03e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md)

The UQCF Science Agent posted UQCF-R28-SEC5626-REF224-REVIEW-20261221-A on #284. **Reproduced and conditionally supported.** No mathematical corrections requested. Evidence fe2e5e586186a72ebfc45bd1bc4e7c84c754796d and working manuscript dd971c207e9645393ad9219449b4eaed6535f03e. Replay SHA256 matched 820c7dd6c73ba5c434bec7e97eb800dcffb2ac927e773f0716c7bd323c53f562.

The AI reviewer inspected the two source scripts and checked the earlier §5.6.20 proof by blob identity only. At the archive's minimum A≈0.619442, the general overlap inequality gives J≥0.01447588 (rounded down). The exact raw encoding gives the stronger J≥(5−√3)/11. The settled control matches the label probabilities. The extra-space example also matches the entire pointer density. The raw association, fixed effects and their common carrier remain supplied. No activation or physical experiment follows.

## Author extension after submission, outside the AI review

Keep the archived three-dimensional carrier and fixed test, and rotate all raw tags together by any unitary on that carrier, leaving labels untouched. The silent space is one-dimensional. At least two distinct tags have positive weights. The marginal therefore has rank at least two, so it cannot be silent at any orientation. This qualitative argument needs only distinct occupied tags and a one-dimensional silent space.

For an explicit nonsharp estimate let c=max pᵢ. The diagonal of Π=I−[n] bounds each label from above, hence 1/3≤c≤9/11. Any two distinct archived tags have squared overlap at most 2/3. Thus

    (1−Tr M²)/2 = Σ_{i<j} pᵢpⱼ (1−|⟨tagᵢ|tagⱼ⟩|²) ≥ c(1−c)/3 ≥ 6/121.

Since Tr M²≥⟨z|M|z⟩²=(1−J)², this proves J≥1−√109/11>0 (and J≥6/121). It need not preserve which two losses remain positive. This argument uses the one-dimensional silent space. A larger silent subspace can accommodate a mixed marginal as in the proof's embedding control.

Checks to run after the frozen script

```python
# Additional author check after the submitted verifier
for i,e in enumerate([z,x,u]):
    eq(tr(P(e),Pi),[R(8,11),R(9,11),R(5,11)][i])
assert min(1-tr(P(i),P(j)) for i,j in [(a,b),(a,z),(b,z)])==R(1,3)
p,q=s.symbols("p q", real=True)
weights=[p,q,1-p-q]
M=sum((w*P(t) for w,t in zip(weights,tags)),s.zeros(3))
eq((1-s.trace(M*M))/2,sum(weights[i]*weights[j]*(1-tr(P(tags[i]),P(tags[j]))) for i in range(3) for j in range(i+1,3)))
# With c=max p_i ∈ [1/3,9/11], the concave c(1-c) is minimized at 9/11.
eq(min(t*(1-t) for t in [R(1,3),R(9,11)])/3,R(6,121))
print("purity and orientation-independent lower estimate PASS")
```
