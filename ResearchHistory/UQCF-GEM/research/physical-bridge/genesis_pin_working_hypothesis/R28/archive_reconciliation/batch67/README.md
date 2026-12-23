# Recovery Batch 67 · Minimal state of the disk update

## How much memory does the disk need?

The v4 disk needs no stored trajectory or acceleration cache at full-step boundaries. Current positions, velocities and two running traces per particle suffice. The reduced implementation matched 900,000 particle positions and trace pairs exactly. For freely initialized positive traces, two successive labeled radius vectors locally distinguish all 600 trace coordinates. No smaller continuous hidden-state encoding can predict both exactly on that domain. The minimum for disks initialized with zero traces remains open.

**What can be discarded?** The code can reconstruct both accelerations from the current positions and the two traces. It updates the traces using the change in baseline acceleration during the next drift. The replay compared ten runs of 300 particles over 300 steps with the original code.

**Why keep both traces?** A single snapshot can conceal differences in the two filters. The slow and fast traces respond differently at the next update. In a constructed example, two future radius measurements per particle separate nearby trace states even when all current positions and velocities are fixed.

**What remains open?** The example allows the trace values to vary independently. The original simulations start both at zero. The dimension result concerns continuous, exact prediction over the larger state space. It does not establish an irreducible physical memory or a minimum number of bits.

The mathematical result uses real arithmetic. The finite replay checks the implementation separately.

[Proof](PROOF.md) · [Manifest](sources.json) · [Replay](state67.py) · [Output](state67.txt). Run the copied state67.py from trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas and NumPy. The archived runner is loaded up to the sweep loop. This supplement adds no numbered texts.
