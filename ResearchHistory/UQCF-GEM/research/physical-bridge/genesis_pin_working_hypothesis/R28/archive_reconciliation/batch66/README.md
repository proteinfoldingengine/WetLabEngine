# Recovery Batch 66 · Radial evolution

## Can a simpler force reproduce radial evolution?

None of the tested simpler laws reproduced the full radial evolution of the v4 toy disk. Relative RMS error on four held-out runs was 33.4% for a fitted constant weight, 38.2% for a current-state linear rule and 18.9% for a step-dependent rule without stored traces. At step 150, restarting the memory calculation from the same positions and velocities changed all 3,000 next radii across ten runs. This establishes sensitivity to hidden state under a reset intervention. It does not exclude other laws on the original trajectories or establish physical memory.

**What was compared.** We replayed ten runs with 300 particles and 300 steps each. All 900,000 radii matched a fresh execution of the archived runner exactly. Only the ten summary ratios were stored historically. Seeds 11, 22 and 33 at both couplings supplied the fit. Seeds 44 and 55 at the same couplings supplied 360,000 test radii. These are held out from fitting within a previously explored simulation.

| Replacement | Trajectory RMSE | Relative RMS | Final radius RMSE |
|---|---:|---:|---:|
| Baseline force | 1.194 | 52.5% | 0.975 |
| Half weight | 0.831 | 36.5% | 0.800 |
| Fitted constant 0.60 | 0.761 | 33.4% | 0.905 |
| Current-state linear rule | 0.870 | 38.2% | 0.860 |
| Step-dependent rule | 0.430 | 18.9% | 0.683 |

Errors use particle identity and simulation distance units. Relative RMS divides trajectory RMSE by the RMS reference radius. The original branches and coupling remain available to the replacements. Each evolves its own disk from the initial conditions. The constant minimizes training trajectory error on a 0.05 grid. The clipped linear rule estimates the fast fraction from radius transformed as r/(r+2), radial rank, signed and absolute radial velocity, tangential velocity and an intercept. It uses incoming half-step velocities after initialization and fits weights rather than trajectories.

**How far a clock gets.** A constant unit input gives idealized filter responses 1 − 0.97ᵏ and 1 − 0.75ᵏ. The fast response divided by their sum sets the mixing and mass weights from the step number alone. The first acceleration matches the original initialization. This uses an external clock. It captures part of the evolution yet misses individual radii by up to 3.56 units.

**What the restart proves.** We copied the visible disk at step 150 and recomputed the force with zero traces and previous baseline acceleration set to the current one. With the same position and full-step velocity, the next radius differed by more than 10⁻¹⁰ for every particle, with a largest change of about 0.000092. A deterministic rule seeing only the visible disk and step cannot return both answers. The reset supplies the alternative hidden state. No collision between two uninterrupted trajectories was demonstrated.

This test follows the Batch 65 angular momentum check. Knowing the final radius lets us reconstruct tangential speed. Predicting that radius is a separate task.

[Manifest](sources.json) · [Replay](radial.py) · [Output](radial.txt). Run the copied radial.py from trusted checkout be1ab2865e82cd16857f0a189c75f201cde45577 with Python, pandas and NumPy. The archived runner is loaded up to the sweep loop. This supplement adds no numbered texts.
