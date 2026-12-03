# First-cut gluing theorem and grade-sign corollary

Date: 2026-12-02 (America/Phoenix).
Status: frozen analytical candidate; independent review pending.
Scope: the fixed-tree, positive-original-grade transport model only. No native receiver, launch law, probability law, or immediate-action obligation is claimed.

## 1. Motivation and new premise

The independently accepted fixed-tree construction at scientific commit `d907c5a685931c5c067c1e72c05754acc3a50edb` shows that transported custody can select a unique immediate nonnegative repair on a supplied tree, while its inspected producer commits the word without reading that custody. The review record is:

- https://github.com/proteinfoldingengine/WetLabEngine/pull/224#issuecomment-7368539406
- https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47040401156

The later analytical thread entry
https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7369388977
identified a sharper mathematical object: sites that have never been cut. The strengthening proved here is that no separate first-cut ledger is mathematically required in this model. At every currently held site, the never-cut flag is already the sign of the transported grade.

This premise was not available in the earlier producer trace. It motivates exactly one renewed question: whether an inherited producer jointly consumes the grade-sign mismatch before committing an edit. It does not authorize another equivalent gluing classifier.

## 2. Frozen model

Let (T) be a finite rooted tree. For each role (i\in\{x,y\}):

1. Initially (H_i=T).
2. Every vertex (v\in T) has an original token of strictly positive mass (m(v)>0), and both roles start with the same token-resolved grade.
3. At every checkpoint the holding set (H_i\subseteq T) is nonempty and ancestor-closed.
4. A legal loss removes a held non-root leaf (v) and transports all grade at (v) to its parent.
5. A legal gain restores an absent vertex whose parent is held and gives it zero grade.
6. There is no fresh source, copying, splitting, rewiring, recomputation from current support, or alternative transport law.

Let (L_i\subseteq T) be the vertices never cut by role (i) before the checkpoint. Let (g_i) be the current scalar grade on (H_i). The token-resolved statement retains every original token identity; the scalar statement sums their masses.

For ancestor-closed (B\subseteq A\subseteq T), (P_{A,B}) denotes the inherited ancestral pushforward: each mass at (u\in A) is sent to its nearest ancestor in (B).

A **common nonnegative source on** (U=H_x\cup H_y) is (c\in\mathbb R_{≥0}^{U}) satisfying
[
P_{U,H_x}c=g_x,qquad P_{U,H_y}c=g_y.
]

## 3. Token-location lemma

**Lemma 3.1.** (L_i) is ancestor-closed, (L_i\subseteq H_i), and every original token from (w\in T) is located at the nearest ancestor of (w) in (L_i).

**Proof.** A first cut of (v) can occur only when (v) is a leaf of the current ancestor-closed holding set. Every original token from a proper descendant of (v) has therefore already been transported to (v). The first cut of (v) moves those tokens together with (v)'s own token to the parent. A repeated cut of a restored (v) moves zero grade, because gains create zero grade and all original subtree tokens crossed (v) at its first cut. Induction over first cuts proves the location claim. If (v) is never cut, none of its ancestors can have been cut, so (L_i) is ancestor-closed. Never-cut sites remain held, so (L_i\subseteq H_i). (square)

## 4. Grade-sign corollary

**Corollary 4.1.** For every (v\in H_i),
[
v\in L_iquad\Longleftrightarrowquad g_i(v)>0.
]

**Proof.** If (v\in L_i), its own strictly positive original token remains at (v); descendant tokens may add further mass. If (v\notin L_i) but (v\in H_i), then (v) was cut and later restored. Its first cut moved every original token in its subtree above (v). Later gains add zero, and every later descendant restoration and loss also carries zero. Hence (g_i(v)=0). (square)

Strict positivity of every original site mass, zero-on-gain, and absence of fresh source are load-bearing. Without them, grade sign need not equal first-cut history.

## 5. Exact common-source theorem

Define the shared mismatch set
[
M=(L_x\triangle L_y)\cap H_x\cap H_y
 =\{v\in H_x\cap H_y:[g_x(v)>0]\mathbin{\mathrm{xor}}[g_y(v)>0]\}.
]

**Theorem 5.1.** A common nonnegative source on (U=H_x\cup H_y) exists if and only if (M=\varnothing). When it exists, the scalar common source on (U) is unique. A token-resolved common source exists that preserves every original token identity.

**Necessity.** Let (c) be a common source and let (v\in H_x\cap H_y). Because both holdings are ancestor-closed, projection to either view preserves the total common-source mass in the subtree (T_v):
[
\sum_{u\in H_i\cap T_v}g_i(u)=\sum_{u\in U\cap T_v}c(u).
]
By Lemma 3.1, the left side equals the strictly positive initial mass (sum_{u\in T_v}m(u)) when (v\in L_i), and equals zero when (v\notin L_i). The two roles therefore agree on membership of every shared (v) in (L_i), so (M=\varnothing).

**Sufficiency.** Put (L=L_x\cup L_y). The condition (M=\varnothing) implies
[
H_i\cap L=L_i.
]
Indeed, if (v\in H_i\cap L_j), then (v\in H_i\cap H_j), and agreement of the shared never-cut flags gives (v\in L_i). The reverse inclusion is immediate.

Project every original token to its nearest ancestor in (L), regard the resulting nonnegative grade as supported on (L\subseteq U), and extend it by zero to (U). Call this source (c). Ancestral retractions compose:
[
r_{H_i}\circ r_L=r_{L_i},
]
because (H_i\cap L=L_i). Lemma 3.1 then gives (P_{U,H_i}c=g_i). The construction moves each named original token, so it proves the token-resolved claim as well.

**Uniqueness.** For every (v\in U), choose a role with (v\in H_i). The total mass of (c) in (T_v) is fixed by the corresponding current view. Since (U) is ancestor-closed, individual masses follow recursively by subtracting the determined subtree totals of the held children. Thus the scalar (c) is unique. (square)

## 6. One-edit update law

A loss at (v) changes mismatch membership only at (v), and removes (v) from (M) whenever (v) was shared. A zero-gain at (v) changes membership only at (v), adding it exactly when the other role currently holds (v) and has never cut it.

Therefore, from an incompatible checkpoint, one legal loss repairs common-source compatibility exactly when the cut address is the unique element of (M). This is a classification of a supplied next edit, not a duty to take it. The accepted five-edit detour shows that immediate repair is not forced.

## 7. What premise is removed

Within this frozen model:

- no separate historical first-cut register is needed to decide common-source existence;
- the retained grade already contains the needed flag at each held site through its zero/nonzero pattern;
- no full positive-gluing solve is needed once both grade-sign fields are jointly available.

This is necessary mathematics. It removes a representational premise but not the acquisition premise.

For split custody, exact global certification still requires comparing the two sign fields across all shared sites or possessing an equivalent jointly maintained certificate. The deterministic lower bound in
https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7368826395
continues to apply when the two sides separately own the bits and have no joint provenance record.

## 8. Adversarial scope checks

1. **Zero initial mass:** if (m(v)=0), an uncut site can have zero grade; Corollary 4.1 fails.
2. **Fresh positive gain or splitting:** a previously cut site can become positive; the sign no longer records first cut.
3. **Current-support recomputation:** replacing transported grade by a new counting grade erases custody history. This distinction is already explicit in `retained_grade_transport/WORKING_NOTE.md`.
4. **Non-ancestor-closed holdings or nonleaf cuts:** token-location and subtree-total arguments need not hold.
5. **Different initial grades/supports:** the shared-sign criterion is not asserted for the old archives' more general source pairs.
6. **Local-only receipt:** seeing the sign discrepancy at one branch does not establish that (M) is a singleton.
7. **Producer blindness:** the accepted case-4599 trace commits its holder word from local roles and palette order before the later grade repair. This theorem does not alter that source fact.
8. **Mathematical consumer only:** the existing v16.23 gluing routine consumes projected grades mathematically; no inspected call binds its result into the precommit membership producer.

## 9. Physical and program status

The strongest positive trace is now:

[
\text{transported retained grade}
\longrightarrow
\text{exact shared sign mismatch }M
\longrightarrow
\text{unique common source / classified legal repair}.
]

The first unsupported correspondence is still:
[
M\quad\not\Longrightarrow\quad
\text{precommit native producer input and actuation}.
]

A physical advance would require exact source evidence for a native producer that jointly receives the grade-sign discrepancy on the same provenance-bound pair, changes its next operation because of it, and delivers an accessible retained consequence. If immediate action is claimed, a native obligation excluding the verified detour is additionally required.

PN/Bl/Side, receiver availability, event typing, autonomous launch, event/state/record correspondence, probability, universal completion, and physical prediction remain open. Path B remains closed. The optional eight-vertex example is not promoted to a universal form.

The exploratory 38,416-pair count reported in the thread is not used as evidence for this theorem and is not republished as a prospectively frozen campaign. The proof above is the claim submitted for independent whole-argument review.
