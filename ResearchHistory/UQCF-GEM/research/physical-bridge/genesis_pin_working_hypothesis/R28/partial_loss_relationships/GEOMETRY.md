# Does one scalar overlap force the loss of one direction?

In the [fixed five-row problem](../intrinsic_relative_rank/README.md), write A=A₀, H=3R/2+S/√3, N=H†A, P=A†A and G=H†H. Assume both P and G have rank two. In the calibrated model rank G=2 is proved in the linked argument. Write v± for the X eigenvectors. The stock tests give equal diagonals p=9/28 for P and g=9p/4+5/84 for G in that basis. The actual prior means give v±†N v±=0.

Fix P and the other five rows at any feasible values. One can restrict to independent six-row stacks if one such completion exists. Define

    M = ‖N‖²_F = Tr(AA†HH†),      M★ = det(P) det(G)/(pg).

**Loss requires M=M★. At this value, loss is forced exactly when P=pI or G=gI.** In those cases M★ is the minimum. Otherwise the very same M★ permits ranks one and two for N, arbitrarily close together. The comparison magnitude itself is additional data. The existing priors do not prescribe its value.

## Proof

Put c=|v+†P v−|/p and d=|v+†G v−|/g, both below one. A unit vector z spans ker H†. Let e± be unit vectors in ran H perpendicular to Hv± respectively. In this plane |e+†e−|=d by orthogonal complementation. Write W±=Av±/√p. Each is a unit combination of z,e± by its vanishing mean. Denote its squared e± coefficient by q±. Then

    M = pg(1−d²)(q+ + q−),    M★ = pg(1−d²)(1−c²).

Indeed the two off-diagonal squared moduli are pg(1−d²)q±. Loss requires one q to vanish, fixing the other at 1−c² by |W+†W−|=c. Both cannot vanish.

Put s=q+ + q− and t=√(q+ q−). The two contributions to W+†W− have lengths √(1−s+t²) and dt. Their relative phase is free. Their sum can realize the required complex value exactly when these lengths and c form a possibly degenerate triangle. If c=0 then s=1+(1−d²)t². If d=0 then s=1−c²+t². Either makes M★ minimal, with equality precisely at loss.

If cd>0, set s=1−c². The triangle condition becomes

    √(c²+t²) ≤ c+dt,   equivalently   (1−d²)t ≤ 2cd.

Every sufficiently small positive q+ with q−=s−q+ works. This gives rank two while keeping M=M★. To approach any loss pair with q+=0, keep the phases of the z coefficient of W+ and the e− coefficient of W−. Choose the z contribution to the overlap on either triangle branch, which tends to the prescribed overlap as t tends to zero. Put the remaining phase in the vanishing e+ coefficient. Exchanging signs handles the other case. The five fixed rows and P keep all other tests unchanged. The [fixed-row classification](../intrinsic_relative_rank/README.md) supplies a loss case also under feasible full-stack independence, which persists in a neighborhood.

## A plane-independent obstruction

Only rank P=2, the first two trace tests and the stocks of A,R,S and their R,S cross term are needed here. Let σ be the smaller singular value of N, Δ=det P, λ the smaller eigenvalue of P and Π the projector onto ran A. Choose v among v± minimizing ‖N†v‖. Since N is off-diagonal, that minimum is σ. The vector N†v lies along the opposite axis, giving

    ‖ΠHv‖² = (N†v)† P⁻¹ (N†v) = p σ²/Δ.
    e = √(p σ²/(g Δ)),      κ = 9p/(4g) = 243/263.

The stocks give ‖Rv‖²=p, ‖Hv‖²=g and Re⟨Hv,Rv⟩=3p/2. For r=‖(I−Π)Rv‖/√p, splitting this inner product along the plane and its normal gives √κ ≤ e√(1−r²)+√(1−e²) r. It follows that r is at least

    L = max(0, √κ √(1−e²) − √(1−κ) e).

This follows by setting e and r to sines of angles in [0,π/2]. At partial loss, at least **243/263** of the squared length of one Rv lies outside ran A. The examples below attain that fraction. Thus A and R together span three dimensions even without the signed or global Gram constraints.

More generally for any weight w>0,

    λ_min(AA† + w RR†) ≥ [λ+wp−√((λ+wp)²−4λwp L²)]/2.

Indeed AA† ≥ λΠ and RR† ≥ (Rv)(Rv)†. The smaller eigenvalue of their weighted lower estimate follows from its two-dimensional block of trace λ+wp and determinant λwp r², with remaining eigenvalue λ. This lower bound is positive whenever σ² < 9Δ/4. Every unit normal therefore sees a nonzero combined squared projection under this inequality. No normal, measurement or physical occurrence is selected by the argument.

## Exact checks

Run python3 -B geometry.py with SymPy from the repository. The [output](REPLAY.txt) includes the sibling verifier’s earlier checks. The final four examples all preserve 30 probabilities, seven stock tests, full signed K, exact Gram, second null and independent six-row stacks. The first pair has P=diag(a−b,b) and identical M=M★ with different ranks. The second pair has P=pI with M/M★ equal to 1 and 263/243 respectively. The loss example in each pair attains κ exactly. The first full null is absent throughout these four examples.
