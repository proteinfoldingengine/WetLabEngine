# Recovery Batch 63 · SPARC comparator audit

## Which model fits the same three galaxies best?

Across the same three SPARC galaxies, Bridge reduced mean per-galaxy root mean square error from 39.058 to 33.449 km/s. The archived standard MOND implementation reached 15.461 km/s and had lower error than Bridge in every galaxy. With a split at each median radius, Bridge improved on the baryonic baseline in all three outer regions but worsened the inner fit in NGC 2403 and NGC 3198. For NGC 3198 the inner result reverses when the first 25 measurements are included instead of 22. These comparisons use fixed archived conventions and reused data. They establish neither a physical effect of coherence nor a ranking across the full survey.

| Galaxy | Baryonic | Bridge | Simple MOND | Standard MOND | Empirical RAR |
|---|---:|---:|---:|---:|---:|
| NGC 2403 | 37.896 | 33.024 | 19.387 | 9.156 | 18.330 |
| NGC 3198 | 37.606 | 31.970 | 36.021 | 22.352 | 34.982 |
| NGC 6503 | 41.673 | 35.352 | 25.181 | 14.875 | 24.338 |
| Mean | 39.058 | 33.449 | 26.863 | 15.461 | 25.884 |

Each cell gives velocity RMSE in km/s. MOND denotes modified Newtonian dynamics and RAR the radial acceleration relation. The runner squares each gas, disk and bulge velocity and uses 3,700 (km/s)²/kpc for the MOND and RAR acceleration scales. We left the parameters unchanged. Setting every measured velocity to zero left all five curves unchanged at fixed inputs.

**Where the gain came from.** Splitting each galaxy at its median sampled radius, with the median included in the inner region, gives Bridge outer errors of 46.418, 43.096 and 44.729 km/s in table order. Standard MOND gives 3.119, 22.525 and 12.477. In NGC 3198 Bridge still beats simple MOND and empirical RAR over the whole curve.

Pooling the 147 points gives 33.228 km/s for Bridge and 15.311 for standard MOND. The same ordering survives dividing residuals by the listed velocity errors within each galaxy. These are descriptive comparisons. The three galaxies were used in earlier parameter comparisons and the 175-galaxy summary only checks the baryonic and Bridge columns.

**Boundary check.** Grok challenged the choice of the median. For NGC 3198, Bridge's inner RMSE exceeded the baseline by 0.463 km/s through row 22 and 0.037 through row 24. Through row 25 it was 0.616 km/s lower. This split is a new diagnostic. The whole-curve comparison uses every row and is independent of the boundary. The MOND and RAR columns were recomputed from the archived code. We found no saved outputs for those columns in the reviewed packet.

[Manifest](sources.json) · [Replay](check.py) · [Output](check.txt). Run the copied check.py from the root of trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas, NumPy and matplotlib. The median split is a new diagnostic. This supplementary replay adds no numbered inventory rows.


[Independent review](GROK_REVIEW.md)
