# The q3 A18→19 original-grade gap has exactly two missing additive leaf coordinates

**Date:** 2026-12-06 America/Phoenix. **Status:** scoped author mathematical theorem, original stock-worker/source-pinned CI **PASSED** in [run 47688789315](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47688789315). The downloaded original output ZIP and exact JSON source/test receipts were independently SHA-256 checked in [LEAF_CUSTODY_RANK_CI_READBACK.md](LEAF_CUSTODY_RANK_CI_READBACK.md). [LEAF_CUSTODY_RANK_CONTRACT.md](LEAF_CUSTODY_RANK_CONTRACT.md) was committed BEFORE [leaf_custody_rank_verify.py](leaf_custody_rank_verify.py). The numeric original-code verdict is PASS. An independent whole-argument Gemini AI reviewer has now **ACCEPTED** the correctly scoped mathematical claim. Both external review and raw artifact audit passed in [run 47689189159](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47689189159); independent reviewer conclusions and exact raw source digests are in [LEAF_CUSTODY_RANK_REVIEW.md](LEAF_CUSTODY_RANK_REVIEW.md). This is not human peer review or physical validation. PR #230 DRAFT/UNMERGED; native grade bridge NOT_DERIVED.

## Exact scientific question

Original v16.53 q3 A path supports source leaves 6 and 8 at A5 role0 and later A24 role1. Previously independently reviewed original W1/W2 analysis found exactly one unprotected transition at A18→19: original support mask `881→865`, deletion of unrelated exterior site4. Original grade constraints are:

- **W1:** a role whose entire binary support mask is unchanged across a primitive step retains its complete grade.
- **W2:** at each current frame, grade-bearing retained role views are compatible under the actual P1 overlap projections.

W1/W2 do not identify grades of an edited sole holder through that step; strictly positive grade-jump countermodels are admitted. Grok Qv67 found that *supplying* the complete P1 edited-chart restriction **W3** would close the gap. The independently reviewed PR230 index-free multiset theorem identifies the *changed support type* `881→865` from the paired unordered frames but does not attach original grade.

Question: how many **independent additive scalar constraints** are minimally needed beyond W1/W2 to protect the pair's amounts? Is W3 (a full chart-grade equality) stronger than necessary as an additional *axiom set* for this one actual edit?

## Theorem 1: the unconstrained leaf-custody space has rank two

Let `x_{t,j,v}` be the P1 grade at retained **terminal** leaf v∈{6,8} in role j at actual path frame t. Because a terminal leaf's rooted subtree sum is its grade, original W2 equates `x_{t,j,v}` across roles holding that leaf in the same frame. W1 equates x across consecutive frames whenever the entire holding chart has not changed.

For each fixed v form a finite equality graph whose vertices are the actual instances `(t,j,v)` with v held, and whose edges are exactly W1 or W2 identifications. In original A the initial x at `(5,0,v)` and terminal x at `(24,1,v)` lie in **different connected components** for each v. Every transition within the interval has an unchanged chart co-holder except **A18→19**, when the sole leaf6/8 holder is the edited original role3. The analogous N source→receiver segment has a single N19→20 gap. Original B has no gap: W1/W2 already connect its leaf values from B6 role0 to B19 role1.

The two missing equalities on the **specific changed support pair** are

    C6: x_{18,3,6} = x_{19,3,6};
    C8: x_{18,3,8} = x_{19,3,8}.

Adding C6 to the graph joins only leaf6 source→recipient components. Adding C8 joins only leaf8 components. Adding **both** joins both. Each equation is a **candidate postulate**, not an observation the stock q3 worker enforces. Thus the target leaf original-grade custody requires two independent equalities in the general additive model under W1/W2; the role number in these formulas is diagnostic, while the previously reviewed unordered-support edit identifies the support mask `881→865` without role numbers.

## Theorem 2: two independent positive perturbations are actually available

Let `G=(10,...,10)` be a strictly positive ten-site source on the same original q3 source tree, with original parent relationship `p(6)=p(8)=5`. Before and including frame18 use G. At frame19 and every later A frame use

    G_{a,b}=G+a(e6−e5)+b(e8−e5).

For every rational a,b with |a|,|b|<=2 the full grade remains strictly positive and its sum unchanged. The original PR228 W1/W2 grade checker accepts **the complete original q3 A trajectory** for all these assignments, including all same-time overlaps and all unchanged-chart comparisons. The initial source grade at leaves6,8 is (10,10) while the recipient grade after the gap and at A24 is (10+a,10+b). This is a two-dimensional open region of admissible positive countermodels to automatic source continuity.

If C6 is demanded, a=0 and b remains free. If C8 is demanded, b=0 and a remains free. Both require a=b=0. Any one nontrivial **linear/additive** scalar observable `u·a+v·b` has a nontrivial null direction `(a,b)=(v,−u)`, so it cannot determine both missing source amounts without further assumptions. This establishes an exact rank-two minimality in the named additive scalar-constraint class, **not** an impossibility for arbitrary nonlinear exact-real encodings or special restricted one-parameter source families.

For example, if one stipulates a unit confined entirely to leaves6/8 with a known fixed total1 and no allowed amount at parent5, only **one** free source fraction remains. That additional preparation constraint is not W1/W2 and must not be used to claim the general rank is one.

## Theorem 3: C6 and C8, together with W1/W2, recover full P1 restriction on this *one actual edited chart*

The pre-edit chart is `O={0,4,5,6,8,9}`, mask881; its post-edit support is `N={0,5,6,8,9}`, mask865. Write old P1 grade x on O and new y on N. The inherited P1 restriction would map

    y6=x6,   y8=x8,   y9=x9,
    y5=x5,   y0=x0+x4.

The three original W1/W2 shared-view conditions across A18→19 already fix:
- **total grade** `sum(y)=sum(x)`, because root0 belongs to the intersection with an unchanged role;
- **subtree5 total** `y5+y6+y8=x5+x6+x8`, because unchanged role1 retains site5 and all its original projections;
- **leaf9 amount** `y9=x9`, because unchanged other roles hold leaf9.

These are three independent linear conditions on the five retained post-edit grade coordinates (y0,y5,y6,y8,y9). Their solution set has affine dimension two, coordinatized by (y6,y8). Adding **C6 and C8** fixes y6 and y8, hence y5=x5 from the subtree5 condition, and y0=x0+x4 from total/leaf9. Therefore ALL five target coefficients equal the exact inherited `P1.push_between(O,N,x)`.

**Scientific distinction:** W3 is a complete grade-restriction law for every edited chart, whereas for this *one* A18→19 transition and under existing W1/W2, only the two retained source-leaf scalar equalities need be independently imposed. Within this **particular** gap, W1/W2+C6+C8 and W1/W2+W3 make the same post-chart grade prediction; do not claim a strict logical separation at this one chart. At other edits or with other grade families, full W3 can be stronger.

## CI and falsifiers

[leaf_custody_rank_verify.py](leaf_custody_rank_verify.py) is built on the exact original v16.53 A/B/N stock replay and source-checked PR228 W1/W2 checker (Git blob `21835b7d0a5022b51c30e84fd0947b17e2a1cfa5`), and original v16.23/v16.25 P1 engines. It:
1. Builds the per-leaf equality graphs from every real original primitive frame and asserts source-to-recipient connectedness separately with none/one/both candidate equalities.
2. Checks all **25** strictly positive independent grade-jump countermodels `(a,b)∈{-2,-1,0,1,2}²` against the entire original A path's original W1/W2 and original positive gluer, and checks original `P1.push_between` on the changed chart.
3. For **24** nonzero small integral coefficients (u,v), explicitly exhibits the nontrivial strictly positive W1/W2-supported null vector (v,-u).
4. Checks exact shared-total/subtree/leaf coordinate equations and that C6+C8 close the full edited-chart restriction in this fixture.

All the named original source path, equality graph, strict-positive grade, original overlap, rank-one kernel and independent verifier assertions **PASSED** in run 47688789315. Any later counterexample must be addressed without treating source-verified numerical checks as a physical proof.

## Crucial remaining limitation

This is a potential **minimal original-grade continuity postulate**, **not a native grade-bearing operation** discovered in the code. The historical q3 worker edits *binary support masks* and does not accept grade coordinates, calculate C6/C8, invoke P1 restriction or use source amounts to choose a subsequent action. The before/after primitive event and same-site naming are supplied, the positive source preparation is external, and no physical clock or emergent geometry has been derived.

The next constructive target is an inherited operational rule that enforces these two leaf-grade equalities as a native consequence of the actual support edit, with a genuine receiver-accessible grade and grade-dependent subsequent native action. Without that, classifying a finite classical constraint as Genesis Pin physical physics would be unsupported.

**Disposition:** source grade→native action `NOT_DERIVED`, scientific_breakthrough=false. Keep PR #230 DRAFT.
