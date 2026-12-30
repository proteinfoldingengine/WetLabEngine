# Identical calibration, different loop response

The archived three-qubit construction gave opposite initial slopes. Does the difference disappear once the applied source has finite strength? For the fixed example below, **the two curves never meet again at any finite nonzero strength**. Even the full distribution measured in the computational basis stays matched. This all-strength argument is a reconciliation deduction.

## The original fixture

Use Pauli matrices on the oriented cycle $(0,1),(1,2),(2,0)$ with $k$ the remaining site. Set $c=1/20$, $x=3/5$, $y=4/5$ and $h\in\{-1/100,0,1/100\}$. Write $B_{ij}=X_iY_j-Y_iX_j$. The archived state and supplied source are

$$
8\rho_h=I+\sum_{(i,j)}\left[c\left(x(X_iX_j+Y_iY_j)+yB_{ij}+Z_i Z_j\right)+h B_{ij} Z_k\right],
\qquad P=Z_0+Z_1+Z_2.
$$

Tracing out any site kills every term that depends on $h$. At zero strength the three states therefore have identical one- and two-site reduced states. The two nonzero signs also have the same global spectrum. Spin reversal, complex conjugation in the computational basis followed by $(iY)^{\otimes3}$, flips all three Pauli axes on each site. It preserves the pair terms and swaps the signs of the triples. It would also reverse the source, which we hold fixed in the actual comparison. The zero control has different purity.

All these states are fully separable. For the nonidentity Pauli strings $Q$ above, their coefficient mass $a=\sum_Q |a_Q|$ is $63/100$ at either nonzero sign and $57/100$ at zero. Write the state as the mixture of $I/8$ with weight $1-a$ and $(I+\mathrm{sgn}(a_Q)Q)/8$ with weights $|a_Q|$. Each term is diagonal in a product basis. The identity fraction ensures strict positivity.

## A single source for every strength

Since the combinations $X_iX_j+Y_iY_j$ and $X_iY_j-Y_iX_j$ each commute with total $Z$, the state commutes with $P$. The normalized family proportional to $\exp(\log\rho_h+sP)$ is therefore a product filter $e^{sP/2}\rho_h e^{sP/2}$ followed by normalization. It stays separable for every finite real $s$. The variable $s$ is a supplied deformation parameter, with no time interpretation.

Put $u=\tanh s$, $D=1+3cu^2$ and $f=(1-u^2)/D$. Only the diagonal pair terms contribute alongside the identity to the computational-basis probabilities. Multiplication by $\prod_i(I+u Z_i)$ and division by $D$ gives the tilted state. Thus every such probability, the partition function $\cosh^3(s)D$ and the mean $M=\langle P\rangle/3=u(1+2c+cu^2)/D$ agree across signs.

For each oriented pair, subtract the product of its single-site means from its matrix of Pauli expectations. The connected matrix is

$$
C=\begin{pmatrix}fcx&f(cy+hu)&0\\-f(cy+hu)&fcx&0\\0&0&cf^2(1-cu^2)\end{pmatrix}.
$$

Indeed the two transverse sites contribute $1-u^2$ on the opposite-spin subspace and the spectator multiplies the hidden term by $u$. Axial symmetry removes the mixed longitudinal entries. The remaining diagonal entry is $[c+(1+2c)u^2]/D-M^2$. This also explains why reversing the last edge would give a wrong sign.

## Why the curves cannot cross

The longitudinal entry stays positive and the plane block stays invertible at finite $s$. Its orthogonal polar factor has angle parameter $\phi=\arctan((cy+hu)/(cx))$ in the convention with positive sine at the upper right. The trace of the product of the three oriented polar factors is $T=1+2\cos(3\phi)$. Local changes of frame conjugate the product at the base site and preserve this trace.

For the nonzero signs the tangent of that angle is $(4\pm u)/3$. It lies strictly between 1 and $5/3<\sqrt{3}$. Hence $3\phi$ lies between $3\pi/4$ and $\pi$, where cosine decreases strictly. For $s>0$ we get $T_+<T_0<T_-$, and the order reverses for $s<0$. At zero all three equal $-109/125$. Differentiation gives $T'_\pm(0)/M'(0)=\mp144/625$, reproducing the archived gap $288/625$.

There is no uniform lower bound on the smallest singular value as $|s|$ tends to infinity. The one- and two-site matching is **initial**. The filtered pairs can and do change differently. No initial pair-only rule can identify the correct sign for both inputs. The calculation presupposes a full state and a source. It establishes neither an instruction to apply the source nor an identification of loop response with curvature density.

[Exact dense calculation](tilt37.py) · [Saved checks](tilt37.json) · [Original evidence and qualifications](README.md#source-register)
