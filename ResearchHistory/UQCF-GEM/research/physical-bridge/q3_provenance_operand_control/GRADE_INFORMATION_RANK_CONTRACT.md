# Prospective quantitative provenance-access rank and grade-reader query bound

**Date:** 2026-12-06 America/Phoenix. Existing verified parent: PR #230 [LIVE_GRADED_RECEIPT_REVIEW.md](LIVE_GRADED_RECEIPT_REVIEW.md), accepted archived q3 support frames 19–23; additional agent work in PR #228 on P1 edited-chart identity W3 and live-grade repair is related but does not test the quantified source-channel claim below. **PREEXECUTION**: freeze this protocol before writing or running the new verifier.

## Questions

1. When a receiver has only the parent-grade e5 and gains live site6 as in the **actual unchanged q3 frame19→20 edit**, and the archived v16.23 joint P1 reader can only be queried with a fully specified candidate receiver grade, what kind of information does its ACCEPT/REFUSE outcome reveal about the continuous original split `g_a=a e6+(1-a)e8`? Does one refusal encode a numeric amount or merely reject one candidate?
2. For a parent with m distinct leaf-sites, a common nonnegative unit source `g=sum_i a_i e_i` with `a_i>=0,sum a_i=1`, and a receiver view containing all m leaves while a donor view has released j of them using the **original** P1 retraction: what is the *dimension and exact count* of receiver candidate grades compatible with the current donor record? This is a deliberately prepared **analytical two-view star**, not an original v16.53 automatic caller or a physical network.
3. Do the two results yield a sharp typed lower bound on the missing sender→receiver source information at the real first q3 receipt, **without** supplying any new read/transfer rule?

## Registered mathematical predictions

### E: Actual q3 first-gain equality oracle

Fix the original real q3 A frame20 membership masks, keeping every role grade except role1 equal to the true original `v16.23` P1 projection of `g_a`, with a among exact quarter units `Q={0,1/4,1/2,3/4,1}`. Let candidate role1 grade `R_b=b e6+(1-b)e5`, same old receiver marginal e5. Invoke original archived `glue_many(...,positive=True)` externally with this candidate. Expect

    accepted(a,b) <=> (a=b),

and **every negative query returns identical stock `ValueError('incompatible overlap sources')`**. The 5×5 original-P1 readout matrix is identity (5 accepts, 20 refusals). A query of this form can only eliminate ONE candidate after refusal; with five possibilities and no extra prior, any deterministic exact strategy requires **at least four candidate queries in the worst case**, and four suffice by elimination. With an arbitrary real a∈[0,1] and exact equality-only probes, no *finite*, predetermined-or-adaptive query strategy always identifies a unless it has some other numerical source datum; finite queries cover only finitely many candidate guesses. This is a **lower bound for this exact equality-oracle interface**, NOT a general lower bound on all physically imaginable binary measurements. Even ordinary binary decision queries that partition source fractions could do better (ceil(log2 5)=3 for five equiprobable sources); the original `glue_many` equality-probe semantics must not be conflated with a threshold/bisection oracle.

### F: General star-parent P1 compatibility-fiber rank

Prepare the finite rooted star with parent0 and m leaves1..m; donor retained view initially all vertices, receiver retained view all vertices. Grade source `g_a=sum_{i=1}^m a_i e_i`, a_i>=0, sum=1. At stage j=0,...,m, the donor retained view has removed **exactly j** leaves, e.g. the highest-index j leaves, while receiver still retains all leaves. Donor grade equals the exact original inherited `push` of g to its current view; receiver candidate grade `R_b=sum_i b_i e_i+(1-sum b_i)e0`, b_i>=0, sum b_i<=1. Use unchanged `v16.23 glue_many` on **two actual declared graded views**, treating this star as analytic and supplying the reader invocation.

Expect exact acceptance iff

    b_i=a_i for every leaf i that the donor STILL retains.

No additional constraints on the j released-leaf b_i except b_i>=0 and sum_released b_i<=sum_released a_i; the remainder stays at parent0. The candidate polytope is a j-dimensional simplex for released original mass >0 (a point if mass=0, or if j=0). Over 1/q rational source/candidate grids and `L=q*sum_released a_i` an integer, the exact accepted count is

    C(L+j,j)

by stars-and-bars (j released-leaf candidate coordinates plus parent residual). At j=0 count1. At j=m, C(q+m,m) candidates, independent of source preparation, including genuine original g. For m=2, q=4 this recovers reviewed q3 fiber counts 1→segment→triangle.

### R: Relabeling and absent native input

For every m in {2,3,4}, q=4, every nonnegative 1/4-grid source of total1 (5,15,35 compositions) and every donor stage j, test **all** grade candidates (15,35,70 respectively), using exact archived original v16.23 `glue_many` and `push`, and verify every full reconstructed joint grade and every rejected candidate. Test permutation covariance under exchanging two sibling site labels, and a signed-dipole control if the original positive reader refuses as expected. The audit must explicitly identify grades as **external controlled preparations**, not `q3.normalize` input. The star topology and selected deletion order are SUPPLIED (analytic control), not generated geometry.

For E, re-run original q3 stock A path and original independent verifier from immutable original blobs. The only new computed data are P1 grade oracle responses; no additional native q3 receiver algorithm is installed. No physical quantum no-cloning, quantum state transfer, emergence of a physical clock, endogenous target, or spacetime claim.

## Falsifiers, scope, publication

- Any accepted wrong source amount or rejected matching candidate in the real q3 frame20 falsifies E.
- For a general star, any disagreement between archived `glue_many` and the exact retained-leaf constraint or stars-and-bars count falsifies F.
- Any original q3 grade argument/read found in pinned `normalize/clear_role` falsifies the scoped source-blindness premise and must be reported rather than hidden.
- A reviewer identifying a query with a different measurement grammar that *actually occurs in stock* may invalidate the **claim of equality-only access**; otherwise don't generalize E to all possible physical measurements.
- Freeze before implementation; record ALL source blob identities, original verifier, exact JSON output, CI failure corrections and independent review requests. Keep PR #230 DRAFT and `native_bridge=NOT_DERIVED`.

**Status:** preregistration only. No experiment from this new contract has run.
