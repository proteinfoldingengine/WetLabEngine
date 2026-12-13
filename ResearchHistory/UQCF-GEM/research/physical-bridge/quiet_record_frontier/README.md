# Unmodified stopped receiver: exact first-missing-record recovery frontier

December 13, 2026. Continuation of Aaron's approved objective, PR365/367, the repeated-quiet and stopped-record-correction thread entries, and PR361/362. Exploratory author result, not independently accepted. No new correction or physical access-cut law introduced. Native bridge NOT_DERIVED.

## Premises

Use exactly the five stopped Kraus maps in PR365 (frozen head 728d6aabd37a9768fd86a9e9d2c706f96b7740ac, native_closure_entry/receiver.py) and the explicit matrices in the later stopped_record_correction/README.md at 77570640c8c76cf40be096d1dfcd83d41f241ba4. On D=span(z,x), every map preserves D; the K2 effect is zero. The original coherent writer V=sum_j |j> tensor K_j acts as
    Vz=|0> tensor z,
    Vx=a tensor z+b tensor x,
where a=(|1>-|3>)/2, b=(|1>+|4>)/2. a,b are orthogonal to |0>, linearly independent, norm squared 1/2 each, inner product 1/4. Use n prescribed repetitions of this unchanged writer, each on the current receiver and a new coherent outcome record. No incoming pointer recontact or interleaved control is included in this theorem. All records are retained in the full pure dilation. Restrict only which factors an eventual recovery/readout may access. These repetitions, fresh factors, access boundary and recovery operation remain supplied. No physical trace or dephasing operation is necessary to define the restricted read.

## Exact repeated isometry

Write Z_n=|0>^tensor n, B_n=b^tensor n, and A_n=sum_{j=1}^n b^tensor(j-1) tensor a tensor |0>^tensor(n-j). Then
    V_n z=Z_n tensor z,
    V_n x=A_n tensor z+B_n tensor x.
The settled terms in A_n are pairwise orthogonal, since at the later settling index one term has record 0 and the other has a. Hence ||A_n||^2=1-2^-n, ||B_n||^2=2^-n, <B_n,A_n>=2^(-n-1) (only the final settling term overlaps), and Z_n is orthogonal to both. The unread carrier output on input x is [[1-q,q/2],[q/2,q]] on D with q=2^-n; on z it is P_z; the input off-diagonal maps to zero after the first call. The carrier is asymptotically anchored while the full coherent state remains isometric.

## Sharp recovery on all n records alone

The record channel has two logical Kraus maps W_z=[Z_n,A_n] and W_x=[0,B_n]. For any trace-nonincreasing successful decoder with Kraus F_i, exact universal recovery of an unknown logical qubit including an untouched reference requires F_i W_z=c_i I and F_i W_x=d_i I. This follows from the rank-one Choi support of the successful identity channel. Rank(W_x)<=1 forces d_i=0 and F_i B_n=0. Put A_perp=A_n-B_n <B_n,A_n>/||B_n||^2. Then success p=sum_i |c_i|^2<=||A_perp||^2 by trace nonincrease on A_perp. This bound is attained: J=[Z_n,A_perp] has orthogonal columns with norms 1 and sqrt(p); take F=sqrt(p) J^+ (Moore-Penrose inverse), zero on the orthogonal complement. This yields F W_z=sqrt(p) I, F W_x=0 and F^dag F<=I. Therefore
    p_n=1-(5/4)2^-n, n>=1.
For n=0 and no records, p_0=0. Full access to records AND carrier yields p=1 by isometric inversion. The exact trace distance of the two opposite logical phases (z +/- x)/sqrt(2) on all records alone is ||A_n||=sqrt(1-2^-n), since the density difference is |Z_n><A_n|+adjoint. It is zero on the carrier alone after the first unread call. Heralded exact recovery and phase distinguishability are distinct metrics.

## First missing record theorem

If record k+1 is inaccessible (k>=0) but records 1..k are accessible, even granting every subsequent record and final carrier cannot improve the optimal exact recovery beyond p_k (0 at k=0), nor improve the opposite-phase trace distance beyond sqrt(1-2^-k). This is an exact first-gap ceiling and not a claim that inaccessible records are physically destroyed.

Proof: granting all subsequent records and final carrier is just an isometry of the carrier immediately after the missing writer. Thus grant the first k records plus that carrier, with only record k+1 unread. In the inaccessible record basis, label 0 yields a Kraus map with columns Z_k tensor z and A_k tensor z. Every other label yields a rank-at-most-one map with x column B_k tensor (a_j z+b_j x) and zero z column. For k=0 use A_0=0, B_0=Z_0=1. Since a,b are linearly independent, the latter columns span B_k tensor D. Every successful exact decoder must annihilate this entire subspace. For k>=1, projecting the first map onto its orthogonal complement gives orthogonal columns Z_k tensor z and A_perp tensor z. Therefore the same p_k upper bound holds; the prefix-only decoder already attains it. For k=0 the label-0 map also has rank one, so no branch can yield exact identity and opposite phases are identical. The only contribution to the opposite-phase density difference is |Z_k tensor z><A_k tensor z|+adjoint, giving the stated trace distance; prefix-only read attains it too. Subsequent postprocessing, loss of additional factors and any subsequent operations solely on the granted accessible outputs cannot improve the result. Interleaved operations that change the original writer or access the missing record fall outside this theorem.

Thus for any finite subset of n records, with or without final carrier, the length of its initial contiguous prefix is sufficient to determine both quantities, except the all-records-plus-carrier case (both 1). It is not the number of accessible records or their latest index. Missing the first record kills the earlier opposite-phase distinction exactly, even granting all later outputs.

## Evidence and scientific scope

Local executed audit independently reconstructs the five Kraus matrices from the pinned projectors and compares them to the explicit later source formulas. It does NOT import or claim byte-identical original stock runtime; a manual stock helper transcription did not match the remote reported hash, so the audit instead uses the directly specified equations and NumPy tensor stack. All 124 accessibility partitions for n=1..5, with/without carrier, were checked by explicit coherent tensors, complement Kraus spans, optimal projected-column singular values and explicit success decoder. 813 numerical assertions passed, max residual 4.440892098500626e-16. Result table p=0.375,0.6875,0.84375,0.921875,0.9609375. n=10 p=0.998779296875 by formula, not explicit tensor execution. No priority or physical experiment claim.

Run OPENBLAS_NUM_THREADS=1 python audit.py. The new scientific target is to find whether an original event determines exclusion of its first outcome record from all later permitted interactions while permitting an accessible record in a matched control. No arbitrary record deletion, imposed cutoff or new scheduler counts. This is a sharper operational obstruction, NOT a proof of an intrinsic arrow of time. The author replay is conditional and independent review remains pending; no Gemini retry or merge requested.
