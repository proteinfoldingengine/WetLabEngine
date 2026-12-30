# Can the relationships themselves exclude a shared center?

F16/Q02-R28-INTRINSIC-CENTER · 24 December 2026 · proposed working §§4.19.5–6

Yes for a specified family of quantum states. Two families can look identical in every individual and pairwise inspection, while only one can be mixed to its own maximally mixed state. The distinction can persist under **every** encoding permitting exact recovery. A static exclusion still allows the system to remain unchanged.

[Scope and development note](SCOPE.md) · [Full test](PROOF.md) · [Reversible encodings and counterexamples](RECOVERY.md) · [Exact verifier](verify.py) · [Transcript](REPLAY.txt)

## Which center?

The earlier [§4.19.4](https://github.com/proteinfoldingengine/WetLabEngine/pull/578) holds a retained qubit fixed. Here the center is the trace-one identity on the subspace spanned by the supports of the given states. This is the maximally mixed state on the space they jointly occupy. It ignores unused ambient dimensions. It differs from a geometric centroid and from the center of an algebra.

If the occupied space is the whole specified qubit these definitions of the maximally mixed state agree. If all retained outputs are the same pure state, they contain their one-dimensional center but miss the original qubit center. Changing the definition midway would invalidate the inference to [§4.19.1–3](https://github.com/proteinfoldingengine/WetLabEngine/pull/575).

## What the test needs

Take the state M in the convex hull with minimum purity P = Tr(M²). It is unique. The optimization is a way to check all possible mixtures. No physical minimization, chosen direction, observer, ordering or actual mixing operation is postulated. Compute

    V = Tr(M³) − P².

V vanishes exactly when the center is available. A positive V rules it out. Pair trace products including purities determine the minimizing weights up to equivalent mixtures. Real triple trace products including repeated indices suffice for the last step. This uses a family of finite-dimensional complex density matrices in a common representation, the ordinary trace and convex mixing. No support dimension, reference vector or tensor partition has to be provided to the calculation.

## Same pairs, opposite answers

Use these two triples of unit rays in the same ambient three-dimensional space. A state is the projector onto each listed ray.

    L   (1,0,0),   (−1,√3,0)/2,   (−1,−√3,0)/2
    H   (0,1,1)/√2, (1,0,1)/√2,    (1,1,0)/√2

Each pair in L is related to its matching pair in H by a unitary, allowing an irrelevant change of ray phase. Their signed inner products are −1/2 and +1/2 respectively. There is no single unitary matching the two complete triples.

| Quantity | L | H |
| --- | ---: | ---: |
| Each pair's trace overlap | 1/4 | 1/4 |
| Each pair's trace distance | √3/2 | √3/2 |
| Minimum purity | 1/2 | 1/2 |
| Real part of Tr(P₁P₂P₃) | −1/8 | +1/8 |
| Occupied dimension | 2 | 3 |
| Positive eigenvalues of M | 1/2, 1/2 | 2/3, 1/6, 1/6 |
| V | 0 | 1/18 |
| Center in the hull | Yes | No |

The three-state trace is a Bargmann invariant. Its value cannot be reversed by independently changing ray phases. The sign here is also independent of all label permutations. The triples differ in occupied dimension. When that dimension is supplied, the minimum purity alone answers the question. Both triples miss a **fixed ambient** I₃/3.

In H the unique high-eigenvalue line of M has overlap 2/3 with every member. No input label is singled out. Every mixture is at least 1/3 in trace distance from the occupied center. Equal weights attain the bound. This is distance to a center, distinct from the retained fractions in §4.19.1. The line is an internal distinction and its common overlap alone cannot tell which state was prepared.

## Reproduction

Run `python3 -B verify.py` here with SymPy and assertions enabled. The script solves the small examples from the pair matrix, computes V from triple traces and checks the result independently with the actual joint support. It also checks the original tetrahedron, complex unitary changes, redundant records, a singular optimum, spectator systems, and the two triples with uniform noise appended as a separate factor.

## Background

[Oszmaniec, Brod and Galvão, Measuring relational information between quantum states, and applications](https://doi.org/10.1088/1367-2630/ad1a27) treats pair overlaps and higher invariants. For pure states, a weighted resolution of the identity is closely related to [scalable frames](https://www.sciencedirect.com/science/article/pii/S0024379512007768). Here weights may be zero. [Barnum et al., Noncommuting Mixed States Cannot Be Broadcast](https://doi.org/10.1103/PhysRevLett.76.2818) supports the further sufficient test in RECOVERY.md. No claim of priority or empirical confirmation is made.
