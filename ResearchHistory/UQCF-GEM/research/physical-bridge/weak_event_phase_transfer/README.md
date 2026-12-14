# Conditional law for transfer from a real joint correlation to a phase-sensitive receiver

Revision 19 evidence, following relational_renewal_phase. Use the existing quiet_in_plane preparation (already a selected, real weak outcome) and two original real calibrated U/receiver calls, pooling misses and stopping K2 hits. On the surviving pair apply weak_ray.kraus on the loss pointer. Interrogate with U_beta=U(C+exp(i beta)D) and the stopped legs from renewal_calibration. A subsequent real U call reads the delayed first K2 hit. All calls and the signed comparison coupling are supplied. No complex renewal was used upstream to prepare the correlation.

## Mechanism and law

The reached subnormalized real state S occupies loss-pointer sectors 1 and 2. Let M=S_12 be its off-diagonal carrier block, and define omega=M[x,u]−M[u,x]. Its real antisymmetric part M−M^T has only those two opposite entries, with omega=0.00165905249767134. Pinching the pointer sectors sets omega to zero. This correlation is invisible in either marginal alone.

For the normalized pointer event ray q and strength eta, write V_q=aI+b|q><q|, a=sqrt(1−eta), b=sqrt(1+2eta)−a. For each i=1,2, the imaginary x,u entry of the unnormalized carrier block in pointer sector i after the event is

    omega b Im(conj(q1) q2) (a+b |qi|²).

Indeed the cross terms in the diagonal block are v M + conj(v) M^T with v=(V_q)_{i1} conj((V_q)_{i2}). Its imaginary part is Im(v)(M−M^T). Sector 0 does not respond to the renewal phase. Write delta_3 for the difference between joint density for event q and next label 3 under beta and under −beta. The two sector-conditional label-3 effects have imaginary x,u entries g_i sin(beta), with g_1=sqrt(3)/18 and g_2=1/6. Taking the trace gives

    delta_3 = 4 omega b Im(conj(q1) q2) sin(beta)
              × [g_1(a+b|q1|²) + g_2(a+b|q2|²)].

Label 4 has the opposite contrast. Labels 0,1,2 have zero immediate contrast. These are densities relative to normalized complex Haar measure on rays. For a conditional reading divide by the event density. This formula is for the reached support and receiver specified here; its coordinate factors are expressed in the common physical pointer and carrier frames. It is not a coordinate-free universal dynamics.

## Does the effect require hand-picking the event?

For eta=1/2 and beta=pi/2 the response is nonzero for almost every Haar ray, with opposite signs for conjugate rays. Without the event record the original unread writer gives identical readouts for both signs. If the sign of Im(conj(q1)q2) is retained, two coarse event bins suffice to achieve the full total variation of the ray-plus-next-label distributions. This follows because delta_3 has constant sign within each bin and delta_4=−delta_3. Per initial preparation the joint total variation is 0.000199902611; given survival to the event it is 0.000201252002. Failures before the compared intervention are identical. The Haar moments E|Im(conj(q1)q2)|=1/6 and E[|q1|² |Im(conj(q1)q2)|]=1/16 follow from the uniform relative phase and Dirichlet(1,1,1) squared amplitudes. Thus the integrated TV per initial preparation is 4|omega|b(g1+g2)(a/6+b/16). Keeping this bit is an operational benchmark, with no inherited bit reader or delivery asserted.

For the example ray (x+i u)/sqrt(2), the later first K2 probability conditional on this event and survival to it is 0.04221130 versus 0.04247476. This comparison uses identical event densities on both arms and includes the intervening misses. A precise ray is a conditional density example. One original real call instead of two removes the tested contrast for this ray. Removing the original weak preparation and starting from the unaltered raw input likewise removes it in this two-call control. Erasing the pointer off-diagonals before the event removes it. The unread check uses the source's stacked writer rather than a finite sampling estimate.

## What the result earns

The source weak instrument can convert an earlier real joint correlation into a local phase-sensitive component conditional on its actual outcome. This replaces the imposed first signed renewal in the preceding reference test with a different, explicit source sequence. The weak-event law, availability of its occurrence, scheduling of the read, receiver frame and downstream phase-sensitive coupling remain premises. The all-outcome cancellation prevents interpreting the witness as autonomous unread activation. A discriminating next source trace is joint transport of the actual orientation record with the reached pair to the next consumer, checking that an omitted delivery removes a hit without conditioning the reported experiment on a chosen outcome.

Run `OPENBLAS_NUM_THREADS=1 python check.py` with the sibling modules at this commit. The 140 checks include 64 independently varied complex rays, strengths and read phases, conjugate outcomes, the unread source channel, and Haar moments. Author replay, pending independent review.
