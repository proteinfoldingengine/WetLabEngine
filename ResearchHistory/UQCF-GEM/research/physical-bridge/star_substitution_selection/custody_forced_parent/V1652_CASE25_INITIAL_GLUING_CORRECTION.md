# v16.52 case 25 starts outside the common-initial gluing family

Date: 2026-12-03 (America/Phoenix).  
Status: frozen analytical source correction; independent whole-argument review pending.  
Scope: one pinned v16.52 initialization under the explicitly supplied one-unit-per-initial-incidence grade overlay. No census, stock-replay count, native grade field, producer read, receiver, or physical mechanism is claimed.

## 1. Why this correction is needed

The independently accepted common-initial transport theorem proves that pairwise nonnegative compatibility implies global compatibility for any family that actually descends from one common nonnegative initial source by conservative P1 leaf transport and zero gains:

- frozen theorem: [`COMMON_INITIAL_PAIRWISE_GLOBAL_THEOREM.md` at `25d686d59429f06621d338e40fd97e897ba8fe3b`](https://github.com/proteinfoldingengine/WetLabEngine/blob/25d686d59429f06621d338e40fd97e897ba8fe3b/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent/COMMON_INITIAL_PAIRWISE_GLOBAL_THEOREM.md);
- independent acceptance: [run 47084973489](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47084973489);
- reviewed record: [PR #224 comment 7375147695](https://github.com/proteinfoldingengine/WetLabEngine/pull/224#issuecomment-7375147695).

The theorem must not be applied merely because several roles are emitted by one archived initialization routine or share a declared Genesis. The exact premise is one nonnegative source whose pushforwards give the entire initial family.

The analytical precursor [PR #111 comment 7375347571](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7375347571) identifies a pinned v16.52 input where that premise fails. This document freezes only the exact case-25 reconstruction and arithmetic. The retrospective 7,236-case census, triple counts, and later stock replay in comments 7375347571 and 7376127897 are excluded from the claim and review because their analysis was not prospectively frozen in GitHub under the numbered-campaign gates.

## 2. Pinned source and supplied grade overlay

Pinned source:

- `ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py`
- commit `d907c5a685931c5c067c1e72c05754acc3a50edb`
- Git blob `90108c926299ca7cb66dca6acc4530bafcdb4a7e`.

The archived producer constructs membership masks. It does **not** construct, receive, or read a transported-grade field. For the gluing calculation below, impose the same explicit mathematical overlay used by the recent custody analyses:

> every initially present role/site incidence carries one identified positive unit.

This overlay is supplied to the analysis. It is not promoted to a v16.52 native record or a physical observable.

## 3. Exact source reconstruction of case 25

The source fixes:

- `L=()`;
- `T=(L,L,L)`;
- `A=(T,L,L)`;
- `TREES['A']=A`.

Depth-first layout of tree A gives the parent structure

[
0	o{1,5,6},qquad 1	o{2,3,4}.
]

The `specs()` loop orders tree A first, then target profiles lexicographically, and for each profile orders:

1. (k=M,M+1);
2. presentation `identity,reversal,cyclic`;
3. mode `compact,inflated`.

Each target profile therefore contributes twelve specifications. Profiles ((1,1)) and ((1,2)) occupy indices 0--23. Index 25 is consequently

[
	ext{tree A},quad q=(1,3),quad k=3,quad
	ext{identity presentation},quad	ext{inflated mode}.
]

For (q=(1,3)), the ternary child at site 1 has width three and the two exterior leaves have width one. Root target one gives (M=3).

### Compact state

With palette (P=(0,1,2)), the root target one sends the full palette to child 1 and label 0 to each exterior leaf 5 and 6. The child target three sends labels 0, 1 and 2 separately to sites 2, 3 and 4. Thus the compact masks are

[
[103,11,19],
]
because

[
103=2^0+2^1+2^2+2^5+2^6,quad
11=2^0+2^1+2^3,quad
19=2^0+2^1+2^4.
]

### Inflation

The `initial(...,'inflated')` loop tentatively adds a missing child incidence whenever its parent is present, retaining the addition only when every target coordinate is unchanged.

At the inner ternary branch, cross-adding a role to another role's child would reduce the minimum cover below target three, so those additions are reverted. At exterior leaves 5 and 6, adding roles 1 and 2 does not change the root target-one coordinate because role 0 already covers all three root children. Those additions remain.

The exact inflated masks are therefore

[
H_0=103,qquad H_1=107,qquad H_2=115.
]

Equivalently:

- every role holds root 0, branch parent 1, and exterior leaves 5 and 6;
- role 0 alone holds branch child 2;
- role 1 alone holds branch child 3;
- role 2 alone holds branch child 4.

## 4. Pairwise feasibility and global failure

Give every incidence in each (H_i) grade one. Consider the subtree rooted at site 1.

Each view reports total subtree mass two: one unit at parent 1 and one unit at its distinct child.

### Every pair is nonnegatively compatible

For any pair of roles, put one source unit at each of their two distinct branch children and zero at parent 1. Projection to either role retains its own child unit and moves the other role's absent child unit to parent 1. The projected grade is therefore one at the role's child and one at parent 1, exactly the supplied view.

The root and exterior leaves agree directly, so each of the three role pairs has a nonnegative common source.

### The triple is not nonnegatively compatible

For all three roles together, each branch child 2, 3 and 4 must carry source grade one, because it is directly retained and measured by one role. Every role reports total branch-subtree mass two. The unique signed reconstruction at parent 1 is therefore

[
c(1)=2-c(2)-c(3)-c(4)=2-1-1-1=-1.
]

No nonnegative source can project to all three views. This is exactly the v16.24 third-view obstruction embedded in the supplied grade overlay at v16.52 initialization, before the worker executes an edit.

## 5. Consequence for the accepted transport theorem

Case 25 does not refute the accepted pairwise-to-global theorem. It violates that theorem's starting premise: the three initial views are not projections of one common nonnegative initial source under the supplied unit-grade overlay.

Therefore:

- “emitted by one initialization routine,” “same declared Genesis,” and “every pair glues” do not establish a common initial source;
- for three or more roles, the full chosen family must be certified globally at entry before the accepted transport theorem is applied;
- alternatively, one may restrict attention to a subset that actually has a common initial source;
- the previously accepted case-4599 and case-4521 pair-specific results retain their published two-view scope and are not invalidated by failure of a larger role family.

## 6. Excluded numerical claims

No claim is made here about:

- the number of compatible, overlap-inconsistent, or negative-source cases among 7,236 specifications;
- the number of pairwise-feasible but globally infeasible triples;
- counts of stock frames, first ternary calls, compatibility losses, or repairs;
- the hash-registered local plan or author-side replay in PR #111 comment 7376127897;
- a sampling law, frequency, probability, or general physical prevalence.

Those claims require their own prospectively committed GitHub contract, independent producer/checker, rejecting controls, inherited stack, GitHub execution, whole-argument review, publication audit and immutable readback. They are not evidence for this analytical case.

## 7. Native-operation and physical boundary

The exact source fact is a membership initialization. The grade-one overlay and gluing reconstruction are mathematical analysis inputs. The v16.52 producer does not read them when constructing or normalizing the membership word.

This result therefore identifies an applicability boundary, not a native acquisition mechanism. It does not derive:

- a native transported-grade field for the whole v16.52 role family;
- precommit access to pairwise or global gluing status;
- an operation triggered by the negative reconstructed parent coordinate;
- a receiver that can access that coordinate;
- event typing, immediate action, probability, or progress.

The first unsupported correspondence remains a same-pair inherited producer that receives or maintains the relevant retained-grade relation before commitment, actuates on it, binds the action to retained source identity, and delivers an accessible retained consequence. PN/Bl/Side, receiver availability, autonomous launch, broad C3/C4--C6, physical origin and the native bridge remain open. Path B remains closed.
