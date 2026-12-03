# Common-initial transport collapses higher-view gluing to pairwise compatibility

Date: 2026-12-03 (America/Phoenix).  
Status: frozen analytical candidate; independent whole-argument review pending.  
Scope: conservative P1 ancestral transport from one common initial nonnegative source. No native producer, receiver, launch law, probability law, progress law, or physical realization is claimed.

## 1. Motivation and exact new question

The accepted first-cut gluing theorem proves an exact two-view grade-sign criterion in the fixed-tree, strictly positive common-initial-grade model:

- frozen theorem: `FIRST_CUT_GLUING_THEOREM.md` at `d6b2f00fe583589bee3cdaaf3fdab7208eb3d989`;
- independent acceptance and publication record: [PR #224 comment 7369880695](https://github.com/proteinfoldingengine/WetLabEngine/pull/224#issuecomment-7369880695).

The archived v16.24 theorem is also preserved at full scope. For arbitrary compatible formal marginals on a retained cover, pairwise nonnegative feasibility need not imply global feasibility; the sharp required consistency order is the maximum minimum child-cover number. See `ResearchHistory/UQCF-GEM/demos/v16.24-consistency-order/RESULTS.md`.

The new question is narrower and dynamical:

> Can a v16.24 higher-order obstruction occur when every current view is obtained by conservative P1 leaf transport and zero-on-gain updates from one common initial nonnegative source?

The analytical thread precursor is [PR #111 comment 7374617925](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7374617925). Its retrospective 8,192-draw check is not frozen, credited, or submitted as evidence here. The claim below is the proof.

## 2. Frozen model

Let (T) be a finite rooted tree and let (I) be a finite nonempty set of views.

For each (iin I):

1. The initial and current holdings (H_i^0,H_isubseteq T) are nonempty and ancestor-closed.
2. Put (U_0=igcup_i H_i^0). There is one common initial source (binmathbb R_{ge 0}^{U_0}).
3. The initial grade of view (i) is the ancestral pushforward
   [
   g_i^0=P_{U_0,H_i^0}b.
   ]
4. The view evolves independently by legal losses of held non-root leaves, transporting all grade at the lost site to its parent, and legal gains of absent sites whose parent is held, assigning grade zero.
5. There is no fresh source, splitting, copying, rewiring, recomputation from current holdings, or alternative transport law.

Initial source masses may be zero, and initial holdings may differ.

Let
[
L_i={vin H_i^0: v	ext{ has never been cut in view }i}.
]
Sites absent initially do not enter (L_i) merely because they are later gained.

For two current views (i,j), **pairwise nonnegative compatibility** means there exists
[
c_{ij}inmathbb R_{ge0}^{H_icup H_j}
]
whose ancestral projections are (g_i) and (g_j). **Global compatibility** is the analogous existence of one nonnegative source on (U=igcup_i H_i) projecting to every (g_i).

## 3. Transport normal form

**Lemma 3.1.** Each (L_i) is nonempty and ancestor-closed, (L_isubseteq H_i), and the current grade is
[
g_i=P_{U_0,L_i}b
]
extended by zero from (L_i) to (H_i).

**Proof.** The root of (H_i^0) cannot be legally cut, so it remains in (L_i). If a site is never cut, no ancestor can have been cut, proving ancestor closure. A never-cut site remains held, so (L_isubseteq H_i).

Starting from (P_{U_0,H_i^0}b), each first loss composes the ancestral retraction with one more leaf contraction. A repeated loss after a zero re-entry transports zero unless a descendant contributes grade; that contribution is itself transported by the same ancestral retraction. A gain creates no grade. Induction over the update word therefore puts every initial mass atom at its nearest ancestor in (L_i), exactly (P_{U_0,L_i}b); all currently held sites outside (L_i) have zero grade. (square)

For (vin T), write
[
B_v=sum_{win U_0cap T_v} b(w),
]
where (T_v) is the rooted subtree at (v).

**Lemma 3.2.** For every (vin H_i),
[
sum_{uin H_icap T_v}g_i(u)=
egin{cases}
B_v,&vin L_i,\
0,&v
otin L_i.
end{cases}
]

**Proof.** If (vin L_i), ancestral projection cannot carry any mass from (T_v) above (v). If (v
otin L_i), then either (v) was absent initially or it was cut. Ancestor closure excludes initially present descendants of an initially absent (v); a first cut of (v) occurs only after all currently absent descendants have already drained through it. All initial mass in (T_v) is therefore above (v), and later gains add zero. Apply Lemma 3.1. (square)

## 4. Pairwise-to-global theorem

**Theorem 4.1.** In the frozen model, the following are equivalent:

1. every pair of current views is nonnegatively compatible;
2. the entire current family is nonnegatively compatible.

When these conditions hold, a global source is obtained by transporting the common initial source:
[
L=igcup_{iin I}L_i,qquad
c=P_{U_0,L}b,
]
extended by zero to (U=igcup_i H_i). If the masses of (b) are token-resolved, this construction preserves every token identity.

**Proof.**

Global compatibility implies pairwise compatibility by restriction, so only sufficiency is needed.

Let (vin H_icap H_j). Any common nonnegative source for the pair has one well-defined total mass in (T_v), and ancestral projection to either view preserves that total. Lemma 3.2 therefore gives
[
B_v>0quadLongrightarrowquad
[vin L_i]Longleftrightarrow[vin L_j].
	ag{4.1}
]

The union (L) is ancestor-closed and is contained in (U). Fix a view (i). If
[
vin (H_icap L)setminus L_i,
]
then (vin L_j) for some (j), hence (vin H_icap H_j). Equation (4.1) implies (B_v=0). Because (bge0), no positive mass atom of (b) lies in (T_v).

Now follow any positive mass atom of (b). Project it first to its nearest ancestor in (L), then to its nearest ancestor in (H_i). Every intermediate site of (H_icap L) outside (L_i) would have a subtree containing that positive atom and hence (B_v>0), contradicting the preceding paragraph. The resulting owner is therefore exactly the atom's nearest ancestor in (L_i). Zero atoms are irrelevant. Thus
[
P_{U,H_i}c=P_{U_0,L_i}b=g_i
]
by Lemma 3.1. This holds for every (i), so (c) is a global nonnegative source. The construction acts on each mass atom separately, proving the token-resolved statement. (square)

## 5. Exact relation to the accepted two-view theorem

With two views, strictly positive initial mass at every site, and common initial holdings (T), equation (4.1) becomes equality of the two never-cut flags at every shared site. By the accepted grade-sign corollary, this is exactly equality of the positive/zero grade signs on shared holdings. Theorem 4.1 therefore extends the accepted common-initial transport mechanism to arbitrarily many views and permits different initial holdings and zero source subtrees.

It does **not** replace the accepted two-view uniqueness theorem. The global source constructed here need not be the unique nonnegative source when the common initial source has zeros or the current family does not determine all union coordinates.

## 6. Why v16.24 remains correct

The v16.24 hierarchy quantifies over arbitrary formal compatible marginals. Those data need not share one conservative initial source and need not be reachable by independent P1 leaf transport.

On a three-leaf star, assign each root-plus-one-leaf view total mass (2), with mass (1) at its leaf. Every pair has a nonnegative source, but the three views together reconstruct root mass (-1). This is a valid formal v16.24-type obstruction.

It is not reachable in the frozen family from one common nonnegative initial source: the three initially positive leaf subtrees would require common initial mass at least (3), exceeding the common total (2). Thus Theorem 4.1 restricts the reachable dynamical subfamily; it does not weaken or reopen v16.24.

## 7. Load-bearing premises and rejecting controls

1. **Common initial source.** If the views do not descend from one (b), the v16.24 star witness refutes pairwise-to-global sufficiency.
2. **Nonnegativity.** The inference (B_v=0Rightarrow b|_{T_v}=0) fails for signed cancellation.
3. **Conservative ancestral transport.** Fresh source, splitting, copying, rewiring, or recomputation can make current grades cease to be projections of one (b).
4. **Zero-on-gain.** Positive re-entry can create a current mass with no common initial ancestor in (b).
5. **Ancestor-closed holdings and legal leaf losses.** Without them the subtree-total dichotomy in Lemma 3.2 need not hold.
6. **Pairwise nonnegative feasibility, not overlap equality alone.** Pairwise agreement of shared coordinates is weaker and is not asserted to suffice.
7. **Zero subtrees.** Views may disagree on membership of (v) in (L_i) when (B_v=0); the proof uses the fact that such disagreement cannot alter transport of any positive atom.
8. **No campaign claim.** The retrospective finite check in the precursor comment is excluded. No count, sampling law, or bounded enumeration is evidence for this theorem.

## 8. Necessary-mathematics credit and physical boundary

This theorem removes one mathematical premise for a common-initial P1 transport family:

- higher-than-pairwise nonnegative certification is unnecessary;
- an explicit global witness follows from the common initial source and the union of never-cut cores;
- the archived higher-order obstruction remains available as a rejecting control for candidates that are not actually common-initial P1 transports.

It does not identify an observer or a native producer. In particular, it does not show that any inherited worker:

- has joint access to the pairwise compatibility facts, the sets (L_i), the source (b), or the constructed (c);
- binds those facts to the same provenance-bound object before commitment;
- changes an operation because of them;
- makes the result available to an initially uninformed receiver; or
- supplies immediate action, an outcome law, or progress.

The existing v16.23 routine remains a mathematical gluing consumer. The accepted case-4599 source trace remains precommit grade/custody blind, and the accepted v16.26 trigger remains incidence-sensitive rather than grade-sensitive.

The strongest justified trace is therefore
[
	ext{one common initial P1 source}
longrightarrow
	ext{pairwise current compatibility}
Longrightarrow
	ext{global current compatibility with explicit transported witness}.
]

The first unsupported physical correspondence remains a same-pair inherited producer that receives or maintains the relevant retained-grade relation before commitment, actuates on it, binds the action to retained source identity, and delivers an accessible consequence. PN/Bl/Side, receiver availability, event typing, autonomous launch, probability, universal completion, broad C3/C4--C6, physical origin, and the native bridge remain open. Path B remains closed.
