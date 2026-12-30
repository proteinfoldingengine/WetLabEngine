# Batch 74 · The 380-event order needs exactly three spatial dimensions

**Scope.** A realization assigns distinct spacetime points to events and preserves every relation in both directions. The rule is Δt > 0 and Euclidean distance ≤ cΔt with a common constant c > 0 in flat space. All positions and times may change. Missing relations matter. This conclusion concerns one finite synthetic order under this rule. It does not derive the rule, physical space, time or a unique metric.

## A certificate using only 15 events

In the [Batch 73 generator](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/causal_slice_lorentzian_metric_verifier.py), seed 337, all events retained, select targets A–E = 286, 273, 260, 256, 229. For each pair there is a witness reaching exactly that pair **among these five**.

| Pair | AB | AC | AD | AE | BC | BD | BE | CD | CE | DE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Earlier event | 192 | 149 | 140 | 111 | 180 | 212 | 189 | 204 | 171 | 200 |

There are exactly 20 relations among these 15 events. The certificate was found by sampling five-element antichains in the reversed order and testing pair intersections. Its verification is deterministic.

## Why the plane is impossible

Suppose there is a planar spatial realization. Draw each target at its spatial position. Join each pair by the polygonal path from the first target through its witness to the second target. This draws the complete graph on five vertices, K₅. Target positions are distinct since the targets are incomparable. The [planar crossing theorem, Skopenkov et al., Theorem 1.4.1](https://armj.math.stonybrook.edu/pdf-Springer-final/019-0128.pdf#page=10) guarantees that two edges with no shared endpoint intersect, including degenerate drawings.

Let q be such a spatial intersection. It lies on a leg from witness w to target i, and on a leg from witness v to target j of the other pair. The earliest arrivals at q are t(w)+|w−q|/c and t(v)+|v−q|/c, using spatial distances. Suppose w arrives no later than v, swapping the names if needed. Then

    t(w) + |w−j|/c ≤ t(w) + (|w−q|+|q−j|)/c
                    ≤ t(v) + (|v−q|+|q−j|)/c
                    = t(v) + |v−j|/c ≤ t(j).

Thus w also reaches j. Equality of arrival times at q causes no problem. If t(w)=t(j), the inequality forces coincident spacetime points, excluded by injectivity. But j is outside w’s designated pair. This contradiction excludes the plane and any lower dimension. No simultaneity assumption or fixed original time assignment was used.

**Prior result.** Edward R. Scheinerman’s [A Note on Planar Graphs and Circle Orders](https://doi.org/10.1137/0404040) characterizes planar graphs by disk containment representations of their vertex-edge incidence orders. Reverse the 15-event order. The five targets become vertices below the ten pair witnesses, exactly the incidence order of K₅. In any proposed planar realization, assign each event a disk centered at its position with radius R−ct, choosing R above every ct. Proper containment is precisely reversed causal reachability, including internal tangency. This contradicts the characterization because K₅ is nonplanar. The contribution here is finding and verifying the certificate inside the archived order. The general obstruction is established mathematics.

## Why three suffice

[events.txt](events.txt) contains t,x,y,z as integers in units of 2⁻⁵³, indexed from zero. At c=2 compare 4Δt² with Δx²+Δy²+Δz². All 72,010 pairs have strict margins. The 34,825 positive comparisons match the archived matrix exactly. This provides the upper bound and makes the minimum three. Batch 73’s distinct nearest neighbors remain possible in that dimension.

Run `python check74.py` with [the verifier](check74.py) and the integer table. Add `--archive` with NumPy and the pinned generator alongside it to check the full table against the original. [Output with --archive](output.txt). The program verifies the finite premises. The crossing argument supplies the impossibility proof.

## What happens when one witness is removed?

Removing any one pair witness makes the remaining 14-event pattern realizable in the plane. This conclusion applies only to the selected pattern. The other 365 events may impose additional restrictions. Grok reported a planar control. We independently constructed [a separate integer example](deletion74.py) by numerical search followed by exact verification. With the DE witness omitted, it has 18 relations, 73 incomparable pairs and no ties at unit speed. Relabeling the five targets covers every single witness deletion. This does not establish the smallest possible obstruction.

The crossing argument uses the triangle inequality and additivity along a straight segment. Thus the lower bound also works for any one fixed norm on the plane. The archived upper bound uses Euclidean distance.

## Historical screening

The following report readings are separate from the new proof. Percentages are archived results. Neither a sign inserted in a metric nor a high structural pass rate establishes independent recovery of the underlying field. In particular, both shift diagnostics report low median hidden correlations. Their samples differ.

- 380 · [ADM_FULL_OPERATOR_KINETIC_ACTION_RESULT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_FULL_OPERATOR_KINETIC_ACTION_RESULT.md) — Kinetic term from graph operator, spatial calibration retained.
- 381 · [ADM_FULL_OPERATOR_KINETIC_ACTION_TEST.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_FULL_OPERATOR_KINETIC_ACTION_TEST.md) — Prepared test instructions, no score here.
- 382 · [ADM_KINETIC_TERM_EXTRINSIC_CURVATURE_TEST.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_KINETIC_TERM_EXTRINSIC_CURVATURE_TEST.md) — Time-dependent conformal reference prescribed.
- 383 · [ADM_KINETIC_TERM_EXTRINSIC_CURVATURE_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_KINETIC_TERM_EXTRINSIC_CURVATURE_VERIFIER_SUMMARY.md) — Analytic reference check only.
- 384 · [ADM_PROXY_STATUS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_PROXY_STATUS.md) — Controlled action proxy still calibrated.
- 385 · [ADM_SPATIAL_ZERO_MODE_RECOVERY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_SPATIAL_ZERO_MODE_RECOVERY.md) — Volume-mean curvature prediction diagnostic.
- 386 · [ADM_SPATIAL_ZERO_MODE_RECOVERY_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/ADM_SPATIAL_ZERO_MODE_RECOVERY_VERIFIER_SUMMARY.md) — Mean degree fit R² 0.99994 across controlled amplitudes.
- 399 · [Bianchi_ADM_CONSERVATION_PROXY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/Bianchi_ADM_CONSERVATION_PROXY.md) — Exchange residual does not prove covariant conservation.
- 400 · [Bianchi_ADM_CONSERVATION_PROXY_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/Bianchi_ADM_CONSERVATION_PROXY_VERIFIER_SUMMARY.md) — 88.33% pass on proxy.
- 401 · [CAUSAL_ADM_FIELD_EQUATION_PROXY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_ADM_FIELD_EQUATION_PROXY.md) — Weak-memory field equation proxy.
- 402 · [CAUSAL_ADM_FIELD_EQUATION_PROXY_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_ADM_FIELD_EQUATION_PROXY_VERIFIER_SUMMARY.md) — 100% proxy pass only.
- 403 · [CAUSAL_ADM_VARIATION_TARGET.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_ADM_VARIATION_TARGET.md) — Finite-difference variation over assumed action.
- 404 · [CAUSAL_ADM_VARIATION_TARGET_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CAUSAL_ADM_VARIATION_TARGET_VERIFIER_SUMMARY.md) — 100% variation pass.
- 446 · [CONTINUUM_LIMIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT.md) — Continuum loading assumptions. Row 453 repeats this blob.
- 447 · [CONTINUUM_LIMIT_CL2_PATCH.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_CL2_PATCH.md) — CL2 loading patch.
- 448 · [CONTINUUM_LIMIT_CLOSURE_STATUS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_CLOSURE_STATUS.md) — Microscopic time order open.
- 449 · [CONTINUUM_LIMIT_CLOSURE_STATUS_V2.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_CLOSURE_STATUS_V2.md) — Revised status tracks failed route.
- 450 · [CONTINUUM_LIMIT_FINAL_INTEGRATION_PATCH.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_FINAL_INTEGRATION_PATCH.md) — Conservation remains conditional.
- 451 · [CONTINUUM_LIMIT_MASTER_INDEX.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_MASTER_INDEX.md) — Coefficient derivation outstanding.
- 452 · [CONTINUUM_LIMIT_REPO_UPDATE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/CONTINUUM_LIMIT_REPO_UPDATE.md) — Tracks earlier embedding failure.
- 476 · [GEOMETRIC_GR_OBLIGATIONS_REFOCUS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/GEOMETRIC_GR_OBLIGATIONS_REFOCUS.md) — Action convergence obligations.
- 482 · [GRAPH_TO_CONTINUUM_CURVATURE_LIMIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/GRAPH_TO_CONTINUUM_CURVATURE_LIMIT.md) — Refinement instability.
- 483 · [GRAPH_TO_CONTINUUM_CURVATURE_LIMIT_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/GRAPH_TO_CONTINUUM_CURVATURE_LIMIT_VERIFIER_SUMMARY.md) — Sphere median matches calibration but variation stays high.
- 508 · [LAPSE_SHIFT_CLOSURE_STATUS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/LAPSE_SHIFT_CLOSURE_STATUS.md) — Shift still diagnostic.
- 509 · [LAPSE_SHIFT_DERIVATION.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/LAPSE_SHIFT_DERIVATION.md) — Rank spacing and density as lapse inputs.
- 510 · [LAPSE_SHIFT_DERIVATION_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/LAPSE_SHIFT_DERIVATION_VERIFIER_SUMMARY.md) — 93.33% pass yet median hidden shift correlation −0.0975.
- 520 · [LORENTZIAN_SIGNATURE_MAP.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/LORENTZIAN_SIGNATURE_MAP.md) — Signed intervals supplied.
- 521 · [LORENTZIAN_SIGNATURE_MAP_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/LORENTZIAN_SIGNATURE_MAP_VERIFIER_SUMMARY.md) — 94% pass conditional on time orientation.
- 560 · [SLICE_ALIGNMENT_AND_SHIFT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/SLICE_ALIGNMENT_AND_SHIFT.md) — Cross-slice profile matching and alignment.
- 561 · [SLICE_ALIGNMENT_AND_SHIFT_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/SLICE_ALIGNMENT_AND_SHIFT_VERIFIER_SUMMARY.md) — 86% pass yet median hidden shift correlation 0.07465.
- 562 · [SPATIAL_GRAPH_CURVATURE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/SPATIAL_GRAPH_CURVATURE.md) — Spatial curvature proxy.
- 563 · [SPATIAL_GRAPH_CURVATURE_VERIFIER_SUMMARY.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/package17_bundle/SPATIAL_GRAPH_CURVATURE_VERIFIER_SUMMARY.md) — 90% proxy pass without convergence proof.

[Independent review and limits](GROK_REVIEW.md) · [Review ledger](review-status.json)
