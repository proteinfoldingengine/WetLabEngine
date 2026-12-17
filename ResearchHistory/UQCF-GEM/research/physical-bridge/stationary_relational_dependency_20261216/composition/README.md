# Which composition rules follow from the relationships?

UQCF-GEM • Revision 26 follow-up • December 16, 2026 (Arizona)  
Exploratory mathematics, pending independent scientific review.

**The 31 equalities constrain the relative phases of the 272 pairs but leave even a common phase undetermined. Exact alignment across the gap makes both lowering orders vanish on the state.** These are constraints on an operator model. No physical execution, time order or detector is inferred.

[Boundary test](../boundary/README.md) · [Occupation constraints](../CONNECTION.md) · [Normalized equality](../OVERLAP_RECURSION.md) · [Script](check.py) · [Output](results.txt)

## Retained inputs and question

Keep the two classes of 16 and 17 positions recovered from the given equality pattern. Use binary lowering operators $A_i,B_j$ with operator norm at most one and square zero. Write $n_i=\|A_i\sqrt\rho\|_2^2>0$ and similarly for j, where the norm is Hilbert–Schmidt. The normalized maps are $U_i=A_i/\sqrt{n_i}$ and $V_j=B_j/\sqrt{n_j}$. The within-class equalities mean

$$
U_i\sqrt\rho=u,\qquad V_j\sqrt\rho=v
$$

for all i on the left and j on the right. Both u and v have norm one. These are Hilbert–Schmidt vectors, with no extra physical registers. As in the boundary audit, withdraw the usual separate tensor-factor action across the two groups. If that action is assumed, commutation already follows by definition.

## 1. What follows before choosing a phase rule?

The normalized products have the form

$$
U_i V_j\sqrt\rho=U_i v=X_i,\qquad V_j U_i\sqrt\rho=V_j u=Y_j.
$$

One order depends only on i and the other only on j. Neither proportionality nor equality of the two orders follows from these identities.

For an explicit control on the previous product density, keep ordinary left erasures and replace each right erasure $F_j$ by $C F_j$, where C flips every left bit. On the right algebra this is conjugation by $\Pi_{\rm even}+C\Pi_{\rm odd}$, using right parity sectors. Right-only moments and all ordered left–right two-block expectations survive because the product state's right density is parity invariant. Number operators and the original Gram matrix agree. Yet the products for pair i,j are $C F_i^\dagger F_j$ and $C F_i F_j$. Their Hilbert–Schmidt vectors on the density have zero inner product because $F_i^2=0$. Their squared norms are $(1-n_i)n_j$ and $n_i n_j$, both positive. This control allows a right action to change left occupations. That freedom is excluded from the narrower class below.

## 2. A conditional restriction on all 272 phases

Suppose the two orders on this state agree up to a unit scalar, $X_i=q_{ij}Y_j$. If one product is nonzero, the entire grid is nonzero with the same norm. Comparing a row and column through a reference pair gives

$$
q_{ij}q_{kh}=q_{ih}q_{kj},\qquad q_{ij}=w_i\overline{t_j},\qquad |w_i|=|t_j|=1 .
$$

Thus the phase matrix has rank one. Of 272 phase entries only 16 + 17 − 1 = 32 angles can vary independently. The common change of phase of w and t cancels. This is a consequence of the original equalities **conditional on scalar exchange**. The count does not assign any probability to the angles.

**Realization of every such array.** On the same bit strings let $F_i$ denote ordinary erasure and $N_i$ occupation. Put

$$
A_i=\left(\prod_{j\in R}t_j^{N_j}\right) F_i,\qquad
B_j=\left(\prod_{i\in L}w_i^{N_i}\right) F_j .
$$

Each erasure preserves every other occupation. In either group these operators obey the ordinary internal algebra, and the common unitary multiplier preserves the within-group vector equalities. On the original product density all internal expectations agree with the ordinary ones. In a word with zero net group number change the multipliers cancel. Words changing group number have zero expectation. For ordered two-block expectations each group must separately have zero net change, so these also agree. For example, in a left–right–left word the middle block must preserve right number to contribute. Its left multiplier then cancels. A right multiplier left by the first left block may conjugate this middle block when the left multipliers on the two ends have opposite exponents. **This can change a three-block moment for varying phases.** Only the two-block conclusion holds for arbitrary arrays. For a uniform multiplier depending solely on total group number the conjugation has no effect on a number-preserving block.

On a string with i and j occupied the two erasures in opposite orders differ by $w_i/t_j$. Both vanish if either site is empty. This verifies the rule on every string and gives associative matrix products. No additional storage is used. The choices of w and t are mathematical controls.

## 3. Preservation after the opposite action

Require each of the 31 original equalities to remain true on the vector obtained after one normalized opposite-side lowering. For a left edge i,k this requires $X_i=X_k$. For a right edge j,h it requires $Y_j=Y_h$. Connectedness within each component therefore leaves a **single common phase** whenever the products are nonzero. This persistence requirement is an additional condition. Equality on the initial state alone does not imply it.

Every common phase remains possible. Set $A_i=F_i$ and $B_j=e^{i\theta N_L}F_j$, where $N_L$ counts left occupations. Then $A_i B_j=e^{i\theta}B_j A_i$. Conjugating only the right algebra by $e^{-i\theta N_L N_R}$ gives this representation. The product density commutes with that unitary. All ordered moments through three alternating blocks agree with the ordinary case by the number argument above. Rephasing individual erasures or a common basis change leaves the ratio invariant. Exchanging the order convention conjugates the ratio. A separately assumed scalar rule for self-adjoint involutions forces the ratio to square to one. That assumption does not hold for general lowering maps.

## 4. The aligned limit removes this diagnostic

Write $c=|\langle u,v\rangle|$. By nilpotence $A_i u=0$ and $B_j v=0$. Projecting v onto the line of u and conversely gives the representation-independent bound for these contractions

$$
\|[A_i,B_j]\sqrt\rho\|_2\ \le\
(\sqrt{n_i}+\sqrt{n_j})\sqrt{1-c^2}.
$$

Indeed the first product has norm at most $\sqrt{n_j}\sqrt{1-c^2}$ and the second at most $\sqrt{n_i}\sqrt{1-c^2}$. If even one cross pair is aligned up to phase, $c=1$ for every pair. Both products then vanish separately on this state. Their ratio is undefined. This does not imply commutation as operators. Removing the double occupation alone also kills the orders in the next family, without requiring any alignment.

## 5. Sharp quantitative test on the original occupied support

Restore $n_i=i^2/12529$, $a=8/67$, $b=59/67$ and the two-group support in [the earlier proof](../CONNECTION.md). Keep the explicit phase realization in section 2 and the complete group marginals in the original bit coordinates. The diagonal on the four support rays is $(d,b-d,a-d,d)$, with exchange entry z between 10 and 01. The mixed overlap of lowerings comes only from the singly occupied rays, on which the multipliers for the occupied side are one. Thus

$$
c=\frac{|z|}{\sqrt{ab}},\qquad
ab c^2\le(a-d)(b-d),\qquad
d\le d_{\max}=\frac{1-\sqrt{(a-b)^2+4ab c^2}}{2}.
$$

Only the double occupation contributes to two erasures. For $\theta_{ij}=\arg q_{ij}$ the normalized squared difference obeys

$$
\frac{\|[A_i,B_j]\sqrt\rho\|_2^2}{4n_i n_j}
=\frac{d}{ab}\sin^2(\theta_{ij}/2)
\le \frac{d_{\max}}{ab}.
$$

The denominator is the maximum squared difference on the independent product in this phase family. This ratio is dimensionless and can exceed one. It is not a probability. The bound is sharp simultaneously on every cross pair. Choose the allowed four-ray diagonal at $d_{\max}$ with $z=c\sqrt{ab}$ and no other off-diagonal entries, and the common sign −1. The central minor saturates positivity. The occupation weights and internal relations remain fixed.

| Normalized alignment c | Upper bound relative to independent maximum |
|---:|---:|
| 0 | 1.135593220 |
| 0.90 | 0.193955454 |
| 0.99 | 0.019941814 |
| 0.999 | 0.001999420 |
| 1 | 0 |

This comparison varies the state as a mathematical control. There is no proposed path between these states. For fixed scalar exchange the two ordered outputs differ only by a phase, so the individual unnormalized output densities agree. The squared difference compares amplitudes. Its physical use would require a comparison mechanism. It cannot itself certify a measured contrast, a dynamics or an initiation.

## 6. A complementary comparison survives exact alignment

Consider an adjoint (raising operator), which is not an inverse of erasure. In the explicit bit-string family the two mixed orders obey

$$
A_i B_j^\dagger=\overline{q_{ij}} B_j^\dagger A_i .
$$

Only strings with i occupied and j empty contribute. Creating j first adds the multiplier $t_j$ to the subsequent left erasure. Erasing i first removes the factor $\overline{w_i}$ from the subsequent right creation. Their ratio is $t_j\overline{w_i}$. This is an operator identity in the explicit family, stronger than the on-state scalar premise in section 2.

The magnitude of $\langle B_j^\dagger A_i\rangle$ is $c\sqrt{n_i n_j}$ by definition. In the aligned single-excitation control with real positive amplitudes it equals $ij/12529$. The ratio

$$
\frac{\langle A_i B_j^\dagger\rangle}{\langle B_j^\dagger A_i\rangle}=\overline{q_{ij}}
$$

is therefore defined whenever c is nonzero. Individual rephasings of the two operators cancel. At perfect alignment the two-erasure products vanish but this mixed moment ratio still distinguishes every possible phase in the family. The script evaluates both complex moments directly on all 272 pairs for each of six arrays. A scalar product on the initial state alone does not give the numerator. At the previous product control c is zero and this ratio is undefined.

This mathematical comparison is not a physical readout. In particular, the two individual ordered operations can give identical output densities. A real or imaginary component of the mixed moment would need to enter an existing interaction for the phase to have a demonstrated consequence.

## Reproduction and limits

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here using Python 3.10+ and the standard library. The script hash-checks [the parent code](../boundary/check.py). The finite checks use Gaussian rational pairs for phase arithmetic, integer sparse vectors for bit strings, and rational minors. Only the final display table uses rounded decimal square roots. The 97,920 rectangle checks count 16,320 rectangles in each of six arrays. The 303 cases test the two-group positivity calculation and the bound. The proofs cover the continuous families. No empirical evidence or independent scientific approval is claimed.

A next test is to search the inherited operations for one that uses the mixed moment without supplying an order comparator, orientation or new coupling. Compare the same aligned state with different allowed composition phases and hold all other inputs fixed.
