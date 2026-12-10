# Post-review joint-consumer boundary claims

Status: **FROZEN FOR INDEPENDENT CHALLENGE; NOT YET ACCEPTED**

This supplement records three mathematical claims posted after the independently reviewed connection-rule packet. It does not alter the earlier freeze or its accepted scope. It is a new adverse-review target. No claim below supplies a native caller, receiver, event schedule, positive coupling law, invocation probability, matching-coordinate event, or autonomous Genesis operation.

The retained-record setting is the original qutrit carrier (C) and pointer (R). Indices are modulo three. Define
[
v_j=rac{|j+1angle+|j+2angle}{sqrt2},qquad
w_j=rac{|j+1angle-|j+2angle}{sqrt2},
]
with isometries
[
V|jangle=v_jotimes |jangle,qquad
J|jangle=w_jotimes |jangle.
]
Set (S=VV^dagger), (T=JJ^dagger), (E=sum_j|j,janglelangle j,j|), and (Q=S+T).

## Claim A: a second stock writer gives a fixed joint sign read

Append a second ordinary pointer with the same stock writer, so carrier label (j) writes (v_j) into that pointer. Use the single fixed normalized cyclic orientation ray
[
|etaangle=rac{|01angle+|12angle+|20angle-|10angle-|21angle-|02angle}{sqrt6}
]
on the two pointer factors. Direct overlaps are
[
langleeta|(v_jotimes v_j)=0,qquad
langleeta|(w_jotimes v_j)=rac1{sqrt6}
]
with the same phase for all (j). Therefore the sign-selected branch pulled back from the two pointers to the original retained-record object has Kraus operator
[
K_{m sign}=rac1{sqrt6}J^dagger
]
and effect (K_{m sign}^dagger K_{m sign}=T/6). The statement is on the complete (Q) support, including coherent inputs, not only its diagonal restriction.

For the existing post-dephasing fixture with (operatorname{Tr}(T	au)=1/4), the sign probability is (1/24); it is zero on every intact (S)-supported input. Appending a uniform idle pointer without the second writer also gives zero because the row sum of (eta) is zero.

If the selected carrier output is passed through the stock writer again, the conditional returned branch is (VJ^dagger/sqrt6). That last step is a supplied outcome handoff. The sign read is a possible observation of an existing joint defect; it does not derive the handoff or initiation.

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7591177227

## Claim B: exchange parity and a reversible defect export

Replace the selected one-dimensional sign ray by the full antisymmetric projector on the two pointers. Since (v_jotimes v_j) is symmetric and (w_jperp v_j), its pulled-back effect is (T/2). It gives probability (1/8) on the same fixture and zero on intact (S). Both parity outcomes preserve the first record's coordinate exclusion; parity observation alone does not repair quiet coherence.

A stronger conditional construction uses a fresh pointer in the invariant blank
[
a=(|0angle+|1angle+|2angle)/sqrt3.
]
In each fixed carrier fiber, let (D) be the inherited projector-defined direct rotation that sends (a) to (v_j) and fixes (w_j), and let (F) exchange the two pointer factors. Define
[
U=D^dagger F D.
]
The asserted exact actions are
[
U(v_jotimes a)=v_jotimes a,qquad
U(w_jotimes a)=v_jotimes w_j.
]
Thus tracing out the fresh pointer gives the (g=1) phase-free return on (Q), while the fresh-pointer nonblank effect (I-|aanglelangle a|) pulls back to (T). On the fixture that record occurs with probability (1/4), and it is zero for quiet and no-call controls.

This operation exports the defect rather than destroying it. Since (F^2=I), the construction has (U^2=I). If the same pointer remains attached and the same unitary is applied again, the local repair is exactly undone. A durable reduced return therefore requires the exported record to become inaccessible or be carried away. The blank pointer, tensor embeddings, (D), exchange (F), and invocation are supplied resources. No live inherited append/exchange/unwrite call path has been identified.

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7591385864

## Claim C: every nonzero accepted return is genuinely joint

For the accepted family
[
Phi_g(Y)=A_gYA_g^dagger+
gVoperatorname{Tr}_R(TYT)V^dagger,qquad
A_g=S+sqrt{1-g},T+E,
]
take the allowed input
[
	au=Delta_R(Vho V^dagger).
]
It is separable across retained pointer (R) and carrier (C), is exactly coordinate-excluded, and may retain nonzero logical off-diagonal (ho_{jk}).

For (j
e k), put
[
b=rac{1-sqrt{1-g}}2.
]
The claimed output matrix element is
[
langle k,j|Phi_g(	au)|j,kangle
=ho_{jk}left(rac{b^2}{2}+rac g{16}ight).
]
Carrier partial transpose moves this element into the principal block on (|k,kangle,|j,jangle). Exact exclusion makes both diagonal entries of that block zero, so its eigenvalues are
[
pm|ho_{jk}|left(rac{b^2}{2}+rac g{16}ight).
]
For every (g>0) and every nonzero (ho_{jk}), the output is therefore NPT entangled although the input was separable. For the stated (H) fixture at (g=3/4), the principal negative weight is (5/864).

If correct, this excludes LOCC, shared-random local processing, and every separable implementation without a prior nonlocal resource from realizing this full channel. It does not exclude a different repair channel and is not a hardware witness by itself.

A related boundary claim is that a pointer-only CPTP channel fixing all three pure states (v_j) must act identically on their span. The (v_j) are nonorthogonal and span the pointer; a Stinespring dilation that leaves all three rays pure must attach identical environment rays because their pairwise overlaps are nonzero. Thus the exchange/unwrite construction uses genuinely more than pointer relabeling or local pointer correction.

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7592072918

## Required independent challenges

1. Recompute the two-pointer overlaps and establish whether the sign branch is exactly (J^dagger/sqrt6) on all of (Q), including coherences.
2. Recompute the antisymmetric pullback and verify or reject the exact (T/2) effect.
3. Check that the stated direct rotations exist on each carrier fiber, that the assembled (U) is a well-defined joint unitary, and that its two displayed actions and (U^2=I) follow without silently changing tensor order.
4. Determine the exact reduced channel obtained after tracing the fresh pointer, including behavior outside (Q). Do not call it the full accepted channel if only its (Q) restriction is established.
5. Re-derive the output matrix element in Claim C directly from the frozen (V,J,S,T,E) definitions. Check the partial-transpose subsystem, exclusion zeros, and the (5/864) value.
6. State precisely which physical partition and resource assumptions are needed for the LOCC/separable-channel consequence.
7. Challenge whether exact fixation of the three (v_j) rays truly forces a pointer-only channel to be identity, including possible phases and mixed-environment dilations.
8. Keep mathematical existence, native availability, actual observation, physical invocation, and durable record export separate.

The strongest possible mathematical result would be a necessary joint-interaction theorem for the accepted nonzero return plus a conditional reversible export construction. The first unsupported correspondence remains the identification and invocation of an inherited joint record-accessing operation on the live provenance-bound object.
