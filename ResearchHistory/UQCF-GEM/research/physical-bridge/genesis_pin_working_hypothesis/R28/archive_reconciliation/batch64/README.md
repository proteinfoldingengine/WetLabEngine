# Recovery Batch 64 · Structural diagnostics

## Did coherence add information beyond the supplied profiles?

Rounds 4–5 compute Bridge from ordered radii, baryonic velocity components and fixed model choices. Round 9 displacement summarizes model outputs, while selectivity and transport asymmetry reuse the measured residual correlation. Removing both observation-dependent features reduced five-fold out-of-fold R² for that correlation from 0.188 to 0.057 and for RMSE improvement from 0.282 to −0.285 across 175 galaxies. Adding displacement to the original seven features raised residual-class macro F1 from 0.434 to 0.632. Adding the two modeled outer velocity increments instead scored 0.645. Across 20 matched reshuffles, adding displacement on top of those increments improved mean macro F1 by 0.0031. The tests identify no separately measured physical contribution from coherence.

**What changes when the observations change?** We reproduced the archived indices from the three recovered galaxy files. Across all 147 radii together we reflected the observed speed about the baryonic prediction as a mathematical control. The Bridge speeds and displacement indices stayed fixed. Selectivity reversed sign in all three galaxies. This intervention tests the code and makes no claim that the altered observations are physical.

**What was the model given?** Displacement is the ratio of the mean outer velocity increments from Bridge and standard MOND, weighted by the mean slow-memory fraction with small numerical offsets. The two memory filters run along the ordered radius samples. Selectivity divides the correlation being predicted by the mean outer Bridge increment plus a small offset. Multiplying back recovers the correlation across all 175 rows to within 5 × 10⁻¹⁵. Transport asymmetry also contains the correlation. Holding out galaxies cannot prevent a held-out row from carrying its own answer.

| Inputs | Correlation R² | RMSE gain R² | Class macro F1 |
|---|---:|---:|---:|
| Original seven | 0.017 | 0.004 | 0.434 |
| All twelve | 0.188 | 0.282 | 0.715 |
| Remove selectivity and transport | 0.057 | −0.285 | 0.641 |
| Original seven plus displacement | 0.009 | −0.187 | 0.632 |
| Original seven plus persistence and buildup | 0.069 | 0.077 | 0.584 |

The last two rows isolate different summaries. Adding displacement to persistence and buildup lifts class F1 from 0.584 to 0.641 but worsens the two regression scores. Negative pooled R² means larger squared error than predicting the sample mean. The classes themselves use observed sign agreement, correlation and a threshold on modeled outer support. Their predictability is partly tied to how the labels were defined. These are exploratory comparisons on the archived split. No fresh survey or independent coherence measurement was introduced.

**Can simpler inputs do the same job?** With the seven original features, adding the two modeled outer velocity increments directly scored 0.645 macro F1 on the archived split, compared with 0.632 for adding displacement. Adding displacement as well reached 0.648. Across 20 alternative five-fold shuffles, mean scores were 0.429 for the original seven, 0.626 with displacement, 0.636 with both increments, and 0.639 with both increments and displacement. Compared with using both increments and the original seven features, adding displacement improved macro F1 in 14 shuffles, tied in one and lowered it in five. The same galaxies recur across shuffles. This checks sensitivity to the split, without providing independent replications. A nonlinear combination can help a linear classifier even when it supplies no new measurement.

[Manifest](sources.json) · [Replay](audit.py) · [Output](audit.txt). Run the copied audit.py from the root of trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas, NumPy, scikit-learn 1.8 and matplotlib. The regression and classification use the saved table and original five-fold functions. Three raw galaxy files check the feature construction. This supplemental replay adds no inventory rows.

[Independent review](GROK_REVIEW.md)
