# Compressed writer-face guard: a single conditional continuation

2026-12-12 MST. Author derivation and local replay. Scope frozen at 536db167d465e8d24e88f7fb29fabb0334f8dceb; pre-freeze derivations disclosed. Extends PR342 and credits Part 2 nonblank receiver, blind-space and joint-resource audits (7662898035, 7662965855, 7663273307). Native bridge NOT_DERIVED. Unnumbered exploratory work.

## 1. Derive the alternative face from the two known writer faces

Use PR342's notation. S=VV† is the range of the minimal weak-channel writer; A is the scalar Kraus-sector projector uniquely determined by the known writer, p=lambda+b/d, q=1-p, b=(1-lambda)/d. For positive strength p,q>0. Let T=I-S. In the (V,U,D) decomposition of PR342, A has its 2-by-2 sector blocks pI,sqrt(pq)I,sqrt(pq)I,qI, and vanishes on D. Therefore

    T A T = q Q,     Q=UU†=support(T A T),     D=T-Q.

The inherited event_geometry.support_projector, applied to (TAT,0), returns Q without a new individual donor ray, eigenvector orientation or target basis. Its source documentation concerns event support; use on this positive compression is our new adapter and not a stock activating caller. The inherited minimal_face_path(Q,1) supplies Q and I-Q, both of which are applied to the full actual post-S joint state J using the original apply_branch.

The two projections generate M2(C) tensor I_d on V,U and scalar multiples of identity on D: S and TAT identify the diagonal sector units, SAQ supplies a nonzero off-diagonal unit. Thus the projections in this generated unital algebra that commute with S are exactly the eight subset sums of S,Q,D. On the post-S domain [J,S]=0, four give the identity as an unread pinching, and four give one and the same nontrivial channel, P_Q. This is uniqueness of the nontrivial sharp pinching ACTION in the supplied algebra and under the imposed commutation condition. It is not uniqueness of physical law or event flag.

## 2. One operation on the actual retained joint state

For J=P_S(X), use its unchanged (V,U,D) blocks Y,Z,H,K as in PR342. No factor replacement occurs:

    P_Q(J)=J-QJD-DJQ.

It preserves Y,Z,K, deletes only the U-D cross block H and is idempotent. Every state supported in S is fixed pointwise, with zero Q-branch probability. In particular the intact writer output V rho V† is exactly quiet under the new operation. The same first S test can be applied to that state and to the active fixtures. This establishes a conditional invariant quiet family, not a native active/idle proof on all accessible states.

Compare two donors whose traceless difference is Delta and whose common full-rank receiver sigma satisfies {Delta,sigma}=Delta/d. Taking the trace implies Tr(Delta sigma)=0. These are precisely the earlier unread-blind and success-frequency-blind modes for positive weak strength, within the supplied product donor/receiver preparation. This covers diagonal differences on a repeated receiver eigenvalue 1/(2d) and off-diagonal coherences between eigenvalues summing to 1/d. The new replay includes unequal eigenvalues and genuinely complex coherences.

Let X=tau(Delta) tensor sigma be the difference of the actual initial joint inputs, tau the writer complement. B=AV/sqrt(p), C=(I-A)V/sqrt(q), U=sqrt(q)B-sqrt(p)C. With L0=sqrt(p)I and Lj=sqrt(b)Fj for a Hermitian orthonormal traceless basis, completeness gives

    B† X B=0,
    B† X C=b sqrt(p/q) sigma Delta,
    C† X B=b sqrt(p/q) Delta sigma,
    C† X C=(b²/q)(Delta-{Delta,sigma}/d).

Substitution, using q=b(d²-1)/d, gives V†XV=(b/d)Delta, U†XU=0, U†XV=-b sqrt(p/q) Delta sigma. Both initial unread carrier and first success frequency differences vanish by the earlier nonblank law. The difference J=P_S(X) still has a nonzero joint record. QJD=QXD, and QXQ=0. The environment partial traces of B F C† and C F B† vanish for any carrier operator F. The B encoding reduces to F and the C encoding to (d Tr(F)I-F)/(d²-1). Consequently

    Tr_E(Q X S)=-p b d²/(d²-1) Delta sigma.

Direct expansion of QX gives Tr_E(QX)=-2p b [1+b/(qd)] Delta sigma=-2p b d²/(d²-1) Delta sigma: the two scalar/traceless cross terms each contribute -p b Delta sigma and the traceless-traceless sum contributes -2p b²/(qd) Delta sigma. This last identity follows from Hermitian basis completeness and Tr Delta=0. Subtracting QXS and adding the adjoint yields

    Tr_E(QJD+DJQ)=-p b d²/(d²-1){Delta,sigma}
                =-p b d/(d²-1) Delta.

Since the initial carrier contrast vanishes, the complete new face produces the exact receiver difference

    Delta_C = p b d/(d²-1) Delta.

No individual branch is postselected. The Q success-frequency difference also vanishes because U†JU=0 for the difference. The absolute Q weight is not zero for each physical input.

Focus d=3, eta=1/2, p=8/9, b=1/24, Delta=diag(1,-1,0)/72, sigma=diag(1,1,4)/6, physical donors I/3±Delta/2: receiver trace distance is exactly 1/5184 after one Q face, versus zero initially, 5/419904 for PR342's first alternating cycle, and 1/9216 at its exact limit. The first-cycle improvement factor is 81/5=16.2; versus the alternating limit it is 16/9. This is a previously retained distinction exposed by an externally invoked joint channel; there is no new information, new participant or contractivity violation. Repeating Q does not renew the contrast.

## 3. Why the compressed face is not an intrinsic event trigger

Any effect E with 0<=E<=I and Tr(E V rho V†)=0 for every logical density rho must annihilate S, by positivity; hence E<=T. The T effect attains the maximum event weight for this specified intact-writer quiet family, but its sharp unread pinching is identity on the actual post-S domain. The Q face has a weaker support trigger but a consequential unread channel.

However, a positive branch weight is not evidence of a change: a full-rank stationary state J*=P_Q(J) has Q weight positive while P_Q(J*)=J*. The actual matched focus outputs give a stationary Q weight 1/9 and positive minimum eigenvalue about .00226659. More generally, if the definition of quiet requires exactly zero activation on any full-rank state, then for any fixed positive event effect E, Tr(E J*)=0 implies E=0. In finite dimension this follows from J*>=lambda_min I and positivity. Thus no nonzero fixed quantum effect can be an exact event flag for the noncommutation predicate [Q,J]!=0 on a domain containing a full-rank commuting state and an active state. This rules out the stated exact trigger contract on that domain, not state-dependent interaction mechanisms in general, effects with tolerated false positives, a restricted support-orthogonal domain, or changed physical axioms. Neither a quiet marginal nor a probability of an outcome certifies occurrence or idleness.

## 4. Actual executed evidence

Frozen scope SHA above. Byte-exact stock files record_dilation.py 2b722dc944b0c36361265fcdc6e37bc2d841067b, atomic_actualization.py 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, event_geometry.py c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f, checked before import. Seed 342339. d=2..5, eta=1/8,1/2,7/8,1. 16 configurations, 64 random full-joint and 64 intact writer controls, 512 projection-action comparisons across the eight commuting projectors, 64 full-rank stationary false-positive controls, 72 matched blind pairs (36 diagonal, 36 coherence), eight environment gauge checks, four excluded eta=0 controls, 24 inherited support calls, 168 face calls, 2544 branch applications, 168 pointer reads, 28 writer calls. 3425 numerical comparisons, max residual 6.994405055138486e-15. All passed at tolerance 1e-10; positive states and exact rational focus checked. At eta=0 q=0, so compression normalization is undefined; no extrapolation.

Exact [executed archive](COMPRESSED_FACE_EXECUTED.zip), 5203 bytes, git blob f102130a92669bd82260feade725613c0820155e, SHA256 622b4dbc394745ecf545668f3a458e4621783c19fd30c58b4aa26b704e27ec72. It contains actual source, result, and stdout:
- guard_audit.py blob 8d006406714c5c7810b0d45d2f0a247bae4fa992; SHA256 24d1086efd7382095084169b50e2e6d6dfc57bfe3fb9e92c978daa5fe0cc7c01
- guard_result.json blob 5e4a369e546665e9f630e27c5226c4ffd49e2643; SHA256 e9c365bf6cb77e1ea7a2b5f9d7f77e48b0e8a45099ecd3eecba29e05cd0c714d
- guard_run.log blob 504b0bd70eddfaa2cbf790b956a0d6f98ef465f8; SHA256 606e281e0db3fd00cb6f8115a693856e1ea73bc8a27d2490835ccab1839a9fee

Extract beside the three pinned originals; run OPENBLAS_NUM_THREADS=1 python guard_audit.py. This is an author replay, not independent review or GitHub Actions.

## 5. Ledger

DERIVED: uniquely determined compressed support from S,A; unique nontrivial commuting sharp pinching action within their generated algebra on post-S states; full-joint retention and conditional recovery for the entire specified double-blind class; exact intact-writer quiet invariance; fixed-effect trigger obstruction on domains with full-rank quiet states.

REMOVED: prescribed alternating A/S sequence, further receiver, reset or fresh reference during continuation. STILL SUPPLIED: original donor routing, tensor factors, receiver, writer, identification of A and S, first S invocation, the choice to consider the commuting generated algebra and a sharp pinching, the new compression/face adapter and its invocation. The stock support constructor and face constructor do not supply an original chain that executes the new composition. No physical actor or receiver selection, actual occurrence, native trigger, self-sustaining renewal, complete stack verification, geometry derivation, merge or certified stage claimed.

NEXT: search for an inherited caller that actually activates a support change under the existing state/operation contract, or derive a physically justified restricted domain in which the quiet and active supports differ. An exact commutation-state trigger on the broad full-rank domain is ruled out; do not assume a new state reader, nonlinear selector or external schedule. Native bridge NOT_DERIVED. Gemini spending-cap blocker retained, no retry.
