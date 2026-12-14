# Exact ready routing after the next original read on the reached ensemble

At parent 23d823902fd8d52d0f58ea3d699e4153a3c2266e, start with opening_focus and use the stock feedback recurrence through the second stopped read. Consider the reached old-pointer sector z. There, ready emits carrier z, tag 1 emits y=(z+x)/sqrt(2), and tag 4 emits a mixed state tau strictly positive on P=span(x,u). The replay reconstructs the three blocks from the original source and records their positive unnormalized weights. As in the parent, the target on success is v=(z−x)/sqrt(2) for ready, y for tag 1 and tau for tag 4. The previous leg and class are unavailable at contact. The old-pointer sector is fixed at the diagnostic boundary; this does not assume a classical mixture across sectors in the full original process.

Does either next stock read leave room for exact routing with a nonzero ready success probability? Grant every *new* resolved outcome and arbitrary conditional trace-nonincreasing completely positive processing after it. Correctness is required separately for the actual branches, even though the device does not receive their names. A branch can be inconclusive. No preservation of arbitrary unprepared pass-plane states is required.

## Bare stopped read

On ready z the only possible new outcome is 0, which returns z. On y the same new outcome returns exactly z with probability one half. If ready succeeds with probability p and produces v, the tag-1 success output consequently contains at least (p/2)|v><v|. Since v and y are orthogonal, this is wrong-output probability per tag-1 input, including heralding. Exact tag-1 routing forces p=0. More processing, even conditioned on the complete new resolved transcript, cannot remove a positive contribution shared by the two preparations.

## Common calibrated U followed by the stopped read

In the reached old-pointer sector z, U takes z and x into the rays (z−x)/sqrt(2) and (z+x)/sqrt(2). Their relative sign disappears in every resolved output: K0 keeps only z and the other legs start with P. Thus, writing D for this complete resolved instrument including the new label, D(|z><z|)=D(|x><x|). The actual tag-4 input tau is full rank on P, so tau >= c |x><x| for some c>0. Positivity gives D(tau)>=c D(|z><z|). Every subsequent success operation preserves that inequality. Correct tag-4 success has support in P, whereas v has squared weight 1/2 outside P. Nonzero exact ready success is impossible. Numerically, the largest common domination coefficient after the read is about 0.43073048, calculated by whitening each positive-weight output block on its support. This alternative obstruction uses the actually reached mixed state.

## Partial retention of the new record

For the bare next writer W, set a=Wz and b=Wx. They are orthonormal and only a occupies record 0. Consider the explicit model that multiplies coherence between record 0 and its complement by eta, 0<=eta<=1, preserving coherence within either block. The output on y is exactly

    (1−eta²)|a><a|/2 + |b+eta a><b+eta a|/2.

Thus any subsequent success operation with exact ready output and ready success p contributes at least (1−eta²)p/2 orthogonally to the tag-1 target. Every eta<1 prohibits positive exact ready success under this model. This coefficient is sharp as a positive-matrix domination bound (subtracting any more destroys positivity). At eta=1 this particular obstruction vanishes. No physical rate of dephasing has been estimated.

## Consequence for native initiation

Both contact choices are present in repeated_quiet_receiver/two_rounds.py as a bare later read or a common repeated coupling and read. The feedback mode instead uses a previously separated ready stream. Giving the two flag-free alternatives an arbitrary later herald is more generous than the unchanged caller. The result excludes these read-first continuations in the stated sector. A coherent contact before the record is resolved, a different inherited contact, or a weaker target that only matches aggregate skip statistics is a different test. The finite successful filter in the parent was supplied before resolution. This audit localizes the search for the handoff without claiming autonomous initiation or requiring an extra history register.

Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/reached_pool_collision/check.py` from the branch root with NumPy and assertions enabled. Model-level proof and author-run replay. Independent review pending.
