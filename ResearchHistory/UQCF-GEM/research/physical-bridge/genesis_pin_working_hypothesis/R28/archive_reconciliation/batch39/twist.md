# The same two planes can give different long-run outcomes

The archived [v15.83 witness](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/support-loop-composition/RESULTS.md) kept two directions at full length on one circuit, one on two circuits and none on three. The [composition theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/oriented-composition-compatibility/RESULTS.md) explains the two-circuit spectrum using how the planes meet. Does that geometry alone decide whether a direction can keep its full length forever?

**No.** The way a loop maps directions *within* those planes matters. This is a retrospective mathematical control. Its two illustrative maps are distinct from the archived candidate.

## Exact comparison

Let $P=\operatorname{diag}(1,1,0)$, $0<c<1$, $s=\sqrt{1-c^2}$ and
$$
U=\begin{pmatrix}1&0&0\\0&c&-s\\0&s&c\end{pmatrix},\qquad
L_\phi=U R_z(\phi)P.
$$
Here $R_z$ is a rotation around the third axis. Every choice has input projector $P$ and output projector $UPU^T$. The absolute normal overlap is $c$. The squared completion discrepancy in v15.94 is always $4(1-c)$.

Take $c=3/5$. Each cell below lists the two nonzero singular values. They are the largest and smallest length factors on the surviving input plane.

| Circuits | Aligned, $\phi=0$ | Quarter turn, $\phi=\pi/2$ |
| ---: | ---: | ---: |
| 1 | $1,1$ | $1,1$ |
| 2 | $1,3/5$ | $1,3/5$ |
| 3 | $1,9/25$ | $3/5,3/5$ |
| 4 | $1,27/125$ | $3/5,9/25$ |

The aligned loop preserves a line forever. The quarter turn assigns the contraction to alternating directions. By circuit three every nonzero vector in that loop has lost length. Both maps still have rank two for every finite positive power. Only the singular values agree through circuit two. A directional measurement can distinguish the loops earlier.

## Why the third circuit decides it

Let $J$ embed the first two coordinates, and $W=U R_z(\phi)J$. Then $L=WJ^T$ and
$$
L^n=WK^{n-1}J^T,\qquad K=J^TW=\operatorname{diag}(1,c)R_2(\phi).
$$
Both $J$ and $W$ preserve lengths. At one circuit the two factors are one. At two, the singular values of $K$ are $1,c$. To preserve length for a third circuit the output of $K$ must again lie in its lossless line. The first lossless line is $R_2(-\phi)\mathbb R e_1$ and its image is $\mathbb R e_1$. These agree precisely when $\sin\phi=0$. Equivalently,

$$
\det\big(I-(K^2)^T K^2\big)=(1-c^2)^2\sin^2\phi.
$$

If this is positive, contraction gives $\|L^3\|_2<1$ and $\|L^n\|_2\le \|L^3\|_2^{\lfloor n/3\rfloor}$. At a quarter turn $K^2=-cI$, so the two factors are $c^{\lfloor(n-1)/2\rfloor}$ and $c^{\lceil(n-1)/2\rceil}$. At zero twist they are $1,c^{n-1}$. The [symbolic controls](twist39.py) verify both examples through 16 circuits and include separate boundary tests at $c=0,1$. [Exact output](twist39.json)

## Connection to the archived loop

The [reconstruction](loop39.py) uses the stored three-qubit input and the midpoint of the original rational root bracket. It recomputes the two regular polar factors and the rank-two partial factor, then composes the spatial loop. Its [numerical comparison](loop39.json) agrees across 308 decimal fields within $3.98\times10^{-80}$, with all 21 corrupted controls rejected. The three-circuit norm is approximately 0.725503. These figures describe the archived example at a high-precision approximation to the root.

Circuits repeat the same spatial map at a fixed setting. They define no clock. Contraction by itself proves neither irreversible information erasure nor a physical quantum channel. In fact the [qubit completion theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/cptp-support-completion/RESULTS.md) precludes interpreting the rank-two zero extension itself as a completely positive trace-preserving qubit map. If a physical channel preserves the entire plane isometrically, its action on the missing direction is forced to be the proper unitary completion. The requirement to perform such a transformation remains unexplained.

[Return to the source register](README.md)
