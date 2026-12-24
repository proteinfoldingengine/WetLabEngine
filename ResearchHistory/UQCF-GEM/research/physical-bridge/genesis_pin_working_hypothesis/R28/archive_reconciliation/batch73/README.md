# Batch 73 · What geometry does the order force?

**Answer.** The finite order constrains which geometries can represent it under a specified rule. The order leaves even a nearest neighbor undecided. This is a conditional reconstruction test. The archive supplies events, time orientation and a flat causal cone. It does not show that information must generate spacetime.

## A lower bound from the archived order

Use the default seed 337 of the causal slice verifier with all 380 events retained, distinct times and speed c = 2. The matrix is already transitively closed. Among 34,825 ordered pairs the code finds the induced order A = (0, 1, 3), B = (134, 93, 117). Each Aᵢ precedes exactly the two Bⱼ with j different from i within these six events. No other pairs are comparable there.

For distinct events in flat one-space, one-time geometry, the rule |Δx| ≤ cΔt is coordinatewise order in ct+x and ct−x. Each missing diagonal Aᵢ to Bᵢ needs a strict reversal in at least one coordinate. One coordinate cannot reverse two diagonals because the two cross relations would imply Bᵢ < Aᵢ ≤ Bⱼ < Aⱼ ≤ Bᵢ in that coordinate. Three reversals require more than two coordinates. Hence any faithful flat cone realization needs at least two spatial dimensions. This is a standard order-dimension obstruction. It does not determine whether the full order admits two spatial dimensions.

For the six-event pattern alone take time 0 positions (3,0), (−2,3), (−2,−h), and their negatives at time 5 with unit speed. Both h=3 and h=4 work, with initial squared distances {34,34,36} and {34,41,49}. The smallest possible spatial dimension for this pattern is exactly two and its distances are nonunique.

**Continuous family.** With the same coordinates, the three off-diagonal squared distances are 10, 1+h² and 16+(3−h)². Each must be at most 25. The three diagonal squared distances are 36, 52 and 16+4h². Each must exceed 25. Together these conditions are exactly 3/2 < h ≤ √24. The last cross condition gives 0 ≤ h ≤ 6. The upper endpoint is a lightlike pair under the inclusive rule. For example h=24/5 gives 601/25 < 25 for the largest cross square. The two layers have equal times within each layer, unlike the original 380-event sample. For interior h, all comparisons are strict, so small distinct time perturbations preserve the pattern. Varying h changes the distance 3+h between the second and third early events. This continuum concerns the six-event pattern alone.

## Same 380-event order, different nearest neighbor

On the 57-event rank slice containing event 3, shift only its position toward 21 and away from 14 by 90% of its minimum absolute cone margin. Keep all times and the unit cube. Distances to 14 and 21 change from 0.265880 and 0.266503 to 0.266743 and 0.265647. The nearest Euclidean neighbor switches from 14 to 21. Their successor counts differ (243 and 238). A symmetry cannot exchange them. Changing only the neighbor readout to Manhattan distance yields event 40 in both realizations. The replay verifies every one of the 72,010 unordered pairs in each realization and both strict nearest-neighbor comparisons using integers for the stored binary coordinates. Every function of the labeled order alone therefore has the same input, including all interval counts, chain ranks and causal profiles.

## What the archives actually measured

Row 539 says stable embeddings often worked despite 100% hard failure. All 60 trials failed before multidimensional scaling (MDS). Five lacked a dimension estimate and 55 had fewer than 32 finite local matrix entries. This tests that pipeline, leaving the behavior of MDS with adequate distances open. The separate row 541 diagnostic uses its own sample. Rows 540–541 already document the failure.

The antichain verifier reproduces 92% pass and median neighbor precision 0.686. The signature sweep reproduces 78.75% pass. The code requests three embedding axes, accepts positive covariance and inserts −1 as the temporal block. On the fixed default order the same slice routines accept all nine slices with two, three or four requested axes and the signature test passes each time. The positive temporal sign fails that test by design. These are alternative proxy outputs, not demonstrated cone realizations. Correlated spatial information survives these caveats.

## Reproduction

Place [check73.py](check73.py) beside the four pinned files below. Run each file with Python and NumPy and compare [our controls](output.txt) and [four original sweeps](replays.txt). The two nearest-neighbor realizations use the archived generation rule and a new perturbation. No assertion of physical dimensionality or novelty.

- [causal_slice_lorentzian_metric_verifier.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/causal_slice_lorentzian_metric_verifier.py)
- [antichain_spatial_geometry_verifier.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/antichain_spatial_geometry_verifier.py)
- [order_distance_embedding_verifier.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/order_distance_embedding_verifier.py)
- [order_distance_failure_diagnostic.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/order_distance_failure_diagnostic.py)

## Screening ledger

Zero-based inventory rows. Only the four runs identified above were replayed. Other percentages describe the archived reports.

- 387 · [ANTICHAIN_SPATIAL_GEOMETRY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ANTICHAIN_SPATIAL_GEOMETRY.md) — Causal profiles define an adjacency candidate.
- 388 · [ANTICHAIN_SPATIAL_GEOMETRY_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ANTICHAIN_SPATIAL_GEOMETRY_VERIFIER_SUMMARY.md) — 92% pass, median precision 0.686. Replayed.
- 405 · [CAUSAL_CONTINUUM_REINTEGRATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_CONTINUUM_REINTEGRATION.md) — Continuum synthesis is conditional on the simulation.
- 406 · [CAUSAL_INTERVAL_GEOMETRY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_INTERVAL_GEOMETRY.md) — Interval scaling supplies a volume proxy.
- 407 · [CAUSAL_INTERVAL_GEOMETRY_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_INTERVAL_GEOMETRY_VERIFIER_SUMMARY.md) — 87.5% pass, median estimated dimension 2.598.
- 408 · [CAUSAL_ORDER_DERIVATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_ORDER_DERIVATION.md) — Update order supplies the proposed orientation.
- 409 · [CAUSAL_SET_RECONSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SET_RECONSTRUCTION.md) — Switches from distances to chains and profiles.
- 410 · [CAUSAL_SET_RECONSTRUCTION_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SET_RECONSTRUCTION_VERIFIER_SUMMARY.md) — 95% structural pass, no unique metric test.
- 411 · [CAUSAL_SLICE_CLOSURE_AUDIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SLICE_CLOSURE_AUDIT.md) — Records the failed embedding and open assumptions.
- 412 · [CAUSAL_SLICE_CURVATURE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SLICE_CURVATURE.md) — Slice variations serve as curvature proxies.
- 413 · [CAUSAL_SLICE_CURVATURE_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SLICE_CURVATURE_VERIFIER_SUMMARY.md) — 80% pass for diagnostics only.
- 414 · [CAUSAL_SLICE_LORENTZIAN_METRIC.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SLICE_LORENTZIAN_METRIC.md) — Zero shift and negative temporal term chosen.
- 415 · [CAUSAL_SLICE_LORENTZIAN_METRIC_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_SLICE_LORENTZIAN_METRIC_VERIFIER_SUMMARY.md) — 78.75% pass, median signature fraction 1. Replayed.
- 468 · [EMERGENT_METRIC_MAP.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/EMERGENT_METRIC_MAP.md) — Coordinates, weights and adjacency supplied.
- 469 · [EMERGENT_METRIC_MAP_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/EMERGENT_METRIC_MAP_VERIFIER_SUMMARY.md) — 86.67% pass conditional on inputs.
- 538 · [ORDER_DISTANCE_EMBEDDING.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_DISTANCE_EMBEDDING.md) — Proposes local multidimensional scaling.
- 539 · [ORDER_DISTANCE_EMBEDDING_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_DISTANCE_EMBEDDING_VERIFIER_SUMMARY.md) — 100% hard failure contradicts favorable interpretation. Replayed.
- 540 · [ORDER_DISTANCE_FAILURE_ANALYSIS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_DISTANCE_FAILURE_ANALYSIS.md) — Recognizes incomplete distances.
- 541 · [ORDER_DISTANCE_FAILURE_DIAGNOSTIC_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_DISTANCE_FAILURE_DIAGNOSTIC_SUMMARY.md) — Median local missingness 0.96875. Diagnostic replayed separately.
- 542 · [ORDER_ONLY_METRIC_RECONSTRUCTION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_ONLY_METRIC_RECONSTRUCTION.md) — Tests chain and interval observables.
- 543 · [ORDER_ONLY_METRIC_RECONSTRUCTION_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ORDER_ONLY_METRIC_RECONSTRUCTION_VERIFIER_SUMMARY.md) — 88.75% pass, median order-distance correlation 0.954.
- 548 · [PERIODIC_METRIC_CURVATURE_REFERENCE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/PERIODIC_METRIC_CURVATURE_REFERENCE.md) — Supplies a conformal torus reference.
- 549 · [PERIODIC_METRIC_CURVATURE_REFERENCE_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/PERIODIC_METRIC_CURVATURE_REFERENCE_VERIFIER_SUMMARY.md) — Local distance approximation used.
- 550 · [PERIODIC_METRIC_DISTANCE_FAILURE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/PERIODIC_METRIC_DISTANCE_FAILURE.md) — Weak reference diagnostic limits estimator inference.

[Independent review and limits](GROK_REVIEW.md) · [Review ledger](review-status.json)
