# Same component rates, different loop traces

Can the hidden sign matter under a linear quantum channel with no postselection? **Yes.** A cross term controls whether the sign reaches a pair. A second, shared pair term controls whether the loop trace detects it. This example was derived during reconciliation using the [archived channel](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source-component-interference/DERIVATION.md).

## Two inputs

Letters in a Pauli string refer to sites 0, 1 and 2 in order. Use the oriented edges $(0,1),(1,2),(2,0)$, $e=1/16$, $t=5/64$, $\sigma=\pm1$, and $\beta=3/64$ or the control $\beta=0$. Set

$$
8\rho_\sigma=I+e\sum_{(i,j)}(X_i X_j+Y_i Y_j+Z_i Z_j)+\beta IYZ+\sigma t YZZ.
$$

At fixed $\beta$ the signs share all initial proper marginals because the only difference acts on all three sites. Spin reversal, complex conjugation followed by $YYY$, fixes all pairs and flips the triple. Thus their initial spectra agree. The sum of absolute nonidentity coefficients is at most $11/16$. A Pauli string $W$ with coefficient $a$ contributes weight $|a|$ of the product-basis diagonal state $(I+\mathrm{sgn}(a)W)/8$. The remaining weight on $I/8$ ensures full rank. This proves full separability.

## A channel with a controllable cross term

Let $P=ZII$, $Q=XXI$, $A_\pm=(P\pm Q)/\sqrt2$ and $r_\pm=(1\pm\lambda)/2$ for $|\lambda|\le1$. The generator is the sum of $r_\pm(A_\pm W A_\pm-W)$. Expanding gives

$$
L(W)=\tfrac12(PWP+QWQ)-W+\lambda C(W),\qquad C(W)=(PWQ+QWP)/2.
$$

The diagonal rates stay fixed in the specified $P,Q$ basis. The decomposition depends on that basis. Since $P,Q$ anticommute, $A_\pm$ are Hermitian involutions whose conjugations commute. For supplied strength $u\ge0$, write

$$
x=\exp(-(1+\lambda)u),\quad y=\exp(-(1-\lambda)u),\quad d=(x+y)/2,\quad b=(y-x)/2,\quad q=xy.
$$

The exponential of each generator term mixes identity with conjugation by its involution. The two identity probabilities are $(1+x)/2$ and $(1+y)/2$. Composing these mixtures gives $\exp(uL)$, a completely positive trace-preserving map.

A Pauli string commuting with both components stays fixed. One anticommuting with both scales by $q$. For opposite parities $C$ exchanges two signed Pauli strings and the result is $dW+bC(W)$. This follows by exponentiating $-I+\lambda C$ on that two-dimensional block, where $C^2=I$. Since $d+|b|\le1$, the absolute coefficient sum cannot increase. Our outputs remain full-rank and fully separable.

## What becomes visible

In particular $C$ exchanges $YZZ$ and $IYZ$. The difference between output signs has zero diagonal, so all computational-basis probabilities agree between signs at each setting. These probabilities can vary with the setting. The output pair expectation is $\langle IYZ\rangle=d\beta+\sigma bt$.

The same cross term sends $XXI,YYI,IYY,IZZ,XIX,ZIZ$ respectively to $ZII,-IZI,YZY,-YYZ,ZXX,XXZ$. The terms $ZZI,IXX$ stay fixed and $YIY$ scales by $q$. Subtracting products of the single-site means $be\hat z,-be\hat z,0$ gives the connected pair matrices

$$
C_{01}=\mathrm{diag}(de,de,e+b^2e^2),\quad
C_{12}=\mathrm{diag}(e,de,de)+(d\beta+\sigma bt)\hat y\hat z^T,\quad
C_{20}=\mathrm{diag}(de,qe,de).
$$

All determinants are positive at finite strength. The first and last polar rotations are identity. For the middle edge the rotation in the $yz$ plane makes the residual symmetric positive definite when

$$
\tan\theta_\sigma=-\frac{d\beta+\sigma bt}{2de}
=-\frac{64\beta+5\sigma\tanh(\lambda u)}8,\quad |\theta_\sigma|<\pi/2.
$$

The trace of the oriented product is $1+2\cos\theta_\sigma$. It is invariant under changes of local frames. At $\beta=3/64$, the difference of the squared numerators is $60\tanh(\lambda u)$. Thus at every finite $u>0$ the positive sign gives the lower trace for $\lambda>0$, and the order reverses for $\lambda<0$. At $u=\log 2$, $\lambda=1$, the traces are **13/5 and 3** respectively. At $\lambda=0$ the sign stays hidden from the pairs. With $\beta=0$ and $\lambda u\ne0$, the pair readings differ but opposite angles give equal traces.

## A fixed measurement control

Replace $XXI+YYI$ by $XYI-YXI$. Both replacement terms scale by $q$. All single-site means now vanish. Simultaneously measuring $Z,Z,X$ gives probabilities $(1+e z_0 z_1)/8$ for each outcome triple at every setting, because only $ZZI$ survives among nonidentity products of these measured axes. The first edge now has plane block $qe\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and axial entry $e$. The other edges are unchanged. Multiplying this fixed quarter turn by the middle rotation gives loop trace $\cos\theta_\sigma$, hence **4/5 and 1** in the same example. The computational basis by itself need not stay fixed across settings.

The smallest singular value on the last edge tends to zero as $u$ grows. No uniform regularity or universal channel property follows. The [historical failed finite window](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/source-component-interference/RESULTS.md) concerns different inputs. This example supplies the channel and its strength and gives no reason an update must occur.

The dense checker forms the channel as a mixture of four conjugations and verifies the pair matrices for all nine ordered settings $x,y\in\{1,1/2,1/4\}$, both signs, both values of $\beta$ and both edge choices. The 72 outputs test the formulas. The proof gives the finite-strength conclusion. An initial trial of the modified edge incorrectly expected the $Z,Z,Z$ distribution to stay fixed. Its $IZZ$ and $ZIZ$ terms scale with $d$. The fixed measurement above uses $X$ on the third site.

[Exact dense checks](channel38.py) · [Saved results](channel38.json) · [Source register](README.md)
