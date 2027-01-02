
# Retained relational consequentiality — continuation (§126 onward)

This is the continuation of the independent mathematical paper [§§1–125](README.md). It uses the same source-bound premise ledger, branch, [verification program](verify.js), and [historical connection map](HISTORICAL_CONNECTIONS.md). Separate from adopted R29 and its independent review; no adoption or external review is implied.

## §126. One bit of the original receiver's outcome is sufficient to prevent a precise cancellation of retained phase

2027-01-01 UTC | Independent mathematical continuation, not independently reviewed. The primitive question is whether an actual original outcome retains an informational distinction that later access can use, without introducing a new event, a separately prepared phase reference, noise, or physical time. We return to the original old receiver rather than designing another restoration circuit.

**Source binding.** The original [PR365 receiver instrument](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d, defines exactly five stopped closure legs and verifies their completeness. The original [PR367 repeated writer and controlled target transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6, uses the same original U rotations. Reuse the original intact PR342/358 writer (pins and definitions §§117–123), original raw x/u covariance (9/14, 5/14, off-diagonal gamma=−sqrt(12)/14), and original target rays n_x=n2=(z+x+u)/sqrt(3), n_u=z. That old caller computes the reduced target and its original outcomes after dropping the freshly written record. We test the complete old writer state without discarding that record, retaining the original outcome as a classical information resource. No new target leg, selected initial weak ray, new record-bearing system or a changed U is needed in the mathematical construction. Physical full-token custody and simultaneous access to the receiver outcome remain conditional.

### Exact cancellation comes from two original complementary outcomes

Let kappa be the original weak-writer strength parameter, h=sqrt(kappa), b=[sqrt(3−8 kappa)−h]/3, and lambda=1−3 kappa. In the vectorized token coordinates t_(d,p)=h|d,p>+b delta_(d,p) sum_j |j,j>, the actual column after U is

    |Omega_d> = sum_p t_(d,p) tensor |p> tensor U_p n_d.

The diagonal token vector D_d=t_(d,d) has squared norm 1−2 kappa and <D_x|D_u>=lambda. For the original five target legs

    K0=I−P0,
    K1=(I−P1)P0,
    K2=(I−P2)P1P0,
    K3=(I−P0)P2 P1 P0,
    K4=P0 P2 P1 P0,

write E_l=K_l†K_l. These are the exact original receiver effects; sum_l E_l=I. In particular K3 and K4 differ only in the final pair of complementary old P0 outcomes after the same original surviving product P2 P1 P0.

Consider the actual raw state and its label-dephased control with the same weights, same marginals of the original source labels and the same exact target instrument. Their difference is gamma |Omega_x><Omega_u|+h.c. The probability of each of the five S outcomes is identical for the two source states, because the T,P source-label sectors are orthogonal. The flag itself therefore contains no information distinguishing raw phase from dephased control. But conditioning the old token on its own associated S outcome may retain a difference that disappears when that outcome is ignored.

For each S outcome l and each existing pointer p define

    a_(l,p)=<U_p z| E_l |U_p n2>.

The original receiver matrices yield the following exact table, with s=1/sqrt(2), t=1/sqrt(3):

| Old leg | p=z | p=x | p=u |
|---|---:|---:|---:|
| K0 | t | t | t |
| K1 | 0 | 0 | 0 |
| K2 | 0 | 0 | 0 |
| K3 | −st/6 | 0 | 0 |
| K4 | +st/6 | 0 | 0 |

For example, on p=z the original U_z sends n2→(sqrt(2)t,0,t) and z→(s,−s,0), and the two final effects have opposite x/u cross coefficients ±1/6. On the other pointer coordinates, either the x-source or u-source target ray is already z, so both complementary legs contribute zero. Without the original U, the old target z remains in the anchor for the u-source on every pointer coordinate: K1–K4 have no cross-source amplitude at all. This omitted-call adverse control isolates the actual original U and receiver relation, rather than attributing gain to a newly introduced flag.

Tracing out the current pointer and S gives the following unnormalized token-state difference on old outcome l:

    Delta_l=gamma [a_(l,z) kappa |x,z><u,z|
                 +a_(l,x) h |D_x><u,x|
                 +a_(l,u) h |x,u><D_u|] + h.c.

The old five outcomes are all retained, with their original probabilities. We do not select a successful branch or introduce a new outcome. The first term is on an orthogonal two-coordinate token block. The last two form a bipartite block between the diagonal-token span and two distinct off-diagonal token coordinates. The squared nuclear norm of the latter cross block is obtained from its two-by-two Gram matrix. Hence for any real a=(a_z,a_x,a_u) the exact subnormalized trace-distance contribution is

    D(a)=|gamma| { kappa |a_z| +
        h sqrt[(1−2 kappa)(a_x²+a_u²)
               +2|a_x a_u| sqrt(kappa(2−5 kappa))] }.

The identity uses (1−2 kappa)²−lambda²=kappa(2−5 kappa). The same distance formula holds if the common raw off-diagonal difference is complex, since its phase is removable inside the respective Hermitian bipartite blocks. This is a statement about the distinguishability of the retained mathematical states, not an assumed physically calibrated Helstrom measurement.

The exact table implies

    Delta_0 = Delta_unflagged,
    Delta_1 = Delta_2 = 0,
    Delta_3 = −Delta_4,
    D(Delta_3)=D(Delta_4)=delta=|gamma| kappa st/6.

In the last line D means one half the trace norm of the displayed state difference. Summing the five outcome differences before reading the old token gives exactly Delta_unflagged, with the last two signs cancelling. In contrast, when the actual S outcome and retained token are jointly accessible as a classical-quantum record, the blocks are orthogonal in the classical label and their distances add. No new phase source or different target instrument is needed for the conditional state calculation. At stock kappa=1/24,

    D_token,unflagged = (2+sqrt(43))/168 = 0.05093713407322621,
    D_token,flagged   = D_token,unflagged + sqrt(2)/1008
                     = 0.05234012371843762.

The exact gain is sqrt(2)/1008 ≈0.001402989645, about 2.754% relative. The high weight of anchor K0 does not imply the other original outcomes are redundant for subsequent informational access.

For reference, the stock complete outcome probabilities and unnormalized contributions are:

| Native outcome | Probability (raw and dephased alike) | Token trace-distance contribution |
|---|---:|---:|
| 0 | 0.9558531746 | 0.05093713407 |
| 1 | 0.01066468254 | 0 |
| 2 | 0.00760582011 | 0 |
| 3 | 0.01249724427 | 0.00070149482 |
| 4 | 0.01337907848 | 0.00070149482 |

The conditional token trace distances for outcomes 3 and 4, if separately normalized, are about 0.05613196 and 0.05243222. We use the weighted unnormalized values for the actual total, not the conditional numbers misinterpreted as unconditional gains.

### One particular distinction in the old outcome alphabet is necessary and sufficient

It is not necessary to retain the entire five-valued outcome. The piece in the token's two-coordinate block |x,z>,|u,z> has signed real weight proportional to t in outcome 0, −st/6 in outcome 3, and +st/6 in outcome 4. The other token block receives contributions only from outcome 0. Thus the gain from the joint flag can be studied exactly under arbitrary classical coarse graining of the outcomes.

For any source-independent stochastic association of old outcome l to a recorded flag f, with probability W_(f|l), the added classical record carries no extra phase by itself. On its f block the two-coordinate contribution has signed weight

    c_f = t W_(f|0) − (st/6) W_(f|3) + (st/6) W_(f|4).

The rest of the token trace norm simply adds to its same total from the anchor block. Hence full flagged distance is attained exactly when the support of W_(f|3) is disjoint from the supports of W_(f|0) and W_(f|4); otherwise opposite contributions share a block and cancel in the triangle inequality. Outcomes 1 and 2 have zero difference and are immaterial to this criterion.

In particular a single binary distinction, **whether the original receiver outcome was K3**, is sufficient. It retains the complete additional phase distinguishability while merging all other original outcomes. This flag is a coarse description of an already defined old complementary event, not a new observation inserted into the source or a selected outcome: both binary alternatives are kept. It is minimal in the sense that a trivial one-valued flag cannot carry the gain. All 32 binary deterministic maps of the five original outcomes were tested: exactly eight (including binary relabelings and arbitrary assignments of the two zero-difference outcomes) retain the complete gain. Every other binary deterministic map returns exactly the unflagged token distance because both stronger positive terms and the smaller negative contribution are merged in at least one group.

If the entire receiver outcome is replaced by an independent label of the same marginal distribution, all gains disappear; the recorded state is the ordinary unflagged token tensored with an uncorrelated classical distribution. The issue is physical same-occurrence association, not how many unrelated bits are present or whether a marginal outcome distribution looks right.

### Important adverse controls and scientific boundary

* With the original U omitted, old S outcomes 1–4 carry no original cross-phase difference; outcome 0 alone has the base token distance. No flag-based increment arises from the original target instrument without its actual preceding transport.
* On the existing current pointer P alone, the cross-source term arises from shared diagonal token coordinates with current P=x and u. Both actual old U-conditioned target rays are z, so the original K0 outcome contains all of that phase distinction, and the other four outcomes carry zero pointer difference. The pointer phase distance is exactly |gamma| lambda (stock sqrt(3)/8) both with and without the complete receiver flag. Thus the increment is specific to the existing old token, not an arbitrary receiver's universal memory improvement.
* An S-only read or the classical flag alone remains phase-blind, as §124 proved. The original source sector restriction is not bypassed by the flag. The new result is that the same-occurrence **relationship of the old flag and old token** retains a larger distinguishability than the token alone. Physical coherent token access and a phase-sensitive read that uses this flag, with an actually justified common source/reference and delivery to an existing consumer, remain unearned. The trace-norm formula presumes mathematical access to these retained states; no new measurement or new readout coupling has been implemented.

This is a source-specific answer to what can be selectively retained: the old event mathematics determines which single outcome distinction prevents an exact loss of accessible contrast under outcome coarsening. It does not assume that the system retains that bit because it is useful, nor assert that an agent or universe optimizes this trace distance. The original complete instrument generates the outcome distinction; whether a native existing record *must* keep it or make it consequential is the next primitive question. An original pulse or conditional record operation that implements its use must be found, not supplied.

**Premise ledger:** DERIVED: exact five-leg outcome cross-amplitude table on actual original source; opposite phase contributions at two complementary original outcomes; exact token trace-norm formula and conditional classical-quantum gain; one particular binary information distinction is sufficient and minimal for full gain, exact condition for stochastic coarse labels; omitted-U and shuffled-label controls; no gain for old P alone or S-only. CONDITIONAL: full coherent custody of original token, old original U and receiver instrument access, retaining their same-occurrence outcome and token together, appropriate consumer access for trace-distance discrimination. No new event, input ray or outcome selection in this mathematical construction. RULED OUT: all original outcome labels can be discarded without loss of available token phase contrast; an unrelated label can restore the difference; flag alone, S-only or P-only read realizes that gain. NOT_DERIVED: actual native custody and outcome delivery, phase-sensitive original consumer, compulsory execution or first physical event. No independent review.

**Verification:** original exact effect matrices and all cross amplitudes; actual 81-dimensional source columns and old complete five-leg action at five inherited writer strengths; direct independent numerical symmetric eigensolver for token/pointer differences, exact block identities, all 160 binary-map controls, omitted-U, independent flag and unread controls. Standalone candidate 11,456 assertions PASS, maximum residual 4.440892098500626e−16. Full local candidate replay 7,949,102 assertions PASS, maximum residual 2.842170943040401e−14.


## §127. The original weak-ray outcome and original receiver outcome already express the retained phase in a joint probability law

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. A concrete step beyond §126's trace-distance diagnostic: a new phase-sensitive token measurement, extra coherent read, or chosen ray need not be supplied to calculate the joint classical outcome contrast. The distinction is already in the original weak-ray/target receiver outcome law when its existing outcome labels are retained. Whether these events and their joint record occur or are intrinsically kept remains open.

**Source binding.** Re-inspected the original [PR358 weak_ray.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65; [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9; and [actual PR365 receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d. The latter's compare() function applies the original weak-ray branch to the raw loss-pair pointer, computes its outcome density, normalizes the branch, applies the archived controlled receiver and computes all five subsequent target outcomes. Its product of original weak-ray density and conditional target-hit probability is the joint density examined here. The same file explicitly computes an unselected version using the intact writer and traces out its fresh record. The PR358 file checks the actual weak branch/paired-token identity and integrates the covariant ray instrument over Haar measure. Thus we are not adding a newly designed token measurement to realize the abstract trace norm. We are calculating the already defined old conditional probability law with complete outcome labels. Code-level evaluations do not establish a self-starting physical event or a native obligation to keep the outcome record.

### The old ray instrument realizes the needed token read exactly

For a unit ray q in the existing qutrit, the original weak-ray branch operator is

    K(q) = sqrt(1−eta) I + [sqrt(1+2 eta)−sqrt(1−eta)] |q><q|,
    K(q)† K(q) = (1−eta) I + 3 eta |q><q|.

Haar probability measure over q defines the complete old covariant outcome instrument. The recorded q is an outcome of this mathematical instrument, not a ray selected to maximize a new test. From the actual PR358 paired.py token definition, the original ray-record vector in the vectorized coordinate basis is

    v(q)=vec[(2 |q><q|−I/3)/sqrt(3)].

The vector is normalized; the original pair formula is 3 (|v(q)><v(q)| tensor I) V. In the vectorized record the corresponding effect density is F(q)=9 |v(q)><v(q)|. Its integral is I on the nine original token coordinates: the scalar component has squared weight 1/9 and the traceless complement has covariant Haar mean I/9 on each of its eight dimensions. The scalar-traceless cross average vanishes. This also follows directly from the rank-one Haar second moment, and was checked by the same type of simplex and relative-phase quadrature used in paired.py.

With the actual original writer entries V_(i,j,p),d=h delta_id delta_jp+b delta_ij delta_pd, contraction gives, in all source columns,

    3 (<v(q)| tensor I) V = K(q).

In particular the off-diagonal matrix entries are 2 sqrt(3) h q_p conj(q_d), with 2 sqrt(3) h=sqrt(1+2 eta)−sqrt(1−eta). The scalar term from h,b equals sqrt(1−eta). This is the source-binding of the old outcome instrument, not an alternative measurement invented from the desired contrast.

The original U acts on P,S and the original five receiver legs act on S. Both commute with the token-only q effect; contracting the old token before or after U gives the same joint density as applying the actual original K(q) to the raw pointer followed by U and the original receiver. Thus the joint density does **not** need an enacted post-U coherent token measurement or a new separately chosen phase-sensitive operation. In the old conditional caller the q branch is already evaluated before the receiver. Conditional direct joint densities calculated here are exactly those obtainable from the existing old q and receiver outcome law; a physical process issuing and retaining both outcomes is still a separate obligation.

### Complete joint outcome law has an exact phase-sensitive probability contrast

Use the previous actual raw x/u source pair, with diagonal weights 9/14 and 5/14 and cross coefficient gamma=−sqrt(3)/7. More generally the raw off-diagonal coefficient may be complex; compare to its label-dephased version with the same diagonal weights. Define

    R(q)=Re[gamma conj(q_x) q_u],    p_z=|q_z|²,
    s=1/sqrt(2), t=1/sqrt(3).

Let f_raw(q,l), f_deph(q,l) be the joint densities with respect to the original normalized Haar ray measure and the five original receiver labels. Their difference follows directly by applying the original weak K(q), the same original U, and K_l to each original raw column and taking the two cross amplitudes. Equivalently compute 9<v(q)|Delta_l|v(q)> from the source-bound §126 token-state differences. The exact result is

| Existing target outcome | f_raw(q,l)−f_deph(q,l) |
|---|---:|
| 0 | 6 eta t R(q) |
| 1 | 0 |
| 2 | 0 |
| 3 | −4 kappa s t p_z R(q) |
| 4 | +4 kappa s t p_z R(q) |

For outcome 0, the token difference is precisely the original unflagged difference (from §126), so the original weak effect supplies coefficient 6 eta and the original target ray overlap supplies t. For the two final complementary outcomes, the isolated |x,z><u,z| token block of §126 contracts against token(q): its two off-diagonal coordinates are 2q_x conj(q_z)/sqrt(3) and 2q_u conj(q_z)/sqrt(3), yielding exactly the p_z factor. The sign remains opposite between those two old events. All terms follow from the original K(q), U, K_l, and source; no new reference state, extra information bit, preferred q, or threshold was used.

Both complete joint densities normalize to one. Marginalizing q erases the signed difference at *every* S outcome, because Haar phases are uniform. Marginalizing the S outcome still leaves the weak-ray contrast 6 eta t R(q) but loses the opposite contributions to outcomes 3 and 4. Omitting the original U cancels those complementary-outcome cross amplitudes completely, even if q and receiver labels are kept. Thus the additional contrast is due to the actual archived receiver relationship, not the mathematical introduction of an extra readout.

### Exact measurable distinction from the full old outcome alphabet

The total variation distance of the two original probability laws is one half the integral of the absolute signed density difference. For the Haar qutrit ray, the squared amplitudes have Dirichlet(1,1,1) distribution and the relative phase is uniform. Therefore

    E_Haar |Re[gamma conj(q_x) q_u]| = |gamma|/6,
    E_Haar p_z |Re[gamma conj(q_x) q_u]| = |gamma|/24.

For example split the simplex using p_x=(1-p_z)v, p_u=(1-p_z)(1−v). The beta integral of sqrt(v(1−v)) is pi/8, the relative phase mean of absolute cosine is 2/pi, and the remaining p_z-weighted integrals are 2/3 and 1/6 respectively. These are exact analytic moments of the complete distribution; numerical quadrature is a control only.

Consequently

    TV(q only) = eta |gamma| t / 2,
    TV(q, old five outcomes) = eta |gamma| t / 2 + |gamma| kappa s t/6.

At stock eta=1/2, kappa=1/24, this gives

    TV(q only)=1/28=0.0357142857142857,
    TV(q, old outcomes)=1/28+sqrt(2)/2016=0.0364157805368914.

The exact increment sqrt(2)/2016 ≈ 0.000701494823 (1.964% relative) is one half of the abstract token-plus-flag trace-distance increment in §126: the original actual weak-ray outcome law realizes a nonzero, precisely calculable part of that available contrast without using an additional optimal token measurement. This is a consequence of the previous informational relationship in an existing conditional probability law, rather than only a property of an arbitrarily accessible state.

### The complete contrast survives as one derived binary distinction of the existing outcomes

As in §126, simply retaining whether l=3 occurred (both alternatives kept) is sufficient for the full joint probability gain. The other positive contributions (0 and 4) may be merged; zero contributions (1 and 2) are irrelevant. If l=3 is merged with either nonzero positive contribution, their signed density differences cancel by the triangle inequality. In particular 6 eta t is larger than 4 kappa s t p_z for the entire inherited eta>0 range, so the cancellation never reverses the anchor contribution. All 32 deterministic binary maps and representative p_z values were checked. This is an exact result for the given original weak-ray/receiver law rather than a different event measure.

For a fixed tested coherent source coefficient gamma, the sign of the joint density difference is determined entirely by

    sign(R(q)) times (−1 if l=3 else +1),

ignoring zero-difference outcomes. Thus the q phase-sign distinction and the existing receiver outcome bit can be aggregated as one binary decision bit that retains the full total variation of this **specified pair** of original probability laws. Its two probabilities differ by ±TV. The q amplitude magnitude and the full five-outcome label are not necessary for that comparison. This is ordinary deterministic coarse graining of already recorded variables; not a new quantum measurement, selected ray, or preferred outcome, and not a claim that the system computes the bit itself.

The physical phase-reference condition is essential: the sign of R(q) refers to the old q outcome coordinate and actual source coefficient in a common frame. A simultaneous coordinate rephasing of both transforms their phases reciprocally and leaves the formula invariant; the Haar integrated TV is independent of the magnitude-preserving phase choice for fixed alternatives. But if an unknown relative phase between record labeling and source is independently averaged, the signed densities average to zero. No phase-independent single binary sign decision can distinguish every possible unknown relative phase. Thus the complete mathematical q outcome law is present, but asserting actual receiver access to the aligned recorded ray, its paired target outcome, or an internally executed binary comparison would still supply a missing physical read/association. No native generation of q or initiation has been derived.

### Supplement to §125: no exceptional weight for a common sharp mirror; matching statistics is weaker than mirroring an event

This adverse boundary closes the remaining tuning loophole in §125 without replacing the above constructive outcome-law advance. In the same original one-receiver family write

    rho_x=Z+wX, rho_u=Z+wY,  Z=|z><z|,

with X,Y the original wrong-pointer ray projectors summed and less 2Z. A common nontrivial sharp projection on a three-dimensional target implies a shared eigenvector (use a rank-one range or a rank-one complement). Let the axial vector c(w) of the real skew commutator [rho_x,rho_u]/w be its entries (21,02,10), zero-based. c(w) is affine in w. If it is nonzero, the commutator kernel is the complex line spanned by c(w); if it is zero the following necessary equation holds trivially. Thus a common eigenvector necessarily gives c(w) cross (rho_x c(w))=0. Its constant coefficient vanishes: c(0) is perpendicular to z since the first-order commutators are with Z. Divide the first two components of the cross product by w for w≠0. They are polynomials of degree at most two in w.

At the old PR367 split prime 1009, 1/sqrt(2)→724, 1/sqrt(3)→386, the exact source matrices reduce to

    X=[[1008,673,483],[673,673,673],[483,673,337]],
    Y=[[167,840,336],[840,169,673],[336,673,673]].

The commutator axis reduces to c(w)=(0,862,842)+w(719,277,734). The two divided polynomials are 548w²+124w+372 and 399w²+206w+346 in this residue field; their 4×4 Sylvester determinant is 195 mod 1009, so the exact resultant in the original number field is nonzero. Consequently they have no common root, and there is no common nontrivial sharp mirror at **any** 0<w<1/2 in this original weight family. This includes all nonzero weights accessible by the previous one-receiver range brackets. It is not a no-go for different original receiver blocks, unequal source-specific weights or nonsharp mirrors. At w=0 the full-rank mirror condition changes, as §125 separately explains.

A different task would be to reproduce the original target's binary *probabilities alone* on occupied logical source x,u. A supplied record-only instrument diagonal on these two orthogonal existing sectors, with branch amplitudes sqrt(P_d) and sqrt(1−P_d), does reproduce those probabilities without changing the target. For every logical-ray-preserving realization of that statistical instrument the unconditional cross-phase retention is at most sqrt(P_x P_u)+sqrt((1−P_x)(1−P_u)) by Cauchy–Schwarz within each outcome; the diagonal amplitudes attain the bound. At stock for Q0,Q1,Q2 these factors are 0.99985994, 0.99913005, 0.99772022. Their near-unity does not imply that a sharp mirror or the real target post-event amplitudes have been transferred: reproducing statistics and reproducing the physical quantum branch are different tasks. Actual invocation of that sector read remains supplied.

**Premise ledger:** DERIVED: exact archived weak token outcome identity and joint probability law; all-outcome phase contrast, exact Haar total variation and half-the-abstract-gain increment; one receiver bit sufficient, specified q-sign/flag aggregation retains full contrast; omitted-Q/flag/receiver and physical-frame controls; all-weight mirror obstruction and outcome-only coherence bound. CONDITIONAL: actual old source preparation, original weak-ray outcome and original receiver calls, retaining both associated outcomes in common source frame and consumer access to them, computation of any coarse bit. No *new* quantum measurement or independently selected ray required in the calculated complete outcome law. RULED OUT: an additional arbitrary Helstrom read is mathematically necessary for some original phase probability contrast; forgetting either outcome retains the extra gain; a near-perfect statistical match establishes the true event mirror; exceptional nonzero common sharp mirror in unchanged weight family. NOT_DERIVED: original information itself requires invocation of the old events, physical q outcome/flag association, native aligned reader or first physical act. No independent review.

**Verification:** independently re-derived complete original PR358 token POVM resolution by exact-degree Haar quadrature and full 81D contraction identity on original source; five inherited strengths, original receiver legs and 25,600 complex phase-controlled old joint density comparisons, 960 deterministic coarse-map controls, density sign aggregation, exact moments with numerical integration checks, omitted-call and complete marginal controls, all-weight modular resultant and outcome-only coherence factors. Standalone candidate 84,233 assertions PASS, maximum residual 5.10702591327572e−15. Full local candidate replay 8,033,335 assertions PASS, maximum residual 2.842170943040401e−14.


## §128. An original retained quantum branch changes the next original receiver probabilities; its present-comparison bit is not a sufficient predictor

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. This is the same original raw source, weak-ray outcome and controlled receiver as §§126–127, followed by a second application of the actual old five-leg receiver to its own surviving target. No new target, independent preparation, quantum read, reset, or elapsed-time parameter is introduced. The repeated receiver itself is already in the original [PR365 receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py) (blob 288277a5e2e6e2054342d177aa748f68d029cc7d), first_hit_history(), which applies the same five legs repeatedly to the residual state after excluding the K2 hit. Here the resulting complete word probabilities retain outcomes rather than summing their labels. This is the conditional law of that original instrument, not a demonstration that it initiates or records its own execution.

### The actual survivor carries a distinction that can influence the next old receiver

Keep the notation of §127. Write D for the unnormalized dephased target density after the original q and archived U, T for the coherent-minus-dephased difference on that same target. They are obtained by tracing the original pointer: for a=K(q)x, b=K(q)u, v_p=U_p n2, w_p=U_p z,

    D = sum_p [(9/14)|a_p|² v_p v_p† + (5/14)|b_p|² w_p w_p†],
    T = sum_p [gamma a_p conj(b_p) v_p w_p† + adjoint].

For each old receiver outcome l let D_l=K_l D K_l†, T_l=K_l T K_l†. The first four K_l have rank one and fix the target ray respectively at z, n1, n2, z, regardless of input. Their surviving original source distinctions, if any, therefore affect only their weights, not the normalized next target. By contrast the original K4 on the active x,u plane is precisely

    M = [[1/2, -1/3], [0, 2/3]].

In K4, both p=x and p=u source cross terms vanish because one member reaches the eliminated anchor z. The surviving p=z pair has active vectors M(0,t) = (-t/3,2t/3) and M(-s,0) = (-s/2,0). With c=gamma a_z conj(b_z), this gives the exact survivor difference

    T_4 on x,u = [[delta, -delta + i beta], [-delta - i beta, 0]],
    delta=(s t/3) Re(c) = 4 kappa s t p_z R(q),
    beta=(s t/3) Im(c).

The imaginary term sign follows from the upper-right entry of c v w† + conj(c) w v†; the upper-right is -(s t/3) conj(c). This is a difference of existing retained quantum target states, not a newly inserted memory. The positive or negative population delta and the opposite real coherence are tied to one old cross-source coefficient. In particular the u population itself is unchanged. The actual next old conditional distribution for a nonzero-probability K4 event is

    p_deph(j|q,4)=Tr(E_j D_4)/Tr(D_4),
    p_raw(j|q,4)=Tr[E_j(D_4+T_4)]/Tr(D_4+T_4).

For the old stock strength and a diagnostic q=n2 (an existing source ray, not an asserted preferred outcome), the K4 joint density is 0.01783877131 dephased and 0.01596811845 coherent. Conditional on that event:

| Next original outcome | Dephased | Coherent |
|---|---:|---:|
| K0 | 0 | 0 |
| K1 | 0.121009269 | 0.076610795 |
| K2 | 0.252660487 | 0.282259470 |
| K3 | 0.133739558 | 0.159169481 |
| K4 | 0.492590685 | 0.481960254 |

The conditional total variation is 0.055028906 (5.503 percentage points). These are calculated from the actual raw covariance and prior old interactions. This example illustrates probability changes, not deterministic selection; the complete law below integrates every old ray and retains every outcome. No actual physical repetition, q label association, or initiation has been inferred.

### Complete repeated outcome law: the second event adds a bounded new distinction; further copies of the same receiver do not

Use the exact effects of §126. The joint density contrast for first K4 and subsequent K_j is

    (0, delta/2, 0, -delta/12, 7delta/12).

The K3 outcome of that second interaction has opposite sign to its parent K4 branch. It follows that the second complete outcome strictly increases distinguishability for nonzero delta. The K2 difference is exactly zero in the unnormalized joint density, even though its probability conditional on the first K4 outcome differs. Normalization must not be confused with increased unconditional K2 probability.

This result generalizes to arbitrary finite repetition of the same instrument without resetting or introducing additional q outcomes. After first K4 and m further K4 outcomes, let d_m and h_m be the x population and real x-u coherence of the unnormalized difference. The real survivor M gives

    d_(m+1)=d_m/4-h_m/3,    h_(m+1)=h_m/3,
    d_m=delta[4(1/3)^m-3(1/4)^m],     h_m=-delta(1/3)^m.

Its imaginary coherence is multiplied by (1/3)^m and is invisible to every subsequent S-only real effect. The first non-K4 outcome from this prefix has contrast

    K0: 0; K1: d_m/2; K2: 0; K3: d_m/4+h_m/3; K4: d_(m+1).

For m=0 the K3 coefficient is -delta/12; for every integer m>=1 its sign is the sign of delta, since (2/3)(1/3)^m > (3/4)(1/4)^m. All other first-exit coefficients have the sign of delta or are zero. Once a rank-one branch occurs, later outcome laws are identical under both source hypotheses, so merely divide its signed weight among nonnegative probabilities without further sign cancellation. Thus the complete old word law has exactly one further opposite-sign split beyond §127, and no further increase in total variation from subsequent repetition of this receiver alone. No event depth is interpreted as physical time.

If b=eta |gamma| t/2 and g=|gamma| kappa s t/6 are the §127 bare TV and first receiver increment, the exact result for complete outcome retention at every depth N>=2 is

    TV(q, l1,...,lN) = b + (13/12)g.

The gain over the first receiver is g/12. At stock this is TV=0.0364742384387752 versus 0.0364157805368914 after one, an increment of 0.0000584579018838. The numerical conditional example above is much larger than the integrated gain because the survivor branch is uncommon and many conditional differences cancel when its density is accounted for.

As in §127, for the specific raw-vs-dephased comparison the signed word law can be reduced to one q phase sign and one binary receiver distinction: negative receiver sign iff l1=3 or (l1=4 and l2=3); zero-contrast branches can be grouped arbitrarily. This holds for all N>=2 because later descendants preserve these signs. One may equivalently flag whether l1 or l2 is 3, since the differing extra nonzero case is exactly l1=4,l2=3 and the first-3 branch fixes z. This does not prove that a native record keeps the necessary joint labels or executes that coarse graining.

### Comparison sufficiency and predictive sufficiency are different

The §127 bit indicating l1=3 exactly preserves the first comparison contrast but does not identify the next outcome distribution. For instance l1=0 and l1=4 both give bit zero, while the former's normalized target is precisely z, so next K0 has probability one, whereas the latter is supported in x,u so next K0 has probability zero. This counterexample occurs on the same original q and source, with both alternatives of nonzero probability. The first four old outcomes have three distinct predictive target classes (0 and 3 are identical; 1 and 2 differ), while the full-rank active survivor can retain source-dependent information. On the active plane the original E1, E2 read populations and E3 supplies the real coherence. Thus the future S-only outcome algebra distinguishes the two real parameters of a normalized active density (population and real coherence); no sequence of these real target operations can access its imaginary coherence. This identifies the predictive state quotient for arbitrary surviving densities, not a claim that two externally stored real numbers are necessary for a fixed known source. The quantum survivor itself carries the relevant state.

The old first_hit_history() specifically monitors K2 rather than preserving the complete outcome word. Directly, its unnormalized first-hit law for initial target density A is A_uu/3 times (4/9)^m after m nonhits. The coherent-minus-dephased T_uu=0 for the actual original weak q and archived U. Therefore every old K2 first-hit density is identical between these phase hypotheses even for fixed q. The complementary K3 record, rather than the old K2 hit target, is where the new joint probability contrast resides. This is an exact distinction between the existing information and the original program's chosen aggregate. It is not evidence that the chosen aggregate is physically mandated.

### Frame reference control: sequential reuse is not independent repeated preparation

The actual two-event word contrast remains linear in R(q), so uniformly averaging an unknown relative source-record phase still erases it at every word, independent of the number of subsequent S-only events. An independent-preparation positive control is useful but cannot be imported as a factorization of the actual sequential state. Let y=(q,l), t_y=arg(conj(q_x)q_u), A(y)=F_l(p_z) sqrt(p_x p_u) with the five signed coefficients F_l from §127 (F_1=F_2=0). The one-trial difference at unknown frame phase theta is |gamma| A(y) cos(t_y+theta). For the constructed control with two preparations conditionally independent given the same unknown theta, averaging their product laws against the phase-invariant dephased laws leaves the quadratic difference

    |gamma|² A(y1) A(y2) cos(t_y1-t_y2)/2.

Its integrated TV is (pi/2) times the square of the corresponding aligned single-trial TV, by the Haar amplitude moments and E|cos|=2/pi. At stock this is 0.0020830472594 with the old receiver bit per occurrence, or 0.0020035667434 with q alone. The parity of those bits and relative phase sign retains the full pair comparison. Independently averaged frames remove the quadratic term. This is a mathematically valid positive control, not a claim that the original sequential caller supplies two independent old q records in common physical custody. Indeed the actual S-only repeat calculated above does not have this quadratic term. No new assumption is accepted into the thesis from the control.

**Supplied-premise ledger:** INHERITED: original raw covariance, K(q), U, K_l, original repeated target instrument from first_hit_history; exact pinned source as above and §127. DERIVED: actual survivor's retained phase-dependent matrix, exact next original conditional and joint probability laws, single additional signed branching gain and all-depth saturation, insufficiency of first comparison bit for next predictions, accessible predictive quotient and K2 first-hit blindness. CONDITIONAL: actual invocation/repetition, custody of matching original q and target outcome words, common phase alignment and physical access. SUPPLIED in positive control only: independent paired preparations with a shared unknown frame. RULED OUT for this same receiver: further gain beyond two complete outcomes or recovery of the imaginary component by further real target reads, using first comparison bit as complete next-state predictor, gaining unknown-frame contrast by repeated real target reads alone. NOT_DERIVED: information requires actual generation, invocation or retention of an event, or a native reader of the associated records.

**Verification:** exact original receiver matrices, raw versus dephased joint target states, complete phase-dependent conditional laws across five original strengths, 6,550 phase/ray/strength cases, 104,800 original repeated-survivor depth controls through 16 further outcomes, first-hit law, all-depth analytic sign proof and independent shared-frame angular control. Standalone candidate 1,480,564 assertions PASS, maximum residual 2.220446049250313e−16. Full local candidate replay 9,513,899 assertions PASS, maximum residual 2.842170943040401e−14.


## §129. The original three-label loss encoding contains a closed internal phase relationship before the earlier selective projection

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. The previous raw x/u source discarded the original z loss label by applying p0. This pass removes that supplied selection and returns to the *actual three-label encoding* already calculated in the older source. Its relative phase closure is determined by the original row geometry **conditional on the already supplied isometric normalization and uniform logical prior**. A crucial removal control below shows why that condition matters. A frame-independent statistical test of that closure exists in the old weak-ray outcome law, but needs multiple associated preparations; it is not an internally executed first physical act.

### The missing source label supplies algebraic phase closure

Re-inspected [PR365 single_occurrence_reference/upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py), blob 7da11ba2da05457de952c20020078f08fe9dc20e. It builds three loss rows L from the actual [PR348 predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py), blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0, using the logical x,u plane and the three consecutive losses. The actual old rows are obtained by taking the n1,n2,z amplitudes of Q1 P0, Q2 P1 P0 and Q0 P2 P1 P0 respectively. The old code constructs the normalized embedding L(L†L)^(-1/2), then multiplies each row by its retained ray n_d=(n1,n2,z). With the original prior I/2 the **unprojected** raw state has logical coefficient matrix

    C = L(L†L)^(-1)L†/2 = (I−v v†)/2,
    v = (sqrt(3),sqrt(2),sqrt(6))/sqrt(11).

The three logical carriers |d,n_d> are orthonormal owing to the original label d. Hence C is the actual three-dimensional representation of the full 9D raw state on this support; its eigenvalues are (1/2,1/2,0). Direct inversion of the original two-column loss Gram reproduces the entire projector, rather than handing the source a triangle. The original p0 projection onto x,u subsequently has probability 7/11 and reproduces precisely the covariance used in §§126–128. We do not apply that projection here. The original normalized loss encoding and prior I/2 remain inherited conditional preparation assumptions, not derived Genesis primitives.

For three distinct labels i,j,k its existing off-diagonal entries necessarily satisfy

    C_ij = −2 C_ik C_kj / |v_k|²,
    |v_k|²=1−2 C_kk.

In particular the original missing z label gives C_xu=−(22/3) C_xz C_zu. This is an algebraic internal reference: the phase of one relationship relative to the other two is forced, including a minus sign. Rephasing individual label coordinates changes the phases of two edges reciprocally without changing the cycle

    J=C_zx C_xu C_uz=−9/2662.

This is the closed, gauge-invariant product of *existing* source relationships, not a new state or preferred frame. It should be distinguished from the physical availability of a process that multiplies their amplitudes.

This closure is not redundant with pairwise strengths. Consider the matched counterexample C' with the same diagonal and all three off-diagonal magnitudes, but the x/u pair sign reversed. Its trace is one, all 2×2 principal minors are positive, and

    det C' = −4J = 18/1331 > 0,

where det C=0. Thus C' is a positive rank-three density, whereas C is rank two. For fixed diagonal and three magnitudes, the determinant identity det C=product of diagonals minus the three diagonal-weighted squared magnitudes plus 2 Re J shows why the negative cycle is forced by the source's rank-two geometry. The alternative is a control outside that rank-two source, not another allowed rank-two encoding. No new sign or external phase calibration is needed for the relational identity itself.

### Crucial removal control: geometry/support alone does not force that phase closure

The actual old loss amplitude rows are, before the normalized embedding is constructed,

    L = [[1/sqrt(2),0],[0,1/sqrt(3)],[-1/2,-1/3]],
    H=L†L=[[3/4,1/6],[1/6,4/9]].

For the same original I/2 logical input, keeping just all three raw loss amplitudes coherently and normalizing their total trace gives the rank-two density

    C_loss = L L† / Tr(H)
           = [[18,0,−9sqrt(2)],[0,12,−4sqrt(3)],[−9sqrt(2),−4sqrt(3),13]]/43.

It occupies exactly the same plane v-perpendicular as C, but its zx relationship is zero and its cyclic product vanishes. The ordinary total loss probability before this trace normalization is Tr(H)/2=43/72. Thus neither the original loss geometry, rank two, coherent storage nor simple global trace normalization alone guarantees the nonzero internal phase cycle. The original polar normalization H^(-1/2) creates the missing zx edge. This is a critical boundary of the result, not a reason to discard the construction.

There is nevertheless a precise forcedness statement *if* complete coherent input-information preservation in this particular retained loss map is required. Every invertible logical preconditioner A making LA an isometry satisfies A† H A=I and hence A A†=H^(-1). Equivalently A=H^(-1/2) W for a unitary W. Therefore, from the uniform logical prior I/2, every such preservation realization produces exactly L H^(-1)L†/2=C; the negative triangle is not a choice of whitening convention or input basis. Requiring this isometry (and treating the loss rows as coexisting coherent carriers) is the earliest supplied physical requirement in this construction; no evidence yet establishes that the underlying Genesis law demands it instead of the unnormalized contraction, its trace-normalized state, or a distinct physical completion. This pinpoints the next first-principles question: what existing native relationship requires preserving *all logical amplitudes* in these loss carriers, rather than preserving only a density's total weight?

### Original complete weak-ray outcome law exposes each constituent relationship

As a conditional extension, feed the already constructed unprojected raw state to the same old weak ray K(q)=aI+b|q><q|, a=sqrt(1−eta), b=sqrt(1+2eta)−a, same original controlled U and five K_l as §127. Let E_l=K_l†K_l. For the full three-label original raw state define

    c_(l,p,ij)=<U_p n_j| E_l |U_p n_i> (real).

All target and pointer coordinates and the q outcome are those from the old source. No extra read is introduced; however, the historical caller explicitly applied p0 first, so this unprojected input-to-reader connection is not an inherited invocation. It is supplied as a mathematical test of the existing operators on the fuller original state. The exact first harmonic of the joint, unnormalized density for an outcome l is

    m_(ij,l) = integral q_i conj(q_j) f(q,l) dHaar(q)
             = C_ij [ a b (c_i+c_j)/12
                      + b²((c_i+c_j)/30+c_k/60) ],

where c_d=c_(l,d,ij). This follows by taking the pointer trace after K(q), U and the old E_l: each cross term has factor conj(q_i)q_j [ab(1_(p=i)+1_(p=j))+b²|q_p|²], so only its matching harmonic survives Haar phase integration. The squared-amplitude moments are E[p_i p_j]=1/12, E[p_i²p_j]=1/30, E[p_i p_j p_k]=1/60, and the diagonal terms integrate to zero for this harmonic. The old effects sum to identity, so summing l yields

    m_ij=(eta/4) C_ij <n_j|n_i>.

The three existing ray overlaps are 2st,t,s for the oriented edges zx,xu,uz, and their product is 1/3 (s=1/sqrt(2), t=1/sqrt(3)). Therefore the product of the three old outcome moments is exactly (eta/4)^3 J/3. The source closure is recoverable from the complete existing outcome *distribution*, independent of how the common coordinate frame is rephased. This does not mean a single actual q outcome determines its own phase origin.

For reproducibility the exact c tables (rows l=0,...,4 and columns p=z,x,u) are:

    zx: [(2st,2st,st), (0,0,st/2), (0,0,0), (0,0,5st/12), (0,0,st/12)]
    xu: [(t,t,t), (0,0,0), (0,0,0), (−st/6,0,0), (st/6,0,0)]
    uz: [(s,2s/3,s), (0,−st(1−t)/4,0), (0,st(1+t)/6,0),
         (0,5st(5t−1)/72,0), (0,st(11+17t)/72,0)].

At stock the signed coefficients m_(ij,l)/C_ij have signs

    zx: + + 0 + +
    xu: + 0 0 − +
    uz: + − + + +.

The last original receiver's flag can therefore protect different structural phase relationships. For each constituent edge, retain the old outcome sign of its coefficient (no postselection). The resulting moment magnitude is H_ij = |C_ij| sum_l |m_(ij,l)/C_ij|. In contrast ignoring l gives h_ij=|m_ij|. At stock:

| Existing phase relationship | Ignoring target flag | Retaining target flag |
|---|---:|---:|
| zx | 0.01136363636 | 0.01136363636 |
| xu | 0.01136363636 | 0.01154219868 |
| uz | 0.01704545455 | 0.01718410053 |

The product of retained harmonic magnitudes increases from 0.000002201117581 to 0.000002253889801, a relative 2.398% increase in this particular cubic witness. One common deterministic coarse alphabet retaining all edge moments needs exactly three outcome classes: {K1}, {K3}, {K0,K2,K4}. A common binary map cannot reach the full product, because xu needs K3 separated from K0 and K4, while uz needs K1 separated from K3 and K0. All 32 binary maps were checked. The best common binary product retains 99.193% of the full product. This is an exact alphabet minimum for the specified harmonic witness, not a universal minimum of physical memory. If the edge role is already supplied, a different bit per role suffices.

### A closed informational cycle is detectable without specifying its absolute phase, at the level of an ensemble law

The old q-only density is 1−eta+3 eta q† R q, where R_ij=C_ij<n_j|n_i>. Apply the same unknown diagonal rephasing to every preparation in a constructed repeat, with uniform independent relative angles for the three label coordinates. Compare C to the matched C' above. A single old outcome cannot detect their differing cycle: averaging removes every off-diagonal term. Two conditionally independent preparations in that same frame cannot detect it either: only pair products of a harmonic and its conjugate survive the averaging, and their magnitudes are matched. This also holds using the complete q,l outcomes, since the diagonal densities and magnitudes of each edge contribution agree.

For three conditionally independent preparations in the same unknown frame, the cyclic term does survive. Define B_ij=3 eta R_ij; for three recorded q values the exact phase-averaged q-only joint density difference is

    2 Re[(B_zx B_xu B_uz − B'_zx B'_xu B'_uz)
          sum_over_6_permutations conj(q1_z) q1_x conj(q2_x) q2_u conj(q3_u) q3_z],

where the six permutations assign the three q records to the three edge positions. The other averaged terms consist of pure diagonal terms or matched pair magnitudes and cancel. This is independent of the unknown common rephasing. At diagnostic old rays q1=(z+x)/sqrt(2), q2=(x+u)/sqrt(2), q3=(u+z)/sqrt(2), only one oriented assignment in the sum contributes, giving density difference −0.00190176559 at stock. That is a nonzero pointwise density difference (therefore also nonzero on a neighborhood), not a probability at one exact Haar ray.

A finite bounded witness using the original outcome variables is

    W=8 Re[(q1_z conj(q1_x))(q2_x conj(q2_u))(q3_u conj(q3_z))].

It lies in [−1,1] since each pair product has magnitude at most 1/2. Its expectation is 8 times the corresponding product of first harmonics. In the constructed shared-frame ensemble the products have opposite signs for C,C'. The exact gap in expectation supplies a lower bound on TV (half this gap in absolute value). At stock TV is at least 0.0000176089406461 using only q outcomes; attaching the edge-specific signs of the existing target outcomes increases this particular certified lower bound to 0.0000180311184101. These are lower bounds, **not** exact total variation or claims that the full target flag improves optimal TV by 2.398%. The measured witness itself is 2.398% stronger. This supplies a concrete candidate invariant comparison using only the old complete outcome variables, without adding a quantum measurement or assigning numerical phase reference values. Averaging each preparation's frame independently makes the moment vanish. One or two same-frame trials with matched pair strengths do not suffice for this control; three are sufficient to expose the closed cycle.

### The remaining physical gap is precise

The actual historical full loss encoding contains the relations that determine the sign and phase of its cycle, conditional on the original rank-two prior and encoder. Its available old probability law also contains those constituent harmonics. However a single unknown-frame raw density, averaged into its diagonal coordinate state, cannot yield the phase-sensitive result under any fixed linear instrument. Repeated old operations on that single state are still linear as an unconditional joint instrument; no number of sequential reads turns that average into three independently prepared copies. This distinguishes the mathematical relational reference from the physical availability of a common record and comparison. The three-preparation shared-frame experiment supplies conditions absent from the inherited caller. In the next pass, examine whether the actual original multi-record history contains a joint, phase-reference-bearing relationship before projecting away the third label or tracing out its custody, not whether we can insert an independent second or third copy.

**Premise ledger:** INHERITED: actual original loss row construction, normalized rank-two encoding and I/2 prior (the normalization and prior are supplied within that historical model), original n1,n2,z labels, old weak-ray full Haar outcome, archived U and K_l. DERIVED: original source's three-edge phase closure and exact negative cycle conditional on full isometry, invariance across all isometric preconditioners, exact unwhitened same-support zero-cycle counterexample, matched positive rank-three counterexample, complete original first-harmonic law without p0 selection, exact common three-class alphabet bound for this witness, same-frame three-preparation invariant comparison and its bounded statistical witness. CONDITIONAL: preparation/invocation of existing encoder and reader, the newly tested connection of the unprojected source to those old operators (the historical caller supplied p0 selection), retention of the actual q, target outcome identities, and computation of the witness. SUPPLIED in positive control: independent preparations conditioned on shared unknown label frame, joint record availability and sample comparison. RULED OUT: recovering the cycle with only one or two such unknown-frame records when all pair magnitudes match; inferring observable phase closure from a single fully averaged density under a fixed linear instrument; a common binary label retains every edge harmonic at stock for this witness. NOT_DERIVED: why the native law requires coherent isometric completion of the actual loss rows or uniform prior, native construction/occurrence of the original encoder or outcomes, intrinsic replicated frame custody, actual execution of comparison and necessity of physical continuation. No independent review.

**Verification:** direct exact-form original loss-row Gram inverse, source rank, minors, cyclic closure, old p0 weight and ray overlaps; full original joint matrices and exact Haar first-harmonic quadrature over 2,000 strength/ray cases, matching rotated frame controls, three-record shared-phase average at five strengths and five ray triples, all common binary maps, exact sign and degree argument. Standalone candidate 20,562 assertions PASS, maximum residual 9.992007221626409e−16. Full local candidate replay 9,534,461 assertions PASS, maximum residual 2.842170943040401e−14.


## §130. Complete original stopped-event geometry contains an unwhitened phase cycle in its own outcome effects

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. §129 identified a nonzero three-loss phase cycle that required the old loss-only polar normalization. This pass returns to the full original loss+survivor instrument. An exact nontrivial cycle exists without that normalization. More importantly, it can be expressed using the original first and subsequent receiver *probability effects*, without requiring coherent comparison or joint custody of mutually exclusive loss amplitudes simply to define the invariant. Physical invocation, record retention and actual comparison remain open.

### Reuse the complete original amplitudes, not the normalized loss-only encoder

Source: [PR348 Sec.1, original defect custody transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/723cf0df4e45890e206925fec0a52c5abb59d8b7/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/README.md), blob 483178eb4a9fbf6aff38d00904a1be82cb73e23b; [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py), blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0; [PR365 receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d. The last file's first_hit_history() applies the original five-leg receiver repeatedly to its same residual carrier; its nonhit sum hides the individual nonhit branches. Their fine outcome word weights are the ordinary probabilities of the constituent old Kraus histories, not additional inserted quantum operations.

Use the original active input J=(x,u), old K_l from §§126–129. K0 is zero on this initial active domain. The three first loss rows r_a,r_b,r_c and active survivor rows r_d,r_e, in the original loss+survival label basis, are

    r_a=(1/sqrt(2),0),     r_b=(0,1/sqrt(3)),   r_c=(-1/2,-1/3),
    r_d=(1/2,-1/3),        r_e=(0,2/3).

The final two are precisely the original K4 survivor matrix M. The earlier PR348 source explicitly gives the complete coherent stopped stack including the B=JM survivor, and its source identity T†T+M†M=I. In its occupied five coordinates let A have the five rows above. Then A†A=I2, without a loss-only polar normalization or postselection. For the original uniform logical prior, the full conditional coherent covariance is G=A A†/2. The existing source already proves the isometry; we do not claim that isometry as new work or infer a physically coherent stopped caller from the formula.

Direct multiplication yields

    G_cd G_de G_ec = -5/5832,
    G_bd G_de G_eb = +1/486.

The first is a nontrivial negative cycle involving one old loss coordinate and two old survivor coordinates. Thus the loss-only zero-cycle obstruction of §129 does not persist on the *complete* old amplitude stack. Both products are invariant under all independent phase conventions on the five rows, including the survivor-to-loss phase and separate loss phases. More broadly, for every diagonal logical input with positive weights p,1−p, the full covariance G(p)=A diag(p,1−p) A† has the negative four-cycle

    G_ac G_cb G_bd G_da = -p²(1−p)²/216.

This cycle vanishes only at either pure coordinate endpoint, not under ordinary reweighting of the two populated original input coordinates. The particular three-cycle c,d,e can vanish at p=4/13 because r_c diag(p,1−p) r_d† changes sign; the four-cycle avoids that tuning. No claim is made for arbitrary coherent priors. These are conditional coherent-output matrix relations, not by themselves physical observables of an instrument that has already decohered its flags.

### The same phase geometry is already present in rank-one effects of existing outcome words

We can remove the need to grant coherent simultaneous access to those branch amplitudes for a specific mathematical comparison. Let E_l=K_l†K_l, restrict to the old active input plane with J. The following five positive effects are the exact old one- and two-read outcome words:

    A0 = J† E1 J                  = [[1/2,0],[0,0]],
    B0 = J† E2 J                  = [[0,0],[0,1/3]],
    C0 = J† E3 J                  = [[1/4,1/6],[1/6,1/9]],
    D0 = J† K4† E1 K4 J          = [[1/8,-1/12],[-1/12,1/18]],
    F0 = J† K4† E2 K4 J          = [[0,0],[0,4/27]].

D0 and F0 are the original first-survivor-then-K1/K2 joint probability effects, not conditional effects normalized by the chance of survival. They resolve the existing survivor's row directions by its *already existing* next receiver, rather than adding a sharp read on its coordinates. They differ from the bare r_d,r_e effects by factors 1/2 and 1/3 respectively. The other original two-read outcomes, including the K4 survivor, complete the instrument; none need be discarded to evaluate a word probability.

Normalize each rank-one effect by its trace, writing a,b,c,d,f. Then a,b are the original orthogonal active coordinate projections, f=b; c and d have active ray representatives (3,2)/sqrt(13) and (3,−2)/sqrt(13). The exact gauge-invariant products of these **probability effects** are

    Tr(b c d)   = -20/169,
    Tr(a c d)   = +45/169,
    Tr(a c b d) = -36/169.

The unnormalized word effects give Tr(B0 C0 D0)=−5/1944 and Tr(A0 C0 B0 D0)=−1/432. These cyclic traces are determined by the old CP outcome effects, invariant under all phase conventions on individual Kraus amplitudes. An effect trace product is a derived algebraic invariant, not the expectation of a new physical measurement on a single realization. It is especially significant that this particular invariant is already a relation *among* the existing outcome probability laws: unlike the earlier loss-only G covariance construction, it does not require whitening or asserting retained coherence between different mutually exclusive branches just to define it.

### The old pairwise effect geometry forces the closed sign even if its dimension is not prescribed

Suppose an alternative collection of normalized rank-one positive effects, in any ambient dimension, matches the original pairwise overlaps of a,b,c,d. Since Tr(ab)=0, the rays a,b are orthogonal. The pairwise overlaps of c and d to a,b are 9/13 and 4/13, summing to one. Equality in the orthogonal projection norm bound forces *both* c and d to lie in the span of a,b. No rank-two ambient dimension need be prescribed for this conclusion. Rephase coordinates and ray representatives so that c has components (3,2)/sqrt(13); d has components (3,2 exp(i theta))/sqrt(13). The actual remaining overlap is

    |<c,d>|² = |9+4 exp(i theta)|²/169
             = (97+72 cos(theta))/169 = 25/169.

This is the attainable lower endpoint, requiring exp(i theta)=−1. The closed negative quadrilateral and the two triangle signs follow necessarily; there is **no** positive-sign alternative with all these matched old effect overlaps. For this effect geometry the comparison is forced by the existing pair strengths and orthogonality, not an external phase calibration or a supplied third independent preparation. The premise is precise: the actual rank-one effects and their full overlap set are inherited from the original specified instrument; we have not derived the physical law that selects or executes that instrument.

### A consequence already exists in the original joint word probabilities, not only in the abstract cycle

On an arbitrary initial active logical density tau, with populations p_x,p_u and b_R=Re(tau_xu), the old word probabilities are

    P(K3) = p_x/4+p_u/9+b_R/3,
    P(K4 then K1) = p_x/8+p_u/18−b_R/6.

Thus the same existing effects give the identity

    P(K3)−2P(K4 then K1) = (2/3)b_R,
    P(K3)+2P(K4 then K1) = p_x/2+2p_u/9.

In particular 2D0=A0+(2/3)B0−C0: the old future word effect is in the linear span of the existing first-word effects. Its shape is precisely the sign reflection Z C0 Z for Z=a−b, since 2(a C0 a+b C0 b)−C0=Z C0 Z. The original numerical weight of 1/2 relating it to this reflected effect comes from the actual second K1 outcome law; the first algebraic relation does not itself cause that outcome to be evaluated. This separates prediction of a future effect from execution of its physical comparison.

The first comparison isolates a real informational distinction from its matched populations; the second cancels it exactly. The positive and negative dependency comes from the original actual K3 and K4→K1 rows without choosing a new measurement. For the existing active diagnostic rays (x±u)/sqrt(2), both first K1 and first K2 probabilities agree. But P(K3) is 25/72 versus 1/72, and P(K4 then K1) is 1/144 versus 25/144. This is a 1/6 (16.667 percentage point) difference in the unnormalized two-event word, with the opposite change in the first loss probability. The original effects actually assign these distinct probabilities; no selected successful branch or later renormalization creates the contrast. The weighted contrast is a statement about ensemble probabilities, not that one occurrence evaluates both mutually exclusive alternatives.

For a density compared with its label-dephased control at the same populations, the initial real cross difference b_R gives the old first signed probabilities (0,0,0,b_R/3,−b_R/3). On the survivor, the same original five effects give additional joint word signed differences

    (0,−b_R/6,0,+b_R/36,−7b_R/36).

Here K3 reverses the negative parent survivor sign and the old K2 remains completely blind to that unnormalized phase contrast. Consequently the full first-two-word outcome TV is 13|b_R|/36, versus |b_R|/3 on the first outcome alone. This does not rely on an optimal measurement. For the plus/minus diagnostic pair the TV is 13/36=0.361111...; for either one versus the matched dephased state it is 13/72=0.180555....

The exact all-depth boundary can also be derived without a new receiver. After m successive original K4 survivors the real phase difference block on x,u has real x-population d_m and real cross h_m,

    d_m=−4 b_R[(1/3)^m−(1/4)^m],    h_m=b_R(1/3)^m.

Its K1 first-exit signed density is d_m/2, K2 zero, K3 is b_R[(1/4)^m−(2/3)(1/3)^m], K0 zero, and its K4 successor continues the recurrence. The K3 sign matches b_R only for m=0,1, and thereafter is opposite. Rank-one exits fix the input-independent next ray so cannot introduce further sign splitting. Thus at *every depth >=2*, retaining complete ordered original outcome words gives exactly 13|b_R|/36, with no further improvement from repetitions of this receiver. One binary word distinction, first K3 or first K4 followed by K3 versus everything else, preserves that entire particular pairwise TV. The imaginary difference h_im is attenuated by (1/3)^m and remains invisible to all real original effects. This is the earlier first-hit routine's precise limitation for the specified input-phase comparison, not a physical time law.

### Connection to the original December 3 writer phase-gauge boundary

[WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL.md), blob eb0d7c08d9e25a7457747e2c6035d4f03ade698b, established that independent branch amplitude phases preserve all labeled CP maps while shifting a fixed coherent pointer Fourier read. It also derived the finite resource decay of repeated selected closures. The present result does not contradict either boundary. It supplies a *different* phase-related invariant already specified by the old CP effects, and an actual conditional word-probability comparison not using coherent cross-branch recombination or entangled reference regeneration. The invariant is a cyclic product of effects on their shared **input domain**, not a fixed Fourier observable acting on the unknown branch complement. This identifies which old phase-information relationships survive the earlier implementation ambiguity, while preserving the earlier no-claim on selecting an actual writer gauge or self-renewing event.

### What was removed, and what remains

The earlier §129 internal phase cycle depended on a supplied loss-only whitening operation. Here the nonzero invariant comes from the full original amplitudes without that operation, and its word-effect form additionally requires no coherent loss-label stack or joint inter-branch read for the mathematical relation. It survives arbitrary independent phase conventions on the constituent effect rays. The old word probability identity gives a measurable distinction with the original receiver when run on an aligned logical state. Neither identity, however, derives the original active plane, projectors or physical invocations from Genesis information alone. The historic source's actual repeated receiver evaluates probabilities, summing all nonhit branches; it need not keep their individual word labels. An actual probability comparator, retention and association of words, and native event initiation are not inferred. No external reference phase is chosen to define the closed effect trace; interpreting an input complex coherence in an actual read still relies on the original physical definition and alignment of its existing projectors. Distinguish the invariant of effects from the state covariance under unknown independent source phases (which can still average away). This is the precise bridge between the structural phase geometry and conditional existing consequence, not a proof of first physical action.

**Premise ledger:** INHERITED: full PR348 stopped amplitudes, original E_l, original M, actual PR365 repeated target instrument, original coherent-output covariance construction only where explicitly conditional. DERIVED: nonzero unwhitened cycles of full stack; robust diagonal-weight four-cycle; exact gauge-invariant cycle of original old outcome-word effects; pairwise overlap closure forcing sign without assuming ambient dimension; exact unnormalized old probability contrast and cancellation law; true first-plus-second outcome gain and all-depth saturation. CONDITIONAL: original input preparation and active domain, actual old instrument invocation and repeated calls, accessibility/retention of corresponding word outcomes and statistical comparison. SUPPLIED for coherent covariance only: coherent physical branch custody; no such grant needed for the word effect invariant. RULED OUT: loss-only whitening is necessary for any cycle in the original complete instrument; coherent joint inter-branch read is mathematically necessary to define the old word-effect invariant; arbitrary phase choices preserving all old pair overlaps alter the cyclic sign; repeating the same real receiver indefinitely supplies additional TV for this phase comparison. NOT_DERIVED: compulsory physical effect execution, endogenous outcome recording, a first information-to-physical-event law. No independent review.

**Verification:** original complete stack isometry and covariance cycle, actual original rank-one word matrices, exact overlap/cyclic traces, 256 relative phase controls, 1,020 initial active density/phase cases, 16,320 depth recurrence controls, nondegenerate diagonal reweighting and gauge invariance, complete word TV and original probability comparison. Standalone candidate 127,188 assertions PASS, maximum residual 2.842170943040401e−14. Full local candidate replay 9,661,649 assertions PASS, maximum residual 2.842170943040401e−14.


## §131. Original actuality law does not compel a positive-strength next event; its ambient repeat produces a relative line but not relative support pruning

2027-01-01 UTC | Independent first-principles continuation; not independently reviewed. §130 obtained the reflected phase relationship in the existing first and subsequent receiver word effects without loss-only whitening. We now trace the precise earliest unsupported arrow using the original December 2 primitive actuality package, and investigate its own covariant event law on the support it produces. This is a source-specific boundary and a constructive geometry result. It does not assert a universal impossibility of endogenous events.

### The old primitive package explicitly contains identity and sharp endpoints

Re-inspected original [ATOMIC_ACTUALIZATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/ATOMIC_ACTUALIZATION.md), blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6, its [atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, and [test_atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/test_atomic_actualization.py), blob cb5fbb73a622e992b68d0423af1bf3187bd11510. The historical theorem derives projector form from nonzero CP atomicity, trace-nonincreasingness and repeatability as an actual fact; corank one additionally requires proper, sequentially primitive support loss. The old stable-endpoint control minimal_face_path(P,s) is

    A_s=P+(1−s)Q,   B_s=sqrt(2s−s²) Q,   Q=I−P,  0≤s≤1.

The completeness relation A_s†A_s+B_s†B_s=I holds throughout. The original tests explicitly include s=0 (identity, no event) and s=1 (sharp face). This family is not a new interpolation introduced to manufacture stasis; we retain exactly the historical rule and its parameter. It already acknowledges that invoking the parameter's nontrivial endpoint is a separate requirement.

Now apply this old path to P=P1 on the original K4 survivor of §130 (PR348 original M and PR365 original repeated receiver). The survivor lies in J=span(x,u). The new continuation-failure word effect, on the original logical input J, is

    D_s=J† K4† B_s†B_s K4 J=(2s−s²)D0,

where D0 here denotes the fixed sharp K4→K1 word effect of §130, not the value of D_s at s=0. For *every positive s*, its normalized rank-one effect equals D0/Tr(D0). Thus the same closed effect geometry and cyclic sign derived in §130 remain exactly unchanged while the probability of this consequence can be arbitrarily small. Its s=0 endpoint vanishes, so a normalized nonzero ray ceases to denote an outcome there; this is not a claim that an absent effect has a normalized geometry. To treat the existence of that nonzero effect as an already executed event would supply the nontriviality under investigation.

The exact old rank-one-CP Choi repeatability defects can be computed on this path. Let a=1−s and b=2s−s². With Frobenius norm of the defect of the squared map minus its original map,

    error(A_s)^2=4 a²(1−a)²+a⁴(1−a²)²,
    error(B_s)=b(1−b).

For 0<s<1 both defects are strictly positive. The endpoints have zero defects (at s=0 the zero failure map is not itself a nonzero atomic branch). Therefore demanding a nonzero, exactly repeatable failure branch selects s=1 within this old family, but demanding only stability of the actual state or the surviving nonzero branch admits the identity endpoint. The historical actualization theorem is preserved: it determines the sharp form *conditional on nontrivial proper support loss*. No inherited condition has been shown to compel such loss from the mere existence of the §130 reflected effect.

In fact, on the actual previously occupied survivor plane J, the nonhit operator A_s has restricted squared singular values

    1, 1−s+s²/2,

which are at least 1/2 for every allowed s. It is injective on J even at s=1. For a faithful rank-two survivor, this nonhit event changes the plane but **does not reduce the rank of its occupied state**. The complementary outcome has restricted positive effect b |x><x|/2, so on the current survivor its probability lies between 0 and b/2 (the endpoints are attainable for pure active states). The original sharp failure therefore has probability at most 1/2 even when this physical interaction is presumed to occur; a faithful survivor gives positive but nonunit probability at all positive strengths. The conditional failure would reduce rank, but its occurrence cannot be inferred from the full rank-two support alone. This distinguishes corank one in the ambient qutrit from a loss of a direction of the actually occupied support.

### The old unchanged covariant primitive law produces a relative line, but not another support loss

The same original December 2 result derives the covariant corank-one instrument in dimension d *conditional on the stated nontrivial event package*:

    G_P(rho) = d/(d−1) P rho P  per normalized Haar face measure.

For d=3 its coefficient is 3/2, and its unread map is 5 rho/8 + Tr(rho) I/8. We ask what this very same ambient law predicts if it is invoked again on the rank-two support it produces. This is a different explicit conditional continuation, not an assertion that the old law calls itself.

For the original uniform Genesis input I/3, the first corank-one outcome P has density one; its normalized state is P/2. Write n for the original excluded unit normal of P. Let the second ambient projector Q=I−|m><m|, with q=|<n,m>|². Decompose m=sqrt(q)e^{i angle}n+sqrt(1−q)v where v lies in P; q has the Beta(1,2) Haar density 2(1−q). Outside the zero-measure cases q=0,1 the existing planes supply their intersection line

    R=P∩Q=P−|v><v|,

and their restricted second outcome effect on the existing input support is

    P Q P = R+q(P−R).

Thus the geometric intersection R has rank one without choosing a new ray. However the actual sharp ambient branch Q rho Q, for any faithful rank-two rho on P, has rank two whenever q>0. The restriction Q|ran(P) is injective; exact loss of a direction of P requires m∈ran(P), i.e. q=0, a Haar-null set. Its Born-weighted ambient outcome density is bounded and gives that set zero probability. No exact finite-probability second pruning can be inferred simply from the dimensionality of that intersection. A generic ambient rank-two event may instead yield a new rank-two support. This result is conditional on the unchanged ambient law and faithful occupied input; it is not a no-go for explicitly support-relative instruments or other original interactions.

For uniform rho=P/2 the actual q density of the second ambient event is

    f(q)=(3/2)(1−q²),  0≤q≤1.

It integrates to one; E(q)=3/8. In the actual normalized QPQ/(1+q) output, the intersection direction R has eigenvalue 1/(1+q); the complementary survivor direction in Q has eigenvalue q/(1+q). Both are nonzero almost surely. The expected actual output purity is

    integral f(q)(1+q²)/(1+q)² dq = 6 log(2)−7/2 ≈ 0.6588830834.

So this same old law does generate measurable spectral and relative geometry change (starting purity 1/2), conditional on invocation. It does **not** produce the pure rank-one state that merely intersecting the two classical face labels might suggest. The geometry of two existing records is not identical to their actual subsequent quantum state.

### The relative line has an exact existing outcome law, and is not a sharp relative measurement

The previous result was for the uniform pin's first conditional state. More generally, for any normalized rho supported on P, let w=Tr(R rho). The original second ambient law's density relative to the Haar decomposition (q,R,relative normal phase) is

    (3/2) Tr(Q rho) = (3/2)[q+(1−q)w].

The labels P and Q define R without requiring an independent preferred axis or comparison basis. Haar conditional on P makes R uniform as a base direction *within P*, and q independent of that base direction. Integrating the actual old outcome density over q and the unused phase gives

    f_existing(R|rho) = 1/2 + Tr(R rho),
    E_existing(R)=P/2+R  on the prior support.

It is normalized by integral R dHaar(P)=P/2. This is exactly an equal mixture, at the level of outcome probabilities, of a uniform relative line law and the sharp relative Born law. The proper d=2 support-relative covariant law from the same December 2 mathematical formula would instead give

    f_relative(R|rho)=2 Tr(R rho),
    E_relative(R)=2R.

The actual ambient records therefore supply a nontrivial relative line and an intrinsic probability contrast, *without* adding a quantum read. But even when rho is orthogonal to R their coarse ambient density on R is 1/2, rather than zero. This is a substantive difference in predicted observable statistics. For the uniform first state P/2 the two outcome direction densities happen to agree (both uniform); the actual conditional quantum states do not: ambient remains rank2 with the purity above, relative event is rank1 and pure. Distinguish an outcome-law coincidence from the physical event.

Moreover every original second ambient effect restricted to P is positive definite for Haar almost every Q, with eigenvalues proportional to 1,q. Any nonzero positive classical integration or coarse graining of those actual outcomes also has strictly positive expectation in every input ray of P. Hence no nonzero-mass set of these outcomes, and no complete classical postprocessing into relative R labels, produces a sharp rank-one conditional relative effect. For a continuous coarse label this statement also follows by integrating over any proposed output sets and disintegrating: almost every nonzero coarse outcome density is a positive mixture of the full-rank original effects. One must not treat the null set q=0 as a finite-probability exact selective event.

There is a sharp quantitative diagnostic for approximate relative selection using only q from the existing faces. Grant a rotationally invariant classical acceptance w_acc(q) between zero and one, with no source-dependent selection. Let the total acceptance be a finite positive alpha. The prior-support-relative density after accepting is A P+B R with A+B/2=1, where

    alpha = integral w_acc(q) (3/4)(1+q) 2(1−q) dq,
    A = integral w_acc(q) (3/2)q 2(1−q) dq / alpha.

The denominator is the acceptance for every normalized rho on P, since the uniform relative direction average has Tr(R rho)=1/2. For fixed alpha, minimizing the floor A requires acceptance of the lowest q first: the ratio of the integrands is 2q/(1+q), strictly increasing. The minimizing threshold 0≤q≤epsilon has

    alpha = (3 epsilon−epsilon³)/2,
    A = epsilon(3−2epsilon)/(3−epsilon²),    B=2(1−A).

Every epsilon>0 retains a strictly positive floor. Exact proper-support relative probabilities occur only as epsilon→0 with acceptance tending to zero. This diagnostic grants a classical selector the old q labels; it is not an inherited selector, an actual finite event mass at q=0, or a proposal to hand Genesis a preferred threshold.

### Simply changing dimension to the occupied support is not one fixed CP continuation

The historical primitive formula also specifies c=d/(d−1) for d=2. If the next original record *actually supplies* the prior P as the current operational system and the law is invoked relative to that rank-two plane, this fixes the Haar rank-one law within P, conditional on requiring nontrivial proper support descent and covariance under its stabilizer. It does produce rank one. But feeding the occupied support into the formula without deriving that record or routing is a new state-dependent choice of operational domain.

The exact unread support-relative map from that formula is

    Phi_P(rho)=rho/3+P/3,

for normalized rho supported on rank-two P. This is a valid linear CP channel on the fixed known two-dimensional domain (with the trace in the second term if rho is unnormalized). It does not define one fixed linear qutrit channel when P is recomputed from the unknown input density. For example take rho0=(|x><x|+|u><u|)/2 and rho1=(|z><z|+|x><x|)/2. Each uniform rank-two state is unchanged by its own support-relative channel. Their equal mixture is full rank, with diagonal (1/4,1/2,1/4) in z,x,u. On this mixture the adaptive dimension-three rule predicts the original full-space unread law; its difference from the mixture of the two support-relative outputs is

    diag(1/32,−1/16,1/32),    trace distance 1/16.

This is an exact convex-linearity failure, not a dispute about numerical tolerances. Even restricted to all rank-two states on varying planes, no fixed linear qutrit channel can realize all these support-relative unread actions. Every uniform rank-two state (I−|n><n|)/2 would be fixed. Summing three mutually perpendicular such states gives I, so the linear map fixes I; subtracting twice each state gives every rank-one projector fixed. Those projectors span the Hermitian space. The map must be identity, yet a nonuniform rank-two state is changed by Phi_P. This rules out that particular unrecorded state-dependent substitution into a single fixed linear channel, not CP maps conditioned on an actually available support record.

An actual retained first outcome label P could allow a **joint** classical/quantum controlled operation applying the relative law, and all resulting probabilities would be derived from the old dimensional formula once that control is present. The missing premise is physical retention and delivery of the old P as the operational support of the next event, together with actual invocation. Neither the old outcome law nor the intersection relation proves that the system executes this domain selection. This is a specific next target in the Genesis program: derive the endogenous relation that makes a prior outcome's support the operating domain of a subsequent event, without a supplied external receiver, fresh copy, clock or selected threshold.

**Premise ledger:** INHERITED: old PR365 K4 survivor and next original P1 projector, actual December 2 minimal_face_path, stable-endpoint/CP-atomicity theorem, corank-one Haar conditional-law formula. DERIVED: same closed word geometry for every positive old strength with unnormalized scale 2s−s²; conditional endpoint selection under nonzero repeatable branch; occupied support rank preservation on the actual nonhit survivor and probability bound; relative intersection line from two existing ambient face labels, exact Born-weighted ambient repeated outcome and purity law, coarse relative line probability E=P/2+R and positive-definite classical refinement obstruction, optimal finite-acceptance threshold boundary for supplied selector; impossibility of unrecorded support-adaptive unread law as one fixed linear qutrit channel. CONDITIONAL: first and second actual event invocation, physical access to both original face labels, original state preparation. SUPPLIED for comparison only: choice to invoke rank-relative law on an available known P, threshold acceptance, actual joint control from P record. RULED OUT: unchanged ambient Haar repeat almost surely produces another exact drop of faithful rank-two occupied support; its merely intersected label means the physical state is rank one; positive-mass classical refinement of that actual ambient outcome law realizes a proper relative sharp measurement; normalized reflected geometry fixes positive strength or bare repeatability alone rules out identity; unrecorded support-adaptive substitution is a fixed linear qutrit quantum channel. NOT_DERIVED: why a nontrivial CP-atomic operation actually happens, why its previous outcome becomes a physically usable domain record, why proper relative loss must occur rather than ambient continuation. No independent review; no general claim that information cannot account for native events.

**Verification:** exact inherited path matrices and Choi repeatability defects over 129 strengths; 2,048 actual ambient projector intersection, effect, conditional state and probability controls with complex rays and several support densities; normalization and exact Haar moments checked by quadrature, threshold-acceptance controls, explicit adaptive mixture defect and spanning argument controls. Standalone candidate 118,330 assertions PASS, maximum residual 6.661338147750939e−16. Full local candidate replay 9,779,979 assertions PASS, maximum residual 2.842170943040401e−14.


## §132. Exact support descent in the original finite record law, its extremal geometry, and the missing continuous domain record

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. §131 established that the original continuous ambient covariant face law generally produces a geometric intersection without reducing the actually occupied rank on its next invocation. This pass finds a positive contrast in an **already archived original finite instrument**, derives its extremal support-descent property and the minimal predictive record for its original uniform source, and tests the missing prior-domain handoff for continuous outcomes. Nothing in these comparisons requires a new physical time parameter. Invocation of the original instruments remains conditional.

### The actual original finite coordinate instrument has a different physical conditional law

Re-inspected the original December 3 [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob 2b722dc944b0c36361265fcdc6e37bc2d841067b, and its [test_record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/test_record_dilation.py), blob 64b653e18db587b5970b8c3506aba561bc9df1fb. Their coordinate_plane_instrument() is exactly

    Q_i=|i><i|, P_i=I−Q_i, K_i=P_i/sqrt(2), i=0,1,2.

The helper stacks the three Kraus matrices and defines three record projectors. Its original source asserts normalization, minimal three-coordinate record, and the symmetric pin's pointer state. The companion [WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL.md), blob eb0d7c08d9e25a7457747e2c6035d4f03ade698b, analyzes coherent phase conventions of this same law. This finite law was not substituted for the continuous Haar law by the original atomic-actuality theorem: its coordinate frame is specified and it is not fully unitarily covariant. It is an inherited comparison, and a conditional repeat of its actual unchanged instrument, not a found endogenous multi-call implementation.

For the original uniform input I/3, first outcome i has probability 1/3 and leaves state P_i/2. After that state, another invocation of exactly the same original finite instrument gives

    j=i:       probability 1/2, conditional state P_i/2;
    j≠i:       probability 1/4 for either alternative, conditional state Q_k,
               k is the unique remaining coordinate.

Thus a physical rank drop on the second conditional branch has total probability 1/2, not zero as in the original continuous ambient repeat of §131. More generally for ANY rho supported in P_i, the same-label branch is rho with probability 1/2; on the unlike label j the conditional joint effect on P_i is Q_k/2, where k is its surviving coordinate. The sum of the unlike-label effects is P_i/2. For a faithful rank-two state either nonzero unlike outcome reduces occupied rank to one. The original operation does not need lookup or control by the prior label i for this reduction to be contained in its outcome law; the *meaning* of which outcomes reduced rank does depend on the earlier occupied support. No event-selection rule has been added.

Conditional on repeated original invocations while still on P_i, the probability of no rank loss in m further calls is exactly 2^(−m). Therefore eventual loss has probability one in the mathematical infinite-call limit, but **no finite number of invocations guarantees it, and the original law still does not enforce the invocations**. No event count is interpreted as physical elapsed time. This is an affirmative finite-record contrast to §131's bounded ambient Haar obstruction, not a general no-go against endogenous support descent.

### The original coordinate geometry is extremal among finite isotropic ambient corank-one laws

The old continuous covariance theorem fixes a Haar law when full unitary covariance is assumed. To isolate geometry versus discreteness, consider the broader class of complete finite rank-two ambient projector instruments in three dimensions whose normal-ray weights w_j are positive and sum to one, with

    L_j=sqrt(3w_j/2) (I−|n_j><n_j|),
    sum_j w_j |n_j><n_j| = I/3.

The latter tight-frame relation is precisely the original isotropic first-moment completeness constraint, not the full covariance requirement. This is a bounded mathematical comparison class, not a newly adopted Genesis law. For a faithful prior state on a rank-two plane P with excluded normal n, actual rank descent happens exactly on those second normal rays in P (orthogonal to n). Let

    T=P (sum_{n_j in P} w_j |n_j><n_j|) P,
    w_P=Tr T.

Its total rank-drop outcome effect restricted to the prior support is exactly

    D_P=(3/2)(w_P P−T).

This calculation uses all actual rank-dropping outcome weights in that instrument, no selected preferred outcome. Completeness gives 0≤T≤P/3. On the rank-two support, write its two eigenvalues as λ1,λ2 ∈ [0,1/3]; the eigenvalues of w_P P−T are λ2,λ1. Consequently

    0≤D_P≤P/2.

This is an exact all-input probability bound for faithful states on rank-two P, not only uniform states. For rho=P/2 the rank-drop probability is (3/4)w_P. The upper bound per invocation is 1/2. It holds also as the operator-integral version for general normal measures satisfying the same first-moment condition; the actual Haar measure of the orthogonal normals is zero, recovering §131. If a non-dropping outcome is taken, the resulting support is again rank two, so the same bound applies conditionally at each successive invocation. Iterating conditional probabilities gives

    Pr(no rank reduction after m additional calls | initial rank two) ≥ 2^(−m).

The actual original coordinate instrument saturates this bound for every first outcome and every fully occupied state on that plane, at every depth. This is an extremal property of its known geometry, not a postulate that nature optimizes support descent.

For uniform input on P, equality requires w_P=2/3 and therefore T=P/3. Completeness then forces the remaining normal contribution to be |n><n|/3, so every remaining positive-weight ray is parallel to n. If equality is required for *each possible first face* in a finite law with positive weights, any two distinct normal rays therefore must be orthogonal. Completeness forces exactly three mutually orthogonal classes of normal rays with total weights 1/3 each. Up to ordinary unitary frame change and duplication of identical labels, the original coordinate tripod is the unique finite isotropic geometry simultaneously attaining the maximal rank-drop probability on every first plane under these requirements. Maximal descent, however, is not established as an inherited physical requirement. In particular full covariance of the original primitive law cannot be replaced by its first-moment isotropy without a reason.

Discreteness alone does not suffice. A finite diagnostic with four equally weighted tetrahedral normals (1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1), each divided by sqrt(3), has the same isotropic first moment. Distinct normals have nonzero mutual overlaps; a successive projector is injective on any prior plane drawn from this set. Its faithful rank-two state never loses another direction under any finite sequence of its outcomes. It is a supplied comparison law, not the original Genesis instrument. The contrast isolates orthogonal relational geometry, not merely finite label count.

### Which information is retained for the actual coordinate law's next comparison?

Because the existing coordinate projectors commute and are idempotent, the exact Kraus amplitude for any original word of n calls is

    A_word=2^(−n/2) P_S,

where S is the set of excluded-coordinate labels that occurred at least once, and P_S projects onto their common complement. This derives a sufficient predictive relationship from the actual old operators. For the original I/3 source the word probability is (3−|S|)/(3·2^n); its conditional state for any positive-probability word is P_S/(3−|S|). Histories with all three different labels have zero weight. All orderings with the same S give the same normalized state and same future conditional probability law; no additional time or history register is needed to *predict* that law from the actual current carrier state.

There are precisely six positive-probability post-first-call predictive classes over all depths: three singleton exclusions (rank 2) and three two-label exclusions (rank 1). For the uniform source they have distinct next-outcome vectors:

| Existing exclusion class | Next probabilities (ordered old labels 0,1,2) |
|---|---|
| {0} | (1/2, 1/4, 1/4) |
| {1} | (1/4, 1/2, 1/4) |
| {2} | (1/4, 1/4, 1/2) |
| {0,1} | (1/2, 1/2, 0) |
| {0,2} | (1/2, 0, 1/2) |
| {1,2} | (0, 1/2, 1/2) |

Any classical description that exactly predicts the next original outcome probabilities for this fixed uniform source must distinguish these six classes, because every pair differs already on the very next call. The set of excluded labels is sufficient at all future depths; its update is set union. No elapsed-time register is required. The actual quantum state itself is already a sufficient predictor when the original law is invoked again, but a physical comparator that needs to recover the full support class from record labels still needs to have retained the relevant distinction. The original one-event pointer label of dimension three does not alone distinguish the six classes after arbitrary depth, nor does the existence of the abstract set-union rule prove that the original record actually implements this update.

For a general original input rho rather than the uniform prior, the exclusion class and the actual retained conditional state P_S rho P_S/Tr(P_S rho) are sufficient. The class alone cannot supply its unknown populations. If all six classes must be exactly accessible, with their complete arbitrary occupied carrier fibers, the direct-sum dimension lower bound is three rank-two fibers plus three rank-one fibers, namely 9. This is a conditional record-capacity result for these six classes; it is not a universal minimum of all histories or the entropy needed for a fixed input. Complete ordered history recovery would demand additional distinct labels, as the old Julia recurrence source already establishes.

There is a mathematically exact compression into precisely the original joint 3-coordinate pointer × 3-coordinate carrier dimensions. For a singleton i, use the old pointer label i alongside the carrier plane P_i. For a pair exclusion with survivor k, use pointer label k with carrier ray Q_k. These 6 class projectors partition the existing 9-dimensional joint space: singleton projectors |i><i| tensor P_i and pair projectors |k><k| tensor Q_k. No extra coordinate dimension is necessary for those class-conditioned fibers. For fixed depth n there is one word per singleton and 2^n−2 words per two-label set. Group the identical positive-convention Kraus amplitudes within each class by their normalized equal-amplitude history vector, granting coherent custody of the full old words. The reduced isometric encoding on the original input is

    W_n = a_n sum_i |i> tensor P_i + b_n sum_k |k> tensor Q_k,
    a_n=2^(−n/2), b_n=sqrt(1−2^(1−n)).

W_n†W_n=I. Its projective class read gives exactly the old grouped conditional CP maps, a_n² P_i rho P_i and b_n² Q_k rho Q_k. This preserves original logical amplitudes on the occupied code and the six class-conditioned readouts without requiring their order to be distinguishable. The positive Kraus convention is the specified original mathematical convention; physically combining arbitrary phase-gauged histories would require their actual relative amplitudes or an appropriate gauge-covariant compression.

Importantly the **plain pointer trace of W_n is not the original full-history unread map**. Its off-diagonal factor is a_n²+2a_n b_n, while the actual n-call unread map has factor 2^(−n)=a_n². At n=2 these are about 0.95710678 and 0.25. The compression encodes different record classes partly in the carrier itself; only reading or dephasing the joint class sectors reproduces the original grouped carrier laws. The needed class projectors can be written using existing pointer and carrier coordinate projections, but their joint read and coherent grouping are not an inherited caller. This is a precise difference between sufficient predictive record capacity, arbitrary coherent record handling, and actual physical record preservation.

Nor can a single fixed finite-dimensional closed unitary on the unchanged compact record, with the same initial state, no reset/discard and a fixed rank-two-class projector, reproduce the exact geometric decay of singleton-class probability for every depth. In finite dimension each fixed unitary has a subsequence of positive powers arbitrarily close to the identity (simultaneous recurrence of its finitely many eigenphases). Every nonzero initial singleton probability must return arbitrarily close to its initial value along such a subsequence; it cannot converge monotonically to zero as 2^(1−n). Exact compression at each depth is an algebraic description, not automatic fixed unitary autonomous update. This bounded recurrence argument does not exclude open-system channels, explicit further physical record capacity, other generators or state-dependent dynamics; those alternatives require their own derivation. 
   
For the actual single-event coherent pointer and coordinate pure source |k>, the old writer gives carrier |k> and pointer state (sum of the two |i> with i≠k)/sqrt(2). Pair overlaps are 1/2, not orthogonal. The original pointer Fourier measurement gives probabilities (2/3,1/6,1/6) for every such k in the declared positive convention; it cannot distinguish the surviving coordinate. The old record-projector read, rather than the stock Fourier read, exposes the actual outcome symbol; two different symbols identify the complement coordinate exactly. The original code exposes the separate record projectors, but it does not invoke a second same-instrument event and deposit/compare both labels endogenously. Thus neither the six-class code nor its needed pointer/carrier class read is a discovered physical actor.

### Why a finite quantum record is not by itself a continuous classical support record

The original full ambient covariant law of §131 has a continuum of possible first planes P. The record for a finite coordinate law is not a substitute for its Haar plane-label record. A useful exact boundary applies if the proposed next device receives only a finite-dimensional quantum record and carrier (including any fixed finite number of additional finite-dimensional copies), without a physically available continuous classical P label. Suppose a fixed POVM F produces a classical ray R in ambient C^3, allowing arbitrary quantum preprocessing incorporated into that POVM and a possible failure outcome. Its output effects admit a finite scalar dominating measure lambda(B)=Tr F(B), with total mass at most D, the dimension of the incoming joint finite Hilbert space. Every input quantum state's output probability is bounded by lambda on every measurable ray set.

For a Haar-random first plane P, the set of first planes containing any fixed output ray R has measure zero. By Fubini,

    integral_P lambda({R:R≤P}) dHaar(P)
        = integral_R Pr_Haar(P contains R) d lambda(R) = 0.

Therefore for almost every original P, lambda({R:R≤P})=0, and the next fixed device cannot output a classical R contained **exactly** in that P with positive probability on *any* finite-dimensional quantum input encoding that P. No assumption of orthogonality, linear dependence of program states on P, or absence of entanglement is needed for this finite-trace argument. It is specific to exact continuum-valued **classical ray outcomes** from a fixed finite quantum apparatus. It does not rule out returning an unlabeled quantum state whose support lies in P, retaining an already actual classical Haar outcome P, using a P-controlled device once that record is accessible, or the discrete finite coordinate law above. It also does not deny the original ambient face instrument's own continuous first outcome, whose labels are not constrained to an arbitrary unknown prior P.

For tolerance epsilon on squared leakage Tr[(I−P)R], a fixed ray R satisfies the leakage condition for Haar P with probability 2epsilon−epsilon², by the same Beta(1,2) overlap law of §131. The average success probability of any such finite apparatus is consequently bounded by

    Pr(leakage≤epsilon) ≤ min(1, D(2epsilon−epsilon²)).

For example D=9 gives a necessary epsilon≥1−sqrt(8/9)≈0.05719 to attain average unit success under this generic bound. This is a dimension-based bound, not an optimized achievable error or a lower bound on actual quantum output disturbance. It makes explicit why a continuous prior face label and a finite quantum representation of it are not interchangeable. If both original ambient classical labels P,Q actually exist and are jointly available, their intersection R can be computed geometrically as in §131. That is a different device with already available continuous classical P input, and the coarse outcome law is still P/2+R rather than the sharp relative 2R.

**Premise ledger:** INHERITED: original coordinate-plane instrument with given coordinate frame and CP amplitudes, original three-coordinate record projectors and uniform pin, original full ambient covariant law from December 2. DERIVED: original finite discrete same-instrument rank-loss probability 1/2 from prior rank2, rank-loss probability bound D_P≤P/2 for isotropic ambient normal laws and finite simultaneous equality geometry, exact word-state and support-class sufficiency, six-class minimal uniform-pin classical predictive record and conditional arbitrary-fiber 9D bound, explicit 9D isometric grouped-history code (conditional on coherent word custody), ordinary pointer-trace mismatch and fixed finite closed-unitary recurrence obstruction, original first-record Fourier blind control, finite-quantum-program classical relative-ray incidence and approximate dimension bound. CONDITIONAL: invoking original instrument again, original specified geometry, actual availability and retention of outcome words, coherent phase convention/custody for compression. SUPPLIED for diagnostics: finite tetrahedral comparison family, grouping operation and joint class read, hypothetical fixed finite quantum-to-classical next device. RULED OUT: same-instrument support descent impossible for every original law; finite discreteness alone guarantees it; matching maximal probability for every first finite isotropic plane permits nonorthogonal distinct normals; exact complete ordering required merely for predicting original coordinate law; same 9D compact full-history code plus ordinary pointer trace realizes original unread channel automatically; fixed finite closed unitary with unchanged observable can reproduce its infinite absorbing class decay; finite quantum record alone under a fixed POVM realizes exact Haar relative classical ray output almost everywhere. NOT_DERIVED: natural selection of a preferred coordinate frame or maximal-pruning law, nontrivial event invocation, endogenous domain-label delivery, physically executed record comparison/update. No independent review.

**Verification:** original CP normalization and finite isotropic-frame controls (168 cases), 2,226 nonzero or candidate word-segment controls across 8 depths, six exact predictive vectors, complete rank-change probability, 16 depths of original 9D grouped isometry and class CP matrices, original pointer-trace distinction, first record overlaps and Fourier probabilities, exact Haar incidence-band integral. Fubini and finite unitary recurrence arguments are analytic; numerical checks do not assert full physical invocation or original Python runtime replay. Standalone candidate 44,564 assertions PASS, maximum residual 2.4424906541753444e−15. Full local candidate replay 9,824,543 assertions PASS, maximum residual 2.842170943040401e−14.


## §133. Exact support pruning and noncommuting relational geometry are different physical conditional consequences

2027-01-01 UTC | Independent mathematical continuation; not independently reviewed. §132 established that the old finite coordinate-plane instrument has maximal conditional support descent among isotropic corank-one ambient laws. This pass tests the implications for the original noncommuting closure projectors. Maximizing the elimination of an occupied direction would select a commuting geometry that cannot express the original phase-sensitive word contrast. Conversely a noncommuting geometry can produce substantial change in the occupied support without another loss of rank. Exact rank-loss probability is not determined even by all finite-order geometric moment constraints. These conclusions do not prescribe an objective for Genesis or derive the occurrence of an interaction.

### Source and common conditional law

Re-inspected the old [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py), blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0, active_event_projectors() and full_qutrit_closure_amplitude(). Original ordered qutrit face normals are n0=z, n1=(z+x)/sqrt(2), n2=(z+x+u)/sqrt(3), and the original survivor amplitude is P0 P2 P1 P0 (active M=[[1/2,-1/3],[0,2/3]]). These ordered faces are not asserted to be a complete isotropic repeated ambient instrument. Also re-inspected original [ATOMIC_ACTUALIZATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/ATOMIC_ACTUALIZATION.md), blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6, which conditionally derives the d=3 Haar density (3/2) P rho P. Original finite coordinate_law is [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob 2b722dc944b0c36361265fcdc6e37bc2d841067b.

Consider exactly the common first-moment comparison class of §132: normal-ray probability measure mu on complex projective qutrit space such that integral |n><n| dmu(n)=I/3, with branch density (3/2) P_n rho P_n relative to mu, where P_n=I−|n><n|. This includes the archived original fully covariant Haar law and the original finite coordinate ensemble; any other finite law used below is a diagnostic comparison, not an adopted physical mechanism. For original uniform input I/3, the first event has density one relative to mu and leaves P_n/2.

Use independent **base-measure variables** n,m∼mu to calculate the complete conditional two-event distribution; actual outcomes are NOT declared independent. Write X=|<n,m>|². The old second branch probability relative to its base measure conditional on n is

    p(m|n)=(3/4)(1+X).

It integrates to one for every n by isotropy. Therefore actual joint expectation of a normal-pair function is the base-pair expectation weighted by (3/4)(1+X). These are derived conditional sequential laws of the original comparison class, not a claim of independent physical preparations or a self-invoking process.

### Exact pruning, support rotation and unchanged support partition the conditional repeat

Let L be probability of exact occupied-rank loss on the second branch; I_same the probability of the identical plane and unchanged state; R_move the probability of a different rank-two support. With the uniform first conditional state P_n/2 and the original ambient branch:

    L       = (3/4) Pr_base(X=0),
    I_same  = (3/2) Pr_base(X=1),
    R_move  = (3/4) E_base[(1+X) 1_(0<X<1)].

They sum to one. If X=0 the state is the normalized rank-one geometric intersection of the two planes. If X>0 the actual second output is rank two on P_m, with eigenvalues 1/(1+X), X/(1+X). If X=1 the prior uniform state is unchanged. Thus the existence of a geometric line of intersection is not by itself a reason that the physical state becomes that line; this explicitly includes all possible outcomes rather than selecting an attractive branch.

Isotropy implies E_base X=1/3. Define the exact positive nonorthogonality residue

    delta = E_base[(1−X) 1_(X>0)].

Since Pr_base(X>0)−E_base X=delta, the §132 rank-drop upper bound sharpens to the identity

    L = 1/2 − (3/4) delta.

Every positive base-measure set of distinct nonorthogonal normal pairs lowers L below 1/2. Equality holds exactly when X∈{0,1} almost surely. For a complete finite isotropic law, §132 gave the equivalent three orthogonal classes with total weights 1/3 each. No assumption that the system tries to maximize this quantity has entered its calculation.

### Noncommuting geometry trades off with support loss and purification, but increases geometric motion

For original ambient projections the exact squared commutator norm is

    ||[P_n,P_m]||_F²=2X(1−X).

Write C for its base-pair mean. Thus C=2(1/3−E_base X²). The elementary inequality X(1−X)≤(1−X)1_(X>0) yields

    L ≤ 1/2−(3/8) C.

A stronger bound using Cauchy–Schwarz on X 1_(X>0) is Pr_base(X>0)≥(E X)²/E X²=1/(3−(9/2)C), hence

    L ≤ (3/4)[1−1/(3−(9/2)C)].

These bound the *actual conditional loss probability* in this comparison class. Equality in the original coordinate bound L=1/2 requires C=0, not a phase-generating noncommuting projector arrangement. The maximum C itself is 1/3: the positive trace-one second moment Ω=integral (|n><n|)^{tensor2} dmu is supported in the six-dimensional symmetric tensor subspace, so Tr Ω²≥1/6, with equality iff Ω is proportional to the identity there. Since Tr Ω²=E X², this is the moment bound. Haar attains it; full covariance is not required for equality of that second moment alone.

There is a different exact consequence for geometric motion. On the ambient plane labels, define squared Frobenius displacement ||P_n−P_m||_F²=2(1−X), not a physical distance or clock. Its mean under actual original two-event outcomes is

    E_actual ||P_n−P_m||_F² = 1+(3/4) C.

For the *actual occupied support* S' of the second normalized state, the squared displacement from prior P_n is the same when X>0, but equals 1 rather than 2 on the rank-loss branch X=0, since S' is the contained rank-one intersection. Hence

    E_actual ||P_n−S'||_F² = 1+(3/4) C−L.

The old noncommutator mean increases the typical relative support displacement in the ambient law, while exact elimination of an occupied direction has the opposite relationship. Thus reducing rank fastest is not equivalent to generating the strongest change in geometry. These are exact mathematical geometry functionals of the conditional states; neither is asserted to be an independently established old single-event measurement.

Similarly the mean actual second-state purity is

    U=(3/4) E_base[(1+X²)/(1+X)].

The linear upper envelope of 1/(1+X) on [0,1] yields the identity

    3/4−U=(3/4) E_base[X(1−X)/(1+X)],

and in particular

    3/4−(3/8)C ≤ U ≤ 3/4−(3/16)C.

The original coordinate law maximizes this purity mean at 3/4 simultaneously with L=1/2. It is nonetheless the commuting case. The original Haar continuation from §131 yields higher plane motion but mean purity 6 log(2)−7/2 rather than 3/4, even though it conditionally changes the state on almost every next call. No need for irreversible rank descent has been assumed to recognize a geometric change.

### Identical low-order geometry does not determine exact pruning

For concrete comparisons, keep the same isotropic first moment and old conditional branch formula. In addition to the actual original coordinate law and Haar law, consider two supplied diagnostic normal ensembles. The tetrahedral diagnostic is as in §132. A second finite diagnostic consists of four mutually unbiased qutrit bases: the original coordinate basis and three bases with components

    v_(a,b)(k)=exp(2 pi i (a k²+b k)/3)/sqrt(3),
    a,b,k in {0,1,2}.

Use equal base weights on the 12 listed rays. Direct finite inner-product calculation gives X=1 with probability 1/12, X=0 with probability 1/6, and X=1/3 with probability 3/4. The first moment is isotropic, E X²=1/6, so its symmetric second tensor moment equals the Haar one by the equality condition above. Nevertheless the probability of exact occupied-rank descent is 1/8, whereas for Haar it is 0. The two laws agree on the pairwise second moment, average commutator and mean ambient-plane motion, but not on the physical conditional rank-loss event. This is a diagnostic existence proof, not a proposal to add those twelve rays to the actual user thesis.

| Conditional repeat law | Base E X² | Base C | Actual rank loss L | Actual same rank2 plane | Actual different rank2 plane | Mean squared occupied-support motion | Mean purity |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original coordinate | 1/3 | 0 | 1/2 | 1/2 | 0 | 1/2 | 3/4 |
| Tetrahedral diagnostic | 7/27 | 4/27 | 0 | 3/8 | 5/8 | 10/9 | 7/10 |
| Four bases diagnostic | 1/6 | 1/3 | 1/8 | 1/8 | 3/4 | 9/8 | 21/32 |
| Original Haar | 1/6 | 1/3 | 0 | 0 | 1 | 5/4 | 6 log(2)−7/2 |

### Stronger operational distinction: the same unread quantum channel has different actualized support histories

The finite four-bases diagnostic and original Haar law do not merely match the two overlap moments. They yield **identical unread maps on every qutrit matrix unit**, even with arbitrary ancillary entanglement and any sequence of fixed subsequent channel uses without the outcomes. Indeed

    Phi_mu(rho)=(3/2) integral (I−Q)rho(I−Q) dmu
               = rho/2+(3/2) integral Q rho Q dmu.

The second tensor moment Ω determines that last term (entrywise, each coefficient is an entry of Ω). For the Haar second moment Ω=Π_sym/6=(I+Swap)/12 the integral is (rho+Tr(rho)I)/12. The four-bases diagnostic has exactly this same tensor moment by the purity equality above, so both unread laws yield

    Phi(rho)=5rho/8+Tr(rho)I/8,
    Phi^n(rho)=(5/8)^n rho+[1−(5/8)^n]Tr(rho)I/3.

The original December 2 note already derives the Haar map; what is new here is its match by a finite diagnostic with a different actual conditional rank-descent probability (1/8 rather than zero). Equality as linear maps gives equality on extensions by identity channels and on arbitrary experiments using the unread channel with common chosen interventions, but not on access to the original outcome labels or instrument dilations. This is an exact instance in which the full reduced state evolution does not identify the original conditional support history, not just a comparison of aggregate scalar geometry. The historical records, if they are physically generated and retained, carry a distinction left out of the unread description. On the uniform pin the unread state is even stationary at I/3 while the conditional support laws differ. This is directly relevant to the Genesis question of what an informational record contributes beyond an evolving ensemble density; it does not make its production inevitable.

The exact atom of probability at orthogonality matters: no positive mass at X=0 can be inferred from these low-order averages. In fact this is not restricted to second moments. For any finite collection of continuous real geometric moment functions on projective qutrit space (including all tensor moment entries through an arbitrary fixed finite degree), their Haar expectation h belongs to the relative interior of the convex hull of the compact moment image. Otherwise a supporting affine functional, nonconstant on that affine hull and nonnegative on the image, would vanish in integral; continuity and Haar full support would force it to vanish everywhere, contradiction. Add to a finite-design diagnostic a sufficiently small positive mass epsilon on each of any prescribed pair of orthogonal rays: after assigning a total mass epsilon to their equally weighted moment vector m, the remainder target (h−epsilon m)/(1−epsilon) still lies in that convex hull for sufficiently small epsilon. Finite-dimensional convex representation then supplies a finite residual probability measure attaining it (a finite convex combination of moment points). This diagnostic matches **all specified finite moments exactly**, yet has positive base mass on orthogonal pairs and hence positive second rank loss. Haar matches the same moments but has zero probability of that event. Include the first moment in the list so that the instrument remains normalized. This is an analytic existence argument, not a derived physical replacement for Haar, not an implemented generator, and not a claim that equality of all infinitely many moments leaves the measure undetermined. Its significance is that no such finite set of geometric moment constraints by itself identifies the exact pruning law.

### The actual original noncommuting closure is not a complete three-outcome isotropic repeated law

The original old normals z,n1,n2 have pairwise squared overlaps 1/2, 1/3, 2/3 in order 01,02,12. So if any finite isotropic completion contains those rays with positive weights w0,w1,w2, their contributions alone imply

    C ≥ w0 w1 +(8/9)(w0 w2+w1 w2)>0,
    L ≤ 1/2−(3/4)w0w1−w0w2−(1/2)w1w2 < 1/2.

The old phase-bearing projectors cannot be kept as positively weighted atoms while attaining the coordinate maximal pruning condition. In the original actual ordered closure, K3 on the active plus/minus comparison yields probability difference 1/3, and the K4 survivor yields the opposite −1/3; every word of the old commuting coordinate-plane instrument is blind to this input coherence in the coordinate frame. These are known old effect relations reproduced here on the two actual geometries, not a claim that one geometry is physically preferable. The distinction relevant to Genesis is that a maximally pruning law drops this phase-dependent consequence, whereas the original noncommuting closure expresses it conditionally.

There is also a precise minimum-size boundary if one tries to treat the old three closure rays as positively weighted parts of a finite ambient isotropic instrument. Let S=sum_i w_i Q_i with Q_i=|n_i><n_i|. Its positive-weight Gram matrix is real with *strictly positive entries* since all three old normals have positive overlaps in the inherited phase convention. Their linear independence means S has the same nonzero eigenvalues as that square Gram. A strictly positive real symmetric Gram has simple largest eigenvalue (e.g. the Perron eigenvector theorem, or the Rayleigh quotient with strict positivity). For a complete isotropic law the residual T=I/3−S must be positive. A rank-zero or rank-one T would require the largest eigenvalue of S to equal 1/3 with multiplicity at least two, impossible. Therefore any isotropic finite law retaining all three original normals with positive masses needs **at least two additional nonzero rank-one normal contributions**. Closely related, three nonzero rank-one normals can form a full tight frame of three-dimensional space only if mutually orthogonal; the original ordered closure is not itself such a frame.

For an exact attainability diagnostic, set each old weight to w=1/(3 lambda_max(S0)), S0=Q0+Q1+Q2. The exact characteristic polynomial of S0 is

    lambda³−3lambda²+(3/2)lambda−1/6=0.

The three roots are approximately 0.15898389999, 0.43586652151, 2.40514957850. Thus w≈0.13859151893; total old-ray base mass ≈0.41577455678. The residual has rank two and eigenweights ≈0.31129951315 and 0.27292593007. Its two orthogonal eigenrays provide an exact five-atom completion of the first-moment isotropy relation; this proves the two-additional-ray lower bound is attainable, without claiming that the equal-weight choice or these extra outcomes are inherited. The remaining eigenrays depend on the original supplied nonorthogonal triple. No native face selector has been identified to supply them.

For this diagnostic, an exact integer check with 6S0 and the unnormalized old normals (1,0,0), (1,1,0), (1,1,1) gives Krylov determinants det[v,(6S0)v,(6S0)²v] equal to 12,24,−108 respectively. Since the eigenvalues are distinct, each original normal has nonzero projection onto each of the three eigenrays. The only orthogonal distinct pair in this five-atom completion is therefore its two added eigenrays. The exact second rank-loss probability is (3/2) times the product of their eigenweights, approximately 0.12744256373; the average commutator ≈0.12970489885 and squared occupied-support motion ≈0.96983611041. These are predictions of a comparison completion, not results of the original old ordered caller. No completion is imposed in the Genesis thesis.

### The narrower first-principles issue

There are two separate findings relevant to the distinction between information, geometry and physical consequence. First, conditionally on a second event, noncommuting informational geometry can force relative support motion and phase-dependent effect laws without compelling the destruction of another support direction. Second, neither these geometric relations nor finite-moment matching specifies every conditional physical consequence; exact orthogonality atoms matter, and the original ordered triple is not a complete finite ambient law on its own. This undermines an inference that a principle of "maximal pruning" would automatically generate the original noncommuting comparison geometry. No maximality, added atom, finite frame or time parameter has been accepted as a new primitive.

The remaining task is to examine an existing relational law that can tie the original active distinction to a subsequent event without supplying either an isotropic completion or the call itself. In particular, one needs to distinguish recovery of the original effect geometry (possible and quantified here) from establishing native physical availability of the ordered relative record/coupling. The inherited minimal-face identity endpoint from §131 remains admissible until a physical nontriviality requirement is actually derived.

**Premise ledger:** INHERITED: original uniform pin and original conditional corank-one covariant branch formula, actual coordinate-plane law, actual old P0,P1,P2 and K3/K4 ordered closure effects. DERIVED: exact pruning deficit, conditional probability partition, commutator/purity/support motion identities and bounds, second-moment extremality and its failure to determine exact rank loss, analytic finite-moment ambiguity, actual old phase contrast versus all commuting coordinate-word effects, exact equality of full unread CPTP maps for Haar and finite four-bases diagnostic despite different conditional support histories, exact minimum two extra normals in any isotropic finite completion including original triple and an attainability witness. SUPPLIED only for diagnostic comparisons: tetrahedral and four-bases ray ensembles, equal-weight old five-ray completion and its extra atoms; comparison class with first-moment isotropy instead of full covariance. CONDITIONAL: original preparation and invocation of the actual specified instrument (and any repeated call), physical access to relevant outputs. RULED OUT: maximal rank reduction under this isotropic model simultaneously retains noncommuting normal geometry; even the complete unread channel or matching an arbitrary finite list of continuous moments enforces Haar's exact pruning probability; old nonorthogonal triple alone is complete as a finite isotropic ambient law; interpreting a diagnostic completion as inherited from the old caller solely because it is algebraically constructible. NOT_DERIVED: actual law selects any extremum, creates extra rays, compels invocation or makes a physical record response necessary. No independent review; no broad claim that time, gravity or Genesis origin has been derived.

**Verification:** exact old normal/closure source matrices; 194 direct pair controls of original and diagnostic ensembles; complete conditional outcome probability, rank/support and purity identities; exact isotropy, commutator, Cauchy bounds and extremal second-moment comparison; characteristic polynomial, integer Krylov determinants and residual completion controls; original phase-sensitive versus commuting word laws; Haar moment quadrature and all 9 unread matrix units with 8 repeated-map depths. The finite-moment argument uses analytic convex geometry, not statistical sampling. Standalone candidate 3,240 assertions PASS, maximum residual 3.6914915568786455e−15. Full local candidate replay 9,827,783 assertions PASS, maximum residual 2.842170943040401e−14.

## §134 — The archived weak and sharp event laws are different readings of one original quantum writer; its existing receiver can erase the distinction

**Boundary:** first unsupported arrow is selection/execution of the reader on the original retained quantum token. No external trigger, selector, receiver or physical time is supplied to resolve it. This is a source-bound comparison of two old mathematical mechanisms, not a new native interaction or claim of novelty versus quantum instrument theory.

**Pinned sources.** [PR358 paired writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9 (functions F, op, token, writer, pair, alg and A0); [original weak ray](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65 (effect, kraus); [Dec 2 primitive actuality](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/ATOMIC_ACTUALIZATION.md), blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6, §§3–5; [PR365 original receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d (archived controlled U, five original legs and repeat). Raw source is the same unprojected source used in §§126–128 of this paper. PR365 supplies its eta=.5 caller, not the eta=5/6 setting used here; matching at the latter is a mathematical choice of the *inherited parameter family*.

### One actual original writer, three physically inequivalent conditional laws

Use the actual orthonormal Hermitian operator coordinates F0=I/sqrt(3), F1,...,F8 (traceless). At eta=5/6 the original formula kappa=(sqrt(1+2eta)−sqrt(1−eta))²/12 gives kappa=1/8. Its stacked isometry V has blocks A0=sqrt(2) F0 and Aj=Fj/sqrt(8) for j>0 (the use of A0 for a block here is distinct from the projector called A0 in paired.py). Its original unread map on every matrix unit, hence with arbitrary untouched reference, is

    Phi(rho) = (5/8)rho+(1/8)Tr(rho) I,

exactly the Dec 2 corank-one law from §5 of the old note.

Let Q=|q><q| be an original projective ray and use the actual original token coordinates op(M). The original token is

    v_+(q)=op( I/(3sqrt(3)) + 2(Q−I/3)/sqrt(3) ).

Define on the existing token space the scalar projection Pi0=|F0><F0| (the original paired.py generator A0 is Pi0⊗I_carrier). For any relative phase theta the following read vectors use only that space:

    v_theta(q) = op(I/(3sqrt(3)) + 2 exp(i theta)(Q−I/3)/sqrt(3))
               = [Pi0+exp(i theta)(I−Pi0)] v_+(q).

They are unit vectors; the original Haar POVM has density 9|v_+><v_+| and resolves I9 (traceless isotropic moment and scalar weight 1/9). Conjugation by the displayed unitary preserves that exact resolution for every theta. Applying the original writer, not a new carrier generator, gives the contraction

    3(<v_theta|⊗I)V = K_theta(Q)
                     = [(2−exp(−i theta))I+3exp(−i theta)Q]/sqrt(6).

The coefficient at F0 follows directly from sqrt(2) and scalar token coordinate 1/3; the traceless coefficient from 1/sqrt(8). Thus

    K_0(Q)=(I+3Q)/sqrt(6)=the original weak_ray.kraus(Q,5/6),
    K_pi(Q)=sqrt(3/2)(I−Q)=the original Dec 2 corank-one branch amplitude.

At theta=pi the original token scalar/traceless reflection 2Pi0−I sends v_+ exactly to v_−=op((I−2Q)/sqrt(3)). No extra Hilbert space is necessary for this instrument-level relationship. The scalar projector already occurs in the original PR358 algebra; the phase transform is an algebraically available reflection of that projector, NOT an established invocation of such an operation or inherited selection of a reader.

For c=cos(theta),

    K_theta† K_theta = [(5−4c)/6] I + [(3+12c)/6] Q.

Consequently all theta have the same unit-density q record on the uniform pin I/3 and the identical unread evolution of *all* states above; nevertheless:
- theta=0 has eigenamplitude magnitudes sqrt(8/3),sqrt(1/6),sqrt(1/6), leaving every faithful input full rank.
- theta=pi has magnitude zero on Q and sqrt(3/2) on its complement, taking every faithful input to rank two.
- cos(theta)=−1/4 gives K_theta†K_theta=I, i.e. every outcome-conditioned operation is unitary and the q outcome density contains **no input information whatsoever**, even for arbitrary nonuniform inputs.

For every other theta the amplitude is nonsingular: the Q eigenvalue is (2+2 exp(−i theta))/sqrt(6), the complement eigenvalue (2−exp(−i theta))/sqrt(6). Only theta=pi is proportional to a proper projector. Thus the old atomic repeatability plus proper support-loss requirement identifies this reader phase *within this orbit*, but neither the stationary uniform state, covariance, complete CP instrument, the original isometry, nor identical unread evolution prescribes that requirement. The trace-nonincreasing repeatability theorem concerns a normalized branch amplitude, not literal idempotence of the Haar density with weight 3/2.

All weak and sharp effects are rank one on the token, but their rays are never identical: same scalar coordinate fixes the global phase, requiring Q+R=2I/3 if a weak ray and a sharp ray coincided, impossible since two rank-one projectors have sum of rank at most two. There is no common classical joint POVM refinement of both complete readouts. Indeed, disintegrate any putative joint positive operator measure with respect to its scalar trace measure; the two rank-one marginal densities force each positive conditional contribution to have range in both of the marginal one-dimensional ranges (positivity, tested on the orthogonal complements). Their intersections are all zero. This is incompatible with a nonzero normalized total measure. It is not enough to tell the same original token that both decompositions are available; a choice of actual read remains an obligation. This does not deny a coherent apparatus for comparing different possible reads or a completely different joint quantum output.

### The actual old receiver provides a stronger adverse control: the same complete record, but different retained carrier coherence

Use the original raw source on pointer P and old receiver S, in the ordered basis (z,x,u). The two source vectors a=|x,n2>, b=|u,z> have covariance on their orthonormal span [[9,-2sqrt(3)],[-2sqrt(3),5]]/14. The original controlled transports map n2 to z in the x-pointer sector and leave z fixed in the u-pointer sector; the matrix U is exactly that in §126, from the PR365 caller. Let rho denote this full source. Substitute K_theta for the old weak member at the matched setting eta, and run the *unchanged* archived U and five S-only receiver legs (same old operation sequence is supplied as an already-realized test; no new S read is introduced). The q density is

    p_theta(q)=(5−4c)/6 + (3+12c)r/6,
    r=Tr(Q rho_P)=(9|q_x|²+5|q_u|²)/14−(2/7)Re(conj(q_x)q_u).

For each theta, the original E2=|u><u|/3 event has the same unnormalized joint density:

    p(q,K2) = [(9/14)|q_z|²|q_x|²+|q_x|²|q_u|²]/6.

This follows because only off-diagonal pointer moves expose the S component at u, with modulus |3 exp(−i theta)/sqrt(6)| independent of theta, and the contributing branches have one source component per pointer value. More generally **all four non-K0 flags** have unchanged joint density for every theta. In the expansion of K_theta rho K_theta†, the Q rho Q term has fixed coefficient |B|²=3/2; the other terms have at least one unmodified original pointer leg. Under the archived U that unmodified source leg maps S to z, and K1,...,K4 all annihilate z. Thus only K0 can carry the phase-reader difference through the total q density. The full old q+receiver record therefore has exactly the same total variation discrimination between phases as the q record alone; later repeated old S calls cannot repair a branch difference destroyed at the first S read.

In particular take the original ray-label test q=(z+x+i u)/sqrt(3). Then r=1/3, all theta have matched density 1, and all five original S flag probabilities agree between the old weak, old sharp, and unitary-read cases:
    
    (415/504, 43/1008, 23/756, 907/18144, 971/18144)
    ≈ (0.823412698412698, 0.0426587301587302, 0.0304232804232804,
       0.0499889770723105, 0.0535163139329806).

But before those five old legs, the conditional reduced S density difference between the original weak and sharp readings is exactly

    Delta = [ [0, 4i/21, 4i/21],
              [−4i/21, 0, 0],
              [−4i/21, 0, 0] ].

To derive it, K_0 rho K_0†−K_pi rho K_pi† = −(4/3)rho+2{Q,rho} (with Q acting on P). Under U the diagonal contributions go to z; the cross terms in the x and u sectors involve v=U_x z=(z−x−u)/sqrt(3) and n2=(z+x+u)/sqrt(3), with gamma=−sqrt(3)/7. The diagonal difference is 4(r−1/3)|z><z|, and the remaining z-to-x,u entries are (4i/7)Im(q_u conj(q_x)); substituting q gives Delta. Its nonzero eigenvalues are ±4sqrt(2)/21, hence trace distance 4sqrt(2)/21≈0.269374. Yet K0 projects onto z and K1,...,K4 annihilate z, so **K_l Delta K_l†=0 for every old branch**, not just equality of a selected outcome statistic. This means every later receiver-only word using this unchanged original instrument is also blind to the difference, even if one retains all old flag records. At the moment of the old comparison a sizable record distinction resides in the actual receiver's coherent state, but its original read interface destroys rather than reveals it. The source association was preserved in this calculation; there is no supplied replacement measurement, swapped receiver or new detector.

These are two independent levels of insufficiency: the unchanged unread writer cannot select its conditional event law, and the unchanged old receiver, even on the same matched q occurrence, cannot identify which of the contrasted laws produced its coherent input. This does not make physical readout impossible in principle. It specifically isolates the remaining question: can an existing source-bound retained comparison put the z-reference coherence into an originally accessible old flag *before* the old receiver annihilates it? If so it would remove an actual record-access premise; if not, a distinguishable physical continuation cannot be inferred merely because the underlying state and both conditional histories differ.

**Premise ledger:** INHERITED: actual PR358 writer/weak token and scalar projection; its parameter family; Dec 2 proper atomic projector amplitudes, covariance and conditional law; PR365 actual raw source, original U, full old S leg sequence. DERIVED: exact equivalence of the unread maps, common original isometry and token-space read orbit for both actual historical amplitudes, unitary/no-information branch family, uniqueness of corank-one phase in this orbit, disjoint rank-one readouts (no joint classical refinement), exact q+old flag law invariance beyond q-only information, same-density same-all-flags witness with 4sqrt(2)/21 actual S coherence distance and equality of all later old receiver-only words. SUPPLIED/CONDITIONAL: setting eta=5/6 (chosen to match old laws, not physically derived); actual source preparation and original caller execution; selecting any particular reader phase/record occurrence. NOT_DERIVED: physical phase operation/selection, native occurrence of any event, routing before first read or required access to a different physical operation. The source-matrix computation is a reconstruction on pinned formulas, not full original Python runtime execution or independent peer review. No claim of a new physical law, spacetime, gravity or unique physical continuation.

**Verification:** 45 actual/diagnostic rays, seven token phases, all nine matrix units of the original unread channel, full 9D operator basis and Haar token POVM (exact polynomial quadrature), all five archived receiver flags plus full branch matrices at the matched witness. Standalone matrix controls: 19,469 assertions PASS (maximum residual 2.886579864025407e−15). Full candidate replay: 9,847,252 assertions PASS (maximum residual 2.842170943040401e-14).

## §135 — The existing recontact mechanism releases an old receiver distinction that its own repeated read destroys

**Target:** §134's exact same-record counterexample, not a new read or proposed S phase gate. Examine whether a subsequently inherited operation can make the matched first source history consequential. The earliest remaining premise is actual invocation of that recontact while the original joint association is still intact.

**Original source:** [PR367's recontact_observability/audit.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6. It uses the *same* original PR365 controlled transport U, actual weak_ray.kraus(Q,.5) (including complex q), nine concrete weak-ray probes, the native receiver E2, and actual repeated unread writer then U. The source certifies conditional full joint observability, but does not establish the input history, intrinsic invocation, or selection. §134 explicitly supplies the first weak-vs-sharp source occurrence at eta=5/6; the following recontact is at the historical stock eta=.5, not at a newly fitted strength. We reuse the full original five-leg PR365 outcome law, not just E2. The sole preparation is the same supplied raw source from §§126,134, and the exact matched first label q1=(z+x+i u)/sqrt(3). No fresh independent copy is inserted. Evidence and original source pins for the first event and receiver appear in §134.

### Exact unread all-depth obstruction; the existing quantum carrier has not become a classical reference

Write R+ and R− for the full pointer×S states immediately after §134's first original matched call and its controlled U, and D=R+−R−. Both have trace one. The previous section obtained reduced S difference with the z-to-x,u entries 4i/21. Keeping the actual pointer blocks, with block indices z,x,u, gives

    D_zz=0,
    D_xx=D_uu=[[0,2i/21,2i/21],[-2i/21,0,0],[-2i/21,0,0]],
    D_zx=[[A+i B,0,0],[-i B,0,0],[G,0,0]],
    A=sqrt(6)/7, B=sqrt(6)/21, G=sqrt(3)/7.

All blocks have zero compression onto z-perp on both sides. This follows by expanding the original branch difference −4rho/3+2{Q1,rho}: each term has an unmodified source leg and that leg maps under first U to old z. Directly substituting the original raw source, original U and q1 yields the displayed exact blocks. In particular all diagonal pointer blocks are purely imaginary antisymmetric in the old real frame. The original unread pointer channel at eta=.5 acts by

    W(D)=(7/8)D+(1/24)I_P⊗Tr_P D.

Its diagonal blocks mix only the diagonal blocks. Controlled U separately conjugates each of these blocks by a real orthogonal U_i, preserving pure imaginary antisymmetry. By induction, *every number* of the actual old unread W→U recontacts stays inside this diagonal-block subspace. All five final S flag effects are real, so trace against the reduced imaginary antisymmetric difference is zero for every flag. This proves all-depth indistinguishability for the specified original unread recontact sequence; it is not a claim about every quantum interaction. The exact unread source is not physically compelled to make the retained distinction readable.

### The same original writer, conditioned on its own next record, exposes the receiver distinction

Consider the actual continuous weak-ray read of the second stock writer. Its amplitude is

    M(Q2)=(I+Q2)/sqrt(2).

No new gate on S is supplied. For any second q2, applying the selected M on the original pointer while retaining its association with S leaves a difference whose S block compression onto z-perp is still zero (each old block has that property, and the local pointer operation forms linear combinations of those blocks). Therefore a five-leg S read at that point, without the second U, reports zero difference in K1,...,K4 and reports only the second q density difference in K0. This does not provide anything beyond the q record alone.

Now perform the same old archived U on that second pointer-writer output, as in PR367. To distinguish a real receiver consequence from just different frequencies of q2, use the balanced original ray family

    q2(phi)=(z+exp(i phi)x)/sqrt(2).

For these rays the trace of the matched-first-history difference after the second M is exactly

    m(phi)=(3/2)(A cos(phi)−B sin(phi)),

from the original D_zx trace; the diagonal-block trace difference was zero. Thus the second outcome q2 has identical density for the two histories at the two opposite phases with tan(phi)=3. One diagnostic is

    exp(i phi*)=(1+3i)/sqrt(10),
    q2*=(z+((1+3i)/sqrt(10))x)/sqrt(2).

This ray is a diagnostic point of the *existing continuous original weak-ray outcome family*; it is not a new prescribed outcome or a claim that the original system selects it. The same case is then analyzed over an open set of actual outcomes rather than postselecting this point.

At the matched q2*, the real part of the diagonal-block cross contribution after M has coefficient 3/8, with real vector

    w=(sqrt(6)x+sqrt(3)u)/(7sqrt(10)),
    H=|w><z|+|z><w|.

All contributions from the original diagonal pointer blocks are purely imaginary and do not affect the real receiver probabilities. For the second controlled U the exact real reduced S difference is therefore

    Re Delta_S = (3/8)(U_z H U_z^T + U_x H U_x^T).

This can be obtained without numerical optimization: the balanced ray has M_zz=M_xx=3/(2sqrt(2)), M_zx=exp(−i phi)/(2sqrt(2)), so each relevant diagonal block gains (3/8)(exp(i phi)D_zx+exp(−i phi)D_xz); the real part of exp(i phi*) times the z component of D_zx vanishes by the matching equation. Use the exact unchanged U_z and U_x from §126. The original K0 and K2 joint density differences are

    g0 = (5sqrt(6)+2sqrt(3))/(56sqrt(10)) = 0.0887219368074598...,
    g2 = −[(1/sqrt(3)−1)sqrt(2)+(1+1/sqrt(3))]/(56sqrt(10))
       = −0.00553191510891244....

For g0, the effect |z><z| gives 3/8 times w_x+2(w_x+w_u)/3, hence the positive result. For g2, the old effect is |u><u|/3; the z transport contributes zero since (U_z z)_u=0. The x transport gives −t[(t−1)w_x+(t+1)w_u]/8 for t=1/sqrt(3), which gives the expression above. The other old flags have negative differences at q2*; direct evaluation on the original five effects gives

    (0.08872193680746,−0.03606309574036,−0.00553191510891,
     −0.03466250904106,−0.01246441691712).

Both second q outcome densities are 1.022227547718... (Haar density, not discrete probability). Thus the old five flag *conditional* law differs in total variation by 0.0867927468845 (about **8.679 percentage points**), equal here to the original K0-vs-rest comparison. In contrast, both first q and second q densities coincide and all original flag distributions measured before the second U coincide; on the same original first history, the old receiver itself reports additional distinguishing information following the second actual archived comparison. This is strictly stronger than the prior §134 result of merely finding hidden coherence with a newly chosen measurement.

### It is not necessary to select the diagnostic q2*

For each allowed q2, let g(q2) be the difference in the existing K0 joint density and m(q2) the second writer's outcome density difference, retaining the given matched q1. The complete old q2+K0-vs-rest record's total variation relative to q2 alone increases by

    integral [|g|+|m−g|−|m|]/2 dmu(q2).

At q2* the integrand is g0>0. It is continuous, giving strict gain on an open set of positive Haar measure. For an explicit admittedly conservative lower bound, let epsilon=g0/8. The trace norm of D is at most 2; every actual weak M has operator norm sqrt(2), and ||M(Q)−M(Q*)||=||Q−Q*||/sqrt(2). Therefore the change of either binary outcome's signed joint density, including after U, is bounded by 4||Q−Q*||, where the norm of the projector difference is its operator norm. On the projective ball ||Q−Q*||≤epsilon, g≥g0/2 and m−g≤−g0/2. The local TV gain is at least g0/2. For Haar qutrit rays the mass of that ball is epsilon^4, since |<q,q*>|² has Beta(1,2) density. Thus

    TV(q2,K0 or not) − TV(q2) ≥ (g0/2)(g0/8)^4
                              ≈ 6.7106583×10^(−10) > 0.

The lower bound is very loose, not a predicted average size and not the conditional 8.679-point value. It proves a gain for the complete continuous outcome law, including all second q2, with no postselected q2 or chosen basis. By continuity the same strict inequality also holds locally in q1 near the matched q1, hence the full common q1,q2,flag joint law of the two candidate instruments has strictly greater distinguishing power than q1,q2 alone: at the matched pair the binary signed densities have strictly opposite signs, so this persists in a product neighborhood of positive joint Haar reference measure. If q1 is discarded, their first unread joint channel is identical, and no fixed later sequence can distinguish it; if q2 is discarded after the matched q1, the all-depth proof above applies. This exact difference between retained and discarded record laws is central to the thesis. Neither theoretical existence of q records nor a mathematical ability to perform a read proves that they are physically accessible in the native scenario.

No new S receiver, complex calibrated S gate, selected physical event, force law or external time has been introduced. The existing recontact route on the same carrier can expose the distinction *when it is invoked with the original association and the record retained*. It does not show that information itself compels that invocation or preservation. The remaining first unsupported arrow is the actual source-bound continued use of the original coherent pointer×S association together with its own q record, before the existing receiver has erased it. The old repeated S-only call is proven insufficient; the old repeated joint unread call is also proven insufficient. The selected-outcome joint instrument with all labels retained is the relevant existing alternative. Next investigate the original writer's retained quantum pointer token: can its unchanged physical record naturally enable the second recontact while ensuring the distinction is still source-bound, instead of handing the selected classical q label or intermediate joint custody to the caller?

**Premise ledger:** INHERITED: same original matched first source construction of §134, actual PR367 eta=.5 continuous weak ray family, archived controlled U, original recontact caller's unread pointer map, PR365 exact S-only original legs/E2. DERIVED: exact common diagonal-block invariant and full unread all-depth receiver blindness; before-U all non-K0 signed densities zero even with the second selected writer; matched two-label q2 diagnostic with exact existing receiver response, opposite signs and 8.679-point conditional distinguishability; strictly positive complete continuous-record gain beyond q-only, without q2 selection. SUPPLIED: first strength match, source preparation/initial call, recontact while original joint association survives, access to retained q1 and q2 records. CONDITIONAL: the existing original selected branch occurrence law. NOT_DERIVED: native recontact invocation, actual record custody or why a correspondence happens at all. These are pinned source-matrix derivations and numerical replay, not historical Python runtime or independently reviewed native physical milestones.

**Verification:** exact old block identities and all-depth invariant, direct controls to depth 16 of unread recontact, each of the nine archived probes, complete old receiver flags before/after second U, matched ray and 64 balanced-ray phase checks against explicit analytic matrix. Standalone 2,824 assertions PASS (maximum residual 8.881784197001252e−16). Full candidate replay 9,850,076 assertions PASS (maximum residual 2.842170943040401e-14).

## §136 — No early classical label is needed for the existing recontact: the original quantum records hold the joint evidence until a late read

**Target.** §135 still supplied the first and second resolved outcome labels before the respective carrier calls. Can the original coherent writers themselves retain that information without those early reads? Distinguish elimination of mathematical dependence on an early outcome from the unearned physical continuation and custody of records.

**Pinned provenance.** [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9: original 9D Hermitian operator coordinate writer, actual token formula, paired record and scalar projector. [Dec2 record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob 2b722dc944b0c36361265fcdc6e37bc2d841067b: isometry_from_kraus, record_projectors, dephase_pointer, pointer_probabilities and parameterized fourier_matrix(dimension). [PR367 recontact audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6: original stock second writer and repeated controlled U. PR365 immutable source and old five-leg S effects as in §§134–135. The recontact source explicitly implements the unread writer by a pointer partial trace; it does not retain both coherent environment tokens before S read. The following construction uses original writer isometries in place of that unread reduction, retaining their original outputs *conditionally*; it is not claimed to be the historical PR367 executable.

### The two retained quantum tokens supply the earlier labels without classical feedforward

Denote the first original PR358 isometry of strength eta=5/6 by V1, with 9 native token blocks A_i, and the second stock eta=.5 by V2, with blocks B_j in the same original Hermitian basis F0,...,F8:

    A0=sqrt(2) F0, Ai=Fi/sqrt(8) for i>0;
    B0=sqrt(8/3) F0, Bj=Fj/sqrt(24) for j>0.

Here each block on the original pointer P is tensored with I_S. In the original PR367 actual controlled U the controls are the pointer values, not outcomes of an earlier q record. The composed isometry to T1×T2×P×S is

    W = sum_{i,j} |i>_T1 |j>_T2 ⊗ U B_j U A_i.

It is an isometry since both original stacks satisfy sum A_i†A_i=sum B_j†B_j=I, so no reset, copying of an earlier quantum state, or extra detector is needed to form the two actual writer outputs. There is no inserted classical conditional gate between them. Note that *keeping* both of those outputs through the original calls is still a supplied hypothesis rather than something their existence alone guarantees.

Let v1(q1,theta) be the original token read orbit of §134, and v2(q2,0) the original stock weak token vector. Both original continuous read densities are 9 times the corresponding rank-one projector. For either reading order, a late contraction of W on the two original tokens equals

    9(<v1|⊗<v2|⊗I) W
      = U K_stock(Q2) U K_theta(Q1),

which is exactly the two-call amplitude of §135. The original final receiver effects still act solely on S. The same proof holds for arbitrary initial P×S input (including an untouched quantum reference) and arbitrary two token read vectors, with their individual measurement density normalizations. This follows by linearity/factorization, not by optimization or matching a single scalar. The two token measurements also commute with the final S flag read because they act on different systems. Classical q1 and q2 therefore do not have to exist *before* the archived interactions for their full joint record law to be recovered. The physical interactions are still assumed to occur and the original tokens must be retained coherently. This removes a specific early-read/feedforward premise, not the first-actor premise.

There is an equally important negative result. Without reading T1, K_0 and K_pi are not distinct physical states of W: both are alternative decompositions of the **same original quantum isometry**. If the first scalar/traceless block of T1 is dephased, the two first read effects 9|v_+><v_+| and 9|v_-><v_-| have the same block diagonal part for every q1; their difference is exactly the cross-block coherence. Thus any downstream record, including the late T2+S outcome, is insensitive to the alternative first reading when that coherence is lost before the read. A later assignment of a rank-two conditional past event does not, on its own, establish that an objective rank-loss event occurred before the read. This is the precise separation between conditional histories and compulsory physical actualization in this original model.

### The original second token is more than its classical Kraus index

Fix the same matched first q1=(z+x+i u)/sqrt(3) of §135. Let R+, R− be the two trace-one P×S conditional states immediately after first U, D their difference. Keep the original second token with no classical resolve and run the same original U. For each existing old receiver flag l, the difference in the unnormalized second token density has entries

    [G_l]_{jk} = Tr[(I_P⊗E_l) U B_j D B_k† U†].

The complete joint second token/effect record has five such Hermitian matrices (their sum is the second token marginal). All nine diagonal elements of every G_l are exactly zero, not merely small. To see why, F0,F1,F2 are diagonal; each of F3,...,F8 is a monomial partial matrix with at most one nonzero entry per row and column. For each fixed j a diagonal P block of B_j D B_j† comes entirely from a single diagonal P block of D, or is zero. Its scalar multiplier is real and nonnegative, so §135's purely imaginary antisymmetric diagonal-block invariant is preserved. The unchanged U is real and controlled on P; all real E_l are blind. Thus measuring the original Kraus-record coordinate j (or retaining a completely dephased token) leaves **the entire joint j+S flag law** identical for the two matched first histories. This is an all-outcome proof, not a selected dark flag. It is specific to the original F ordering, amplitude family and matched source history.

But the G_l have nonzero off-diagonal entries, including scalar/traceless cross terms and terms wholly within the traceless sector. The original Dec2 generic dilation helper explicitly defines a Fourier matrix for any integer dimension and pointer_probabilities for a supplied basis. Evaluate that *unchanged formula* at the original second token's dimension 9, in the actual PR358 F0,...,F8 order. This is a fixed source-independent read of the existing token, not selection of a later q2 label. The archival helper was not shown to be called on this second token; using it here is a conditional interface choice, not a new physical operation derived from Genesis.

With f_k(j)=exp(2π i j k/9)/3, the old token+receiver complete discrete outcome law difference is g_{kl}=f_k†G_l f_k. The original basis read alone has TV=0, yet the Fourier formula gives (for the matched first record):

    TV(all 9 Fourier indices alone)            = 0.06907367930557...
    TV(all 9 Fourier indices and all 5 flags)   = 0.08262112240332...
    extra old receiver distinction             = 0.01354744309775....

The entire joint read gains about **1.355 percentage points over the fixed second-token read alone**, without asking for a particular q2. The numerical totals are finite direct matrix evaluations of the exact original root-of-unity Fourier formula, not optimized read choices.

For an exact rejecting control, the uniform Fourier column k=0 has vector entries 1/3. The five output differences are calculated in the number field Q(sqrt2,sqrt3) using the displayed W and the original E_l (each row below lists coefficients of 1,sqrt2,sqrt3,sqrt6 in order):

| old flag l | coefficient vector for g_(0,l) | numerical value |
|---|---|---:|
| 0 | (431/40824, −853/81648, −251/40824, 55/27216) | −0.009916322096617 |
| 1 | (137/20412, −277/163296, −125/81648, 19/54432) | +0.002516112193006 |
| 2 | (215/122472, −241/244944, −1/8748, −29/81648) | −0.000703950693897 |
| 3 | (3457/734832, −6511/2939328, −719/1469664, −95/979776) | +0.000486935060467 |
| 4 | (4055/734832, −4259/2939328, −1867/1469664, −37/139968) | +0.000621275744744 |

Their sum is approximately −0.0069959497923; the first row negative and second positive already prove strict gain for the full Fourier joint record beyond Fourier index alone by the triangle inequality. The exact rational coefficients and signs, including radical square brackets, are verified with BigInt arithmetic in the field, rather than inferred from rounded values. In particular positive contribution in column 0 alone is at least g_(0,1)>0. The ratio here is not the §135 selected-q2 conditional 8.679-point witness; it is the advantage of the full fixed discrete read without selecting any second outcome.

### Which original information is necessary?

Dephasing T1 between scalar and traceless sectors makes the two first reading choices identical for every q1 and all later tests, as proved above. By contrast it is not necessary to preserve *that same* cross-sector coherence in T2 once the first record has been resolved/conditioned. Apply the exact block pinching T2→Pi0 T2 Pi0+(I−Pi0)T2(I−Pi0) (using the existing scalar decomposition of the old record). This is another adverse control, not an inherited event. It retains the traceless-sector off-diagonals but not the scalar/traceless cross block. The same Fourier+flag test still gives:

    TV(Fourier only) = 0.02602066099664...
    TV(Fourier and old flag) = 0.02861764040823...
    incremental flag distinction = 0.00259697941159... > 0.

If T2 is fully dephased in the original operator-coordinate basis then all G_l diagonals vanish as above, and even the complete recontact record has TV=0. Thus the informational distinction that must remain coherent depends on the position of the token in this original history. The first read distinguishes relative scalar/traceless phase; the second comparison can recover some evidence even from traceless/traceless coherence after loss of the scalar cross term. This is a concrete, source-bound example of consequential relational retention: not every distinction needs to be retained for a subsequent distinction to become accessible, but the old record cannot be reduced to its classical index without erasing this consequence. It is not a universal law of optimal retention or proof that nature selects a preservation pattern.

**Premise ledger.** INHERITED: original V1/V2 block formulas and native outputs; PR358 original token read and scalar projector; PR367 U and stock recontact formula; old S effects; Dec2 parameterized DFT and coordinate-record read formula. DERIVED: exact two-writer isometry and late token contraction equality for both read orders and arbitrary input, elimination of necessity of early classical labels or q-dependent control; exact necessity of first scalar/traceless coherence for comparing opposite readers; all second coordinate+flag differences vanish under old Kraus-basis dephasing; exact nonzero fixed Fourier read joint gain and positive partial block-coherence control. SUPPLIED: first matched source and strength, actual two calls and retention of both original outputs, use of independently derived recorded token read and Fourier formula on that token, custody before physical read; second token block pinching as a diagnostic. NOT_DERIVED: why either writer or U is invoked; original PR367 does not preserve both tokens by itself; actual first phase choice or objective temporal past event, native physical reader access, or physical origin. No new receiver S operation, no extra third state, prescribed time, or imposed optimizer. This is conditional source-matrix mathematics, not an independently reviewed native milestone.

**Next:** Now that both token labels are deferable, determine the exact intrinsic dimension needed for their joint record under the original two calls. The two original writers have 81 labeled block products, but a smaller actual span may arise from U's existing controlled structure. Test that on the full input and original rank-two source, and whether any inherited custody/quotient preserves the late original record effects without handing a separate compressor or dynamically selected event. This addresses what the original relationships require to be retained rather than how to prescribe the retention.

**Verification:** complete 81-block original isometry, both late token contraction orders on original matched and diagnostic rays, three first reading phases and eleven fixed/continuous second token vectors; full nine-by-five Fourier and coordinate outcome records, exact original G_l diagonal blindness, scalar/traceless pinching controls. Independent exact number-field reconstruction within the same GPT verifier of the uniform Fourier column's five signed expressions and rational root/sign bounds. Standalone 50,367 assertions PASS (maximum residual 1.3322676295501878e−15). Full candidate replay 9,900,443 assertions PASS (maximum residual 2.842170943040401e-14).

## §137 — The original repeated quantum comparison has a bounded joint record dimension, but its small record cannot preserve independent local read algebras

**Target:** quantify exactly what the original relationships require to be coherently retained, rather than prescribing memory capacity, compression, or number of physical events.

**Source continuity.** Use the unchanged original PR358 writer blocks and PR367 controlled transport from §§134–136 (immutable source files: [paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), [recontact audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py)). First writer at the matched supplied eta=5/6; all subsequent writers stock eta=.5; every writer isometry has nine blocks spanning M3 on pointer P, one scalar and eight traceless directions with nonzero coefficients. Original controlled U is diagonal in P and acts on old S by U_z,U_x,I. Each repetition of writer plus U is the archived operation type, not a claim that the old caller retains the joint tokens or compels repeats. Original rank-two raw source (x⊗n2,u⊗z) with covariance [[9,−2sqrt3],[-2sqrt3,5]]/14 as in §134. Read effects are exactly the old token vectors and old S flags of §136.

### Exact joint support of two original events

For first token T1 and second T2, we had the exact stack

    W = sum_{i,j}|i>_{T1}|j>_{T2}⊗U(B_j⊗I) U(A_i⊗I).

Write E_ab=|a><b| on P and U_k for the corresponding one of the three original controlled blocks. Since each set of nine original A_i, B_j is a basis for all of M3, their two-call product span is the same as the one spanned by

    U(E_ak⊗I) U(E_lb⊗I)
      = delta_(k,l) U(E_ab⊗U_k).

The three U_k are linearly independent: U_z has a nonzero z–x off-diagonal and zero z–u entry, U_x has both z–x and z–u entries nonzero, I has neither. Thus the stack of Kraus operators spans exactly 9×3 = **27** directions, not the 81 nominal combined labels. Equivalently, 27 is the exact Choi rank of the joint two-call unread P×S channel on arbitrary joint inputs (the output U is a common unitary and does not affect rank).

A stronger way to express this is in the original token coordinates, without introducing a new record basis as physics. Define the two coefficient vectors in their actual record spaces

    alpha_(kb)=(A_i[k,b])_i, beta_(ak)=(B_j[a,k])_j.

They are linearly independent bases in the corresponding nine-dimensional operator-coordinate spaces because the two Kraus block families each span M3. Expanding the original W shows the universal token support is

    span{ beta_(ak) ⊗ alpha_(kb) : a,k,b∈{z,x,u} },

a 27-dimensional subspace of the 81-dimensional nominal joint space. These 27 vectors are independent (distinct products of the two independent bases), and correspond to the 27 independent original carrier operators above. This is an explicit internally restricted joint support, not an arbitrary chosen memory target. For any input including an untouched reference, the original W already lies in it. It is not generally the product of two independently selected token subspaces.

### The original source requires 18 joint dimensions, while separate local custody requires larger capacity

The actual prepared source is two-dimensional, spanned by a=|x,n2>, b=|u,z>. Its 2×2 covariance is strictly positive (det=33/196>0). When restricting the full block products of W to this original input code, only the two initial pointer values x,u can occur:

    U(E_ab⊗U_k)|x,n2> = delta_(b,x) U(|a>⊗U_k n2),
    U(E_ab⊗U_k)|u,z>  = delta_(b,u) U(|a>⊗U_k z).

The three original vectors (U_z n2,U_x n2,n2) independently span S and (U_z z,U_x z,z) independently span S. For example U_x n2=z, U_z n2=(sqrt(2),0,1)/sqrt(3), n2=(1,1,1)/sqrt(3); while U_z z=(1,−1,0)/sqrt(2), U_x z=(1,−1,−1)/sqrt(3), z=(1,0,0). These are readily verified independent. The block span on this input code therefore has 9 independent output directions from each of its two source columns, with the columns independent, giving exactly **18**. Its actual token support is the span of the preceding beta⊗alpha vectors restricted to b=x,u. With the positive original covariance, that is also the exact joint two-token reduced state rank; for the single pure source a it becomes exactly nine. This follows either from Gram factorization of the 81 output block amplitudes applied to the faithful source code or from the Choi rank of the channel when restricted to that code. Compressing in a way that preserves the complete carrier channel on the code cannot use fewer than 18 environment dimensions. We are discussing coherent quantum record compression, not minimum bits for one single flag.

Local requirements differ. For one original writer having linearly independent full M3 amplitudes, its reduced token rank for pointer marginal rho_P of rank r is 3r: the matrix of Kraus labels is the Gram matrix of A_i sqrt(rho_P), whose span consists precisely of all 3×3 matrices acting on the r-dimensional support. The first original raw source rho_P has rank two, since its P support is x,u and it is faithful there. Therefore first token marginal rank is **6**. The second pointer marginal, before its writer, is strictly positive: after the first unread map the joint state includes the positive term I_P⊗rho_S/8. After U that term has pointer marginal I_P/8 (each U_k is a unitary and preserves the trace of rho_S); the remaining term is positive. Hence the second writer yields local token rank **9**. Later stock recontacts yield similarly positive pointer marginals by their positive I_P⊗rho_S/24 term.

It follows that preservation of each separate *local coherent token* on this original source requires capacity at least 6×9=54 jointly, even though its correlated two-token support requires only 18 dimensions. For arbitrary joint inputs the local ranks may both be 9 (81 product capacity), versus universal joint Choi rank 27. These are necessary/sufficient dimensions for lossless support embeddings; this does not establish that a dynamically enacted joint compression exists, or that local record ownership can be abandoned harmlessly.

### Repeated original calls: exponential nominal records, bounded coherent support

The exact argument extends to n retained original writer→U calls. Replacing each nonzero full Kraus basis by matrix units for the algebraic span gives

    U E_(a_n,k_(n−1)) U ... U E_(k_1,b)
      = U(E_(a_n,b) ⊗ U_(k_(n−1)) ... U_(k_1)),

where each E acts on P and is tensored with I, and nonmatching path indices give zero. Since I is one of the three U blocks, the relevant S operator span is all products of length at most n−1 in {U_z,U_x}. Consequently the exact universal environment rank is nine times the dimension of that S operator-word span; it cannot exceed 81 regardless of how many old labels exist.

For this actual controlled U the rank profile is exact:

| actual writer/transport calls n | nominal token Hilbert dimension | S operator-word span | required universal joint dimension | original rank-two source joint dimension |
|---:|---:|---:|---:|---:|
| 1 | 9 | 1 | 9 | 6 |
| 2 | 81 | 3 | 27 | 18 |
| 3 | 729 | 7 | 63 | 18 |
| 4 | 6,561 | 9 | 81 | 18 |
| every n≥4 | 9^n | 9 | 81 | 18 |

For the first two span dimensions upper bounds are immediate from 1 and three possible words. At length≤2 there are only seven candidate words (I, U_z, U_x, U_z², U_x², U_z U_x, U_x U_z); direct exact reduction modulo a prime 1009 splitting sqrt2 and sqrt3 gives independent ranks 1,3,7,9 for lengths≤0,1,2,3 respectively. The rank-nine result at length 3 proves the entire three-by-three matrix space has been filled and all later spans remain rank nine. This is an exact lower-bound certificate in the original algebraic number field: nonzero modular minors imply a nonzero original determinant, with all required denominators invertible in the modular calculation. The analytic word count and ambient dimension give matching upper bounds. Numerical original-matrix ranks also reproduce this profile. On the actual rank-two source, the two-call span already equals the full space of maps from that source to the nine-dimensional carrier; for later n the span still contains those necessary S words (identity padding) and can never exceed 2×9=18. Thus it remains exactly 18 for every n≥2, *regardless of* the growing product of distinct output-token labels. This is a genuine bounded coherent-information requirement of the specific finite model, not an assertion that an arbitrary physical universe can retain all of its history in 18 dimensions.

### Why joint capacity cannot be identified with independently accessible records

Let J embed an orthonormal basis of the exact 18-dimensional original source-restricted token support into the original two-token space. Then every original carrier Kraus block field lies in the range of J; the exact compressed stack follows by J†. For every original pair of late token effects E1(q1), E2(q2), including the weak/sharp first alternative and the old stock second outcome, the original joint read can be retained mathematically as

    F12 = J† (E1⊗E2) J

on the smaller support, together with the unchanged old S receiver projection. The original joint probabilities, including conditional output carrier states, are identical by inserting JJ†=I on the supported W. No active compression/choice of new instrument is needed to state the support restriction, but physical ability to access this compressed effect has not been derived.

It is not generally legitimate to replace this joint effect by the product of the individually compressed read effects F1=J†(E1⊗I)J and F2=J†(I⊗E2)J. The original local product effects commute before compression; projection to the joint quotient need not preserve the product or commutativity. In the present actual source this limitation is strict, even for original simple coordinate ray reads. Take the original rank-one weak token projectors (without their Haar density factor 9) for the first label q1=x and second q2=u, both original probe rays. On the 18-dimensional source support:

    ||[F1,F2]||_F ≈ 0.129882743701808,
    ||F1 F2 − F12||_F ≈ 0.109858936795398.

The unscaled factors are deliberate: the numerical norms concern projectors on the original token, not rescaled density operators. This is not a numerical near-zero claim. In the exact explicit nonorthogonal beta⊗alpha path basis C on the source support, set H=C†C and represent a compressed operator by H^(-1)C† E C. C columns ordered a=z,x,u, then k=z,x,u, then b=x,u, with original token indices T2 outer/T1 inner. Using arithmetic in the same coefficient number field reduced modulo prime 1009 (sqrt2→439, sqrt3→149), H has full rank 18 and the row-major flattened entry index 152 (zero-based row 8, column 8) of the compressed commutator equals 105 mod 1009; of the product defect equals 523 mod 1009. All modular inversions verified; a nonzero residue certifies nonzero original algebraic entry, independently of the numerical orthonormal-basis norms. Thus a simple exact counterexample shows the smaller support does not provide separate original local read algebras with their old multiplication law. The original joint law is preserved by the projected **joint** effects, not by independently treating their projections as two original local devices.

This is a useful parsimony distinction: even in the existing finite model, memory capacity and autonomous access to relational information are different physical requirements. The information may collectively need only 18 dimensions, yet independent custody needs larger local record supports. The original repeated informational dependencies establish a nonfactorized coherent support; they do not in themselves enact a compressor, replace a distributed reader, enforce a record-access architecture, or explain why an event must occur. In particular this finite rank does not bound the number of classical displayed histories or assert they can all be read simultaneously with zero cost.

**Premise ledger.** INHERITED: original A/B Kraus basis families; controlled U and original source code; original token read formula and old S effects; PR367 repeated writer→U type. DERIVED: exact block-span 27 universal and 18 source-specific two-call joint token support, explicit beta⊗alpha path subspace; local record marginal ranks 6,9 versus joint 18; depth profile 9,27,63,81 and source 6→18 saturation; preservation of all original joint effects under abstract support restriction; exact noncommuting/product-defect witness for projected individual token effects, so joint capacity does not guarantee independent local record functionality. SUPPLIED: actual source/preparations, repeated two or more calls and coherent custody of their original outputs; any physical compression or accessing a projected joint effect. NOT_DERIVED: native continuation, actual preservation/selection of the required joint support, independent access to original records within a smaller physical carrier, physical time, spacetime, or gravity. No extra outcomes, frame, physical compressor, memory maximization or receiver law has been adopted.

**Next:** Rather than adding a joint compressor, test whether the original support's unavoidable correlations themselves impose a *consequence* or availability of one record to the other. In particular, can the same original retained support be supplied by an actual existing transfer/compatibility relation and preserve local original read algebras, or are separate local custody and collective access fundamentally distinct requirements within this model? Compare existing old token/record ownership and actual two-call receiver sequence, preserving exact original effects and source identity.

**Verification:** original 81 block product matrix rank and exact restricted span, support orthonormality and reconstruction of all amplitudes, original path-vector support basis and local ranks, fixed late read amplitude preservation, numerical compressed effect commutator/product defect, exact modular word-span and source-vector rank certificates including original support Gram and inverse plus nonzero algebraic commutator entries. Standalone 3,926 assertions PASS (maximum residual 7.771561172376096e−16). Full candidate replay 9,904,369 assertions PASS (maximum residual 2.842170943040401e-14).

## §138 — The original coherent record associations are necessarily entangled, and the old read laws can distinguish them from separable records on the derived support

**Target:** §137 established a small, correlated joint support and the failure of separate compressed local reads to preserve their original algebra. Does that support merely represent classical association, or does the original model preserve a specifically quantum relationship which its existing read laws can witness? This is a conditional test of the same two original writer/transport calls; neither a new physical reader nor a means of compelling the calls is supplied.

**Sources.** The original PR358 Hermitian operator-coordinate writer ([paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9), original PR367 controlled U and stock weak recontact ([audit.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6), old Dec2 sharp corank-one amplitude and actual PR365 source/receiver as pinned in §§134–137. Use only the original two writer families at matched supplied eta=5/6 and stock eta=.5 respectively; retain their original quantum outputs until late read as in §136. Actual physical custody of both outputs remains open.

### All density matrices on the original two-dimensional source produce nonseparable two-token states

On the original source code let b=x,u label the input pointer and s_x=n2, s_u=z label the corresponding receiver states. Write rho_bd for the source covariance. For the original raw source rho_xx=9/14, rho_uu=5/14, rho_xu=−sqrt(3)/7; in this section the first result holds for *any density matrix* on the same code, including either codeword. §137 expressed the original two-token support as the linearly independent vectors

    beta_(ak) ⊗ alpha_(kb),  a,k∈{z,x,u}, b∈{x,u},

where beta, alpha are respectively the actual second and first writer coefficient vectors. Both full sets are independent nine-dimensional bases. Thus there exist invertible local coordinate maps taking these coefficient vectors to the corresponding matrix-unit coordinate basis. These are mathematical changes of coordinates for expressing the support and dual witnesses, not assumed physical local filters or gates.

In those nonorthogonal coefficient coordinates the two-token density has coefficient matrix X with entries

    X_(a,k,b),(a',l,d) = delta_(a,a') rho_bd <U_l s_d | U_k s_b>.

This follows directly by tracing the final carrier in the old amplitude expansion U(E_ab⊗U_k), since the final common U cancels. X is not itself normalized in the Euclidean matrix-unit basis (the coordinate transform need not preserve trace); it specifies the actual normalized density via the given coefficient maps.

In the transformed support, the second record coordinate is |a,k> and the first is |k,b>. Every vector in the support has matching intermediate index k. **Every product vector in that support must have a single common value of k:** if a nonzero second-record factor includes any value of k and a nonzero first-record factor includes a different l, their product has a nonzero component outside the support; terms with different coordinate labels cannot cancel. Therefore any separable positive operator supported there is block diagonal in k. Positivity ensures that any product constituents in a separable mixture of a supported state must themselves lie in the supported subspace. This characterization is invariant under the invertible local coefficient maps. It gives an exact supporting constraint on separable alternatives; it is not a selection of one k by nature.

The actual X has a nonzero cross-k matrix element even for either individual source codeword. With a=z, k=z, l=x and b=d, the original U matrices give

    <U_x n2|U_z n2> = <U_x z|U_z z> = sqrt(2/3).
    X_(z,z,b),(z,x,b) = rho_bb sqrt(2/3).

At least one rho_bb is positive for every density matrix on the original two-dimensional source. Thus the original joint pair cannot be a separable mixture, even after discarding the final carrier. A more direct proof is partial transpose: transpose the first-token coordinate and the cross-k element now couples the two mismatched-index vectors |z,z>_T2|x,b>_T1 and |z,x>_T2|z,b>_T1, whose diagonal entries are zero. The corresponding Hermitian 2×2 compression has eigenvalues ±rho_bb sqrt(2/3). Nonpositivity of partial transpose persists under invertible local congruences, so the actual original physical-coordinate two-token state is NPT (negative partial transpose), not just the algebraic coordinate representation. For the original support the entanglement does not depend on an assumed superposition or prior off-diagonal source coherence.

### Exact witness in the actual old coordinates, without implementing a local filter

The Hermitian operator basis F_i of the actual writer is orthonormal, with nonzero block weights a_i,b_j. The first token dual to alpha_(kb) is

    d^A_(kb)[i] = F_i[k,b]/a_i,

and analogously d^B_(ak)[j]=F_j[a,k]/b_j. Their defining pairings with all original coefficients are Kronecker delta by Hilbert-Schmidt completeness. Conjugating the first-token dual is required when the partial transpose is taken in the original token coordinates. Let

    w1(b)=d^B_(zz) ⊗ conj(d^A_(xb)),
    w2(b)=d^B_(zx) ⊗ conj(d^A_(zb)).

Their diagonal expectations against the actual two-token partial transpose vanish; the off-diagonal pairing is rho_bb sqrt(2/3) as above. Each pair is orthogonal, and the normalized difference vectors for b=x and b=u are mutually orthogonal as well. Their norms follow from the original nonzero writer coefficients: off-diagonal first dual norm²=8, diagonal first dual norm²=11/2; off-diagonal second dual norm²=24, diagonal second dual norm²=129/8. In particular the actual mismatched witness norms are

    b=x: ||w1||²=1419/16, ||w2||²=192;
    b=u: ||w1||²=129,     ||w2||²=192.

The normalized difference w=(w1/||w1||−w2/||w2||)/sqrt(2) therefore has exact negative expectation −rho_bb sqrt(2/3)/(||w1|| ||w2||). For the actual raw source these two separate expectations are −0.00402241637024 and −0.00185289525704, with orthogonal witnesses. Summing yields an analytic **lower bound** on the original physical-coordinate negativity (sum of absolute negative eigenvalues) of

    N >= sqrt(2/3)[rho_xx/sqrt(17028)+rho_uu/sqrt(24768)]
      = 0.00587531162728... for the actual source,
      >= sqrt(2/3)/sqrt(24768) = 0.00518810671970... for any source-code density.

The bound is not the actual complete negativity; it is an exact witness lower bound in the original record coordinates. No partial-transpose measurement, local filtering operation or new quantum receiver is proposed as physical.

### The existing original token reads already have a support-conditioned nonseparability witness

Can the original recorded effects see the k-coherence, rather than merely a newly described entanglement test? Yes, conditionally on access to the same old alternative first read settings and stock second read. For either b=x or u define r_±=(z±b)/sqrt(2) from the original continuous ray outcome law. Denote the existing first weak and sharp reads by E_w(q)=9|v_+(q)><v_+(q)| and E_s(q)=9|v_−(q)><v_−(q)|. Consider the following linear combination **of the four already available record densities**, not a new physical measurement:

    L_b = E_w(r_+)−E_s(r_+)−E_w(r_−)+E_s(r_−).

The old token contractions map each first reader effect to the outer product of its existing amplitude entries in the alpha matrix-unit coordinates. In those coordinates

    E_w(Q)−E_s(Q)
      = −(4/3)|I>><<I| + 2(|I>><<Q|+|Q>><<I|),
    L_b = 2(|I>><<DeltaQ_b|+|DeltaQ_b>><<I|),
    DeltaQ_b = |z><b|+|b><z|.

Here double-kets denote vectorized matrices in coefficient coordinates (the displayed rays are real; for complex Q the pulled-back effect vector is the entrywise conjugate amplitude in this ordering). The factor 9 of the Haar read has canceled the 1/3 factors of the individual token amplitude contraction. On the actual source support b′∈{x,u}, every fixed-k diagonal block of L_b is identically zero: for k=z the I entry vanishes; for k=x,u the DeltaQ entry vanishes. Therefore for **every separable state supported on the derived original 18-dimensional joint support**, the old joint record contrast

    Tr[ sigma (E_stock(r_+) ⊗ L_b) ] 

is exactly zero, whatever the state within the support. This is not a device-independent witness for unknown source geometry; the original support is an essential mathematical premise. Nor does it assume a physically realizable negative POVM: compute the four probabilities with their signs after reading the available old settings.

For the actual original two-token state, expand using X. The only contributions are the k=z↔b coherence with original input b and equal output pointer value a. The stock second read amplitude is M=(I+Q)/sqrt(2) and its cross entry after summing over a is (M†M)_(z,b)=3/4 at q2=r_+. Consequently the old source-specific contrast is

    W_x = 3 rho_xx <U_x n2|U_z n2> = (9sqrt(6))/14 = 1.57467197750347...,
    W_u = 3 rho_uu <U_u z|U_z z> = 15/(14sqrt(2)) = 0.75761440841416...

for the original raw source, with the corresponding expressions 3 rho_xx sqrt(2/3), 3 rho_uu/sqrt(2) for arbitrary source-code priors. At least one is strictly positive for every such density. These are signed combinations of joint Haar outcome densities, not probabilities (their values can exceed one).

For example, b=x uses these four old joint densities, with identical stock second ray q2=(z+x)/sqrt(2):

| original first ray and reader | original joint density |
|---|---:|
| r+, weak | 1.66023975487460 |
| r+, sharp | 0.57528471850381 |
| r−, weak | 0.67606976893493 |
| r−, sharp | 1.16578671006762 |

Their signed sum is the exact W_x above. The individual first q densities are unchanged between r+ and r− for each read, since both have identical original source overlap with x,u; the first-only signed marginal is zero. The second-only law is also independent of the first read setting (trace over first token). It is the joint existing record law that permits the support-conditioned witness, not an extra optimized detector or knowledge of a hidden source index. The two first read settings cannot be performed simultaneously on one record; this is an alternative-setting comparison across realizations of the same supplied source construction, not a claim of simultaneous compatible measurement or a signal to the past.

**No reliance on an exactly selected zero-measure ray.** The same witness can use finite mirrored outcome bins of the existing continuous original record. Replace r+ by any small projective region B around r+ and r− by its reflection Z_z B, Z_z=I−2|z><z|. For Q and Z_z Q Z_z, their difference has nonzero entries only between z and its complement, so the fixed-k diagonal-block proof of L_b holds pointwise and hence after integrating. No Z_z need physically act on the record: this identifies which existing labels are tallied in the other bin. Use a second q region around r+ and integrate the same four signed joint densities. Strict positivity for the actual source persists on a product neighborhood by continuity. Quantitatively, if both projector deviations are at most epsilon in operator norm, each of the four joint density deviations is at most 8 epsilon_first+(16/3)epsilon_second (use the norms of K_0,K_pi,M and the common unitaries as in §135). Thus with epsilon=3 W_x/320 (about 0.01476 here), the signed integrand is at least W_x/2 for b=x on the two projective balls (and mirrored first ball), each of Haar mass epsilon^4. The integrated contrast is strictly positive, at least (W_x/2)epsilon^8. This is a deliberately conservative positive bound, not an expected detection rate. It is zero for every separable state on the exact support. The two original setting choices and custody of the two record outputs are still supplied. Finite experimental precision or leakage outside the verified support would require a separate robust error analysis.

### A matched-marginal classical-association control

For orientation, replacing the actual original two-token state by the product of its own two marginals preserves *all* individual token read statistics but need not preserve their joint law. For two original weak coordinate outcomes q1=x and q2=x the exact joint density is 83/24, while the marginal densities are 149/84 and 289/224, and the product control yields (149/84)(289/224), a difference of 1.16980229591837. This is not by itself an entanglement witness (classically correlated separable mixtures can also differ from a product). It simply confirms that the original read law is consequentially sensitive to cross-record association beyond the two marginals. Unlike that product comparison, the preceding support-conditioned L_b witness rules out every separable state *on the actual derived joint support*, not just independent records. No claim is made that entanglement is necessary for every possible classical report in arbitrary alternative support.

**Premise ledger.** INHERITED: original two writer basis families and controlled U, original raw code and covariance, original late token outcome alternatives (weak/sharp) and stock second weak read as in §136, exact original 18-dimensional path-support theorem §137. DERIVED: every state on the source code gives NPT two-token state after original two-call construction, exact physical-coordinate dual witness negativity bounds, separable support restriction, positive support-conditioned entanglement witness from four original read densities and finite symmetric bins (no chosen single q required), matched individual marginals/product control. SUPPLIED: actual preparation and occurrence of two original writes/transports, coherent custody and actual choice of alternative first read setting on separate realizations, access to stock second records and classical binning; product control is diagnostic, not inherited state. NOT_DERIVED: native first actor, obligatory interaction or measurement, actual use of either first setting, exact support maintained physically, independent reader access. This is original source-matrix mathematics, not a new universal law of nature or externally reviewed proof of physical initiation.

**Next:** The information dependency is now not merely a dimension-count compression: the two original records necessarily have coherent association on the derived support and existing records can certify it. Return to the first unsupported step. Does an actual earlier transfer or retained-record mechanism generate continued source-bound custody of these two coherent tokens without handing their association or a separate initiating caller? Compare the original PR358 paired/custody operations, actual PR367 recontact and inherited reader/control relation. Test one source-bound route on the exact same matched construction; do not add an entangling gate, independent sensor, selected history or temporal schedule simply because the conditional state is now demonstrably nonseparable.

**Verification:** all original coefficient/dual pairings; exact matched-support partial transpose entries and dual norm identities for original covariance and five distinct diagnostic priors; orthogonal negative witness bounds; exact first-read pullback zeros on each fixed-k source block and original x/u read-density witnesses; matched-marginal product control on both actual token states. Standalone 1,050 assertions PASS (maximum residual 1.7053025658242404e−13). Full candidate replay 9,905,419 assertions PASS (maximum residual 1.7053025658242404e-13).

## §139 — The original second writer opens a previously dark original exchange line without any outcome selection

**Target: earlier unsupported step.** §§134–138 derived consequential coherent record relationships *given* two old writes. Instead of introducing a new receiver, ask whether an actual already-existing quantum operation can create availability of the first retained record for an original exchange, when the first record has never been selected or read. A positive result would remove the first-read prerequisite for that particular existing exchange interface; it would not, by itself, generate the second write or compel the exchange operation.

**Exact source provenance.** [Original PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9, defines op, writer, exchanged(x,u,z), transfer, pinched; it verifies intact_writer darkness, and conditionally applies its original exchange phase/reflection to the *selected* original token/carrier state. [PR367 recontact audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6, defines original repeated unread stock weak writer on P followed by the original controlled U on P×S. [PR365 receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d, defines original raw two-source code, controlled U and five-leg old S instrument. The original PR358 x,u,z are used as the actual same P-coordinate labels in the PR365 source model; no new axis, additional S receiver, or new coupling generator is constructed. However physically applying the PR358 exchange to the retained first token of PR365/367 is a new *composition of archived operations*, not an already documented combined runtime. This composition and its invocation must remain conditional.

### Exact activation by a subsequent actual writer, not by selecting the first record

Use original seed a=|x,n2>, b=|u,z>, with arbitrary density rho on that two-dimensional code, p=rho_bb. First weak writer V1 has scalar/traceless coefficients as in PR358 for arbitrary eta1∈[0,1] and h²=kappa1 from the original formula. Keep its original 9D token T1 coherent, and use the same old controlled U on P×S,

    U= |z><z|⊗U_z + |x><x|⊗U_x + |u><u|⊗I_S.

Original exchange line on *first* token and original P, exactly PR358 exchanged(x,u,z):

    alpha = op(|u><x|), beta = op(|z><x|),
    a_g=alpha⊗z, b_g=beta⊗u,
    g=(a_g−b_g)/sqrt(2), G=|g><g|.

Here alpha,beta are orthonormal traceless operator-coordinate vectors; they are not the scalar/traceless sign-rotated q-record read choices of §134. Their contractions against the actual intact V1 follow from completeness of its Hermitian F basis:

    (<alpha|⊗I_P)V1=h |x><u|,
    (<beta|⊗I_P)V1=h |x><z|.

In particular each product a_g,b_g separately annihilates the intact writer (not merely a cancellation of their difference). The original controlled U, diagonal on P, does not change this: the alpha component is in P=x, the beta component is absent on the actual source support {x,u}; neither is the corresponding target coordinate P=z or P=u of g. Thus for the actual fully coherent first output Omega on T1,P,S, after the original first U and *without a q1 read*, G Omega = Omega G = 0. A reflection on the line is exactly silent at this point, reproducing and extending the original intact_writer result to the specific old carrier control.

Now apply the actual stock unread second writer to P, with all original T1/S associations intact and no selected q2 (stock eta=.5 gives kappa2=1/24). Its original unread channel acts as

    Omega_2 = (7/8)Omega + (1/24)(I_P⊗Tr_P Omega),

in the indicated tensor ordering, preserving T1 and S. This is exactly the original PR367 depol_pointer formula extended by identity on the existing first token (or obtained by retaining and tracing the original second token's actual isometry; no separate fresh outcome store is supplied). The first term remains dark on G. In Tr_P Omega the alpha marginal on S is

    <alpha|(Tr_P Omega)|alpha> = kappa1 p |v><v|,
    v=U_x z=(z−x−u)/sqrt(3),

and its beta marginal and all beta cross blocks vanish, because no original source component occupies input P=z. It follows from orthogonality of P=z,u that the actual exchange-line population after the second writer is exactly

    Tr[(G⊗I_S) Omega_2] = kappa1 kappa2 p / 2.

The previously dark original line is now **strictly occupied whenever eta1>0 and p>0**, even though neither original coherent quantum record has been read or its outcome selected. For the same matched first writer eta1=5/6 and actual raw prior p=5/14, the weight is exactly 5/5376 ≈ 0.00093005952381. For the original pure x source it remains exactly zero, for the original pure u source it is kappa1/48, and the cross phase of the source covariance is irrelevant. The derived opening law depends only on the source weight at this inherited relationship, not a fitted phase or handoff label. This provides a concrete conditional removal of the historical selected-first-q prerequisite for occupying the original exchange line. It does not establish whether the system measures that line or why the stock second writer occurs.

### The original exchange phase now has a receiver-owned consequence through the original remaining controlled U

Conditionally invoke the exact original PR358 reflection R=I−2G on T1,P, leaving S untouched, before the already-existing second controlled U of PR367. R exchanges a_g and b_g and fixes their orthogonal complement. In the second-writer mixture, only the depolarizing term contributes because the intact term remains dark. Because beta has no old source amplitude, the reflection transfers exactly kappa1 kappa2 p of the alpha,z component to beta,u, preserving the S state |v><v|. When T1 is traced all cross terms with other token directions vanish (including beta, which was absent before the exchange); the affected P diagonals of the depolarizing term were product I_P. Thus the exact difference on P×S before second U is

    Delta_PS = kappa1 kappa2 p ( |u><u|−|z><z| )⊗|v><v|.

This is a source-associated transfer of the original P record relative to S, not a new S operation. The S marginal alone is initially unchanged, as required by the locality of the original reflection. The same old remaining U then gives

    Delta_S = kappa1 kappa2 p [ |v><v|−U_z |v><v| U_z† ],
    U_z v=(0,−sqrt(2/3),−1/sqrt(3)) in (z,x,u) order.

Taking *all five original PR365 flags*, in their usual order, the exact probability vector change is

    kappa1 kappa2 p (1/3, −1/6, 0, 1/36−sqrt(2)/9, −7/36+sqrt(2)/9).

This follows by contracting the exact old effects E0,...,E4 from §126; K2 stays silent because U_z preserves u and the original E2 is |u><u|/3. For the actual raw source and eta1=5/6, K0 increases by 5/8064 ≈ 0.00062003968254 (0.0620 percentage points). All other nonzero changes have opposite sign, so that is also the full five-flag TV. Unlike the earlier §135 conditional-q example, this output difference does not require either q label or an added measurement. The difference is specifically between conditionally invoking the already-existing PR358 reflection and not invoking it. This is a modest but exact old receiver response. For the original phase family I+(exp(i theta)−1)G rather than the full reflection, the population transfer and entire old flag change scale by |1−exp(i theta)|²/4, because the two original exchange states have orthogonal token factors, and the beta amplitude was absent. In particular either original quarter phase gives exactly half. That is an amplitude identity for the actual old line, not an adopted physical phase selector.

The important limitation is that nothing in this result yet makes the PR358 reflection *occur*. Original PR367's stock two-call caller does not invoke it. We have derived a real occupied line and conditional output response from existing original interactions, rather than supplied a first q selection to open it. The next unsupported arrow is whether and how that occupied original line's phase/read operation is enacted intrinsically. Simply postulating R would restore the first-actor problem.

### The original source association and first token coherence are consequential, not merely more memory capacity

Three exact controls test the retained information rather than choosing a new record.

1. **Break association but keep both complete marginals.** Replace coherent first Omega with the product of its actual T1 marginal and actual P×S marginal. These local marginals are unchanged, but the alpha token weight is kappa1 p and its independent P=z weight is kappa1 (since the original raw source excludes z). The resulting product now gives an erroneous pre-second-writer line probability kappa1² p/2. At eta1=5/6 and p=5/14 this is 5/1792, whereas the actual first coherent line was exactly dark. The subsequent old stock writer on this mispaired product gives 145/43008 at the same original source, not the actual 5/5376. Thus separate possession of the two local descriptions does not account for the exact historically important quiet condition.

2. **Pinch scalar versus traceless only.** Apply the old scalar-sector block dephasing to T1 as a conditional control (not an inherited event). Since alpha,beta are traceless and the proof of darkness/activation concerns only their joint blocks, this pinch preserves zero initial line weight and exactly the original post-second weight 5/5376. Thus a particular class of coherence need not be retained for this exchange readiness.

3. **Fully dephase the first original Kraus-index token in its own Hermitian basis.** This is the original record_dilation dephase_pointer operation extended as a diagnostic on T1's actual basis. The first g is still dark: the symmetric and antisymmetric F_{ux} leave P in x,u not z, and F_{zx} leave P in z,x not u. But the second writer now gives line weight

    kappa1 kappa2 (2rho_xx+rho_uu)/4 = kappa1 kappa2 (1+rho_xx)/4.

Indeed the dephased token effect for alpha is the equal mixture of its symmetric and antisymmetric coordinate populations, of total expectation kappa1(rho_xx+rho_uu)/2; the beta effect has expectation kappa1 rho_xx/2. The second depolarizing term puts equal P=z,u weight beside the two token factors, giving the formula. The actual original raw source therefore yields 23/10752 instead of 5/5376. At the original pure x quiet boundary this dephased first record now develops a **false exchange opening 1/384** at eta1=5/6 despite true coherent opening probability zero.

The false opening goes beyond a formal changed support. For the pure x source, the dephased alpha term retains n2 in S (first writer scatters to P=u), while beta retains U_z n2 (P=z). After the second depolarizing term, the same original R swaps P=z/u in those terms; second U sends them to n2/U_z n2 and U_z² n2/U_z n2 respectively. The total reduced S difference is

    (kappa1 kappa2 /2) [ |n2><n2| + |U_z² n2><U_z² n2|
                        −2|U_z n2><U_z n2| ],

hence the five exact old receiver differences on the pure x *dephased* control at eta1=5/6 are

    (−1/576, +1/1152, 0, +1/2304, +1/2304).

On the unchanged coherent pure x source all five original exchange-induced differences are identically zero. In this precise instance the **traceless-coordinate coherence of the first old quantum token is what prevents the quiet source from falsely acting as an active source**. This extends §§136–138: the informative distinction is not simply that every quantum coherence must be kept; rather the old relation has one exact quiet/active information requirement that survives scalar pinching but fails under full index classicalization. It arises from the actual original operation laws, not from a chosen noise model or a memory-optimality assumption.

**Premise ledger.** INHERITED: original PR358 writer formula, exchange line and phase/reflection family, intact dark constraint; original PR365 raw source and U/S effects; original PR367 stock second unread writer→U. DERIVED: exact untouched-first dark constraint even after its controlled U, exact second-write activation with neither q selected, source-weight law kappa1 kappa2 p/2 for all first strengths and arbitrary matched-source covariance; original line conditional phase transfer and exact old complete flag vector; association-fixed quiet constraint, false opening/matched-marginal controls and exact distinction between scalar block pinching versus full index dephasing. SUPPLIED: source and original calls, first token physically kept with same pointer/S, insertion/invocation of original PR358 exchange between original stock second writer and U; relative phase choice, product and dephasing controls. NOT_DERIVED: physical necessity of subsequent write, actual joint custody through recontact, intrinsic phase/reflection selection or physical event initiation. No alternative quantum receiver, independent reference, trigger, external time, chosen q outcome, or new state was needed for the displayed conditional activation; nevertheless this is a scoped mathematical composition and not an independently reviewed physical first-actor solution.

**Next:** determine whether occupancy of this *actual original exchange line after the old stock write* intrinsically constrains the operator that acts on it, using the original record relationships/accepted preservation law and caller rather than handing the reflection. In particular test whether the actual inherited carrier operations have an explicitly generated support-selective action on this exact line, or whether the line remains a free occupied degree of freedom with both identity and consequential phases permitted. The strongest prerequisite already removed is selecting/reading the first q to open this line; do not repeat that old obstacle. The target is the next physical selection/invocation arrow on this exact coherent source.

**Verification:** original full coherent first output, four first writer strengths (including zero and sharp-strength boundary), four source priors, exact original second unread map, original first-token exchange phase family and full original old S flag law; exact pre-U P×S difference, no-U S silence, true quiet boundary, matched-marginal product, scalar block and full coordinate dephasing controls. Standalone 3,751 assertions PASS (maximum residual 4.440892098500626e−16). Full candidate replay 9,909,170 assertions PASS (maximum residual 1.7053025658242404e-13).


## §140 — The original second U acts on the opened line, but its own retained record rules out an exchange masquerading as local recontact

2027-01-01 UTC | Independent, conditional old-source proof; not independent peer review. This addresses the exact next arrow of §139, not a different receiver. Source pins: [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py) (22344bc87078f992bade8ed5ead9e297a0d144b9) defines the actual original g and original Haar q-token read, including the four original phases. [PR367 recontact audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py) (334dd2fe78ce6a23a02a428021d150eab08559f6) defines the actual stock unread pointer write and controlled U; [PR365 receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py) (288277a5e2e6e2054342d177aa748f68d029cc7d) defines the complete old five flags. Use the same original source a=|x,n2>, b=|u,z>, p=rho_bb, first strength kappa1 and stock kappa2=1/24. No new interaction, state, receiver or q selection is used for the actual second U below.

### 1. The actual second U does not implement a selected exchange even though its off-diagonal exchange-block action is nonzero

Continue §139's coherent first token T1 and original P×S. Put c=kappa1 kappa2 p, v=U_x z, alpha=op(E_ux), beta=op(E_zx), A=alpha⊗z, B=beta⊗u, g=(A−B)/sqrt(2), h=(A+B)/sqrt(2). Here h is only the orthogonal mathematical companion in the preexisting coordinate pair. Let Q=|A><A|+|B><B| on T1×P. The §139 exact original post-second-write state Omega_2 obeys

    (Q⊗I) Omega_2 (Q⊗I) = c |A><A|⊗|v><v|.

Crucially, the original remaining U acts on this very pair by diag(U_z,I_S); Q commutes with I_T1⊗U. Transforming coordinates to (g,h) gives

    U_pair = 1/2 [[U_z+I, U_z−I],
                  [U_z−I, U_z+I]].

The old U really has nonzero cross-block action on the original component v: ||(U_z−I)v/2||²=(2−sqrt(2))/6≈0.0976311, because <v|U_z|v>=(1+sqrt(2))/3. But that number is NOT a transition probability for an independently prepared or selected g in the actual state. The actual input A=(g+h)/sqrt(2) contains perfectly coherent g/h amplitudes. Applying the displayed blocks produces equal g and h amplitudes U_z v/sqrt(2). Thus the actual original output compressed to Q is c |A><A|⊗|U_z v><U_z v|. Both g,h weights remain c/2, their coherence remains c/2 times the same S projector, and B is still absent. The cross-block amplitude does not compel the exchange of A and B.

There is nevertheless an actual old receiver consequence within the occupied pair's contribution to the complete outcome law. Every original S effect commutes with Q; hence each complete old receiver probability is exactly the sum of its Q and Q-perpendicular contributions, without projecting or reading Q in the experiment. The change in the Q contribution under the unmodified original U is

    c [<U_z v|E_l|U_z v>−<v|E_l|v>]
      = −c (1/3, −1/6, 0, 1/36−sqrt(2)/9, −7/36+sqrt(2)/9)_l.

For the actual matched source, c=5/2688, the K0 contribution changes by −5/8064 (−0.062004 percentage points); its sign is exactly opposite the additional conditional reflection response of §139. This is an additive contribution to the complete observed distribution in the existing model, not a separately observable Q-flag unless that additional access is established. The second original U therefore acts consequentially on the now occupied retained exchange coordinate without hand-inserting R, but does not implement the R exchange. The occurrence of this U/call is still supplied by the archived caller.

### 2. The original first record provides a finite, unconditional test of whether the exchange actually happened

In §139 the conditional phase R_theta=I+(exp(i theta)−1)|g><g| can transfer population to B. Define w=c sin²(theta/2). Because beta had zero first-token population (its first contraction was h1 E_xz and the actual input P had no z), positivity implies its entire row/column is absent, not merely a canceled marginal. This absence is preserved by every subsequent operator of the form I_T1⊗M, including arbitrary further original P/S writes, rotations and receiver operations, even for a selected nonzero-probability branch. A trace-preserving channel on everything other than T1 also preserves the entire reduced T1 state, by the adjoint unital identity. This remains true with any later ancillary records and arbitrary choices based on their outcomes, provided all outcomes are included and the channel never interacts with T1. No such continuation can populate beta.

By contrast the actual conditional R_theta acting on T1×P moves exactly w from alpha to beta in the T1 marginal. Subsequent U cannot undo that marginal difference. For any trace-preserving continuation acting only on the other factors, the reduced first-token trace distance from the R_theta alternative is therefore at least w, by the beta projector effect. This is a specific archived-interface obstruction, not a theorem that quantum informational interaction can never occur.

Does this distinguish only an invented diagnostic projector? No: use the *original* matched Haar first-token read from PR358 and the original sharp alternative of §134, with reader setting phi=0 or pi,

    t_phi(q)=op[I/(3 sqrt(3)) + (2 exp(i phi)/sqrt(3))(Q_q−I/3)],
    D_phi(q)=9 <t_phi(q)|rho_T1|t_phi(q)>.

These are probability densities relative to normalized complex Haar measure; q is not a selected event. Let x0=|q_x|², z0=|q_z|²,u0=|q_u|². Average over the relative phases of q at fixed moduli. Alpha and beta carry distinct nonzero torus frequencies, as do every off-diagonal E_ij coordinate. R_theta modifies only rows/columns involving alpha or beta in the T1 state; the block on diagonal operator coordinates is unchanged. Consequently all affected off-diagonal terms vanish on phase averaging (including any interference with the old diagonal block); the two changed diagonal contributions remain. Since |<alpha|t_phi(q)>|²=4 x0 u0/3 and |<beta|t_phi(q)>|²=4 x0 z0/3, the phase-averaged density difference is exactly

    Delta D_bar_phi = 12 w x0 (z0−u0),

for either original reader setting. For the actual Omega_2 the A row arises solely from the depolarizing term, which is P-diagonal, so it has no cross blocks with P=u. Its transfer to B therefore creates no beta cross terms in the reduced first token: all transferred cross terms with P=z vanish upon tracing P. In particular the old n1 ray (z+x)/sqrt(2) has density difference 3w, since alpha and its cross terms have zero overlap there. We do not need to select a single measure-zero q. Use the finite bin of all original rays satisfying z0>u0. Under complex qutrit Haar measure the squared moduli are uniform on the simplex with joint density 2. Direct integration gives the unconditional probability difference

    Delta Prob[z0>u0] = 12w ∫_0^1 dx0 ∫_((1−x0)/2)^(1−x0)
                          2 x0 (2z0−(1−x0)) dz0
                       = 6w ∫_0^1 x0(1−x0)^2 dx0 = w/2.

The other bin has the opposite difference, so this original coarse read of all outcomes alone certifies TV≥w/2. At the actual matched first strength and raw source the full original reflection gives w=5/2688 and the old first read's bin difference 5/5376≈0.00093006 (0.093006 percentage points). Either original quarter phase gives half, pure x gives exactly zero, while the actual original unmodified U and all further unread P/S-only operations give exactly zero first-record bin change. This finite old-record signature does not depend on choosing/conditioning a q outcome or on any new receiver design. It is conditional on the same first record still being physically present and on executing its already-defined read; the read itself is not shown to occur unavoidably.

### 3. What closes, and what remains

An occupied relation can act consequentially under the original second U without already executing a g-line phase. Therefore conflating line occupancy, its off-diagonal matrix element, and its actual execution would give a false first-actor claim. Furthermore the original first record's own full-law signature distinguishes the putative phase from all trace-preserving continuations that act only on P/S and later records. Even postselection cannot create beta support if there is no action on T1. A future proposed native exchange mechanism must show an actual action on the previously retained T1, not simply another receiver change or repeated recontact on P/S. The older PR358 scalar and intact-writer projectors individually annihilate g's two product directions (paired.py generator_kills_products); their common algebra alone does not enact the newly occupied exchange. This isolates the next primitive: look for an inherited native operation which changes the previously retained first token through its relationship to the current pointer, without a supplied late read, added coupling or phase selector. No universal no-go for a law outside this explicit interface is claimed.

**Premise ledger:** INHERITED: PR358 original line, original q read and conditional phase family (sharp read alternative §134); PR365 old five effects; PR367 old unread writer→U. DERIVED: exact original U pair restriction/cross strength, coherent actual A-only continuation and nonzero old receiver contribution without a selected exchange; exact beta support obstruction to all subsequent operations not touching T1; exact finite first-record probability shift distinguishing the conditional reflection from every trace-preserving local continuation, with an arbitrary phase, quiet boundary, full outcome conservation and all supplied outcomes included. SUPPLIED: initial code/weights, archived first/second calls, original record custody, optional original phase invocation and actual original read as a test; Q compression and variant reader only mathematical diagnostics/controls. NOT_DERIVED: intrinsic call, action on T1, phase selection, physical first actor, or complete native history. The actual caller's U already supplies a physical interaction in the model; it has not been derived from information alone.

**Verification:** 18,803 standalone assertions PASS (maximum residual 2.220446049250313e-16); full candidate replay 9,927,973 assertions PASS (maximum residual 1.7053025658242404e-13). Includes actual original U block identities and full coherent density controls, arbitrary source prior/cross phase and four initial strengths, exact changed beta/alpha populations, relative-phase grid and complete finite Haar bin integration. Matrices are checked in the historical coefficient basis; this is not a replay of the original historical runtime.


## §141 — The original unread joint range face reaches the earlier record, but erases the source distinction on the required new component

2027-01-01 UTC | Independent mathematical continuation. §140 isolated the required action on the *previously retained* token T1 rather than another action on the later receiver. We now test an actual original joint-record operation, not an invented selector or new interaction generator: [PR342 intact-record reactivation](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), blob 86e598cea1aa66946fcd89c6b00979f66f732866, explicitly applies unread joint range and scalar faces to the intact original writer. The unchanged [atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, gives the complete two-outcome minimal_face_path at arbitrary strength. [Paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9, defines the identical writer and exchange products, and verifies its scalar and range generators annihilate both of them. [PR367](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6, supplies the actual unread writer→U calls used in §§139–140. We insert the previously documented range-face operation as a test, at the exact same boundary where §139 considered the optional exchange. The original reduced caller does not invoke this joint face there. This is a historical operation tested on an actual retained source model, not a new native interaction or an earned invocation.

### 1. An existing joint face does reach the first record without selecting any outcome

Retain the original first writer V on T1×P, with original qutrit parameter kappa, lambda=1−3 kappa and scalar population p0=1−8 kappa/3. Let S_V=VV† (distinguish this old joint range projector from the old receiver factor S). Use vectorized operator coordinates on T1,

    V|d> = sum_j t_(d,j)⊗|j>,
    t_(d,j) = sqrt(kappa) op(E_dj) + b delta_dj op(I),
    b = (sqrt(3−8 kappa)−sqrt(kappa))/3.

Thus ||t_(d,d)||²=1−2 kappa and <t_(z,z)|t_(d,d)>=lambda for d=x,u; off-diagonal token coordinates are orthogonal to the diagonal subspace. These are simply the original Hermitian-basis writer coefficients of PR358. The actual original first U sends the associated source n2 to z for d=x and z to itself for d=u. The fully retained source state after first U is Omega. For arbitrary original code density rho supported on a=|x,n2>, b=|u,z> (including arbitrary allowed cross phase), the old second stock unread writer produces Omega_2=(7/8)Omega+(I_P⊗Tr_P Omega)/24 as in §139.

As before beta=op(E_zx), alpha=op(E_ux), A=alpha⊗z, B=beta⊗u. beta is absent from T1 on both Omega and Omega_2, by the first writer contraction h E_xz and no original z input. The original PR342 unread joint range operation, with parameter s∈[0,1] (a strength label, not time), has

    N=I−S_V, K_s=S_V+(1−s)N, J_s=sqrt(2s−s²)N,
    F_s(M)=K_s M K_s†+J_s M J_s†.

The complete two-outcome law is retained nonselectively. It is identity for s=0 and the original sharp unread range face for s=1. Both operators act on the existing T1,P factors, not on the receiver S. No other record, q selection, or reflection on g is used. Let L_beta=|beta><beta|⊗I_P. Since L_beta Omega_2=Omega_2 L_beta=0, expansion of F_s gives exactly

    L_beta F_s(Omega_2) L_beta
      = 2s L_beta (S_V⊗I_S) Omega_2 (S_V⊗I_S) L_beta.

The only relevant contraction is L_beta V|z>=sqrt(kappa) beta⊗x; L_beta V kills the other two input directions. The matrix element of V† Omega V in the z logical input is zero, including after original first U, because all old nonzero T1/P blocks have mismatched coordinates against V|z>. For the new depolarizing term in Omega_2, the only overlapping token from V|z> is t_(z,z). In Tr_P Omega, only the diagonal t_(x,x), t_(u,u) overlap it, each with amplitude lambda. The two logical diagonal contributions occur at distinct traced pointer coordinates, so their cross phase does not enter. Moreover the actual original first U sends both associated states to the exact same S=z. Consequently

    <z|(V†⊗I_S) Omega_2 (V⊗I_S)|z>
      = kappa2 lambda² |z><z|_S,       kappa2=1/24,

independently of rho. Substitution gives the full new beta block, without a chosen outcome,

    L_beta F_s(Omega_2) L_beta
      = b_s |beta,x,z><beta,x,z|,
    b_s = 2s kappa kappa2 lambda².

At the original matched kappa=1/8 and full sharp s=1, b_1=25/6144≈0.00406901041667 (0.406901 percentage points). The old face applied before the second writer yields zero beta population instead. Thus the *same* historical joint range operation reaches a previously unavailable component of the original retained token after original recontact, without a selected q or an added state. This establishes a conditional old interaction capable of acting back on T1, answering the narrow operator-availability question posed by §140. However the entire created beta block is independent of the source density, not just its population. In particular it appears on the previously exact pure-x quiet source with exactly the same weight as on the pure-u active source. The operation is not the required consequential exchange.

### 2. The old joint face is not the original exchange in disguise, even after another original recontact

In §139 the optional original reflection R moves c=kappa kappa2 rho_uu from A to B and creates beta only at P=u, with S=v=U_x z, while preserving the quiet pure-x source. The old range face produces beta only at P=x, with S=z; it produces no B at all. More strongly S_V A=S_V B=0, by the original PR358 generator check, so for Q=|A><A|+|B><B| the complete old pair block obeys

    (Q⊗I_S) F_s(Omega_2) (Q⊗I_S)
      = (Q⊗I_S) Omega_2 (Q⊗I_S)

for every s. This holds even for the coherent g/h cross blocks of §140; the new beta amplitude is produced elsewhere. Thus the old range face changes the earlier token but does not enact even a partial version of the occupied original exchange. This is why merely seeing a nonzero old-record response after recontact would not settle the first actor.

The already existing second U rotates the new beta's S=z at P=x into v=U_x z. If one more original stock unread write is then invoked, its depolarizing term distributes the beta block to all three P coordinates and populates B with exactly

    Tr[(|B><B|⊗I_S) Omega_3] = kappa2 b_s.

No extra q or phase is selected. At matched strength this is 25/147456≈0.000169542100694; it is again identical for *every* original source density, with S=v, now in exactly the same product coordinate B as the putative exchange. This is a stronger countercontrol: even actual availability of the correct original beta/P/S product after further use of the old operation is insufficient to establish that it came from the retained source distinction. The original pure x source has neither A nor B after two writes, and the old joint range operation preserves that silent exchange block. Yet both previously absent alpha and beta are produced elsewhere with weight b_s, by the same proof with z and u logical inputs interchanged. The same next unread write produces A and B with equal weights kappa2 b_s and zero A–B cross block on this quiet source. The quiet source therefore has false original g-line weight kappa2 b_s after the next write, despite no correct exchange. The false opening comes from a source-independent re-encoding, not conservation requiring a source-specific action.

The complete old receiver flags after the old face and original remaining U differ substantially from the actual untouched call in numerical controls: at the raw source K0 changes by +0.1099377491, whereas at the truly quiet pure x source it changes by +0.1625333061. This is a conditional matrix diagnostic under the extra old range-face call. Contrast magnitude by itself would make the incorrect mechanism appear more convincing than the tiny exact §139 signal; the source-specific quiet control rejects it. The numerical contrasts are not presented as exact radical formulas or new physical data.

### 3. The existing scalar face or its relative phase does not cure the wrong-source response

The old PR342 scalar sector A0=|F0><F0|⊗I_P is already defined by the unique scalar Kraus axis. Consider either its original unread sharp face, or the same old projector-phase type used in PR358 (phase theta on the scalar sector), before F_s. These are conditional invocations, not prescribed new triggers. They leave L_beta Omega_2=0. The overlap <t_(z,z)|t_(d,d)> for d=x,u separates into scalar p0 and traceless −kappa/3. A scalar phase replaces lambda by exp(i theta)p0−kappa/3 for both d. The exact new beta-block weight is therefore

    b_(s,theta) = 2s kappa kappa2 [p0²+kappa²/9−(2 p0 kappa/3) cos(theta)].

At s>0,kappa>0 it is strictly positive, because p0>kappa/3 for the entire original strength range, and bounded below by b_s. The same proof gives b_(s,pinch)=2s kappa kappa2(p0²+kappa²/9) for unread scalar pinching. All have the same source-independent normalized beta block on P=x,S=z. Neither existing scalar operation distinguishes the source that must remain silent. No selection of an old scalar phase cures this in the displayed one-range-call interface.

**Premise ledger:** INHERITED: original PR358 V, exchange products A,B,g; PR342 original unread scalar/intact joint range faces; original atomic_actualization minimal_face_path; PR365 source and old S effects; PR367 actual original unread writer and original controlled U. DERIVED: exact joint face reaches earlier T1 on this recontact with source-independent beta block b_s; previously dark boundary; exact unchanged exchange-pair block; exact B contamination after next original writer and pure-x false g opening; exact scalar-phase lower bound and scalar pinch failure; full receiver numerical adverse control. SUPPLIED: coherent custody of prior token, original calls, insertion/invocation of the old joint range face (and optional scalar face/phase), optional next call and receiver read. RULED OUT for this interface: the old joint range face, even with a preceding scalar phase or unread scalar face, realizes the desired source-specific exchange or yields its quiet/active distinction intrinsically. NOT_DERIVED: native joint-face invocation, a source-specific action on the retained first token, physical first event. The original prior token can be reached mathematically by an existing operation, but reaching it is not sufficient: the action has to retain the identity of the source relation.

**Next:** examine the exact old source of the source-independent overlap lambda at the prior logical z range. Can an actual inherited pointer-side relationship before the existing joint face exclude the contribution from the quiet x source while retaining the original u source, without selecting a q, reading an extra label, choosing hand-tuned phases, or supplying a trigger? Test the existing pointer projectors/conditional transport in their actual original caller and retain all outcomes. A new designed source-controlled filter is not an answer. If the old operations instead admit quiet and active contamination, preserve the precise insufficiency and return to the original source-binding requirement.

**Verification:** initial standalone 4,982 assertions PASS (maximum residual 2.220446049250313e−16); extended section 5,882 assertions in full candidate replay 9,933,855 PASS (maximum residual 1.7053025658242404e-13), including the exact quiet third-write flag and receiver target block. Four original first strengths, four actual source priors including arbitrary coherence and the two pure boundaries, three unread-face strengths, three scalar phases and scalar pinching, original actual U and subsequent stock unread writer. Numerical matrix controls, not replay of original Python runtime.


## §142 — The existing second quantum record retains the complete source identity of the apparently source-independent first-record response

2027-01-01 UTC | Independent mathematical continuation. §141 proved that the original unread joint range face reaches the previously retained T1 but creates a beta block that is exactly identical for the quiet x and active u source densities, once the original second writer's record is ignored. Does the full original information still contain the very source distinction that is missing from the local response? The question concerns the actual coherent records of the old writer, not an independently supplied source label or a new program state. This section uses [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9, the original [PR342 joint unread range face](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), blob 86e598cea1aa66946fcd89c6b00979f66f732866, [PR365 receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d, and [PR367 actual repeated unread writer and U](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6. The original Kraus isometry for the stock second writer was already explicitly constructed in §§136–138; we do not replace it with a selected ray or prepare a separate receiver. As before, actual coherent custody of the old second record is conditional; the original reduced caller traces it out. Invocation of the old joint range face in this specific composition is also conditional.

### 1. Exact general boundary on the original pointer-only route to a source-specific first-record response

Keep the actual original first raw source a=|x,n2>, b=|u,z>, with arbitrary original two-dimensional density rho and no initial z pointer component. Write kappa=kappa1, lambda=1−3 kappa. The first original V1 and old controlled U give on basis source d∈{x,u} the column

    |Omega_d> = sum_j t^(1)_(d,j)⊗|j>_P⊗U_j |s_d>_S,
    t^(1)_(d,j)=sqrt(kappa) op(E_dj)+b1 delta_dj op(I),
    s_x=n2, s_u=z.

Both U_x s_x and U_u s_u are exactly z. Let |V_z> denote the input-z column of the original V1 on T1×P. Orthonormal operator coordinates and the original writer coefficients give the key identity

    <t^(1)_(z,l)|t^(1)_(d,j)> = lambda delta_(l,z) delta_(j,d),
    for d∈{x,u}.

Indeed the off-diagonal token coordinates have different first index and are orthogonal; only the two diagonal coordinates share the original scalar/traceless overlap lambda. This excludes all other terms without a fitted overlap or a new reference. For any old pointer-only completely positive operation Lambda on P at this boundary, with Kraus operators M_r (the following is also an arbitrary-channel mathematical control), projection onto V_z leaves amplitude

    (<V_z|⊗I_S)(I_T1⊗M_r⊗I_S)|Omega_d>
      = lambda <z|M_r|d> |z>_S.

The first beta=op(E_zx) token component is absent before the old joint face, independently of M_r, since this operation does not act on T1. The original unread joint face F_s of §141 thus has the exact post-face beta block

    b_Lambda |beta,x,z><beta,x,z|,
    b_Lambda = 2s kappa lambda² Tr(E rho),
    E = [Lambda†(|z><z|)] restricted to the x,u input code.

All quantities are unnormalized joint masses for a trace-decreasing branch. If all outcomes are included, this is the normalized input's actual complete face probability weight in that block. The original source phase enters only through the off-diagonal E_xu. This yields a precise iff condition: an exact quiet x response and nonzero u response occurs if and only if E=a|u><u| on the original x,u code, for some a>0. The necessity uses positivity: E_xx=0 implies E_xu=0. The condition, if met, would remove all quiet-source contribution, not merely reduce it. But it is a requirement on the pre-face operation, not a license to design one and call it native.

In the actual old two-write caller Lambda is the stock unread second writer D2(X)=(7/8)X+Tr(X)I/24. Its dual gives E=I_code/24, reproducing §141. More generally suppose any further pointer-only CP operation Gamma follows that actual second unread writer, before the same first joint range face. Put L=Gamma†(|z><z|)≥0 on the full pointer. The effective pulled-back effect becomes

    E=(7/8)L|_code+(Tr L)/24 I_code.

Therefore if any active response exists, L is nonzero and the quiet x response is strictly positive. More quantitatively,

    E_xx ≥ Tr L/24,
    E_uu ≤ (7/8+1/24) Tr L = 22 Tr L/24,
    b_quiet / b_active ≥ 1/22

for any nonzero active joint mass, s,kappa>0. The bound is sharp in the mathematical control L proportional to |u><u| (e.g. Kraus |z><u|), not an identified native operation. A trace-decreasing Gamma still obeys this bound for its *unnormalized* joint masses; conditional probabilities divided by branch-dependent success rates are not the same quantities. Actual source x and u controls using the old weak ray and matrix transport formulas, plus a rank-one extremal control, verify the ratio and full complex coherence formula. No further operation confined to P after the stock second record is ignored can meet the exact original quiet/active condition for this one-range-face route. The obstruction is specific to this original interface; it does not forbid a joint action involving the coherent second record.

**Receiver-inclusive extension.** The same 1/22 joint-mass floor even holds for an arbitrary subsequent CP operation Gamma on P×S (and later ancillary records, if they are traced), so long as it does not act on T1 or the original T2 and the latter has been ignored. The previous overlap identity forces both original contributing S vectors to be z. Set

    L = (I_P⊗<z|_S) Gamma†(|z><z|_P⊗I_S) (I_P⊗|z>_S) ≥ 0.

Then the trace of the V_z-compressed output is lambda² Tr([D2†(L)]_code rho), precisely the previous effect. The normalized beta block's S state can now vary, so only its total mass and quiet/active floor are asserted; the equality of the full beta block does not extend to arbitrary Gamma. This covers the actual old controlled U and additional receiver-only transformations, with the bound verified on the original U and joint P/S CP controls. No operation confined to the later receiver and pointer after ignoring T2 can make the subsequent single old T1 joint range face exactly quiet on x while active on u. A coherent action using T2 itself is not covered by this exclusion.

### 2. Keep the actual second writer record: the complete new beta block is a lossless encoding of the original source

We now remove the diagnostic trace of the second writer record, using its actual old Kraus stack V2 with kappa2=1/24, T2 its original nine-dimensional coherent token. There is no new independently prepared record. On source d, the state after the second original writer (before the remaining old U) is

    |Xi_d> = sum_(j,k) t^(2)_(j,k)⊗t^(1)_(d,j)⊗|k>_P⊗U_j|s_d>_S.

The same exact overlap identity projects onto the original first writer range column V_z only at k=z,j=d. Thus

    (<V_z|⊗I_T2,S)|Xi_d>
       = lambda sqrt(kappa2) |e_d>_T2⊗|z>_S,
    e_x=op(E_xz), e_u=op(E_uz).

These are orthonormal traceless directions of the actual original second token; they are not copied classical source labels. Let W be the isometry from the original x/u source code to T2, W|d>=|e_d>. Since the original T1 beta projection of V1|z> is sqrt(kappa) beta⊗x, the beta projection of S_V1|Xi_d> equals

    lambda sqrt(kappa kappa2) |e_d>_T2⊗|beta,x,z>_(T1,P,S).

The original unread face uses K_s=(1−s)I+s S_V1, J_s=sqrt(2s−s²)(I−S_V1). The beta component before this face is exactly absent even with the full T2 retained, so the two projected branches multiply this same amplitude by s and −sqrt(2s−s²), respectively. Summing their full density contributions gives the exact joint block

    Pi_beta F_s(Xi(rho)) Pi_beta
      = b_s (W rho W†)_T2 ⊗ |beta,x,z><beta,x,z|_(T1,P,S),
    b_s = 2s kappa kappa2 lambda².

Here Xi(rho) is the actual coherent isometric lift of the input density; Pi_beta denotes the existing original beta coordinate as a mathematical compression, not a newly enacted measurement. This identity is exact for every allowed complex source coherence and four checked original writer strengths. It sharpens §141: **the reduced new first-token beta block is indeed identical for every source, but jointly with its original second record it retains the entire original quantum source state, including its complex coherence.** No new source bit was created. Discarding the second original record loses access to the distinction that remains available in this full mathematical block.

For any two source densities rho,sigma, the trace norm of the corresponding joint beta-block difference is b_s ||rho−sigma||_1. Once normalized on that mathematical block, the actual T2 state retains the full original trace distance. In particular the quiet x and active u states, identical on the new beta response itself, correspond to orthogonal states e_x and e_u in the original T2. This is a source-specific conditional retention result, not an assumption that a physical system selects Pi_beta or can perform the optimal distinguishing read. It distinguishes loss of the local source record from loss of source identity in the full old quantum state.

The next original U sends S=z to v=U_x z because P=x on this block. One more original stock coherent writer, now keeping its original record T3, contributes at P=u the factor sqrt(kappa2) op(E_xu)_T3, independent of source d. The original B=beta⊗u block then obeys exactly

    Pi_B Xi_3(rho) Pi_B
      = kappa2 b_s (W rho W†)_T2
          ⊗ |op(E_xu)><op(E_xu)|_T3
          ⊗ |B,v><B,v|_(T1,P,S).

For the actual matched raw source, b_1=25/6144 and kappa2 b_1=25/147456. The apparently incorrect B response from §141 still holds the original coherent source *in the old second record*. All local first-record and B populations remain identical for pure x and u; full retention is not the same as correct source-selective action.

### 3. The old second-record read recognizes a statistical portion of that original distinction, without choosing a ray

For the normalized T2 state W rho W† in the displayed diagnostic block, consider the original complete Haar token read of PR358, with either of the two original matched reader settings phi=0,pi from §134. The old density is D_phi(q)=9 <t_phi(q)|W rho W†|t_phi(q)> and the original operator-coordinate token gives exactly

    D_phi(q)=12 |q_z|² (q_x*,q_u*) rho (q_x,q_u)^T.

It is independent of phi because the two source code coordinates are traceless. Write q_x,q_u=sqrt(1−Z) qtilde, Z=|q_z|². Complex qutrit Haar measure has Z density 2(1−Z) on [0,1] and conditionally qtilde Haar on the complex two-dimensional unit sphere (up to global phase). The factorization

    D_phi(q)=12 Z(1−Z) <qtilde|rho|qtilde>

shows that the radial factor is the same for every source; integrating Z gives the normalized qubit ray density 2 <qtilde|rho|qtilde>. For two qubit source densities with Bloch vectors r,s, the signed density difference is (r−s)·n, with n uniform on the sphere. Thus the total variation of this entire original read, on the explicitly displayed normalized beta block, is exactly

    TV = ||r−s||/4 = D_tr(rho,sigma)/2.

There is no chosen q point or optimized selected branch. For the previously identical quiet x and active u beta response, this old T2 read gives TV=1/2; the finite bin |q_u|²>|q_x|² gives an exact probability difference 1/2, or b_s/2=25/12288 in unnormalized mass on the actual matched beta block. The measured density on a positive-measure subset is positive for both pure source states except on their Haar-null orthogonal rays, so no finite nonzero-probability subset of this original Haar read perfectly selects u and excludes x. Thus an original statistical read is available in the mathematical block, but the complete read law does not itself perform a perfectly source-selective event.

These statements characterize the old read of the conditional joint block, not a demonstrated physical beta flag. The original reduced caller neither makes this beta projection nor retains or reads T2 in the required way. The full coherent proof does not eliminate the need to derive an actual source-controlled action involving the old T2; it shows exactly what information would make such an action possible and where it already resides.

**Premise ledger:** INHERITED: original PR358 writer coefficients and Haar token read, §134 sharp read setting, PR342 original unread range face F_s; PR365 original raw x/u source and original U; PR367 original stock repeated write; coherent second and third Kraus stacks from the original writer (same as prior §§136–138, no new prepared records). DERIVED: exact general pointer effect necessary/sufficient for quiet/active beta block; sharp 1/22 joint-mass bound on CP preprocessing acting on only P or P/S after dropping the second record; exact full quantum source isometry W into existing T2 in the original beta block, exact B block after next actual original write, complete old q read TV=half original trace distance and finite-bin distinction, no positive-measure perfect selection through that read. SUPPLIED: coherent custody of original records, original writer/U calls, inserted original joint range face and subsequent optional call/read; beta and B block compressions as mathematical diagnostics, not executed selections. NOT_DERIVED: physical access to that joint block, how the source-specific T2 relationship acts on the earlier T1 or the current P in the original caller, necessity of any such action or physical initiation. The earlier source-independent reduced response is not a loss of total information, and the new source retention is not yet a source-dependent physical exchange.

**Next:** the original second coherent record contains the exact source distinction in the otherwise wrong-source beta/B branch. Test the actual old operations on that T2/P relationship, especially the original second writer's own range and scalar projectors, using the original next recontact and unchanged earlier T1 rather than a new T2-conditioned gate or chosen q. Does one of those existing relationships cause a source-dependent old outcome or change without invoking an extra read or source label? Distinguish actual full joint correlations from a conditional beta/B diagnostic; test quiet source and matched-marginal controls. If action on T2 is merely possible, identify the exact unsupported invocation rather than mistaking its retained information for a physical actor.

**Verification:** initial standalone 16,976 assertions PASS and full candidate replay 9,950,831 assertions PASS (maximum residual 1.7053025658242404e-13); extended standalone including receiver-inclusive CP bounds 17,001 assertions PASS (maximum residual 2.220446049250313e-16). The verification program extends the initial full replay by 25 checks. Exact historical coefficient basis, coherent source columns for four first strengths, both branches of original unread face, arbitrary source covariance, exact third-write coherent B subblock, old read density and sharp local quiet floor tested, including general joint P/S controls. Immutable extended full verifier replay recorded in the historical connection map. Numerical controls are not a replay of the original Python runtime.


## §143 — Existing record recontact returns a portion of the original source to the pointer while preserving the complete joint source

2027-01-01 UTC | Independent mathematical continuation, not independent peer review. §142 located the exact original source in the coherent second record T2 in a component where the first retained record T1 fails the local quiet/active test. The next question is whether an existing operation uses that actual T2 information to change another original relationship, without a supplied source label, selected q, new state, or a new interaction generator. We test the original joint range face of [PR342 intact-record reactivation](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), blob 86e598cea1aa66946fcd89c6b00979f66f732866, using the original [atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c. The first and second coherent writers are exactly [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9. Use the original [PR365 raw source and complete five-leg receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d, and [PR367 repeated stock writer and U](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6. PR342 defines and applies a range face to its own record/carrier in a conditional experiment; the original reduced PR367 caller does not keep T2 and does not invoke this phase-independent joint face. The present composition is a conditional test of the inherited operation, not an assertion that the old runtime executes it.

### 1. The next original writer makes the previously retained T2 range relationship available

From §142 let rho denote the original source density on the x/u code, W|d>=e_d=op(E_dz) for d=x,u, and beta=op(E_zx) on T1. The exact beta block after the first old joint face F_s on T1/P is

    b_s (W rho W†)_T2⊗|beta,x,z><beta,x,z|_(T1,P,S),
    b_s=2s kappa1 kappa2 lambda1².

The already-existing second U sends its target S=z to v=U_x z while leaving the pointer P=x. Let V2 be the actual stock second writer (kappa2=1/24, lambda2=7/8), and let Pi2=V2 V2† denote its own original joint range face on T2×P. The particular input T2/P component e_d⊗x is outside that range:

    V2†(e_d⊗|j>) = sqrt(kappa2) delta_(j,z) |d>,
    for d=x,u and every original pointer coordinate j.

It follows directly from the original vectorized token coefficients: e_d is the off-diagonal coordinate E_dz of V2|d>, and no other block matches it. Both original pure source alternatives and all their coherent superpositions are exactly dark to Pi2 on the actual beta block at P=x. A second old joint face on T2/P at this boundary is therefore the identity on that block for every strength.

Invoke one more original stock pointer write with kappa3=1/24 and lambda3=7/8, retaining the preexisting T1 and T2 but ignoring only the newly written T3 for now. This is again the actual original fixed unread writer law, not a new source filter. The same compressed beta block now factorizes on T2/P/S as

    b_s X(rho)⊗|v><v|_S,
    X(rho)=W rho W†⊗tau,
    tau=lambda3 |x><x|+kappa3 I_P.

Using the contraction above, the original T2 range now has exactly

    Tr(Pi2 X(rho))=kappa2 kappa3

in the normalized beta block, for every original source density. The newly available original range relationship arises from the old write, with no selected q or separate source-control bit. However occupancy by itself is not execution of the joint face. This is the same distinction as §§139–140, now on the second original record which actually carries the complete source information.

### 2. The original unread T2 range face returns a scaled copy of the source distinction to the current pointer

Test the identical original minimal-face-path operation on Pi2, with strength t in [0,1]. Sum both outcomes, as originally defined, with no selection. At density level it is

    F_t(X)=X−t(Pi2 X+X Pi2)+2t Pi2 X Pi2.

For the actual product inside the beta block, the V2 contraction above gives the following exact identities:

    Pi2 X Pi2 = kappa2 kappa3 V2 rho V2†,
    Pi2 X = sqrt(kappa2) kappa3 V2 rho R_z†,

where R_z|d>=e_d⊗z. In particular the T2 trace of Pi2 X is kappa2 kappa3 |z><z| (Tr rho=1), since tracing the second token selects exactly its e_d component. The T2 trace of the quadratic term is kappa2 kappa3 D2(rho), where D2 is the original stock channel extended to the embedded x/u source. Thus the normalized beta component's actual pointer density after the old T2 range operation is exactly

    rho_P' = tau + r [ D2(rho) − |z><z| ],
    r = 2t kappa2 kappa3,
    D2(rho)=lambda2 rho+kappa2 I.

The unnormalized contribution to the whole original pointer state is b_s times this density. This equation holds for every allowed original source coherence. Before the operation the pointer tau was completely source-independent in this beta component; afterwards for any two original source densities rho,sigma,

    rho_P'(rho)−rho_P'(sigma) = r lambda2 (rho−sigma),
    D_tr(rho_P'(rho),rho_P'(sigma)) = r lambda2 D_tr(rho,sigma).

The complete original complex source distinction is returned to the current pointer in a uniformly scaled form by the existing T2/P range relationship, with no copied source label or selected read. At t=1 and stock kappa2=kappa3=1/24, r lambda2=7/2304≈0.00303819444. Quiet x and active u, completely identical before in this beta component's pointer, are now distinguishable there by that exact trace distance; their unnormalized contribution to the original pointer difference is 175/14155776≈0.00001236244 at b_s=25/6144. The off-diagonal logical matrix unit |x><u| returns with exactly the same coefficient, not just a classical population contrast.

This is a conditional source-dependent physical-output law under an existing mathematical interaction, not mere existence of information in a record. It does not establish the native occurrence of that interaction or a quiet-source rule: the change of P=u population from tau is r kappa2 for the pure x source and r(lambda2+kappa2) for the pure u source, so their ratio is still 1/22. The operation redistributes source information and produces distinct effects, but both source alternatives react. We have not derived the exact source-selective exchange of §139.

An existing read can statistically recognize the returned distinction: for the stock weak pointer-ray effect E(q)=(I+3Q_q)/2, the complete read density difference on the normalized beta component is (3/2)r lambda2 <q|(rho−sigma)|q>. This uses the original qutrit pointer-read effect and does not choose a ray. The same Haar separation of z modulus and the x/u direction as in §142 gives TV=(r lambda2/4)D_tr(rho,sigma), since E(1−|q_z|²)=2/3 and the Bloch sphere mean of |(r_src−s_src)·n| is ||r_src−s_src||/2. At stock and t=1 the factor is 7/9216. The bin |q_u|²>|q_x|² obtains that exact difference for the x/u alternatives. Again this is the mathematical contribution of the beta block to the old read, not a separately invoked beta measurement.

### 3. Exact joint preservation accompanies the source return; no added record is required

The state X(rho) has a two-dimensional source code in each of three existing pointer coordinates. Let R_j|d>=e_d⊗j for j=x,u,z. V2 maps the original x/u source code isometrically to its own range, with V2† R_z=√kappa2 I and V2† R_x=V2† R_u=0. Define another isometric column embedding on the already available T2/P space,

    J=(R_z−sqrt(kappa2)V2)/sqrt(1−kappa2).

The four embeddings R_x,R_u,V2,J have pairwise orthogonal ranges on the original two-dimensional code. This follows from their exact contractions, not a newly introduced fourth subsystem. Indeed R_z=√kappa2 V2+√(1−kappa2)J. Pi2 acts as identity on V2 and zero on the other three. In the sector order (R_x,R_u,V2,J), F_t(X(rho)) is exactly the image of Q_t⊗rho under the isometry given by these four column embeddings, where

    Q_t = diag(lambda3+kappa3, kappa3) direct_sum
          kappa3 [[kappa2, (1−t)sqrt(kappa2(1−kappa2))],
                   [(1−t)sqrt(kappa2(1−kappa2)), 1−kappa2]].

Q_t is positive and trace one for every t∈[0,1], independent of rho. Its lower block determinant is kappa3² kappa2(1−kappa2)(2t−t²); its rank changes from one to two when t moves from zero to any positive strength. Thus the joint conditional state has rank 3 rank(rho) at t=0 and 4 rank(rho) at t>0, all within the existing record/carrier Hilbert space. Crucially the source factor remains exactly rho:

    D_tr(F_t(X(rho)), F_t(X(sigma))) = D_tr(rho,sigma).

This is a lossless source encoding in the complete old T2/P relationship, even with both old face outcomes ignored. It does not mean the reduced T2 still holds a full independent copy after the pointer gains that source distinction. Indeed tracing P gives

    rho_T2'=(1−r) W rho W† + r D2_complement(rho),

where D2_complement(rho)=Tr_P(V2 rho V2†) is the original complementary writer channel. On the W-code sector the complementary channel has weight kappa2 W rho W†; on its orthogonal complement, the pure x/u sources have the distinct off-diagonal token vectors sqrt(kappa2)op(E_xu),sqrt(kappa2)op(E_ux) and diagonal token vectors t_(x,x),t_(u,u). The latter have squared norms 1−2kappa2 and overlap lambda2. The difference of their two rank-one projectors has trace distance sqrt((1−2kappa2)^2−lambda2²). Adding the orthogonal off-diagonal contribution, the T2 marginal distance for the two pure alternatives is exactly

    D_T2' = 1 − r [1−2kappa2−sqrt((1−2kappa2)^2−lambda2²)].

This factor applies uniformly to every difference of source densities: diagonalize their traceless two-by-two difference by a unitary fixing z; the original covariant V2 and W embedding conjugate the T2 output accordingly and preserve its trace norm. For stock and full t=1,

    original joint T2/P trace-distance factor = 1,
    retained T2-only factor = 1−(22−sqrt(43))/6912 ≈ 0.9977658331,
    new P-only factor = 7/2304 ≈ 0.0030381944.

The exact old record loses a small portion of its standalone source distinction as the old pointer gains a source-dependent distinction; the complete relationship retains everything. Distances on the two separate margins need not add to the joint distance. No extra record has been added by the second joint face; its four sector coordinates are subspaces of the existing T2/P space. The beta weight itself remains b_s and is unchanged, since the second joint face and subsequent receiver operations never act on T1.

### 4. Complete old output controls: local restoration on this block is not overall amplification

Pi_beta acts only on T1, and every operation just tested acts on T2,P or P,S. All final old pointer/receiver effects therefore commute with Pi_beta. The beta contribution is an exact additive contribution to the original complete outcome law, without any intervening beta read. In particular the old remaining U and the five original S flag effects give the exact change contributed by this component:

    Delta p_l(beta) = b_s r Tr[(I_P⊗E_l) U ([D2(rho)−|z><z|]⊗|v><v|) U†].

The old S-only receiver sees the source population contributions here, not the off-diagonal source phase (tracing P kills it). We verified the complete original coherent source state, summing both original first-face outcomes, all subsequent original third-write Kraus indices and both original second-face outcomes. At the matched raw source and s=t=1, the beta component adds the exact formula above (numerically +0.00000261639044 to old K0); in the complete original receiver state K0 actually decreases from 0.3587784411 to 0.3482609862. Likewise the complete old pointer's pure-x/pure-u trace distance falls from ~0.3875773215 to ~0.3489472292; its full logical cross-matrix-unit coefficient falls from ~0.3250268309 to ~0.2994613806. These are numerical controls on the actual old matched source, not a general bound on arbitrary other inputs.

Consequently it would be misleading to claim that the entire existing system's direct readout becomes better because a correct source distinction is returned in one precisely defined retained component. Its smaller beta component has the exact uniform source-return law while other components change too; the actual full output differs by source but loses some pointer-only visibility in this particular old composition. This is why the complete outcome law and source-specific controls matter. The source-independent component of §141, the full coherent source retention of §142, and the source-specific return proved here are related, but not interchangeable claims.

**Global unitary preservation control.** The historical four projector-phase values 1,i,−1,−i in PR358 (the phase-on-existing-range construction already examined in §§121–124) give the same conditional range-phase type R_a=I+(a−1)Pi2, |a|=1, on this existing T2/P range. We test these old phase choices as conditional controls, not as native invocations. Each is exactly unitary on the entire original space, including all other retained factors. Because the partial traces of Pi2 X are Hermitian for the displayed beta block, the same reduced-state return identities hold with r replaced by 2(1−Re a) kappa2 kappa3. The four-sector state has the identical source factor rho with its lower sector coherence multiplied by a instead of (1−t); it therefore has rank three in the sector factor, as expected for a unitary rather than an unread face. The choices 1,±i,−1 give respectively no return, the same pointer return as the full unread face, and twice that pointer return. All preserve the entire joint quantum information globally under this conditional unitary implementation. Thus insisting on global reversible information preservation does not compel the nonzero return either. A rule selecting a nontrivial phase/face is still required, and is precisely what must be derived rather than added.

### 5. The first-actor requirement remains open

There is now an exact constructive chain inside the original mathematical relationships: first original recontact makes a prior relation available (§139); an original joint face acts back on its first token without selected q yet produces a wrong-source local block (§141); the source is exactly retained in the second original token in that block (§142); another actual original stock write opens the second token's own historical range relationship, and its original unread joint face transfers source distinction back to the pointer without losing joint source information (§143).

But t=0 is still a member of the original minimal-face-path family. It gives the same joint source distinguishability and satisfies the same original sector geometry without any source return. Every positive t yields the scaled return, whereas no inherited preservation condition inspected so far forces t>0. This is the exact remaining distinction: preservation of complete information permits source-dependent redistribution, but on this interface does not compel it. The old faces and writer calls remain supplied invocations; there is no first physical action, intrinsic trigger, externally validated physical law, or emergent time established.

**Premise ledger:** INHERITED: original V1/V2 and coherent coefficient basis, historical PR342 unread range face on its own writer/record, PR365 old source/target/receiver, PR367 stock unread write and U. DERIVED: dark-to-open actual T2 range weight kappa2 kappa3 after old third write; exact source-return channel on existing pointer in beta component, old complete Haar weak-read contrast, exact four-sector source factorization and full joint preservation, offset source-state factor and reduced T2/pointer visibility tradeoff, exact additive beta flag law and complete original numerical adverse controls; exact original phase-type global-unitary preservation/idle controls. SUPPLIED: source and actual old calls, coherent record custody; first and second old joint face invocation at stated boundaries and strengths; actual read when comparing probabilities. Beta block used only as additive mathematical decomposition. NOT_DERIVED: that native informational relationships demand either range face or choose a nonzero strength, correct exchange quiet rule, actual native first physical event. No new source-control operator or selected q was required for the conditional returned distinction.

**Next:** can the original existing relationships between T2 range availability, returned P information and jointly preserved source forbid the idle t=0 choice by an independently inherited relational requirement? Do not add a rule that the system must return information. Search the original accepted preservation/compatibility predicates and original operation caller for a constraint that failure to act would violate. Test the actual idle model and the nonzero old operation under precisely the same original predicates. Preserve the exact source-specific route even if native timing/invocation remains underdetermined; do not infer compulsory action from the presence of a source instruction encoded in a record.

**Verification:** initial standalone 25,693 assertions PASS and full candidate 9,976,549 assertions PASS (maximum residual 1.7053025658242404e-13); extended standalone including four original phase-type unitary controls 57,733 assertions PASS (maximum residual 3.9968028886505635e-15). Exact complete coherent source matrix units, both original joint face branches, all third-write Kraus indices, all five original receiver effects, beta additive contribution, four-sector factorization and covariance-based source-distance formula, full-output adverse controls. Immutable extended full replay recorded separately in the historical connection map. Numerical matrix checks do not constitute original historical runtime replay or independent review.


## §144 — Full-source conservation excludes an unread actualization in this old interface; the coherent alternative preserves information but does not require an event

2027-01-01 UTC | Independent mathematical continuation. §143 proved exact source return and joint preservation in the explicitly defined beta component using the original T2/P range relationship, and exposed the limitation of the idle option. Here we test the stronger requirement of preservation of the *complete original source* on the actual original coherent two-record input, not just the diagnostic beta block. We also test whether the original actualization predicates apply to this particular joint range face. Sources: [PR358 paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9, defines V1, original scalar/intact range and exchange phases; [PR342 intact-record reactivation](https://github.com/proteinfoldingengine/WetLabEngine/blob/4db5d452cd7e3affdcfc235a29eff84c98a7b6e8/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/README.md), blob 86e598cea1aa66946fcd89c6b00979f66f732866, defines the unread scalar/range face; [PR365 receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d, and [PR367 original repeated writer/U](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbf42983def3be78ddb939701fe69bb3c084b3c8/ResearchHistory/UQCF-GEM/research/physical-bridge/recontact_observability/audit.py), blob 334dd2fe78ce6a23a02a428021d150eab08559f6, supply the same raw x/u source and actual original operations. The actual primitive-actuality clauses are frozen in [December 2 ATOMIC_ACTUALIZATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/ATOMIC_ACTUALIZATION.md), blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6, which proves a conditional atomic-repeatability theorem and expressly retains the actuality question. This section does not move those clauses into the inherited-physical-law category.

### 1. The actual first joint range face has different probabilities on the two original source columns

Use the full coherent original two-write lift of §§136–142, with raw two-dimensional input code d=x,u and basis images psi_d in T2×T1×P×S. No writer token is dropped. Pi1=V1 V1† on the original T1/P, extended by identity on T2/S. For the first writer put k=kappa1, lambda=1−3k, w=1−2k; second writer k2=1/24, lambda2=7/8. The actual old first U aligns U_x n2=z and U_u z=z but still acts on the other pointer-coordinate components. We compute the *complete* code compression of Pi1, not the beta subblock.

Let w_j^(d)=||t_(d,j)||², equal to w if j=d and k otherwise. Projecting the actual first post-U column onto the original V1 range leaves only logical label d and target vector

    a_d = sum_j w_j^(d) U_j s_d,
    s_x=n2, s_u=z.

Indeed at fixed P=j, t_(e,j) is orthogonal to t_(d,j) for e≠d. The old second writer gives on T1/P/S the exact channel lambda2 Omega + k2 I_P⊗Tr_P Omega. Its second-term contribution to the Pi1 probability is the same for both old source columns: the matching logical label contributes sum_j (w_j^(d))²=w²+2k²; each other logical label contributes lambda² by the old overlap of diagonal token coordinates. The original x/u code's off-diagonal compression entry is zero. For the first term this follows from the orthogonal logical labels. For the depolarizing term Tr_P fixes the same j in both old amplitudes; a t_(f,l) from V1 overlaps t_(d,j) only when f=d,l=j or when f≠d,l=f,j=d (diagonal overlap). No common (f,l,j) satisfies these conditions for both d=x and d=u. These are actual original coefficient identities, not assumptions of orthogonality of the two reduced receiver states.

Thus with c0=w²+2k² the full source effect is

    C1 = [<psi_d|Pi1|psi_e>]_(d,e) = diag(p_x,p_u),
    p_d = lambda2 ||a_d||² + k2(c0+2lambda²).

The exact original target rotations give

    p_x = lambda2 [c0 + 2wk(sqrt(2/3)+1/sqrt(3))
                       + 2k²(sqrt(2)+1)/3]
                       + k2(c0+2lambda²),
    p_u = lambda2 [c0 + 2wk(1/sqrt(2)+1/sqrt(3))
                       + 2k² sqrt(2/3)]
                       + k2(c0+2lambda²).

For example, for x the first U maps the matched target n2 to z and its other two target components are U_z n2 and n2; for u the corresponding nonidentity target components are U_z z and U_x z. This gives the displayed unequal overlaps from the original source, rather than introducing a different receiver.

At the original matched k=1/8, p_x=0.827505466212758 and p_u=0.809880229878750. In fact for every k in the original nonzero strength range (0,1/4], 0<p_u<p_x<1. Positivity follows from the second-term contribution; p_d<1 since ||a_d||≤1 and c0+2lambda²=3−16k+24k²<3. For the strict difference put A0=sqrt(2/3)−1/sqrt(2)>0 and B0=(sqrt(2)+1)/3−sqrt(2/3). Then p_x−p_u=2lambda2 k (w A0+k B0), and w≥2k. The lower bound 2A0+B0=sqrt(2/3)−(2sqrt(2)−1)/3 is positive. The exact code compression is therefore not proportional to the identity except at zero first strength, where both p values are one. All the original first/second coherent source columns have norm one and are mutually orthogonal; this is the unaltered writer isometry.

### 2. The unread first face loses a definite part of the complete original source-phase distinction, even though the beta block preserves it

Use the original unread minimal-face path with strength s on Pi1. With N1=I−Pi1,

    K_s=Pi1+(1−s)N1,
    J_s=sqrt(2s−s²)N1.

Both outcome maps are summed; all original writer records T1,T2 and original P,S are retained. No *face-outcome* record is coherently kept in this calculation. As in §143, this distinction matters; claims about global information cannot equate the different choices of retained factors.

Consider the two orthogonal original source superpositions with columns psi_+=(psi_x+psi_u)/sqrt(2), psi_-=(psi_x−psi_u)/sqrt(2). The difference of their input density matrices is psi_x psi_u†+psi_u psi_x†. The two normalized range/complement columns for each d are pairwise orthogonal across d and across sectors because C1 is diagonal. In the four-dimensional span formed by these original projections, the difference after the unread face has source-off-diagonal block

    M_s = [[sqrt(p_x p_u), (1−s) sqrt(p_x(1−p_u))],
           [(1−s) sqrt((1−p_x)p_u), sqrt((1−p_x)(1−p_u))]].

The complete Hermitian difference has trace norm 2||M_s||_*, where the latter is the singular-value sum of this two-by-two block. Put

    A=sqrt(p_x p_u)+sqrt((1−p_x)(1−p_u)),
    B=sqrt(p_x(1−p_u))−sqrt((1−p_x)p_u).

Then A²+B²=1 and direct evaluation of the two singular values gives the exact full retained source trace distance

    D_full(s) = sqrt(A²+(1−s)² B²).

It equals one at s=0. For all original nonzero first strengths we have p_x≠p_u and therefore B≠0, so *every s>0* causes strict loss of complete source phase distinguishability in the retained writer-record interface. At matched k=1/8 and a full sharp unread face s=1 this distance is 0.999738268219712, a loss of approximately 0.000261731780288 from the initial perfectly distinguishable original quantum pair. The loss is small but strictly nonzero; it is not erased by checking many matrix entries. By contrast the pure x/u population alternatives remain perfectly distinguishable in the complete retained interface because both range/complement source sectors remain orthogonal across those labels. Thus the effect has a genuine selective-retention character: it leaves the logical population distinction intact while reducing access to a relative source phase. The previous exact source preservation in the beta component of §§142–143 is entirely consistent with this result, but is not global preservation of every source distinction by the complete unread path.

If full source conservation is imposed on only these retained factors, this unread nontrivial first face is not admissible as an exactly lossless transformation. That is a scoped statement about recoverability, not a fundamental destruction of quantum information. The two-outcome operation can always be represented coherently as the isometry psi -> |0>⊗K_s psi+|1>⊗J_s psi; keeping that outcome register preserves the full input trace distances because K_s†K_s+J_s†J_s=I. The original calculation discarded that outcome register. Merely positing an additional coherent outcome store would be a further custody/operation premise here, not a derived Genesis primitive.

### 3. The original atomic-actualization predicates constrain this interface, but do not compel its first action

Read the original 2026-12-02 ATOMIC_ACTUALIZATION.md §§2–5,8–10 as stated, not as a new physical postulate. Atomic trace-nonincreasing CP branch + repeatability forces an orthogonal projector. Sequential primitivity of an *exact proper support loss* fixes corank one. Covariance of that specified class fixes its normalized orbit law. Section 8 explicitly has the stable identity/no-event endpoint s=0 as well as the nontrivial sharp endpoint s=1; its final boundary explicitly leaves the occurrence of a singular branch and native provenance order open.

The current first range-face family makes the difference concrete. Its K_s branch obeys

    K_s²−K_s=−s(1−s)N1.

Thus for 0<s<1 the actual amplitude cannot be a repeatable atomic branch in the sense of that theorem. Its trace-decreasing complement J_s has the same endpoint restriction. At s=0 the original identity is atomic and repeatable but does not create proper support loss; J_0 is zero. At s=1 both nonzero branch amplitudes are orthogonal projectors and repeatable. However on the original T1×P Hilbert space of dimension 27, Pi1 has rank 3 and N1 has rank 24. Neither is a corank-one projector there; each proper loss factors through a larger proper intermediate face, so neither qualifies as a primitive corank-one loss on this ambient interface. Extending them by identity on the other already-existing factors does not fix that rank deficiency. More specifically on the *actual original two-source input code*, the exact effect C1 has both eigenvalues strictly between zero and one. Both sharp branches have rank two when applied to those source columns. Neither loses a logical source direction, despite changing its weights and projecting its ambient support. The first joint range face cannot be identified with a primitive first support-loss event on that logical code either.

These facts do not rule out the original primitive-actuality theorem on an appropriate active carrier or a different source interface. They show that the particular successful conditional source-return route under examination is not an invocation of that theorem that forces a first event: the actual required proper primitive loss is not established, and assuming that it happened would supply the very missing occurrence.

### 4. A fully coherent original range-phase route exists without a newly added outcome register

There is also a direct old-operation alternative to the unselected unread faces. PR358 explicitly tested the four projector phases 1,i,−1,−i, including idle; §§121–124 derived the corresponding conditional phase type on the original intact/scalar range projectors. On the existing original range Pi1 or Pi2 define

    R_j(a)=I+(a−1)Pi_j, |a|=1.

This is unitary on the entire existing space. Test the same historical phase choices rather than inventing a continuous calibrated phase or an outcome store. Retain all three original writer records coherently, invoke R1(a) after the original second write, the remaining original U and third original write, then R2(b) on the original second record and current P, then the original receiver U. No q or range outcome is selected. All writers are the original isometries, all range-phase and controlled-U operations unitary. The full original source columns remain orthonormal throughout for every pair of those four phases; thus the entire source state, including its complex phase and any entanglement with an external reference, is exactly preserved by the complete conditional isometric path. Strict unitary/global information conservation does not require discarding the quantum record or adding a separate face-outcome state.

Projecting mathematically onto the same beta component as in §142, R1(a) replaces the unread-face weight by

    beta weight b_a=|a−1|² kappa1 kappa2 lambda1²,

and still leaves the same exact source isometry W rho W† in its coherent T2. After the third original writer and the old R2(b), the same source-return formula in §143 holds with r_b=2(1−Re b)kappa2 kappa3. In particular

    Delta rho_P^(beta) = b_a r_b [D2(rho)−Q_z].

Both signs a=b=−1 give beta mass 25/3072 at the matched source and a source-return matrix-unit factor 175/3538944≈0.00004944977937 (four times the earlier two unread sharp faces). A first idle a=1 produces no beta block at all; second idle b=1 produces no return from that block. These are exact complete-source-preserving alternatives using the same existing writer, carrier relationships and original phase-operation type.

Numerical full-output controls on the actual matched raw state with both signs give complete old K0=0.3199699984 immediately before the second sign and 0.3042062256 afterwards (after the same old final U). This is not interpreted as a uniform improvement of the full receiver; the exact source-specific effect in the beta contribution is the narrow positive result. All original writer records were retained in the complete isometry; tracing them only for the requested outcome statistics is not a claim of globally lost source information. The beta block is used as a mathematical additive decomposition, not a physically selected branch.

These coherent alternatives sharpen the remaining problem. Full information conservation really matters here: it excludes the nontrivial unread face on the complete retained source interface but permits both a consequential coherent phase and its idle counterpart. The original primitive-actuality theorem cannot select either nonzero phase as a proper atomic-repeatable support-loss event: each nonidentity range sign is invertible and its CP action is not idempotent as a branch (squaring the full reflection gives identity, not that reflection). Conversely identity is no proper support loss. The full coherent conditional route remains possible but not inevitable. We have not derived a rule choosing phase or compelling an initial physical event from the existing informational relationships.

**Premise ledger:** INHERITED: original V1/V2 coherent weak writer, raw x/u source, original pointer-controlled U, old PR342 unread faces, original PR358 projector-phase type, and historical conditional atomicity/repeatability/primitivity/covariance predicates. DERIVED: exact complete code effect diag(p_x,p_u) with strict inequality for every nonzero first strength; exact unread full-source phase-distance formula and surviving population contrast; sharp branch logical rank two and ambient composite proper losses, so no original primitive actualization from this range alone; exact coherent two-range-phase path preserving complete joint source info and its source-dependent return on the same retained component; identity alternative preserves information too. SUPPLIED: initial source and writer/U calls, coherent custody of old records, conditional first/second range phase or face invocation; the coherent outcome-isometry comparison is not an inherited physical record. NOT_DERIVED: native invocation, phase/branch selection, proper primitive logical support loss, or first physical actor. No new selected q, source-control label, new prepared state or physical time is used in the constructive coherent controls. Still no claim of an independently accepted native physics result.

**Next:** the original two-record range route has now separated (a) complete source preservation, (b) exact source-conditioned return, and (c) primitive physical actualization. It earns (a,b) conditionally under the same old coherent phase type, but does not earn (c). Do not continue optimizing invented continuations simply to increase the return. Reinspect the earliest original Genesis primitive-event/source rules and the archived native source/event milestone, focusing on whether any actually inherited relational condition demands a *proper* change in the physical information structure (as opposed to an assumed selected singular branch, prescribed support-loss task, measurement or external actor). If such a condition exists, test it on this actual coherent source or identify the exact source construction on which it is inherited. The old atomic theorem's corank-one conclusion may only be used after its stated occurrence/support-loss premise is earned; do not use that theorem to assume the first event.

**Verification:** standalone 21,856 assertions PASS (maximum residual 6.7584826624056404e-15); full candidate replay 10,030,445 assertions PASS (maximum residual 1.7053025658242404e-13). Five original first strengths, actual original full coherent source vectors, exact range/complement code compressions and orthogonality, four unread strengths and complete source-phase-distance trace-norm identity, branch repeatability and coherent outcome control, all sixteen pairs of original unitary phase values with every original writer record retained, arbitrary source covariance and exact beta-source output law. Numerical matrix controls, not original historical runtime replay or independent review.


## §145 — Original rank-derived normalization makes an existing source difference consequential without a handed target rank

2027-01-01 UTC | Original native-grammar reentry after the §144 conditional quantum range-route boundary. The source-first question is whether an existing original operation derives a necessary downstream structural response directly from the informational state rather than from an externally chosen new target. This section is a finite, original-software source investigation, not a physical quantum coupling, a new geometry law, a numbered-stage closure or independent review. It deliberately does not assume a mapping from P1 extensive grade or from a quantum state to the support masks. The native milestone requires a provenance-bound source difference, derived action and available retained consequence; the unsupported event/caller identification remains explicit.

### 1. Actual source reentry, not a new repair algorithm

Use two exact older implementations on their common rooted-star incidence object. [v16.26 original consistency-increment-law engine](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py), Git blob c10ac57f988a439144e21898bd2b33ece0838a9b, makes a supplied legal leaf deletion by `atomic(raw,before,index,leaf)`. It returns the actual after incidence, parent cover numbers, global h before/after and a structural trigger specifying that all previously minimal parent covers have ceased to cover. It does not itself select an index/leaf or launch the later normalizer. [v16.53 four-child original producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py), blob 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80, has a distinct, relevant R-case *actual caller*:

    k = identity[1]; tree = Q
    start = encode_roots(k, identity[2:])
    q = [coordinate(start, layout(tree)[0])]
    ... end = canonical(tree,k,q)
    path = normalize(start,tree,k,q)

The code itself computes the exact target rank from its actual input; no new q parameter is handed to the R-case at this boundary. The original canonical and normalization procedures select their own paths. Distinguish this caller from invoking normalize with an analyst-chosen q in another test. Its original default label priority and child presentation remain part of the software. No actual archived call from v16.26 atomic into this R-case has been found; the experiment supplies the cut and the data handoff to the original R-case. That is not the native physical event-to-action arrow. However it is possible to test a source-dependent case without specifying a target rank or destination table, rather than repeating a supplied-target normalization test.

The two data encodings have an exact type-preserving correspondence on this object. A v16.26 retained view labels a row of the support incidence table. Given non-root child i, define its v16.53 support R_i as the set of existing view indices holding i. This is the literal transpose of the same incidence table, not a label-to-quantum encoding, newly chosen destination or source-dependent relabeling. The root is held by every view. The v16.26 minimum number of views covering the root's children equals the minimum number of existing roles hitting all child supports, which is exactly the v16.53 coordinate at that root. On a single star there is no other nontrivial interior vertex in h. Thus the actual old R-case's q computed on the post-event table equals the old atomic event's h_after, by common combinatorial definition rather than by passing the event's declared q or trigger field into the new caller.

### 2. A fixed identical cut changes whether an existing informational relation survives

Use exactly four existing leaf children A,B,C,D on a single root, three indexed roles/views 0,1,2, all with the common root. Root membership is suppressed in the notation. Define the active and rank-quiet preparations

    active before : ({A,B}, {B}, {C,D})
    quiet  before : ({A,B}, {B}, {B,C,D})

They differ by precisely the B incidence in already existing role 2. The four-leaf union and the original parent cover number h=2 are identical. A, C, D have exactly the same indexed membership sets in both. Use the *same* original v16.26 atomic deletion, removing B from role 0. It is legal in both, since another view holds B; the full union stays identical. The resulting tables are

    active after : ({A}, {B}, {C,D})       h=3, trigger=true
    quiet  after : ({A}, {B}, {B,C,D})     h=2, trigger=false.

In both arms, the named initiating leaf and address are identical, and its co-holder information differs only by the original input bit. The parent changes its covering rank in only the active arm; the rank-quiet name does **not** mean that later normalization is inactive or that all local output states are unchanged. The receiver leaves A,C,D remain identical across the two arms immediately after the same actual supplied cut. Their initial local states do not contain the destination labels one will acquire in a later normalization.

This consequence is exact from the set system itself: the active post-event state needs all three independent covering views because each owns a leaf not supplied by the other two; the rank-quiet arm needs only two because role 2 covers B,C,D. The remote input membership difference therefore changes whether the original event increases an existing combinatorial informational rank. The old R-case reads the actual incidence coordinate and uses the resulting h as q=3 versus 2. It receives no extra bit, declared trigger, source-conditioned target q, root-step path, destination table or alternate consumer. The computation and normalization invocation are the original inherited software operations; the composition of the cut with this caller remains supplied. No physical time or rate is needed to state the rank distinction, which is a cover number, not a spacetime dimension.

### 3. The original R caller produces a receiver distinction across every shared presentation in this fixture

The original [feasibility.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/feasibility.py) (blob 9e995e21c9a477034a2fd4be615e28a2551b0bf9) constructs a minimum-width canonical arrangement of child supports and uses its positional lexicographic choice. For four width-one leaves, the canonical arrangement at cover rank q is exactly the sequence of role positions

    C_q=(0 repeated 5−q times, then 1,2,...,q−1),       q=1,2,3,4.

Proof: the minimum number of distinct roles for singleton root supports at rank q is q. In the original 1-before-0 membership key, the least role sequence repeats the smallest role 0 until there are only q−1 positions left, and then uses the distinct remaining roles in ascending order. Delaying a distinct role further would contradict the required rank. Choosing a larger role earlier produces a lexicographically worse valid sequence. This derives the closed form from the existing canonicalizer, not from an independently chosen receiver target. It also agrees with the independent original canonical-root checker for all four ranks (post-primary analytic diagnostic).

Thus q=3 and q=2 give, in whatever common positional presentation the original caller uses,

    C_3=(0,0,1,2),      C_2=(0,0,0,1).

Exactly two child positions differ. At most one is the source leaf B; at least one of the otherwise initially identical receiver leaves A,C,D must therefore end with different actual membership across the two separately executed arms. This is independent of the particular common child/role presentation because the same permutations are applied to both arms. It does not require identifying in advance which receiver child gets the difference, or handing the normalizer a source-dependent q. No requirement that the abstract normalization always executes in nature follows.

In identity order the actual restricted original R run returns the following complete root membership states (bitmask values in existing role order, root bit included):

| Original arm | Post-cut start | R-case internally computed rank | Original canonical final state | Primitive writes |
|---|---|---:|---|---:|
| Active | [3,5,25] | 3 | [7,9,17] | 12 |
| Rank-quiet | [3,5,29] | 2 | [15,17,1] | 15 |
| Negative source control | [3,13,25] | 3 | [7,9,17] | 11 |

The negative control is the active source with C added to role 1 rather than B to role 2. It undergoes the same named deletion, keeps h_after=3, and ends at exactly the same active canonical state. The original caller performs actual single-incidence edits, not just an externally evaluated final expression. Its later child calls read the resulting native supports. For these leaf children the final recursive call has no further internal repair; this fixture does not prove a new persistent receiver-history reader or later source-authenticating consumption. The endpoint membership differences are actual retained software state, not a separate analyst's receipt. A distinction in this common input rank through the choice already encoded in the original normalizer is a conditional source→record result, not a derivation of why the normalization is called.

### 4. Exhaustive shared-presentation and anonymous-record controls

Before the original Python execution the [bounded local scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/1f82f08a2e48484d5bbf615914861a6469532bd0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/NATIVE_R_EVENT_RANK_SCOPE.md) fixed the three source arms, exact shared 24 child presentations × 6 role presentations, predictions, negative controls and scope limitations. The analytical endpoint predictions predated the execution and were disclosed. We fetched the exact original six source files at the immutable old source commit, verified all six Git blob hashes, restricted only the original producer's spec list to genuine old R-case identities (180 distinct identities, each already in original specs), and called the actual original `producer.produce` R branch on that subset. No producer transition, canonical selection, rank calculation or path checker was rewritten. Used the separate [original verifier.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/verifier.py), blob 54e23706c170d0bb82c1b78161290145b6b99af7, to check its independent start and endpoint model, every state and every primitive move. Independently enumerated the hitting number. Both input and endpoint validity checks passed. Invalid sole-holder deletion, incorrect q and wrong endpoint were rejected.

| Shared presentations | Count |
|---|---:|
| Actual matched source pairs | 144 |
| At least one originally untouched receiver leaf differs | 144 |
| Exactly one receiver leaf differs | 72 |
| Two receiver leaves differ | 72 |
| Same-rank negative control has identical final state | 144 |
| No one fixed receiver leaf differs for all presentations | true |
| Receiver's anonymous equivalence partition differs | 108 |
| Receiver's anonymous equivalence partition agrees | 36 |

The last control is essential to parsimony. These leaves end with singleton role memberships. Their anonymous equivalence relation (which receiver leaves share a role) is a complete invariant of this three-leaf endpoint under independent permutation of the palette. At q2→q3, the third positional leaf is separated from the first shared group. If the original source leaf B occupies that third position, ignoring B leaves exactly the same receiver equality partition in both arms, and a re-labeling identifies their remaining local endpoint. Thus the source effect cannot be guaranteed in every presentation if the old role identities are forgotten. It is an indexed distinction under the same existing reference labels, not a presentation-free anonymous record. The role order and child presentation need not be prescribed to show **some indexed receiver changes**, but the physically available label identities and choice of which leaf can access the distinction remain unresolved.

As a supplemental endpoint-only analytic generalization (outside the frozen primary runtime fixture), for any rank increment q→q+1 with q∈{1,2,3} in this original width-one four-leaf canonical family, the last q positions change. Removing one source leaf leaves at least q−1 indexed receiver changes. The anonymous receiver equality partition changes except if the separated leaf (position 5−q) is the source, or, at q=3, if the other member of the original size-two group is the source. The original feasibility and verifier canonical routines directly confirm the four endpoint sequences. We make no claim that every such rank increment is realized by a same-cut pair or that the corresponding source would remain physically accessible. The primary actual-source result is the q2→q3 case above.

### 5. Scientific disposition and earlier boundaries

This is a reentry on an actual inherited structural operation rather than another supplied quantum phase. It removes the need for an independently chosen target rank and, within the demonstrated matched presentation class, an independently chosen receiver leaf. The source difference is an actual incidence bit, the named cut is the same, rank is determined by the existing compatibility cover, and an original normalizer responds with actual primitive writes. It supplies a conditional example of an informational distinction creating a geometry-like rank relation and being consequential to another existing structural relationship. The geometry here is strictly the native cover/consistency coordinate. It is **not** physical space, gravity or time.

Earlier [reviewed v16.53 rank-three receiver response](https://github.com/proteinfoldingengine/WetLabEngine/blob/92cf62c618cc9a22259e1917206400fa11bc0405/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood/V1653_COUPLED_RANK3_RESPONSE_REVIEW.md) removed a supplied internal path on a deeper fixed-rank fixture, with 16/120 informative matched orders and 104 negatives. The present construction is different: the two post-cut ranks are distinct, computed from the actual R-case input by the original caller, and the receiver-group indexed endpoint distinction is unavoidable across the shared presentations. This is not an improved claim about that fixed-rank fixture and not a proof that its P1 provenance or label-selection requirement has been resolved. The earlier [reviewed P1 grade realization](https://github.com/proteinfoldingengine/WetLabEngine/blob/5edb7634cfe9b094bf46f88c616f27b13ee6a26e/ResearchHistory/UQCF-GEM/research/physical-bridge/incidence_grade_realization/ACCEPTANCE.md) remains a separate typed conditional model; our source is the support incidence itself, not P1 extensive grade. Nor does this recover the scalar erased in the [grade-free relay](https://github.com/proteinfoldingengine/WetLabEngine/blob/6a9b4c8ee6a7d93fb374b6778c0dcdad824a9cf9/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-12-06_1420_trackQ_v72_RESULT.md). Do not equate the software case with the actual empirical quantum pruning occurrence.

**Premise ledger:** INHERITED: v16.26 actual incidence-deletion procedure and exact rank/trigger computation; common rooted star indexed supports; v16.53 actual R-case q computation, canonicalizer, original normalization and independent verifier. DERIVED: same-object incidence transpose and exact equality of the original two rank functions; exact matched source/cut with common initial rank, different resulting rank; R case consumes the post-event supports without handed q; at least one originally identical receiver leaf changes across every shared presentation, exact matching rank control and anonymous geometry boundary. SUPPLIED: initial source preparations, selected original cut, invocation of atomic then R caller/data handoff, existing role/child presentation as raw input. Original R case's canonicalization as an operational task is built into its software; it is not proven to follow from quantum information conservation. NOT_DERIVED: which primitive cut must occur, why the rank-derived caller is invoked, physical label/receiver availability, P1 extensive-grade acquisition, cross-carrier quantum identification, physical first actor. This is a limited inherited software source→consequence candidate with some premises removed; no assertion of normative physical enactment. There is no new externally imposed rank or new operation generator in the test.

**Verification and immutable evidence:** [actual replay script](https://github.com/proteinfoldingengine/WetLabEngine/blob/ac0cd7614e840dcd2609ac2e3632eae4fc8ea094/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_rank145/run145.py), [complete deterministic candidate results](https://github.com/proteinfoldingengine/WetLabEngine/blob/ac0cd7614e840dcd2609ac2e3632eae4fc8ea094/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_rank145/RESULT.json), [replay and source identity receipt](https://github.com/proteinfoldingengine/WetLabEngine/blob/ac0cd7614e840dcd2609ac2e3632eae4fc8ea094/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_rank145/REPLAY.txt). Exact original six Git blobs verified before importing, 144 matched presentations, 180 unique genuine original R-case rows, 15,896 local checks; correct source and negative controls, paths checked by the archived independent verifier. Original source bytes on the pinned repo, not mocks or a port. Two local replays and a repeat from the immutable evidence script matched RESULT.json byte-for-byte (SHA256 86e6815793406db285f90467863f10cb000145175cdbe6900c4d9f16b711744b; 32,741 bytes). This is separate from the cumulative quantum verifier (unchanged from §144); not a fresh inherited foundational campaign, independent human or AI review, or a physical result.

**Next:** test the first unsupported arrow on this specific original source-event route. Is there an actual inherited caller or consistency rule which binds this unchanged native post-cut incidence object to the existing rank-derived normalization as an endogenous action, rather than relying on an analyst invoking each operation? Inspect the exact original event/update and caller provenance, especially whether the rank increment or actual changed cover relation is *already used* to choose a subsequent retained record action without importing a target, named receiver, source role or schedule. A rank merely computed by a certificate is not a physical trigger. If the archive only supplies the caller, preserve this precise finite positive result and do not relabel it as first actor. Avoid extending conditional quantum controls already exhausted in §144 or attempting to reconstruct a grade that the old relay erased.



### §145a — The source bit itself can be an earlier original pruning event from exactly the same ancestor

Post-primary diagnostic, 14:16 UTC. Unlike an independently prepared pair of source records, the §145 active and rank-quiet states are both reachable from *one and the same original state*. Let S be the rank-quiet before table (AB,B,BCD), e the common deletion of B from role 0, and f deletion of B from role 2. Both e and f are independently enabled by the original v16.26 atomic law at S. The exact four-state diamond is

| Actual retained table | Native cover rank |
| --- | ---: |
| S=(AB,B,BCD) | 2 |
| S after f=(AB,B,CD) | 2 |
| S after e=(A,B,BCD) | 2 |
| S after both=(A,B,CD) | 3 |

The active before state of §145 is therefore the result of the *actual inherited atomic f* from the same original initial condition as the rank-quiet arm, which remains S if f has not occurred. We need not prepare a different receiver prior, a different tree, a source tag or a separately declared record with the answer. The source event f is silent to h when it first occurs but its effect is retained in actual indexed incidence. The same original event e has increment 0 when f has not occurred, and increment 1 when f has occurred. The converse order exchanges their unit increment attributions. Both complete two-event paths obey the original same-union rule, arrive at exactly the same full indexed state and have exactly the same total increment. A later original R call after both events receives exactly the same original input identity and cannot distinguish their execution order from the endpoint.

This is the earlier positive diamond principle of [v16.28](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.28-diamond-attribution-closure/RESULTS.md) (blob a22c25f8e7b35a800a499d4db8b29133543e5a3a) in the present actual source-specific model; the diamond itself is **not** new. What §145 adds is the direct connection to the unchanged original R caller's internally computed rank and actual receiver writes, on the same ancestor and shared original support object. Invoke that caller immediately after e, once with f already occurred and once with f not yet occurred: q=3 versus q=2, and the primary verified receiver-group distinction follows. No first-event label, supplied source-conditioned q or history object is passed to the R-case; the retained present incidence differs. If the caller is deferred until both e and f have happened, it receives identical input, and that distinction is gone. This is ordered informational dependence without a clock duration, **conditional** on the original operation calls and their order. It does not derive the choice of f versus idle, e's occurrence, or the invocation of R at either boundary.

There is a sharp additional rejecting control of the original “trigger” terminology. Immediately after e in the f-absent arm, the original atomic `trigger` field is false, but there are exactly two legal subsequent same-union deletions, B from role 1 or B from role 2. In the f-present arm the same e has `trigger=true`, yet no legal same-union leaf deletion remains: every non-root incidence is a sole holder. Thus the original calculated trigger is neither necessary for the existence of further legal pruning nor sufficient to launch one. It detects the change in minimum-cover compatibility, not a causal executable instruction. This matches the original code: `atomic` constructs and returns the certificate including trigger; `factor` advances by the actual returned `after` on a supplied endpoint, selecting an allowed removal by its outer enumeration and max(removed leaves), not by a predicate reading trigger. The actual v16.27 [engine](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.27-increment-attribution-closure/engine.py), blob 48f132d141167d9cd85ff79ec41720b5dca4f8bb, recursively enumerates legal steps against a supplied target and reads delta_h for attribution, not to originate its next operation. Neither of these is an inherited event-to-normalization dispatcher.

**Post-primary corroboration:** [script](https://github.com/proteinfoldingengine/WetLabEngine/blob/46d95a6e44888c592d9ef464f3ccef7ce8c7c6c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_rank145/ancestor145.py) and [deterministic evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/46d95a6e44888c592d9ef464f3ccef7ce8c7c6c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_rank145/ANCESTOR.json), SHA256 792282e5537d6c70287543ba0b6aabf4daf0f41a398d5a6b556ca6dec3e9322c. This was a separate analytical diagnostic after the primary study, not part of its prospective scope. Re-executed the exact original atomic procedure on all 144 transformed common initial states and both legal deletion orders, then the exact original restricted R-case caller with 108 distinct genuine original identities and the original independent path checker. 1,802 additional local checks PASS; two local replays and immutable script rerun byte-identical. The 144 matched cases have same ancestor, same complete two-event endpoint, different rank-record response if R is called after the common e before versus after f, and exactly 2 versus 0 next-pruning options. No native physical occurrence/selector inferred, no addition to the quantum verifier.

**Consequence for next investigation:** the source-bit preparation in §145 can be replaced by an earlier existing legal pruning event on the same common ancestor, but its actual invocation remains supplied, and so does the R handoff. The unchanged historical trigger is specifically a certificate flag, not an eligible launch law. The first unsupported arrow has sharpened from “where did the source bit come from?” to “what actually causes the earlier permitted operation and invokes the existing next caller rather than leaving the initial relation unchanged?” In this particular grammar the active post-cut arm even has no further legal deletion, despite trigger=true. Do not use increased cover rank as a new axiom of required activity. 

## §146 — Existing pruning admissibility can determine the only non-idle continuation

**Classification:** DERIVED within the inherited deletion-only, same-union prefix-view grammar; CONDITIONAL as an event-selection result; NOT_DERIVED for occurrence, native quantum interaction or physical initiation. The distinction is between knowing what a change must be if it happens and requiring change to happen.

### Exact inherited criterion and selection lemma

Use [v16.26 engine.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py) (blob c10ac57f988a439144e21898bd2b33ece0838a9b), specifically `atomic`: a nonroot incidence (i,v) can be removed iff v belongs to the prefix-closed view i, has no retained child in view i, and belongs to at least one other view. The last condition is exactly preservation of the union. This is not a new pruning predicate.

Let L(Y) be the full set of such legal deletions. Suppose L(Y)={(i,v)} and perform that one deletion. Counts of holders cannot increase. No other view changes, and in the same view deletion of v can only expose its immediate parent as a new leaf. A previously inadmissible nonparent incidence therefore cannot become legal: neither leaf status nor holder multiplicity can newly satisfy both conditions. The removed incidence itself is unavailable. Consequently L(Y') is either empty or {(i,parent(v))}. Induction gives a unique maximally extended deletion-only path from Y with no branching, endpoint or schedule supplied to define that path. Each subsequent actual deletion, if it occurs, is along the same view and ancestor chain; finiteness follows from the strictly decreasing incidence count. This does **not** assert that the maximal path actually executes. The inherited definition contains no rule to choose between a static state and its one legal non-idle continuation.

### Positive-rank selection in an original admitted source

Take p=(-1,0,0,1), root children A=1,B=2 and A child a=3. The two retained views, including root, are (0,A,B),(0,A,a). The sole legal deletion is A from view0. Removing A from view1 is forbidden because a still requires it; B and a are unique holders. Before, one view covers both root children (tau_root=h=1); after, neither does (tau_root=h=2), whereas tau_A remains 1. The original atomic call returns trigger=true and delta_h=1. No alternative non-idle deletion exists. The terminal state has no legal deletion. In the three-vertex projection without a, both deletions of A are legal, and removing A from view1 keeps h=1. The source relationship, not an external event selector, removes that silent alternative in the protected source. This source geometry is an admitted fixture, not derived from Genesis.

Exact enumeration using unchanged `engine.shapes(5)`, `engine.covers(p)`, and `engine.atomic`: 3,522 original enumerated source states, 19,995 legal atomic calls, 105 singleton states, 18 positive-rank singleton states (2 at four vertices, 16 at five), and 127 steps over their maximal singleton suffixes. No singleton positive-rank state below four vertices was found in this exhaustive declared enumeration; additionally at three vertices a chain has no branching coordinate and a star's duplicated leaves have at least two admissible deletions each. This rules out smaller positive singleton cases throughout the admitted rooted-tree grammar. The longest enumerated singleton suffix has three silent steps in a chain. These counts are verification, not a measure of physical progress.

### Direct connection to §145a: remove the supplied *second* choice

Use the §145a common ancestor (AB,B,BCD) with an additional retained private child b under B in view1: p=(-1,0,0,0,0,2), Y=((0,A,B),(0,B,b),(0,B,C,D)). The extra relationship is an explicitly supplied allowed structural incidence, not a new rule. Exactly two non-idle deletions are possible: e=(view0,B) and f=(view2,B). The former third deletion g=(view1,B) is now illegal because b needs B. If e or f occurs first, it is silent (h=2); the other is then the unique legal non-idle event and raises h to 3. Both orders reach the same terminal state, with no further legal deletion. In the original unprotected §145a source, g remains a legal quiet alternative after e or f. Thus on this protected source the first action can be left unspecified between e and f and the second event identity and positive rank increment follow **if a second deletion actually occurs**. The previous rank→R caller was a root-star interface; no claim is made that its original R branch admits this full extended tree, nor that root projection or invocation is intrinsic.

The two protected order paths were checked in all 720 shared nonroot and view relabelings; the unprotected controls in all 144. The old `atomic` accepts or rejects each candidate directly; a separate leaf and multiplicity predicate cross-checks its acceptance. The frozen prospective [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/80e2a0d484abd7e93810756a9ed83d023ab7f6e7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/NATIVE_SINGLETON_EVENT_SCOPE.md) is preserved. [Exact verification script](https://github.com/proteinfoldingengine/WetLabEngine/blob/4152a12b7c005285540bed061998182d8a88d4e3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton146/run146.py) and [result](https://github.com/proteinfoldingengine/WetLabEngine/blob/4152a12b7c005285540bed061998182d8a88d4e3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton146/RESULT.json) were retrieved from the immutable evidence commit and rerun with the verified original engine. All 60,444 local assertions passed; two local and the immutable rerun produced identical 1,540-byte result, SHA-256 de1afdb1d7ff59e9e2b09ae2c27ec764a96b601e580377bdeff1ee10b2a3b130. No new quantum verifier assertions; independent review pending.

### Premise ledger / boundary

- INHERITED: prefix-view admissibility, fixed union, actual leaf-deletion predicate, parent-local rank and diagnostic trigger (exact old engine).
- SUPPLIED: the source tree and view incidences, including b in the protected example. No new physical assumption is adopted by the test. The analyst runs admissible-call enumeration; this is not an endogenous caller.
- DERIVED: admissible non-idle deletion uniqueness in the fixture; uniqueness of each remaining non-idle event after a singleton; exact rank consequence; removal of the silent alternative by the existing private descendant.
- NOT_DERIVED: occurrence of the first deletion or any later deletion; the reason the state may not remain stationary; a link to quantum receiver access, physical event or Genesis origin. Adding an incidence (as allowed in later repair grammars) is outside this pruning-only lemma; no uniqueness claim about that larger move set.

**Next gate:** distinguish a conservation condition that truly forbids staying in the present informational configuration from the narrower guarantee that any admissible non-idle deletion has a unique identity. Do not treat a request for a maximal refinement, a target profile, or an externally invoked loop as an inherited physical necessity.

**Interpretation of h (source audit clarification).** The historical [v16.24 H0–H3](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.24-consistency-order/TYPE_AND_PROOF.md) defines h as the worst-case least number of jointly tested views needed to guarantee nonnegative gluing for all compatible formally nonnegative sources. It is not quantum Hilbert-space rank, entropy, the number of physical events, or a proof of actual source inconsistency. [v16.25 P4](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.25-pruning-refinement-closure/TYPE_AND_PROOF.md) proves that fixed-union feasibility of a fixed source c is invariant under these prunings. Therefore §146's positive h change is an exact change of worst-case informational consistency-test order, not a physical observable by itself. Next use the actual inherited extensive source pushforward on the same singleton fixture to see what changes in an actual locally retained source record and whether any nonzero response is necessary. Neither an arbitrary nonzero test source nor a new conservation/minimality requirement may be called derived.

## §147 — The unique old deletion has an exact actual-source effect and an exact surviving informational reference

**Classification:** DERIVED for the inherited formal rational source spaces and prescribed legal deletion, not an actual quantum state law. This specializes the existing v16.23 gluing theorem and v16.25 fixed-union refinement to §146's first unsupported continuation. It does not supply a physical trigger.

### Exact effect, including the silent case

Fix actual prefix-closed views Y_i of the common union U and a formal extensive source x in Q^U (or its nonnegative cone). Write c_v=sum of x_w over the U-subtree rooted at v. Under the pinned [v16.23 push and glue_many](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py) (blob b18f52109ccff9c7dc77542d3b8f3e5d5989102a), an actual local amount at a retained leaf v is c_v: each descendant atom maps to v since no child of v lies in this view. Suppose old v16.26 `atomic` removes that incidence from Y_i while preserving U. Its existing parent u stays. The pinned [v16.25 push_between](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.25-pruning-refinement-closure/engine.py) (blob e9c576a2590c8e16812f1b3fa0436111e3648f1c) therefore transfers c_v exactly to the original parent coordinate. Other retained local coordinates and all other views are unchanged. When literally zero-extending the coarser record into the fine coordinate space for comparison (as in the v16.23 inclusion), the difference is

    I P y - y = c_v (e_u - e_v).

Hence half the L1 change equals |c_v|, or c_v for a normalized nonnegative source. This is a comparison of formal source vectors, not an observed probability or quantum trace distance. The parent amount changes iff c_v is nonzero. In the nonnegative cone this holds iff some positive mass lies in the removed subtree. All mass could lie elsewhere even if the deletion uniquely raises h. Signed cancellation can make c_v=0 despite nonzero descendant amounts. Thus a change of consistency-test order by itself does NOT compel a nonzero change of actual source coefficients.

### One existing scalar restores the locally lost distinction

The local map P merges the v and u columns while retaining all other columns, so its kernel is exactly span(e_v-e_u), one-dimensional. Two normalized unit sources at u and v are distinguishable in the fine Y_i but identical in its coarser view. Without another value the deleted local degree of freedom cannot be reconstructed on the full source class (not a claim about every known input).

Because the union stays fixed, at least one other view retains v, and its local retained amounts summed over the descendants of v equal the very same c_v (v16.23 O3). Every such witness agrees, independent of which view is named, and no new source value, record register or selector is needed to *define* the scalar. The old local vector is exactly reconstructed by subtracting c_v from its post-prune parent amount and restoring the removed v amount as c_v. One independent scalar suffices; rank-nullity and the atom-pair witness show one is necessary for exact linear reconstruction from the coarse record in the unrestricted source class. This is not one classical bit and no actor is supplied by the reconstruction identity. The full family after deletion still glues to the same x using old v16.23 gluing: preservation resides collectively, despite local loss of independent access.

### Protected two-deletion case, actual effect versus structural legality

In §146's protected common ancestor (AB,Bb,BCD), b belongs only to view1 and is a child of B. Either admitted first deletion e or f may occur, and the other is then the only legal non-idle deletion. Both local changes transfer the SAME c_B=x_B+x_b to their existing parent root, once in view0 and once in view2; each is nonzero iff that scalar is nonzero. View1 is unchanged, retains both B and b, and supplies c_B from its retained amounts. At the common terminal state this single scalar plus the respective coarse vectors reconstructs BOTH old local vectors. It cannot recover which of e or f occurred first: the final family is identical in both paths for every source, not just the same h. This is an exact inherited reference/retention mechanism in the formal source space, not an inferred measurement, physical interaction or time.

As a negative control, the unprotected common ancestor (AB,B,BCD) still permits deleting B from view1. Exhausting the full original atomic relation yields all six maximal histories of length two, with four ending at h=2 and two ending at h=3 (counts, not probabilities). Every first cut has diagnostic trigger=false. Even prescribing maximality in the unprotected source would not select h=3 or supply physical initiation.

### Reproduction and boundaries

The [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f287d32b50363862fcdf58b964b0e0aa1cb6b1df/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/NATIVE_SINGLETON_SOURCE_SCOPE.md) was frozen before execution. The [script](https://github.com/proteinfoldingengine/WetLabEngine/blob/2f1f1ff5d3bc2ad1e030e0b97ce218099608645f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton147/run147.py) calls exact source push, gluing, and atomic code from the three verified old source blobs. All 105 singleton source states from the original shapes(5)/covers enumeration were tested, with 507 unit-source cases: 279 positive actual coefficients moved and 228 silent, including 40 positive-h/nonzero and 48 positive-h/silent cases. These counts describe fixtures, not physical likelihoods. All 105 signed atom-pair controls and the explicit signed child/parent cancellation control passed. On the extended protected source all 720 shared presentations and all six unit-source atoms gave 4,320 source cases (1,440 positive c_B and 2,880 silent), 8,640 full ordered two-step paths, and exact shared-scalar recovery with unchanged surviving view. The unprotected six paths were recomputed using the original atomic call. Total 410,336 local assertions passed. [Result](https://github.com/proteinfoldingengine/WetLabEngine/blob/2f1f1ff5d3bc2ad1e030e0b97ce218099608645f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton147/RESULT.json) SHA256 bafcda1df6f3d6cb299bdf8cab7970bc7b70da9a49cf40a0fca92accdd54ea03; two local and immutable-script replays matched exactly. No additional quantum verifier checks; independent review pending.

Premise ledger: INHERITED old union-preserving deletion, ancestral source pushforward, actual-source gluing and local subtrees. SUPPLIED source incidence and formal x (including normalization only when used), and choice to perform the deletion. DERIVED exact conditional parent coefficient change, one-scalar surviving reference and local recovery, unchanged global x and indistinguishable final order. NOT_DERIVED source support positivity, necessity of event execution, autonomous use of the reference, native quantum coupling or physical initiation. A nonzero formal parent coefficient change may still be silent in the inherited response class. Next inspect the actual old response law (v16.22 C+INV and its retained-map diagrams) on this same fixture: does any already retained response coordinate change, or does naturality precisely hide the change? Do not retrofit a response operator or invoke a new reader.

## §148 — The old source-transfer consequence is silent on every surviving inherited response coordinate

**Classification:** DERIVED consequence of the old source/response comparison conditions on the concrete §146–147 construction. The inherited Green response cannot supply a downstream observable change on an actually retained coordinate in this source-preserving deletion-only interface. This closes this particular candidate for a physical response bridge; it is not a universal impossibility theorem for Genesis.

### Use the actual old response, rather than a new coupling

The original [v16.22 producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.22-response-selection-closure/engine.py) (blob 9b71ce47bbef83132f00270f8a9a19e7721864d6) supplies `root_laplacian`, its exact inverse, `candidate(p)`, `candidate(p,True)` and actual P,I,R,H maps. The [inherited proof T1–T4](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.22-response-selection-closure/PROOFS.md) classifies every comparison-compatible formal linear response by one scalar a_k per lineage depth. In edge coordinates the source is c_v (subtree value), and the response edge difference is a_depth(v)c_v. The defining inverse equation selects all a_k=1 for the original Green inverse, not a physical force law. Use the actual balanced rational source space, sum x=0, and root-zero response representative from that old proof. In tests, use the balanced full-union basis e_j−e_root, NOT positive normalized masses treated as balanced sources.

Let an actual old atomic deletion take Y to Z=Y-minus-v, where v is a view-local leaf with parent u. The old source pushes P:Y→Z and inclusion I, response restriction R and ancestral pullback H satisfy

    R T_Y = T_Z P,       T_Y I = H T_Z.

Write y=P_UY x for its original local source, z=P y for its new source. In §147 the fine zero-extended coefficient difference is I z−y=c_v(e_u−e_v). However, the actual post-prune response on every surviving coordinate equals exactly the pre-prune restriction:

    T_Z z = T_Z P y = R T_Y y.

This is equality of the whole surviving response class, not merely a single expectation. In particular a nonzero transfer to an existing nonroot parent has **zero response change at that parent and every other retained response coordinate**. The proof is exact for the whole old comparison family, not just Green, because it uses its defining diagram.

### Where the missing response resides

The fine-to-coarse pullback comparison is T_Y y−H T_Z z. Ancestral pullback has the same potential at a retained vertex, and at v it uses its retained parent u. The only possibly nonzero root-coordinate entry of this difference is at v:

    (T_Y y−H T_Z z)_v = (T_Y y)_v−(T_Y y)_u = a_depth(v)c_v.

All surviving entries are zero. If a_depth(v)=0, the missing response itself is also zero regardless of c_v; the original Green has unit factor. Since another existing view necessarily retains v under same-union legality, v16.23 source/response gluing gives its same original edge difference a_depth(v)c_v, independently of the choice of that other view. The witness view and its response are unchanged. Actual overlap comparisons after pruning still agree; a pullback discrepancy at an omitted vertex is NOT a disagreement on an actual common retained coordinate. Reading that discrepancy as a physical signal would require a supplied fine-carrier comparison that the deletion removed from this view. It is the known inherited fine-response obstruction specialized to the §146 singleton and §147 source effect, not a new force law.

For the signed parent/leaf contrast e_v−e_u, the ordinary source projection P kills the contrast, the restricted response is exactly zero, and a Green response of 1 on the removed edge survives in the other record. This is a concrete old-source control. In the protected two-cut example (AB,Bb,BCD), both possible orders leave all surviving responses equal to their original restrictions; both lost B-edge differences can be calculated from the same surviving B reference. At the identical terminal family both orders remain indistinguishable.

A purported nonzero physical response on a common retained coordinate attributable solely to this deletion would require a different response law or operation, or specifically a failure of R T_Y = T_Z P on that source. It cannot follow from these inherited comparison rules. The old source coefficient change from §147 is real within the formal source category, but is not a new derived gravitational or quantum observation.

### Reproduction and consequence

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/8746e7d01744a35a4748bbc1951298ae4bc11cd5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/NATIVE_SINGLETON_RESPONSE_SCOPE.md) frozen before execution. [Exact script](https://github.com/proteinfoldingengine/WetLabEngine/blob/8a6a3f085afbefcbd13bb925fa2651b2fd3e0bde/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton148/run148.py) verifies hashes of all four unmodified source engines (v16.22/23/25/26), cross-checks old response and source maps, uses old root Laplacian inverse and unit/depth candidate operators, and tests complete balanced source basis matrices for each covered case. 105 original singleton states, 402 balanced basis columns with 279 nonzero removed subtree values; 22 singleton events have nonroot parent, yielding 50 basis columns with a nonzero transfer at an actual nonroot surviving parent. All such surviving response changes are zero. Old parent/leaf contrast controls passed. All 720 shared protected source presentations and 1,440 full two-deletion paths passed. [Result](https://github.com/proteinfoldingengine/WetLabEngine/blob/8a6a3f085afbefcbd13bb925fa2651b2fd3e0bde/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_singleton148/RESULT.json) SHA256 7b0ed420e40d7f8568a7c8728aeb3d47a9d70d3dab6f95755010cd374a3b7f01, 171,438 exact local assertions, two local and immutable-script replays matched. No new quantum verifier checks; independent review pending.

Premise ledger: INHERITED prefix deletion, balanced source maps, old linear comparison response family and original inverse, actual retained overlap. SUPPLIED source fixture and invocation. DERIVED zero retained response change despite formal source mass transfer, exact omitted-edge reference. NOT_DERIVED physical response, native use of that reference, actual execution or quantum coupling. This closes §145–148's fixed-union old Green-response route as an explanation of physical initiation. Do not add a response coupling to rescue it. Next search for an actual already-inherited native source-driven operation that consumes a surviving distinction (not a diagnostic or a hypothetical new observer); only proceed if its original invocation and source dependence can be traced.

**Historical reconciliation (Oct 14 and Oct 21).** [pruning_current_bridge/RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_current_bridge/RESULT.md) (blob 9d5230adcea0290ca2e5e2a66cbe24899f132bc1) already proves canonical tree balance for any fixed pruning, with zero current on all surviving edges. It expressly distinguishes source-grade change from physical flow. [source_enabled_record/JOINT_PRUNING_OPERATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/research/physical-bridge/source_enabled_record/JOINT_PRUNING_OPERATION.md) (blob 1282ad9ebc48c367de211c3ae770a3d877b2225a) already proves one global-leaf removal is jointly recoverable iff the other view retains that leaf, and exact local reconstruction by subtracting the retained leaf value from the parent. The present §147 specializes and extends that local reconstruction to a view-local leaf with a nontrivial global subtree, including shared-scalar reconstruction of two removed incidences; §148 verifies the historical surviving-edge boundary on that same construction and original Green/depth response family. These are historical corroboration and exact specialization, not independent discovery of the older general results. The new actionable value is identifying that the newly isolated singleton/unique continuation does not escape either older obstruction.


## 149. Historical graded obstruction identifies what was lost, not a source-dependent retained record (2027-01-01)

**Historical cross-check / scope clarification, not a new interaction law.** Following §148's surviving-response silence, inspect the original [v16.15F graded obstruction descent](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.15F-graded-obstruction-descent/RESULTS.md) and [actual gate](https://github.com/proteinfoldingengine/WetLabEngine/blob/136683fe57b894b9ffa7889f01eee569e973bc8c/ResearchHistory/UQCF-GEM/demos/v16.15F-graded-obstruction-descent/gate.py). The archived verdict OBSTRUCTION_RETAINS_PRIOR_GRADE_HISTORY is correct as a statement about full-fine obstruction on an ordered kernel flag. Does it supply an actual earlier numerical distinction or a source-driven continuation within the existing final retained state? No. This is a specific algebraic consequence and implementation boundary; the old verdict is preserved within its original scope.

Let X be the original finite rooted prefix tree, Y a root-containing prefix-closed subtree, P the inherited retraction-fiber source sum, L the original fine graph Laplacian, G its centered inverse, Q the centering projector, and T=QG exactly as in v16.15F. Put K_Y=ker P. Since the columns of P each sum to one, K_Y is contained in the balanced subspace 1^perp. On that subspace, L is invertible and LT=Q acts as identity. Consequently T|K_Y is injective:

    rank(T|K_Y) = dim K_Y = |X| - |Y|.

For any nested pruning path, the original gate's condition T(K_previous)=0 is therefore equivalent to K_previous=0. The historical four first-stage descents and eight later failures follow from this identity alone; they do not test which actual source distinctions survive physically. No additional metric, clock or assumed memory was inserted in this deduction. The graph Laplacian is the inherited mathematical object, not an emergent physical metric here.

An explicit basis of K_Y is d_v=e_v-e_parent(v) for every omitted v. Both vertices retract to the same retained ancestor, so Pd_v=0; these vectors are independent by the triangular tree incidence structure and equal the kernel dimension. With chi_v the indicator of v's fine subtree, L chi_v=d_v and T d_v=Q chi_v. Thus the original fine response retains a mathematical image of each omitted contrast, but T restricted to the final kernel depends only on the endpoint Y, not on the order of deletions. Intermediate embedded kernels distinguish the order of the removed edges; their cumulative final subspace does not. For example, the original first fixture permits 24 distinct complete leaf-removal flags, all with exactly the same final obstruction matrix under the original nullspace basis algorithm.

Even the old positive-source interpretation cannot supply source values from the final local source: compare the two normalized strictly positive formal vectors x=1/|X| and x'=x+d_v/(2|X|). P x=P x', but T x'-T x=Q chi_v/(2|X|) is nonzero. These are algebraic controls, not derived physical preparations. The original gate has no actual x input: it constructs a kernel basis, calculates T on that basis and returns ranks. It chooses a valid deletion path by maximum (depth,address) among eligible leaves (not a native invocation nor intrinsic ordering). It neither writes that lost numerical distinction to a current retained owner nor consumes it as a guard. An unchanged witness in the §147 multiple-view experiment can retain a relevant subtree total, but that is separate custody; §148 already proves the native surviving response is silent on this same deletion. No new use is derived by classifying the fine-space obstruction.

**Verified replay.** Exact original gate and pruning-consistency implementation bytes matched blobs 8b0ebe14f073437f3f5f97c3e750aa09fc86531a and 94d946dfc5fb5aa150834a807eb35c29b3133604. The original 12-stage audit reproduced. All lawful deletion orders to each of the four original coarse fixtures (24, 6, 6, 2; 38 total, 136 path stages) checked with exact rational arithmetic, original Green matrices and nullspace routine, and independent subtree-basis formula; all four endpoint obstruction matrices order-independent within their respective cases, and positive-source twins passed. Scope frozen at b673c7bc3b3be906b11ff66bc27fe4013551a391 before replay with analytical predictions disclosed. Two local runs and immutable published script replay agreed byte for byte: [script and result](https://github.com/proteinfoldingengine/WetLabEngine/tree/f611ec76f94d9777e9c91b32144c90fb88cd790c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_obstruction149), script blob 0e73a1692ab8553745bb9255ef66745f45495a5f, result blob b3d62dd6480af6ef253eba650cffcb4792ac8f29, result SHA-256 9843f1157336a7d983691a991baac63a379a1feaabd7087af5c473c4c41eb915. No new quantum experiment or independent review.

**Implication for CRR and first actor.** A mathematical space of possible lost distinctions is not the information that actually survived, let alone a law that requires using it. The historical v16.14F quotient-carrier distinction and v16.15F non-descent result narrow the question: only the full assigned filtration carries this form of order, and the calculated obstruction is not a stored physical source or trigger. Do not promote the historical rank label as a new native memory mechanism. Seek a different exact source-sensitive operation whose existing caller has the necessary custody. The V957/V960/V970 event-generator implementation search retrieved prior reports/data and already-inspected archive records, not missing source; that previously parked lead stays parked absent new source evidence, without a universal absence claim.


## 150. An existing V1712 read is exactly blind before the next stored-patch merge makes its distinction visible (2027-01-01)

**Positive, conditional original-code witness; no new physical mechanism.** §149 distinguishes a calculated space of possible lost values from an actual retained value. Older [V1712 code](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein_13_V1720%20retained_bridge_core/v1712_rg.py) does write a numerical patch and reuse it. The Dec5 [patch-write proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/3eed004b75346d34ca6b0698cf27f213da4f6733/ResearchHistory/UQCF-GEM/research/physical-bridge/forced_parent_deletion/V1712_PATCH_WRITE.md) already establishes a source contrast changing a next-scale median; [source contrast proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/a499e36e4ae647c5a2cbfc6bfe12c36fd49cbdfb/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/V1712_SOURCE_CONTRAST.md) establishes exact retention and erasure conditions. Neither is rediscovered. The narrower new test is whether **every existing scalar read can agree at the first two levels, including after the source has been merged, yet the unchanged next-level operation detects the retained but silent distinction**, without having read or stored the scalar outputs as control information.

Write C(a,b)=a+g² K_a b, K_a=diag(a)P−diag(Pa), with the literal cyclic predecessor P and g=17/100. Original rg_step writes C into the next patch array. The actual Q_at_scale loop reads the norm of Qtensor from each sampled patch and reports its median, then calls rg_step. It never feeds that median or a prior read into the merger. Fix declared six-coordinate inputs a=d=(1,1,1,1,1,1), c=(1,2,3,4,5,6)/2, b=(2,1,1,1,1,1). Compare the exact two stock-pairing histories from [c,c,a,b,d,d,d,d] and [c,c,a,Pb,d,d,d,d]. These are supplied mathematical controls, not claimed samples from the original seeded Gaussian generator; all positive, all other inputs fixed. c has distinct entries and remains identical in each history, so the change is not a global rotation of the system.

For either history, C(c,c)=c and C(d,d)=d. From a uniform a, r=C(a,b)=(0.9711,1.0289,1,1,1,1), while the alternative r'=C(a,Pb)=Pr=(1,0.9711,1.0289,1,1,1). They are genuinely different stored patches, both with the same read norm. In the original Jacobian J(q)=I+gK_q and symmetric G=(J+J^T)/2, conjugating q by cyclic P conjugates J and G, and the finite-difference coordinate derivatives transform by the corresponding permutation of their index. The full Q tensor transforms by the same coordinate permutation on all three indices, preserving its Frobenius norm (also the eigenvalue floor, if required). Hence the individual scalar norms at level 0 and level 1 are exactly pairwise identical, not just a median cancellation. The stored r vs Pr difference is used in the next existing merger C(c,r) versus C(c,Pr), whose reference c is the common original first pair result, not newly created or selected from the contrast. Because that reference is held fixed and nonuniform, it need not co-rotate with the source.

**Exact calculation of the existing read.** With D_k=∂J/∂q_k, in the unclipped affine region the original formula is Q_k=(D_k+D_k^T)/2−D_k^T G−G D_k. The finite differences are exact in rational arithmetic because G is affine there. Exact LDL^T positivity of G−10^(−6)I for all evaluated q and every ±10^(−4) coordinate stencil verifies the archived floor is inactive; this is not a model alteration. At level 2 the affected patch's squared norms are 454493168008747398560299/4000000000000000000000000 versus 454727681268833291024677/4000000000000000000000000. Their difference is 117256630042946232189/2000000000000000000000000 > 0. The other level-2 patch is the same d, so the original median of the two norms also differs. Numerical replay of the unmodified historical rg_step and Qtensor (original loop, controlled input) gives:

| Existing block size | A median | B median |
|---|---:|---:|
| 1 | 0.3547220179236705 | 0.3547220179236705 |
| 2 | 0.3547220179236705 | 0.3547220179236705 |
| 4 | 0.34590128011551163 | 0.34594475693091453 |

Median difference at block 4 is ~0.0000434768154. Exact rational norms and archived floating reads agree within 2.25e−13. Scope pre-frozen at 5f5c3da35c95259adcfd88dfdee3051672fc976c. Two local and immutable script runs reproduce bytes: [runner and results](https://github.com/proteinfoldingengine/WetLabEngine/tree/0ecb1b634b108f5ae2406acc6f568df2471f66ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_v1712_150), source blob bc4504edbde3bc35815959f7f52288a57dced81a; runner blob 21f8b35a3e3784691b85e49a2aabafb09c908a30; result blob 47cb1c187dfd9c28699ef7971ca9f65bdf54e840; SHA256 1c106baa1fdf952010197ea67c1ccf86f21a11eb73a2259efce8664516918032. No new quantum count, no independent review.

**CRR connection and boundary.** This is a genuine existing-program instance of information surviving two identical diagnostic readouts and becoming accessible at a later original read. It uses the actual stored numerical object, not the label of its history, a separate register, observer, changed detector, or externally selected measurement outcome. It is a classical/signed patch model, not a quantum law or physical geometry result. The original programmer supplied starting array dimension, pairing/order, g and predecessor; the controlled preparation is also supplied. The repeated merge is called by the loop, not compelled by information preservation. No P1 grade-to-patch custody mapping is earned; no new primitive may be inserted. The new evidence is delayed native consequence under those conditions, not why the merge must occur or how a physical carrier arises. Avoid reopening known orientation and fixed-pairing obstructions without actual new source evidence.


**§150 auxiliary all-rotation check (same fixture, not a new numbered finding).** The six cyclic rotations of b all give equal individual norms at blocks 1 and 2, by the already established cyclic covariance. At block 4, exact squared-norm numerators in rotation order 0–5 are 1817972672034989594241196, 1818910725075333164098708, 1818911438204951533326172, 1818912389044442692296124, 1817801064393585418198612, 1820107458605119556766172 with common denominator 16000000000000000000000000. All are distinct; the other patch is unchanged, so the old median separates all six exact alternatives. The closest median gap is only about 3.30e−8; full spread about 1.07e−4. Do not claim a robust detector. Independently recomputed using integer arithmetic on q scaled by 200000000, G scaled by 40000000000, and Q scaled by 4000000000000. The minimum exact diagonal-dominance margin across the six G matrices is 0.1873030286; the original ±10^−4 stencil changes a row bound by at most 1.7e−5, so no floor activation. For any strictly positive fixed left reference c, K_c diag(c)=diag(c_i c_(i−1))(P−I), hence ker K_c=span(c). Distinct rotations r_i of the first resulting patch have identical sum, so their nonzero differences cannot be multiples of strictly positive c. Thus their stored second-merge outputs remain distinct for every such c. In particular, a uniform c retains those differences but leaves all six scalar norms equal by equivariance. The nonuniform c in §150 does not prevent the source distinction being erased at this merge: it makes an already surviving distinction visible to the existing scalar read. No endogenous reference selection or actual invocation is earned. This is an auxiliary exact arithmetic check, not another historical generator run or independent external review.


## 151. An actual earlier route-memory write can select a different later route in the original V222 caller (2027-01-01)

**Historical conditional source-to-action result, not physical initiation.** Following §150 (an actual retained patch gives a delayed read consequence), seek a different historical operation where an actual earlier write influences which later operation is carried out, rather than only its output diagnostic. In the archived [V222 retained-atlas capacity proof script](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/retained_atlas_capacity_law_proof.py), the running toy simulation has an existing route-memory field that is written by its own path execution. The original program subsequently consumes that field in register updates and uses the updated register in its route cost. This is an actual source-dependent software feedback loop. The graph (coordinate-based nearest neighbors), endpoint pair list, original memory fields, parameters, action objective, repair rules, clocks/schedules, initial invocation and shocks are supplied by the model. Nothing here establishes they are fundamental or that a physical event must occur. Do not conflate the historical capacity-law calibration with this new causal source test.

The exact original chain within run_atlas_case is:

1. shortest_path computes a route using the current edge_terms; cost_index is prescribed 0 before t=48 and 1 thereafter.
2. Each traversed pair (u,v) receives load += .03, route_memory += .017, and rotation updates. route_memory has an existing per-step factor .987.
3. The same stored route_memory[i,j] enters the later register[i,j] += .0018*route_memory[i,j] update, followed by clipping. Future base repair also reads register. The existing edge_terms contains (1+2*(1-addressability_average))/(.20+register_average+EPS) in its metric cost. The action cost adds the already prescribed holonomy, rotation and load terms.
4. The next original route query reads those current costs; once a different path wins, the original update loop writes its own new load/memory/rotation on the selected edges. No later destination or path label is handed to this comparison, but the endpoint pair and route-selection rule are already supplied. In particular, this old implementation has explicit route_memory and register arrays, unlike the no-new-register goal of quantum CRR.

**Prospective causal control.** Freeze at a81525160c9fbca48973a1916ed8cc6abb3b18a4: first eight calibration cases from the actual build_validation_cases(seed=222) parameter generator, no retuning. Compare the unchanged original run (with trace-only instrumentation verified against uninstrumented return) against omitting exactly one existing write, the first route_memory += .017 in t=1. This omission is an analyst's counterfactual, **not** another native admitted operation. The original first paths, load, rotation, holonomy, starting state, parameters, RNG seed and all other instructions are identical. In all eight cases the predicted first-update difference .017*.0018=.0000306 appears in actual register, while load/rotation/holonomy and addressability remain equal. This establishes the source path at the first step rather than merely correlating two different initial preparations. Later state feedback can spread that difference; we do not pretend the register is the sole varying field at the eventual route fork.

| Original case seed | First stock write edge | First different selected route (iteration) |
|---:|---|---:|
| 70000 | 16–14 | None in 260 |
| 70023 | 7–1 | None in 260 |
| 70046 | 2–0 | 159 |
| 70069 | 2–3 | None in 260 |
| 70092 | 14–3 | None in 260 |
| 70115 | 2–3 | 87 |
| 70138 | 3–13 | 212 |
| 70161 | 16–5 | 62 |

In the earliest divergent case, 70161, pair zero uses exactly the same initial endpoints (16 and 7). At iteration 62 stock chooses 16→5→11→12→15→7, whereas the single-memory-write omission selects 16→2→5→11→12→15→7. The two candidate costs in the stock state are 17.042171377859283 and 17.042927349851972 respectively. In the omission state, those same candidates cost 17.044843957252898 and 17.043678744695313 respectively. This is an actual strict winner reversal, not an equal-cost priority or externally supplied route. The stock route includes source edge 16–5; the alternative writes load and route memory to 16–2 and 2–5 instead. The first divergent route changes the next-step load array by .03 in max norm (path multiplicity may change increments in other cases), and the prior-to-choice load difference was zero. Holonomy/rotation/register and route memory also differ. The three other divergent cases have strictly different winning costs, documented in RESULT.json. The four nonforking cases have the same immediate memory/register contrast but no different selected route within the stock 260-step run; retention is not sufficient to change a discrete winner. No frequency or robustness inference from eight fixed cases.

**Verification.** Original source blob c0233e203257c9703d89587f7c4f585ed52b6c1c verified. All eight trace-only baseline returns equal uninstrumented original returns. Two local runs and immutable script replay produce byte-identical [runner and results](https://github.com/proteinfoldingengine/WetLabEngine/tree/2b419475feb11c8d273abb1ea5a7f0c6160843bd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_v222_151), runner blob d9eaf5c0d20f5844d886d2dbd2d071f620a3ca13, result blob e693ed28fd7c1ca1272c9ca752e42fd97615b454, SHA256 f92447f68aef2c626c060e0e8a2bea67edb2c68c038c35526d61d349b5897c2c. The script uses original code in both arms except one explicitly marked omission, and original parameter generator with a capture stub only to recover the declared inputs. The mode switch to action cost and loop's externally indexed clock remain unchanged. No external independent reviewer or quantum assertion count.

**Implication and next gate.** This is historically distinct from §150: here earlier information, generated during the original execution, alters a later actual choice of route and consequent field writes, not just a scalar read. It illustrates the structural distinction between a stored value, its availability for an existing operation, and its consequences. The illustrative source dependence is not yet the native Genesis source-to-receiver law: explicit history arrays, numerical gains, cost function, graph and activation are handed. Do not propose these as new primitive physics. Seek actual native custody and a justified invocation, not another route-memory parameter sweep. Early V1688 visualization/review source inspected separately: the code uses an explicit edge list, computes a directional scalar independently from each edge's source Z and target state, and multiplies scalar diagnostics without forwarding a changed state to the next edge. Thus it is not this kind of existing source-driven action and remains a historical directional-read result only. No additional conclusion about the absent V1688.55–V1696.6 producer is inferred.


## 152. In the original nonorthogonal quantum triad, certainty selects only a repeat that does nothing (2027-01-01)

**Exact state-dependent availability boundary, following the V222 feedback witness.** The user wants the quantum state itself to perform the role of retained information, without supplying an extra memory or routing rule. Reuse the original [active_event_projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/predictive_consumer.py) and [branch_update](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/branch_order.py) rather than importing a new control. These are the same proof-source files frozen in PR282. Let the corank-one faces P_i=I−|n_i><n_i| have n_0=e_0, n_1=(e_0+e_1)/sqrt(2), n_2=(e_0+e_1+e_2)/sqrt(3). Start with full-rank I/3 and consider the original successive selected Lüders branches. No extra register, basis chosen beyond the inherited triad, or outcome ordering law is introduced. The three nonorthogonal projectors do not constitute a normalized three-outcome POVM; the following probabilities are success probabilities of their respective binary face tests **if performed**, not mutually exclusive outcome probabilities of a single measurement. The word is supplied in the original branch caller.

For any state supported in im P_i, the probability of a successful P_j branch is Tr(P_j rho). For i≠j, the compression P_i P_j P_i=P_i−|P_i n_j><P_i n_j| has eigenvalues on im P_i equal to 1 and w_ij=|<n_i,n_j>|². Thus

    w_ij <= Tr(P_j rho) <= 1.

The lower bound is attained by the normalized projection of n_j into im P_i (a mathematical pure-state witness, not necessarily an actual finite branch from I/3). The upper bound is attained in the common line. The values of w are:

| Last face / candidate | P0 | P1 | P2 |
|---|---:|---:|---:|
| P0 | 1 | 1/2 | 1/3 |
| P1 | 1/2 | 1 | 2/3 |
| P2 | 1/3 | 2/3 | 1 |

**All finite histories theorem.** Because the loss normals are pairwise nonorthogonal, ker P_j intersects im P_i only in zero: the nonzero vector n_j is not in the plane perpendicular to n_i. Therefore P_j maps im P_i injectively onto im P_j (both dimension two). After the first successful branch of I/3 the state is faithful on im P_i. Inductively every finite nonempty word of these original projectors has positive probability, rank two and full support in the last plane. For j≠i the expectation of P_j is strictly between w_ij and 1, since a faithful positive state assigns positive weight to both distinct eigen-directions of the compression. For j=i the probability is one and the normalized state is unchanged. Consequently **none of the existing three faces is excluded at any finite depth; the only certain next face is the most recent one and applying it again is exactly idle.** The same carrier can retain nontrivial source distinctions and vary later probabilities, but cannot use strict certainty or impossibility to choose a nontrivial next operation within this inherited fixed family. This does not assume that a law must select only certain tests; a probabilistic occurrence law remains a separate missing input. Nor does it rule out other instruments, joint states, coherent branches, or a derived changed family of operations.

Contrast the original coordinate-plane qutrit control already corrected in prior research (orthogonal loss normals, two different labels collapse to a line and an additional distinct face is impossible). That is genuine rank-dependent selection of permitted faces under a supplied process, but consumes the logical coherence. The present nonorthogonal geometry permits full two-dimensional conditional rank indefinitely at finite depth yet never rules out the two distinct candidates. This is a specific sharp boundary, not a new assertion that retention generally forbids routing.

**Verification.** Exact rational projectors, compressions, lower-bound eigenvectors and polynomial identities checked, and all 3,279 words through length seven (6,558 distinct next-face tests, all strictly between pairwise bound and 1) cross-checked with literal archived branch_update on same inputs. Original source blobs 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 and 6f089b7ff2e64a78abed41bf78af42c6307a8f82 confirmed at 6f747e7c2226116e8d8d390c727176a6ff1bb752. Author-side maximum original function residual 5.56e-16; minimum distinct success through depth seven at depth seven is 2507/4758, not claimed sharp over unbounded reachable histories; all-history statement follows independently from injection and compression. Scope frozen 0cc653c3769106d2dac5c0f88d10c60cdec6439a before replay, two local and immutable script runs byte-identical. [Runner and result](https://github.com/proteinfoldingengine/WetLabEngine/tree/23b8e4f48090c5d613843b1f287eec23525873a6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_triad152), runner blob 8777b20dc61a4a1a05761d46aef47b21596f93b8, result blob c68d6ecc2857e42555301606cb1f9d431e006eb8, SHA256 780ceeb7d1f0bc49a5cbdf88994561d83cb18d9ed37dd94bca2c27e2d5359f98. Separate replay, not a new full quantum-verifier cumulative count or independent peer review.

**Next gate.** Availability-based deterministic routing in this exact triad fails for a concrete geometric reason, not lack of stored state. V222 chose a strict cost winner using a supplied objective. The quantum geometry supplies different per-face likelihoods but no required nontrivial choice. Do not supply a maximization, tie break, measurement clock, or fixed chronological rule to emulate the classical solver. Search for an inherited quantum relationship that changes the *available operation family* rather than merely its per-face probabilities, while preserving global information. The first actor remains open.


## 153. An original normalized quantum instrument separates probability of change from history-conditioned probability of its destination (2027-01-01)

**Positive conditional quantum-state routing, preserving the exact invocation boundary.** Following §152's individual face-test result, distinguish an actual normalized instrument from a selectable family of separate tests. Reuse the original four-outcome qutrit [history_algebra.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) from the earlier all-history investigation (PR225; hash-pinned source copied into PR282). It has tetrahedral loss normals (±1,±1,±1)/sqrt(3) with the four existing even sign patterns, P_a=I−|n_a><n_a|, and E_a(rho)=(3/8)P_a rho P_a. Because sum P_a=(8/3)I, this is a normalized instrument, not three separately selected binary tests. Earlier work already established first-event probabilities 1/4, the first conditional transition table (3/8 repeat, 5/24 per different outcome) and distinct-order states of equal likelihood. We do not rediscover them. Ask whether the already-written carrier state biases a later direction without another memory register or a supplied routing objective, and independently whether it changes the probability of a nontrivial state change.

For every unequal pair of tetrahedral normals, squared overlap is 1/9. The same rank argument as §152 gives a faithful rank-two state on its last plane after every finite nonempty history from I/3. The exact next-outcome probabilities of the single existing instrument are p_j=(3/8)Tr(P_j rho) with all nonrepeat p_j strictly between 1/24 and 3/8. The repeat branch has p_i=3/8 for every such history and leaves the normalized state unchanged. Every other branch has a different support and **necessarily changes that state, conditional on that branch being actual**. Therefore

    Pr(support change | any complete past after first event, next instrument call) = 5/8.

By the chain rule the binary repeat/change indicators for further supplied calls are iid Bernoulli(5/8) although the actual four-valued labels generally are not a Markov chain on the last label alone. Probability of no change over N further calls is (3/8)^N, and expected count of further calls until the next change is 8/5. These are invocation counts, not elapsed physical time and not a probability that an invocation occurs. If infinitely many calls are stipulated, eventual change occurs almost surely; stasis remains allowed when calls are not required. The unread channel fixes I/3 exactly. Thus a stationary global density between supplied unread calls is compatible with nontrivial selected histories.

**History determines which available direction is likelier, not the aggregate change weight.** Consider two different original two-event histories (1,0) and (2,0). Both occur with cumulative branch probability 5/96, have the same last plane P0, and their normalized density spectra are (0,1/10,9/10), but their earlier informational distinctions remain in the state. For any distinct a,b the normalized carrier after (a,b) is P_b P_a P_b / (10/9). Its two active eigenvalues prior to normalization are 1,1/9. Therefore the next same-face probability is 3/8 and the return to previous face a is (3/8)(1+1/81)/(10/9)=41/120. The other two distinct faces have equal weights by the tetrahedral symmetry fixing a,b, so each is (5/8−41/120)/2=17/120. Exact old-instrument result:

| Previous branches | next 0 | next 1 | next 2 | next 3 |
|---|---:|---:|---:|---:|
| (1,0) | 3/8 | 41/120 | 17/120 | 17/120 |
| (2,0) | 3/8 | 17/120 | 41/120 | 17/120 |

Here neither route is selected by an external optimizer: the inherited single four-branch instrument's Born statistics differ solely because the actual preceding branch state differs. Conditional on a switch, the return to the previous distinct face has probability 41/75 (54.67%) versus 17/75 (22.67%) for each other distinct destination. Total variation between the four-outcome distributions is 1/5, and between switch-conditioned distributions 8/25. This is not a guaranteed route selection or a new required action; no distinguishable nontrivial face is excluded. It is an original quantum instance of route *preference* being encoded in the current carrier, without algorithmically giving the next outcome its previous label. The comparison conditions on specified earlier histories and is not a claim to have derived those histories' actual occurrence. Earlier transition_matrix returns the first two-event law from P_a/rank, not the whole chain; applying it unchanged at depth three misses the 41/120 versus 17/120 split.

**Verification.** Scope frozen 18f5d8284bc5a0c06824e8a9b32475e2854c65a8 before replay with predictions disclosed. Exact rational projectors and normalization, all 12 ordered distinct two-event histories, all 5,460 nonempty words through depth six checked against the unmodified original branch functions (max residual 2.25e−15). Exact total probability and entire binomial switch-count mass distribution verified at each depth, not merely sample means. Two local runs and immutable readback replay identical: [runner, result](https://github.com/proteinfoldingengine/WetLabEngine/tree/0ece56eec9d5641aa604dd1f297d7a6af545b753/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_tetra153), original source blob 44dfe458bfb620ca219c2351f4d4c5fc1d133613; runner db2a0793aec853c83129e3f1d1e0d03849a6f98a, result 8161462f4d364ae7dacbfe5e2e48de036533841f, SHA256 28e78be940824fa7b3a39e2fca91bd82d51f805c54e44a2114b8a6bbe9255603. No independent review or new full-verifier cumulative count.

**Comparison with V222 / CRR.** V222's actual original write changes a later deterministic route via supplied cost and separate existing storage. Here, in the original normalized quantum model, the state itself changes the later relative route weights with no new storage and no choice of optimizing rule, but the probability of a change is exactly independent of history. This separates the destination question from the initiation question: retained information can be consequential in the statistics of a supplied future occurrence without determining whether the occurrence takes place. The class of existing branches has not changed, and there is no derived initial invocation. A genuine native bridge must earn the latter rather than interpreting the geometric waiting-count law as a clock or proof of physical initiation.


## 154. Identical original quantum branch maps conceal different closure-derived operation algebras (2027-01-01)

**New exact selected-history collision; stronger than an identical final density.** §153 separates history-conditioned destination weights from actual invocation in the fixed normalized instrument. Here ask whether the earlier Genesis proposal for a history-dependent change of accessible algebra can be determined by the live quantum carrier alone, without storing or supplying history. The original [closure_descent](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/closure_descent.py) calculates canonical direct-rotation holonomy from a list of projectors and obtains a spectral pinching/commutant from that holonomy; the original [subspace_holonomy](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/subspace_holonomy.py) also calculates the actual selected Lüders branch product and its polar split. Earlier work already established noncentral triadic holonomy, the holonomy-based descent candidate and the destructive effect of exact pinching; it also showed that holonomy residue alone cannot determine predictive branch state. The present test is the converse: can the full selected quantum branch operation itself determine the relevant holonomy-based algebra? No, for this exact inherited triad.

Use the same three P_i as §152. The published geometric Kato holonomy for one oriented triangle is identity on the normal and a rotation of angle magnitude pi/12 on im P0. Every closed walk at P0 in this three-vertex graph reduces, after canceling inverse oriented edges, to an integer winding of the triangle. So the geometric residue is w mod 24; the full-matrix commutant dimension is 9 at w=0 mod24 (identity), 5 at w=12 mod24 (two degenerate −1 eigenvalues), and 3 otherwise. This is a computation from the supplied sequence, not a claim actual branch projection is the direct rotation, nor that the resulting algebra is physically selected.

First, as a direct-transport control, the old direct_rotation on P0/2 along 0101010 (three retraces) and 0120120 (two triangles) returns the same density; both have six nontrivial edges and end at the same plane. Geometric holonomies differ, hence different conditional algebra. This comparison alone would still be a supplied unitary transport route. **The stronger result below uses the old actual selected Lüders operation, not Kato transport to evolve the state.**

Prospectively freeze depth 2–14, all closed words starting and ending 0 with distinct consecutive faces, matching exact normalized endpoint state keys for starts from I/3. At depth 10 (11 projectors) there are two exact collision classes between different commutant dimensions. Here is one explicit pair:

    A = 01012102020  (zero net triangle winding)
    B = 01202010120  (two positive triangle windings)

Define M_h=P_last ... P_first using the original branch-product convention. Direct multiplication, with all entries rational because the original P_i have denominators dividing six, gives **the same complete 3×3 matrix for A and B**. Restricting to their common active plane yields

    M_A|P0 = M_B|P0 = [[5/36, -8/27], [-1/9, 10/27]],

with the row and column along e0 zero. Verification can be made simply by multiplying the integer-scaled matrices 6P_i and dividing the product by 6^11. In particular the two histories have the same selected CP map X↦M X M† on *every* source operator X, not only one favorable current state; the same holds tensored with an already existing untouched reference. The equality also persists under any common subsequent CP operation or fixed adaptive continuation operating only on the same available state with the same independent inputs. No externally supplied h-dependent controller is allowed in that inference. From I/3 the common success weight is 2993/34992 and the common active normalized density is [[1249,-1460],[-1460,1744]]/2993. The determinant of that numerator is positive, so rank two is retained, not an exceptional pure-state collapse. The polar split of the full selected product is necessarily also the same.

Yet the original Kato holonomies of A and B are (up to the original sign orientation convention) I and identity on e0 plus rotation of magnitude pi/6 on the plane. The original holonomy_noncentrality is 0 versus sqrt(2)/2; their commutant dimensions are 9 versus 3. Applying the original spectral pinching to the existing coordinate projector |e1><e1| gives that projector for A, versus P0/2 for B (Frobenius difference 1/sqrt(2)). Neither pinching is asserted to execute natively: it is the old calculated algebra-descent proposal. The exact same actual cumulative CP branch map therefore cannot distinguish which of these two history-derived algebra prescriptions to use. This is stronger than a failure to read a stored state or recover a branch probability; even the complete selected map as an object lacks the distinction. An additional process record, retained intermediate event object, or physically justified memory of the sequence would be required for this specific conditional descent law. Do not introduce one as an assumed solution. This relates to the first-actor question: information about the actual route must be physically available if it is supposed to determine which later interactions exist.

The second exact matched class is 02020101210 versus 02101020210 (winding 0 vs −2); the common active amplitude is the transpose of the first pair, success weight also 2993/34992. Equal result not due to adding idle steps: all neighboring labels differ, both words at the same depth. Appending common future selected operations preserves equality of the current branch maps; appending retraces also preserves the differing geometric winding. This supplies arbitrarily long exact counterexamples within that specified path family, not a claim that arbitrary history-dependence is impossible.

**Verification.** Scope frozen 34c4a536693959deb582e7efceb0b0be93ec1f80 before searching. Exact integer scan of all 10,922 closed nonrepeating-neighbor words at depths 2–14. No differing commutant class among normalized state keys through depth 9 within that bounded domain; first classes at depth 10. This bounded minimum is not a universal shortest proof over other starts or families. Both depth-10 pairs have exactly equal full amplitude matrices (stronger than required matching state key), confirmed with unchanged archived branch_product, branch_update, loop_holonomy, spectral_pinching and polar_split on verified source bytes. Original branch state residual ≤3.1e−16, identical first probability to numerical precision, polar unitary gap ≤3e−15. Two local and immutable script replay byte-identical. [Runner and results](https://github.com/proteinfoldingengine/WetLabEngine/tree/e046700992a215a1fb559085a7a2d826e225538f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_holonomy154), runner 13864f4cec51e49beb28a67b377ce54e5fd87bbc, result 084d6dbc8e17b5325207bb86dc8e9b1c0aaeb5af, SHA256 044d3ec32a3d444b2730d241c9a2c4581e83cedcf5ccdc297b8636001889e1dc. Original source blobs: closure_descent b9d4f093c7bf84e2c6f94d9694972adeca1fa070, subspace_holonomy b98ed71c7faa01a501c6de62b269d4b5ff2645c5, predictive_consumer 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 and branch_order 6f089b7ff2e64a78abed41bf78af42c6307a8f82; exact files verified at PR282 source pin 6f747e7c2226116e8d8d390c727176a6ff1bb752. Separate replay, no new cumulative quantum verifier counts or outside independent review.

**Implication.** Our exact old geometric route law would require two different conditional available algebras from identical current selected transformations. Current carrier-only inference cannot satisfy both. This is not a proof against physical algebra changes based on existing *additional* relational records, nor against holonomy as a path property, nor a derivation of physical initiation. It closes this closure-history-from-carrier-only route and suggests the next source-backed question: can the actual inherited intermediate relation leave the needed route information on an already coexisting degree of freedom, without separately writing a whole history or handing it to the closure routine? Avoid inventing a new memory or detector just to evade the exact collision.


[Auxiliary exact retention requirement and unread controls](https://github.com/proteinfoldingengine/WetLabEngine/blob/dabb8e5ab2a04f248f2a90b00b6a1720642bd47f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_holonomy154/RETENTION_REQUIREMENT.md) (Jan 1, 17:38 UTC): concatenating eleven of the matched A/B blocks gives twelve different even winding residues with one identical selected CP map and equal undirected edge and visit counts. Every pair admits a common original triangle continuation that distinguishes its calculated closure algebra. A candidate exact, future-updatable record would have to distinguish these twelve logical cases; present commutant dimension alone is insufficient. Original sharp unread completions retain a protocol difference on nonuniform inputs, but remain stationary on I/3; this is not a record of the selected history. Any canonical absorbing completion depending only on M has identical input data for the two routes. No native record, physical initiation, externally reviewed result, or physical memory dimension is derived. Separate exact integer arithmetic controls; no archived-runtime replay asserted.


## §155 — the inherited nonsharp branch retains the very route distinction erased by sharp closure

2027-01-01 UTC | Independent mathematical continuation. §154 and its auxiliary extension establish an exact same-selected-map collision and the need for twelve logical cases to predict the original history-derived closure algebra under future continuations. The next supplied premise was that only the sharp selected branch is available. Rather than introduce an external memory, test the existing [atomic actualization path](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/atomic_actualization.py) and the original [qutrit projector reader](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/predictive_consumer.py) without replacing their equations. Scope frozen at b2cdf597c6f53f0497d21abe93562160ba898293 before calculating. Same A=01012102020 and B=01202010120 ordered test inputs, same I/3, same strength s for every selected branch, 0≤s≤1. No new record, changed projector, route optimizer, readout, timing variable, or tailored input. This asks whether the original nonsharp mechanism itself can carry some pre-closure relational information, not whether the endpoint requirement can be silently removed.

**Exact result.** For every 0<s<1 the two histories produce different cumulative selected CP maps, different survival probabilities, and different conditional P1 expectations on the existing current carrier. Both equalities return at s=0 (identity, no event) and s=1 (the exact sharp §154 collision). Thus a partial original quantum interaction can retain the specific route contrast which the sharp realization removes, with no separate history record. This does not recover the entire rule-dependent geometry from arbitrary histories or prove selection/execution of the nonsharp operation.

**All-strength certificate.** Let N_i=I−P_i and let L_w(s)=product of (6I−6sN_i), in actual branch order (eleven factors). The original selected amplitude is L_w/6^11. Define R_w=L_w L_w^T, T_w=Tr R_w, and E_w=Tr[(6P1) R_w]. The old survival weight = T_w/(3·6^22); conditional P1 probability = E_w/(6T_w). The traces T_A,T_B are strictly positive on [0,1] (nonsharp products invertible; endpoint selected map nonzero). For each polynomial below, factor s^a(1−s)^b and convert remaining q(s) into h(t)=(1+t)^deg(q) q(t/(1+t)), so nonnegative t corresponds to 0≤s<1. All signs are exact integers, not a sample grid:
* (L_A−L_B)_00 has a=3,b=3; h has five strictly negative coefficients.
* T_A−T_B has a=4,b=1; h has seventeen strictly positive coefficients. Thus branch survival A>B for every interior s, establishing complete selected-CP-map inequality independently of amplitude phase.
* E_A T_B−E_B T_A has a=3,b=1; h has thirty-nine strictly negative coefficients. Thus normalized P1 expectation A<B for every interior s, not just an inaccessible difference in absolute branch weight. At both endpoints the selected weights and all native read expectations coincide. Full signed integer coefficients, factor multiplicities and exact cross-polynomial outputs are in the result artifact. Endpoint and interior rational cases also checked with independent direct integer matrix multiplication. The supplied success operation is trace-decreasing; including original J_s=sqrt(2s−s²) N_i yields K_s†K_s+J_s†J_s=I exactly on each call.

**Existing next interaction.** No new detector is needed *if* the original next P1 binary operation is called. Its success effect is K_s†K_s=(1−s)^2 I+(2s−s²)P1, so its conditional success gap equals (2s−s²) times the P1 gap and is strictly nonzero for every interior s. At the same supplied half strength s=1/2, the old carrier's P1 expectations are 395218733/476935562 versus 1800419/2043195 (82.8663% versus 88.1178%). The next original K_(1/2) success probability is 1662591761/1907742248 versus 620371/681065, a gap A−B=−51174908428543/1299296474134120 (−3.93866 percentage points). Both selected histories have positive weights (238467781/1019215872 versus 681065/3145728). At s=1, A and B weights both 2993/34992 and P1 expectations both 4737/5986, so no such next-carrier read can distinguish them. At s=0 both histories have weight 1 and stationary I/3.

**Sharp repeatability is a genuine constraint, not an adjustable inconvenience.** The actual original K_s has 1 on P and 1−s on its complementary line. On a normalized state confined to the complementary line, success probability is (1−s)^2, so Ad_(K_s)^2 differs from Ad_(K_s) for any interior s (for a nonzero complementary component). The previous sharp atomic idempotence requirement is not satisfied by the nonsharp alternative. Rank is preserved for s<1 and sharp projection removes a dimension at s=1; the original two routes coalesce at that endpoint. The result is therefore a constructive, exact *retention versus sharp actualization tradeoff on this pair*, not a derivation that sharp actualization is wrong or that physical interaction starts itself.

**Earliest premise ledger.** INHERITED: original nonorthogonal triad and K_s,J_s, native projector read, selected branch composition, sharp repeatability condition. DERIVED: every common interior strength produces distinct selected amplitudes, complete selected CP maps, survival weights, normalized carrier read statistics and a distinct same-law subsequent binary probability on the actual matched A/B histories; both boundary equalities; nonsharp branch does not meet sharp idempotence. SUPPLIED: choice and sequence of original projector calls, the common strength, selected outcomes as test input, I/3 preparation and subsequent P1 call. OPEN: whether the existing informational requirements compel a nonsharp occurrence or existing additional relationship captures the contrast before sharp coalescence; whether such a distinction is sufficient for exact future closure, and native initiation. This is neither a new force law nor evidence of physical time or an externally reviewed milestone.

**Evidence.** [Exact verifier and integer polynomial results](https://github.com/proteinfoldingengine/WetLabEngine/tree/08a4a3c0cd69ac308ea530857951b595ab0055a6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_weak155), prospective scope b2cdf597c6f53f0497d21abe93562160ba898293; run155.js blob 3940aeff5994d87b285b9f19aa3e806a2f6a9325, RESULT.json blob 45f515a03dba4a68e914059d404776cc87e1d605, immutable script and result readback exact, separate direct rational checks at 0, 1/5, 1/2, 4/5, 1. The standalone exact arithmetic reimplements the explicitly cited equations, not a complete archived Python runtime replay. No incremental full verifier count and no independent review claim. Original source blobs atomic_actualization 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c and predictive_consumer 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 pinned to PR282 snapshot 6f747e7c2226116e8d8d390c727176a6ff1bb752.


## §156 — one native nonsharp occurrence is sufficient; later sharp closure need not erase the earlier route contrast

2027-01-01 UTC | Independent first-principles continuation of §§154–155. The original same-map collision assumed every selected face was sharp. §155 varied the strength of every call and found route distinguishability at every common interior strength, but the original sharp/idempotent endpoint requirement remained unsatisfied. This investigation isolates the earliest relaxation: one original nonsharp call, leaving all other original calls sharp, including the final actual P0 filter. [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/be251bd0d43ce23e289012aca25620906a86580b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_mixed156/SCOPE.md) frozen at be251bd0d43ce23e289012aca25620906a86580b before computing. Matched words A=01012102020, B=01202010120, common I/3, exactly one common supplied index j∈{0,…,9} (zero-based) and common strength s; all ten other calls sharp. Use only the old K_s=P+(1−s)(I−P) and unchanged original triad/native P1 read. Let r=1−s, the residual complementary amplitude, not time. r=0 is the all-sharp adverse control; 0<r<1 is the genuine nonsharp test; r=1 omits only the selected filter. No route memory, new state, operator, decoder, or adaptive choice.

**Result.** The final selected carrier remains supported on P0 for both histories at every tested strength and index. With j=0 the complete selected maps coincide for every r; changing only the initial P0 filter cannot rescue this collision. With each of the nine other indices j=1,…,9, exact polynomial coefficients prove different success weights and normalized P1 probabilities for every 0<r<1. All-sharp r=0 recovers identical maps, probabilities and states. Thus one nonsharp occurrence is sufficient in this model even when followed by other sharp occurrences and an exactly sharp/idempotent final event. It does not meet the stronger requirement that every individual occurrence be sharp. No interaction or its position/strength has been derived as compulsory.

**Two instructive common-index cases (not selected by maximizing the gap).** At j=1 both histories begin with identical P0→P1. At j=9 both histories end with identical P2→P0. These two fixed shared labels distinguish a common preparation-side residual from a late preservation-side residual. The earlier one precedes path divergence, so is not itself a record of the future path. The latter is after distinct supplied paths but before the closing projection.

For j=1, restricting final selected amplitudes to the original active plane and scaling by 108, exact matrices are

    108 M_A(r) = [[15+15r, −32], [−12−12r, 40]]
    108 M_B(r) = [[15+16r, −32], [−12−20r, 40]]

The difference equals r(-|e1>+8|e2>)<e1|/108 before scaling, i.e. a one-dimensional residual contribution of the same original shared P1 complement. There are zero e0 rows/columns. Let U denote the squared norm of first row and T the sum of both squared row norms at this scaling. P1 on the active plane is diag(1/2,1); normalized read is 1−U/(2T). T_A=2993+738r+369r² and T_B=2993+960r+656r²; survival probability is T/(3·108²). Thus T_A−T_B=−222r−287r²<0. The numerator of the P1 gap A−B after multiplying by positive 2T_AT_B is U_B T_A−U_A T_B=−432r(434+795r+336r²+123r³)<0. At s=1/2 the next original sharp P1 probability is 21513/27634 versus 5721/7274, difference −402138/50252429 (−0.80024 percentage point). Even nine subsequent sharp calls after the initial common weak call do not erase this contrast.

For j=9, the previous nine calls are sharp, including the diverging routes, and the final P0 is sharp. The two actual selected amplitudes become

    108 M_A(r) = [[15+3r, −32+8r], [−12+3r, 40+8r]]
    108 M_B(r) = [[15−6r, −32+20r], [−12−6r, 40+20r]]

Here the unscaled difference is r(|e1>+|e2>)(3<e1|−4<e2|)/36, arising from the common P2 complementary component passed through the old final P0. T_A=2993+146r+146r² and T_B=2993+284r+872r², so T_A−T_B=−138r−726r²<0. The P1 cross numerator U_B T_A−U_A T_B=−r(3279096−86373r−197748r²)<0 on 0<r<1 (the bracket is at least 2994975). All e0 input columns vanish since the initial P0 is sharp. At s=1/2 the next sharp P1 probability is 4119/4964 versus 3039/3353, difference −1274589/16644292 (−7.65781 percentage points). Both final states are supported on P0; repeating P0 succeeds with probability 1 and leaves each unchanged. This is an inherited accessible difference in a sharply settled carrier, not a new memory/read. The penultimate weak call is supplied and not itself idempotent.

**All-position certificate and caveat.** With L_w=6^11 M_w, R=L L^T, T=Tr R and E_i=Tr[(6P_i)R], the signs of T_A−T_B and E_{1,A}T_B−E_{1,B}T_A were evaluated by exact integer polynomial coefficients after extracting r and (1−r), then homogenizing with r=t/(1+t). For j=0 every amplitude-difference entry vanishes. For j=1,…,9 each P1 gap has a strict sign certificate on the open interval, while P0 gap vanishes identically. P1 gap signs in order j=0,…,9: 0,−,−,−,−,−,+,+,+,−. All endpoint and half-strength outcomes were separately reproduced with exact integer matrix multiplication. Complete selected maps differ wherever native normalized reads differ. This is not an optimization campaign; enumerating all possible earlier shared locations was necessary to avoid supplying a favorable location by hand. No claim that the native law chooses one; this quantifies how much of the original sharp premise must be relaxed for this specific collision.

**Premise ledger.** Inherited: original triad, minimal_face_path, old branch products and P1 read; actual final sharp P0 idempotent selected operation. Derived: one nonsharp stage sufficient for specified histories and any interior strength at nine earlier positions, exact final support and read distinction under remaining sharp continuation, initial position unnecessary. Supplied: original legal ordered calls, single common location/strength, common preparation and selected branch, subsequent read call. Open: whether an inherited relationship intrinsically forces the actual stage to retain its complement or transfers it into a simultaneously existing relation while that stage itself is sharp. Do not equate final sharp support with a proof that every preceding event is sharp, or imply that the first action is derived. No independent review or quantum origin claim.

[Exact data, source and scope](https://github.com/proteinfoldingengine/WetLabEngine/tree/9c572158f3bdbc54a855bc2d9e704edd31d713f5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_mixed156), run156.js blob d87306227ebfe20621a460fc039e2ae544ba8b41, RESULT.json blob 4f08772756678e37a09baf461ee8dffe6eea66fe; immutable script replay and result readback, separate direct integer checks at r=0,1/2,1 across all positions. Original atomic_actualization.py blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c and predictive_consumer.py blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 from 6f747e7c2226116e8d8d390c727176a6ff1bb752. This is an exact reimplementation of source equations, not complete archived Python replay; no additional cumulative verification count.


### §156 auxiliary — all-sharp, zero-winding retrace preserves a route contrast before coalescence

Follow-on mathematical control (exploratory, identified before this independent arithmetic replay, not preregistered). The same original A=01012102020 and B=01202010120, common I/3, have common fifth label P2 (index 4). Insert the same P1→P2 after that P2 in both routes; keep everything else sharp and unchanged. Resulting exact words 0101212102020 and 0120212010120 have subsequent original P1 expectations 21513/27634 and 319917/416602, gap 30443112/2878094917 = +1.057752 percentage points, and positive selected weights 13817/314928 and 208301/5038848. The alternative common P0→P2 insertion at that location gives 184881/238042 and 163533/208282, −105084486/12394965961 = −0.847800 percentage point. All thirteen primitive projectors in each amended route are original, sharp and exactly repeatable, including final P0. No nonsharp strength is supplied and no extra record is introduced. The extra two occurrences and their placement remain supplied; this is not the same original unamended selected map or the exact weak interface of §156.

On im(P2), the inserted product P2 P_j P2 has eigenvalues 1 and |<n2,nj>|² (2/3 for j=1, 1/3 for j=0). Thus an anisotropic in-plane contraction arises from original sharp relational geometry, not an adjustable weak strength. However, the *composite* is not itself a single sharp projector. The two Kato direct rotations of the backtracking edge are inverses; therefore its insertion changes neither route's Kato holonomy (windings remain 0 and 2). In this controlled amended protocol, the different calculated closure algebras therefore remain the same as before the retrace while the original read law distinguishes the final carriers.

Exact integer arithmetic checked both distinct retraces at every common-label index 0,1,4,9,10 (ten controls, including redundant equivalent retraces). Only index 4 produces a P1 distinction. At index 1 the two routes share a preparation prefix whose range is the common P1 plane, and equality of the unchanged full final amplitude implies equality of their tail maps restricted to that plane. A common in-plane operation at this boundary cannot change that. The same argument holds at index 0. At index 9 the exact full prefix amplitudes (not just normalized states) are already identical; indeed injectivity of the final P0 transfer on P2 also implies this from the full collision. Any common carrier-only continuation after that penultimate **sharp** step preserves equality. At index 4 the original prefix carriers are still distinguishable on P2 (weights 19/72 vs37/162; P0 expectations 89/114 vs209/222). The sharp-only excursion acts on that surviving contrast before the collision. It does not recover information already lost or justify its own invocation. The original weak-penultimate variant instead modifies the step that otherwise completes the collision; these are different tests.

**Premise ledger:** original sharp projectors, native plane-overlap contraction and original read are inherited; useful all-sharp modified-route contrast preserving both calculated holonomies is derived under supplied early retrace; placement and invocation, preparation/ordered selected branch and read are supplied. Open: whether an actual inherited caller makes that retrace or a related information-sensitive excursion native to the original carrier, without adding an external route rule, or whether only the supplied alternative protocol yields this consequence. No all-sharp replacement of the late partial interface, autonomous action, physical initiation, independent review or generalized law asserted.

[Exact control script and results](https://github.com/proteinfoldingengine/WetLabEngine/tree/cfebfc60d11c575c00d31c4a1461665e5cd359a6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_mixed156) — retrace_control.js 5d59f5c9a4cae6ae4205bf41f5a5c3f5eb2c147e, RETRACE_RESULT.json ac44f1e78b174a4b818fc7b3fecce7ed661ec442; immutable script replay and JSON readback exact. Separate author-side exact arithmetic from the original pinned triad; no additional cumulative verifier count.


## §157 — historical primitive-systemhood link: orientation-neutral sharp motion can be consequential, but the exact late weak interface is not a common sharp word

2027-01-01 UTC | Original-source cross-link and precise premise test, following §156 and its all-sharp retrace control. Source provenance is the actual archived genesis_covariant_actualization directory at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, from which PR282 snapshot's original source manifest was made. Analytic candidate and readback scope pinned at 1f366550249896836a13657d154386308bbf27e7. This is not an attempt to classify new unrelated histories.

**Historical explanation.** [PRIMITIVE_SYSTEMHOOD.md §5](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/PRIMITIVE_SYSTEMHOOD.md) (blob 133d33954903661b4c2687746e9f1797daf2224e) proved exactly that the two-record return P→Q→P has trivial Kato and polar transport: U_QP U_PQ=I and the *actual selected* amplitude PQP=(QP)†(QP) is positive. The old [test_primitive_systemhood.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/test_primitive_systemhood.py) (blob 26eaaf5c8476de9d18399e5c13a5a9580a42946e), test_two_event_closed_word_is_positive_and_has_trivial_polar_transport, actually constructs p0@p1@p0 and checks positivity, identity polar unitary, and identity direct-rotation loop. [verify_primitive_systemhood.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_primitive_systemhood.py) (blob 37d26dabdacac6b81140d8ddd480e790dcba34a1) likewise calculates both identity-transport defects. The original test did not decide whether the **positive factor**, as opposed to its polar angle, could preserve a distinction through another route. §§154–156 supply an exact explanation in the same triad: orientation-neutral transport is not informationally inert. The two-record return has a positive anisotropic contraction with native geometry-derived eigenvalues 1 and |<n_i,n_j>|², and when applied before the two histories coalesce it changes final accessibility without changing either holonomy. A zero-winding event excursion can contribute to the informational consequences of a geometry it does not itself originate. This extends, rather than contradicts, the original theorem that two records cannot create oriented closed holonomy.

**Actual historical caller boundary.** The old [primitive_systemhood.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/primitive_systemhood.py) (blob 3c1fc14d8843cb5c24110291b47203098a880f0d), sequential_unnormalized, calls the old Lüders branch on the supplied projectors list. The verifiers above build that list or matrix product by hand. Earlier [BRANCH_ORDER_BOUNDARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/BRANCH_ORDER_BOUNDARY.md) (blob 3fa1e16f3af2148c247fe0478a14ce34750fe7bf) explicitly separates realization from derived provenance order. [PRIMITIVE_SYSTEMHOOD.md §§4,8–9](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/PRIMITIVE_SYSTEMHOOD.md) derives the branch product conditional on support selection and assumes the shortest internally oriented closed relation to characterize the first geometry-bearing quotient; that criterion cannot itself require an extra zero-winding detour, and it does not specify later recurrent choices. [CLOSURE_HOLONOMY_DESCENT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/CLOSURE_HOLONOMY_DESCENT.md) (blob 093b25573aeb037caaec89f7647311fe72ab7063) has a conditional expectation determined by a completed supplied loop, not a generator of extra occurrences. For the two-edge return holonomy I, its commutant is the full algebra and the original spectral pinching is the identity; the closure algebra does not enact the positive contraction. No source-backed caller among these exact earlier implementations was found that requires the §156 early common excursion. This is a bounded interface audit, not proof against every possible rule in the wider archive.

**Exact late common-sharp interface boundary.** For the penultimate weak control in §156, let r=1−s with 0<r<1 and F_r=P0 K_s(P2)=P0(P2+rN2), N2=I−P2. The original incoming sharp prefixes 010121020 and 012020101 (nine projectors apiece) have full rank two onto im P0 and im P1, respectively. Their next shared sharp P2 causes exact full prefix-amplitude equality. Instead of inserting a separate record, ask whether a common finite word Q of the three original sharp primitive projectors could realize F_r on both actual incoming planes, without introducing an alternate operation or choosing different words for the two histories.

Since P2+rN2 is invertible and ker P0 is span(e0), the kernel of F_r is

    span[(P2+rN2)^(-1)e0] = span(1+2r, 1−r, 1−r).

For every interior r this is different from each original normal line n0=(1,0,0), n1∝(1,1,0), n2∝(1,1,1). At r=0 the limit is n2, corresponding to the ordinary sharp P0P2; at r=1 it is n0, corresponding to P0. At r=1/2 it is (4,1,1). Every pair of original normals has nonzero overlap, so restriction of each destination projector to its preceding occupied plane is injective. By induction every nonempty product Q of the three original sharp projectors has rank two and kernel exactly the normal of its *first* projector. The empty product has rank three. Therefore Q cannot be a nonzero scalar multiple of F_r for any interior r, at any word length.

The obstruction applies even to an exact implementation on both actual incoming planes, not only a demand to match the whole qutrit by fiat. Let one common sharp Q agree with F_r on the normalized output of **every allowed pure input ray** from im P0, and separately im P1. Each restricted map F_r is injective because its kernel is on neither incoming plane. The proposed Q restricted to either incoming plane is injective by the same nonorthogonality argument. Two injective linear maps inducing identical projective rays on every vector in a two-dimensional plane must differ by a single nonzero scalar there: compare independent x,y and x+y. The two scalar factors must coincide on the common line span(e2), because F_r e2≠0. The two planes span C³, hence Q=cF_r globally, impossible by the kernel theorem. Exact selected CP-map equality on the full input planes implies at least this ray agreement. A word that happens to match a single supplied state/read probability is not an exact interface; nor are distinct words chosen for different histories a common replacement. This theorem excludes the exact late weak interface by a finite common word over this particular sharp alphabet; it does NOT rule out the earlier all-sharp modified paths in §156, new justified record access, arbitrary larger systems, or every valid conditional quantum continuation.

**Physical meaning and remaining premise.** The old two-record return was already mathematically available, and the new early-retrace witness establishes why it matters beyond orientation. But the new strong late-interface constraint distinguishes a genuine move to original sharp elements (a different protocol acting before coalescence) from silently supplying an exact nonsharp direction at the late boundary. The intermediate kernel is a continuously selected effective loss direction of F_r, not a direction established as an existing primitive by the old triad. No finite sharp word over this triad introduces additional rank loss on the already occupied rank-two support. That last point is the same rank-faithfulness result previously proved in §152, not a new claim. The physical open problem is what existing relationship requires the *early* two-edge event or gives a native receiver access to the preserved distinction. Neither lack of orientation nor structural compatibility chooses another call, and staying unchanged remains possible.

**Evidence:** [scope, exact control script, results](https://github.com/proteinfoldingengine/WetLabEngine/tree/bf47b53e83a29978454bb6cdd25a74117853a2dd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_interface157); run157.js blob 0a69db84da83c82c4cac46e142e3e31c90092065, RESULT.json blob 4b561fc12790a657aa2bd2f0df41f110ae64f6a1; immutable replay and readback. Exact incoming prefix ranks/support and identical post-penultimate full maps, target kernel and normal-kernel controls at r=0,1/4,1/2,3/4,1. The all-length obstruction is analytical, not a finite numerical scan; no external AI or independent review, no full archived Python replay and no additional cumulative verifier count.


## §158. All 24 original net holonomies can hide in one exact selected-map class

**Historical target.** Original December 3 [SOFT_DESCENT_COMPRESSION.md §7–8](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/SOFT_DESCENT_COMPRESSION.md) derived a 24-sector exact cumulative-holonomy archive, conditional on the residues being operationally distinguishable and on a full future qutrit in every sector. §154 and its auxiliary established only the 12 even residues in one exact selected-map class at fixed length. We now remove that even-parity restriction without adding a projector, operation, phase or strength.

**Exact cross-length collision.** In the original triad P0,P1,P2, each history starts and ends at P0; compressed active matrix in (e1,e2) is the restriction of the full projector product. Two words C=010201202012010120 (17 transitions, +3 winding) and D=0102101012102012020 (18 transitions, zero winding) have precisely the same product, not merely the same normalized output:

    M_C = M_D = (1/1944) [[133,-352],[-128,368]].

The excluded e0 row and column vanish in both. The active determinant is 3888/1944²=1/972>0. Thus their full selected CP maps, success probabilities for every input, and outputs even with an untouched reference agree. Yet their original direct-rotation closure powers are H³ and I, H=1⊕R(π/12). The winding here is a compositional label on a supplied word, not a time variable.

**All residues in one exact map class.** Let A=01012102020, B=01202010120 be the §154 equal-map pair, with winding 0 and 2, active matrix M=(1/108)[[15,-32],[-12,40]]. Concatenate eleven blocks, k copies of B followed by 11−k copies of A, then D or C, merging adjacent shared endpoint 0. For k=0,…,11 each resulting full map equals M_C M^11 on P0 and zero on e0, while net exponents modulo 24 are respectively 2k and 2k+3. These cover every residue exactly once. The two families have 128 and 127 transitions respectively, so a supplied and accessible transition counter could already distinguish their parity; no such counter is part of the present-map interface. The maps are nonzero, full rank on P0. In particular the result is not a collision of impossible/zero-weight selected words.

**Necessary logical distinction under inherited future closure law.** For any two different residues r,s, append the same original reverse-triangle word with net exponent −r (mod 24), starting and ending on P0. Their selected maps still agree under this common continuation. The inherited exact spectral descent of the cumulative holonomy has range algebra dimension 9 for H^0 and 3 for H^j (j≠0,12), or 5 for H^12. Hence the prescribed future closure law differs for every pair after a suitable common continuation. Equivalently the original archive's group-update plus descent interface needs 24 distinct logical record cases in a *single* present-map class. This strengthens §154's 12-case lower bound and supplies an explicit reason why the old cumulative archive cannot simply be replaced by the complete live selected map. If exact classical central sectors and full future M3 fibers are required, the original 72 Hilbert / 216 algebra dimension result follows for that specified interface. Neither classical centrality, those physical dimensions, a native record, nor compulsory execution is derived here. This does not assert all 24 residues can be distinguished by one fixed original receiver operation; distinguishability is through the prescribed cumulative closure law after common continuation. All 24 maps share output for every common composition that only sees the present selected map.

**Premise ledger:** derived: exact degeneracy and 24 necessary logical cases for the inherited cumulative-closure interface; supplied: closed words, invocation, cumulative holonomy passed to subsequent closure, central archive/future fibers if imposed. Removing the history-to-closure input leaves identical current selected maps with identical responses to every common present-map operation. The older archive law explains what must be retained if that future law is required; it does not explain what generates or uses the record. First actor remains OPEN.

**Exact controls.** Prospective scope 2363360b2a5f79d8eb563eeacfb15fb86b9bc42e; every neighbor-distinct closed word 0–18 transitions (174,763 including empty), exact reduced rational full-map keys, across lengths; reverse §154 positive control; 24 concatenated family members and 552 ordered pair residue tests. Collision witness is not a claimed shortest word. Source equations reimplemented with BigInt, not full archived runtime. [Frozen code and results](https://github.com/proteinfoldingengine/WetLabEngine/tree/2cef7681e91c1c22d6d73b7aead185ca5bdd0eec/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_archive158), run158.js blob 525502e76b4b6aeb0fa31b570d930aab394f9ee5, RESULT.json blob 3ef2b6f3270f23b0ae8814af21b9fcb7235525c0, immutable replay exact. Author-side verification, no independent review or physical result.


## §159. Unread original sharp detour and the historical exact decoder's language boundary

**Purpose and source interfaces.** §156's common earlier P2→P1→P2 excursion retained a contrast but selected the middle P1 result. Remove that selection without altering its original two-outcome endpoints. The December 3 original `atomic_actualization.py`, blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, defines `minimal_face_path(P,strength)` with K=P+(1−s)(I−P), J=√(2s−s²)(I−P), so at s=1 it produces precisely (P,I−P). Original `predictive_consumer.py`, blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0, defines `apply_channel(kraus_operators,state)` as the sum of the Kraus terms. Both at original source 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. Therefore the unread middle map D1(ρ)=P1ρP1+(I−P1)ρ(I−P1) combines existing functions, without a new state or operator. That composition is **supplied**, not shown to be invoked by the original word evaluator. Keep return P2 and all other selected calls unchanged.

**Exact controls using I/3 and A/B of §154.** After the common fifth projector P2 (index 4), insert P1 then P2; final read is original P1. Exact survival (all remaining selected calls), conditional P1 read and joint survive-and-read:

| middle / return | A survival | B survival | A read | B read | joint gap A−B |
|:--|:--|:--|:--|:--|:--|
| P1 / P2 | 13817/314928 | 208301/5038848 | 21513/27634 | 319917/416602 | 2699/1119744 |
| I−P1 / P2 | 164/19683 | 41093/5038848 | 33/41 | 633/754 | −157/1119744 |
| unread / P2 | 16441/314928 | 124697/2519424 | 25737/32882 | 194457/249394 | 1271/559872 |
| unread / unread | 21689/314928 | 153037/2519424 | 34185/43378 | 250701/306074 | 2531/559872 |

The middle unread, return selected contrast is +6129576/2050143377 (~0.298983 percentage point), joint +0.227016 point. The other middle branch alone has opposite conditional/joint sign but nonzero contrast. The two branch outputs sum exactly as full matrices; survival and joint read add. The unobserved outcome is not needed to produce this specific consequence; both positive-probability branches return to P2 support under the selected P2 call. A different variant making both added calls unread reverses the conditional sign (−3.101394 pp) while the joint gap remains positive (+0.452068 pp); the complement weights immediately after the unread return are 64/171 and 109/333, hence it need not return to the plane. Do not infer all-branch holonomy preservation. For both alternative excursions at every shared index 0,1,4,9,10, the only selected-return contrasts occur at index 4; both-unread also gives index 1, a common prefix before histories diverge, not evidence of already retained history. Post-coalescence controls remain silent. These calculations remove a favorable middle outcome, not the supplied excursion choice, return selection or invocation. No physical event required.

**Historical exact decoder boundary.** Original December 3 [INTERNAL_ACCESS_STATE.md §5–8](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/INTERNAL_ACCESS_STATE.md) blob fae72102b646857086fe9d049ed05a49fb29f3b2 proves exact decoding from subnormalized state for words consisting only of the two oriented triangle closure maps M±. Its proof uses the denominator of the positive y coordinate and last-symbol mod-three test. Section 8 explicitly says it does not show a need for hidden retained state beyond the complete subnormalized state. The result is correct for its specified binary language. Expanded original primitive sharp words §158 C,D, on that same original initial vector e2, yield **identical** v=(−44,46)/243 and exact subnormalized active state coordinates (1936,−2024,2116)/59049; common trace 4052/59049. The December 3 canonical normalized qutrit lift that stores missing trace in e0 is therefore identical, as are all three native event expectations and every original present-map-only continuation, even if missing trace has been written. C and D nevertheless have different net holonomy (3,0). Thus the old decoder cannot extend unchanged to the full original projector-word language, and the earlier access gap becomes an actual information degeneracy for the specified cumulative-closure interface. Recovering branch scale is insufficient for that expanded law. No additional ontic state or physical custody is derived, and not a contradiction of the original binary theorem. This answers the old limitation without changing its source or assuming exact time.

**Ledger:** derived: conditional signal without middle label, exact impossibility of recovering expanded-language original residue from current subnormalized state/lift. Supplied: word execution, middle channel invocation, placement and remaining selected events, cumulative holonomy access or archive. Earliest gap: original source still computes residue from a supplied orientation list, and does not create or bind an accessible physical record; no solution to first actor. Prospective author replay scope 096c4527d4d0d1f55b9de602d3ee0ac37de3e403 declared Dreamer prior prediction; [exact code/readback](https://github.com/proteinfoldingengine/WetLabEngine/tree/209fa26f0267358f8b60cc5ecf98b878f17780b3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_unread159), run159.js blob 6b013939c6d0c1a08ae980ab42a843447c09743b, RESULT.json blob 9c057a0694607c2ee7e6cdb3b78f50766f19c758. No new external AI or independent review, no full archived Python execution or new verifier count.


## §160. One already-present unread sharp call reveals a distinction absent in either conditioned outcome

**Remove the extra-call premise.** §159's informative earlier detour required two inserted calls. Here we retain the exact two original §154 words A=01012102020 and B=01202010120, the original sharp projectors, and all existing call positions. At just one common intermediate literal replace the selected sharp branch by its unread two-outcome sum. No inserted call, no varied strength, no new projector or state. The same source functions as §159 specify the sharp endpoints and a Kraus-sum interface; applying their composition to the original word is supplied, not shown to be compulsory. Final P0 remains selected for intermediate positions.

**Result at common penultimate P2 (index 9), followed by original final P0.** For the December 3 initial carrier e2, write each original output as a sum of the positive P2 and complementary I−P2 contributions. The unnormalized active matrices in (e1,e2) are exactly

    positive A = positive B = (1/729) [[64,-80],[-80,100]],
    complement A = (4/729) [[1,1],[1,1]],
    complement B = (25/729) [[1,1],[1,1]].

Both positive outputs represent the same normalized ray, as do both complementary outputs. Every conditioned quantum measurement on a specified branch therefore agrees between histories. Nevertheless the unread mixture weights differ. The positive branch has weight 164/729 in both; the complementary weights are 8/729 and 50/729. The common final P0 maps the complements onto the same ray (e1+e2)/√2, with nonzero weight; it does not destroy them. The resulting unread conditional P2 predictions are 124/129 and 269/321, respectively. The exact conditional gap is **567/4601**, about **12.3234 percentage points**, while the joint survive-and-P2 gap is −14/729 (~−1.9204 points). Total success weights are 172/729 and 214/729. The signs differ because the survival weights differ; neither statistic may substitute for the other.

This consequence can be written directly from the mixture structure, without a favorable read or parameter: the complementary fractions among surviving states are 2/43 and 25/107, the positive conditional P2 response is 122/123, the complementary response is 1/3, and thus

    Δ = (25/107 − 2/43)(122/123 − 1/3) = 567/4601.

For the other prespecified original preparation I/3, the common selected weight is 2993/34992; complementary weights are 73/17496 and 109/4374, with the same normalized complementary ray. The two unread conditioned P2 predictions are 124/129 and 9778/11595, difference 19602/166195 (~11.7946 pp); joint gap −121/17496, survival weights 3139/34992 and 3865/34992. In both preparations the contrast is present *without* added calls and without reading a middle outcome; it is carried by the different weights of the two otherwise indistinguishable conditioned branch states.

**Complete controls and boundary.** Across common indices 0,1,4,9,10, the full selected maps remain identical as established previously. The complementary/unread full map differences on the nine matrix units have respectively 0,1,4,4,0 nonidentical images. With fixed I/3 there are contrasts at 1,4,9; for prior e2 at 4,9. Index 1 is before actual paths diverge and the e2 control is silent. At index 4 both histories reach the common projector after different earlier paths; final P0 still selected. At index 9 the selected maps coalesce but their rejected branches do not have the same weight. At index 10 the maps already coalesced before the call, and even making that final call unread opens no distinction; support can extend outside P0. Full matrix-sum identity checked on all nine basis operators, for both words and all positions. The two tested inputs and all three original next read projectors were recorded, not selected after inspection. See exact results.

The difference at index 9 requires no extra retained label, no additional event and no intermediate postselection, but the history words, the change to the complete instrument at that literal, and final selected P0 are still supplied. This is not recovering information after the selected maps have already coalesced; it preserves weight in the complementary path at the very call that would otherwise erase it. Conditional quantum operational consequence, not a compulsory new direction, physical initiation or a novel quantum law. This also does not contradict §157's obstruction to exact finite selected-sharp reproduction of the weak late interface: unread channel is not a common selected Kraus word.

**Ledger:** derived: native endpoint pair, same two conditional component states but different unread mixture, measurable consequence without additional calls/selected middle outcome; supplied: the two original words, the decision to use the complete instrument rather than its selected ray, remaining selection and invocation. Earliest unsupported arrow remains the intrinsic requirement to retain/use both contributions and execute the interaction. Frozen scope 22f9e4aa6b059236022aa0e346b0b05a51439d97; [exact evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/74dea383ccfa3c8b9b171c7c4eadbf59e5d999b6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_existing_unread160), runner blob 3d7078071e60468138cdda35b6a48d183e4d0cf4, results blob 0c626a63088e2f11e530b32345010f3aa14d6d86. Author BigInt source-equation replay and immutable readback, no archived Python runtime or independent review.


### §160 auxiliary — no terminal outcome choice, but no universal source-independent consequence

For A,B unchanged, keep original initial nine selected calls and replace both existing terminal calls (P2 then P0) by their unread sharp channels. The e2 total weights now equal the survival of the first nine calls, 20/81 and 1/3. Final next P2 probabilities are 128/135 and 596/729, gap 476/3645 (+13.059 pp); joint survive-and-read difference −28/729. For I/3 weights 365/3888 and 1/8, conditional P2 reads 128/135 and 5398/6561, gap 4114/32805, joint −121/8748. Unlike §160's selected-final variant, these output states can leave P0. No claim of a selected terminal plane or cumulative holonomy. No new calls; neither of those final two outcome labels is read or selected. The first nine selections and binary channel invocations remain supplied.

**Exact reason and silent-source boundary.** Let M_A,M_B be the first nine selected projector products. Direct exact multiplication also verifies P2 M_A=P2 M_B before the final P0. For the selected-final variant, K_w=P0(I−P2)M_w has its image on the same ray (e1+e2)/√2. The difference in complement weight B−A is tr(Hρ), with active-plane

    H = K_B†K_B−K_A†K_A = [[1/216,-2/81],[-2/81,14/243]], det H = −1/2916.

The full unread-map difference equals tr(Hρ) times that fixed ray's density, since the selected contributions agree for all operators. Two exact original-plane pure preparations (4e1+3e2)/5 and (28e1+3e2)/√793 give zero difference in the **entire** unread maps applied to those states, not merely one chosen read. The supplied test rays (2e1+e2)/√5 and (2e1−e2)/√5 change only relative phase; excess weights B−A are −11/2430 and +17/486 respectively. Thus the effect is not compulsory for every source, and no intrinsic route preference follows. For both terminal calls unread, the difference is still carried by the same Q2 weight before final unread P0 (Q2=I−P2); the same silent conditions apply up to the fixed 2/3 projection scaling in H. These are mathematical witness preparations, not a native preparation law.

**What preservation requires and what it does not.** On either actual incoming rank-two plane P0/P1, compress Q2. Its nonzero eigenvalue is respectively 2/3 or 1/3, with other eigenvalue zero. It is therefore not proportional to the identity on that plane. Exact correction of the complete incoming quantum state through local binary dephasing D2 would require the compressed Kraus products E_i†E_j to be scalar on the code (the standard exact quantum error correction condition); this fails already for Q2. One may preserve the full state globally via the isometry ψ↦P2ψ⊗|0⟩+Q2ψ⊗|1⟩ on an adequate coherent record; probability conservation fixes a missing contribution of norm² ||Q2ψ||² for the original sharp branch P2 in such a completion. It does not dictate where the complement is retained, require the binary unread channel to be the actual local physical description, or make a subsequent interaction/information use compulsory. A classical flag of the separated branches does not recover their discarded coherence. This exact source-bound check prevents equating a locally visible consequence with global information preservation. In addition, the original December 2 ATOMIC_ACTUALIZATION.md explicitly treats the binary endpoint as a control, while its full primitive normalized instrument averages corank-one projectors over the Haar orbit; the complement Q2 is rank one, so it is not itself a primitive corank-one qutrit outcome under that older law. We do not promote the supplied binary composition to a native indivisible event.

Exact author replay of background research predictions: [scope and evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/60b3e34f523a43250395bb8ed3c4bda77bd55aff/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_existing_unread160), aux160.js blob 32559f5705a9eba97a1dd94cda0f8f1d6201e218, AUX_RESULT.json blob 503da0a6b53237c5b0a519a94709e3d79e8096fd; immutable replay/readback exact. No independent review or physical invocation established.


## §161. Original covariant primitive instrument removes selected faces at both terminal calls

**Inherited law, not a chosen binary complement.** Original [ATOMIC_ACTUALIZATION.md §§2–5](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/ATOMIC_ACTUALIZATION.md) blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6 gives the conditionally unique covariant normalized instrument with corank-one outcomes, G_P(X)=3/2 PXP for Haar-normalized outcome measure. Its exact unread average is Φ(X)=(5X+tr(X)I)/8, also implemented by `grassmannian_average_coefficients(3,2)` in original atomic_actualization.py blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c. The prior binary complement in §160 is a control with rank-one rejecting operator, not this primitive law. We now use the older normalized channel at original common call positions, preserving the same earlier selected words and every original call count. This supplies the decision to invoke the normalized unread law rather than select a face, but no particular face is selected at those calls, no binary complement is added, no new operator, strength, or state is supplied there.

**Exact outputs.** A/B are unchanged §154 words. One replacement at the original penultimate P2 (index9), final P0 still selected, on original e2 gives final P2 probabilities 6/7 vs 209/276, gap 193/1932 (~9.99 pp); success weights 35/162 vs 23/81, joint gap −29/972. With I/3, gap 6248/68817 (~9.08 pp), weights 2555/31104 and 3277/31104, joint gap −241/23328. Replacing **both** terminal calls with the inherited normalized unread law, on e2 gives next original P2 read 37/48 vs 1753/2592, gap 245/2592 (~9.45 pp); survival from the first nine selected calls 20/81 vs 1/3, joint gap −91/2592 (~−3.51 pp). For I/3 the P2 gap 4235/46656 (~9.08 pp), survival 365/3888 vs 1/8, joint gap −1573/124416. Both terminal calls are all-outcome normalized and no fixed face or outcome label is chosen; the output need not end on P0. Conditional contrast persists after independently normalizing the two actual incoming prefix states, so it is not an artifact of their unequal survival probability. The original first nine selections and replacement/invocation remain supplied. All-Haar on all 11 calls gives identical outputs for every input, and I/3 stationary, no geometry or compulsory action proved.

**A stronger exact source bound for one *original* observable.** Compute the two first-nine selected amplitudes L_A,L_B on the original active plane; their two columns in e0,e1,e2 coordinates are

    L_A = [[0,0],[1/6,−2/9],[−1/12,4/9]],
    L_B = [[−1/12,1/9],[1/12,−1/9],[−1/6,5/9]].

They are injective maps from the original active plane to P0 and P1 respectively. For any density ρ on that plane let σ_A=L_AρL_A†/tr(L_AρL_A†) and similarly σ_B. Since σ_A is supported in P0, tr(P0σ_A)=1; tr(P0σ_B)=1−t where

    t = <v|ρ|v>/tr(L_BρL_B†),     v = (−1/12,1/9)^T.

The inherited channel satisfies Φ²(X)=25X/64+13 tr(X) I/64; the gap of original next P0 read is exactly (25/64)t. For every active-plane density this is nonnegative and **strictly positive except for one pure ray (4e1+3e2)/5**, because positivity implies <v|ρ|v>=0 iff support lies in the one-dimensional kernel of v†. On that ray L_A and L_B produce the same vector (e2/5) and identical subnormalized prefix states, so every common later operation is silent. This conclusion covers mixed states and complex pure phases, not a finite sample; it is an exact single-effect criterion **for the fixed two actual history words and two prescribed unread primitive calls**. The older binary control had two pure silent rays; the other ray (28e1+3e2)/√793 now yields different complete normalized outputs. This is not a universal requirement for a physical action, since the two histories and the unread primitive calls must already occur, and there is an exact silent input. It does show that the earlier difference is generally present in internally retained information even when neither of the two last directions is selected. No additional measurement is needed beyond the original P0 effect already in the model; its invocation is not derived. Absolute joint/success-weight comparisons differ from conditioned probabilities; don't turn this into an unconditioned preference for one route.

**Controls and ledger.** Full map difference count on nine matrix units for replacing one common literal j=0,1,4,9,10 respectively 0,4,4,4,0; both terminal replacements 4; baseline and all-Haar 0. The first replaced literal j1 is a common prefix and does not witness earlier retained distinction. Original initial I/3 and e2, all three original reads, all weights, full maps, and rescaled incoming states recorded. Exact analytic source bound composed from original prefix matrices and original affine channel, with two prior silent witness rays as controls. Derived: conditional distinctive response to already-available original normalized law without selecting the last two outcomes and exact one-silent-ray boundary. Supplied: earlier path and selected branches, decision to treat the terminal calls as the unread law, physical invocation. Conservation/normalization provides no first actor. Frozen scope a36fc6a3fa739406841f1fbc1ba7a7b942245852; [exact code/results](https://github.com/proteinfoldingengine/WetLabEngine/tree/bc307ea6fca76a2651273531596f015c2bfe17b5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_haar161), runner blob 9f1d94f71ccad5a80910e9ebe4faa3e06602ce5b, result blob 99b4e3a92daec790a35823d16455091a9c1a66a1; verified author-side BigInt source-equation replay and immutable readback, not a full archival Python run or independent review.


### §161 auxiliary — exact outcome availability exists before the unread law, not afterward

**What changes before the common terminal calls.** On an original active-plane density ρ, the actual first-nine selected maps L_A,L_B of §161 have ranges P0 and P1. Put t_w=tr(L_wρL_w†), v=(−1/12,1/9), h=<v|ρ|v>. A counterfactual test of an existing original sharp read P_i has complement Q_i=I−P_i. Exact original prefix multiplication gives L_A†Q0L_A=0, L_B†Q0L_B=vv†; L_A†Q1L_A=2vv†, L_B†Q1L_B=0. Thus conditioned on the original nine calls, Q0 occurs with probabilities 0 and h/t_B in A,B, and Q1 with probabilities 2h/t_A and 0. Joint reject weights are respectively h and 2h in the nonzero cases. For every source except the unique silent ray, there really is a zero-versus-positive outcome possibility, not only a different positive probability. A nonzero reject certifies the corresponding history within this matched model; acceptance is inconclusive. These are counterfactual uses of existing effects at the prefix, not extra calls executed in the histories or an inference that the original law chooses between them. They are the direct operational significance of the different support planes.

**After using the actual normalized unread law.** Let a=(5/8)^n. The same n prescribed averaged primitive calls send either normalized state σ to aσ+(1−a)I/3. For every n≥1, this is full rank, with operator bounds l_n I≤σ_w'≤u_n I where l_n=(1−a)/3 and u_n=(1+2a)/3. Hence for any nonzero positive effect E on the carrier, l_n trE≤tr(Eσ_w')≤u_n trE for either history. For two calls the floor is 13/64 and ceiling 19/32, so the conditional probability ratio across these histories for any common nonzero event is between 13/38 and 38/13 (a universal bound, not asserted optimal). A common fixed branch or coarse-grained event of any finite CP instrument protocol, including a common adaptive policy, is represented by one positive effect E obtained by the adjoint of that branch's CP map acting on I. It is either zero for both or positive for both. Thus no extra carrier-only protocol on the post-Haar state can recover an exact difference of **outcome availability**; all observable differences there are in probabilities. This argument does not exclude history-dependent external policies or separately derived accessible records, and does not say that an operation occurs simply because an outcome has positive probability. For a nonsilent source, the two normalized states remain distinct at every finite n (their difference is multiplied by (5/8)^n), even as exact local zeros are gone.

The §161 original P0 read gap after two calls is exactly (25/64) times the earlier normalized Q0 rejection probability in B. The original read continues to reflect the distinction, but the fully unread normalized law has made the exact rejection impossibility inaccessible through the live carrier alone. This closes the carrier-only exact-exclusion route for this history pair at this interface; to pursue exact exclusions thereafter requires an actual accessible extra record, not another chosen local read. Neither such a record nor compulsory invocation is provided. This separates unavailable outcome, unavailable instrument, and required physical action.

[Exact controls](https://github.com/proteinfoldingengine/WetLabEngine/tree/5992fd7888e25b86031e4fa9f1405cf354091c1f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_haar161), availability161.js blob 9fa9b82ead7bb0508a8e50c994ed7a69ee64263f, AVAILABILITY_RESULT.json blob b0cd27cc382bc4e0ed1c63f91d54bb8da1af9494, immutable author readback/replay, scope 07a0b517bc814661755152c3030eef2df5bec4b7. Dreamer exploratory predictions disclosed; not independent review. No new primitive or empirical physical claim.


## §162. A historical miss field determines committed pruning count and up to seven single-label affected supports without supplied atomic slices

**Return to the earlier information carrier.** The October 7 [COUPLED_C3_MISS_EVENT_RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/research/physical-bridge/COUPLED_C3_MISS_EVENT_RESULT.md), blob 70dd88746e25654d626321fb40c8923ca2ddbbea, reconstructs one toggle and its active support from singleton/pair miss-count increments, conditional on an externally specified atomic slice. The old producer (miss_event/producer.py, blob bf314fa82f3dc7a59a90a5d80c133b91399a0fb1) enumerates one chosen toggle and expressly does not claim batch inversion or prospective guard access. The inherited October 6 [POST_A12_DYNAMIC_RESIDUAL_RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/research/physical-bridge/POST_A12_DYNAMIC_RESIDUAL_RESULT.md), blob 61a764852a94f389a9c4a017bf45dfcbb70ef2a6, already retains M(H)=#{r:S_r∩H=∅} for all nonempty sets |H|≤4 with its exact local update. The October 14 [pruning_cover_record/RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_cover_record/RESULT.md) blob da311dd84ba6717d36d221fcbfee3692ef08d3ab specializes to actual deletion-only histories on a fixed carrier. We combine the old miss field and this restriction to remove the supplied number of committed edits and externally defined atomic slice **for the stated deletion-only grammar**. The two exact field states, fixed carrier, actual deletion-only restriction and access remain supplied. This is structural information mathematics, not an identified quantum event or physical time.

**Proposition 1 — count and atomicity from the inherited field.** Let Δ(H)=M_after(H)−M_before(H) across any finite history of legal incidence deletions on a fixed residual family. Every actual deletion of label y changes only its singleton miss count, increasing it exactly one. No decrease is possible. Therefore

    number of actual committed deletions = Σ_y Δ({y}).

The individual increments give counts per label. An all-zero singleton difference means no committed deletion (not no attempts); total one establishes exactly one committed edit rather than assuming it. In the latter case the old singleton/pair decoder reconstructs the active support and label, although not slot identity. A net nonzero at only x implies *every* committed deletion involved x; a root can delete x at most once under this grammar, so the batch comprises distinct affected root slots. No clock, count counter, or chosen event ordering is needed in the algebra. In the mixed add/delete grammar this fails: delete x and re-add x on the same slot restores the entire field while two legal events occurred, as the older batch caveat already anticipated.

**Proposition 2 — the old retained field contains the affected-support multiset for up to seven same-label deletions.** In the inferred single-label x case, let S_j be the old support of each of the m affected roots and U_j=S_j\\{x}. For every T⊆P\\{x} with |T|≤3, including empty, the supplied boundary gives

    Δ({x}∪T) = #{j: U_j∩T=∅}.

Unchanged roots cancel; a root in which x was deleted had no other edit in the batch (only x deletion allowed), and the miss indicator changes precisely when the remaining support misses T. Hence degree-four data gives the Boolean moments through degree three of the absence-vector multiset of the affected supports, with Δ({x})=m. A full multiset of supports retains exactly which kinds of local relation have changed, not which labeled slots moved or in what order.

**Lemma (integer moment ambiguity threshold).** For two different finite multisets of binary vectors of equal total size, let F be the nonzero signed integer difference of their multiplicity functions. If all square-free coordinate moments through degree r (including empty) agree, then the positive mass of F is at least 2^r. Proof by induction. For r=0, F has total zero and is nonzero integral, so positive mass≥1. For r≥1, choose a coordinate on which the support of F contains both bit values; such a coordinate exists since otherwise F is supported on a single vector, inconsistent with total zero. Restrict F to bit zero and bit one. Each restriction is nonzero. Every degree≤r−1 moment of either restriction vanishes because it equals the full moment with multiplier (1−z_i) or z_i; these are linear combinations of degree≤r full moments. By induction each restriction has positive mass≥2^(r−1), and their masses add. QED. This proof also covers repeated support types or more than four available non-x labels. There is no efficiency claim for recovering the unique integer multiset. The proof is stated here with original absence moments; no new higher-degree field is supplied.

For r=3 the lemma forbids two distinct compatible m-multisets if m≤7, since their positive difference mass cannot exceed m. Thus the original degree-four miss field and deletion-only restriction derive exactly the affected support multiset for a single-label batch of at most seven committed deletions. The analogous degree-two field uniquely recovers at most one on this criterion, and degree-three up to three. The event count itself remains recoverable for arbitrarily many pure deletions, irrespective of ambiguity of the support multiset. For simultaneous deletion of different labels, only the counts and singleton case are claimed here, not this batch multiset theorem.

**Sharp protected counterexample at eight on the inherited carrier.** Use four declared variable labels u1…u4 and common labels d,e,x. Fix 16 residual root slots, one for each U⊆{u1,…,u4}, each initialized to {d,e,x}∪U; floors2. Add the old controlled triangle roots {a,b},{b,c},{a,c}, floors2, all labels distinct. The same exact initial labeled family is used in both histories. Delete x from the eight even-parity U slots in A and from the eight odd-parity U slots in B. Each ordered realization is legal in any order: all residual supports retain d,e, triangle requires two hits, a further common d suffices and is necessary, so protected τ=3 and all floors hold at every prefix. Δ({x})=8; every other singleton is zero. The two affected-support multisets differ. For any T containing d/e, no affected support misses T. The controlled triangle labels do not occur in residual roots. For other T of size≤3, fixing absence of up to three variable labels leaves at least one free variable bit; even and odd parity each have exactly the same number of such subsets. So all degree≤4 miss increments of the residual family agree, and the complete before/after degree-four records are identical across these two histories. This is ambiguity in the changed informational supports, not only an inability to attach them to root addresses. The threshold seven is sharp for the original degree-four field in the specified class, without adding a new record. Example is a supplied native protected structural fixture, not a physical event or proof of why any deletion happens.

**Exact independent controls.** Prospective scope da4d74d858278c16f657c3f586db82bf3d5cb846 disclosed analytical prediction. Enumerated all 65,536 fixed 16-slot deletion subsets against degree-one/two/three effective absence moment keys. First ambiguous affected batches at respectively 2,4,8 deletions. For r=3 the only collision in this fixture is the parity octets; independent direct recomputation over all 385 original degree≤4 queries in full 10-label palette verifies both initial and final fields coincide, along with exact hitting number and floor checks along both paths. Mixed delete/re-add control leaves full state unchanged. This confirms the general analytical bound but is not its proof. [Exact code and result](https://github.com/proteinfoldingengine/WetLabEngine/tree/5766141d95f8c03a1a7de63b8099345da8ddc525/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_pruning_batch162), runner blob 689aa25715646142b402be5addee674b610d8229, result blob b704241a57062d69c149f8e86d088111f2afd12d, immutable replay/readback. Iterated old source-equation field, not execution of the old atomic-only Python producer or numbered-stage closure; no independent review.

**Ledger.** Removed supplied atomicity/count for monotone contraction histories and supplied active-support multiset for the bounded single-label batches. Still supplied: original exact field availability before and after, fixed root family, legal deletion-only grammar and actual occurrence. Root identity, ordering within batch, native invocation and physical interaction remain OPEN. This is the historical information-law analogue of distinguishing what changed from a chosen chronology; neither the structural proof nor the quantum results assert a fundamental clock or new physical law.


## §163. The original degree-four field can determine a next legal anonymous pruning type without a supplied active support

**Prospective question, not retrospective circularity.** The October 6 [dynamic residual retained-certificate theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/research/physical-bridge/POST_A12_DYNAMIC_RESIDUAL_RESULT.md) §§4–6 (blob 61a764852a94f389a9c4a017bf45dfcbb70ef2a6) decides prospective protected-band legality from the current degree-four miss field, explicit controlled roots, a *supplied* active support/floor and named edit. §162 removed the supplied atomic boundary for completed contractions. Here we ask whether a current lawful field suffices to determine admissible future **anonymous support/label types** before an event, without a prior read of the active support or a specified candidate label. This does not ask the same future field increment to explain its own generation. Keep the current residual slot count n, common residual floor f, palette, current controlled roots, old guard 3≤τ≤4 and actual field access as declared inputs. No address association or physical event law is inferred.

**Proposition 1 — complete current residual support multiset from retained field for n≤15.** For each root, its absence vector z has z_i=1 iff label i is absent. The original M(H) equals the sum of products ∏_{i∈H}z_i over all n roots; the empty moment is the known slot count n. Thus the full old field M(H) for 1≤|H|≤4 gives all square-free Boolean moments through degree four of the support multiset. By the integer moment lemma of §162 with r=4, any two different multisets agreeing on these moments would have positive difference mass at least 16. For n≤15 this is impossible, hence the exact support multiset is unique. This is a recoverability theorem, not a claim of efficient reconstruction or direct physical access. Named slot identity is deliberately discarded.

**Proposition 2 — prospective anonymous guard.** Let the recovered support multiset be S-family. For each distinct S∈S-family and each x∈S with |S|−1≥f, use the original local deletion rule

    M'(H)=M(H)+1[x∈H and S∩H={x}].

Check its old lower/upper conditions using the identical controlled supports: no size-two full cover, and at least one full cover of size≤4. Return the set of all (S,x) satisfying them. The anonymous admissible type set is uniquely determined by the old retained field and common floor without giving a particular support, candidate label, target endpoint or named root. If that set has just one member, the specified grammar permits only that nontrivial **residual deletion type**; stasis, actions outside the restricted grammar, and the actual choice of a slot when duplicate supports occur remain unresolved. This is the exact point where the current record can be used prospectively, rather than simply decoding an already completed change.

**Original October 6 control, no supplied active-support read.** At the previously published same-F_R counterexample's intermediate states after Add(r0,b), the old fixed controlled roots are {d},{e},{a,b,c},{a,b,c}, with residual floor1 and n=3. Current residual families A=({a,b},{a},{b}), B=({a,b},{a},{c}). Both τ=4. Reconstruct from their separate current degree-four records alone (5456 possible unordered nonempty support triples in a five-label palette, one exact solution each). Enumerating admissible residual deletion types gives:

    A: ({a,b},a), ({a,b},b).
    B: ({a,b},b) only.

In B the remaining singleton roots and anchors force the cover {a,c,d,e}; removing a from {a,b} would force b as a fifth label. Removing b is allowed, preserving the cover. In A removing either label preserves {a,b,d,e}. No prospective active support or deletion label given to the type generator. The old fixture thus contains a uniquely available legal pruning type in one current state, derived from the original field and rules rather than a target. It does not require executing it. If arbitrary additions, controlled-root changes, or no-op are allowed, the uniqueness statement must not be extended to them.

**Sharp general boundary at 16 and address/floor boundary.** For the same 5 variable bit labels U, create two residual support multisets containing {d,e,x}∪U for respectively the 16 even-parity and 16 odd-parity subsets. Same n=16 and floor2. Controlled triangle {a,b},{b,c},{a,c}, τ=3. For all nonempty H up to degree four, parity gives identical M(H): if H meets common d,e,x no miss; otherwise at most four variable absence bits fixed and a free bit remains, parity balanced. However the type ({d,e,x},x) is present/legal only in the even family, not in the odd family. Thus for the class of **typed** prospective deletion actions there is no universal reconstruction at 16 from just the original degree-four field. This does not show different label-only action sets: both families admit other deletions of x. Separately, even below threshold the labeled slot can be permuted without changing any field coordinate (A's r0 deletion a is legal before swapping its support with the singleton; afterward it is floor-illegal). And a common floor was necessary to recover anonymous availability without the support-to-floor association: same supports {a,b},{a,c}, same floor multiset (1,2), same controlled states, but assigning floor1 to the first vs second yields distinct anonymous legal type sets. Neither address nor floor attachment is identified by aggregate counts alone.

**Controls and ledger.** Scope 821c0bed1b6502f2818d15f2a00e69044142d8b8 disclosed the analytic prediction, exact enumerator reconstructs original small fixture without hidden support read and tests original field-based guard against independent brute hitting-number calculation on actual families. Full 561 degree≤4 query equality on the 11-label parity pair and the typed-action/floor/slot rejecting controls verified. [Evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/de77bfecca31125412aedb83fbb9a99122545b4a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_anonymous_guard163), runner blob 239190956e497d284ea087178ac108332ef11fb1, result blob 5b488f0e8bef4b16b57bfb18ac2c6ba2bd43db75; author exact immutable replay, no independent review or old runtime/closure certification. Derived: bounded prospective anonymous action availability without separately supplied active support, unique nontrivial deletion type in old B fixture. Supplied: current exact field, fixed root count/common floor, known controlled states, contraction grammar and protection constraints; actual binding from type to physical root/event and occurrence or first actor remain OPEN. This is structural information mathematics, not a quantum law or a claim that unique available action means action must happen.


### §163 auxiliary — label availability without support reconstruction at any root count, including the original addition grammar

The §163 sharp n=15/16 theorem concerns recovering **which support** can perform a deletion. It does not impose a bound on determining **which labels** can be deleted or added somewhere. Here both sets follow directly from the earlier October degree-four miss field and the same lawful protected band, known residual count/common floor, and explicit controlled supports. No target or active support is supplied to these calculations. The aggregate result does not provide the actor, event receipt, or invocation. Retain the original lawful state and only inspect residual edits.

**Unbounded legal deletion labels.** Let k be palette size and f the common residual floor. Put M(∅)=n. The total slack on residual roots disjoint from T is

    W(T)=Σ_{S:S∩T=∅} (|S|−f) = (k−f)M(T) − Σ_{y∈P} M(T∪{y}).

The equality counts absent labels in those supports; if |T|≤3 it only uses existing degree≤4 coordinates. Enumerate old current full covers C, |C|≤4, by M(C)=0 and the explicit controlled supports hitting C. For each candidate label x define

    R(C,x)=W(∅)−W({x}) − [x∈C] W(C\{x}).

This is exactly the aggregate floor slack on residual roots that contain x and would continue meeting C after deleting x. For x∉C, deletion cannot break C. For x∈C every root missing C\{x} must contain x because C is a current cover; subtract all and only the slack of those roots. Common floor ensures all slack nonnegative, so positive R is equivalent to existence of a floor-safe deletion preserving C. A deletion cannot create a smaller cover, hence the lower guard remains satisfied; any legal deletion leaves a previously valid cover of size≤4 intact. Therefore

    x is legally deletable somewhere ⇔ R(C,x)>0 for at least one old cover C of size≤4.

No bound on residual root count, no support multiset inversion, no supplied label choice and no extra moment or root read. This is a certificate of existence, not the exact count or identity of eligible roots. It works analogously for a cover cap k0≥2 with the degree-k0 field when the lower guard is already satisfied and a deletion cannot violate it.

**Unbounded legal addition label and exact anonymous slot count.** The original October guard also allows additions. A residual addition of missing x cannot destroy an existing upper cover, and only a pair K containing x could become a forbidden new size-two full cover. It does so exactly when the target residual root is the sole old miss witness of K across the full family. Form the set

    F_x={ K={x,y}: y≠x, M(K)=1 and all controlled roots meet K }.

Each K∈F_x identifies one *anonymous* forbidden residual root (which necessarily misses x). Two pairs K,J in F_x identify the same root exactly when M(K∪J)=1: each singleton witness set has one member and the union of queried labels tests intersection of those witness sets. Their union size≤3, so this equivalence is decided by existing moments. Let b_x be the number of equivalence classes. There are M({x}) residual roots missing x, of which exactly b_x are forbidden. Therefore

    number of legal residual additions of x = M({x})−b_x.

This uses only degree≤3, no floor slack (additions raise size), and gives the exact count of allowed slots although not their names. It covers all labels and all finite residual counts. Thus the original field already decides both kinds of anonymous legal *label* availability directly; the parity ambiguity remains for action type or actor identification.

**Boundaries and exact controls.** Original intermediate A yields legal deletion labels {a,b} and legal addition counts for labels (a,b,c,d,e)=(1,1,3,3,3); B yields deletion {b}, addition counts (1,2,2,3,3). The 16-root parity pair has identical legal deletion labels {d,e,x,u1,…,u5} and identical legal addition counts (16,16,16,0,0,0,8,8,8,8,8), while §163's typed action differs. In the original B state exactly one residual deletion type is permitted but many additions are permitted: the contraction-only restriction cannot silently be dropped. More generally, on any native nonempty root family in the full add/delete band, a floor-safe deletion changes τ upward by at most one (add a remaining label to an old minimum cover); an addition changes τ downward by at most one (add an old label from the edited nonempty root to a new minimum cover). At τ=3 every floor-safe deletion is lawful, so any root with deletion slack has at least two different legal deletion labels because floors are positive. At τ=4 every missing incidence is a legal addition. If all roots are editable, a τ=4 family must have a missing incidence (otherwise τ=1). Thus no state of the unrestricted full-family guard has exactly one legal nontrivial action that is a deletion: at τ3 it has another deletion, at τ4 at least one addition. This corollary is for the full-family grammar, not an assertion about arbitrary restrictions on editable roots, and not a general impossibility of physics. It exposes where contraction-only was a substantive inherited restriction.

Direct formulas checked against independent brute recomputation of hitting number for every candidate legal syntax, original A/B, both parity variants, and 1,800 deterministic lawful random controls from 5–8 labels, 1–34 residual roots, common floors1–3. 219,719 slack-certificate comparisons and 23,842 label comparisons across the randomized lawful controls; original cases recorded separately. Exploratory deletion prediction disclosed and author addition derivation stated before scoped execution 06c3f758524bae37854c2fe78b620239962f01e4. [Evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/c5162780f9df1a48fdc92151b361af7f5126ae91/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_anonymous_guard163), labels163.js blob 84dc65bb698ec47a08c9e9105456e2d7a2da9a27, LABEL_RESULT.json blob b7eecab8fd4f3edf370d8785dec29b8283add35c; immutable author replay/readback exact, not independent review or archived runtime. These are conditional structural-availability theorems, not activation or a physical origin claim. No derived receiver access to field, root-address binding, or compulsory event. Stasis is compatible with these guard facts.


## §164. Original ready-event model: complete native read law needs only a diagonal algebra, not the full intermediate-state algebra

**Historical source and question.** [v15.22 event_sufficiency.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/event_sufficiency.py), blob 0d6f625cc398ce1cd3e2edeac93156ad7b6c5f8e, proved that a common preprocessor preserving both possible *full intermediate branch maps* at a two-ready-event frontier must be the identity on the current sector. Its negative control has two source states whose B1 conditional outputs are perfectly distinguishable until the wrong event-specific pinching erases the distinction, even though probabilities were unchanged. The question now is whether **any original later event can actually read that difference**, or whether complete future outcome law requires a smaller retained algebra. This tests a concrete earlier complete-intermediate-state retention demand instead of introducing another readout. Original frozen sources adaptive.py blob44a87e4cc5bcf531ef7798aadab5d9dbba3482cb and vendor/v1513.py blob95d0303d617422d74e61ae017f0354233ec9454b; actual source loaded with original source verification. The record sectors, event instruments, realized prefix and allowed schedules are inherited conditional model inputs, not derived physical occurrence.

**Proposition — complete history effects are one schedule-independent orthogonal flag basis.** In any original realized context, let d=2^k be the current sector dimension, where k is the number of remaining binary events. Fix any legal completion schedule, and for each complete remaining outcome assignment z let K_z be the cumulative original selected Kraus map from this sector, E_z=K_z†K_z. For a fixed observed history prefix the original next instruments sum to identity in effects, hence recursive composition gives Σ_z E_z=I_d. Completeness is valid even though B2's unitary depends on already realized A1 and B1 records, because its instrument is normalized for each such context. After all remaining events, the final computational record sector is one-dimensional, so rank(E_z)≤1. There are exactly d assignments. To sum to a rank-d identity all d must have rank one. Write E_z=v_z v_z† and arrange the d columns v_z into a square matrix V. VV†=I so V is unitary, proving E_z are mutually orthogonal rank-one projectors summing to I.

Legal schedule independence here follows from original operator support and realized-record dependence, not merely comparing one supplied source state's probabilities. The original incomparable pairs are A1/B1, A2/B1, A2/B2. They operate on disjoint A/B factors, and in the third pair A1 and B1 dependencies of B2 are already realized and stay fixed during either order of the incomparable pair. Thus their selected Kraus maps commute with identical resolved instrument parameters. Any two linear extensions differ by adjacent swaps of such pairs. Complete branch maps and effects are therefore independent of which allowed schedule is used. For any legal prefix outcome, its cumulative effect is the sum of E_z over complete refinements z compatible with the prefix assignment: exact trace preservation of every future step proves this. No time coordinate or new event is invoked to form these effects.

**Consequences for retained information.** The commutative algebra \(\mathcal D=\operatorname{span}\{E_z\}\) has dimension d. Its tracial conditional expectation D(X)=Σ_z E_z X E_z preserves every original finite prefix event probability (all corresponding effects lie in this algebra), and also every complete branch map since K_z E_j=0 for j≠z and K_z E_z=K_z. It need not preserve the full intermediate quantum state. Among tracial conditional expectations onto unital observable subalgebras, the minimum possible algebra dimension that preserves every original native outcome probability for arbitrary input on this declared sector is d: every complete projector E_z must be fixed by the expectation's adjoint and hence belongs to the retained algebra, and these d elements are linearly independent. This is an operator-algebra sufficiency dimension for the specified read family, not a minimum physical Hilbert-space memory claim. The full intermediate branch map requirement of v15.22 remains true; the weaker law of all native outcome probabilities and complete branch maps does **not** require that full intermediate algebra. At the root d=16 rather than d²=256. The projection onto D does not choose an actual future outcome or actual schedule, but adopting it as a physical preprocessing/record is still supplied. Availability of alternative unmodeled quantum reads is not assumed.

**Original negative control followed to actual native future reads.** Use the old v15.22 root construction, plus and minus superpositions of joint-ready (0,0) and (1,0) effect-sector basis vectors, and the identical B1 selected branch. The original conditional B1 outputs are separated by trace distance 1, i.e. perfectly distinguishable by an appropriate quantum effect. Nevertheless all 16 complete native record probabilities agree between the two sources; all earlier prefix probabilities agree as their sums. The source pair is perfectly distinguishable before pinching, but the complete-history diagonal expectation erases it, and every original read remains unchanged. The coherence lies between different A1 outcome sectors, and all complete E_z refine (commute with) that outcome projector because every legal completion actually includes A1. This is not a claim that the two source density operators are identical or that a newly added read cannot detect them. It shows why the old full-intermediate-state difference does not establish a difference available to the original future read laws. Distinct quantum states alone are insufficient evidence of a native physical consequence.

**Executed historical source controls.** Loaded exact GitHub original three source files plus original audit; baseline hash verification and `event_sufficiency.audit()` + `verify_result` pass on original code (45 contexts, 7 two-ready contexts, identity result unchanged). Original pytest suite could not run because pytest is not installed; no claim of suite run or numbered closure. New prospective scope b81926f036fd27f73706e3d9277bb361e0d41a78, original runtime local Python with NumPy 2.3.5. All 45 original contexts, 59 legal remaining schedules (including terminal empty continuations), 240 nonempty complete branch maps, 688 prefix maps; complete PVM identity residual ≤1.24e−14, orthogonality ≤1.24e−15, schedule map difference ≤5.12e−16, prefix refinement difference ≤8.19e−15, complete branch pinching Choi error ≤1.29e−15. All 448 nonfinal prefix maps in this control differ from the full-diagonal-preprocessed Choi representation, maximum difference 0.467707; original root B1 selected pair trace distance 1 yet max complete record probability gap 1.95e−15, total variation 2.15e−15. These values are floating controls for the exact proposition, not a proof by sample count. [Code and complete results](https://github.com/proteinfoldingengine/WetLabEngine/tree/6db96eaca7d55e44ba7a43547c2c9836d0bc38fc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_future_read164), runner blob caae30e6250133e1807ed91568a7c8621d2a65b4, result blob d3068946475f7f477819a35606f7adc24881aef9, immutable source readback and rerun byte-for-byte identical SHA256 d4bb4f35b0a2febbfff8f7aebe9b1befcc6a7ccdfc6a3276a7f7c4cc755b2b73. No independent review or physical claim.

**Premise ledger.** Derived: original native all-prefix probability algebra and final branch-map sufficiency, exact irrelevance of old root phase pair to all available history-label reads without a new read. Supplied: original instruments, record dependencies, legal continuation family, realized context; if using complete-effect pinching as an actual operation, that operation and native access are additional supplied choices. Neither identity preservation nor diagonal sufficiency compels a next event. This tightens the question for further work: find an existing native event that actually reads a distinction before a record selection destroys it, not a mathematical observer that could have read it.


## §165. Original recorded controller changes which previously invisible distinction can be read, and preserving both possible read laws requires full local retention

**Historical source.** Continue §164's original v15.22 source at the frozen baseline [adaptive.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/baseline/adaptive.py) (blob 44a87e4cc5bcf531ef7798aadab5d9dbba3482cb) and [vendor/v1513.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/baseline/vendor/v1513.py) (blob 95d0303d617422d74e61ae017f0354233ec9454b). Original B2 is ready only when A1 and B1 are realized; its supplied instrument applies the base B2 unitary U followed by R_s=exp(−isY) on the original B2 qubit, s=+0.6 for A1=0 and −0.6 for A1=1. At each actual context with A1,A2,B1 realized, B2 alone remains and the current sector is two-dimensional. With B1 fixed, U acts on the same inherent B2 factor for both A1 values. The original v15.15 coherent-record source (coherent_records.py blob fdf5367b11729fc1e2bfccd8d8daa2a0c7209049) already supplies a coherent block-controlled implementation, so we do not treat that gate as a new result. The question is which information actually matters to the future native read, not what a new probe could access. The original controller value and its use remain inherited supplied choices; physical invocation is not derived.

**Proposition 1 — a distinction becomes a zero-versus-positive outcome under the existing controlled read.** On the actual two-dimensional sector let Q_b=U†|b><b|U be the original base B2 effect (controller disabled as a diagnostic) and P_b(s)=U†R_s†|b><b|R_sU the original adaptive effect. Both are rank-one projectors and tr[Q_b P_b(s)]=cos²(s). Define the two test density matrices ρ=P_b(s), ρ'=(Q_b−Q_{1−b})ρ(Q_b−Q_{1−b}). These are explicit supplied witness preparations in the same original sector; the reflection specifies the pair mathematically, not an actual added operation. Base B2 outcome probabilities agree for both, so because B2 is the sole remaining event their entire remaining **unadapted** read law agrees. Under the actual adaptive effect, tr[P_b(s)ρ]=1 and tr[P_b(s)ρ']=(2cos²s−1)²=cos²(1.2). The opposite original outcome is therefore impossible for ρ and positive for ρ', with exact probability sin²(1.2)≈0.8686968578 (86.8697 percentage points). The relative phase in this constructed pair is inaccessible to the disabled-control read but becomes consequential through the actual original record-conditioned operation. This is a concrete quantum distinction in outcome availability, not a claim that instrument B2 ceases to be available, that these witness preparations are natively generated, or that any event must execute. On the eight genuine original prepared context states both base and adaptive outcomes are positive (minimum across tested probabilities 0.11436), so we do not claim actual fixture exclusion. No new probe/read basis was inserted into either tested path.

**Proposition 2 — known controller versus unknown controller implies different exact retention requirements.** Applying §164 with a fixed realized controller means a two-dimensional diagonal algebra suffices for the last B2 read probabilities. But if the same local B2 preprocessing must preserve the actual original read law for *both* possible A1 controller values, without being handed that controller value, the result is different. At fixed B1 the two effects P_0(+0.6),P_0(−0.6) are distinct and neither identical nor orthogonal:

    tr(P_+ P_−)=cos²(1.2),
    ||[P_+,P_−]||_F=|sin(2.4)|/sqrt(2)>0.

Therefore their generated unital algebra is all M2, of dimension four, not a common two-dimensional diagonal algebra. In particular any common tracial conditional expectation preserving both original probability laws for arbitrary local input must be identity on the B2 operator space. This conclusion actually holds for **every** common local CPTP preprocessor in the stated setting. If Λ has Kraus K_i and fixes both sharp probabilities for every state, Λ†(P)=P for each projector. Since Λ† is unital, it also fixes I−P. Compress these two identities by I−P and P: the corresponding sums of positive operators vanish and hence P K_i(I−P)=(I−P)K_i P=0 individually. Thus each Kraus operator commutes with P. Applying the same reasoning to the other projector forces each K_i into the commutant of M2, so K_i=c_i I. Trace preservation then gives Λ=identity. This assumes a *single* local channel which cannot access the control record and preservation of both full probability laws on arbitrary B2 states; a joint controlled channel or different channel per realized input record is outside the claim. With known A1, event-specific dephasing in its actual effect basis is valid. Without A1 context, the two alternative original reads together require the full local quantum information even if only the probabilities are demanded. Thus an already existing record specifies not merely a numerical read but what can safely be discarded. This complements §164 rather than contradicting its schedule-independent PVM, which was conditioned on the given realized context.

**Actual historical source verification.** Executed exact frozen source files (baseline hash verifier passes) on all eight contexts A1,A2,B1 realized; both adaptive outcome witnesses in each (16 total), all four matched opposite-A1 context pairs, original actual prepared states as a separate control. Formula prediction disclosed in prospective scope 81f84094fb3abb3118a64b286f48ffe8bf9573c8. Numerical maximum witness identity residual 3.0e−15, opposite-controller residual 1.0e−15; opposite-effect commutator ≈0.4776245954, dephasing in one basis changes the other effect by the same norm. [Runner and complete results](https://github.com/proteinfoldingengine/WetLabEngine/tree/23c3f0919ae53c4036e389459c1996654b6cbc20/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_control_context165), blob 08d637a8bc27bacf5225b5149ebf8a783b9595c2, result blob 83724f3259dcc8dcb9cfda2ad4db9e9ca521d0ff; immutable code readback and rerun reproduced byte-for-byte SHA256 60e9b6a3e8c8fcdbc7bc779a55289ded733c104261ec6e2342fe4f1c89c444a1. Exact algebraic proof above, numeric source controls not independent review or numbered-stage closure.

**Ledger.** Derived: original controller-conditioned read makes a supplied invisible test distinction exactly outcome-consequential; conditional no-loss theorem for preserving both alternative read laws when controller context is unavailable to the common local preprocessor. Supplied: actual controller rule/value, realized records, the witness preparation and use of B2, and preservation target across both possible inputs. Old coherent record/source controller implementation known, not a derived physical wire or first actor. No added receiver operation, no additional physical state, and no claim that the need to keep both read laws actually forces a quantum interaction to happen.


### §165 auxiliary — original fixed-context future-read preservation leaves a family of physically different local processors

Taking §164's complete, schedule-independent rank-one record effects E_z=|e_z><e_z| on a fixed realized sector, a common CPTP channel Λ preserves all original complete-record probabilities for every input iff Λ†(E_z)=E_z for each z. On input E_i, positivity and the fixed diagonal probabilities force Λ(E_i)=E_i. In any Kraus representation each K_a|e_i> lies on that ray (otherwise the positive sum has support outside E_i), so all K_a are diagonal in the complete-history basis. Conversely, any such Kraus family with trace-preserving normalization leaves every record probability and every §164 complete branch map unchanged. Equivalently the channel is the standard Schur/correlation-matrix form X_{ij}↦C_{ij}X_{ij} with positive semidefinite C and C_ii=1. This is standard channel mathematics applied to the original model, not a new general theorem. No part of the result says the local phase transforms are archived native operations. In particular, the reversible members (local CPTP inverse on all inputs) are exactly diagonal phase unitaries: ± superpositions of any pair of flags, distance one initially, have output trace distance |C_ij|, so reversible requires all |C_ij|=1. The Gram vectors with unit norms and pairwise inner products of modulus one are collinear; hence C rank one and the channel a diagonal unitary. Identity and nontrivial reversible processors coexist, even with exact future probability retention and no local information loss. If reversibility is dropped, t·Id+(1−t)D for diagonal pinching D preserves every original read while varying the old invisible root pair's trace distance from zero to one. Therefore even strong preservation does not select or compel such a processor.

**Consistency across actual native prefix maps.** Let K_p be an actual compatible selected prefix map between two original realized sectors, descendant complete effects F_j. Cumulative history effect identity gives K_p†F_jK_p=E_{p∪j}. Thus K_p†|f_j> equals the compatible original flag up to phase. K_p carries compatible parent flags onto descendant flags up to phase and annihilates incompatible ones. Consequently the descendant D' and parent D expectations satisfy the full operator-map identity

    D'(K_p X K_p†)=K_p D(X) K_p†.

This derives the consistency of read-law reduction along legal supplied prefixes, not the physical execution of D or selection of a hidden pre-existing flag. No reordering or further selection within the same original family can make its invisible phases observable. To expose one requires an already grounded non-diagonal read law, as §165 demonstrates conditionally when changing controller context. When control context is fixed, phase processing is invisible; demanding a single control-unaware preprocessing map preserve the two noncommuting B2 probability laws leaves identity only, as proved in §165. Neither condition provides an actor that invokes the original event.

Actual archived source replay verified all 72 original context/event/outcome edge maps, 160 descendant flag identities (max pullback residual 7.31e−16 and max intertwining Choi residual 1.29e−15). Original root pair distances at t=0,1/4,1/2,3/4,1 match t, all native read gaps <1.94e−15; supplied diagonal phase unitary test is nonidentity yet all read effects fixed within 8.37e−15. These are mathematical ambiguity controls, not extra events executed in the original model. [Exact source replay evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/fb0977b4a71400ce43e3f8c29c4c283524257d9d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_control_context165), aux165.py blob 4601b89b491c5505aae31ae90aa300aa6f523e60, AUX_RESULT.json 44f1710fb2418f799a2e1ce2704e0225f225e947, scope adcfddf05b9834761ea42f46086aa99f319d75f7 declared prior exploratory predictions; immutable replay SHA256 49bc7af4ae46e798c0e70f221151d5563d974de195222e5b31fa8edc00adcbaa. No independent review or physical result.


## §166 — The original carrier already contains the coherent control information (V15.15)

**Status: exact conditional representation reduction, not physical invocation; GPT-only verification, not independent review.** Earliest handed premise tested: four auxiliary copied record qubits in V15.15's coherent dilation. The old source already explicitly supplies a coherent memory-controlled operator and a copy gate, not an observed classical record lookup. We ask if the extra record carrier is necessary for that supplied coherent model's full mathematical code and native labeled outcome laws.

Original source [immutable V15.15](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.15-coherent-records/coherent_records.py), blob fdf5367b11729fc1e2bfccd8d8daa2a0c7209049; frozen V15.14 and V15.13 baseline blobs 44a87e4cc5bcf531ef7798aadab5d9dbba3482cb and 95d0303d617422d74e61ae017f0354233ec9454b. The original four-qubit system H has dimension 16; external four-qubit memory M has dimension 16. Old controller reads its already-written memory flags, then original CNOT writes the event flag from system to memory. Memory starts blank; this remains a supplied property of the original code.

**Exact derivation.** For done-set D, let m_D(s) denote the computational flag string retaining system bits in D and zero elsewhere, and define J_D|s> = |m_D(s)> tensor |s>. Let P_r be the joint system projectors of the declared read prerequisites of event e, and U_e(r) its unchanged original adaptive instrument unitary. Set T_e = sum_r P_r U_e(r). In the original operators each U_e commutes with all earlier system flag projectors on a legal prefix. Indeed A2 preserves Z_A1, B2 preserves Z_B1 and Z_A1, and other preceding flags belong to disjoint support. Consequently all U_e(r) commute with P_r; orthogonality and completeness make T_e unitary. On the J_D code, each copied memory selector already equals its corresponding system flag. The original memory controller therefore restricts to T_e on that code, and original CNOT, acting on the as-yet unwritten memory flag, extends the copy embedding. For all legal next e:

    G_e J_D = J_(D union {e}) T_e .

Starting from J_empty = |0000> tensor I proves by induction V_prefix = J_D T_prefix exactly. For every record label m, the block of the original isometry equals P_(D,m) T_prefix (or zero if an unwritten flag is nonzero). Thus every original native branch operator and probability for arbitrary input density matrix agrees, and the full coherent joint code compresses isometrically to 16 dimensions rather than the nominal 256. The complete original code's dimension cannot be smaller than 16, since it is an isometry on arbitrary 16-dimensional input. This equivalence extends to an untouched external reference by tensoring identity. Neither a fresh source, a chosen outcome, nor an independently prepared numerical controller value is needed for the compressed representation; its system flag supplies the comparison used by the old rule.

**Boundary and controls.** The replacement T_e is constructed algebraically from the supplied controller, system projectors and event unitaries. It is not an additional physical operation claimed to have occurred, and the old source does not natively enact this system-only placement. The independent physical record is not eliminated while preserving the original two subsystem access algebras. Tracing the supplied copied memory gives dephasing in the already-written system flags, whereas decoding the *whole* joint code preserves coherence. The old density fixture exhibits trace distance 0.7768207276739258 between these two descriptions; compression is not mere disposal of memory. Wrong-A1 and constant-A1 controls each change branch Choi blocks by up to 0.164762789504584. Neither controller can be replaced indiscriminately by an arbitrary guess. Thus the additional copied carrier is unnecessary for the abstract full coherent code and original outcome laws, but system-only physical addressability/coupling, original event schedule, outcome actuality, invocation and the first actor remain OPEN.

**Executed evidence.** All five original legal schedules, 25 prefix occurrences (including initial), 20 full code intertwiners, 400 record blocks including impossible labels, and frozen original audit were replayed unchanged. Max full encoding residual 9.84e-16, intertwiner 6.96e-16, branch map 3.70e-16, probability 8.33e-17. Original tagged source hashes checked, NumPy 2.3.5; no claim of an independent peer review or full pytest suite. [Scope and immutable replay evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/b608af5e4edf8ece462106a3903ef5f3a90780ac/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_copy_code166), scope cd15a528ccef76f156347b386553450f016a4955, runner 3cd7dfa57a7352cc05156295f63021213a83e234, result 5f55f3137f27575f1f958344efff990f9dd7f080, byte-identical rerun SHA256 de0418bc48aedf6f4097459a85735defb4d2a109e5b2cdb231b52f52ee54c95f.

**Premise ledger:** DERIVED — native system flag already carries all controlling values on original coherent copy-code subspace; the explicit auxiliary memory is redundant within the exact compressed representation. CONDITIONAL — equivalent compiled controller and all legal native read laws. SUPPLIED — original carrier/factorization, flag primitives, dependency order, event gate/instance and original blank-memory assumption defining the comparison. OPEN — existing physical relationships force execution or provide native cross-subsystem addressability even without the extra record.


## §167 — The original V15.14 receiver cannot reproduce its read law using its own retained state alone

**Status: conditional, model-specific cross-access necessity; author proof and unchanged archived-source replay, no independent review.** §166 removed the extra copied-memory representation. This section asks whether its controlling information can be dispensable at the original B receiver because the original source already correlates A and B. The answer strengthens the previous reduction: no common B-local deterministic quantum map reproduces the original result on the actual inherited prepared fixture, not merely on engineered counterexamples.

**Exact interface.** Use the original supplied cut A=(A1,A2), B=(B1,B2). The V15.13 unadapted event unitaries factor across this cut, as do local copies in V15.15 when allocated with their source. The source's supplied pretime preparation is not local (four nonzero operator Schmidt values 3.64768,1.32970,.904255,.329630 in replay); it already allows correlations. The original post-preparation B2 adaptive rule requires A1. The old conditional operator of §166 compiles to

    T = P_0 ⊗ R_+ U_B + P_1 ⊗ R_- U_B,
    R_± = exp(∓i .6 Y_B2).

P_0 and P_1 are the already-written A1 projectors on A, rank two. For the B factors, HS squared norms are four and cross inner product 4 cos(1.2). Thus T has exactly two nonzero operator Schmidt values √[8(1±cos(1.2))]; it is not a product across the inherited cut. The three earlier post-preparation event gates are local, and the unadapted fourth is local too. A product test input with A1 in an equal coherent superposition, B1=0 and B2 chosen by inverting U_B on |00> yields squared Schmidt values (1±cos(1.2))/2, entanglement entropy .9030948625 bits. That diagnostic input is supplied, not a historical preparation. The original pretime preparation is not claimed to be an operation authorized for reuse.

**New actual-source necessity.** Compare two original selected prefixes from the unchanged historical density fixture, differing only in A1's original realized flag. Match the B1 flag and match A2 when it has occurred. Let ρ_B^a be the conditional B state including B1, and q_a be the actual conditional probability of outcome B2=0 from the old adaptive instrument. For any one B-local CPTP map Λ and common final read E with no access to A1, its predicted q'_a=Tr[E Λ(ρ_B^a)] must satisfy |q'_0−q'_1|≤D(ρ_B^0,ρ_B^1), by trace-distance contraction and the effect variational inequality. Therefore

    max_a |q'_a−q_a| >= (|q_0−q_1|−D(ρ_B^0,ρ_B^1))/2,

whenever the right side is positive. This tests B's complete given local input, not merely one of its scalar observables. The associated written B-memory flag is fixed in each comparison and supplies no extra distinction; any independent fixed ancilla can be included without changing the bound. Other A-correlated physical resources outside this B interface are not covered.

Actual unchanged V15.15/V15.14 branch operators and original V15.13 preparation produce six distinct matched contexts (20 schedule/context instances). In all six, the adaptive outcome gap exceeds the input B trace distance: minimum excess .0839800642, maximum .5632291411. For A2=1, B1=0, the original conditional outcome gap is .6985408092 while the entire B-state trace distance is only .1353116681. Any one B-only processor must miss at least one of these actual original probabilities by .2816145706 (28.16 percentage points). These values are floating-point evaluations of frozen original source, robustly separated, not asserted as exact symbolic constants. The contraction inequality is exact. This rules out replacing the old access to A1 by a common deterministic B-local operation merely on the existing B state, even though the source is already correlated. It does not rule out an augmented B-side record carrying A1, a supplied nonlocal operation, or a separately grounded communication path.

**Sharp arbitrary-input boundary.** In the original B1=0 sector, let F_a be the two original B2 outcome-zero effects on the second B qubit. Their difference has operator norm sin(1.2). Pick its positive extremal eigenvector as a common B2 input, with A1 0 or 1 and B1=0. For every original legal pre-B2 prefix, inverting only its actual previous event unitaries constructs separate supplied root test inputs that realize these flags with unit branch weight; actual code and original selected branch operators give equal B inputs to <4.1e−16, outcome probabilities .966019543 and .033980457, exact gap sin(1.2), and B output trace distance sin(1.2). A no-A→B-access deterministic map with identical local inputs must predict one probability for both. Its worst-case read error is at least sin(1.2)/2=.466019543; the common average effect (equal random mixture of the two old B-local rotations) exactly attains the bound on arbitrary local inputs. This is a hypothetical benchmark, not a newly executed operation. In contrast to the actual-source six-context result these extremal supplied pairs are not original fixture states.

**Premise ledger.** DERIVED — the earlier retained A1 distinction is necessary for *reproducing the model's actual conditional B2 law* on the original fixed B-only interface; original pre-existing source correlations cannot substitute for the specified access there. CONDITIONAL — the exact entire-code compression, entanglement and probability bounds, given the source's original operators and chosen cut. SUPPLIED — all pretime preparation, A/B split, original operations/occurrence and explicit cross-control in T. OPEN — what existing physical relationship enacts cross-access or rules out its non-occurrence. This strengthens the native requirement for an actual relation, not a new physical law or initiation.

[Scope and immutable original-source replay](https://github.com/proteinfoldingengine/WetLabEngine/tree/dd2bfabef8407296a106abc8adddc43ac3920f31/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_cross_access167); scope ff7576ee59258fd63e4ad8533fed7c62ecba2c74; original source 8129e79ee00608b6fc760532eff6360019e5f43a, file fdf5367b11729fc1e2bfccd8d8daa2a0c7209049, baselines 44a87e4cc5bcf531ef7798aadab5d9dbba3482cb,95d0303d617422d74e61ae017f0354233ec9454b. Runner 18daed54977c20d6b72dbbf65498472165d0abb7 and RESULT 12ac690a9206034c6caa70a3859f59bee25927ff; byte-identical replay SHA256 83d392b9deed37ae09cd1f21c0132d40c3186af07bf2d13b61077a6591a1a587. All five original legal schedules, six distinct original source context pairs plus supplied extremal diagnostics, original Git blob hashes verified, NumPy 2.3.5. No independent review or physical observation.


## §168 — The earlier pretime quantum coupling cannot replace the supplied receiver access at its original strength

**Status: exact bounded source-operation restriction, with actual archived state replay; no independent review.** §167 established that the original B receiver cannot reproduce the historical adaptive outcome law from its own full local state alone. This raises a concrete constructive possibility: the original V15.13 source already used a nonlocal preparation operation. Does that existing operation supply the missing contact? Test its actual unchanged matrix rather than hypothesizing a fresh coupling.

The historical V15.13 source uses the generator

    H=.39 Z_A1 Z_B1 + .27 Z_A2 Z_B2 + .17 Y_A1,    U_pre=exp(-i .9 H).

The two terms on A1B1 (including its Y rotation) commute with the A2B2 term. The original source invokes this preparation in initial_state (line 50); pretime_control (line 55) is an audit of that preparation. Its later V15.14/V15.15 event resolver does not invoke this preparation as another event. A new invocation is not earned. Nevertheless the following deliberately hypothetical reuse establishes a quantitative boundary on using the original interaction itself.

### Fixed A2 and B1 flags: no A1 access through the prior interaction

For the original done-context A=(A1,A2), B=(B1,B2) with A2=a and B1=b fixed, restriction of U_pre to that invariant sector is

    exp[-i .9(.39(-1)^b Z_A1 + .17 Y_A1)] ⊗ exp[-i .243(-1)^a Z_B2].

In particular its B2 action depends on matched A2, not on A1. The same B-local unitary applies to both original A1 alternatives, leaving their B input trace distance unchanged. Hence any subsequent common deterministic B-local processor/read obeys §167's original lower bound, even if this preparation unitary were applied again in that sector. The restriction remains a product under repeated uses and compositions preserving fixed A2, B1 and admitting only local intermediate operations; this is not a no-go for arbitrary additional controls. Also, the A1 rotation generally changes its old flag, so this hypothetical reuse is not demonstrated to be legal within the original retained-flag grammar.

### Before A2 is written: even correlated inputs give an exact single-use cap

After realized A1,B1 with A2 not yet written, the fixed B1 removes the A1–B1 coupling from the B marginal, but the A2–B2 interaction remains a controlled Z rotation with angles ±θ, θ=.243. For any full source density operator on the fixed-B1 sector, trace over A1 and denote the positive subnormalized B2 matrices conditioned on A2 values by X_0,X_1. The new B2 marginal is

    R_+ X_0 R_+† + R_- X_1 R_-†,  R_±=exp(∓i θ Z).

For two arbitrary (possibly A2–B2 correlated) diagnostic inputs with the **same complete B2 marginal** ρ, define Δ=X_0−X'_0=−(X_1−X'_1). Since 0≤X_0,X'_0≤ρ and Tr ρ=1, -ρ≤Δ≤ρ implies ||Δ||_1≤1 by projecting onto positive and negative eigenspaces. The output difference is (Ad_R+−Ad_R-)Δ. Its diagonal vanishes and its off-diagonal entry is multiplied by a complex factor of modulus 2|sin(2θ)|. The Hermitian 2×2 Δ satisfies |Δ_01|≤||Δ||_1/2, for instance by duality against the phase-aligned off-diagonal Pauli. Thus

    D(B2_out,B2'_out) ≤ |sin(2θ)| = sin(.486) ≈ .4670928011.

This cap is sharp: take opposite A2 flags with identical B2 |+> in the original B1=0 sector. The diagonal-control phase produces the stated trace distance. This is a supplied diagnostic input, not the historical fixed preparation. The original adaptive law's equal-B-input probability gap in §167 is sin(1.2)≈.9320390860, so any one hypothetical original U_pre reuse followed by a common B-local read must miss at least one of those original read probabilities by [sin(1.2)−sin(.486)]/2≈.2324731424. This is a bound on one original fixed-strength interaction, not all possible interactions, all possible gates or an interaction count theorem. The absence of a repeat caller remains an earlier obstacle.

### Actual archived preparation, all contexts

No diagnostic preparation is needed for this second test. Replay the six distinct original A1-matched context pairs across all five legal schedules exactly as in §167, but counterfactually apply U_pre at the existing pre-B2 point, then permit any common B-local deterministic read. The four fixed-A2 pairs retain their original B trace distances, as proven. In the two contexts where A2 is not yet realized, U_pre actually lowers the accessible B trace distances:

- B1=0: .0566934171 → .0255929102; original adaptive probability gap .5851952339, which would require ≥.2798011619 error in at least one predicted probability.
- B1=1: .0970763687 → .0726245491; original gap .5354372643, requiring ≥.2314063576 error.

All six actual pairs still fail any common B-only deterministic read even after this hypothetical old interaction. These are numerical values from the archived source, not exact symbolic coefficients; the fixed-sector and equal-input inequalities are exact. Thus the native interaction already used for initial preparation is insufficient for the needed access at this point/strength and interface, even if reuse is granted. Its mere existence in the old mathematical model does not supply an actor or authorize another action.

[Original source and frozen scope evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/ae177930f9125b53306cca63105766a5fab22fed/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_pretime_reuse168), scope 0eda1addfe16212d4ebf76823cde4d660a974c74, original pin 8129e79ee00608b6fc760532eff6360019e5f43a with verified V15.15/V15.14/V15.13 blobs; runner 3173bc82010ce959c483652153b5e9110d15e940, result fe92a1eb68b8e096c9ad7607947a91ca5b28cd5a. Byte-identical rerun SHA256 b696dccdc7129cf32cea697f34f9927bc0bde22bc172d0e385fdfefe271d0ddb. Max fixed-sector product residual 1.88e-16; 1,000 ancillary supplied correlated equal-input controls stayed below the analytic cap, maximum .3648016756. Actual source call sites verified by AST. No physical observation or independent review.

**Premise ledger.** INHERITED — original pretime operation and existing legal prepared states; SUPPLIED — its original invocation and counterfactual repeated invocation for this test. DERIVED — after A2,B1 are fixed, its contact cannot give B2 access to the A1 distinction; before A2 is fixed, a single original-strength reuse cannot reproduce the native adaptive gap and reduces both actual B distinguishabilities in the tested original preparation. OPEN — a native receiver-owned contact that delivers the controller without inserting a physical interaction or event trigger. Do not treat this route's failure as a universal impossibility.


## 169. V15.81's original geometry-producing source contains reciprocal retention modes and an exact minimal predictive space

**Scope and connection.** The [archived V15.81 derivation](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source-component-interference/DERIVATION.md) already proved 12 hidden-to-retained directions, 6 local Q/E geometric response directions, and a conditional finite-channel expression; [its original finite-window NO](https://github.com/proteinfoldingengine/WetLabEngine/blob/8129e79ee00608b6fc760532eff6360019e5f43a/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source-component-interference/RESULTS.md) remains NO (case 46, λ=-1, u=.8, improper source-edge polar orientation). The new question is which distinctions must be retained to predict the existing read law, not whether a new detector or source can expose more information. This is a different inherited source from V15.13–15.15; no cross-model replacement or native binding is established.

Let P=ZII, Q=XXI with PQ=-QP, C(X)=(PXQ+QXP)/2 and L_λ=(D_P+D_Q)/2+λC, D_A(X)=AXA-X for Hermitian unitary A. Original source is T_λ(u)=exp(uL_λ), supplied λ∈[-1,1], u≥0 (ordered strength, not physical elapsed time). The operator C is self-adjoint for the Hilbert–Schmidt product. If a Pauli H has commutation signs η_P,η_Q with P,Q, then C(H)=(η_P-η_Q)HPQ/2; same signs give zero, opposite signs give signed Pauli C(H) with C²(H)=H and diagonal L_0(H)=-H. This proves the reciprocal relation wherever the originally retained and hidden sectors are connected. Direct exact signed Pauli multiplication gives these twelve pairs, signs for H=C(F):

| Existing retained F | Signed hidden counterpart H |
|---|---|
| IYX,IYY,IYZ | YZX,YZY,YZZ |
| IZX,IZY,IZZ | -YYX,-YYY,-YYZ |
| XIX,XIY,XIZ | ZXX,ZXY,ZXZ |
| ZIX,ZIY,ZIZ | XXX,XXY,XXZ |

In each block L_λ(F)=-F+λH, L_λ(H)=λF-H. With a=e^(-u)cosh(λu), b=e^(-u)sinh(λu), T(F)=aF+bH and T(H)=bF+aH. Thus the old transfer is reciprocal; no intrinsically directed physical action is derived. The two eigenoperators F±H have attenuation e^[-(1∓λ)u]. For 0<|λ|<1 the two scales arise from the original cross coefficient, with no separate history register. For λ=0 both scales coincide and no hidden transfer occurs; at |λ|=1 one mode is exactly conserved. Example old λ=.5, u=.1: per invocation slow/fast attenuation e^(-.05)=.9512294 and e^(-.15)=.8607080. This is not evidence for a scale-free spectrum, pink noise, or a derived λ. The rates belong to an already-supplied source family.

**Exact meaningful-retention bound.** Let R=span of I and all weight-one and weight-two Pauli observables used by the historical retained description (dimension 1+9+27=37, or 36 independent normalized-state coordinates). Exact connected correlations are functions of these expectations. For each of the twelve pair directions, any one already-specified source application with λ≠0, u>0 yields a nonzero b and T†(F)=aF+bH (self-adjointness). Thus R+T†R contains each H=(T†F-aF)/b. The twelve independent H plus R form K, dimension 49 (48 free coordinates). The remaining fifteen weight-three Pauli directions are XY{X,Y,Z}, XZ{X,Y,Z}, YX{X,Y,Z}, ZY{X,Y,Z}, ZZ{X,Y,Z}; their span N is invariant under L_0,C and all T in this fixed family. Since K=N^⊥ is invariant as well, K is both necessary and sufficient to predict all existing one-/two-body expectation laws after any supplied sequence of these original channels, with varying λ and u allowed and known. When all λ=0 or all u=0, R alone suffices. No new state dimension, independently supplied history register, or geometric target was added.

Necessity concerns arbitrary density states, not merely perturbative symbolic operators. For an original positive reference ρ, two small positive probes ρ±εH/8 have identical present one-/two-body means and hence identical connected correlations. After the source application their F expectations differ by 2εb, while neither one-site marginal changes between the probes. Therefore their actual inherited connected-correlation entry differs by 2εb. The twelve independent axes are recoverable from the original retained law at a supplied future access point; the 15 residual hidden coordinates cannot affect it under any sequence of this family. The old rank-six Q/E differential is a narrower statistic; we have not proven that the 49-dimensional hull is minimal for Q/E alone, nor that every finite output remains in the proper-polar domain. All statements are for fixed original P,Q; changing these operators can change the invisible subspace.

**Not a quantum deletion law.** A predictive quotient for this read interface is not a physical CPTP erasure of the fifteen invisible directions. If a channel on the original three-qubit state preserves all the current one-site Pauli expectations for every input, its unital CP adjoint fixes every one-site Pauli unitary. Each unitary is then in its multiplicative domain by the equality case of the Schwarz inequality, so all their products are fixed, spanning M_8. That channel must be the identity. Thus an actual CPTP compression followed by reconstruction preserving those means cannot be a nonidentity erasure either. Linear prediction (48 free numbers) and complete physical information preservation (63 free numbers) remain distinct, and selective relevance does not establish physical destruction. The distinction addresses the older V131 memory question without assuming noise as a goal.

**Verification.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/a46225a907fddd10a039cb2c6ca5055d5f8baa32/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_reciprocal_retention169/SCOPE.md); [runner](https://github.com/proteinfoldingengine/WetLabEngine/blob/a715c83c26614741d9b3eb2fc69b30894bd964e2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_reciprocal_retention169/run169.py); [result](https://github.com/proteinfoldingengine/WetLabEngine/blob/ac7631e9362dd06b37d15dee271bf9dedad7e2b0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_reciprocal_retention169/RESULT.json). Source replay executes unchanged AST-selected V15.81 cross, generator, weights, channel functions and constants, plus original V15.58 candidate function and original Pauli fixture from the same immutable source. Git blobs checked. This is not a full replay of the historical geometry suite. Independent signed Pauli checker and direct matrix operations agree exactly for generators at all five original coefficients, block residual ≤3.331e-16, closure residual ≤2.776e-17; all original four finite depths, 2,880 candidate/pair/strength/λ probe cases positive (minimum eigenvalue .0383304), exact connected-correlation test passed. 100 secondary mixed sequences of eight known source steps leave the residual 15 invisible. Byte-identical rerun SHA256 96ef180699778ca86e0e0a86d00ba1c6e2fc03504f15e00009e55c483760d405. No physical observation or independent review.

**Supplied premise ledger.** INHERITED — original explicit source family, Pauli read law and historical reference states; DERIVED — reciprocal retention, two original scaling modes and exact 49-dimensional predictive hull vs 64-dimensional total operator space, without added memory. CONDITIONAL — original source is invoked and receiver can read those particular expectations; source selection λ, physical access/invocation and direction are not derived. RULED OUT for the stated universal preservation interface — a nonidentity CPTP pruning that leaves all one-site statistics intact. OPEN — whether this retained predictive distinction can itself require source contact, selection or an internal record access from independently earned informational relations; raw geometry response is not a native physical event. No claim of field novelty.


## 170. Two original geometric readouts distinguish all twelve predictively active hidden directions in the V15.81 reference family

**Question and result.** §169 established that twelve hidden Pauli coordinates can influence the inherited full one-/two-body read law, while fifteen cannot. The old V15.81 geometry calculation itself had rank six at a single eligible output center. Can the existing geometric relationships alone recover all twelve, without substituting the full raw read vector? The answer in this specific frozen source/reference family is yes, conditional on two already-specified source-strength settings and their original geometric rotations being accessible. This does not entail two observations occur, an observer is generated, or physical time.

Use the original P,Q, known λ∈{-1,-.5,.5,1}, same initial reference ρ, and the original finite strengths u=.1,.2. The archived hidden tangent coordinates have HS-normalized weight-three Pauli basis H_k. The one-body output of every hidden tangent is identically zero, and the pair output is b(λ,u) times a signed fixed pair Pauli perturbation on the two original affected edges. Thus, for arbitrary hidden coefficients h, the exact connected-correlation matrix for each edge at a given strength is affine:
C_e(u,h)=C_e(u,0)+b(λ,u)D_e(h).
The fifteen invisible directions are zero in every D_e. Each affected edge has six independent active coordinates, and the source edge has none. In the original positive-polar domain, C_e=O_e S_e with O_e a proper orthogonal rotation and S_e positive definite. Reading O_e only, not S_e or the full C_e, gives the exact linear constraint
skew[O_e^T b D_e(h)] = -skew[O_e^T C_e(u,0)].
There are at most three independent equations per edge. For a single u the two affected edges give at most six constraints on twelve active coordinates, so the other six are unconstrained by this geometry. Indeed, if a hidden direction is in the one-depth skew kernel, O_e^T D_e is symmetric; a sufficiently small perturbation preserves positive definiteness and therefore its exact original polar rotation. This is an actual finite indistinguishability construction, not merely a vanishing derivative.

For two strengths at the same known reference/source, assemble the two original rotation equations. The coefficient operator is the original Q skew map at the observed O_e; the original E rotation derivative is obtained through an invertible Sylvester operator on the skew coordinates, so the rank condition also appears in the original E response. If the stacked 12-column coefficient matrix has rank 12, there is at most one active hidden vector compatible with those two rotations and the same known lower-order reference coordinates. This is exact uniqueness on that fixed-reference affine hidden family within the valid domain, not merely near the reference. It does not claim all possible unknown lower-order states are identified; the fifteen invisible coordinates remain free. The full-rank premise is a numerical result for the archived fixtures, not a proven universal property or interval-certified exact-rank claim.

**Source replay.** All 12 original candidate states × 4 nonzero original λ settings (48 cases) give rank 6 at .1 and rank 12 already when stacked at .2; all three old relative rank thresholds agree for both Q and E. Both affected edges go from rank3 to rank6. Across every eligible depth the cumulative rank remains12. λ=0 gives rank0 at all 12 references, all depths. Artificially holding the geometric center fixed gives rank6 at every nonzero λ after stacking all available depths, verifying that the additional distinctions arise from the original source-dependent change in the geometric center, not simply multiplying the same read by a different factor. Preserve the historical finite-window NO, case46 λ=-1,u=.8 source edge improper orientation; it is not used to repair or select a read. Minimum first-two-depth smallest-to-largest singular ratios: Q 1.36948e-6, E 7.67554e-7. This can be ill-conditioned even though the numerical rank clears the old 1e-9 threshold.

**Secondary finite checks.** One actual hidden probe from each of the 48 original rank-six kernels was changed by HS norm 1e-4, with positivity. First geometry rotation gap at most 1.67e-15; second original rotation gap at least 1.97e-7. Thus the second read can actually separate finite alternatives that the first cannot. In 240 secondary probes (five small arbitrary 27-coordinate perturbations per nonzero λ/reference), solve the exact linear polar equations using just the two actual rotations, the originally known reference, and the original known channel. All recover the twelve active HS-normalized coefficients to max error 9.13e-11, with residual 2.20e-15, despite independent variations of the fifteen silent coordinates. Max observed inverse condition number 1.055e6; no robust noise-tolerant experimental detection is inferred. The equations only use the inherited rotation O at the specified strengths; the raw pair baseline is computed from the known original reference, not supplied from an additional output read.

**Verification scope.** [Frozen test contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/424eb3adae207f92dbb362d3c8783c1471f26217/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_retention170/SCOPE.md), [replay runner](https://github.com/proteinfoldingengine/WetLabEngine/blob/db3fbf74f696f272167ef98af2dd4e36434861bd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_retention170/run170.py), [ranks, spectra, finite inversions](https://github.com/proteinfoldingengine/WetLabEngine/blob/717d98287bfc1792397084017ca43de33c2bd59a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_retention170/SUMMARY.json). Exact Git blob verification of nine archived source files, AST-selected original V15.81 source and domain, V15.58 candidate, V15.70 basis, V15.71 correlation and positive polar, V15.73 skew coordinates, V15.74 geometry derivative, V15.75 observable ordering, V15.77 extract, and archived fixture. Not full original CI/geometry suite. Independent direct skew equation residual ≤4.66e-16; Sylvester residual ≤5.23e-15; invisible residual ≤2.33e-15. Independent actual rotation central difference error 4.39e-5 at original 1e-4 and 1.10e-5 at half step (quadratic convergence); minimum actual probe eigenvalue .0418282. Full deterministic JSON regenerated byte-identically, SHA256 a4b7e96d12d716a461c0d3b53032058859df1ef43bf8d32fb69708b6a62c8d13. Committed summary retains all ranks, first-two and final stack spectra, original exclusion, and every finite inversion/witness, with full JSON reproducible from runner. No independent review.

**Premise ledger.** INHERITED — fixed physical source law, original strength settings, geometry maps and positive-domain rule. DERIVED — one original geometry read structurally leaves active alternatives; two existing settings numerically separate all twelve of the source's predictively active hidden coordinates, with an exact conditional finite inversion formula and remaining silent fifteen. CONDITIONAL — known lower-order reference and λ, access to both rotations, supplied channel use and compatible preparation; practical distinguishability depends on precision. OPEN — whether the information structure itself makes those two comparisons accessible or necessary without prescribing a read history, source application, physical event or new observer. No claim of field novelty, no physical first-actor result.


## 171. V15.81 geometry-only access has an exact reference ambiguity: unknown raw hidden information is not identifiable from arbitrarily many original rotations

**Why test this?** §170's exact inverse uses the known original lower-order reference and known source. We now ask whether that reference could simply be omitted. The original source itself provides a counterexample to unconditional raw-information recovery; the positive result of §170 for a fixed reference remains correct.

**Exact source-relative family of alternatives.** Original P=ZII,Q=XXI act only on qubits 0,1. All original unitary jumps, hence the entire V15.81 T_λ(u) family, act on 0,1 and identity on the spectator qubit 2. Construct different candidate *initial density states* (not a claim that the system invokes a new map) using the legitimate affine spectator channel
D_(r,τ)(X)=r X+(1-r)Tr(X)τ, 0<r≤1, τ any qubit density.
The joint alternative is ρ'=rρ+(1-r)ρ_01⊗τ. Because the original source acts exclusively on 0,1, it commutes exactly with id_01⊗D_(r,τ), through any sequence of the original channels at arbitrary known λ,u. This statement follows from tensor-factor locality; no source change or new physical event is being derived.

Write m_q for local Bloch vectors, S_ab for raw first-two-body expectations, and C_e for the original connected-correlation matrices. At any original output, m'_2=r m_2+(1-r)t, where t is τ's Bloch vector. For i=0,1, E'[σ_iσ_2]=r E[σ_iσ_2]+(1-r)m_i t^T (transpose for the oriented reverse edge); m_i'=m_i. Subtract the connected product m'_im'_2 and obtain C'_(i,2)=r C_(i,2); C'_(0,1)=C_(0,1). The entire original polar rotation geometry is therefore *identical* for all such alternative states at all original depths whenever both outputs stay in the proper-polar domain. For r>0, O(rC)=O(C) exactly, with singular values scaling by r. At fixed r, changing τ even leaves **all connected pair tensors themselves** identical, not just their rotations. The historical domain includes its fixed singular value threshold; a scale so small it leaves that domain is not claimed admissible.

**Observable ambiguity of the hidden distinctions.** For any raw weight-three moment W_ab,c=E[σ_a⊗σ_b⊗σ_c], the alternative state satisfies
W'_ab,c = r W_ab,c + (1-r) S_ab t_c.
All twelve active directions of §169–170 have nonidentity Pauli on the spectator (ab∈{XX,YY,YZ,ZX}). Hence r can rescale their magnitude and t can also change their relative raw direction while the geometry is unchanged. The centered block covariance V_ab,c=W_ab,c-S_ab m_{2,c} instead transforms exactly as V'=rV, independent of τ. This is a distinction between raw and centered information, not a proposed fundamental principle. The normalized centered block, where nonzero, is invariant under this particular ambiguity; no proof that geometric rotations uniquely determine it.

In fact the geometry-only family has a local four-dimensional ambiguity in raw active information whenever the original active matrix W is not in the three-dimensional subspace {S t^T}. In the interior 0<r<1, |t|<1, the raw output variation is generated by four independent columns vec(W), vec(S e_c^T) (c=1,2,3); the invertible parameter change w=(1-r)t makes this explicit. This condition numerically holds at all twelve original reference probes below. A single nonzero spectator-edge correlation norm relative to a known baseline fixes r *within this family*, but cannot fix t, and thus cannot alone calibrate the raw hidden vector. If baseline is known, the spectator Bloch vector supplies the three additional components resolving t at r<1. This is a calibration bound for the particular four-dimensional family; it doesn't establish those readouts suffice for every possible unknown baseline.

**Verification.** Using the same nine archive blobs and AST-selected original functions as §170, test twelve original reference centers plus a fixed HS-norm 1e-4 perturbation in the original hidden basis; all 5 original λ, 4 original strengths, r=.5,.75,1, τ=I/2 or one of six ± single-Pauli pure states. Construct 5,040 alternate comparisons, all density states positive, minimum eigenvalue .0227018; 5,019 valid common-domain comparisons, the only 21 exclusions are the same original case46 λ=-1,u=.8 improper-polar exit replicated over r and τ. Maximum actual commutation discrepancy 8.33e-17, connected scaling discrepancy 2.09e-16, rotation discrepancy 2.86e-15, same-r alternate τ connected tensor discrepancy 2.23e-16. Raw hidden and centered formulas agree within 6.48e-17; norm ratio error 3.34e-16. The twelve active hidden vectors for ±X spectator alternatives (same r) differ in raw Euclidean norm .0591681–.2454191 across 24 cases and their angles are 179.501–179.919 degrees. These are alternative diagnostic preparations, not generated events. Even nearly opposite raw hidden directions have identical inherited geometry. Four-column orbit rank4 across all twelve probes, minimum smallest singular value 8.9886e-5. [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/5a2fdbe9dd38fa17ffd249600d985fb02a3dedc4/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_reference171/SCOPE.md), [runner](https://github.com/proteinfoldingengine/WetLabEngine/blob/dbec7291b7bd4f616130e0a45d90bba1e842d5bd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_reference171/run171.py), [result](https://github.com/proteinfoldingengine/WetLabEngine/blob/286a804705c2e88c654b9a32077789bbe0a736ad/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_geometry_reference171/RESULT.json). Git blob hashes of archive files checked, byte-identical repeat SHA256 f0878d822a008aaa18d32c93daeba12735eb4ef86e1479309dde9e32dc805c2a. Exact identities analytically established; numeric application to original fixtures. Not the full archived test suite or an external review.

**Premise ledger.** INHERITED — original source's spectator factor, original connected geometry and read law. DERIVED — a structural exact family of indistinguishable rotations and connected correlations, with four independent raw-hidden ambiguity directions in the tested reference probes. RULED OUT — unconditional recovery of the twelve raw active hidden coordinates from rotations alone for unknown reference; even arbitrary numbers of original rotation reads cannot eliminate this family. CONDITIONAL — §170 recovery with known lower-order reference, source and read access remains valid. OPEN — can existing informational relationships internally fix the missing reference or supply an invariant centered relation that is sufficient for a genuine physical consequence? No new observer or clock, no physical first-actor solution, no field-novelty assertion.


## 172. Original geometric rotations can recover a centered relative informational object without the known lower-order reference, but not its absolute scale

**Question.** §170 reconstructed twelve raw hidden coordinates using a known original lower-order reference. §171 proved that original geometry alone cannot determine those raw coordinates without that reference: spectator displacement and scale create exact indistinguishable families. Can the inherited geometry instead recover the relative structure of *centered* information, without any lower-order state given to the inversion? The following is constructive for the original read law, with the source and settings still specified.

Let A_c=Tr_2[(I_01 ⊗ σ_c)ρ]−m_(2,c)ρ_01, for spectator c∈{X,Y,Z}. These are traceless Hermitian operators on AB=(0,1); their AB Pauli coefficients are centered covariances E[B⊗σ_c]−E[B]E[σ_c], not raw hidden moments. Because the source acts only on AB and preserves trace, A_c(u)=T_AB,λ(u)(A_c) exactly. No spectator Bloch vector or lower-order reference is necessary to formulate this linear evolution of the unknown centered object.

Using the original P=ZII and Q=XXI from V15.81, the two affected edge-local observable orbits are disjoint. Put α=e^(-u)cosh(λu), β=e^(-u)sinh(λu). In each orbit, x is a 5×3 real matrix of centered AB coefficients (row labels below, column spectator X,Y,Z); there are fifteen unknown coordinates per edge.

- Edge (1,2): AB rows (IX,IY,IZ,YZ,YY). Its connected matrix is B_1(u)x_1, with rows B_1=(1,0,0,0,0); (0,α,0,β,0); (0,0,α,0,-β).
- Edge (2,0): AB rows (XI,YI,ZI,ZX,XX). Its oriented connected matrix is [B_2(u)x_2]^T, with rows B_2=(α,0,0,β,0); (0,e^(-2u),0,0,0); (0,0,α,0,β).

This is the adjoint source action on the existing local AB read operators plus their inherited hidden partners; no new operation or observable is inserted. The third edge (0,1) does not depend on A_c. The six hidden coordinates in each 15-coordinate vector are exactly the centered counterparts of that edge's six accessible raw hidden directions in §169, not an enlargement of the Hilbert space. These matrices follow from the Pauli commutation signs; direct original channel projection independently agrees.

**Homogeneous geometric inverse.** If the only read value supplied is the original proper polar rotation O_e(u), a compatible centered vector obeys
skew[O_e(u)^T C_e(u,x_e)]=0.
For each strength, this is three homogeneous linear equations in the fifteen unknown coordinates. It does not use the true lower-order reference, spectator Bloch vector, or any raw covariance amplitude as an input. Stack the three equations from each originally available rotation. At most rank12 is possible with four settings; at least five settings are required to get rank14. If rank14 is attained, the compatible subspace is a single line. Positive definiteness of the polar factor fixes its sign (a negative multiple is inadmissible with the same rotation); normalization of the coefficient vector gives its **positive projective direction**, a centered relative informational object. The formula is exact conditional on the rank and original domain. It does not depend upon choosing a favorable observed amplitude. The relative coefficients are reconstructible even though raw hidden moments and absolute scale are not.

**Results at the original settings.** Replay the original twelve V15.58 reference candidates and the same twelve candidates with the deterministic small 1e-4 HS-norm hidden probe of §171; five original λ, both affected edges; existing initial geometry u=0 followed by .1,.2,.4,.8. Rank sequences for nonzero λ with all five valid settings are 3,6,9,12 and 14 at the finer two historical thresholds in all 188 complete nonzero-λ edge/reference/probe cases. At all three old thresholds (1e-9,1e-10,1e-11 of leading singular value), 182 of those 188 reach rank14. The six threshold-sensitive cases are [13,14,14], not claimed robust. SVD direction recovery, with sign fixed by proper polar positivity rather than true vector, has max normalized Euclidean error 5.74e-8 in the 182 stable cases and 2.19e-6 including the precision-sensitive cases. Minimum retained-to-leading singular ratio among stable cases 5.03e-9. The original case46 λ=-1,u=.8 improper source-edge orientation is preserved for the original and probe states: four incomplete nonzero-λ edge cases have four valid reads and rank12 only. λ=0 has six structurally invisible hidden coordinates per edge; the remaining nine current covariance coordinates give rank8 after three original settings in all 48 zero-λ edge tests, leaving their positive scale and the hidden directions unresolved. This is the appropriate control, not rank0: we now infer unknown local covariance as well as hidden covariance, whereas §170 held local covariance fixed.

**Exact independent-scale limitation.** Fix a strictly positive initial density matrix, its AB and spectator marginals, and its other Pauli coefficients. The disjoint edge subspaces above permit a small change in just one centered x_e, x_e→r_e x_e, by adding (r_e−1)/8 times its real coefficient-weighted sum of joint AB⊗σ_c Pauli strings. The marginals do not change, so centered and raw variations coincide. For r_e sufficiently close to1, positivity and original polar domain persist. Since the orbit is disjoint, the other affected edge and source edge remain unchanged for every original source application, and C_e scales by r_e. This is an alternative valid preparation, not a new source action. Thus even the relative scale *between* the two recovered normalized edge objects is not supplied by rotations alone. More rotations of this same source cannot remove either structural scale ambiguity. The 240 positive independently scaled (r_e=.9) state witnesses in the original cases verify this at every eligible original setting: rotation error ≤1.39e-15 and original correlations changed only on the specified edge. For the 52 cases lacking rank14 (48 zero-λ and four incomplete), positive alternative states constructed from additional homogeneous-kernel directions orthogonal to the true x preserve observed rotations within 1.45e-15 at the finite tested settings. The exact existence here follows from the structural zero-λ null directions or the fewer-than-five-setting row bound plus positivity; no threshold-sensitive rank13 case is represented as an exact extra null direction.

**Evidence and limitations.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/d872c058f00dbe520905b1635b1a7d3777a3681c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_centered_geometry172/SCOPE.md), [runner](https://github.com/proteinfoldingengine/WetLabEngine/blob/cc960a55649ee6a1abd6a0444fe671e63cc45373/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_centered_geometry172/run172.py), [summary](https://github.com/proteinfoldingengine/WetLabEngine/blob/861ea87bffe7a62904ab5a0cc26d8d54a1cfa6e5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_centered_geometry172/SUMMARY.json). Replay uses original AST-selected channel, candidate state, correlation and proper-polar read, with same nine archived source hashes as §§170–171. Original matrix projection residual ≤3.34e-16, disjoint-orbit reconstruction ≤2.23e-16, actual centered law ≤1.05e-16, homogeneous equation residual ≤1.07e-15. The first computation hit an overly stringent numerical null-reconstruction assertion at precision-sensitive case50; the recorded rerun keeps all original rank thresholds and reports recovered errors and nonrobust cases rather than relaxing the rank criterion or dropping cases. Minimum scale-probe eigenvalue .0403293. Full JSON SHA256 01ead2f7ec0bfa97834c5499d8099275aa8a9122cec8b3de5cfb9bc7403faa73 reproduced byte-identically; committed summary retains all prefix ranks, final spectra and all witnesses. Exact mathematical identities and inverse condition, numerical ranks for historical fixtures only, not an interval proof, no noisy detection claim and no independent review.

**Premise ledger.** INHERITED — original source family and original five geometric read configurations. DERIVED — a closed centered information object evolves natively; its positive projective direction can be recovered from original rotations without a supplied lower-order state in the stated full-rank cases; edges have separate scale ambiguities exactly. RULED OUT — unique absolute centered magnitudes or inter-edge normalization from this geometry interface alone. CONDITIONAL — the original source and strengths are known, and the observed rotations are supplied as accessible at the same source/reference family. OPEN — whether existing information fixes source selection, provides a scale-free consequential read without prescribed observation access, or necessitates the comparisons themselves. No physical invocation, first actor, clock or new-field novelty claim.
