# Matched tests of the support result

[Proof and notation](PROOF.md) · [Symbolic check](check.py) · [Output](results.txt)

## 1. Change the fifth overlaps while retaining the rank and residual

Use the four qubit matrices $F_{s,t}$ from section 3 of the proof. Put $\eta=59/89344$, $k=b/a$ and $h=\sqrt{\eta/(1-k^2)}$. Append

$$
 \sqrt{1-h^2}\,F_{-,-}+h\,iY T .
$$

The quaternion before multiplication by T again has unit norm, so R stays blind. The vector $iY T$ has zero overlap with the first two basis directions and squared overlap $k^2$ with the normalized third. Hence the new residual is $h^2(1-k^2)=\eta$. The Gram has the same rank four as K and exactly the same first four states. Its fifth overlaps differ. This rules out explanations based solely on global rank or the amount of norm outside the original span.

## 2. Same F18 Gram, both margins blind with every local direction occupied

Map any original three-component column x to the diagonal of a four-by-four flag via

$$
 L(x,0)=(x_0/\sqrt2,x_0/\sqrt2,x_1,x_2).
$$

Use the projection p from section 4 for the alternative. Put

$$
 L(p,z)=((p_0+z)/\sqrt2,(p_0-z)/\sqrt2,p_1,p_2),\qquad
 z=i\sqrt\eta\,p_0/|p_0|.
$$

This map L is an isometry on the four input coordinates. Since $|p_0|^2=A-\eta$, $|p_1|^2=B$ and $|p_2|^2=C$, all five flags have both marginals equal to $\mathrm{diag}(A/2,A/2,B,C)$. It is full rank. No available single subsystem distinguishes any pair. The distinctions survive in joint correlations. This construction does not use the earlier fixed rank-three marginal.

**Phase control.** Replacing z by $-iz$ in the final flag preserves the exact full Gram and the first four flags. Both fifth marginals now change by trace distance $\sqrt{\eta(A-\eta)}\approx0.02421897$. Only the phase of the embedding on the direction orthogonal to the original span changes. The prescribed overlaps are insensitive to that phase.

**Arbitrarily large occupied local supports.** Split any one diagonal entry of every flag into m identical copies divided by $\sqrt m$. This preserves all overlaps and, in the blind example, still leaves every local eigenvalue positive and every marginal identical across flags. Thus the same Gram permits every common local rank of four or greater. One can also use nonuniform positive splitting weights summing to one. This is an existence proof about allowed dimensions. No physical storage is being generated. Global occupied rank remains four.

## 3. Separate control with no unused global or local space

This control is a different five-state family. It tests a possible universal inference from requiring the ambient space to be exactly the occupied span.

Take two qubits. With $T=\mathrm{diag}(\sqrt3,1)/2$ use the following matrices, each multiplied on the right by T,

$$
 I,\quad (I+iZ)/\sqrt2,\quad (I+iX)/\sqrt2,\quad
 (I+iX+iZ)/\sqrt3,\quad (I+3iY)/\sqrt{10}.
$$

All R states equal $T^2$. Keep the first four flags fixed. For $\zeta=(7+4i\sqrt{11})/15$, replace only the fifth amplitude by

$$
 \frac1{4\sqrt{10}}\begin{pmatrix}
 2\sqrt3 &3(3\zeta-1)\\
 -3\sqrt3(1+\zeta)&2
 \end{pmatrix}.
$$

At $\zeta=1$ this is the original flag. Its component orthogonal to the first four acquires the phase $\zeta$. The Gram stays fixed. Exact calculations give

| Property | Original | Modified |
|---|---:|---:|
| Global occupied dimension | 4 | 4 |
| Ambient dimension | 4 | 4 |
| Local spectra of every flag | 3/4, 1/4 | 3/4, 1/4 |
| Global projector span dimension | 5 | 5 |
| E density span dimension | 4 | 4 |
| R density span dimension | 1 | 2 |
| R trace distance from a reference to the fifth flag | 0 | 3/10 |

All pair overlaps are nonzero. The 024 cyclic product is $(2+3i)/40$ in both. The R span counts linear directions of density matrices, not perfectly distinguishable messages. Local variation can differ even when no additional Hilbert-space dimension is available. Contrast this with the particular F18 family, whose overlap pattern excludes complete one-sided hiding in a two-qubit realization.
