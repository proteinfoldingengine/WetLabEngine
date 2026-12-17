# When must every cross pair have noncommuting alternatives?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Overview](THRESHOLD.md) · [Parent](OCCUPATION.md) · [Checks](cross_checks.py) · [Recorded output](cross_checks.txt)

**Two distinct compatible states give distinct reductions on every one of the 272 cross pairs.** Each pair of reductions has a common positive substate. Either the two reductions commute at every cross pair or they commute at none. If the global root fidelity is below $\sqrt{br}=\sqrt{3009}/67\approx0.818722$, none commute. The threshold is sharp.

These statements compare two descriptions on the same inherited sites. Commutation means that the two density matrices at a given pair admit a common orthonormal eigenbasis. All results are invariant under a common change of basis for the two alternatives.

## 1. Restriction to one site from each group

Write $a=8/67$, $b=59/67$ and $r=b-a$. Each group has a vacuum and the single allowed excitation direction from the [parent](OCCUPATION.md). In these logical bases every compatible state has marginals $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$. In order $00,01,10,11$ it has diagonal

$$
(d,b-d,a-d,d),\qquad 0\le d\le a.
$$

Let $\rho,\sigma$ be two such states. For $1\le i\le16$ and $17\le j\le33$ put

$$
p=i^2/12529,\quad q=j^2/12529,\quad g=p/a,\quad k=q/b .
$$

Here p and q are site occupations, with $0<p<q<1/2$ and $0<g,k<1$. The left excitation has amplitude $\sqrt g$ on site i with the remaining left sites in their vacuum. Its other component has amplitude $\sqrt{1-g}$ with site i in the vacuum and the remaining sites excited. Tracing out the remaining sites therefore gives

$$
A_f(X)=B_f X B_f^\dagger+C_f X C_f^\dagger,\qquad
B_f=\operatorname{diag}(1,\sqrt f),\qquad C_f=\sqrt{1-f}\,|0\rangle\langle1|,
$$

with $f=g$ on the left and $f=k$ on the right. Write $R=(A_g\otimes A_k)(\rho)$ and $S=(A_g\otimes A_k)(\sigma)$. These are restrictions of existing states. The matrices above express a partial trace without a physical process.

On the Pauli basis, $A_f$ sends $I$ to $I+(1-f)Z$, scales $X,Y$ by $\sqrt f$ and scales $Z$ by f. Thus it is invertible as a linear map and preserves the diagonal and off-diagonal subspaces in both directions. It also respects conjugation by Z. The inverse need not be a physical channel.

In fact, with $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$,

$$
gkD(\rho,\sigma)\le D(R,S)\le D(\rho,\sigma).
$$

The upper bound follows by trace norm contraction on Hermitian differences. For the lower one, the convex combination of identity and conjugation by Z with weights $(1+\sqrt f)/2,(1-\sqrt f)/2$ scales $X,Y$ by $\sqrt f$ and fixes Z. Composed after $A_f$ it multiplies every traceless input by f. Both partial traces of $\rho-\sigma$ vanish, so only products of traceless Pauli matrices occur. Applying the two convex combinations to $R-S$ gives $gk(\rho-\sigma)$ and cannot increase its norm. A difference proportional to $Z\otimes Z$ attains the lower bound.

## 2. A positive substate common to every compatible reduction

Each R obeys

$$
R\succeq (1-k)r\,|00\rangle\langle00|.
$$

To see this, keep just the positive contribution from $B_g\otimes C_k$. On $00,10$ its block is

$$
(1-k)\begin{pmatrix}b-d&\sqrt g\,c\\ \sqrt g\,\overline c&gd\end{pmatrix},
\qquad c=\rho_{01,11}=-\rho_{00,10}.
$$

The last equality follows from the diagonal left marginal. Positivity on $00,10$ in the original state gives $|c|^2\le d(a-d)$. Subtracting r from the upper left entry inside the matrix leaves $a-d$ and a nonnegative determinant. This proves the bound even at $d=0$.

The same operator lies below S. Its trace is at least $(1-1089/11033)r\approx0.686061$ throughout the 272 pairs. This is a guaranteed weight, with no claim of optimality or of a particular ensemble. It holds even when the two global supports intersect only at zero.

## 3. Why one commuting cross pair implies all of them commute

Set $W=Z\otimes Z$ and suppose $\rho\ne\sigma$. The following conditions are equivalent.

1. $[R,S]=0$ for at least one cross pair.
2. $\rho-\sigma=\lambda W$ for some nonzero real $\lambda$, and both states commute with W.
3. $[R,S]=0$ for every cross pair.

**Proof.** The spin flip $J(T)=(Y\otimes Y)\overline T(Y\otimes Y)$ from the parent gives

$$
R-J(R)=S-J(S)=K_{ij}
=\operatorname{diag}(1-p-q,q-p,p-q,p+q-1).
$$

Indeed the single-site Pauli terms change sign and the two-site terms stay fixed. If R and S commute, so do their spin flips. Subtracting the commutators gives $[R-S,K_{ij}]=0$. All four entries of $K_{ij}$ are distinct since $1-p-q>q-p>0$. Thus $R-S$ is diagonal. Inverting the restriction on the difference makes $\rho-\sigma$ diagonal. Its two vanishing partial traces force $\rho-\sigma=\lambda W$, hence $R-S=gk\lambda W$.

Since $gk\lambda\ne0$, commutation of R and S now implies commutation of both with W. The restriction respects conjugation by W and is injective. Thus both global states commute with W. Conversely these global conditions imply the same parity symmetry and a difference proportional to W at every cross pair. This proves all three implications.

In particular, a zero intersection of global supports excludes commuting reductions everywhere. Condition 2 implies global commutation, and commuting positive matrices with positive root fidelity share an eigenvector of positive weight in both. The [parent bound](OCCUPATION.md) gives $F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1\ge r>0$.

## 4. A sharp threshold for commutation

If any cross pair commutes, the two global matrices admit a common eigenbasis within the two parity blocks. Put $h=|\lambda|=|d_\rho-d_\sigma|$, so $0<h\le a$. In each of the four modes the smaller and larger eigenvalues of the two alternatives are $x_\ell$ and $x_\ell+h$. Each state takes the larger value twice, so $\sum_\ell x_\ell=1-2h$. Consequently

$$
F(\rho,\sigma)=\sum_{\ell=1}^4\sqrt{x_\ell(x_\ell+h)}
\ \ge\ \sqrt{(1-2h)(1-h)}
\ \ge\ \sqrt{rb}.
$$

For the first inequality, $f_h(x)=\sqrt{x(x+h)}$ is concave and vanishes at zero. Each $f_h(x_\ell)$ is at least its share $x_\ell/(1-2h)$ of $f_h(1-2h)$. The second bound decreases strictly up to $h=a$.

**Equality.** Necessarily $h=a$, so one state has $d=0$ and the other $d=a$. In the first, positivity kills the $00,11$ coherence. In the second it kills the $01,10$ coherence. Both coherences must agree between states, and parity symmetry excludes the remaining entries. The unique unordered pair attaining equality among commuting reductions is

$$
\operatorname{diag}(0,b,a,0),\qquad \operatorname{diag}(a,r,0,a).
$$

Their only common positive diagonal entry occurs at 01 and gives root fidelity $\sqrt{br}$. Keeping the first state and varying d from a down to zero in the second diagonal state gives commuting examples at every fidelity from $\sqrt{br}$ up to, but excluding, one for distinct states. Noncommutation also occurs above the threshold. Take the sharp pure states $\sqrt b|01\rangle+\sqrt a|10\rangle$ and $\sqrt b|01\rangle+e^{i\theta}\sqrt a|10\rangle$. Their fidelity $|b+ae^{i\theta}|$ ranges from r to one as $\theta$ varies from $\pi$ to zero. Their difference as density matrices is nondiagonal until coincidence.

## 5. What happens at the minimum overlap?

Write $M(d,z,w)$ for a parity-preserving compatible state with $z=\rho_{00,11}$ and $w=\rho_{01,10}$. The complete set of pairs attaining $F=r$ is

$$
\rho=M(d,z,w),\qquad \sigma=M(d,-z,-w),\qquad
|z|=d,\quad |w|=\sqrt{(a-d)(b-d)},\quad 0\le d\le a .
$$

**Necessity.** Write $K=\operatorname{diag}(0,1,-1,0)$. Both global states obey $\rho-J(\rho)=rK$ with the same right side. The parent inequality

$$
F^2\ge\operatorname{Tr}(\rho\sigma)
=r^2+\operatorname{Tr}[\rho J(\sigma)]
$$

forces $\rho J(\sigma)=0$ at equality, since two positive matrices with trace product zero have orthogonal ranges. The same argument gives $J(\rho)\sigma=0$. Expanding both products yields $\rho K=K\sigma$. On the even plane $00,11$ the operator K vanishes, and on the odd plane $01,10$ it acts as Z. The block equations and Hermiticity remove both cross blocks. They give $\sigma_{\rm odd}=Z\rho_{\rm odd}Z$, fixing the same d and opposite w. The $01,01$ entry of $\rho J(\sigma)=0$ now gives $|w|^2=(b-d)(a-d)$.

On the even plane the spin flip fixes each compatible block because its two diagonal entries coincide. Thus the two even blocks have zero product. When $d>0$ they are rank one on orthogonal rays with equal trace $2d$, so they sum to $2dI$ on that plane. This gives $|z|=d$ and opposite coherences. At $d=0$ both vanish.

**Sufficiency.** The even blocks contribute zero fidelity. The odd blocks are outer products of vectors with squared amplitudes $b-d,a-d$ and opposite relative signs. Their absolute inner product is $b-a=r$. This proves the classification.

At $d=a$ the global states commute. The even rays are orthogonal and the odd blocks coincide at $r|01\rangle\langle01|$. This is the only commuting case at minimum fidelity, since for $d<a$ the odd blocks have opposite nonzero coherences with unequal diagonal entries. Yet at every d in this family, all cross pairs have noncommuting reductions.

### Exact size of the local commutator

At $F=r$ both reductions have diagonal $(1-p-q+gkd,q-gkd,p-gkd,gkd)$ with opposite coherences of magnitudes $\sqrt{gk}|z|$ and $\sqrt{gk}|w|$. In each two-dimensional block the trace norm of the commutator is four times the absolute diagonal difference times the coherence magnitude, by direct multiplication. Adding the two contributions gives

$$
\|[R,S]\|_1
=4\sqrt{gk}\left[(1-p-q)d+(q-p)\sqrt{(a-d)(b-d)}\right].
$$

This function of d is concave, since the square root term has negative second derivative in the interior. Its minimum is at $d=0$ for these sites. Indeed $1-p-q\ge11184/12529$ and $q-p\le1088/12529$ imply $(1-p-q)a>(q-p)\sqrt{ab}$. Hence

$$
\|[R,S]\|_1\ge4\sqrt{pq}(q-p)
=\frac{4ij(j^2-i^2)}{12529^2}
\ge\frac{19584}{156975841}\approx0.000124758 .
$$

For fixed i the expression increases in j. At $j=17$, $i(289-i^2)$ is concave on $[1,16]$ and the endpoint values are 288 and 528. Thus $i=1,j=17,d=0$ attains the overall minimum. The numerical bound applies to pairs attaining $F=r$. The all-or-none theorem in section 3 applies to every distinct compatible pair.

The [checks](cross_checks.py) compare the formulas with direct matrix calculations on the 272 cross pairs. These properties depend on the inherited site structure and weights. They do not imply an observation, a physical interaction or a transition in time.
