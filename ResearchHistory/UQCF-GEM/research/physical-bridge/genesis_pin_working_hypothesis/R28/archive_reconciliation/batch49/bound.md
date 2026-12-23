# How much can a common memory erase?

New calculation for recovery 49. The [historical exact question](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/README.md) supplies two binary events, each retaining the full quantum output with its outcome flag. We allow error and ask about the state **before** the choice of event.

## The comparison

Work on one finite-dimensional sector. Event A projects onto the first bit of the joint labels 00, 01, 10, 11 and B onto the second. Each joint subspace is nonempty and may have arbitrary dimension. Write
`J_E(ρ) = ⊕_b P_Eb ρ P_Eb`
for the flagged output. A known isometry within each output branch leaves distances unchanged. This covers the historical form by using the input effects and undoing the known unitary on each flag.

One common channel Φ acts on the same space before the choice. For **each** E in {A,B} and **every** input state ρ, require

`D(J_E Φ(ρ), J_E(ρ)) ≤ ε,   D(σ,τ) = ‖σ−τ‖₁/2.`

This compares the whole flagged output, including the branch masses. No separate requirement fixes any probability. Choose unit vectors x in 00 and y in 11. Put ρ± equal to the pure states on (x ± y)/√2. For 0 ≤ ε ≤ 1 the exact minimum over admissible channels is

**min D(Φ(ρ+), Φ(ρ−)) = max{0, 2 max(0, 1−2ε)² − 1}.**

Both instruments themselves remove this particular phase. The result measures how much of it must still be present at their common input after preprocessing. It applies to a specified pair. It gives no general norm estimate on Φ minus the identity. Swapping labels gives the other diagonal. The same minimum holds if we additionally demand unchanged joint probabilities, or allow an arbitrary spectator in the error test.

## Lower bound, including leakage

Let V be a Stinespring isometry for Φ. For unit vectors in the chosen joint basis write b_uv = (⟨u| ⊗ I) V|v⟩ and a_u = b_uu. These vectors in the environment have norm at most one. Use any unit z in 01 as a common neighbor of x and y.

First consider u,v sharing one bit. Use the event for that bit. Send (u + exp(iφ)v)/√2 and on the correct flag test

`Xφ = exp(−iφ)|u⟩⟨v| + exp(iφ)|v⟩⟨u|.`

Set the observable to zero on the other flag. The ideal expectation is 1. Since the operator norm is 1, the observed expectation is at least 1−2ε. Its value is the real part of

`exp(−iφ) ⟨a_u + exp(iφ)b_uv, b_vu + exp(iφ)a_v⟩`

with the inner product linear in its second slot. Average over 0, π/2, π, 3π/2. Only Re⟨a_u,a_v⟩ remains. This step allows leakage, including errors in the flag. Applying it twice gives

`‖a_x+a_y‖ ≥ Re⟨a_z,a_x+a_y⟩ ≥ 2(1−2ε).`

The norm is also nonnegative. Now test X₀ on the **unflagged** difference of the two preparatory outputs. Since ρ+ − ρ− = |x⟩⟨y| + |y⟩⟨x|,

```text
2D ≥ 2 Re(⟨a_x,a_y⟩ + ⟨b_xy,b_yx⟩)
   = ‖a_x+a_y‖² + ‖b_xy+b_yx‖²
     − (‖a_x‖² + ‖b_yx‖²) − (‖a_y‖² + ‖b_xy‖²)
   ≥ 4 max(0,1−2ε)² − 2.
```

Each parenthesis is at most 1 by isometry on its input column. The nonnegative square absorbs the possible reverse transition. This proves the claim from ordinary state tests alone.

## Attainment

Take c = max(1/√2, 1−2ε) and s = √(1−c²). Attach a unit vector to each joint subspace without disturbing vectors within it.

| Label | Environment |
| --- | --- |
| 00 | (c, s) |
| 01 and 10 | (1, 0) |
| 11 | (c, −s) |

Discard the environment. Off-diagonal blocks are multiplied by the corresponding overlaps. All joint probabilities stay fixed. Within each flag of either event, the two labels have overlap c. This acts there as a mixture of the ideal output and its conjugate by a sign flip of the other bit, with flip weight (1−c)/2. Thus the trace distance on the entire flagged output is at most (1−c)/2, even tensored with an identity on a spectator. A balanced superposition on adjacent labels attains that error. The opposite-label overlap is 2c²−1 ≥ 0, giving exactly the stated minimum.

| Allowed error on either event | Least distance between the two preparations | Best equal-prior success at that minimum |
| --- | ---: | ---: |
| 0 | 1 | 100% |
| 1/20 | 31/50 | 81% |
| 1/10 | 7/25 | 64% |
| (1−1/√2)/2 ≈ 0.146447 | 0 | 50% |

## Reading the result

The historical probability-only control used adjacent labels 00 and 10. One of the events could still read their relative phase. The diagonal pair here is different. Neither supplied event can read it individually. Demanding that either remain possible on *all* inputs nevertheless limits how much of this phase can be erased beforehand. Under a weaker contract fixing only probabilities, joint pinching erases every inter-label phase at once. If only A must be served, A pinching also erases the diagonal phase at zero A error. Restricting the input tests to the two diagonal preparations would miss the adjacent tests that drive the bound.

Nothing here chooses an event, creates an outcome or supplies an intrinsic clock. The error variable indexes allowed devices. The [replay](bound.py) and [saved output](bound.json) check the arithmetic and explicit channels. The proof above handles the quantifiers.
