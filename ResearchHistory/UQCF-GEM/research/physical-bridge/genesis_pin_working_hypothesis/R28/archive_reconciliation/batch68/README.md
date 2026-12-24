# Recovery Batch 68 · Original rotating disks

## Can the original disks hide different futures?

At each fixed coupling, all 1,505 labeled radius vectors in the five archived rotating-disk runs were distinct, including initialization. No identical full positions and velocities led to different futures in this replay. Clearing both traces while holding positions and full-step velocities fixed changed the next radius vector in all 2,990 interior tests. This intervention shows dependence on the programmed traces. It does not supply two naturally reached histories or establish a physical effect.

**How we checked.** We recorded the archived v4 update after the final half kick of each step for steps 1–300 and included step zero. Exact row comparisons tested labeled positions, radii and positions with velocities separately. At each coupling this covers 1,131,760 pairs, including different times. The terminal snapshot is included only in uniqueness checks. No time, seed or trace enters the comparison.

**An independent way to distinguish runs.** A radial kick adds a multiple of position to velocity and a drift adds a multiple of velocity to position. Both preserve each particle’s signed angular momentum x vᵧ − y vₓ in exact arithmetic. For particle zero the smallest between-seed gap exceeded 0.138, while the largest drift was below 1.5 × 10⁻¹⁴. Within each run a particle chosen at maximum initial radius advanced strictly in unwrapped angle, by less than 2.92 radians total. It never completed a turn. These two checks distinguish full snapshots across seeds and within runs respectively.

**What changes the answer?** Using the same seed with different couplings gives identical first-drift positions and traces, but different full velocities and different second positions. This changes a supplied parameter. In the separate reset test we kept the coupling fixed, set both traces to zero just before the next half kick and recomputed acceleration. The median one-step RMS radius difference across 300 particles was 0.0000736 at β = 3.2 and 0.0000825 at β = 3.4 in simulation units. Each run contributed steps 1–299.

**Limits.** A lookup keyed by current labeled radii and coupling could reproduce this finite record. That says nothing about generalization to unseen starts. 

**Separate argument outside the independent replay.** In the ideal continuous sampler, conditional on initial radii and ranks, a particle’s angular momentum is a nonzero scale times a Gaussian speed multiplier. Two independently sampled disks therefore almost surely differ in this invariant. This probability statement leaves exceptional pairs, within-run recurrence beyond the replay, finite pseudorandom seeds and coarser observables unresolved. Batch 67’s constructed starts remain outside the original sampler.

[Runner](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep.py) · [Seed table](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep.csv) · [Replay](audit68.py) · [Results](output.txt)

Run `python audit68.py` from the linked archive checkout with NumPy and pandas. The two snapshot insertions leave the integration unchanged.

[Independent review](GROK_REVIEW.md)
