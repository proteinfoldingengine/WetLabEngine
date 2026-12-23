# Recovery Batch 67 · Minimal state of the disk update

## How much memory does the disk need?

Two running traces per particle suffice alongside positions and full-step velocities. Recomputing the accelerations matched 900,000 particle positions and trace pairs exactly. With freely initialized positive traces, exact prediction of two successive labeled radius vectors requires 600 continuous hidden coordinates in the worst case. Separately, constructed collinear starts with zero traces yield at least 2³⁰⁰ possible next radius vectors from one identical visible snapshot. That requires at least 300 bits of fixed-length hidden information for exact prediction on those starts. The minimum for the rotating-disk sampler is open. Neither result establishes a physical memory effect.

**What can be discarded?** The history of every past position is unnecessary. At the end of a step the current positions and two traces determine the accelerations. The difference between successive baseline accelerations drives the next trace update. The replay compared ten runs of 300 particles over 300 steps against a fresh execution of the archived code.

| Starting conditions | What the predictor must recover | Result |
|---|---|---|
| Freely chosen traces near a constructed state | Each particle’s radius at the next two steps | Exactly 600 hidden real coordinates for a continuous encoding on the extended domain |
| Empty traces, specially chosen positions and velocities | Each particle’s next radius | At least 300 hidden bits for a fixed-length code |
| Archived random disk sampler | Full evolution | Two traces per particle suffice. Minimality remains open. |

**Why two traces matter.** Slow and fast filters respond differently to a change in acceleration. For a constructed disk with 300 particles, the next two radius vectors distinguish all nearby changes to the 600 trace values, with positions and velocities fixed. A separate finite-difference calculation found rank 600 at both couplings. The proof establishes local distinguishability in real arithmetic.

**How one snapshot hides many histories.** Give each particle a choice of arriving from slightly inside or outside its target radius. Solve from the innermost particle outward because later particles cannot affect the mass enclosed at earlier ranks. Each choice can be made while keeping every position and full-step velocity identical at step one. The next radii reveal the choices. This extends the two-start example from Batch 66 to 300 independent binary choices.

**Limits of the result.** The two bounds concern different starting conditions and different measures of information. The zero-start proof relies on the model’s positive denominator offset and exact arithmetic. Four high-precision sign patterns at each coupling illustrate the construction, with some offsets near 1.6 × 10⁻¹² simulation units. The induction covers all sign patterns. These examples lie outside the rotating-disk sampler and do not establish distinguishability at observational precision.

[Zero-start proof](ZERO.md) · [Zero-start check](zero67.py) · [High-precision output](zero67.txt) · [Finite-difference control](fd.py) · [Control output](fd.txt) · [Proof](PROOF.md) · [Manifest](sources.json) · [Replay](state67.py) · [Output](state67.txt). Run the copied state67.py from trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas and NumPy. The archived runner is loaded up to the sweep loop. This supplement adds no numbered texts.

[Independent review](GROK_REVIEW.md)
