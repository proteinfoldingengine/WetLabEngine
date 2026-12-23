## A second pair for the incoming half-step convention

This is a separate construction using the notation and setup of [the full-step proof](COLLISION.md). We now ask for equal positions at step two and equal incoming half-step velocities. Use the same two starts except choose the nonzero d to solve

    d/h − h [A(d) − A(0)] = 0.

The same bounds bracket a root between 0.00001 and 0.0001. Both disks therefore leave step one with identical drift velocities and arrive at step two at identical positions. Their previous baseline accelerations match as well.

**Ranks and drive.** At step one, interior particle i (numbered from one) has radius r and inward acceleration 0.02 i r/(r² + 0.0064). Its displacement over the drift is h² times that value. Since i/r ≤ 333, the displacement is at most 0.000666 and at least 0.000002. Thus the interior rank gaps of 0.8/298 remain positive, and the exterior particle stays outermost. All radii remain between 0.099 and 1. On that range the magnitude of the radial derivative of each baseline acceleration exceeds 4, since the enclosed mass is at least 6 and (2r² − 0.0064)/(r² + 0.0064) exceeds 0.79. Hence every particle’s new drive exceeds 0.000008, including the outer particle which moves inward by h² A(0).

**The second force differs.** The 299 interior particles have identical traces in both disks and fast fractions above 0.8. The outer retained branch therefore exceeds the baryonic branch in magnitude. Its effective mass excluding the central mass exceeds 299 × 0.02 × (1 + 3.2 × 0.8) > 21, compared with 12 for the baryonic branch, and its force has an additional factor of the softened radius, greater than 0.99.

Write v for the common new outer drive. The zero-displacement start gives slow and fast traces (0.03v, 0.25v). The other adds (0.0291u, 0.1875u) with u positive. Cross multiplication with the same 10⁻⁸ offset gives a strictly larger slow fraction and strictly smaller fast fraction in the latter case, since 0.00165v > 0.1875 × 10⁻⁸. Both changes reduce the inward acceleration. The next drift radii must differ.

[Replay](half.py) · [Output](half.txt). The root is approximately 0.0000685381 and the separation approximately 0.00000247921. This tests a different pair from the full-step construction. It does not rule out supplying additional state such as both velocity conventions, or demonstrate a meeting within the archived random sample.
