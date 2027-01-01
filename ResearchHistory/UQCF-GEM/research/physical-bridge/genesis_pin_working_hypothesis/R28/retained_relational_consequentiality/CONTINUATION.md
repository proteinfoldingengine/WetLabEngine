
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
