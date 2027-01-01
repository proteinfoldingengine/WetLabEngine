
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
