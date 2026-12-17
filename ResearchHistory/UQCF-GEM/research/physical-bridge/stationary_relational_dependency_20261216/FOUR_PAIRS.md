# Four cross-pair spectra determine the joint phases up to conjugation

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](PHASES.md) · [Site reduction](LOCAL_RAYS.md#1-inputs-and-notation) · [Phase conventions](PHASE_SPECTRUM.md) · [Exact checks](four_pair_checks.py) · [Output](four_pair_checks.txt)

**Conditional result.** Given the inherited site weights and internal equalities, take any two sites in each group. The four labeled cross-pair spectra on this rectangle determine the full two-group state up to local phase conventions and simultaneous complex conjugation. Consequently they fix the spectra of all the other 268 cross pairs. The original inputs leave these four spectra free to vary jointly. No readout or interaction is part of the argument.

## 1. Data and variables

The logical group states are $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$ with $a=8/67$, $b=59/67$. Make $L=l\ge0$ and $M=m\ge0$ by local conventions. In order $00,01,10,11$ put

$$
\rho=\begin{pmatrix}
d&l&m&z\\
l&b-d&w&-m\\
m&\bar w&a-d&-l\\
\bar z&-m&-l&d
\end{pmatrix},\qquad z=x+iy,\qquad w=u+iv .
$$

The unknown magnitudes enter as $L_2=l^2$, $M_2=m^2$, $Z=|z|^2$, $W=|w|^2$. The [site restriction](LOCAL_RAYS.md#1-inputs-and-notation) for $i\le16<j$ uses $g=i^2/1496$, $k=j^2/11033$. Write $p=ag$, $q=bk$, $t=gkd$. The reduced matrix R has the same off-diagonal pattern, with

$$
(A,B,C,D)=(1-p-q+t,q-t,p-t,t),\qquad
l'=g\sqrt{k}\,l,\quad m'=\sqrt{g}\,k m,\quad
z'=\sqrt{gk}\,z,\quad w'=\sqrt{gk}\,w.
$$

Here $A,B,C,D$ are the four diagonal entries of R. The spectral data needed are $s_2=\operatorname{Tr}(R^2)$, $s_3=\operatorname{Tr}(R^3)$ and $\det R$. The trace is one. These three numbers follow from each spectrum without a choice of eigenvectors. No joint spectrum, joint occupancy, joint purity or entry magnitude is supplied separately.

Each of the following functions is of the form $c_0+c_1g+c_2k+c_3gk$. Four values on a rectangle with distinct left weights and distinct right weights uniquely determine the coefficients by linear interpolation in each variable. The constant term is an algebraic coefficient. It requires no zero-weight site.

## 2. Recover the magnitudes

First compute

$$
P(g,k)=\frac{s_2-(1-p-q)^2-p^2-q^2}{2gk}
=d+Z+W+2g(L_2-ad)+2k(M_2-bd)+2gkd^2 .
$$

The mixed coefficient fixes $d^2$. Positivity gives $d\ge0$, so the remaining coefficients determine $L_2,M_2$ and $U=Z+W$.

Set $c=lm(x-u)$. Expansion of the third moment gives

$$
Q(g,k)=
\frac{s_3-A^3-B^3-C^3-D^3-3(l'^2+m'^2)}{3gk}-(A+D)U
=[2(ag+bk-2gkd)-1]W-4gk c .
$$

The four triangle terms in $s_3$ contribute $-12(gk)^2 c$ in total. The constant term in Q fixes W and hence Z. The mixed coefficient gives c.

## 3. Recover the phases

Define $X=lm x$, $Y=l^2(xu+yv)$ and $V=m^2(xu-yv)$. Let $Z'=gkZ$ and $W'=gkW$. The phase-independent part of the determinant is

$$
H=ABCD-(AB+CD)l'^2-(AC+BD)m'^2-ADW'-BCZ'
+(l'^2-m'^2)^2+Z'W'.
$$

Expanding the remaining terms gives

$$
\frac{\det R-H}{2(gk)^2}=
gY+kV+lm[(A+D)u-(B+C)x].
$$

It follows that

$$
F(g,k)=\frac{\det R-H}{2(gk)^2}+(A+D)c
=X+g(Y-2aX)+k(V-2bX)+4gkdX.
$$

The constant and linear coefficients fix $X,Y,V$. The mixed coefficient is a consistency check. In particular, the phase-dependent quantity in the [earlier gap formula](PHASE_GAP.md) is $-X$.

- If $lm>0$, then $x=X/(lm)$ and $u=(X-c)/(lm)$. The magnitudes determine $y^2$ and $v^2$. The value $yv=Y/l^2-xu$ fixes their relative sign whenever both are nonzero. This works even for $l=m$.
- If only l is positive, $Y/l^2=\operatorname{Re}(z\bar w)$ gives the cosine of the relative phase after division by $|z||w|$ when both entries exist. If only m is positive, use $V/m^2=\operatorname{Re}(zw)$ for the invariant sum of phases. The remaining local rephasing removes the other angle.
- With both l and m zero, or with a missing angle in the preceding one-coupling case, all remaining phases can be removed by local conventions. A vanishing entry has no phase.

This exhausts the ambiguity. Conjugating the whole state simultaneously preserves every pair spectrum, so even all 272 spectra cannot in general determine the sign of a nonreal invariant. The reconstruction assumes data from a compatible state. For arbitrary proposed spectra, check the recovered candidate for positivity and agreement with each supplied spectrum. The result establishes sufficiency of four spectra and makes no minimality or numerical stability claim.

## 4. Reproduction

The [standalone SymPy script](four_pair_checks.py) expands the three moment identities and independently generates the reduced states from partial-trace factors. It recovers the invariants using only the site labels and the three spectral numbers for each pair. [Nine exact examples](four_pair_checks.txt) cover two rectangles each, including the two ambiguities of the [global spectrum test](PHASE_SPECTRUM.md#3-exact-controls), a complex state with unequal diagonal entries, vanishing couplings and zero double occupation.
