# How much entanglement must the correction be able to generate?

Use the [three-tag assumptions and notation](LEAVES.md). A legal isometry V on the blank inputs maps terminal charts to themselves with blank tag, maps all inputs to terminals and respects both swaps. Discard the tag after **one** use. Write $N(\rho)=(\|\rho^{T_Y}\|_1-1)/2$ for [Vidal and Werner's negativity](https://arxiv.org/abs/quant-ph/0102117). The output leaf space has two dimensions per side. A maximally entangled pair has $N=1/2$ in this convention.

**Conditional result.** Among all such complex corrections, the smallest achievable value of the maximum output negativity over separable leaf inputs is exactly

$$
\min_V\ \max_{\rho\ {\rm separable}} N\!\left({\rm Tr}_{\rm tag}\,V\rho V^\dagger\right)
=\frac{3\sqrt6}{16}\approx0.459279 .
$$

The lower bound holds even without requiring each singleton to be preserved in a damaged chart. The upper witness obeys that requirement. This is entangling capability. Every one of these laws also leaves the input hh unchanged. Selecting the optimizing input is a supplied preparation.

## A common preparation on both leaves

Use the product of two identical states $w=(h+\sqrt3 e^{i\theta}c)/2$. The output is

$$
\tfrac14 hh|0\rangle+\tfrac{\sqrt6}{4}e^{i\theta}V s_+
+\tfrac34 e^{2i\theta}V cc .
$$

The last two terms have the **same** tag + and combine to $(x\,hh+y\,ff)|+\rangle$. The coefficient columns of $V s_+,V cc$ are orthonormal. Choose the phase so that $\mathrm{Re}(e^{i\theta}a_+^*d_0)=0$. The same cancellation holds in the ff row. For real maps $\theta=\pi/2$ always works. For general complex maps this step may depend on V. Then

$$
|x|^2=\frac{6(1-t)+9t}{16},\qquad |y|^2=\frac{6t+9(1-t)}{16}.
$$

After tracing the tag, the only off-diagonal coherence is $xy^*$ between hh and ff and its conjugate. Partial transpose gives the two nonnegative diagonal entries and the pair $\pm |xy|$ on hf,fh. Hence $N=|xy|\ge 3\sqrt6/16$. Both records began independently and in identical states. No receiver, holder name or tag measurement was selected. The tensor factors and the ability to prepare superpositions were supplied.

## Why the bound cannot be raised

Use the archived balanced member with $u=1/\sqrt2,v=-1/\sqrt2$. A single duplicate becomes $-h$ and cc becomes $ff|+\rangle$. Write any normalized product input as $(v_0+p c)\otimes(w_0+q c)$ with $v_0,w_0$ in the singleton subspace. In tag order blank,x,y the unnormalized chart vectors are

$$
v_0\otimes w_0,\quad
-p\,h\otimes w_0+pq\,ff/\sqrt2,\quad
-q\,v_0\otimes h+pq\,ff/\sqrt2 .
$$

Partial trace sums their projectors. The triangle inequality gives subadditivity for the homogeneous negativity with trace replacing 1. For a pure two-qubit projector, this quantity equals the absolute determinant of its amplitude matrix, since its negative partial-transpose eigenvalue is minus the product of its Schmidt coefficients. The blank contribution is zero. Bounding each other determinant in the h,f basis gives

$$
N \le \frac{|p|^2|q|\,\|w_0\|+|q|^2|p|\,\|v_0\|}{\sqrt2}
=\frac{\sin A\sin B\sin(A+B)}{\sqrt2},
$$

where $|p|=\sin A,\ |q|=\sin B$ and both angles are in $[0,\pi/2]$. For fixed sum the product is maximal at equal angles. Maximizing $\sqrt2\sin^3 A\cos A$ gives $A=B=\pi/3$ and the claimed value. Convexity extends this upper bound to all separable inputs. With four tag states the [independent flag construction](LEAVES.md) gives zero for every separable input.

## A separate control with fixed phase and populations

For every archived real lift use $w'=(h+i\sqrt2\, c)/\sqrt3$ on both leaves. The two nonblank amplitudes have equal magnitude and are in quadrature. The real coefficient columns in order hh,ff are $(v-u,v+u)/\sqrt2$ and $(u+v,u-v)/\sqrt2$. On tracing the tag the chart matrix in that basis is

$$
\frac19\begin{pmatrix}5&4i\\-4i&4\end{pmatrix}.
$$

This gives $N=4/9$. Dephase between h and c separately at input, keeping the same populations. The output is then $\mathrm{diag}(5,4)/9$ with $N=0$. The shared parity statistics are identical. A local parity correlation by itself cannot certify entanglement. This control changes the preparation. The full isometry preserves distinguishability within either run.

[Calculations](leaves.py) · [Output](leaves.txt) · [Archived lift coefficients](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L34-L46)
