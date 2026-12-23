# Recovery Batch 65 · Retained memory in a toy disk

## Did the disk simulation need memory to raise outer speeds?

The April 22 toy disk sweep reproduced all ten archived outer speed ratios. Nine exceeded one when each disk had its own radial bins. None exceeded one on 18 shared bins spanning each baseline–Bridge pair’s overlap. A fixed half-weight version retaining both force laws exceeded one in all ten runs on the original metric. Stored history changes the simulated acceleration at fixed position, but the reported increase does not uniquely identify memory or a physical effect of coherence.

**Why the comparison changes.** The code divides each final disk into 18 equal radial intervals. The baseline disks reached radii of 6.008–6.154 simulation units. The disks with memory reached only 4.041–4.716. Comparing bin numbers therefore compares different distances. We kept the final trajectories and recomputed the ratio of mean tangential speeds in the outer nine shared bins with data in both disks.

| Five seeds per coupling | β = 3.2 | β = 3.4 |
|---|---:|---:|
| Memory, original bins | 1.067 | 1.076 |
| Memory, pairwise overlap | 0.923 | 0.942 |
| Memory, common range of all four disks | 0.960 | 0.982 |
| Fixed weights, same four-disk range | 1.183 | 1.161 |
| Fixed after original first acceleration, same range | 1.173 | 1.162 |

With 10 or 20 paired bins, one run exceeded one in each case (1.0038 and 1.0041 respectively). These are exploratory grid choices. [Grid sensitivity replay](https://github.com/proteinfoldingengine/WetLabEngine/pull/539/files).

The four disks are the baseline, original Bridge and two controls. In that shorter shared range one of ten memory runs exceeded one. On a fixed grid from 0.2 to 6, all ten memory runs fell below one. The fixed-weight disk lacked outer coverage in one run. Changing the interval changes the question, and no grid recovers missing outer data.

**What survives without memory?** The control sets the slow fraction and retained weight to one half, keeping the supplied softened inverse-square and slower-decaying branches, the particle mass weighting and the coupling. It reproduces the direction of the original summary effect. The fixed disks contract farther, so this is no match to the full trajectories.

**What genuinely depends on history?** At the same position, with no current change in baseline acceleration, the update gives different accelerations for stored traces of a unit pulse at different lags. The filters are exponential sums of past acceleration changes. A rule using only the current position cannot distinguish these constructed states. The test supplies those histories and does not establish that two freely evolving disks reached the same state.

**A simpler reconstruction.** Every acceleration kick is parallel to position, and every drift is parallel to the intermediate velocity. Both preserve the planar cross product of position and velocity, the specific angular momentum. Thus each particle’s tangential velocity equals its initial specific angular momentum divided by its current radius. Across 12,000 endpoints (300 particles × four disks × ten runs, including repeated baselines), the largest absolute speed discrepancy was below 5 × 10⁻¹⁴ in simulation units. Memory can change the radii and which particles occupy each bin. This identity requires the final radii and the initial momenta. It does not predict the radial evolution.

[April 22 source deposit](https://github.com/proteinfoldingengine/WetLabEngine/commit/b1f2f98bd0baaf1be2edc5293f22a4cbd098d2cd). These are simulation units and five repeated seeds at two couplings. This audit covers the v4 sweep only.

[Manifest](sources.json) · [Replay](audit.py) · [Output](audit.txt). Run the copied audit.py from trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 using Python, pandas and NumPy. The replay imports archived functions up to the sweep loop. Output maximum radii follow the four-disk order. The single-particle test uses β = 3.2 and a unit pulse followed by zero or ten blank updates before the common final update. This supplement adds no numbered texts.

[Independent review](GROK_REVIEW.md)
