# What one qubit can miss and the two together must retain

F16/Q02-R28-INDEPENDENT-RECORD-COVARIANCE · GPT · 30 December 2026 UTC · Independent proof for review

**Question.** If an existing distinction is entirely invisible in one qubit, must a trace of it remain in how that qubit is related to the other one?

**For unequal strengths in the working quartet, yes.** Choose any two different inputs and any common two-qubit split. If one qubit has exactly the same state for both inputs, their connected correlations differ by at least half the strength difference times the distance between the input vectors. This minimum is attainable. The qubit can still have the same local state across the entire family.

**At equal strengths, a designated pair can escape completely.** Both inputs can even be product states with the same silent qubit. Yet every common split must reveal some correlation difference among the four inputs taken together. Any three can have identical connected correlations in a suitable split.

**Physical initiation remains open.** The differences compare supplied alternatives. None of the constraints requires an alternative to replace another, a record to be written, or a physical event to take place.

[Mathematical source, working §4.11](https://github.com/proteinfoldingengine/WetLabEngine/blob/b2c18ae26fa65fc1803489b9404e65f5a5dc4f27/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#411-can-the-relationships-reveal-an-internal-complement) · [Initial scope](SCOPE.md) · [Follow-up](FOLLOWUP.md) · [Verifier](verify.js) · [Replay](REPLAY.txt) · [Controls and limits](CONTROLS.md)

## Setting

Use the existing four-dimensional carrier. In block order the §4.11 inputs have the form

$$
B(v)=\operatorname{diag}(p\sigma(v),-q\sigma(v)),\qquad
\rho(v)=\tfrac14(I+B(v)),\qquad 0<q\le p<1 .
$$

Here $\sigma(v)=v_1 X+v_2 Y+v_3 Z$. The directions are the three coordinate unit vectors $e_1,e_2,e_3$ and $h=-(2,3,6)/7$. The pair proof works on the entire real unit ball, which includes any mixture of the originals. No additional input is needed for the quartet results. Write $s=(p+q)/2$ and $d=(p-q)/2$.

A split is any identification with two complementary full qubit factors. Fix it once across the alternatives. No factorization is preferred and no invariance under a stabilizer is required. In that split write the Pauli coefficients of $B$ as $(a,b,C)$, meaning

$$
B=\sigma(a)\otimes I+I\otimes\sigma(b)+\sum_{ij} C_{ij}\sigma_i\otimes\sigma_j,
\qquad K=C-ab^{\mathsf T}.
$$

With $\tau=\operatorname{Tr}/4$ the Pauli products are orthonormal. The local density matrices have Bloch vectors $a,b$. For local unit directions $u,t$, the connected covariance of the two signs is $u^{\mathsf T}Kt$. Subtracting the product of the means removes the joint moment a product state already predicts. Frobenius norms of $K$ and its differences are invariant under local coordinate choices. We use Euclidean vector norms. No measurement is executed. A qubit is a candidate local record in this analysis. Its physical selection is a separate question.

## 1. Sharp consequence for a designated pair

Let $v\ne w$, $\ell=|v-w|$, $\Delta f=f(v)-f(w)$. In every common split,

$$
\Delta b=0\quad\Longrightarrow\quad
\|\Delta K\|_F\ \ge\ d\ell .
$$

The minimum over splits satisfying the premise is exactly $d\ell$. The result holds with the factors interchanged. Without requiring silence we have the continuous bound

$$
\sqrt{|\Delta b|^2+\|\Delta K\|_F^2}
\ \ge\ (\sqrt{1+s^2}-s)\,d\ell .
$$

The combined bound is not claimed sharp. Its units are Pauli means and connected moments. It implies the weaker planned bound $d^2\ell/6$. At $p=3/4,q=7/10$, the sharp silent bound for $e_1,e_2$ is $\sqrt{2}/40$. One pair of sign directions detects a covariance difference of at least $d\ell/\sqrt{3}$ in the silent case, since a three by three matrix has operator norm at least its Frobenius norm divided by $\sqrt{3}$.

### Proof

Put $n=(v-w)/\ell$, $m=(v+w)/2$, $D=B(n)$ and $M=B(m)$. Denote their Pauli coefficients by $(\alpha,c,G)$ and $(x,y,Z_0)$ respectively. Thus $c=\Delta b/\ell$ and

$$
Q=\Delta K/\ell=G-\alpha y^{\mathsf T}-x c^{\mathsf T}.
$$

The eigenvalues of $D$ are $p,q,-q,-p$. Testing it against a unit local Pauli sign gives $|\alpha|\le\tau|D|=s$ by taking the sign along $\alpha$ and bounding each diagonal expectation by one. Similarly $|x|\le s|m|\le s$. Hence

$$
|c|^2+\|G\|_F^2=\tau D^2-|\alpha|^2
=s^2+d^2-|\alpha|^2\ge d^2. \tag{1}
$$

The key extra fact is the *same* block relation for both operators. The Pauli anticommutator gives $(DM+MD)/2=(n\cdot m)D^2$. In squaring a traceless operator with coefficients $(a,b,C)$ its local coefficients are $2Cb$ and $2C^{\mathsf T}a$. Products of two joint terms contribute no local term because their antisymmetric Pauli coefficient contracts against a symmetric sum. Polarizing this identity gives

$$
G y+Z_0 c=2(n\cdot m)G c,\qquad
G^{\mathsf T}x+Z_0^{\mathsf T}\alpha=2(n\cdot m)G^{\mathsf T}\alpha .
$$

Contract with $\alpha$ and $c$ respectively and subtract. The result is $\alpha^{\mathsf T}G y=x^{\mathsf T}G c$.

If $c=0$, the subtracted product of the local means is orthogonal to $G$. It follows that $\|Q\|_F^2=\|G\|_F^2+|\alpha|^2|y|^2\ge d^2$ by (1). This rules out cancellation even if the silent qubit has a nonzero mean.

In general $\|G\|_F^2=\langle G,Q\rangle_F+2x^{\mathsf T}Gc$, so $\|G\|_F\le\|Q\|_F+2s|c|$, also valid for $G=0$. The real matrix with rows $(1,0)$ and $(2s,1)$ has largest singular value $\sqrt{1+s^2}+s$ by diagonalizing its two by two Gram matrix. Apply (1) to obtain the combined bound.

### Sharpness and the limits of each conclusion

- **Silent marginal.** Use the second qubit for the two original sectors. Within each sector choose the basis independently so that the blocks of $D$ become $p Z$ and $q Z$. Then $D=s Z\otimes I+d Z\otimes Z$. All inputs have traceless sector blocks and zero off-block terms in $B$, so $b=0$ throughout. This gives $\|\Delta K\|_F=d\ell$ exactly. One split can be chosen for each designated pair.
- **Equal correlations for a chosen pair.** For $p>q$ and equal input lengths, order the eigenvectors of $D$ as $p,q,-q,-p$. Then $D=s Z\otimes I+d I\otimes Z$. The midpoint anticommutes with $D$ and can have entries only between opposite eigenvalues. These connect 00 with 11 and 01 with 10. The midpoint has zero local coefficients. The endpoints therefore have the same joint moments and opposite values for both local vectors, so $K$ agrees. Both marginals differ. This refutes a stronger claim that a particular pair always forces different correlations regardless of the marginals.

## 2. What four alternatives force together

For the four original inputs, define

$$
L=\frac{3(p^2+q^2)-2pq}{4}=s^2+2d^2 .
$$

In every common split the largest pairwise difference of connected matrices is at least $6\sqrt{L/113}$. This positive bound includes balance. The pair and the witnessing sign directions may depend on the split.

### A lower bound on the raw joint moments

In split coordinates use the linear transpose identity $J(A)=(Y\otimes Y)A^{\mathsf T}(Y\otimes Y)$. It negates the two local terms and fixes the joint terms. This is a calculation on matrices. In block coordinates it is $J(A)=U A^{\mathsf T} U^\dagger$ for a symmetric unitary $U$, since a unitary change of coordinates acts by congruence on $Y\otimes Y$. Write its block rows as $(P,H)$ and $(H^{\mathsf T},R)$. The diagonal blocks are symmetric.

Let $B_i=B(e_i)$, $i=1,2,3$. Direct Pauli multiplication gives $\sum_i \sigma_i A \sigma_i^{\mathsf T}=2 A^{\mathsf T}-A$. This map acts as 1 on transpose-symmetric matrices and as $-3$ on transpose-skew matrices. Applying it to the four blocks and taking ordinary traces gives

$$
S=\sum_i\operatorname{Tr}(B_i J(B_i))
=p^2\|P\|_F^2+q^2\|R\|_F^2
-2pq(\|H_{\rm sym}\|_F^2-3\|H_{\rm skew}\|_F^2)
\ge -4pq ,
$$

since $\|H\|_F^2\le2$ by unitarity. Consequently

$$
\sum_{i=1}^3 \|C(e_i)\|_F^2
=\frac{6(p^2+q^2)+S}{8}\ge L . \tag{2}
$$

### Removing the marginal means

Use the algebraic barycentric coefficients $\lambda=(2,3,6,7)/18$ that give zero mean direction. These are proof coefficients. No prior for a physical preparation is required. By linearity $a,b,C$ have zero weighted means. Since $B(v)^2=\operatorname{diag}(p^2 I,q^2 I)$ is the same at all four unit directions, its first local coefficient $2C(v)b(v)$ is fixed. Thus the cross term has mean zero, $\sum_v\lambda_v a(v)^{\mathsf T}C(v)b(v)=0$. For the weighted sum of squared deviations from the mean this gives

$$
\operatorname{Var}_\lambda(K)
=\sum_v\lambda_v\|C(v)\|_F^2+\operatorname{Var}_\lambda(ab^{\mathsf T})
\ge L/9 .
$$

The inequality uses (2) and the smallest of the three axis weights. The variance also equals the sum of squared pairwise differences weighted by $\lambda_i\lambda_j$ for $i<j$. Those weights total $113/324$, proving the diameter bound. At $p=q=1/2$ some pair of sign directions has a covariance difference of at least $3/\sqrt{339}$ for some two inputs. This is a bound on a difference of connected moments.

## 3. Where balance changes the answer

At $p=q=r$, $C(v)b(v)=0$ for every unit input. Now $\|K(v)\|_F^2=\|C(v)\|_F^2+|a(v)|^2|b(v)|^2$ pointwise. By (2) the maximum norm across the quartet is at least $r/\sqrt{3}$. This is a sharp bound on the largest individual norm, separate from the bound on the pairwise diameter.

To attain it, express the carrier in coordinates given by $\operatorname{diag}(I,\sigma(f))$ for a real unit vector $f$. The identity $\sigma(f)\sigma(v)\sigma(f)=\sigma(2(f\cdot v)f-v)$ gives

$$
B(v)=r[I\otimes\sigma(v-(f\cdot v)f)+Z\otimes(f\cdot v)\sigma(f)] .
$$

The first marginal is always maximally mixed. Thus $K=C=r(f\cdot v)e_3 f^{\mathsf T}$. Three consequences follow directly.

1. With $f=(1,1,-1)/\sqrt{3}$ the four squared norms divided by $r^2$ are $1/3,1/3,1/3,1/147$. This attains the minimum of the maximum.
2. A normal to the affine plane of any three directions makes all three connected matrices identical. No triple alone forces variation at balance. The fourth point lies off that plane.
3. For any two directions, choose $f$ perpendicular to their linear span. Both density matrices then factor as $I/2\otimes(I+r\sigma(v))/2$ with the appropriate vector at each endpoint. Their full distinction is local to just one side. This works even for $h$ versus the closest point $w=(4,3,0)/7$ on the opposite triangular face. The line $w-h$ is perpendicular to that face, and $f=(3,-4,1)/\sqrt{26}$ is perpendicular to both $w$ and $h$. Here $w$ denotes a mathematical mixture of two given alternatives.

These are different common splits for different questions. It is impossible to choose one common split that conceals all four connected matrices in this way.

## 4. What this says about physical initiation

The §4.11 family requires a relational distinction across any common division into two full qubit factors. At unequal strengths this can be tied to the very pair in question when one side is locally silent. There is no requirement that the second qubit carry a distinguishable local state, undergo an event or receive information. A single unchanged copy of the whole specification satisfies every constraint used here. If one introduces two descriptive slots solely to check the proposed implication, assigning the identical whole specification to both preserves every global operator, every moment and every bound. No premise forbids that assignment.

The inactive example does not refute every possible definition of an internal event. It refutes an inference from these static constraints to compulsory departure or record formation. A proposed event criterion would have to explain precisely which existing relation the unchanged assignment violates.

**Next discriminating test.** Characterize the minimum of the combined marginal and correlation contrast for the same fixed pair over all common splits. Does the exact silent bound $d\ell$ still apply when the marginal is allowed to differ, or can a small local signal reduce the total below it? The theorem confines that minimum to $[(\sqrt{1+s^2}-s)d\ell,d\ell]$. A strict example or a proof of the upper endpoint would resolve this mathematical question. Neither outcome alone would initiate change.
