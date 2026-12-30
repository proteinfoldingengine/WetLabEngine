# The sharp meter-proxy bias at fixed source-basis errors

**F16/Q02-R28-SHARP-METER-PROXY · Conditional finite-QM theorem.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/bbae6f85cb1f6c10a5f945912b499fcf59e72621/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/sharp_meter_proxy/SCOPE.md). Dependency: [working R28 §4.36.1](https://github.com/proteinfoldingengine/WetLabEngine/blob/37aaa5cfae56e887a4a5a2722e432ff7d7c4efa3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) and [the exact independent review of the previous sufficient bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8057534405). Keep a common CPTP channel with isometric dilation W, a designated source qubit, observed receiver contraction Y, and the same input-calibration basis. For e=e₀ and f=e₁ (the two probabilities of a wrong source-basis output), let K be the observed source-Z/receiver-Y correlation on |+⟩ and D the signed Y expectation difference on the two basis inputs divided by two. Determining the sharp uniform cap |K−D| uses only e,f as numerical calibration inputs. The source-X guarantee is separate.

## Formula

Set h=min(√[(1−e)f],√[e(1−f)]). If ef>0, set x*=clip((f−e)(1−e−f)/(2(e+f)),−h,h). If ef=0 set x*=0. The optimal uniform cap is

    B(e,f) = √[f(1+f−e+2x*)] + √[e(1+e−f−2x*)].

Without requiring knowledge of the optimizer, B≤√[2(e+f)]. In particular B(e,e)=2√e. The expressions include e=f=0 and e=f=1. The cap is attained for each calibrated pair if arbitrary receivers of dimension four and arbitrary fixed contractions are allowed. It remains an upper bound with a specified smaller receiver or prescribed Y, where attainment need not survive.

## Derivation and attainment

Write W|0⟩=|0⟩a+|1⟩b and W|1⟩=|0⟩c+|1⟩d, with A=[a c], B₁=[b d]. The dilation's isometry gives G=A†A, B₁†B₁=I−G. The diagonals of G are (1−e,f). Write G₀₁=x+iy. Exact admissibility of both Gram matrices means x²+y²≤h². From the previous bias identity,

    K−D = Tr Y (A C A† + B₁ J B₁†),
    C = [[0, 1/2], [1/2, 1]],
    J = [[−1, −1/2], [−1/2, 0]].

Trace-norm duality and the triangle inequality bound the absolute bias by the sum of these two norms. The Hermitian compressions √G C √G and √(I−G) J √(I−G) have the nonzero spectra of the respective terms. Each determinant is −1/4 times its Gram determinant, so the norm is √(trace² plus the Gram determinant), including singular blocks by continuity. Their traces are f+x and −e+x. Substitution gives

    √[f(1+f−e+2x)−y²] + √[e(1+e−f−2x)−y²].

For each feasible x, removing y enlarges or preserves both terms and remains feasible. The sum is concave in real x on [−h,h]. For ef>0, the maximum is at the displayed critical point when it lies inside that interval and otherwise at the nearest endpoint. One can see the monotonicity by comparing f/√[f(1+f−e+2x)] and e/√[e(1+e−f−2x)] on the positive interior. When either e or f is zero, h=0, so x=0 is forced. When both are positive, weighted Cauchy–Schwarz applies since the two radicands at y=0 divided by f and e sum to 2. It gives B≤√[2(e+f)], with equality at the unclipped optimizer. The bound also holds at the zero-error edges, directly.

For equality embed the two row maps A and B₁ in orthogonal receiver subspaces of dimension two, using Gram factors √G and √(I−G) at x=x*. The sum of the row Gram matrices is I, giving a single two-input isometry. Pick Y to be the sign of their block-diagonal Hermitian bias operator. It is one fixed contraction for all three input preparations. Both the direct sum trace norm and trace-norm duality saturate. Taking the opposite sign gives the other bias endpoint. This is an existence construction over the stated class, with a supplied split and measured variable as premises. It does not construct a native interaction or imply realization.

## Exact controls and physical boundary

Since receiver trace distance is at least |D|, the result gives the floor max(0, |K|−B(e,f)). A conventional source-only rotation of the known weak isometry at e=f=9/100 has K=82/125. The sharp bound B=3/5 gives a strictly positive floor 7/125, while the earlier error budget gives zero. This improves receiver certification in that model. The source-X floor from the old witness is still zero at that rotated setting and needs separate evidence. Asymmetric interior and clipped optima, one zero, perfect and flipped calibrations, complex Gram phase and common relabeling are checked by direct exact row maps and contractions. The global-only counterexample still defeats inference from a single output alone. The previously independently reviewed state-dependent success control (bias 51/125 at zero normalized basis errors) remains outside the common-channel premise.

[Verifier](verify.py) uses deterministic exact arithmetic with Python 3 and SymPy. Two normal invocations agree with [REPLAY.txt](REPLAY.txt). The first checker invocation caught a plain-Python float zero in an endpoint comparison. The verifier now coerces endpoint data to exact SymPy numbers before every check. No such conversion is used in the theorem. Independent exact-version review is pending.

**Falsifier and next test.** Any valid common CPTP channel and contraction outside the cap, or a failure of the constructed optimum at a feasible pair, refutes sharpness as stated. At a physically specified receiver, a contraction or dimension restriction can improve the bound further and may change what can be certified. Use matched experimental basis-error/readout and success counts before applying the result. No such data, globally retained physical record, or first occurrence is inferred here.
