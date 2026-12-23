# Recovery Batch 66 · Radial evolution

## Can a simpler force reproduce radial evolution?

A two-coefficient force using only current positions approximated the v4 toy disk with 15.3% relative RMS radius error on four runs held out from fitting. It outperformed the step-dependent control (18.9%) and the original fitted constant (33.4%). Exact prediction across all constructed starts has a different limit. Two zero-trace starts can reach the same positions and full-step velocities, then separate. A different pair does so for incoming half-step velocities. Even the step number cannot resolve either pair. These examples lie outside the rotating-disk sampler. They establish a limitation of the specified visible state in a discrete simulation and do not establish physical memory.

**What was compared.** We replayed ten runs with 300 particles and 300 steps each. All 900,000 radii matched a fresh execution of the archived runner exactly. The archived CSV contains summary metrics. The trajectories were regenerated. Seeds 11, 22 and 33 at both couplings supplied the fit. Seeds 44 and 55 at the same couplings supplied 360,000 test radii. These are held out from fitting within a previously explored simulation.

| Replacement | Trajectory RMSE | Relative RMS | Final radius RMSE |
|---|---:|---:|---:|
| Baseline force | 1.194 | 52.5% | 0.975 |
| Half weight | 0.831 | 36.5% | 0.800 |
| Fitted constant 0.60 | 0.761 | 33.4% | 0.905 |
| Current-state linear rule | 0.870 | 38.2% | 0.860 |
| Step-dependent rule | 0.430 | 18.9% | 0.683 |
| Grok’s two-coefficient force | 0.349 | 15.3% | 0.403 |

**A stronger approximation.** Grok challenged the initial comparison by fitting two independent coefficients on the training runs. Its rule takes 0.2 times the baseline acceleration plus 1.8 times the slower-decaying disk-only acceleration, using the original softening. It reads positions and enclosed masses without a clock, stored traces or a coupling input. The coordinator reproduced the reported training RMSE of 0.360157 and test RMSE of 0.348503 at those coefficients. The largest individual error was 3.319 simulation units. The fit is exploratory and no global optimum is claimed.

Errors use particle identity and simulation distance units. Relative RMS divides trajectory RMSE by the RMS reference radius. The original comparison allowed the coupling as an input. Each evolves its own disk from the initial conditions. The constant minimizes training trajectory error on a 0.05 grid. The clipped linear rule estimates the fast fraction from radius transformed as r/(r+2), radial rank, signed and absolute radial velocity, tangential velocity and an intercept. It uses incoming half-step velocities after initialization and fits weights rather than trajectories.

**How far a clock gets.** A constant unit input gives idealized filter responses 1 − 0.97ᵏ and 1 − 0.75ᵏ. The fast response divided by their sum sets the mixing and mass weights from the step number alone. The first acceleration matches the original initialization. This uses an external clock. It captures part of the evolution yet misses individual radii by up to 3.56 units.

**What the restart proves.** We copied the visible disk at step 150 and recomputed the force with zero traces and previous baseline acceleration set to the current one. With the same position and full-step velocity, the next radius differed by more than 10⁻¹⁰ for every particle, with a largest change of about 0.000092. A deterministic rule seeing only the visible disk and step cannot return both answers. The reset supplies the alternative hidden state. The reset test alone cannot show that two uninterrupted histories meet.

**Two uninterrupted examples.** We placed 299 particles at distinct radii between 0.1 and 0.9, and an outer particle at or just inside radius 1. We chose initial velocities so the first drift places the particles at matching positions. Both disks start with empty memory. A continuity argument selects the outer offset so the velocities also match.

| Visible information shared by the pair | Meeting | Next outer radius difference |
|---|---:|---:|
| Positions and full-step velocities | Step 1 | 0.0000342683 |
| Positions, incoming half-step velocities and previous baseline accelerations | Step 2 | 0.0000024792 |

The second row uses different initial conditions from the first. Neither example gives the rule both velocity conventions together. The difference follows from the stored acceleration traces, even when the simulation step is supplied. This establishes a limit on exact prediction from those snapshots. A rule with additional state, or one restricted to the original sampled disks, faces a different test.

This test follows the Batch 65 angular momentum check. Knowing the final radius lets us reconstruct tangential speed. Predicting that radius is a separate task.

[Reviewer force replay](blend.py) · [Output](blend.txt). Run alongside radial.py. The final diagnostic is a coordinator check. For a rule with no coupling input the same seed gives one prediction for both couplings. Even their pointwise midpoint has RMSE 0.05164, the lower bound for any such common prediction on these test runs. This bound does not apply to rules supplied with the coupling.

[Full-step proof](COLLISION.md) · [Half-step proof](HALF.md) · [Manifest](sources.json) · [Replay](radial.py) · [Output](radial.txt). Run the copied radial.py from trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas and NumPy. The archived runner is loaded up to the sweep loop. This supplement adds no numbered texts.

[Independent review](GROK_REVIEW.md)
