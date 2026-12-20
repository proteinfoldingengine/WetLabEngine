# Which shared edges prevent mutual concealment?

F16 · proposed Q01-R27-EDGE-CONCEALMENT · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**No original pair by itself guarantees overlap of the hidden directions at archive strength. The strongest pair together with its common derived intersection line does.** Even that condition permits the local lower eigenlines to separate beyond the earlier angular threshold.

## Scope and history

Compare two copies of the radial quartet at the same 0 < t ≤ 1, with nonzero differences hidden on the seven local rays. The archive is t=1. As in [overlap geometry](OVERLAP_GEOMETRY.md), e is the unit orthogonal intersection direction, h = Ae/‖Ae‖ for a local difference A, and L is the lower eigenline within the plane of the other two intersection rays for the sum of their projectors. Mutual concealment here means |⟨h₁,h₂⟩|=0. It does not imply equality of states or operational inaccessibility. The [one-quartet trace comparison](MUTUAL_REFERENCE.md) need not apply when the two e lines differ.

Common rays are literal projector equalities in a joint realization. Equal local tables alone cannot provide them. For each common pair, its derived line is the intersection of its plane with the plane of the opposite original pair. This line can be tested for equality without ordering the two endpoints. The test uses joint geometric information. It is not a consequence of sharing the two endpoints.

| Shared pair class at t=1 | Squared overlap × 72² | Pair alone permits zero | Pair plus shared derived line permits zero |
|---|---:|---|---|
| 01 or 23 | 3844 | Yes | Yes |
| 02 or 13 | 4770 | Yes | **No** |
| 03 or 12 | 3490 | Yes | Yes |

The opposite members have the same conclusions. The inherited permutation (01)(23) exchanges 02 with 13 and 03 with 12. For 23 use w₅−w₆ in place of w₅+w₆ in the 01 construction. This classification adds a sufficient overlap pattern to the earlier three-original guarantee.

## What a shared plane constrains

Use the [intersection columns](HIDDEN_IDENTITY.md). Twice the original columns have coefficients (+++),(+−−),(−+−),(−−+) in w₄,w₅,w₆. Their squared lengths before doubling are 72. The intersection squared lengths are 20,6,262, with w₄ orthogonal to the other two and ⟨w₅,w₆⟩=6it.

For 02 put f=w₅/√6, b=(w₆−it w₅)/√N with N=262−6t², r=t√(3/131), s=√(1−r²). The shared plane has orthonormal basis f,g where g=(w₄+√N b)/√(20+N). The hidden directions, up to overall phase, are exactly

    h(α) = s cos α f + (sin α + ir cos α)b.

Indeed their inner products against w₅ and w₆ are simultaneously real after one phase choice by the hidden form, and both real coordinates are free. The squared norm is one. The component of b outside the plane has squared length λ=20/(20+N).

The plane coordinates of twice v₀,v₂ are ((1±it)√6, ±√(20+N)), with the plus signs on v₀. Fixing both ray projectors fixes the plane up to common phase since the rays are nonorthogonal. Exchanging them is the only other possibility. That exchange moves f for t>0 because the ratios of f to g components would require incompatible relative phases. Thus coincidence of the derived f line eliminates the exchange without an externally chosen ordering.

For two copies with coincident f, the residual unit vectors perpendicular to the common plane have arbitrary complex overlap ρ with |ρ|≤1. Every such value is realizable by extending the isometries in at most four dimensions. No ambient dimension bound is imposed. Put V(α)=sin α+ir cos α. The possible inner products of the two h directions, up to phase, form exactly the disk

    Z − λq + λρq,    q = conjugate(V(α)) V(β),
    Z = s² cos α cos β + q.

## Exact zero boundary and sharp positive minimum

Let c=cos(β−α)≥0 by reversing one ray representative if necessary, p=cos(α+β), u=1−r². Then Re Z=c, Im Z=Im q, (Im q)²=r²(1−c²), and

    Re q = [(1+r²)c − up]/2,    |q| ≤ Q = [1+r²+uc]/2.

Both Re q and |q| are maximal at p=−1 for fixed c. To certify a floor m≥0 it suffices to prove |Z−λq|²−(λ|q|+m)²≥0. Expanding cancels λ²|q|², so the worst case is p=−1. Define

    λ* = 2r/(1+3r).
    m = [2r−λ(1+3r)]/[2−λ(1−r)].
    c* = λ(1+m)/[2(1−λ)].

For λ≤λ* the worst-case difference factors exactly as

    (1−r²)(1−λ)(c−c*)².

Here 0≤c*≤1 since λ*≤1/2 and 0≤m≤1. Equality is attained by taking p=−1, c=c* and the residual phase opposing the disk center. At λ=λ* zero occurs. For larger λ the disk contains the previous disk at fixed α,β because its center displacement equals its radius increase. Hence zero remains possible.

For 02 with common f the positive regime is precisely 131r(1−r)>5, or t>0.26265666845… within 0<t≤1. At the archive λ=5/69 and

    min |⟨h₁,h₂⟩| = (128√393−695)/18103 = 0.1017787732975…

This is a normalized amplitude. It gives no probability of a physical event. The positive result holds across ambient dimensions, including extensions outside the occupied spans.

## Why the old angle criterion misses this case

The lower eigenline L is spanned by the difference of the two unit intersection representatives phased to have positive inner product, normalized by √(2−2r). Its squared b component is (1+r)/2. With coincident f and opposite residuals, the L overlap is therefore |1−λ(1+r)|. At the archive the L angle is 23.570277°, well beyond the earlier 8.704009° sufficient threshold. The disk calculation retains the shared plane constraints that an angle alone discards. The old threshold stays sharp for unrestricted placements.

## Counterexamples and controls

**Strongest pair alone.** At t=1 let F be the two-column plane matrix above and d the off-diagonal entry of F†F. The plane unitary U=F [[0,d],[conjugate(d),0]] F⁻¹/|d| exchanges the two original rays. Keep the residuals orthogonal. A permitted unnormalized hidden direction is f+(k+i√6)b/16 for real k. Its plane coordinates are a=(1,(k+i√6)/√276). The second copy uses the same local direction with plane identification U. Their overlap is

    a†Ua = √530 (11k²−3246)/73140.

Taking k²=3246/11 gives exact zero. The f lines differ. This is an admissible joint configuration and rules out a guarantee from the unordered pair alone.

**Other pairs, even with shared derived line.** For 01 the [preceding witness](OVERLAP_GEOMETRY.md) uses h perpendicular to w₅+w₆ and e, with orthogonal residuals. For 23 the perpendicular condition uses w₅−w₆ instead. For 03 interchange w₅,w₆ in the plane construction, with f along w₆ and b along the component of w₅ perpendicular to f. The direction b is permitted since its two covector entries are real. At archive strength its residual weight is λ=20/[20+6(1−r²)]. Choosing ρ=−(1−λ)/λ=−192/655 makes the total overlap zero.

All directions correspond to physical density differences after sufficiently small scaling about the local I/3. Isometries describe static joint realizations. No physical gate, receiver or time is invoked. A compulsory common intersection, a phase-strength floor and a mechanism for physical access remain unproved.

## Replay

Run python edge_concealment.py with SymPy and the sibling scripts from [the previous replay](OVERLAP_GEOMETRY.md). The [verifier](edge_concealment.py) checks Gram coordinates, the sharp square identity, threshold, reversed plane isometry and exact zeros. It also evaluates the archive equality witness numerically. [Frozen replay](EDGE_CONCEALMENT_REPLAY.txt).
