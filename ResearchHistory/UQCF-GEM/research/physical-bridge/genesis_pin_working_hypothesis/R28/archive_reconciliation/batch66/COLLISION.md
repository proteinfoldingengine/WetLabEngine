## Can two zero-memory starts meet and then separate?

Yes, for the archived update with constructed initial conditions. Here visible state means positions and full-step velocities of all 300 particles. We use the original step h = 0.01, softening 0.08, masses 6 and 0.02 and coupling 3.2. We choose collinear positive positions with distinct radii. These initial states are outside the random rotating-disk sampler.

Keep 299 particles at radii 0.1 to 0.9 through the first drift. Let the outer particle start at 1 − d with outward half-step velocity d/h so it ends that drift at radius 1. Each initial full velocity is the desired half velocity minus half a step of its initial acceleration. Both starts have zero traces and zero initial drive. Interior particles have identical histories and forces because the exterior particle never enters their enclosed mass.

Let A(d) be the positive inward acceleration magnitude of the outer particle after that drift. The final velocity difference relative to d = 0 is

    F(d) = d/h − h [A(d) − A(0)] / 2.

Write N(r) = 12r/(r² + 0.0064)^(3/2), u = N(1 − d) − N(1), λ = 0.03u/(0.28u + 10⁻⁸) and w = 0.25u/(0.28u + 10⁻⁸). Only the exterior particle has nonzero drive. The force code gives A(0) = 6/1.0064 and

    A(d) − A(0) = λ [N(1) − A(0)] + (1 − λ) 0.064w / 1.0064.

For d between 0.00001 and 0.0001, −N′(r) = 12(2r² − 0.0064)/(r² + 0.0064)^(5/2) exceeds 20 throughout the drift. Hence u exceeds 0.0002, 0.10 < λ < 0.108 and 0 < w < 1. Since 5 < N(1) − A(0) < 7, the acceleration difference is between 0.5 and 0.82. Thus F is negative at the low endpoint and positive at the high endpoint. The ranks are fixed, so continuity supplies a nonzero root.

At that root all positions and full-step velocities agree at step one. The next radii differ by h² [A(d) − A(0)] / 2 = d, about 0.00003427. This excludes a single deterministic next-radius rule based only on those visible variables and the common step for both starts. Incoming half-step velocities, cached accelerations or stored traces distinguish the histories. No claim is made about a collision in the ten sampled runs, the continuous-time limit or a physical memory effect.

[Replay](collision.py) · [Output](collision.txt)
