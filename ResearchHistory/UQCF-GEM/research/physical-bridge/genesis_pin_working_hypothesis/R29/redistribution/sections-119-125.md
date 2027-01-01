## 119. An inherited compatibility task forces coherent loss-to-record relocation, but the weak writer makes complete reset impossible on the old two-factor output alone (2027-01-01 01:00 UTC)

Sec.118 found that the original two-round quantum interaction writes stronger phase contrast into its second record because the first controlled transport aligns the source-associated receiver rays. Is that alignment just an arbitrarily chosen transport, or is it required by an already existing compatibility task? We trace the original source law, including its actual state-level closure requirement, and then test the precise place where it can and cannot apply to the newer repeated interaction. No new reset or operation is appended to the actual two-round caller.

### Exact source: which ingredients were actually inherited?

The original [PR348 defect custody transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/README.md) gives the stopped loss matrices N_i=n_i r_i, where the existing event rays are n1=(z+x)/sqrt(2), n2=(z+x+u)/sqrt(3), n0=z. The rows are r1=(1/sqrt(2),0), r2=(0,1/sqrt(3)), r0=(-1/2,-1/3). Write T for their 3×2 stack in the original label order z,x,u. The original active contraction M=[[1/2,−1/3],[0,2/3]] and loss rows satisfy T†T=H=I−M†M. Let D=sqrt(H) and R=T D^(-1). The normalized raw defect encoding C has columns stacked as n_i R_i and is isometric, as is R, with exactly derived R R†=I−|chi><chi| and chi=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11). No new pointer support is selected here.

The [original predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py) explicitly specifies a canonical qutrit state-level completion: active block M tau M†, with missing trace stored in the old anchor z. Its qutrit_absorbing_channel_kraus constructs the corresponding channel, and the exact reduced absorber condition is

    rho_target_out = B tau B† + Tr(H tau) |z><z|,

where B=J M is the original active embedding. These are supplied physical-map specifications, although z itself is the original p0 complement rather than an extra target chosen for the present analysis. The archived [event_geometry.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/successor_coordinate_consumption/event_geometry.py) then returns canonical_transport(p,q) from two supplied distinct nonorthogonal rays. Its rank-two support and commutator formula maps p to q and fixes the orthogonal complement. This is an operation constructor, not a rule that demands invocation.

PR348 already explicitly supplied a controlled joint composition on the existing labels. It used identity on the survival record and U_i taking n_i to the original anchor n0 on each loss record, obtaining U C=(I_pointer tensor z)R. The following generalizes the necessity statement of that existing absorber TASK, instead of inferring it from the existence of the canonical helper.

### The anchor task enforces full defect relocation, even without a controlled-coupling assumption

**Theorem (conditional on the original absorber/task).** Suppose an arbitrary loss-block isometry V sends the normalized original two-dimensional defect code to the same existing three-dimensional pointer and three-dimensional carrier, with no additional destination. Suppose it realizes the original exact reduced absorber on all active inputs while keeping the original survival sector separate and its amplitude unchanged. Then V=W tensor |z> in the loss sector for an isometry W from the logical defect to the existing pointer. If it also preserves the original loss-label effects for every logical defect state, W=diag(exp(i theta_j))R for some three phases. The same result holds when testing reference-entangled inputs, because the equality is an operator identity.

Proof. Keeping the survival sector and amplitude means its reduced contribution is B tau B†. Subtract it from the absorber task, using the orthogonality of loss and survival register labels. The remaining completely positive reduced loss map must be exactly Tr(H tau)|z><z|. D is nonsingular, so passing to the normalized defect takes arbitrary normalized logical input states to the same reduced pure carrier |z><z|.

For any pure logical input, purity of this reduced carrier forces its bipartite isometric output to be a product with z. By linearity, V's entire image lies in pointer tensor span(z). Define W=(I tensor <z|)V, so W†W=I_2 and V=W tensor z. This did not assume a block-diagonal unitary, a specific canonical transport, a particular ray-phase gauge, or a minimum record dimension. It proves where the logical defect must reside IN EVERY realization that meets the exact absorber requirement on this stated loss-block interface.

The original label effects for normalized defect states are R_i†R_i. Preserving them means W_i†W_i=R_i†R_i for each row i, using all logical input states and hence all matrix elements. Each nonzero right-hand side has rank one, so W_i=exp(i theta_i)R_i. Conversely such row phases preserve all label effects and the reduced anchor task. The existing canonical normalized overlaps select a particular relative phase convention, but the absorber and label probabilities alone do not force those phases. Without preserving the individual label effects, W need only be an isometry. No claim is made that choosing the output map from this task is a native physical event. QED.

Thus if exact anchor compatibility is independently required, coherent relocation to the existing record is not itself a freely chosen extra operation on the stated output interface: it follows from the pure carrier requirement and isometric retention. But that compatibility requirement is not an unconditional consequence of global preservation. The raw original C is already an isometry and already preserves its original label effects, while its carrier output is not the settled anchor. Identity on that raw code is an explicit valid global-preservation alternative. Conversely, removing purification/custody and merely requiring the reduced state-level absorber does not require this particular coherent relocation; a CPTP absorbing channel with extra defect Kraus outcomes may export the information elsewhere.

### The stock weak writer changes the situation: full pure anchor reset on P,S becomes impossible without another information-bearing factor

The actual later PR365 raw source uses the upstream selected x,u loss pair (covariance [[9,−sqrt(12)],[−sqrt(12),5]]/14). Its carrier support is the span of n2 and z. At the first old unread writer, the actual reduced P,S state is

    rho_w = lambda rho_raw + kappa I_P tensor rho_S,
    rho_S = (9 |n2><n2| + 5 |z><z|)/14.

The two eigenvalues of this original target density on its occupied support are mu_±=(1±sqrt(19)/7)/2: the overlap squared is 1/3, and the two mixture weights 9/14,5/14 give determinant 15/98. Both are strictly positive. Since rho_raw already lies in the six-dimensional product of the three pointer dimensions and span(n2,z), and kappa>0, the positive second term makes the rank of rho_w exactly six, with

    rho_w >= kappa mu_- (I_P tensor P_span).

The original controlled target transport is unitary on P,S, so it retains this rank and spectral lower bound on the transformed support.

An exact pure carrier anchor on this same P,S output interface would restrict the output state to a subspace of dimension three (arbitrary pointer, fixed carrier). A unitary on P,S alone cannot do that: rank is preserved. More generally, an isometry from the full rank-six support that retains the entire post-writer state with carrier fixed must have at least two complementary dimensions beyond the three-dimensional pointer (six<=3 d_extra). This is a rank-support lower bound under exact coherent retention of that six-dimensional support; it is not a proof that any such additional factor is freshly created, actually accessible, or has exactly the minimum dimension. The already existing writer token is one possible destination if its custody is physically available.

There is a quantitative version, independent of the choice of a P,S unitary. For any rank-three anchor projection Z after a P,S unitary V,

    1−Tr(Z V rho_w V†) >= kappa mu_- Tr[(I−Z)V(I_P tensor P_span)V†]
                       >= 3 kappa mu_-.

The last inequality is the dimension intersection bound: a rank-three projection captures at most three of six occupied support directions. At the stock kappa=1/24 this lower bound on unavoidable residual carrier non-anchor weight is (1−sqrt(19)/7)/16 ≈ 2.35813%. Direct replay of the actual original U gives anchor probability exactly 1927/2016=0.955853174603 and non-anchor weight 89/2016, about 4.41468%; it respects the bound. The exact anchor probability follows because the no-replacement part contributes lambda, while the original three target rotations contribute a replacement coefficient (9/14)·2+(5/14)·(11/6)=163/84 multiplied by kappa. Thus the original archival writer automatically creates an obstacle to reusing the older *complete* anchor-reset task using the P,S interface alone, even though its original coherent lift globally preserves information.

There is a sharper boundary if the preserved pointer labels must continue controlling separate receiver unitaries, as in the actual caller. Put a_p=(9/14)(kappa+lambda delta_(p,x)), b_p=(5/14)(kappa+lambda delta_(p,u)). The p-th pointer diagonal target block is B_p=a_p |n2><n2|+b_p |z><z|. Any controlled target unitary can send at most its maximal eigenvalue to the anchor; all three such maxima are attainable by independently rotating the respective eigenvectors to z (as a mathematical optimization, not an inherited operation). Therefore the sharp controlled-update upper bound is

    p_anchor,max = sum_p [ a_p+b_p + sqrt((a_p−b_p)²+4 a_p b_p/3) ]/2.

At the stock parameters it is approximately 0.964945889071, so even the best such controlled alignment leaves at least 3.50541% non-anchor population. The original geometric transport is not the optimizer of that substituted whole-output cost: it aligns the source-associated rays, not the dominant mixed blocks' eigenvectors. This separates the original compatibility prescription from an imposed optimization principle.

It would be incorrect to claim that the entire weak-written carrier has been reset merely because the coherent raw comparison term happens to align.

### What remains forced for the raw phase comparison, even without prescribing the old canonical angle

The earlier positive result concerns the cross-label source matrix unit O=E_xu tensor |n2><z|, not the entire rho_w. For any controlled transport with blocks V_x,V_u, the original unread writer gives

    O_out=lambda E_xu tensor |V_x n2><V_u z|.

For the matched raw coherence comparison the pointer-only trace distance is

    d_out=|c| lambda |<V_u z,V_x n2>|, d_in=|c|/sqrt(3).

Consequently a gain in local visibility occurs exactly when

    |<V_u z,V_x n2>| > 1/(sqrt(3) lambda).

All transports that align the two associated target rays (not necessarily to the specifically named z, and with arbitrary relative phase) give the same maximum pointer contrast d_out=|c|lambda. This is the exact reason actual old U achieves the 51.55% gain at stock strength: its source-associated rays align. Completing their relative phases, the transport on the orthogonal directions, and the path's angular implementation are irrelevant to this phase-contrast magnitude. At stock lambda=7/8, the gain threshold is 8/(7sqrt(3))≈0.6598288791, above the original unaligned value 1/sqrt(3). An identity comparison transport would leave overlap unchanged and make the local contrast shrink by lambda. No claim is made that any allowed controlled unitary must satisfy the gain criterion.

The task-oriented PR348 result conditionally demands complete loss-to-anchor relocation *on the original coherent defect code before the unread writer enlarges the reduced support*. Its anchor task is sufficient to demand associated-ray alignment on that old code when the label effects are preserved. But the original PR367 post-writer interaction is not itself an exact full-state implementation of that anchor completion: it only aligns the surviving raw comparison term through its original associated target blocks. This distinction is a concrete reason to avoid assuming that an older exact compatibility identity automatically commands the later quantum process.

### Scientific disposition

We have found an exact conditional necessity rather than just another selected transport: the already specified original absorber would force coherent defect relocation (and its pointer encoding up to row phases) on its old interface. The old weak writer then changes the resource burden: without an additional information-bearing factor, that complete reset cannot occur on P,S at all, while the source's surviving phase relation can still become more locally visible through partial alignment. This gives a precise **boundary between global conservation compatibility, local reset compatibility, and an actual operation**. It does not establish why the physical absorber/weak writer/transport must be invoked. The original sources explicitly supply the state-level completion and controlled coupling. No source-level proof of compulsory first action is obtained by solving this constrained task.

**Premise ledger:** DERIVED: exact factorization of any coherent loss-block isometry meeting the original reduced-absorber task with unchanged separate survival; original record-effect preservation fixes pointer encoding up to row phases; raw isometric counterexample to global-conservation-alone anchor selection; exact rank-six obstruction and positive residual-anchor miss bound after original unread weak writer; sharp comparison-localization overlap threshold. CONDITIONAL: original absorber task with survival and coherent full retention, original label-effect preservation for the row-phase claim, actual PR365 raw source and existing writer/transport call. RULED OUT: full exact anchor reset on the original two-factor output via unitary alone after the nonzero unread writer; alignment forced by mere global retention; local phase gain establishes full carrier reset or native invocation. NOT_DERIVED: intrinsic application of the absorber, coherent record custody, an obligatory subsequent action, physical first event. No new theory beyond established QIT or independent external review claimed.

**Verification:** exact PR348 defect and raw/settled isometries, 48 full logical matrix-unit phase-labeled task controls, 12 arbitrary record phase controls and four original writer strengths tested on the exact selected PR365 source, source-support positivity/rank bound, aligned/unaligned relation threshold. 3,035 numerical comparisons supplement the exact derivations; all passed in the candidate. Full suite: 7,209,835 assertions PASS, maximum residual 1.7694179454963432e−14; not a complete historical runtime replay.

## 120. The necessary original source control is encoded collectively; after the actual first transport the existing token alone can conditionally complete the reset (2027-01-01 01:30 UTC)

Sec.119 showed that the original absorber task requires coherent settlement of the old carrier and that the actual weak-written P,S marginal has rank six, so it cannot reach a pure anchor by a unitary on those two factors alone. Is the existing writer record merely a place for information to be stored, or does it already contain the exact control relation needed by this compatibility task?

Use the actual [PR358 writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), its original [PR342 intact-record range](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), [PR365 raw source](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py) and the archived [PR367 original pointer-controlled target transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py). The existing nine-coordinate token is denoted T=(T_i,T_j) in its vectorized operator coordinates, with P the actual written pointer and S the separate target. This tensor-coordinate split is a representation of the old 9D record, not a derived physical subsystem/accessibility claim.

### The original writer defines a sharp SOURCE control algebra through its two existing relationships

In vectorized Kraus coordinates the actual writer V has columns

    |psi_d> = h sum_j |d,j,j> + b sum_j |j,j,d>,
    h=sqrt(kappa), b=(sqrt(3−8 kappa)−h)/3,
    lambda=1−3 kappa.

They are exactly orthonormal. The previously existing intact-range projector is Pi=VV†, and Q_p=I_T tensor E_pp is the current pointer-coordinate effect used to control the actual original receiver transport. Then the compression of that effect onto the intact range is exactly

    Pi Q_p Pi = kappa Pi + lambda V E_pp V†.

This follows directly from the original unread writer (its Heisenberg adjoint multiplies a coordinate projector by lambda and adds kappa I) or from the displayed column amplitudes. It is especially informative that the current pointer label is not in general identical to the earlier source label. Nevertheless the same actual two relationships permit the exact sharp source-label projector to be reconstructed algebraically,

    F_p = (Pi Q_p Pi − kappa Pi)/lambda = V E_pp V†,

without knowing the source label or selecting a writer outcome. Its distinct source-support eigenvalue lambda+kappa vs kappa is intrinsic to the supplied writer. At stock strength the compressed current-pointer effect has probabilities 11/12 for matching source and 1/24 for a different source. The sharp projector F_p is a positive rank-one operator on the intact code. It can equally be described as the support of the displayed shifted positive compression, using the old type of mathematical support construction. This exact source-control relation uses a combination of both original operators; no new source or calibrated coordinate is inserted.

But algebraic definability is not the same as an executed sharp read or controlled gate. The original old Pi and current pointer effect do not by themselves function as such a source-control instruction. In fact consider only successive binary sharp tests of Pi versus I−Pi and Q_x versus I−Q_x, beginning in either of the two intact source columns psi_x or psi_u. Each column lies in a two-dimensional principal-angle sector for those tests, with the above nontrivial probabilities alpha in (0,1). The projectors in that sector are rank-one alternatives with transition probabilities alpha and 1−alpha, and repeating a test repeats its already given value. Every finite history of these two tests therefore has exactly the same support for both source labels, including adaptive choices between these particular tests. None of their finite outcome strings identifies the label with certainty. This exact result concerns the restricted binary outcome interface, not arbitrary coherent control synthesized from the two projections or an arbitrary expanded measurement library.

If coherent joint access to the full old T,P intact range is granted, F_p nevertheless provides an exact control for settlement. Put the original target rotations U_z,U_x,U_u on their corresponding sharp source projectors F_z,F_x,F_u and identity on I−Pi. This constructed joint controlled unitary satisfies, for all three original source loss rays n_d,

    C_full ( |psi_d> tensor n_d ) = |psi_d> tensor z,

since the original U_d n_d=z. The entire old encoded writer state is returned intact for every source superposition with this associated carrier, and no fresh register is required. This supplies a conditional completion of the §119 absorber task, with the relevant source projectors derived from the existing relationship rather than postulated as independent classical labels. The old caller has not been shown to execute this new joint controlled composition.

### Before the archived target rotation, partial access cannot perform that nondisturbing reset

Use the actual selected PR365 raw source pair x,n2 and u,z with covariance [[9,−sqrt(12)], [−sqrt(12),5]]/14, as in §117. After its first coherent writer and before its original U, the two global source columns are psi_x tensor n2 and psi_u tensor z. Let c=−sqrt(12)/14 be their raw coherence. Suppose a subsequent operation is required to settle S at the old anchor and retain the previous coherent writer encoding psi_d intact on each source column, up to arbitrary relative phase. This stronger form of exact settlement is specifically tested, not assumed to be physically compulsory.

Consider omitting any one of the three existing coordinates T_i,T_j,P from access. Call the omitted factor B and the available other two coordinates A. An arbitrary trace-preserving operation on A,S leaves B's marginal unchanged, whereas the desired settlement changes that marginal. The following original cross reductions are exact, obtained by tracing the displayed pure writer columns on the other two coordinates:

    Tr_(T_j P)|psi_x><psi_u| = (3h²+2hb) E_xu on T_i,
    Tr_(T_i P)|psi_x><psi_u| = 2hb E_ux on T_j,
    Tr_(T_i T_j)|psi_x><psi_u| = lambda E_xu on P.

The conjugate orientation in T_j is the actual operator-coordinate representation. All three coefficients r_B are positive at any nonzero original strength. Before settlement the source cross term in B is multiplied by <z|n2>=1/sqrt(3). The desired settled carrier has overlap one, with any allowed relative phase e^(i theta). The difference of B marginals is a two-by-two off-diagonal Hermitian matrix of trace distance

    |c| r_B |exp(i theta)−1/sqrt(3)| >= |c| r_B(1−1/sqrt(3)).

Trace-distance contractivity therefore gives this same strictly positive lower bound on error relative to the desired FULL settled state for every trace-preserving operation that does not access B, whatever coherent controls, feedforward or local ancillas it uses on A,S. The proof is on the actual raw mixed covariance, not a new ideal input test. It does not require a new measurement of B to deduce the obstruction.

At the stock strength:

| Omitted original factor | r_B | Guaranteed trace-distance error |
|---|---:|---:|
| T_i | 23/72 | 0.03340708 |
| T_j | 7/36 | 0.02033474 |
| P | 7/8 | 0.09150635 |

In each case the two available coordinates alone have nonorthogonal source-conditioned density supports: their Hilbert–Schmidt overlap is r_B² by the complementary overlap identity of §116. Full T,P contains the orthogonal code columns, but no proper subset in the stated tensor representation can implement this exact nondisturbing settlement BEFORE the original target rotation. This does not exclude a differently compressed joint control, or a reset that changes/destroys the old record relation, or an already supplied separate reference. It identifies the particular collective control resource that the old writer really supplies.

### The preceding original interaction changes what must participate: a token-only coherent completion

A GPT background cross-check suggested revisiting the same task AFTER the original P-controlled U (rather than only before it). The following exact reconstruction independently verifies and sharpens that suggestion in the source's original coordinates. In the old actual writer L_(i,p)=h E_pi+b delta_ip I, an off-diagonal token coordinate i≠p identifies the original source label i and the new pointer p. On it the old actual target rotation U_p takes n_i to U_p n_i, not in general to z. In a diagonal token coordinate i=p, the Kraus operator never changes the source pointer, whatever its actual source label d, so the already executed original rotation U_d has settled that target at z. Hence no correction is needed in the entire diagonal token subspace.

Define on the EXISTING token and target S, and identity on current pointer P, the following coherent correction:

    F = sum_(i=p) |i,p><i,p|_T tensor I_S
        + sum_(i≠p) |i,p><i,p|_T tensor U_i U_p†.

All U_i appearing here are the original source-defined canonical rotations. The charge i/p, not an independently delivered classical label or phase reference, specifies the two rotations. The construction is unitary because the record projections are disjoint and complete. The diagonal projector is one common sector; each off-diagonal coordinate is an actual nonzero distinct charge sector of the old writer. This correction commutes with the coordinate-phase symmetry of the existing token, and no phase-sensitive read is used.

For every raw column |d,n_d> the diagonal token sectors are already settled by U; the off-diagonal sector (i,p) has only i=d and after F the target is U_i U_p† U_p n_i = U_i n_i = z. Thus exactly

    F U (V tensor I_S) ( |d> tensor n_d ) = |psi_d> tensor z

on all three original loss columns, not only the selected x,u input. By linearity the equality holds on their whole coherent logical association and with an external reference. No extra quantum memory, selected outcome, copied source label or changed pointer is required. Because the candidate F is local to T,S, the current pointer marginal is unaltered. At the stock point this would settle the remaining 89/2016 non-anchor weight from §119. It is a new proposed *control invocation* on existing records with existing rotations; it is not a newly invented record type or a reconstruction of what the actual reduced caller did. The frozen archived U does not itself include F.

This result does not contradict the pre-rotation omitted-P lower bound. The preceding original U already changed how the target and pointer share the phase distinction, as §117 showed. At the after-U boundary the pointer marginal now agrees with the settled code's marginal, so full token access can suffice even without pointer access. The old interaction itself has changed the minimum source coordinates needed for this conditional task.

### Both token coordinates are needed in the stated token-only access scheme after the old U

There is another strict boundary here rather than merely a possible successful correction. Suppose P is unavailable (as for the full token-only F) and just one of the two existing vectorized token coordinates can be used with S. The remainder is an omitted two-coordinate system B, whose marginal cannot change under any local trace-preserving action.

1. If T_i alone is accessible with S, the omitted B=(T_j,P) contains the matrix element between |z,z> and |x,x>. In the ideal settled state minus the actual state after original U, this element is

    [(9/14) h(h+b) + (5/14) h²] (1−sqrt(2/3)).

    Proof: for each original source label d=x,u those two joint label coordinates have the common first token label d. The two associated old target overlaps are both sqrt(2/3): <U_z n2,U_x n2>=sqrt(2/3) and <U_z z,U_x z>=sqrt(2/3). The ideal settled overlap is one. Cross-source terms vanish after tracing T_i for these coordinates, so the positive deficit depends only on the corresponding raw population weights and cannot be removed by changing relative source phases.

2. If T_j alone is accessible with S, use the omitted B=(T_i,P) matrix element between |z,x> and |x,z>. For those coordinates the contributing raw source is x, with common second token label z, diagonal amplitude b and jump amplitude h. The absent z raw source cannot contribute a second term. The same old target overlap sqrt(2/3) yields the exact ideal-minus-actual deficit

    (9/14) h b (1−sqrt(2/3)).

For Hermitian marginal differences, the half-trace-norm is at least the absolute real part of any off-diagonal entry (the corresponding unit-norm Hermitian dual witness suffices). Thus for the stock writer there are nonzero lower bounds of 0.01911493949 and 0.01146896369 on trace-distance error under the respective restricted access conditions, irrespective of a chosen gauge in the ideal settled source state. Full joint token access is sufficient as the explicit F shows, but neither individual token factor alone, without P, is sufficient for the exact nondisturbing task after the actual old U. As before, this is a result for the specified factor-access representation of the original writer, not a universal lower bound on compressed quantum program dimension or a claim that the token's two coordinates are physically independently accessible.

### What was derived versus what would still have to happen

This gives an actual source-specific control relation and an exact necessary-participation distinction. Before U, nondisturbing full reset requires collective original record/pointer information in this factorization, because every omitted factor carries residual source coherence. The old U itself changes those compatibility constraints: after it, the old whole token is already enough to specify what remains to be settled, and no extra quantum record or current pointer is required in the candidate completion. Nevertheless merely holding this token or knowing its charge decomposition does not physically execute its conditional target rotations.

The old writer is defined by the Kraus isometry and the old target rotation acts from current P. A bounded source comparison also finds the §79 earlier conditional token-controlled swap built from PR358's original exchange and carrier signs, but it acts on its own written carrier P; the actual PR365 separate-receiver audit in §98 excludes redirecting that same-carrier action to S without a new binding. The PR367 audit uses the original current-P-controlled transport, and the PR365 original explicitly traces T before that transport. Neither provides the required token-to-S inverse control. The old range test defines Pi and the original source-defined controlled transport uses Q_p, but neither inspected caller shows the new F_p-controlled pre-transport or the token-charge-controlled post-transport invocation. In particular the inverse U_p† and coherent access from the token to S in F have not been earned as an inherited actual gate sequence. We must trace exactly this original token-to-target control at the next step, not replace it with a different model, copied label, or added phase reference. This is a sharpened conditional compatibility/participant boundary in the original source, not discovery of a compulsory first physical action.

**Premise ledger:** DERIVED: exact sharp original source-control projectors from Pi and Q_p; indistinguishable finite outcome support for restricted binary sharp tests; full joint old-code-controlled settlement; actual raw gauge-free proper-subset error bounds before U; exact complete-token-only post-U correction using old rotations, all three original columns, two single-coordinate-after-U no-go bounds. CONDITIONAL: original coherent writer custody, actual raw association, required exact settlement with intact encoded source, mathematical access to specified factors and implementation of the newly constructed controlled rotations. RULED OUT: need for an independently supplied source label or new record to construct the conditional completion; ordinary sharp readings of only Pi and Q_x necessarily identify the source exactly; omission of any original coordinate can perform the stipulated task before U; either token coordinate alone, without P, can complete it after U; the original P,S rank obstruction is sufficient to show the old token is unusable. NOT_DERIVED: native token-to-target control invocation F, inverse availability on that carrier, original custody/physical access, first event or law beyond QIT. This is author mathematical work; the background suggestion of the token-only construction and its reproduction are GPT cross-checks, not independent external review.

**Verification:** five original strengths, 15 source-projector controls, 15 proper-subset raw marginal controls across five phase gauges, 4,840 binary outcome histories, explicit exact-code coherent controls, all three original loss columns before and after the archived P-controlled U, two source-specific post-U omitted-marginal bounds at four gauges. 411,350 numerical comparisons PASS in local candidate verification; full candidate replay 7,621,185 assertions PASS, maximum residual 1.7694179454963432e−14. 

## 121. The old range geometry can conditionally mediate receiver settlement using only the two original interfaces, without a direct token-to-target wire (2027-01-01 02:00 UTC)

Sec.120 supplied two complete mathematical descriptions of source-controlled anchor settlement. In particular its post-transport correction directly couples the existing vectorized token to the distinct old target S. That direct physical interface has not been located in the original reduced caller, which uses a current-pointer-controlled transport. Can the same task instead be realized by reusing the original token+pointer and pointer+target interfaces, with the required source control derived from the old writer's own geometry?

The source here is the exact [PR342 intact-record reactivation](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md) decomposition of the original covariant weak writer, together with the archive's original full [subspace_holonomy.direct_rotation](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/subspace_holonomy.py) (blob b98ed71c7faa01a501c6de62b269d4b5ff2645c5). This is the existing Kato transport helper used earlier in §55, accepting equal-rank projections of operator distance below one, not limited to two prescribed pure rays. The actual current-pointer-controlled U and raw loss association remain those of [PR367](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py) and [PR365](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py). This tests a concrete new composition of old mathematical operations; it is not an assertion that the original archive executes this composition.

### Exact range transport exposes the earlier source label on the original pointer

Use the usual original writer V and its intact range Pi=VV† on T,P. The unique scalar Kraus sector of the original writer defines A=|vec(I)/sqrt(3)><vec(I)/sqrt(3)| tensor I_P, the same rank-three projector from PR342, not a new prepared blank memory. In the original vectorized coordinates let h=sqrt(kappa), b=[sqrt(3−8 kappa)−h]/3.

PR342 already gives

    p=1−8 kappa/3, q=1−p,
    B=A V/sqrt(p), C=(I−A)V/sqrt(q),
    V=sqrt(p) B+sqrt(q) C.

B,C are orthogonal isometries. Direct multiplication of the original writer's diagonal coordinates gives B=|vec(I)/sqrt(3)> tensor I_P with positive scalar coefficient. Thus B has the property that the earlier source is now exactly the old pointer operand while its token is the old scalar sector. This is a relation between the actual original subspaces, not a new physical input.

Let S0=BB†+CC†, the existing two-sector span of rank six. On its coordinates (B,C),

    Pi = [[p,sqrt(pq)],[sqrt(pq),q]] tensor I,
    A  = [[1,0],[0,0]] tensor I.

Both vanish on S0's complement. Hence (Pi−A)²=q S0 exactly. Since q<1, the original archived direct_rotation(Pi,A) accepts the two subspaces. Its exact implementation is

    W = [A Pi+(I−A)(I−Pi)] [I−(Pi−A)²]^(-1/2).

Here the positive inverse square root is already fixed by the old two-sector overlap:

    [I−(Pi−A)²]^(-1/2) = I+(1/sqrt(p)−1) S0.

On the (B,C) coordinates, W is the direct rotation [[sqrt(p),sqrt(q)], [−sqrt(q),sqrt(p)]] tensor I; it is identity on the orthogonal complement. Consequently

    W V=B,     W† B=V.

In particular this old-geometry transport exposes all the source label amplitudes coherently on the existing pointer, simultaneously for the complete qutrit input: W|psi_d>=|scalar>_T |d>_P. It does not pick a particular source label or add a new receiver. The scalar record is the output of a source-derived reversible transport of the old code, NOT a supplied blank record. The distinction is essential: dynamically invoking such a joint rotation and gaining access to the old code are separate physical premises. The original PR342 caller used unread sharp faces, not this full coherent rotation.

### Exact interface mediation: no direct T,S controlled wire is needed in the constructed completion

Extend W to T,P,S by identity on S, denoting it Wbar. Let U be exactly the old pointer-controlled target transport now extended by identity on T, with U_d n_d=z for the three associated old raw loss rays. For the original encoded source columns |psi_d> tensor n_d,

    G = Wbar† U Wbar,
    G (|psi_d> tensor n_d) = |psi_d> tensor z.

The middle operation is the SAME original P-controlled rotation, not a different target receiver or a token-controlled rotation. First, Wbar restores the correct earlier source to the current pointer as a coherent operand through the existing intact and scalar sectors. Then that actual old type of controlled receiver unitary addresses the matching n_d ray, and Wbar† restores the entire original writer code. No new record, extra direction, external phase reference or direct token-to-target wire is required in this mathematical circuit. It realizes the old absorber-compatible settlement on all raw source columns and their entangled extensions, not just the particular selected raw pair. It leaves the exact old encoded control intact at the end, though not during the intermediate reversible transport.

If the original current-pointer U has already executed, the conditional post-U completion is

    G_post = Wbar† U Wbar U†.

It satisfies G_post U (|psi_d> tensor n_d)=|psi_d> tensor z for every source column, and therefore agrees on the *occupied original post-U source* with §120's simpler direct token-charge correction. It need not agree on arbitrary off-code states, and indeed the full-space matrices differ (stock squared Frobenius norm difference about 22.31986). Thus the equality is about the old source and task, not interchangeable physical couplings on the whole space.

The new conditional composition acts solely along T,P and P,S, the two interfaces already appearing in the original source; this removes the need to supply a separate direct T,S control wire. It does NOT derive availability of W as an actually callable coherent joint operation, its ordering, or physical execution of the inverse transport. Neither the original helper's ability to compute W nor the source's original unread face calls establishes that physical availability. We have localized the missing interaction to existing-interface coherent range transport and control rather than a new transmitter/receiver.

### Forward maps and old phase signs suffice algebraically; a new inverse primitive is not needed

The old inverse calls also need not be independent gate primitives if the corresponding old coherent signs are available. The original P0 anchor projector normal is z. Its coherent sign Z=I_P tensor (I_S−2|z><z|), extended by identity on T, conjugates each of the original real target rotations to its inverse:

    Z U Z = U†.

Each nonidentity old U_d rotates in the plane spanned by its own n_d and z, and the anchor sign reverses the orientation of that plane while preserving its support; the u block is identity. This equality holds on the entire original target/control space for the actual rotations, not just on their relevant source rays.

Similarly the original intact-range sign J=I−2 Pi, extended by identity on S, conjugates Wbar to Wbar†. This follows from the two-dimensional rotation in each of the original equal-angle sectors; on S0's complement W is identity. The original scalar-sector sign I−2A also conjugates W to W†. Hence

    G_post = J Wbar J U Wbar Z U Z.

Read right to left. This expression uses only forward occurrences of the same U and Wbar plus phase-reflections about the original anchor and intact-range projectors. It removes an independently supplied inverse-gate primitive, conditional on coherent access to those signs. These signs are already the type of coherent projector phase used in the old source research (see §§73,79); the actual PR367 reduced caller has not been shown to enact any of the new sign or range-transport invocations. This is not an inference that the very next call is physically forced.

### Adverse control: the old two projection signs cannot themselves replace the direct rotation

One must still distinguish the original PR342 projection/face interface from coherent transport. At stock strength kappa=1/24, p=8/9 and theta=acos(sqrt(p)). In each original two-dimensional (B,C) sector, the intact range makes angle theta with the scalar axis. The two projector signs J_A=I−2A and J_Pi=I−2Pi act as reflections about orthogonal normals, up to a common sign. Their product is exactly W² on this sector and identity on its orthogonal complement. All finite words in the two reflections generate a dihedral set: as transformations of the initial intact ray their possible angles relative to the scalar axis are odd integer multiples of theta, modulo pi.

At stock, theta/pi is irrational. If it were rational, exp(i theta) would be a root of unity and 2 cos(theta)=4 sqrt(2)/3 would be an algebraic integer. Its square 32/9 is rational but not an integer, an impossibility for an algebraic integer. Thus no finite word in those two fixed coherent signs alone maps even the intact range onto the exact scalar range (the same applies to attempting the half-angle W using only their powers). They can approximate that transformation but cannot give its exact finite operation. This is a precise adverse boundary for the stock two-sign library, not a no-go for more general coherent phase controls or other already derived operators.

In particular the original unread binary faces associated with Pi and A are averages of identity and their signs. A finite nonselective sequence using only those faces is a positive mixture of such words and cannot map the intact input deterministically to the pure scalar code. Selected projection onto A could yield its scalar encoding on a success branch, with probability p, but that would be a different, supplied outcome-selection process, not the deterministic recorded settlement task. The direct rotation is derived as a mathematical operation from the two original source relationships; its coherent invocation is not supplied automatically by the two existing sharp tests.

### Scientific boundary

The source already contains the full geometric data needed for a reversible recovery of the earlier source label as a meaningful operand on the original pointer. The original same-control receiver transport can then use that operand and restore its old writer relation. This is a constructive way to remove the requirement of a new direct coupling from token to separate target S, and the separate inverse primitive can likewise be removed given source-defined coherent signs. It goes beyond supplying a possible control label: it constructs the exact conditional route through the existing relationships. However the original caller still does not actually perform the required coherent range transport and signs, and we proved that the old two-sign/face library cannot itself imply the exact finite rotation. Why the source must carry out that transport or any first physical action remains open.

**Premise ledger:** DERIVED: exact isoclinic direct rotation from two old projections, positive metric inverse square root, perfect source operand exposure W V=B and exact restored code; conditional whole-source closure through only old T,P/P,S interfaces with no direct token-S wire; forward-only representation of the prescribed inverses with original signs; exact stock two-sign finite-word impossibility and nonselective-face boundary; off-code and omitted/incorrect-inverse controls. CONDITIONAL: original full coherent writer custody and T,P access, actual coherent application of old Kato range transport, old P,S control and source-defined sign operations in the required order; stipulated absorber task. RULED OUT: direct T-to-S wire or independent inverse primitive is mathematically necessary in this construction; the stock two-sign or fixed unread-face library suffices to produce exact W by finitely many such operations; exact code agreement implies equal full-space gates. NOT_DERIVED: native invocation of either joint range rotation or coherent signs, actual retention/access, first physical control, law beyond standard QIT. No independent external review.

**Verification:** five inherited writer strengths, exact original scalar and complementary sector geometry, original Kato metric and its inverse square root, inversion by both old signs and target anchor sign, full-space unitary controls including forward-only word, fifteen exact source-column tests with no new read and explicit wrong-order/omitted-restoration/off-code countercontrols. 230,589 numerical comparisons PASS in the local candidate; full candidate replay 7,851,774 assertions PASS, maximum residual 1.7694179454963432e−14. Exact finite-word impossibility has a separate algebraic proof.


## §122. Existing overlap fixes a two-phase coherent transport; its orientation need not be selected

2027-01-01 UTC | Independent continuation, local matrix proof and replay; **not independently reviewed**. No native invocation claimed.

**Question.** In §121 the direct rotation W was an exact way to recover the earlier source operand on the old pointer and pass it through the original receiver interface. Its matrix is derived, but the physical coherent transport is missing. Can that particular transport be replaced, on the actual occupied writer code, by the old kind of projector-phase operation without furnishing an independently chosen phase angle or phase orientation?

**Source binding.** The writer and its intact and scalar range projections are the same as §121. Re-inspected [PR342 intact record](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), blob 86e598cea1aa66946fcd89c6b00979f66f732866; [original paired writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9; [old direct rotation](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/subspace_holonomy.py), blob b98ed71c7faa01a501c6de62b269d4b5ff2645c5; [the original receiver rotations](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py). The original phase experiment in paired.py applies I+(phase−1)G for phases 1,i,−1,−i to its exchange line G. It does not already supply arbitrary phases on both A and Pi. The unchanged [atomic face helper](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, returns positive contractions and complementary Kraus operators, not coherent phase rotations. This distinction is retained in the ledger below.

### Two equal source-defined phases are necessary and sufficient for this two-call class

Use the same B,C,p,q of §121: V=sqrt(p)B+sqrt(q)C, A=BB†, Pi=VV†, B†C=0, p+q=1. For a unit complex number a, write S_P(a)=I+(a−1)P. This is the mathematical coherent phase about projection P, not the unread face. We seek S_Pi(b) S_A(a) V with zero C component, allowing distinct unit phases a,b.

In the existing (B,C) coordinates the resulting coefficients are

    B: sqrt(p)[a+(b−1)(p a+q)],
    C: sqrt(q)[1+(b−1)(p a+q)].

For every nonzero writer strength considered (q>0), C vanishes iff b=1−1/m, where m=p a+q is nonzero. The second operation is unitary iff |m−1|=|m|, equivalently Re(m)=1/2. Thus

    Re(a)=1−1/(2p),   p a²+(1−2p)a+p=0.

For p>=1/4, there is a solution on the unit circle. For 1/4<p<1 there are exactly two conjugate roots. Substitution gives b=a because (a−1)m=−1. All the inherited nonzero qutrit writer strengths 0<eta<=1 have p>=1/3, so this exact solution exists throughout that family. It is the *same phase* on both original ranges, uniquely determined up to conjugation by the original overlap. On the original code

    L_a = S_Pi(a) S_A(a),    L_a V = alpha_a B,
    alpha_a = sqrt(p)(a−1), |alpha_a|=1.

There is no new source-dependent phase or external label. Neither one phase about A nor one about Pi can attain this mapping: the C component has unchanged norm sqrt(q), and the reverse order of the two phases also leaves that norm unchanged because V starts in Pi. For q>0 two calls is therefore the minimum within this exact coherent two-projection phase library when arbitrary unit phases are admitted. Opposite roots in the two calls of one transport do not work in the present p>1/4 range; the same root must apply within that transport. This is a necessary matching condition, not yet a physical mechanism that matches it.

### No phase-orientation selection is needed for the occupied original source task

The branch ambiguity in the equation does not introduce an independent direction-selection requirement for the desired full-code settlement. Let a and c be *independent* choices of the two admissible roots. After extending to T,P,S as in §121, use

    G_(a,c) = L_c† U L_a.

For every d in the original three-column source

    G_(a,c)(|psi_d> tensor n_d)
         = alpha_a conj(alpha_c) |psi_d> tensor z.

The scalar factor is the same for every d. Thus all four combinations, including opposite choices at the outward and return stages, implement exactly the same density-operator channel on the entire occupied source and any entangled extension of that input. The common phase also drops out of every cross-column operator |psi_d,n_d><psi_e,n_e|. Even a classical mixture of the four valid choices gives that same channel on the occupied source. No orientation-selection or matching of the outward and return roots is necessary. For the source after actual U, compose this with U†, which is the same old Z U Z identity of §121. The output is exact using only the original T,P range phase and P,S receiver interfaces, conditionally; arbitrary off-code inputs or controlled superpositions between different full-space implementations are not covered. The two operations within an individual transport still need to use the same root.

This removes a numerical-angle and orientation choice from the *conditional mathematics* without introducing a different record or source-specific calibrated parameter. It does not show why the system invokes phases, their order, the matching condition per pair or the coherent return in the first place.

### Stock primitive audit: the specified phase is not an old fixed gate

At p=8/9 the two roots are a=(7±3i sqrt(23))/16. The angle follows from the overlap, but the exact phase primitive is not found in the original phase menu. More sharply, the stock fixed gates in the restricted library consisting of the two range phase gates at phases ±1,±i, the original anchor sign, the stock source-coordinate signs and the original real receiver rotations have entries in K=Q(i,sqrt(2),sqrt(3)) in the original vectorized coordinates. The stock scalar A, intact Pi, source axes and the two old U blocks have entries in that field (h=sqrt(6)/12, b=7sqrt(6)/36). Products of these finitely many matrices stay in K. Since the real subfield is Q(sqrt(2),sqrt(3)), its only quadratic subfields are Q(sqrt(2)), Q(sqrt(3)), Q(sqrt(6)). Hence sqrt(23) is not in K and neither derived a is in K.

For either P=A or Pi choose a nonzero vector in its range and one in its orthogonal complement with K coordinates (these exist by linear algebra over K; both ranks are proper). If a K-matrix were a global-phase multiple of S_P(a), its action on those two vectors would imply, by taking any nonzero component ratio, that both the common phase and its product with a lie in K, and hence a would belong to K. Contradiction. So not even up to overall phase can a finite word in that restricted stock fixed library produce either individual necessary matched phase gate exactly. This is an arithmetic boundary for those *individual phase gates*, not a no-go theorem for an exact full W or a different composite circuit from a broader inherited library. The composite target W itself has entries in K. Nor does the old phase test on the different exchange-line projector establish controllability of Pi or A.

There is a stronger exact obstruction for entire finite words in the two original range projectors at the four old phases, not just for each individual newly derived phase. Work on one (B,C) sector at stock p=8/9. All entries of A,Pi and the intact input column (2 sqrt(2)/3,1/3) lie in the ring R=Z[i,sqrt(2),1/3]. Define the reduction homomorphism R→F_2 by i→1, sqrt(2)→0 and 1/3→1; the defining square and inverse relations are satisfied (equivalently reduce modulo the ideal (1+i,sqrt(2))). Explicitly the two projectors reduce to diag(1,0) and diag(0,1); every phase a in {1,i,−1,−i} reduces to 1. Therefore every corresponding S_A(a) or S_Pi(a) reduces to the identity, and so does any finite word. The original intact column reduces to (0,1). Exact transfer to the scalar range would force its second component to vanish in R and hence in F_2, contradiction. The argument holds for arbitrary word length, either order, and arbitrary overall output phase. Thus adding the two old quarter-phase choices to the two-sign library still cannot implement the exact range transport. This stronger obstruction does not include arbitrary other source-coordinate or receiver operations; those may move outside the common B,C sectors. It precisely identifies a missing coherent phase resource even after admitting all four archived phase values on the two original projectors.

**Extension to every finite root-of-unity phase menu.** The same obstruction works without limiting the phases to four values. For any proposed finite word, take a number field containing sqrt(2), i, and all roots of unity occurring in the word. In its ring of algebraic integers with 3 inverted take a prime ideal over 2, which survives localization because 3 is odd. In the residue field, sqrt(2)=0, 3=1, A and Pi are the complementary diagonal projections just used, and the intact input column reduces to (0,1). Every chosen root of unity is a unit (its inverse is another power of the same root), so its residue is nonzero. Each phase gate is diagonal and invertible in the residue field. The column's second coordinate therefore stays nonzero for every finite word, precluding exact exposure irrespective of output phase. A finite classical mixture of such unitary words also cannot transfer the code to the scalar range deterministically: each component has positive occupation outside A and the mixture cannot cancel positive probability. This includes all finite menus of rational-angle coherent phase gates restricted to A and Pi. It does not cover postselection, phases with denominators at 2, approximations, or operations outside the two-sector algebra.

This two-phase conditional construction belongs to the broader established subject of phase-controlled quantum amplitude amplification; see Peter Høyer, [On Arbitrary Phases in Quantum Amplitude Amplification](https://arxiv.org/abs/quant-ph/0006031) (2000). The present contribution is the exact reduction for this specific inherited source/receiver construction, the independent outward-return choice invariance, and the stock finite root-of-unity word obstruction for those two source projections. No priority claim is made.

**Premise ledger:** DERIVED: complete necessary/sufficient two-call matching formula from original overlap; one-call and reversed-order obstruction; existence across entire inherited qutrit writer strength range; branch-independent channel on occupied original full source, including independently chosen conjugate outward and return phases; no extra direct record-to-S coupling; restricted fixed-gate arithmetic obstruction for individual phase gates and exact finite-word obstruction for every root-of-unity phase menu on the two original projectors. CONDITIONAL: coherent invocation of source-derived phases on both existing projections, matching within each transport, full custody of old writer output, actual receiver operation and required coherent restoration/ordering. SUPPLIED: the task of settling the original raw source against its old absorber anchor. RULED OUT: independent numerical phase choice, orientation selection across outward and return stages, or a separate token-S coupling is mathematically necessary in this particular construction; any finite word in the two original projectors using any root-of-unity phases suffices for exact source exposure. NOT_DERIVED: native access to the specifically derived phase gates, matching or invocation, or physical initiation. No claim of novelty beyond quantum information theory.

**Verification:** exact algebra above; five inherited writer strengths including stock and maximum; 20 independent outward/return root combinations across strengths, 60 full original source columns tested both before and after actual original U, unitary/range controls, opposite-root-in-pair, one-phase and reverse-order tests, 320 sampled first-phase checks of the exact unit-modulus compatibility condition. Standalone candidate: 52,592 checks PASS, max residual 3.1086244689504383e−15. Full local candidate replay: 7,904,366 assertions PASS; maximum residual 1.7694179454963432e−14. The finite-word arithmetic obstruction is proved separately above, not inferred from sampling.


## §123. The existing receiver improves conditional closure with fixed phases; exact settlement needs more than two receiver calls in this library

2027-01-01 UTC | Independent mathematical continuation; local matrix replay; not independently reviewed. Native source-to-physical-event bridge remains NOT_DERIVED.

**Question.** §122 proved that finite coherent root-of-unity phase words on the original scalar and intact ranges cannot exactly expose the full source. Does the actual original receiver rotation outside those two ranges overcome the obstruction, without supplying a continuously adjustable phase or a new record? We find a measurable improvement using the four old phase values, and an exact adverse boundary for all finite phase words with at most two original receiver calls.

**Source binding.** Re-read [PR367 original caller and transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6; [PR365 original loss-pair receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d; [PR348 anchor and event projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py), blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0. Same original writer, scalar/intact projections and phase type as §§121–122. PR367's original receiver uses the reduced pointer, not this new conditional full coherent sequence.

### Existing fixed phase type improves both anchor probability and full-code closure probability

Use the previous notation V=sqrt(p)B+sqrt(q)C, q=1−p=8 kappa/3, and the original vectorized writer

    psi_d = b sum_i |i,i,d> + h sum_j |d,j,j>,
    h=sqrt(kappa), b=[sqrt(3−8 kappa)−h]/3.

The scalar encoding B_d has only pointer coordinate d. For each other pointer j≠d, C_d has exactly one contribution |d,j,j> with coefficient h/sqrt(q). Both B_d and C_d lie in the original source-label sector H_d, spanned by the three diagonal token coordinates at pointer d and the two off-diagonal coordinates |d,j,j>, j≠d. The three sectors H_z,H_x,H_u are mutually orthogonal. A and Pi act within these sectors, as does the original receiver U=controlled(U_z,U_x,I) on P,S; the target-only anchor sign does likewise. No supplied label-selection operation is needed in the following construction.

Let L_a=S_Pi(a) S_A(a), with the *old fixed phase type* a in {1,i,−1,−i}. Let r_a be the squared coefficient of C in L_a V. The same exact expression as §122 gives, for equal phases a=exp(i phi),

    r_a=q |1+(a−1)(p a+q)|²
       =q [1−2p(1−cos(phi))]².

Each wrong pointer coordinate j≠d has squared weight w_a=kappa r_a/q=3r_a/8. The right pointer carries the complementary weight 1−2w_a. Apply the unchanged original U, then L_a† on the same old T,P space (the inverse uses the corresponding old opposite phases). Thus

    G_a=L_a† U L_a,

with identity extensions on S understood. No arbitrary numerical phase is needed for this partial calculation. Nor is a direct T-to-S wire, a fresh record or a selected outcome used. The implementation still **conditionally supplies** coherent phase calls on these particular two old projections, and their ordering and restoration.

The original target rays are n_z=(z+x)/sqrt(2), n_x=(z+x+u)/sqrt(3), n_u=z; by construction U_d n_d=z. The probability of the old target anchor z after the operation on original source column psi_d tensor n_d is

    P_d=1−w_a m_d,   (m_z,m_x,m_u)=(5/6,1,7/6).

This follows by summing the squared target components for each wrong pointer coordinate. L_a† does not change that target marginal. More importantly, the simultaneous amplitude to the *full original writer code* and the original anchor, namely <psi_d,z|G_a|psi_d,n_d>, is real and exactly

    g_d=1−w_a l_d,
    l_z=2−sqrt(2/3)−1/sqrt(2),
    l_x=2−sqrt(2/3)−1/sqrt(3),
    l_u=2−1/sqrt(2)−1/sqrt(3).

Indeed compressing U between the identical L_a psi_d states averages its three blocks with their actual pointer weights. The final code and anchor joint projector is Pi tensor |z><z|, a diagnostic product of existing projections. Because the original label sectors are preserved, there are no off-diagonal label transfers in this projection, and the raw x/u cross term is multiplied by g_x g_u. The whole output is a unitary image of the input and retains its global quantum information; conditioning on the diagnostic projection is *not* enacted.

For the actual original PR365 x/u raw covariance, weights 9/14,5/14 and cross coefficient −sqrt(12)/14, the anchor probability is therefore 1−89 r_a/224, and the probability of the full code and anchor together is (9 g_x²+5 g_u²)/14. At stock p=8/9, q=1/9:

| Equal phases on A then Pi | Residual non-scalar weight r_a | Old S anchor | Full old code and anchor | Raw cross-amplitude factor within that diagnostic |
|---|---:|---:|---:|---:|
| Identity / original U only | 1/9 | 95.5853% | 94.6959% | 0.9456823 |
| +i or −i | 49/729 | 97.3294% | 96.7740% | 0.9669612 |
| −1 | 529/729 | 71.1683% | 67.9877% | 0.6724581 |

The fixed quarter-phase candidate thus improves the actual old joint code-plus-anchor probability by approximately 2.0781 percentage points, and the old target anchor by approximately 1.7441 points, without a fresh receiver or continuously tunable phase. It also improves the retained projected cross amplitude. It does not restore the complete occupied old code exactly; the full output remains coherent and includes residual components outside that diagnostic. The two fixed sign operations alone in this equal two-call ordering actually make the result worse. This is an exact model-specific partial construction, not an observation that the old caller executes it.

### Adverse control: no finite root-of-unity phase sequence with only one old receiver call achieves exact closure

The gate library for this obstruction is arbitrary finite words of S_A(a), S_Pi(a) with root-of-unity phases; the actual U or U†; and the original S anchor sign Z=I−2|z><z| on S. The sign Z commutes with both range phase gates and conjugates U to U†. Move all such signs to the end, changing the orientation of receiver calls as appropriate. The final sign is harmless for an exact z target (a common scalar), and the source rays and gates are otherwise unchanged. Count each U or U† as one primitive receiver call; no new powered gate is provided for free.

A zero-call word cannot turn n_x into z. For exactly one U or U†, any prior phase word puts each intact input into a B+C combination aB_d+cC_d, with the same coefficients across labels. §122's finite root-of-unity obstruction at stock p=8/9 ensures c≠0. On the x source, the wrong pointer u is present with nonzero amplitude c h/sqrt(q) and its receiver block is identity. Its target ray therefore remains n_x, not z, irrespective of receiver orientation. Subsequent T,P-only phase words cannot change the marginal of S. In fact the missing anchor probability in this column is at least (2/3)(kappa/q)|c|²=|c|²/4, even for inverse orientation. Thus one receiver call cannot yield the exact requested complete settlement.

### Two calls fail as well, from a target-valued witness untouched by any intervening range phases

For each d, let j,k be the two pointer labels different from d, in increasing order, and define the normalized original joint coordinate difference

    D_d=(|d,j,j>−|d,k,k>)/sqrt(2).

Both A and Pi annihilate D_d, because its vectors have off-diagonal token coordinates with equal source coefficients. In particular, for *every* coherent phase about A or Pi, D_d is fixed, not just its expectation. With S included, contraction by <D_d| tensor I_S gives a target-valued vector that is unchanged by any word of the intervening range phases.

Consider any two-call word, normalized as above to

    F_2 U^tau F_1 U^sigma F_0,

where sigma,tau are independently ±1, and each F_i is any finite word of the allowed source range phases. Suppose it maps the original source column to the required old code and anchor, allowing even a column-dependent final phase for the sake of the obstruction.

Immediately before the first receiver, the T,P code is aB_d+cC_d. Immediately after the second receiver and before F_2 it would need to be a'B_d+c'C_d tensor z, with a possible overall phase absorbed in a',c'. Since F_0 and F_2† are finite root-of-unity words at stock p=8/9, both c and c' are nonzero by §122. Apply the D_d contraction to the state after the first receiver and to the state obtained by undoing the second receiver from its required output. The B_d part contributes zero; the C_d contractions give respectively

    h c/sqrt(2q) [U_j^sigma n_d − U_k^sigma n_d],
    h c'/sqrt(2q) [U_j^(−tau) z − U_k^(−tau) z].

These two target vectors must be equal, because the only intervening F_1 fixes the witness. The condition does not depend on the number or choice of phase calls in F_1. In particular the bracket vectors must be complex-collinear for any exact solution, even if c and c' have different complex phases.

Write s=1/sqrt(2), t=1/sqrt(3). The actual two original real rotations of §121 imply:

* If sigma=tau, use d=u, j=z,k=x. Then n_u=z. The bracket vectors in target coordinates are (s−t,−sigma(s−t),sigma t) and (s−t,+sigma(s−t),−sigma t). Their first-two-coordinate determinant is 2 sigma (s−t)²≠0.
* If sigma=−tau, use d=x, j=z,k=u. The first bracket is t(2s−1,−1,0) for sigma=+1 and t(−1,2s−1,0) for sigma=−1. The second bracket is (s−1,−sigma s,0). In either orientation their first-two-coordinate determinant is −2t(1−s)≠0.

A nonzero real two-coordinate determinant also excludes complex-collinearity. In every possible pair of orientations, at least one of the actual two occupied source labels x or u has an incompatible witness; equality would force c=c'=0, contradicting the finite phase-word obstruction. This is independent of full-space code completion, and it requires neither a new source, arbitrary probe, nor a supplied measurement. The witness is a vector in the original coordinate space used for the proof, not a claimed physically available read.

The actual raw x/u state is positive definite on its two-dimensional associated column span (covariance determinant 33/196). The gates preserve the two mutually orthogonal source-label sectors. Consequently exact settlement of that raw state with its original encoded source in the common anchor subspace would force each occupied column individually to land in its corresponding old code-and-anchor ray. It cannot evade the obstruction by cancellation of mixed-state contributions, arbitrary relative source phase, or label mixing. No exact solution exists using this specified library with at most two receiver calls, even with arbitrarily many fixed root-of-unity range phases between them. A finite random mixture of such words cannot give deterministic exact settlement either, because the error outside the target subspace is nonnegative in each component.

**Boundary and next test.** This proof is not an all-gate or all-length impossibility. At least three invocations of the old receiver are necessary *if* restricted to this finite-word gate library and exact stock settlement is achievable. The proof does not establish that three suffice, and does not cover other two-system operations, arbitrary phases on either projector, selected branch repair, or a new receiver coupling. The quarter-phase result gives a concrete partial improvement using the inherited fixed phase *type* rather than a newly adjustable phase. The physical question stays sharply separated: no rule has yet been found requiring access to, or execution of, even this simpler coherent fixed-phase composition. Next investigate the witness constraints with additional original receiver recontacts or an actual inherited operation outside this algebra, rather than optimizing a supplied new phase or selecting outcomes.

**Premise ledger:** DERIVED: exact pointer leakage and original joint target amplitudes from one unchanged old receiver bracketed by fixed range phases; positive improvement on actual raw x/u covariance and projected cross-amplitude; label-sector preservation; target-valued dark witness lying outside both old ranges; stock no-go for any finite root-of-unity phase word with zero, one or two original receiver calls including anchor sign conjugations. CONDITIONAL: coherent custody/access of the old intact writer and scalar projection, invocation of the old phase type on those actual projections, U and its order, same original absorber task. RULED OUT: exact settlement using at most two original receiver calls in this restricted library (not all possible inherited operations). NOT_DERIVED: native access, obligatory coherent phase execution, physical initiation or law beyond the model. No independent review.

**Verification:** actual original three-column writer and original receiver matrices; five writer strengths, four fixed phase values, 60 original source-column checks of target anchor, full-code amplitude, cross-label exclusion and normalization, 40 dark-witness invariance controls and 20 exact orientation determinant controls. Standalone candidate 19,042 numerical comparisons PASS, max residual 2.3592239273284576e−15. Formal arbitrary-word argument and arithmetic stock condition are exact, not a finite enumeration. Full local candidate replay 7,923,408 assertions PASS; maximum residual 1.7694179454963432e−14.


## §124. Exact three-receiver-call obstruction, unattained one-call supremum, and the original receiver's remaining blindness

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. This section uses the same original source and fixed coherent phase type as §§121–123, not a new physical interaction. Native invocation still NOT_DERIVED.

**Question.** Does a third unchanged receiver call remove §123's exact dark-witness obstruction? If not, is the obstruction a substantial error floor, or an exact structural restriction that would be missed by a high numerical success probability? Also: would further anchor-settlement optimization even make the original cross-source distinction accessible at the old target?

**Source binding.** Original [PR367 receiver matrices and modular certification](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6, original [PR365 raw loss-pair receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d; original PR342/358 writer, scalar and intact projection pins in §122. The exact stock coordinate convention and receiver normal z remain unchanged. The original caller has not been shown to invoke the new bracketed coherent phase sequences.

### Two dark witnesses exist inside each original source-label sector

As in §123, B_d occupies the original diagonal token coordinates at P=d and C_d is the orthogonal non-scalar part of the intact writer. Let C_diag,d be its component with P=d and C_off,d its complementary component at the two wrong pointer labels j,k. Directly from the existing writer coefficients, their squared norms are 1/4 and 3/4 for every nonzero writer strength; the latter is divided into two equal wrong-pointer weights 3/8. Let E_d be the orthogonal projection onto the original source-label sector H_d of §123. Both ranges and all allowed transport operations preserve these sectors.

The first witness D_d of §123 and a second, unnormalized witness D'_d are

    D_d  = (|d,j,j>−|d,k,k>)/sqrt(2),
    D'_d = 3 C_diag,d − C_off,d.

They are orthogonal (the wrong coordinates have equal C coefficients), D'_d has squared norm 3, and both are perpendicular to B_d and C_d. Therefore A and Pi annihilate both witnesses. Every coherent phase word about either original projector fixes them exactly. The second witness is not another source degree, nor a new enacted measurement; it is a direction within the original code's complement.

For any vector-valued target ray n and existing receiver orientation e=±1 (and also e=0,±2 in products), contracting the action of U^e against either witness yields, on C_d tensor n, a common nonzero factor times

    S_(omega)(e) n = sum_p omega_p U_p^e n,

where omega=(0,+1,−1) in the order (d,j,k) for D_d, and omega=(2,−1,−1) for D'_d. The respective common factors are h/sqrt(2q) and 3/8. The same contraction on B_d tensor n is zero. Both statements hold on any target input vector n, not just the original target ray. Compression of U^e between the old B,C embeddings is block diagonal:

    B_d† U^e B_d=U_d^e,
    C_d† U^e C_d=M_d(e)=(1/4)U_d^e+(3/8)(U_j^e+U_k^e),
    B_d† U^e C_d=C_d† U^e B_d=0.

Here each scalar embedding in these formulas is implicitly tensored with I_S. Orthogonality of the B and C diagonal components proves the cross terms vanish; they have the same pointer coordinate wherever B is supported. These identities allow an exact witness calculation even when a first receiver interaction creates target-entangled components outside the two-dimensional B,C sector.

### A finite-word three-call obstruction from eight exact rank certificates

As in §123, commute all S anchor signs to the end using Z U Z=U†, which merely modifies receiver orientations; a final Z contributes a common phase on an exact anchor. Any three-call word in the specified library has form

    F3 U^upsilon F2 U^tau F1 U^sigma F0,

with sigma,tau,upsilon independently ±1 and each F an arbitrary finite word in S_A,S_Pi with root-of-unity phases. Each F acts by the same two-dimensional unitary on the B,C coordinates of all three source labels and acts as identity on their common complement. It does not act on S. Put F0 psi_d=X B_d+Y C_d. By §122's exact stock obstruction, Y≠0. For F1 write its B,C matrix as f. After the first U and F1, the *addition* to the C block, compared with the state just before F1, is the target-valued vector

    alpha U_d^sigma n_d + beta M_d(sigma)n_d,
    alpha=X f_CB, beta=Y(f_CC−1).

The addition to the B block is invisible to either dark witness even after a subsequent U, by the identities above. F2 leaves the witnesses unchanged. If the final state equals the required original column and anchor, undo F3 and U^upsilon from that target. Its C coefficient before undoing U^upsilon is denoted gamma_d; allow independent target-column common phases and independent gamma_x,gamma_u to make this necessary test strictly weaker than the actual common range-word requirement. By §122, gamma_d cannot vanish for either occupied label. Equating the witnesses before F2 and after undoing the final receiver gives the following exact necessary target-vector equation, for both independent omega and both actual occupied labels d=x,u:

    Y S_omega(sigma+tau)n_d
      + alpha S_omega(tau) U_d^sigma n_d
      + beta S_omega(tau) M_d(sigma)n_d
      − gamma_d S_omega(−upsilon) z = 0.

This is a homogeneous linear system of 12 scalar target-coordinate equations in five complex unknowns (Y,alpha,beta,gamma_x,gamma_u), plus the underlying unitarity condition on f. No numerical selection of a viable phase word or bounded search length is involved in this condition.

For reproducibility, sort rows by labels x,u, then by witness D,D', then by target coordinate z,x,u, with zero-based indices. Order columns as the five unknowns above. The matrices lie in the stock ring generated by inverse sqrt(2), inverse sqrt(3) and rationals with denominators dividing powers of 2 and 3. Use exactly the original PR367 split prime 1009, reducing 1/sqrt(2) to 724 and 1/sqrt(3) to 386; their squared residues satisfy the respective defining equations. Both original receiver rotations remain orthogonal in this field. The verifier constructs the original reduced equations and calculates the following nonzero determinants of the displayed original minors (not numerical singular-value ranks):

| (sigma,tau,upsilon) | Columns | Rows | Determinant mod 1009 |
|---|---|---|---:|
| +,+,+ | 0,1,2,3,4 | 0,1,3,4,6 | 379 |
| +,+,− | 0,2,3,4 | 0,1,3,6 | 410 |
| +,−,+ | 2,3,4 | 0,1,6 | 238 |
| +,−,− | 1,2,3,4 | 0,1,3,6 | 654 |
| −,+,+ | 1,2,3,4 | 0,1,3,6 | 41 |
| −,+,− | 1,2,3,4 | 0,1,3,6 | 364 |
| −,−,+ | 0,1,2,3,4 | 0,1,3,4,6 | 73 |
| −,−,− | 0,1,2,3,4 | 0,1,3,4,6 | 961 |

A determinant nonzero after reduction implies the corresponding determinant in the original exact coefficient ring is nonzero. This certifies independence over the complex numbers as well. There is no inference of an upper rank bound from modular rank alone. In the smaller minors, the omitted columns have the following exact dependencies over the original field:

1. If sigma+tau=0, S_omega(0)=0 because the weights sum to zero; the Y column is identically zero.
2. If sigma=+1 and tau=−upsilon, then the original U_d n_d=z for both occupied labels, so the alpha column is exactly minus the sum of the two gamma columns.

The full five-column certificates force all unknowns zero. For (+,+,−), condition 2 combined with its nonzero minor forces Y=0, impossible. For (+,−,−), (−,+,+), (−,+,−), use condition 1 and the four-column minor: both gamma_d must be zero, impossible. The sole remaining (+,−,+) case has both exact dependencies. Its three-column minor implies beta=0 and gamma_x=gamma_u=alpha. But beta=Y(f_CC−1), and Y≠0; hence f_CC=1. The unitary row of F1 then has f_CB=0 and alpha=0, forcing both gamma_d=0, also impossible.

Thus **every** three-receiver-call orientation fails for the actual occupied source under any finite root-of-unity phase words on the two old projections, with arbitrary length and with the original anchor sign available. Together with §123 this gives a minimum of four original receiver calls *if* exact stock settlement can be accomplished in that restricted library. We do not prove four suffice, or rule out operations outside the library. Because the original raw x/u covariance is full rank on its two occupied columns and the labels remain in orthogonal sectors, a mixture cannot evade the exact obstruction by cancellation. The same positivity argument rules out a finite classical mixture of such imperfect words as deterministic exact settlement.

### No positive error floor at one call: exactness cannot be certified by a rounded success rate

The exact lower call-count restriction is not an accuracy floor. In the stock equal-angle range sectors of §121, the two old coherent sign reflections generate the rotation by twice theta, where theta/pi is irrational. Thus odd multiples of theta are dense modulo pi; old sign words can send the intact vector arbitrarily close to the scalar axis but not onto it in a finite word. Let r>0 be the squared non-scalar coefficient of such a word L on the old intact writer. The §123 amplitude and pointer-weight formulas depend on r alone for any unitary common two-sector L; bracket the unchanged receiver with L and L†. Then the joint code-and-anchor probability tends to 1 as r tends to 0, while exact restoration remains impossible with one receiver call. The norm distance squared in each occupied column to its exact target is 2(1−g_d), which tends uniformly to zero on the complete three-column source. Their label sectors are orthogonal. Hence the entire isometric action converges on the source code, including entangled extensions; this is not merely convergence of one weighted mixture. The supremum is 1 and is unattained by a finite word.

For a concrete mathematical adverse control, alternate phases on A and Pi in execution order, starting with A. Digit 1 denotes +i, 2 denotes −1, and 3 denotes −i. On normalized sector coordinates write the vector as (sqrt(p) f,sqrt(q) g). At stock p=8/9 start f=g=1. An A pulse of phase a sends f→af; a Pi pulse adds (a−1)(8f+g)/9 to both f and g. The ten-pulse outward word

    2123113212

gives exactly f=(3483+62534i)/59049, g=−7i/59049. Therefore r=q|g|²=49/31,381,059,609>0. L†UL uses 20 old range phase pulses and one original receiver call. Applied to the actual raw x/u source, the full-code-and-anchor diagnostic is 0.9999999992443949, or 99.9999999244%, **still not exact**. The explicit full-state squared errors of the three source columns are approximately 5.5790e−10, 7.0986e−10, 8.3796e−10. In particular the residual survives even though ordinary rounded percentages report 100%.

As an adverse verifier test (not a search for new physics), exact Gaussian-integer arithmetic enumerated all 66,430 reduced outward words of up to ten pulses for this particular one-receiver bracket objective. The reduction combines neighboring phases on the same projector, removes initial Pi as an overall phase on V, and omits final A since it does not change the C magnitude. Consequently it is enough to enumerate alternating words starting A and ending Pi, including empty, each nontrivial phase from the three old values. The count is 1+3²+3⁴+3⁶+3⁸+3¹⁰. The stated word and its conjugate 2321331232 tie for the minimum nonzero r in that bounded family. This is not a claim of minimal error over different circuits or multiple receiver calls. It shows why exact occupied-column constraints are needed, not better decimal rounding or an approximation competition.

### Important scientific boundary: exact anchor restoration would still not expose the raw phase at the original target

Every gate used above, even a source-derived non-discrete phase from §122, preserves the original source-label sector H_d of T,P. Any target-only gate or observation on S also preserves that label. For the old cross-source operator |psi_x,n_x><psi_u,n_u|, its output under any such word has T,P support from H_x to H_u. Since these are orthogonal, tracing out T,P gives zero identically. The original raw x/u joint state and its matched dephased version therefore give exactly the same S marginal at every depth in this library, with no requirement of successful restoration or any finite-call restriction. Any fixed mixture of these words with source-independent weights has the same property. This is the same physical-access distinction sharpened in §103: even exact geometric settlement or an arbitrarily high success score does not automatically provide receiver access to relative source phase. The information remains globally preserved in the coherent state, but the existing S-only read cannot access this distinction. The conclusion is about the actual old S read, not every possible receiver or pointer observable.

**Research impact.** The finite-word restriction is precise, but further optimizing the number or length of these chosen calls alone cannot resolve the more fundamental distinction. The next target is an actual inherited quantum operation or retained read that breaks the original source-label sector restriction without a supplied ray choice, newly designated receiver, external reference or selector. The original reduced caller's retained versus discarded records and its known existing weak-ray operations must be traced on their actual source, including unselected and matched quiet controls. Do not equate an attainable approximation, a conditional closure convention, or even an exact gate synthesis with an unavoidable physical event.

**Premise ledger:** DERIVED: two independent target-valued dark witnesses on actual source sectors, exact common-block receiver compressions; modular nonzero minors plus exact dependencies prove finite three-call stock obstruction in stated library; one-call supremum 1 but unattained, explicit exact nonzero near-perfect regression word and finite enumeration; S-only blindness to the actual cross-label raw phase at all depths of this label-preserving library. CONDITIONAL: supplied coherent access and invocation of the existing phase type on two source projections, original receiver and required ordering, same absorber task. RULED OUT: exact source settlement with ≤3 original U calls in this library; inferring exact settlement from rounded high scores or inferring physical access to the phase from exact anchor settlement alone. NOT_DERIVED: native action, sector-breaking operation, reader custody/access, physical initiation. No novelty or peer acceptance claim.

**Verification:** five inherited writer strengths; independent exact D and D' geometry, compressions on all target coordinate rays, 1,280 full complex actual-vector witness controls for all first/second orientations and fixed phase pairs, 8 explicit modular minors and exact column dependency checks, exact 66,430-word Gaussian-integer enumeration, full-matrix comparison of near-perfect but strictly nonexact actual source. Standalone candidate 10,894 numerical/exact checks PASS, max residual 2.2648549702353193e−14. Full local candidate replay: 7,934,302 assertions PASS, maximum residual 2.2648549702353193e−14.


## §125. Existing records can mirror old target events probabilistically, but better anchor settlement weakens alternative event access

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. The question is no longer how many chosen control calls approximate settlement. Instead, can the old retained relationship carry the action of an actual old sharp event on its original target, without adding a reference or selecting another receiver?

**Source binding.** The older balanced N1 sharp-mirror identity (§74) concerned a specific two-support coherent guard and the original [PR348 event normals and projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py), blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0. The present test uses the different actual full-rank x/u raw source of [PR365](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py) and its [PR367 original pointer-controlled receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), using the original intact PR342/358 writer from §121. The old Q0,Q1,Q2 are respectively the rank-one projectors onto z,n1,n2, with old complementary P0,P1,P2. No new source ray or sharp event is inserted. We ask for exact equality of *conditional amplitudes* on the actual two-column source, not equality of statistics alone.

### The old source determines a unique mirrored amplitude on its occupied record support

For one original receiver U, take L=I for the actual old unbracketed construction, or the already tested conditional range word L of §123. After U and optional L†, the source column for d has the exact Schmidt-matrix representation

    |Omega_d> = sum_p sqrt(w_(d,p)) |R_(d,p)> tensor v_(d,p),
    v_(d,p)=U_p n_d,
    w_(d,d)=1−2w, w_(d,p≠d)=w.

Here the three record basis vectors are the normalized nonzero pointer components of L psi_d, with the same L† restoration applied to them; no extra record is created. They are orthonormal because their original pointer coordinates were orthogonal and L† is unitary. The old label sectors remain orthogonal across d. For L=I the actual wrong-pointer weight is w=kappa. For a common two-sector range word, w=3r/8 as in §123, with r its non-scalar weight. The original receiver rays are not necessarily orthogonal; this expression is a coefficient-matrix representation, not an assumption that v_(d,p) already form an orthogonal Schmidt basis.

Let T_d be the 3 by 3 real matrix with p-th row sqrt(w_(d,p)) v_(d,p)^T in that normalized record basis and original S basis. Then rho_d=T_d†T_d is the actual reduced S state of that column,

    rho_d=(1−2w)|z><z| + w sum_(p≠d) |v_(d,p)><v_(d,p)|.

The convention for T_d is real because the phase of its normalized record vectors includes their amplitudes; the statement is covariant under a change of record basis. No physical relative phase is selected by this algebraic representation. The original rays give exactly

    det rho_x = (1−2w)w²/9,
    det rho_u = (1−2w)w²/6.

For every 0<w<1/2 both are full rank, and T_d is invertible. On the occupied record span, any operator B_(d,Q) that mirrors the *existing target event Q* on the complete original source column satisfies

    (B_(d,Q) tensor I)|Omega_d> = (I tensor Q)|Omega_d>,
    B_(d,Q) T_d = T_d Q^T,
    B_(d,Q)=T_d Q^T T_d^(-1).

It is unique there. Its complementary event action is I−B_(d,Q). On the complete two-column source, use the direct sum on the two orthogonal *existing* record sectors. This construction does not read the source label; it specifies the uniquely required restriction on each occupied source subspace. A common branch operator satisfying both restrictions also reproduces the cross-column amplitudes, not just the diagonal density contributions. The actual mixed raw covariance has full rank on these columns, so this tests coherent source retention rather than a chosen pure representative. We do not assume the direct-sum amplitude is an available physical gate.

### No nontrivial sharp mirror exists for the actual stock source, even if allowed to choose a common sharp Q

For any Hermitian projection Q, the forced mirror is idempotent, but is an **orthogonal** projection if and only if Q commutes with the original target reduced state rho_d (with transpose in general complex coordinates). Indeed self-adjointness of T_d Q^T T_d^(-1) is equivalent, after multiplication by T_d† and T_d, to Q^T commuting with T_d†T_d. In the actual real original coordinates that is [Q,rho_d]=0. A nonorthogonal idempotent is not a trace-nonincreasing branch unless appropriately scaled. This is the full-rank version of the bounded balanced-source calculation of §74.

At stock w=1/24, not only do all three old Q0,Q1,Q2 fail this joint sharpness criterion: the common commutant of rho_x and rho_u consists only of scalar matrices. This statement was tested by an exact nonzero determinant, not a numerical eigenvalue tolerance. Reduce the actual two density matrices at the same split prime 1009 used by original PR367 and §124 (1/sqrt(2)→724, 1/sqrt(3)→386). They reduce to

    rho_x = [[43,995,903],[995,995,995],[903,995,981]],
    rho_u = [[50,35,14],[35,974,995],[14,995,995]].

The commutation equations [X,rho_x]=[X,rho_u]=0 are linear. Subtract the scalar X_22 I so the bottom-right coordinate is zero; use the first eight row-major entries of X as columns. Stack the nine row-major equations for x then u, using X rho−rho X. The original minor of rows (1,0,2,3,5,4,10,11), zero-based and in that order, has determinant 504 mod 1009, nonzero. Thus their joint commutant has no nonscalar solution over the original coefficient ring's field or over the complex numbers. No nontrivial common sharp target event can be mirrored sharply on both complete old record supports at stock, even if one was permitted to choose a new Q. This is not a claim about every writer strength or unrelated source family.

### A precise probabilistic record-only mirror of both old outcomes is possible, but not deterministic

The old target event need not be replaced by an invented direction. For each old rank-one Q=|v><v|, the forced real mirror in the occupied support is rank one:

    B=a b^T, a=T_d v, b=T_d^(-T) v, b^T a=1.
    m_d=||B||² = <v|rho_d|v> <v|rho_d^(-1)|v> >= 1.

The two exact target outcome amplitudes are B and I−B. To implement *both* outcomes on the record with the original relative probabilities and original cross-column coherences, allow a single common scalar sqrt(s) multiplying both amplitudes for every occupied input. Then their combined effect is s K_d with

    K_d=B†B+(I−B)†(I−B).

In an orthonormal basis beginning with the range of B, its nontrivial two-dimensional block has B=[[1,beta],[0,0]], |beta|²=m_d−1, and there may be one orthogonal coordinate. Thus the eigenvalues of K_d are 1 and m_d±sqrt(m_d(m_d−1)). A trace-nonincreasing complete accepted operation exists precisely when s K_d<=I on all occupied supports. Hence the exact maximum common success probability of the two-outcome mirror is

    s_max = min_(d=x,u) [1/(m_d+sqrt(m_d(m_d−1)))]
          = min_(d=x,u) [1−sqrt(1−1/m_d)].

At that scale the positive remaining effect defines a failure Kraus operator sqrt(I−s K) on the occupied record support, if such an instrument is supplied. The accepted pair of operators is one direct sum on the two existing orthogonal record spaces, not a source-label-conditioned read or a separately supplied input ray. On every pure superposition (and any entangled extension) of the original source columns, both successful branches exactly equal the original target branch amplitudes up to one common scalar. Their total accepted probability is s, because the original two target branches have effects summing to I. This proves the sharp upper bound for a common undistorted two-amplitude mirror and constructs its mathematical attaining instrument. Allowing separate scale factors for each label/outcome, or reproducing only some probabilities, would be a different task. **The failure and physical instrument are conditional resources**, not asserted to occur in the original process.

The exact values can be calculated without a numerical inverse fit. Expand v=sum_p c_p v_(d,p) in the original three target rays; then <v|rho_d^(-1)|v>=sum_p c_p²/w_(d,p). Put s2=1/sqrt(2), s3=1/sqrt(3). In p-order (z,x,u) the original expansions are:

| Origin label | v=z | v=n1 | v=n2 |
|---|---|---|---|
| x | (0,1,0) | (−s2/s3,1,s2/s3) | (0,0,1) |
| u | (0,0,1) | (−1,0,2s2) | (0,−1,2s3) |

Writing P_d(v)=<v|rho_d|v>, the resulting pairs (P_d,m_d/P_d) are:

* Q0: x (1−w,1/(1−2w)); u (1−7w/6,1/(1−2w)).
* Q1: x (1/2,3/w+1/(1−2w)); u ((1−2w)/2,1/w+2/(1−2w)).
* Q2: x (1/3+(6+2sqrt(2))w/9,1/w); u (1/3−5w/9,1/w+4/[3(1−2w)]).

At the actual stock writer, m_x(Q0)=23/22, m_u(Q0)=137/132; m_x(Q1)=402/11, m_u(Q1)=12. This is exact arithmetic on the source-derived inverse, not an observer's fitted operation. The maximal common success follows from the formulas for the actual original U and the fixed-quarter partial settlement of §123:

| Same original target event | Original w=1/24 | Quarter-phase bracket w=49/1944 |
|---|---:|---:|
| Q0, P0 (anchor and complement) | 79.1486% | 83.9197% |
| Q1, P1 | 1.3776% | 0.8363% |
| Q2, P2 | 5.7316% | 3.5840% |

The worsening in the other source-derived event mirrors is not a new fitted tradeoff. As w→0 from positive values, the same original exact formulas give

    s_max(Q0) = 1−sqrt(w/(1−w)) → 1,
    s_max(Q1) ~ w/3 → 0,
    s_max(Q2) ~ 3w/2 → 0.

The first formula follows since x is the tighter anchor constraint. In Q1, the x inverse term dominates as 3/w with probability 1/2; in Q2 both leading products are 1/(3w). The common two-branch mirror probability tends to zero for the two alternative old event normals, even though the anchor restoration score from §123 tends to one. At exactly w=0 the target S is the pure anchor z for each label. Q1 or Q2 changes that ray to a nonparallel direction, and no record-only operation can reproduce the branch amplitude on S; the full-rank mirror formula no longer applies. Q0 becomes the trivial record identity branch. This boundary is not an assumed resource loss or external clock. It follows from the old target rays and state amplitudes.

**Scientific interpretation.** A relationship can carry the exact *conditional amplitude* needed to reproduce a known old event, but being able to calculate it is not the same as having an admissible deterministic physical operation. On the actual old source, improving settlement onto one geometric relation can reduce the ability of its existing record to reproduce other old relations. Information is globally preserved by the coherent bracket and the exact sharp source events remain mathematically defined, yet the usable mirror of the alternatives becomes vanishingly unlikely. This is a concrete distinction between preservation, geometrical alignment and consequential accessibility. This construction does not claim old S reads can themselves see the raw x/u relative phase: §124's source-label sector proof still applies to these label-preserving operations. Nor is a conditional accepted mirror a proof of native initiation.

**Premise ledger:** DERIVED: exact source-bound unique mirror of each original target event on current occupied record support; full-rank post-U geometry; necessary/sufficient sharpness condition; modular proof of trivial common commutant at stock, matching exact bound for probabilistic common two-outcome mirror; exact inverse coefficients and tradeoff in the old restoration limit. CONDITIONAL: original full writer custody and U, optional original fixed-phase bracket, access to coherent occupied record, physically invoking the constructed scaled amplitudes and complement, original event task. RULED OUT: deterministic, nontrivial common sharp mirror on the stock x/u source for undistorted amplitude equality; greater anchor settlement necessarily improves alternative event accessibility. NOT_DERIVED: existence of a native caller for the mirror instrument, failure routing, physically compelled event, source-phase access at S, fundamental physical law. No independent review.

**Verification:** exact source-ray decompositions and Schmidt determinant identities, five inherited strength values, original/quarter/small-residual cases, 90 actual amplitude-mirror controls for original Q0/Q1/Q2 and complements plus oblique norm and complete instrument spectral invariants, stock and small-leakage controls, exact modular common commutant determinant. Standalone candidate 3,344 numerical and exact checks PASS (maximum near-check residual 2.842170943040401e−14; the oblique determinant diagnostic separately uses relative tolerance 1e−6 because direct determinant subtraction is ill-conditioned). Full local candidate replay 7,937,646 assertions PASS, maximum residual 2.842170943040401e−14.
