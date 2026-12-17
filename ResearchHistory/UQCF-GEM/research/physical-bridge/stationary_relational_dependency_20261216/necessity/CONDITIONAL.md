# Can other relationships bound Z without assigning it?

[Source-level answer and notation](README.md) · [Checks](check.py) · [Results](results.txt)

**Yes, with extra information.** We give a test using joint occupation and two conditional lowering magnitudes. The example fixes p indirectly through joint occupation. It leaves the phase and magnitude of z free within a disk. This is a sufficient set of conditions. The original model does not supply their values.

The [shared-record calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7795724077) showed how two overlaps can limit a third by positivity. Here the same mathematical principle applies directly to the previous four-dimensional family. The numerical record overlaps in that discussion are not assumed here.

## 1. Which information is added?

Retain $w=0$, equivalent to the earlier 272 zero exchange overlaps. Let $N_L,N_R$ be total occupations of the groups. On the logical support each is zero or one. The following three numbers can be written using the [existing lowerings and conditioned lowerings](../redistribution/README.md).

$$
d=\langle N_L N_R\rangle,\qquad
U^2=\sum_{j\in R}|\langle N_L F_j\rangle|^2,\qquad
V^2=\sum_{i\in L}|\langle F_i N_R\rangle|^2 .
$$

Ordinary bit lowerings are used. Since the squared amplitudes in either group sum to one, these are $U=|u|$ and $V=|v|$ in the matrix of the main report. Equivalently the two magnitudes are the projections of the coherences from the vacuum onto the two single-occupation rays. Swapping the group names swaps the corresponding quantities and coordinates. No particular site pair or phase is needed.

The old equalities fix neither conditional magnitude. Vanishing of the unconditioned first moments allows cancellation between occupied and unoccupied sectors. Even the complete Gram matrix of the 33 lowerings and the 1,056 conditioned lowerings is insufficient by itself. Each lowers total occupation by one, so every Gram entry preserves that number. A first moment of a conditioned lowering is different data.

## 2. An exact disk of allowed coherences

Use $x=b-d$, $y=a-d$, $0\le d<a$. With $w=0$, the lower block $B=\operatorname{diag}(x,y)$ is positive definite. By the [Schur complement](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=665), positivity is equivalent to $A-CB^{-1}C^\dagger\ge0$. Define

$$
L=d-U^2/x-V^2/y,\qquad R=d-V^2/x-U^2/y .
$$

Feasibility requires $L,R\ge0$ and

$$
|z+uv(1/x+1/y)|^2\le LR .
$$

Conversely every point in this disk is a valid completion. Hence, with $c=UV(1/x+1/y)$ and $s=\sqrt{LR}$, the exact bounds independent of the phases of u and v are

$$
\max(0,c-s)\le Z\le c+s .
$$

At $d=a$ the vanishing y forces $U=V=0$, and every $Z\in[0,a]$ works. These are static constraints. No system needs to perform a matrix computation.

## 3. A controlled example

Consider $d=0.119$, $U=0.0034$ and $V=0.0068$. The prior inequalities require $Z>\sqrt{xy}$ for original-group entanglement and $Z<\sqrt{d-ab}$ to exclude every product description on the basis of p and Z. The entire disk satisfies both.

| Bound | Value, rounded |
| --- | ---: |
| Entanglement threshold | 0.017519 |
| Least permissible Z | 0.037838 |
| Greatest permissible Z | 0.076967 |
| Threshold for exclusion of all product descriptions | 0.117703 |

The program certifies the stronger-than-needed rational enclosure $0.037<Z<0.078$ by squaring inequalities of known sign. None of the thresholds is attained. The result persists under sufficiently small changes of the three inputs. This example assumes nonzero conditional relationships between the groups. It cannot explain their origin.

## 4. Can any of these three inputs be omitted?

For this example every proper subset allows a product in some two-qubit division and a separable state in the original groups. As in the [joint study](../joint/README.md), those two witnesses may differ. The original product itself is already excluded by either nonzero conditional magnitude or the specified d.

**Omit U or V.** Keep d and one magnitude t. For a separable completion set the missing magnitude and z to zero, choosing the retained coherence real. This gives a positive state unchanged by partial transpose. We use the [two-qubit equivalence between positive partial transpose and separability](https://arxiv.org/abs/quant-ph/9605038).

For a product in another division, put $u=v=t$ real. The spectrum consists of $\ell=d+z$ and that of

$$
T(z)=\begin{pmatrix}
d-z&\sqrt2 t&\sqrt2 t\\
\sqrt2 t&x&0\\
\sqrt2 t&0&y
\end{pmatrix}.
$$

For both example magnitudes, $t^2<dxy/(x+y)$. As real z ranges from $-d$ to $d-2t^2(1/x+1/y)$ the state is positive. At the first end $\ell=0$, while at the second the smallest eigenvalue of T vanishes. At some point $\ell$ equals that smallest eigenvalue. The [ordered spectral product gap](../joint/PROOF.md) $F=\lambda_2\lambda_3-\lambda_1\lambda_4$ is nonnegative at the first end and nonpositive at the crossing of the two smallest levels. By continuity F vanishes somewhere, certifying a product in some division.

**Omit d.** A uniform control works for every U,V that are feasible at any $d\ge ab$ for these benchmark weights. In that case each squared magnitude is at most $d(a-d)\le H=a^3b$ by the two-by-two principal minors. We now construct a different allowed state with the same magnitudes.

Set $d=t=a/2$, $x=b-t$, $y=t$, $r=a/10$ and take u,v real nonnegative. Define

$$
K=H[(x-r)^{-1}+(t-r)^{-1}],\quad T=2H/t,\quad
z_0=-UV[(x-r)^{-1}+(t-r)^{-1}].
$$

The exact inequalities $K<t-r$ and $(3t-r)^2<4xr$ are checked in the script. At $z_0$ the Schur complement for $\rho-rI$ is diagonal and nonnegative. Thus $\lambda_4\ge r$ and $\lambda_1\ge x$. It follows that $F\le(3t-r)^2/4-xr<0$. At the right endpoint of the real interval from section 2 the density is singular and $F\ge0$. The interval therefore contains a state with product spectrum.

Throughout this interval $-K\le z\le t$. For the partial transpose take the Schur complement against $tI$ in the first plane. Its diagonal entries are at least $x-T,t-T$ and its off-diagonal magnitude is at most $\max(K+T,t)$. The exact inequalities $T<t$ and $\max(K+T,t)^2<(x-T)(t-T)$ prove positivity. In this last control the product-spectrum state is even separable in the original division.

The interpolation arguments certify existence. They do not posit time, a trajectory, a physical averaging operation or a preparation mechanism.
