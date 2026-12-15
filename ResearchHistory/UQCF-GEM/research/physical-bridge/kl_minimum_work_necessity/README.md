# Does minimum work determine physical access?

15 December 2026 · Finite mathematical audit · External review pending · Physical bridge NOT_DERIVED

**Conclusion.** The existing square geometry code enforces a global minimum. The other tested geometry conditions admit alternatives. A local stability condition can identify four equal weights uniquely on the intact atlas. After withdrawals, that same criterion continues to identify the original links even as the instantaneous minima change. Physical exclusivity does not follow.

## Correction to the scope of the previous component test

The [previous calculation](https://github.com/proteinfoldingengine/WetLabEngine/blob/9d3177936c371699ade52b1bc4e1d44679caae40/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_component_access/README.md) grants participants all records within a fixed connected component of the recomputed minimum graph. Its permutation result still holds with that restriction. The graph used there is an intermediate calculation. None of those post-withdrawal graphs passes the full archived geometry test.

The [atlas](https://github.com/proteinfoldingengine/WetLabEngine/blob/d634420482b634c6d23304ae63be7a190561e5a0/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/orbit_exchange/probe.py#L40-L59) has 121 charts and 968 grade-two leaves. For two membership rows the work is four times the number of leaves on which they disagree. The [carrier validator](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v15.43-certified-response-geometry/carriers.py#L52-L65) compares the proposed links with the complete list of global minima. The [operational complex](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v15.42-duality-covariant-transport-repair/operational_complex.py#L281-L325) separately requires degree four, connectivity and minimum radial work. Neither procedure initiates an interaction.

The [stock replay](strict.py) accepts the original atlas with 242 edges of work 704. It rejects all 2,380 matched post-withdrawal work tables with degree_not_four. We checked equality between both arms before running the builder once per table. [Results](strict.txt). The [archived parity proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/d634420482b634c6d23304ae63be7a190561e5a0/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/orbit_exchange/RESULT.md#L15-L23) explains why mandatory admission after every individual incidence edit would freeze this odd, four-regular model. Admitted geometry and intermediate chart operations have different domains.

## 1. What survives without the minimum requirements?

[Controlled comparison](symmetry.py) on the intact work table. We disabled exactly the two explicit minimum requirements in temporary copies. The original modules and their pass/fail results are preserved separately.

Classify each unordered pair by its work and the histogram of the unordered pair of its two work values to every chart, including the endpoints. The code verifies 20 distinct signatures, one per wrapped displacement shape. Translations, reflections and coordinate exchange preserve work and are transitive within each shape. The signatures forbid any work symmetry from mixing different shapes. Hence every simple undirected graph invariant under all work symmetries is a union of these classes. Ten classes have 242 edges each and ten have 484. A four-regular graph requires exactly 242 edges, so there are exactly ten candidates.

| Work | Wrapped displacement shape | Remaining geometry tests |
|---:|---|---|
| 704 | (1,1) | Pass |
| 1,088 | (0,1), (0,2) | Both pass |
| 1,216 | (0,3), (3,3) | Both pass |
| Various | Other five shapes | Ambiguous opposite pairs |

[Recorded checks](symmetry.txt) include 121 squares, rank two and flat baseline for every passing candidate. The gauge-orbit count is reported by the archived implementation. No independent enumeration of gauge classes is claimed. The unmodified validator rejects all nine alternatives at the first minimum check. Thus the choice of the cheapest graph is doing substantive work. This comparison concerns the geometry tests, without assuming any alternative is physically realized.

## 2. A conditional uniqueness theorem without an input graph

The [original majority check](https://github.com/proteinfoldingengine/WetLabEngine/blob/d634420482b634c6d23304ae63be7a190561e5a0/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/orbit_exchange/probe.py#L83-L91) starts from the selected graph. We reverse that question. At one chart i, allow arbitrary nonnegative weights on all other charts summing to one. No self weight, symmetry, degree, address order or distance cutoff is specified. Fix the same weights across leaves and keep them fixed for a trial flip.

For leaf l let p be the total weight of other holders. Flipping a held leaf to absent changes the weighted sum of incident work by 4(2p−1). Adding an absent leaf gives 4(1−2p). A strict violation means a flip would lower this sum. Ties are stable. The common root is fixed. The test covers both directions of membership change. In this family all tested leaves have other holders.

**Theorem.** At every chart in the intact atlas the unique row with zero violations gives weight 1/4 to each original minimum-work neighbor. Every other normalized row has at least 24 violations. This bound is sharp.

**Proof.** Use the four original nearest charts only to verify a candidate and prove uniqueness against every other weight vector. The [finite certificate](stability.py) checks the following counts separately at all 121 centers.

1. The equal-weight candidate has zero violations. Among leaves held by exactly two of the four candidate neighbors, four pair patterns occur on 40 center-held leaves each. The other two pair patterns occur on 24 center-absent leaves each. Complementary pairs have the same center status.
2. Suppose at most 23 violations. Discard them. Average the inequality p ≥ 1/2 over the survivors of each of the four held groups and sum the four averages. The result must be at least 2. Every nearest chart contributes coefficient exactly 2 because it occurs in two of the four groups.
3. Each other chart has original hit counts across the four groups either (40,0,0,0) up to permutation or at most 16 each and at most 48 in total. The first case gives coefficient 1. In the second case let h be its count in a group from which d leaves were discarded. Its fraction is at most h/(40−d). The excess over h/40 is at most (16/40)d/17. Summing gives at most 48/40 + (16/40)(23/17) = 148/85 < 2. A normalized nonnegative mixture reaching 2 must give all such outside charts zero weight.
4. Every surviving held pair now has weight at least 1/2. Its complement does too, so each has exactly 1/2. Each absent pair still has a surviving leaf and must have weight at most 1/2. These two pairs are complements, so equality holds there as well. All six pair sums equal 1/2, forcing every weight to be 1/4. Equal weight on just one absent-pattern pair realizes exactly 24 violations. QED.

This is an inverse characterization. The stability condition is a proposed physical premise. No archived rule identified here requires minimizing the count, computing the weights, or executing any improving move. Signed weights, self-couplings, leaf-dependent weights and quantum generators are outside the theorem.

## 3. What the withdrawals reveal

For each of the [repeated three-source histories](https://github.com/proteinfoldingengine/WetLabEngine/blob/9d3177936c371699ade52b1bc4e1d44679caae40/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/classes.py), exactly 12 leaf columns change. At a fixed chart each changed column can alter the violation count by at most one for any fixed weight vector. Every competing weight row therefore retains at least 12 violations. The original row has at most eight, so it remains the unique minimizer of the count from the current data alone.

Across 4,760 preparations the [exact results](stability.txt) show 24 strict violations per preparation. The maximum at any one chart is four in 4,524 preparations and eight in 236. Each violation is a held leaf withdrawn by a neighboring chart. The work between the source and that affected chart is 704 or 720 in every case. The instantaneous global minimum is 688. For sources {0,1,66} in arm A, withdrawal at 0 leaves strict violations at 111 and 120, while the current cheapest links from 0 go to 12 and 21.

Thus the original neighborhood can be recovered even from these altered records under the proposed criterion. The calculation registers a possible local change. It supplies no dynamical law for an actual response, no guaranteed local access to the weights and no established physical energy.

## 4. Can a group even tell whether it is still globally cheapest?

[Operations replay](operations.py) · [outputs](operations.txt). Start in arm A with sources {0,1,66}. In a separate component, chart 1 withdraws leaf 54 or 42 with chart 11 as the second holder. Both choices pass the [archived atomic rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/9d3177936c371699ade52b1bc4e1d44679caae40/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L23-L27) on the same initially minimum pair. Both reduce summed work over the atlas by 288.

| Choice | Global minimum | Work of (0,12) | Is (0,12) a minimum? |
|---|---:|---:|---|
| 54 | 688 | 688 | Yes |
| 42 | 684 | 688 | No |

All three charts {0,12,21} keep identical rows and identical incident work to all 121 charts between alternatives. Even observing every one of those incident numbers cannot determine the correct global-minimum bit. A prior common state or identical local memory cannot help without information about the remote choice. This rules out exact recognition from those inputs. It does not rule out a nonlocal law, an externally enforced graph, or a rule that permits only some minimum edges and stays idle otherwise.

## 5. Does existing chart code depend on nonminimum relationships?

In the [PR 169 setup](https://github.com/proteinfoldingengine/WetLabEngine/blob/d634420482b634c6d23304ae63be7a190561e5a0/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/equal_population_receiver_writes/RESULT.md), change only the four withdrawals at chart 0. The two complete endpoint work tables agree. With the same supplied eleven-chart cover, withdrawing 278 at chart 15 fails union preservation in A and succeeds in B. Chart 0 supplies the sole other holder within the cover in B. In the entire atlas other holders remain in both alternatives.

The [original writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/9d3177936c371699ade52b1bc4e1d44679caae40/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/producer.py#L5-L32) leaves chart 15 with 129 versus 128 leaves at contraction, before the numerical anchors. Recomputing every global minimum edge through edit 1,231 in both runs, even the union of all these edges confines 15 to {5,15}, away from chart 0. The result also holds with two additional sources fixed in arm A. This second mixed comparison is a control outside the repeated-arm pair. The terminal covers coincide. The effect is an implemented dependence on the specified cover, with priority and invocation supplied. It establishes no direct physical exchange, permanent record or violation of a fundamental locality principle.

## Reproduction

From this folder run each command in a separate Python 3.11 process with assertions enabled. [Input verification](inputs.py) checks Git blob identities for the [four geometry modules](sources.json) at e61d5b0e827f7b412824ad46021e2ad6cc6f7875 and the [seven sibling inputs](https://github.com/proteinfoldingengine/WetLabEngine/blob/9d3177936c371699ade52b1bc4e1d44679caae40/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/pins.json). The sibling classes.py prints preliminary checks. Its optional comparison with the original JSONL is outside this run.

```sh
set -eo pipefail
for test in strict symmetry stability operations
do
  python3 "$test.py" | diff - "$test.txt"
done
```

**Next discriminating test.** Determine whether any inherited operation preserves or consumes the original stabilizing neighborhood after an edit, without receiving the old links, computing trial moves globally, or being told to relax. A rule cannot be credited with selecting its own inputs simply because those inputs can be recovered mathematically.
