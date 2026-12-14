# Record exchange transfers the source coherence but the native read is blind

December 14, 2026. Aaron-approved continuation of Genesis Pin Revision 22. Status: conditional derivation and executed numerical controls; independent review pending. Native physical bridge NOT_DERIVED.

## Pinned premises

- [Original stopped legs and receiver order](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d.
- [Source coherence and matched dephasing](https://github.com/proteinfoldingengine/WetLabEngine/blob/b57e18bb4332ae1dd27633ac68d0816e369baf5c/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_pairwise_receiver_paths/origin.py), blob 2263cf4e4b92bdd5a6be571045f28f9d059e4af1. The raw -> unread -> idle -> surviving read preparation is reconstructed. Idle is the inherited rotation d->x, not identity.
- [Writer-polar exchange construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/49c8efa7c79a2bb8ad0a9dfb5c3bc11216e194cf/ResearchHistory/UQCF-GEM/research/physical-bridge/guarded_record_mediator/README.md), blob 6d28babe7233050ed58c969d2d0a807d5b8fa622. Use its existing derived swap, not its calibrated record drive. Its contact is supplied and is not an unchanged native caller.
- [Exact fixed pairwise candidate handoffs](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7715232402) and [earlier direct-read control](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7716765164).

Let O,R,C denote old pointer, record and carrier. The source writer is W = stack_j (I_O tensor K_j). Let D=span(z,x), E=span(tag 0,tag 3). On the reached plane D, each K_j annihilates z or x. The guard legs are K0=|z><z| and K3 restricted to D = -|z><x|/2. The writer-derived polar chart is |0_R>=tag 0, |1_R>=-tag 3, with carrier basis |0_C>=z, |1_C>=x. All proofs below are conditional on these identified subsystems and chart; we do not derive a physical charge or reference frame.

Compare rho on O tensor D with sigma obtained by dephasing C in z,x,u while keeping O. Their difference is

    Delta = B tensor |z><x| + B† tensor |x><z|,

where B is an arbitrary old-pointer matrix consistent with the preparations. Every fine leg separately annihilates Delta, including when O is retained. The joint coherent writer retains the full contrast. Its guard block is

    A tensor |0_R,0_C><1_R,0_C| + adjoint,  A=B/2.

There is no difference in the E-complement diagonal block. Cross terms between E and E-complement cannot contribute to the reduced O,C state after an E-preserving interaction and trace over R.

## 1. Exact source-dependent transfer without fitting a target

Use the already derived guarded swap S, identity on the complement of E tensor D. It swaps the two chart bits and leaves O alone. For the fixed exchange comparator U(t)=exp[-i t (I-S)], S^2=I gives

    U(t)=exp(-i t)(cos(t) I+i sin(t) S).

On |0_R,0_C> it is identity; on |1_R,0_C> it gives exp(-i t)(cos(t)|1_R,0_C>+i sin(t)|0_R,1_C>). Tracing R therefore yields exactly

    Delta_OC(t) = f(t) A tensor |z><x| + adjoint,
    f(t) = -i exp(i t) sin(t).

No target angle, handoff rotation, calibrated pointer drive, or endpoint is used in this expression. At full exchange the source coherence moves from the guard into the carrier, with O correlations retained. For the reached raw/unread/idle history the original carrier x population before the surviving read is 3/7, its next z-x coherence is 3/28, and the next writer guard cross entry in native labels is -3/56. Hence Tr(A)=+3/56, and the accessible pooled carrier contrast in trace-distance units is

    D_C(t) = (3/56)|sin(t)|.

It attains 3/56 at t=pi/2; this is the entire pooled guard cross contrast, not the entire global writer contrast. An externally placed existing direct P1 effect would see a signed probability contrast -Re[f(t) Tr(A)] = -(3/56)sin^2(t). But every original fine stopped leg annihilates Delta_OC(t), for all t. This is exact equality of output matrices, not just a failure to resolve their probabilities. No subsequent carrier-only resolved repeat can recover the contrast after that boundary. The exchange is a supplied contact; t is its dimensionless parameter, not a derived duration. There is no claim of an actual direct P1 call there.

## 2. Conditional symmetry obstruction

This blindness extends beyond the exchange. Define N on E tensor D as the sum of the two chart-bit occupations. Suppose a joint unitary preserves E versus its complement, preserves E tensor D, and commutes there with N (identity on O in N). It may otherwise mix O with the guard. The guard difference connects total occupations 0 and 1. A number-preserving unitary retains that property. In tracing R, terms must have equal record occupation, hence the remaining C terms connect different carrier occupations. Every stopped leg annihilates these terms. The same argument applies to an N-covariant guard channel without an extra independently asymmetric input, if it preserves the stated guard structure.

Thus within this contract, transfer alone does not convert the source coherence into a distinction that the native ordered receiver uses. A coherent comparison of the retained record, a phase-sensitive operation, a route outside the plane, or an additional relational reference could change the result. This is a restriction on an identified symmetry class, not a general physical conservation law or an exclusion of all Hamiltonians.

## 3. Exact full calibrated endpoint is insufficient to demonstrate use

A stronger control does not restrict the intermediate Hamiltonian. Let T be the full writer-domain isometry with specified tag-dependent unitaries U_j on O,C:

    T = stack_j [U_j (I_O tensor K_j)].

The calibrated guarded target is one member (U_j=calibrated U on tags 0 and 3, identity on the other tags). For any such target, irrespective of the path realizing it,

    Tr_R(T Delta T†) = sum_j U_j (I_O tensor K_j) Delta (I_O tensor K_j†) U_j† = 0.

The equality holds even with access to the old pointer at the endpoint. Every exact full-domain implementation of that target is therefore blind to this particular source coherence in its final reduced O,C state. The global output need not be blind; T is an isometry, so it retains global trace distance. We have not proved that the path never uses coherence or that coherent joint endpoint access is ineffective. Instead the existing pooled endpoint cannot certify such use. An intermediate coherent consumer or a downstream operation with retained record custody is a necessary additional test of the proposed mechanism.

## 4. Reproduction and implications

Run [replay.py](replay.py) with Python 3 and NumPy. It reconstructs the pinned equations, tests the actual reached preparation, 32 additional random correlated O,C states on D, 17 exchange parameters, arbitrary random number-preserving block unitaries and random tag-unitary targets. Local execution:

    checks 3804 max residual 7.771561172376096e-16
    full swap receiver contrast 0.05357142857142853
    direct P1 probability contrast -0.05357142857142851
    pooled original incoming contrast 0.10714285714285707

The equalities follow analytically above; numerical controls are not the proof. No claim of an unchanged runtime import, physical experiment, or independent verdict.

The occurrence-generated relation is a sufficient resource for *conditional transfer* under the writer-polar exchange. It is insufficient to establish a native consequence under the tested number-preserving guard and ordered read. The exact full calibrated target also cannot be used as a pooled endpoint witness for that source relation. Next inspect inherited pre-trace operations for a physically supplied reference or charge-changing interaction that converts this contrast into a native consequential response, with quiet and idle controls. Do not infer mixing from a fitted target. Coherent custody, contact, strength, native selection, duration, renewal, and activation remain separate assumptions. A new physical law, if needed, must explain availability of the interaction and not merely describe its state-dependent response.
