# Two future radii per particle distinguish an open set of trace states

## Claim and domain

For the real-arithmetic v4 discrete rule at either archived coupling, keep the ordered particle identities, all positions and full-step velocities, and the step fixed. Allow the two post-update traces per particle to be freely specified in a positive open neighborhood. A continuous encoder of the hidden state that permits exact prediction of the next two labeled radius vectors requires at least 600 real coordinates in total, even with joint encoding. Storing the two 300-vectors suffices. This is a worst-case dimension result for the extended state domain. It gives no 600-coordinate lower bound on the zero-start sampler, finite files, discontinuous codes, approximate prediction or aggregate observables.

## Upper bound

Use the trace pair (s,f) after the current update. Recompute the baseline and the mixed acceleration from current positions and these traces. Take the first half kick and drift, then compute the norm u of the difference of new and current baseline acceleration vectors. Set s′ = 0.97s + 0.03u and f′ = 0.75f + 0.25u. Recompute the mixed acceleration and finish the kick. This gives the archived step by substitution. Cached accelerations and the full trajectory need not persist. The fixed parameters remain supplied.

## Local experiment

Place the 300 particles along the positive x axis at distinct increasing radii r between 0.10 and 0.12. Set s = f = 1 throughout. Choose full velocities once so the first drift reaches 2r, using v = r/h + hA/2 where A is the initial inward acceleration magnitude and h = 0.01. Hold these velocities fixed as traces vary. Positive positions and strict ranks persist through the first drift in a sufficiently small neighborhood.

Let ρ = sqrt(r² + 0.08²), i denote the one-based radial rank and β the coupling. At either force evaluation write

    B = (6 + 0.02 i) r / ρ³
    t = s + f + ε,   q = s/t,   w = f/t
    C = (0.02 r / ρ²) Σ[j ≤ i] (1 + β w_j)
    A = q B + (1 − q) C.

At the second force evaluation use its new radius and updated traces. All accelerations are inward. At the reference the second drift reaches 3r − h²(A/2 + A′), which is positive since both forces are below 1,200. Indeed B ≤ 12/r² and C/B ≤ 0.5 × 4.4 × ρ < 0.56 at both evaluations. The input u = B(r) − B(2r) exceeds 1, since B(2r)/B(r) = 2[(r² + 0.0064)/(4r² + 0.0064)]^(3/2) < 0.5 and B(r) > 2. Thus all local maps used below are smooth.

## Why two outputs suffice locally

The first radius vector gives A via the first drift. The second gives A′ from x₂ = 2x₁ − x₀ − h² A′, using positivity. In the Jacobian of (A,A′), subtract from the second block of rows all derivatives through x₁, including the drive. This is a row operation because dx₁ = −h² dA/2 at fixed initial positions and velocities. Equivalently, any variation in the kernel of dA fixes x₁ and u to first order.

At fixed geometry define D = B − C, L = (1 − q) 0.02 β r / ρ² and H = D − L. The same-rank derivatives of A are

    P = ∂A/∂s = (fH + εD)/t²
    Q = ∂A/∂f = (−sH + εL)/t².

Only ranks j ≤ i contribute, so the reduced Jacobian ordered by rank has diagonal blocks with rows (P,Q) and (0.97P′,0.75Q′). Here primes denote evaluation at the second force call. At both calls L/B < 0.003, H/B > 0.437 and P > 0. At the first call −Q/P = (H − εL)/(H + εD) > 0.99 for 0 ≤ ε ≤ 10⁻⁸. At the second call s′ < f′ since u > 1. Thus −0.75Q′/(0.97P′) ≤ (0.75/0.97)s′/f′ < 0.774. The two rows cannot be proportional. All 300 blocks are invertible.

By the inverse function theorem the two radius vectors distinguish a neighborhood of the 600 trace values. Any exact encoder for that neighborhood is injective. If continuous into fewer than 600 real coordinates, padding its image with zeros would contradict invariance of domain (Munkres, Topology, §62), since the padded image has empty interior. The calculation also holds at ε = 0 on this positive neighborhood. It does not rely on the small denominator offset.

This construction uses supplied velocities and freely initialized traces. It is not a claim that the archived sampler generates the neighborhood, or that coherence has an independently measured physical effect.
