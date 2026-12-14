# A weak occurrence reopens the absorbing carrier, but its own record must be accessible for the same-history contrast

December 14, 2026. Aaron-approved continuation of [same-history reference](https://github.com/proteinfoldingengine/WetLabEngine/tree/0baed8d3df216409139b8dd20103c67b892c8de1/ResearchHistory/UQCF-GEM/research/physical-bridge/same_history_reference), Revision 22. Conditional derivation and local replay. Independent review pending; native physical bridge NOT_DERIVED.

## 1. Source and premise ledger

Pinned [stopped receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d; [source reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/b57e18bb4332ae1dd27633ac68d0816e369baf5c/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_pairwise_receiver_paths/origin.py), blob 2263cf4e4b92bdd5a6be571045f28f9d059e4af1; [original weak writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9.

Reconstruct the reached pooled carrier r immediately before the second stopped write in origin.py. The original raw pointer is traced for the present test. Its carrier z-x coherence is 3/28 and the dephased comparison r0 has the same populations. Restrict the first coherent record to the guard E = span(tags 0,3). Both legs return the same carrier ray z, and the unnormalized record states are

    G = [[44,-3],[-3,3]]/56, G0 = diag(44,3)/56.

They have the same trace 47/56 and the same support. Write g=-3/56 for their cross-entry contrast.

INHERITED: stopped Kraus operators K_j and weak writer matrices M_a at the archived strength eta=1/2 (other strengths tested separately). SUPPLIED: applying that weak writer to the *carrier*, between the two stopped writers, with a fresh weak record; the original inspected weak event acts on the old pointer, not this carrier at this boundary. Also supplied: coherent custody of the first/second guard records and weak record, their common guard frame, and comparison effects. No calibrated feedback rotation, target angle, independent phase-reference preparation, or selected weak ray enters the construction. This is an authored placement of existing operators, not a stock runtime call path.

## 2. Reopening does not require the fitted feedback rotation

Let the original weak writer be V_eta = stack_a M_a, with F_a the pinned orthonormal Hermitian matrix basis (F_0=I/sqrt(3)) and

    k = (sqrt(1+2 eta)-sqrt(1-eta))^2/12,
    M_0 = sqrt(3(1-3k)+k) F_0,
    M_a = sqrt(k) F_a for a>0.

By completeness of this basis, the unread channel is Phi(rho)=(1-3k)rho+k tr(rho)I. Starting from the absorbing carrier z, Phi(P_z) has populations (1-2k,k,k). At eta=1/2, k=1/24, so the population outside z is exactly 1/12. The next original K2 effect P_u/3 has probability k/3=1/72.

These probabilities are conditional on the first guard return, and are identical for G and G0. With the weak contact omitted (eta=0 or identity) both vanish. A weak interaction applied only to the old pointer cannot reopen the carrier on this guard because the latter has the fixed product ray z. Thus reopening is physically possible under a supplied carrier contact, but not selected by the source phase in this construction.

## 3. A new same-history reference is accessible only if the weak record is retained in this comparison

Use two full coherent stopped writers and the intermediate weak writer, with joint amplitudes K_j M_a K_i. Keep the original occurrence probability (no conditioning on either guard pair, no postselection of a weak ray). For the first and second guard tags i,j in {0,3}, all final carrier rays are z. Define weak-record vectors w0_a=<z|M_a|z> and w3_a=-(<x|M_a|z>)/2-(<u|M_a|z>)/3, using the full qutrit K3. The depolarizing identity gives

    <w0,w3>=0, ||w0||^2=1-2k, ||w3||^2=13k/36.

The two patterns (0,3) and (3,0) have equal total guard occupation. Their contrast block is X=g |w3><w0|. Under a common unknown U(2) on the two guard records, their antisymmetric outcome projector F_- is invariant. The weak-record matrix contrast associated with that outcome is -Y, with Y=(X+X†)/2. The symmetric outcome has contrast +Y. Diagonal pair histories do not change; the other cross blocks disappear under the common U(2) twirl. Because w0,w3 are orthogonal, tr(Y)=0. Consequently the symmetric/antisymmetric comparison is blind when the weak record is traced. Reading the weak writer in its pinned Hermitian-basis labels is also blind: w0 is supported on diagonal basis matrices and w3 on off-diagonal ones, so diag(Y)=0.

Retaining coherent access to the weak record changes the situation. In the invariant guard-pair sector the twirled difference is

    (P_sym/3) tensor Y - P_antisym tensor Y.

Its trace distance is

    D = |g| sqrt((1-2k) 13k/36).

At eta=1/2, D=0.006291493498990984 per original input. This is the exact optimum over arbitrary invariant joint effects in this guard-pair comparison with the weak record available. The complement of the joint guard block is treated as a single other outcome; its probability contrast is zero. An effect on the antisymmetric branch alone, projecting the weak record onto the appropriate eigenline of Y, achieves D/2=0.003145746749495492 probability contrast; use both symmetric and antisymmetric outcomes with opposite weak-record sign effects to attain D. No independent reference state is prepared. The physical joint comparison and custody of the three records remain supplied; they are not known native operations.

All fully resolved stopped histories remain blind irrespective of the intervening weak branch or any later processing, since K_i(r-r0)K_i†=0 for each first leg. Thus the positive result requires coherent retention *before* resolving the first record, not simply reading more classical labels.

## 4. Strict quiet-versus-active triggering is impossible on the tested guard alone

If the same fixed event effect F (0<=F<=I) is applied to the guard and fixed carrier z, with any independently prepared ancillary state, its probabilities p (intact) and q (dephased) obey the exact relative PSD bound

    (1-c)G0 <= G <= (1+c)G0, c=3/sqrt(44*3)=sqrt(3/44).
    (1-c) q <= p <= (1+c) q.

This follows by diagonalizing G0^{-1/2} G G0^{-1/2}, whose eigenvalues are 1±c. The interval [0.7388835160664533,1.2611164839335467] is sharp for positive effects by choosing the corresponding generalized eigenvectors. Therefore q=0 forces p=0: the source coherence alone cannot furnish an exact active/idle trigger on this particular shared full-support guard marginal. It may alter the probabilities of a supplied event; strict quietness would require a different support distinction, an additional correlated accessible system, or revised probabilistic criteria. This is ordinary linear quantum theory applied to the reached guard, not a universal prohibition on state-dependent activation, or a conclusion about old-pointer access or coherent full writer domains.

## 5. Reproduction and next investigation

Run OPENBLAS_NUM_THREADS=1 python replay.py (NumPy). Reconstructed source equations, no byte-verified original runtime import. Local replay: 1,584 counted checks; maximum residual 1.1102230246251565e-15. Tested eta=0,.1,.25,.5,.75,1; 20 complex common-frame rotations and 100 random event effects. Local Git script blob 0fff06d10aa8b308c3a53aab4d2b4149a9a1c350. Analytic identities establish the statements; finite samples are controls.

The existing weak writer supplies a target-independent *conditional* reopening mechanism and a same-history record that can participate in an invariant comparison. But the same weak channel reopens both source arms, and the stock receiver does not consume the contrast. The next experiment should determine whether an inherited relation provides a support distinction or a physically earned probability law for quiet versus active continuations, and whether the actual caller retains the new weak record and uses the contrast without the supplied carrier placement. Separate generation, delivery, use, probabilities and initiation. Native bridge NOT_DERIVED; no physical time, geometry, entropy law or cosmological claim follows.
