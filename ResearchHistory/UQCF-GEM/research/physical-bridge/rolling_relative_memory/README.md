# Rolling relative quantum memory: exact scalar prediction and a missing-overlap reset

2026-12-12 | GPT author investigation and local replay | parent PR #328
Scope frozen before execution: f079a518a8d69608bef48606e0be6b48d07c787a. Analytical predictions were already derived at freeze. This is an unnumbered exploratory mathematical result, not a certified research stage or a new physical law.

## Model and precise result

Use the unchanged weak_ray.py instrument from PR328, with dimension d >= 2, 0 < eta < 1, Haar ray measure, first event on I/d and a supplied recurrence of accepted events. K_Q = sqrt(A) Q + sqrt(B) (I-Q), where A=1+(d-1)eta and B=1-eta. Successive observations are only t_k=Tr(Q_k Q_(k+1)), not ray identities. The preparation, instrument, recurrence and access to those adjacent overlaps are assumptions; the original code still takes actual Q as an argument. No claim of autonomous activation or a receiver-side read.

Let alpha be the conditional mean population on the most recent ray given the past relative observations. For a fixed most recent ray R the conditional ensemble mean is invariant under its unitary stabilizer (by covariance and the invariant initial state), hence is alpha R + (1-alpha)(I-R)/(d-1). Equivalently the reverse-effect proof below avoids any assumption that the individual branch has this form.

With g(t)=(d-1)(1-t)^(d-2), the probability density of the next relative overlap is g(t) Z(t), where u=t alpha+(1-t)(1-alpha)/(d-1), Z=B+d eta u. The updated conditional population is alpha'=A u/Z. Initially alpha=A/d. This is an exact one-real-number predictive statistic for arbitrary finite future adjacent-overlap sequences, not a claim of one physical bit, a microscopic state reduction, or minimal memory in a broader operational sense.

In unnormalized parallel/orthogonal masses v=(p,q)^T, the update is

    T(t)=diag(A,B) [[t,(1-t)/(d-1)], [1-t,(d-2+t)/(d-1)]]
    v0=(A/d,(d-1)B/d)^T.

For a word t1,...,tn the joint density relative to product Haar overlap marginals is 1^T T(tn)...T(t1) v0. The final conditional population is its first mass divided by its total.

Proof from the full instrument: conditional on Tr(RQ)=t, Haar symmetry gives E[Q|R,t]=tR+(1-t)(I-R)/(d-1). A future continuation effect diagonal in the last ray, x Q+y(I-Q), pulls back through K_Q to A x Q+B y(I-Q). Integrating on this slice yields coefficients t A x+(1-t)B y and s A x+(1-s)B y with s=(1-t)/(d-1). Terminal effects I and the last ray give respectively joint likelihood and final population numerator. Backward induction proves the forward matrix representation for all lengths. It also proves exactness of the finite signed-complement first-moment quadrature for these two integrals. This quadrature is not a physical replacement for the Haar instrument.

## Exact reset of relative-history predictive memory

Since E_g[t]=1/d, integrating an unobserved overlap gives the rank-one matrix T(1/d)=v0 1^T. Any finite observed blocks separated by at least one fully unobserved overlap factor exactly. The unconditional stationary adjacent-overlap process is one-dependent in that sense. Conditional on a continuously observed chain it is not generally first-order Markov in the last overlap: alpha is the predictive state. At an exactly neutral overlap t=1/d the same reset occurs (an exact conditional-density value, not a positive point probability).

For distinct alpha and beta the difference of updated populations is A B (dt-1)(alpha-beta)/((d-1) Z(alpha) Z(beta)). Thus nonneutral interior overlaps preserve a nonzero difference at finite length, with sign reversal below 1/d. No assertion that this difference remains large.

Example d=3, eta=1/2, histories (1/5,3/4) and (4/5,3/4) have identical latest overlap but alpha=428/537 and 1684/1911. The next event probability t>1/3 is 98/179 versus 1082/1911 (about 54.75% versus 56.62%); exact gap 6400/342069 = 0.018709675533298838. This is an ensemble-conditional relational statistic, not a proof of receiver activation or a matched complete density state.

PR328 fixed-reference decay is not contradicted. Here we change the reference to the most recent event and integrate one entire intervening relative observation. The underlying quantum state may still retain distinctions not available to this chosen observation process.

## Execution and provenance

Pinned stock weak_ray.py blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, SHA256 03d310051ddcfd9dcfca9ac2ab33ac775c948bd8ccc03bce49b7cb3217d51197; verified before import. audit.py executed locally; rational forward and independently implemented Heisenberg backward calculations matched exactly. 4,368 exact words, 13,104 future conditional ratios, 2,028 gap factorizations, 480 neutral resets, 192 finite-difference checks; 360 stock replay word records plus 10 focus records, 25,039 original branch_update calls in total, including complex unitary transport. Maximum numerical residual 2.4868995751603507e-14, tolerance 1e-10. Full matrices were carried on every stock path; no intermediate twirl was imposed in replay. All checks passed. No stochastic sampling; bounded replay, general result by the above derivation.

Complete local output is represented losslessly by result_compact.json and restore_result.py. Exact rational rows are reconstructed deterministically; measured floating outputs are stored as signed binary64 ULP offsets from the exact rational rounded values, including all zero cases. Local encode/restore was executed and compared byte-for-byte to the actual 413509-byte result.json, SHA256 2be6e821cdf6cffff6b9629de4ed849a62e9f228583b5a7a04ec2a234e479212 (Git blob cc36625bfdfbe043b7de1bb8e0abdda577123678). Restoration is not another experiment. To reconstruct use python restore_result.py. To re-execute use python audit.py with NumPy; floating outputs may vary slightly across platforms. Source audit SHA256 0990c65a9db7b6a24a226f6daa94f34fdb531ca89ba0faf30f0ddae28e2964a0. Compact data SHA256 4f744ccd9b927fe8583f0679e1b9f6f814f6e5cc6ee6a89281e4869872eaf9ca; restore SHA256 e3df59af2fdec426faad3f3ee5407a3a56620dc946914110e2947fd35d79b489.

## Scientific boundary and next test

This removes explicit ray identity/history from the relative observation likelihood model. It does not derive the physical creation or storage of the scalar, the comparison of adjacent rays as a native operation, a law determining whether the next event occurs, or an independently identifiable receiver. The recurrence is supplied and the rolling reference is an assumed accessible event relation. No independent external review, GitHub Actions execution, native bridge, numbered stage closure or merge. The sharp next question is whether an existing inherited occurrence binds its actual successor to a retained relational distinction and executes a consumer of it, rather than an analyst computing the scalar. Keep the original fixed active/quiet and reconvergence obligations separate. Do not claim physical elapsed time from the event index.
