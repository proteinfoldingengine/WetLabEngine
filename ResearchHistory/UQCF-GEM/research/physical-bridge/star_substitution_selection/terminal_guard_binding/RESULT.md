# Which part of the M9 terminal constraint comes from the initial holdings?

In all four registered M9 cases an invariant of the initial fine holdings reproduces the **unordered multiset** of terminal parent rows. Assigning that multiset to the original parents presents a separate obstruction: a symmetry of the full input fixes every parent, but exchanges individual required output rows. No deterministic rule respecting those symmetries can produce the registered multiset as a single addressed table on these parents from that input alone.

There is a constructive first step. In the two rank-three cases, requiring one symmetry-preserving incidence addition joining the two components of the proper-parent holdings selects exactly one write. The unchanged worker makes that write first. The following contraction has two or three symmetry-related possible recipients. All occur in complete verified calls under changes of presentation, even with the physical starting holdings, target assignment and shift fixed. The connection requirement is an additional principle. The native caller still obtains its target externally.

[Prospective test](PLAN.md) · [Registered guard constructor](https://github.com/proteinfoldingengine/WetLabEngine/blob/bd63e37da272eb56de25e3c9a75510b6a9d2df38/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/universe.py#L145-L153) · [M9 producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/bd63e37da272eb56de25e3c9a75510b6a9d2df38/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L323)

## Recovering the multiset and locating the first write

Let P be the palette, h the number of singleton tips under each parent, and q the root hitting-number target. At entry the proper parent rows consist of the h-subsets of a set A with h+q−2 labels, and one disjoint h-label row B. The other f parents hold all of P. Each of the full parents has tips holding exactly the same h-label set D within A. Write C = A minus D. All four sets are identified by incidence and containment, without numeric label names. The initial geometry and distinction between parent and tip remain inputs.

The registered terminal multiset is exactly
$$
\binom{P\setminus D}{h}\;\uplus\;\{D\}\;\uplus\; f\{P\}.
$$
Here the binomial denotes the collection of h-element subsets and the sum keeps row multiplicities. In the registered generator, numeric reflection carries the original isolated row B to D and the original core A to its complement. The slot shift permutes the rows and so drops out of this formula. This proves the factorization for the registered family. With numeric reflection disabled, the original producer and verifier accept four controls with the same full initial states and a different terminal multiset. In 120 recodings of the smallest case with physical parent input and terminal target held fixed, the initializer produced ten different physical full-tip sets D. The formula matched the actual target in just the twelve orders giving D = {0,1}. The fine holdings identify an invariant candidate, but M9 does not consult this candidate to set its target. [Four complete cases](binding.json) · [Presentation controls](inventory_control.json)

For q = 3 there is one label c in C. On the incidence graph of the proper parent rows at entry, B is an isolated component. Full rows are excluded in this definition; the complete initial hierarchy is already connected. Permutations within D and within B preserve the fine input up to exchanging the corresponding sites. An invariant single cross-component addition must use a fixed label. Only c is fixed, and its only possible recipient in the other component is the B parent. This proves the unique addition B → B ∪ {c}. The stock first edit in both rank-three cases is exactly that addition. The root hitting number falls from three to two, inside the inherited guard. To return that parent to width h while keeping c, one must now remove a member of B. Each of the h such choices triggers a clearance putting c at the tip that held the removed label. Each transfers one original from that tip to its parent and two originals on the ensuing parent loss. All h alternatives pass the native path constraints. The opening and the symmetric input contain no invariant choice among those tips.

For q = 4 the two members of C are interchangeable as well. There is no invariant single cross-component addition. The stock word adds both members of C to the B parent in numeric order before contracting two B roles. In all four cases the local result of this first replacement binds each added C role to a distinct B tip. Decoding tips by their unique entry role, we obtained every injection of C into the h original B tips across 24 verified complete calls with fixed physical entry, terminal target and shift. Any recorded input ordering or numbering has been excluded from the symmetry premise. [Verified matchings and grades](block.json)

## How many sites can carry the terminal rows?

An assignment is required to produce the multiset once, with one row per chosen address, and to commute with renaming sites and labels. First keep the original parent addresses. Every permutation of B extends to an input symmetry by permuting the singleton tips of the B parent. It fixes **every parent site individually**. The terminal core contains h-subsets with a proper, nonempty part of B. No such row can be assigned equivariantly at a fixed parent. In fact, for any c in C the rows (B minus {b}) ∪ {c} distinguish every b in B. The orbit of each complete addressed assignment under permutations of B therefore has h! members. This is a scoped impossibility result even if the initial original-unit grades are included, since the uniform entry grades respect those same symmetries.

Next allow any original site as a possible row address. Added addresses must respect the inherited symmetry action on the original sites. The resulting minima concern representations of the target multiset and impose no tree dynamics on the new sites.

| h | q | Required rows splitting B | Distinct opening tip matchings | Fewest new row addresses if old tips may be used |
|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 2 | 0 |
| 3 | 3 | 3 | 3 | 0 |
| 2 | 4 | 4 | 2 | 4 |
| 3 | 4 | 9 | 6 | 6 |

For q = 3, only the original B tips move under the B permutations. Thus the h split rows must use those h tips if there are no new sites. One equivariant assignment sends the tip holding b to the row (B minus {b}) ∪ {c}. For h = 3 it is the unique equivariant bijection on these tips; for h = 2 there are two. The retained full parents, original D parent and B parent realize all the other rows. Directly writing these proposed terminal rows onto the old tips would violate the unchanged nesting at the original B parent, which lacks c. Even if that parent first acquires c, all of the proposed tip rows share c and their hitting number would be one instead of h. A legal change of role or topology remains to be derived.

For q = 4 consider the rows (B minus {b}) ∪ {c} for each b in B and c in C. Each splits **both** B and C. Every original site outside the B tips is individually fixed by the subgroup permuting B; every B tip is individually fixed by the subgroup permuting C. A row splitting both groups can therefore occupy no original site. This requires at least 2h new sites. An explicit assignment attains the bound. Use pairs consisting of an original B tip and one C label as the 2h new addresses and give each its corresponding row. Keep the full, D and B rows at their existing parents. For h = 2 the remaining row C already has an original parent. For h = 3 assign each remaining row {b} ∪ C to the existing tip holding b. All assignments respect the input symmetries. The code checked the multiset and equivariance under independent permutations of B, C and D; the construction also treats identical full branches identically. M9 allocates its nodes once and does not construct these pair addresses. The bound assumes the prescribed inventory, one row per site and no externally supplied symmetry breaking. [Carrier checks and constructive addresses](carrier.json)

## Can two complete calls disagree about losing label 4?

We tested all 360 layouts of the same six terminal rows at each of six shifts in the earlier 19-site preparation. The original verifier accepted 1,080 calls. At each of the **two specific fine joins** in the previous result, exactly two accepted calls reproduced the entire fine prefix. All four continuations cut label 4 at parent 16. Three other calls ended at the same six-parent table, with different fine holdings. The proposed keep-4 counterexample at either exact earlier join did not occur in this panel. [Exact-join checks](join.json)

A different common state does give a complete-call counterexample. At shift 5 both calls have the same starting state, the same shift and **32 identical primitive edits**. Parent 16 then holds {2,4} and its tips hold 2 and 4. Both runs continue. One next writes 2 at parent 10 and keeps 4 at parent 16 through return. The other next writes 0 at parent 16 and subsequently removes 4 there. Their only input change is exchanging the terminal rows of slots 0 and 5. Thus even the entire physical prefix, including every original movement computed from it, cannot select between these continuations.

The worker explains the ambiguity. Its intermediate assignment retains the order of the target rows outside the selected guard but sorts the three rows inside it. All six permutations of those distinct guard rows give the same intermediate data. No clipping layer occurred in the verified panel. There were 180 classes of identical full fine prefixes at the end of the guard preparation with shift fixed, each shared by six distinct terminal layouts. Of the continuing pairs at those boundaries with focal row {2,4}, 162 gave opposite future loss and endpoint membership for label 4; 81 differed by just one transposition of terminal rows. These are counts of overlapping comparisons. [Positive witness and census](hidden_target.json)

The next positive test is for an inherited operation that gives the split rows physical addresses. The rank-three case with three tips offers a unique tip binding and an exact rank obstruction to realizing it on the old hierarchy. At rank four the pair construction gives specific joint tip-and-label records to look for. The published counts give a failure test for any proposed one-row-per-site realization. On iteration, the original full-parent tips still unanimously select D at return in the smallest case, so decoding again reproduces the same inventory. They disagree at return in the other three cases. This decoder does not establish inherited repetition across scales.

## Reproduce

The initial plan covered the multiset, symmetry and matched-join tests. The tip-binding minima, cross-component criterion, guard-prefix census and extra re-encodings are follow-ups. From a repository checkout with the historical Git object required by the M9 binding, run:

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/terminal_guard_binding
for name in binding block carrier inventory_control join hidden_target
do
    python -B "$d/$name.py" "$PWD" > "/tmp/uqcf-binding-$name.json" || exit 1
    cmp "$d/$name.json" "/tmp/uqcf-binding-$name.json" || exit 1
done
```
