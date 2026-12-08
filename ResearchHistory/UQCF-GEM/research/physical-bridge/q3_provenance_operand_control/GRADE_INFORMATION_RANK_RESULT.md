# How much source information must the receiver acquire? A sharp P1 reader and compatibility-rank theorem

**Date:** 2026-12-06 America/Phoenix. **Status:** AUTHOR-SIDE conditional all-m theorem. [GRADE_INFORMATION_RANK_CONTRACT.md](GRADE_INFORMATION_RANK_CONTRACT.md) was preregistered **before** the new [grade_information_rank_verify.py](grade_information_rank_verify.py) source; exact original-code GitHub CI must be independently inspected before this numerical extension is labeled PASS. The actual q3 live P1 compatible-receipt theorem and progressively opening fiber were already independently AI-reviewed and accepted in [LIVE_GRADED_RECEIPT_REVIEW.md](LIVE_GRADED_RECEIPT_REVIEW.md), run 47672384866. This generalization has now been independently AI-reviewed and **ACCEPTED**, with explicit scope limitations, in [run 47675044067](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47675044067); reviewer request/response and exact science were independently audited in [GRADE_INFORMATION_RANK_REVIEW.md](GRADE_INFORMATION_RANK_REVIEW.md). This is not human peer review. `native_bridge=NOT_DERIVED`, physical/quantum/geometry result **not claimed**.

## 1. A genuine question upstream of role-to-grade ownership

PR #230 has now shown, on the unchanged original q3 support-copy path, that the **P1 compatible receiver grade is uniquely constrained** at the real first and second additions **if** the initial donor grade is included in the compatible graded cover. Yet the q3 membership normalizer receives no P1 grade operand and never calls the existing v16.23 grade reader. The source fraction `a` is absent from the original receiving role's prior grade `e5`, and the later source-overlap constraints disappear before the existing worker learns them.

The first new question is not merely whether a single compatible receiver record exists. It is how much *source amount information* must be available to identify it, and what the actual boolean accept/refuse diagnostic can and cannot communicate.

## 2. Theorem E — the existing first-receipt grade-compatibility probe is an equality oracle

On the original stock A q3 first recipient membership gain at frame20, externally prepare `g_a = a e6 + (1-a)e8` with 0<=a<=1. Fix every graded role except role1 to its exact archived v16.23 projection of `g_a`, and propose a role1 grade `R_b=b e6+(1-b)e5` preserving its old receiver marginal e5. The original archive's grade reader `glue_many(..., positive=True)` yields:

    ACCEPTS exactly when b=a;
    otherwise REFUSES with "incompatible overlap sources".

**Proof.** At frame20 both the donor role3 and receiving role1 hold retained leaf6. The rooted subtree sum of the donor grade at leaf6 is a, while the receiver's proposed rooted sum is b. Under P1 compatibility, all common retained-subtree sums must agree. Equality at site6 is therefore **necessary**: b=a. If b=a, the proposed receiver record is precisely the pushforward of the common `g_a` to its actual view; every other role already holds a compatible P1 projection by construction, so `glue_many` accepts and reconstructs g_a. The graded checker compares equality and reports the same source-mismatch error for every nonmatching b. QED.

**Sharp finite query consequence, restricted to this *query grammar*.** Suppose a is one of N declared exact candidate values, the tester can submit **one full candidate b per call**, and on a refusal learns only that a≠b, with no threshold/sign/continuous source read. Any deterministic strategy has a worst-case sequence of at least N−1 refusals before it identifies a by elimination, and N−1 calls suffice. On the preregistered quarter-grid of five a-values the exact worst-case is **four queries**. Although an **arbitrary** binary partition oracle could in principle identify one of five possibilities in ceil(log2 5)=3 queries, the unchanged original P1 reader's specific candidate-equality mode cannot produce those partitions. With continuous a∈[0,1], no finite number of such exact guess-and-equality calls is universally sufficient to identify a: adversarially choose a real number outside the finite set of guesses made on the all-refusal branch.

This is a theorem about a **supplied external query to the inherited reader**. There is **no original q3 call to that reader at all**, and no claim that a quantum measurement would obey this classical equality grammar.

## 3. Theorem F — generalized m-leaf donor release and compatibility-simplex dimension

Let a star have a **declared** parent site0 and m child leaves1,...,m. The source is a nonnegative unit `g_a=sum_{i=1}^m a_i e_i`, `a_i>=0,sum a_i=1`. The receiver retains the entire star, while the donor retains only parent0 and m−j of the leaves, having released j specific leaves under the exact original P1 `push` retraction. All other sites and unrelated roles are absent from this explicitly analytical **two-view** cover.

A candidate receiver grade is

    R_b = (1−sum_i b_i)e0 + sum_i b_i e_i,
         b_i>=0, sum_i b_i<=1.

The **original v16.23 grade reader** accepts the donor's true P1 projection and R_b exactly when

    b_i=a_i on every STILL RETAINED donor leaf i.

No other constraint distinguishes how the original mass from the j released leaves is divided among those j child coordinates and the common parent: their sum is fixed as

    R = sum_{released i} a_i.

Thus the fiber of compatible receiver records is affinely equivalent to the nonnegative simplex

    {(b_1,...,b_j,r): b_t>=0,r>=0,
                           sum_t b_t+r=R}.

For R>0 it has affine dimension **j**; if R=0 or j=0 it is a point. This is the exact classical source-rank reduction induced by the shrinking donor/receiver overlap in this analytical family.

**Proof.** P1 ancestor retraction preserves each retained leaf's rooted-subtree source amount and sums all released amounts at parent0. The original gluing compatibility requires equality at every shared retained leaf, fixing all `b_i=a_i` where the donor still holds i. Equality at the shared parent then follows from both total grades equaling one and imposes only the residual mass R across the released children and parent. Every candidate obeying these constraints is nonnegative, has the same old common marginal and glues to its own full receiver grade; no additional shared coordinate exists. QED.

### Discrete exact candidate count

On a 1/q rational grid, let L=qR be an integer. There are j released-leaf candidate coordinates and one parent residual, i.e. j+1 nonnegative integers summing to L. Therefore the count of compatible candidate grades is exactly

    C(L+j,j).

At j=m all donor children are released, so every nonnegative unit allocation among the m leaves and parent is currently compatible: `C(q+m,m)` candidates, independent of which original `g_a` was prepared. At j=0 the compatible receiver grade is unique. The already verified original q3 two-leaf frame21→23 progression (singleton → segment → triangle) is precisely the **m=2** case.

### Quantified information bound (not a physical channel)

The a-vector with unit total has m−1 independent real degrees of freedom. The receiver's initial grade e0 reveals none of these distinctions. To reconstruct an **arbitrary original** a exactly, some permitted communication/record mechanism must preserve enough information to distinguish these source vectors. A discrete 1/q-grid contains `C(q+m−1,m−1)` distinct sources, requiring at least `ceil(log2 C(q+m−1,m−1))` bits in any uniquely identifying code **if** a discrete message model is assumed. For q=4 this is 3, 4 and 6 bits for m=2,3,4 respectively; no *stock actual bit-carrying message* has been derived or claimed.

This bound does not mean a receiver must receive m−1 named independent real registers; that depends on the allowed coding, measurement and exact arithmetic model. It states an information distinguishability obligation, not a mechanism.

## 4. Prospective source-pinned numerical tests

[grade_information_rank_verify.py](grade_information_rank_verify.py) was written after the registration. It:
- Reproduces the **original** q3 A/B accepted replay, original independent verifier and first live P1 receipt; enumerates all **25** true-source/candidate matches for a,b∈{0,1/4,1/2,3/4,1}, including exact rejection strings and successful reconstructed global grades; independently explores **all 120 candidate query orders** and checks each has minimum worst-case four calls under exact equality tests.
- On analytical star carriers with m=2,3,4, enumerates EVERY nonnegative quarter-grid source of total1 (5,15,35) and EVERY receiver candidate (15,35,70), at EVERY donor-release stage j=0..m. This makes **225 + 2,100 + 12,250 = 14,575** archived original v16.23 reader calls, checking the exact accepted fiber and reconstructed compatible grade for every cell.
- Checks covariance under a nontrivial sibling exchange, independent exact stars-and-bars predictions, all source compositions, and the positive-versus-signed reader control (a negative-grade dipole must be refused under `positive=True`).
- All grades and new two-view star preparations are **analytical controls**; only the first 25 queries concern an actual q3 physical-row mask state. No new worker or receiver-grade read was installed, no source/origin grade is passed to the actual stock q3 `normalize`.

**All prospective exact checks PASSED** in GitHub Actions run 47674716806. The original artifact and embedded JSON were read back and hashed independently in [GRADE_INFORMATION_RANK_CI_READBACK.md](GRADE_INFORMATION_RANK_CI_READBACK.md). Any future challenge must address the named observation grammar and star-family assumptions, not infer a physical transfer from its successful classical mathematics.

## 5. Relevance to Genesis Pin

The new target is now more precise than a bare "source-to-receiver handoff". To turn a source-specific mathematical P1 lift into an **earned native operation**, the system needs a receiver-accessible record or measurement with enough discriminating capacity **and the actual native action must consume it**. The existing `glue_many` can validate a guessed grade, but even an external yes/no equality probe does not supply a generic continuous original grade in one call; the stock q3 worker never performs that probe.

The classical mathematical results are not a quantum no-cloning theorem, evidence of entanglement, or a physical law of pre-time geometry. The parent-star and deletion order in the generalization are deliberately supplied; no self-launching information event, endogenous source/destination or emergence of space is inferred.

**Disposition:** conditional mathematical theorem; original-source finite CI PASSED, independent Gemini scientific review **ACCEPTED**, raw source/request/response and ZIP evidence audit PASSED. [GRADE_INFORMATION_RANK_REVIEW.md](GRADE_INFORMATION_RANK_REVIEW.md) is the exact reviewed scope. The physical Genesis Pin source-to-native-consumer bridge is still `NOT_DERIVED`. Draft PR #230 remains unmerged.
