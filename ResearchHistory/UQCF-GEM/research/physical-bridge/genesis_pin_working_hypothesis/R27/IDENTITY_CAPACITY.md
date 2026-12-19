# The pair planes retain the identities of the rays inside their occupied span

F16 · proposed Q01-R27-IDENTITY-CAPACITY · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**No extra direction is needed.** Even after erasing pair names and multiplicities from the mathematical description, the set of distinct pair planes uniquely determines the unordered set of four original rays. The full geometry includes their complex relative arrangement. It does not assign externally chosen names or provide a physical readout.

## Scope and exact capacity

Use the [six pure-ray distances](INTRINSIC_PLANES.md) and [previous pairings](SIMULTANEOUS_PLANES.md). Let K be the span of the four distinct rays qᵢ. Its dimension r is three or four. Neither is imposed. A pair plane is span(qᵢ,qⱼ). We ask about retaining the actual geometric relationships. The six distance numbers alone do not identify a realization. In particular those numbers admit both ranks.

An isometric coordinate description of K retains every ray and plane, ordered product and inner product. If the full complex ray configuration is required up to rephasing, its Gram rank r is also necessary. Thus the minimum Hilbert space dimension for that configuration is exactly r. This is not a count of classical memory bits. The stronger question is whether the planes alone have forgotten which rays generated them.

## Reconstruction without labels, weights or distance values

The following argument needs only four distinct rays spanning at least three dimensions.

* **Six distinct planes.** No three rays lie in a plane. The original rays are precisely the lines lying in at least three planes. Each original ray belongs to three. Conversely, among any three edges on four vertices two share a vertex. Their distinct planes meet exactly in that vertex ray. This proves that no other line qualifies, even in rank four.
* **Four distinct planes.** If a triple lies in a plane, its three edges give the same plane. The fourth ray lies outside it. The three remaining planes each join that outside ray to one of the triple. Their mutual intersections give the outside ray. Intersecting each with the triple plane gives the other three. Thus all pairwise plane intersections, with duplicates removed, are exactly the four rays. A second coplanar triple would put all four rays in one plane.

These are the only cases. Constructing all pair spans again recovers even which pairs coincide, up to permutation. The argument uses no measurement or operation. The input is a set of geometric subspaces, not a single unknown physical specimen. Orthogonal projectors onto the recovered rays determine all cyclic inner-product products through traces, including phase information invariant under individual rephasings. No labels are recovered beyond intrinsic incidence. For example, the original sign flip of the third coefficient exchanges 0 with 1 and 2 with 3 while preserving the unordered configuration.

## A stronger result with just two indexed pairings and six distances

Two pairings give the four edges of a cycle. When all incident planes differ, each vertex is the intersection of its two incident planes. If a triple lies in one plane, exactly one vertex is hidden by coincident incident planes. The other three rays are recovered directly and span K. The remaining distances determine the hidden ray in the triple plane as follows.

Write mᵢⱼ = |⟨qᵢ,qⱼ⟩|². Express the three rays of the triple by real unit Bloch vectors nᵢ within their complex plane. Their Gram B has entries 2mᵢⱼ−1 and is positive definite. For the outside ray o let t be its squared projection into the plane. Let n be the unit Bloch vector of its normalized projection. Then vᵢ = 2mᵢₒ−t = nᵢ·(t n). The coordinates of t n in the triple basis are B⁻¹v. Thus vᵀB⁻¹v = t². With the six reference values this is

    105723387 t² − 1067015754 t + 943161967 = 0.

There is one root in [0,1], strictly between 0.978 and 0.979. All three coordinates B⁻¹v are nonzero throughout [0,1], checked by their affine endpoint signs. Replacing the missing Bloch vector by t n therefore leaves a basis. Dot products against this basis uniquely determine the missing vector. The verifier checks every outside vertex and every cycle. This indexed refinement uses more inputs than the unlabelled reconstruction above.

The exception really occurs. Realize the positive definite B by three unit vectors. Construct t n from B⁻¹v at the root. Lift the projected ray with amplitude √t and an orthogonal unit direction with amplitude √(1−t). The resulting fourth ray satisfies all required distances. Hence six distinct pair planes cannot be assumed.

## Distinguishing static identity from a separately readable record

The four ray projectors have Hilbert–Schmidt Gram m with least eigenvalue 5/432. They are linearly independent even when the four vectors are dependent. Products of recovered projectors span all r² matrix directions on K because every overlap is nonzero and the rays span K. These are operator directions within K, not extra Hilbert space directions.

A separate conditional check uses the standard [no-information-without-disturbance setting](https://doi.org/10.1103/PhysRevA.66.022318). Suppose a quantum channel fixes each of the four normalized plane projectors P/2 in any two indexed pairings. Every Kraus matrix must preserve each plane since positive terms cannot cancel outside its support. It therefore preserves all intersections of distinct incident planes. Those recovered rays span K even in the exceptional triple case. In an isometric representation a fixed pure ray qᵢ has output qᵢ ⊗ eᵢ. Overlap preservation forces ⟨eᵢ,eⱼ⟩ = 1 for all these nonorthogonal rays. Thus the channel is identity on K and the complementary output is constant. Even adding arbitrary auxiliary capacity cannot yield a distinguishing record by that undisturbed route. A channel, the normalized plane states and exact fixation are additional hypotheses only for this check.

## Checks and limits

Run [identity_capacity.py](identity_capacity.py) alongside intrinsic_planes.py using Python and SymPy, assertions enabled. See the [exact replay](IDENTITY_CAPACITY_REPLAY.txt). The incidence checks include the archived realization and simple rank-four and planar-triple examples. The latter two test incidence only. The polynomial and signs separately certify the distance-compatible exceptional case. No operational accessibility, compulsory transformation or experimental verification follows.
