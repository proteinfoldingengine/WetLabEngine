# How much complementary information can be released?

Q02-LOOP-E · 18 December 2026 · conditional mathematics, unreviewed  
[Question and premises](SCOPE.md) · [Exact checks](check.py) · [Quantitative bound](BOUND.md)

## 1. What preservation means

We ask the question even with the full complex Gram matrix fixed. If two ordered families of pure states have identical Grams, the map between corresponding vectors preserves the norm of every linear combination. It is well defined on their spans and extends to a unitary in equal ambient dimensions. Thus our comparisons preserve all inner products simultaneously, including the overlap of the two candidates that were compared separately in the earlier four-state test. This uses standard [quantum relational invariants](https://doi.org/10.1088/1367-2630/ad1a27).

Even a chosen decomposition into E and R is extra structure. For any two nonparallel vectors and $\dim E\ge2$, a global unitary can place the first at $|0,0\rangle$ and the second at $z|0,0\rangle+\sqrt{1-|z|^2}|1,0\rangle$, where z is their overlap. Extend that unitary to the rest of the family. Their E states now differ. Preservation of their global Gram alone therefore cannot require identical E states across alternatives. Nor does it freeze an individual E state under a change of realization. Even a common unitary acting only on E can rotate a non-scalar E density. This argument compares possibilities, without postulating an actual operation.

## 2. The stricter F18 test

Use matrix amplitudes F with E indexing rows and R columns. Marginals are $FF^\dagger$ and $(F^\dagger F)^T$. A transpose on R does not change equality, spectra or trace distance. Pad a three-column matrix with a zero fourth column when needed.

Put $p=(A,B,C)=(8/9,1/24,5/72)$, $P=\mathrm{diag}(p)$ and $T=\sqrt P$. Write the original sector vectors as columns of

$$
 X=T\begin{pmatrix}1&1&1&1\\1&1&i&i\\i&-i&i&-i\end{pmatrix}.
$$

The reference realization uses the diagonal matrices of those columns. Denote its first four Gram by G. Form H by conjugating the aligned 13 entry as in F18. In original coordinates $H_{13}=\overline{G_{13}}G_{03}/\overline{G_{03}}$ with conjugate partner, other entries unchanged. Determine $c$ by $X_{012}^\dagger c=H_{012,3}$, using the three anchor columns. Direct substitution gives

$$
 \eta=59/89344,\qquad (|c_0|^2,|c_1|^2,|c_2|^2)=(A-\eta,B,C).
$$

Write $Z=[X,c]$. The full five-state Gram K equals $Z^\dagger Z$ with $\eta$ added to the final diagonal. It has rank four. Label the fifth flag $3'$.

## 3. Counterexample without additional dimensions

In the **same** $3\times4$ ambient system, all five flags can have identical R states, each with nonzero spectrum p. All E states then also have spectrum p. The E states differ. Two original anchors can even be kept exactly in their original coordinates.

Let L be the real Hadamard on indices 0,2, identity on 1. Put $Y=LZ$, $\rho=LPL^\dagger$. On the 0,2 block $\rho$ has diagonal $u=(A+C)/2$ and off-diagonal $v=(A-C)/2$. Use amplitude matrices $F_k=U_k LT$, zero padded. For any unitary $U_k$, the R state is fixed at P with one zero added, and E has density $U_k\rho U_k^\dagger$. The overlap between flags is $\mathrm{Tr}(U_i^\dagger U_j\rho)$.

For $k=0,1,2,3$, the components of column $Y_k$ have squared moduli $(u,B,u)$. Choose $U_k=D_k$ diagonal with entries $Y_{jk}/\sqrt{\rho_{jj}}$. This reproduces G. The relative phase on the coupled 0,2 block gives $E_0=E_2$, $E_1=E_3$ and $E_0\ne E_1$.

For the last unitary it suffices to realize $\mathrm{diag}(U_{3'}\rho)_j=w_j=\sqrt{\rho_{jj}}Y_{j,3'}$. Indeed its overlaps with the first four are then precisely $X^\dagger c$. Define

$$
 q=\frac{\eta u}{2AC},\quad a=\sqrt{1-q},\quad
 b_R=\frac{\mathrm{Re}(c_0\overline{c_2})}{2av},\quad
 b=b_R+i\sqrt{q-b_R^2}.
$$

Here $q=36639/14295040$ and $q-b_R^2=358159366719/203824412631040>0$. Take W equal to the identity on 1 and the following block on 0,2

$$
 \begin{pmatrix}a&b\\-\overline b&a\end{pmatrix}.
$$

W is unitary. The two squared diagonal moduli of $W\rho$ on this block are $u^2-qAC\pm2auv b_R=u|c_0\pm c_2|^2/2$. The remaining squared modulus is $B^2$. These are the three target values $|w_j|^2$, all positive. Multiply each row of W by $w_j/(W\rho)_{jj}$ to get $U_{3'}$. This completes all 25 Gram entries, including the overlap between the two fourth flags. The common left unitary $\mathrm{diag}(1,1,i)L^\dagger D_0^\dagger$ restores the original anchor matrices 0 and 2 exactly. The third anchor, index 1, has a different E state. The original fourth flag can also change on E.

This is an alternative realization of the entire family. It includes no new subsystem and only three occupied receiver directions. It does not retain the original E state of every anchor.

## 4. What remains forced with three aligned anchors

Assume the three anchors share both marginals with spectrum p, and the original fourth flag has that spectrum, without assuming its eigenvectors. Confine E to the three anchor directions. The last flag $3'$ can have **any** E state in that space. Then $R_3\ne R_{3'}$. The two-anchor example above proves that merely requiring two anchors to agree is insufficient in general.

The simple positive eigenvalues fix the anchor Schmidt rays on both sides. The three independent anchors span the corresponding diagonal. Flag 3 belongs to this span because G has rank three. Thus the diagonal coordinates of the first four flags are $UX$ for some unitary U. The squared moduli in column 3 must permute p. The largest stays on axis zero. Otherwise its overlap with an anchor would be bounded by $\sqrt{AC}+\sqrt{(1-A)(1-C)}<0.58$, contrary to every specified anchor overlap.

**Rigidity of the leading row.** Rephase coordinate 1 of X by $e^{-i\pi/4}$. The four columns are now the independent sign grid $(a,b(1\pm i),\pm i d)$ with $a=\sqrt A$, $b=\sqrt{B/2}$ and $d=\sqrt C$. For a unit row $(l,m,n)$ giving population A on all four columns, coefficients of the two signs and their product vanish. If $m\ne0$, rephase so m is real. The conditions give l real, n imaginary and $(al+bm)n=0$. If $n\ne0$ the resulting population is at most $b^2+d^2<A$. If $m=0$, averaging gives $A|l|^2+C|n|^2=A$ so $n=0$. Thus only a real 01 mixture is possible, up to row phase. Put $(l,m)=(\cos t,\sin t)$. Then

$$
 \sin t[(B-A)\sin t+2ab\cos t]=0.
$$

The two choices are the identity or, in the rephased coordinates, the reflection

$$
 V=\frac1{\sqrt{4105}}\begin{pmatrix}61&8\sqrt6\\8\sqrt6&-61\end{pmatrix}.
$$

**Remaining rows.** The two remaining coordinates are of the form $(m_0\pm i n_0,\pm i d)$, with independent signs and both $m_0,n_0$ real and nonzero. For the reflection their magnitudes are $67b/\sqrt{4105},61b/\sqrt{4105}$. Constancy of each row's population at the three anchors forces both real and imaginary parts of its mixing cross coefficient to vanish. Indeed the first two anchors reverse the second sign at fixed first sign, and the third reverses the first sign at fixed second sign. This eliminates both terms. No mixing remains and the distinct weights fix the row ordering. In particular flag 3 shares the anchors' R state.

**Exclusion.** If $3'$ also had this R state, its first three columns would equal a $3\times3$ unitary times T, with any remaining columns zero. Projection into the anchor diagonal gives $Uc$. The deficits $\delta_j=p_j-|(Uc)_j|^2$ are, respectively,

$$
 (\eta,0,0)\qquad\text{or}\qquad
 (183/73351424,\ 377/573058,\ 0).
$$

Thus the third diagonal entry of the unitary has modulus one. The remaining two form a unitary block, whose diagonal moduli must be equal. Neither case satisfies $\delta_0/A=\delta_1/B$. This excludes blindness without requiring any fixed density or spectrum for the last flag.

## 5. Scope correction for the common-E distance

The earlier F18 positivity theorem survives. The later claim of exact $D_R=\sqrt{A\eta}$ from the overlaps and common marginal data requires the **literal sector embedding** or equivalent diagonal deficit data. The reflection in section 4 preserves the Gram but alters these deficits.

To see that the reflected case is realizable even with common E, use the reflected diagonal matrices for the first four. Set $c_\alpha=\sqrt{1-\delta_0/A}$, $c_\beta=\sqrt{1-\delta_1/B}/c_\alpha$, with positive sines. Use T times the orthonormal row frame

$$
 \begin{pmatrix}
 c_\alpha&s_\alpha&0&0\\
 -c_\beta s_\alpha&c_\beta c_\alpha&0&s_\beta\\
 0&0&1&0
 \end{pmatrix}
$$

for the last flag, multiplying rows by phases to match the projected coordinates $Uc$. Its E density is P. By the triangle inequality for the weighted pure receiver components,

$$
 0<D_R\le\sqrt{A\delta_0}+\sqrt{B\delta_1}<0.00673
 <0.02422797.
$$

The leading-projector gap is $\delta_0-Bc_\beta^2 s_\alpha^2$, strictly smaller than $\eta$. The exact-distance and corresponding fixed-effect guarantees therefore cannot be transferred to all realizations defined only by the Gram, three shared blind anchors and common E spectrum with shared E density. The literal embedding's calculation is unaffected.
