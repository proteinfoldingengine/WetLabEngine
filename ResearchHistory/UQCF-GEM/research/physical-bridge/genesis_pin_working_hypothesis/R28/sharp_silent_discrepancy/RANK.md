# What does rank loss mean at silence?

**In the inherited model, silence permits only two rank pairs for the first anchor and its comparison. They are (1,0) and (2,2).** Partial loss (2,1) cannot be silent at any signed discrepancy, even if the global Gram condition is dropped.

## Data used

Use the [weighted rows](../silence_discrepancy/README.md) A=A₀, R, U, A₃, V, S in ℂ³ˣ², with a=9/14, b=5/14, η=1/√3 and X the logical swap. Write H=3R/2+ηS, N=H†A and P=A†A. The [two prior tests](../intrinsic_relative_rank/README.md) give Tr N=Tr(XN)=0. The four stocks A†A, R†R, S†S and R†S+S†R have traces a,a,b,0 and zero trace against X. Silence puts the columns of A,R,U in the same two-dimensional pointer plane L. Write Π for its orthogonal projector. Only A and R need to lie in L for the argument below.

## An identity at silence

In the orthonormal X eigenbasis v± put u±=Av± and p±=ΠHv±. The diagonal entries of N vanish, so p±†u±=0. The stocks imply

    ‖u±‖² = ‖Rv±‖² = a/2,    ‖Sv±‖² = b/2,    Re⟨Rv±,Sv±⟩ = 0.
    ‖p±‖² = 9a/8 + η²‖ΠSv±‖² > 0.

In the plane, u± and p± form an orthogonal basis. The component of u∓ perpendicular to u± has squared length det(P)/(a/2) by the two-column Gram determinant. Therefore

    |v±†N v∓|² = ‖p±‖² det(P)/(a/2).

These two moduli are the singular values of N because its diagonal vanishes. Each squared singular value lies between (9/4) det(P) and (263/108) det(P). If det(P)>0, both ranks are two. Otherwise A has rank one by its positive stock and N vanishes. Even without the cross stock the rank conclusion survives, since ‖p±‖ ≥ (3/2)√(a/2) − η√(b/2) > 0.

## Consequence for the minimum

On this silent set, rank N < rank A, rank P=1 and N=0 are equivalent. Replacing the first full null by relative rank loss therefore preserves the entire feasible silent set under any common extra conditions, including any fixed choice about the second null. It preserves every attainable signed discrepancy and every joint pair of signed and Gram discrepancies. The equivalence alone makes no comparison across different choices for the second null.

The conclusion depends on the supplied two-dimensional plane and prior tests. It does not require a signed target, a global Gram equality or a chosen rank for the six stacked rows. Outside silence, [examples with partial loss](../intrinsic_relative_rank/TRIPLET.md) show why the qualification matters.
