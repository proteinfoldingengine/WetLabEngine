# Can two identifiable groups be independent?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Parent study](CONSISTENCY.md) · [Questions and prior reasoning](IDENTITY_QUESTION.md) · [Group identification](blind_checks.py) · [Sharing checks](identity_checks.py) · [Conservation follow-up](OCCUPATION.md)

**The 16-site and 17-site groups can be identified from the pair densities even when the two groups are completely independent.** Dependence can also occur without a perfectly shared distinction. In the stated unequal-weight model, exact agreement of two nonconstant local Hermitian observables across the full groups is equivalent to a definite total occupation of one. Once that condition holds, omitting even one positive-weight site prevents exact agreement between the remaining disjoint sets.

## 1. What identification requires

Keep the [parent's site model](CONSISTENCY.md#1-inputs-and-result). The 33 binary sites have diagonal single-site states with occupation probabilities $n_i=i^2/12529$. The 31 internal equalities restrict each group G to its vacuum and its one-excitation direction

$$
|1_G\rangle=\sum_{i\in G}\sqrt{n_i/N_G}\,|1_i\rangle,\qquad N_G=\sum_{i\in G}n_i .
$$

The complete group states in this basis are $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$, where $a=8/67$, $b=59/67$. All references to group observables use their two-dimensional supports.

**Product theorem.** In ordinary finite-dimensional tensor composition, let each of two separate sets of marginal requirements have a solution, $\alpha$ and $\beta$ respectively. Their product $\pi=\alpha\otimes\beta$ meets every requirement that concerns either side alone. This follows immediately by taking the two partial traces. Even complete knowledge of each group state admits this product. If the requirements fix both states, the product is the unique independent completion. The argument applies equally when each group has rich internal correlations or a unique description. A restriction on the joint space would be another premise.

For fixed group states the mutual information in bits is

$$
I(L\!:\!R)=S(\alpha)+S(\beta)-S(\rho)
=\operatorname{Tr}\rho\big[\log_2\rho-\log_2\pi\big].
$$

It vanishes exactly at the product by positivity and the equality criterion for quantum relative entropy. Here the logarithms are evaluated on the occupied supports. Trace distance $D(\rho,\pi)=\|\rho-\pi\|_1/2$ gives a second test with the same zero.

### Recovering the two groups at the product

Take an unordered list of all 528 pair matrices with an opaque token for each endpoint. The input specifies when the same elementary site occurs in two different pairs. Neither the original names, the group memberships, the initial path edges nor a shared choice of local axes is needed by this test.

Connect two tokens if their two-site state has rank two. For sites in one group the state is

$$
(1-n_i-n_j)|00\rangle\langle00|+|v\rangle\langle v|,
\qquad v=\sqrt{n_i}|10\rangle+\sqrt{n_j}|01\rangle.
$$

Both orthogonal terms have positive weight. At the group product, a cross pair is the product of two full-rank single-site densities and has rank four. The rank-two graph therefore consists of two complete components, of sizes 16 and 17. Their unequal sizes distinguish them. Independent basis changes preserve each rank, and a permutation merely permutes the inferred components. This recovers the partition while leaving the original internal edges undetermined.

Site incidence and the elementary tensor factors remain supplied. Without endpoint identification the set of pair ranks gives no assignments to sites. The calculation does not recover elementary factors from a bare four-dimensional density. [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) discuss the importance of the subsystem structure for interpreting correlations.

## 2. When a distinction is exactly shared

For disjoint subsystems A and B define $C_H$ as the maximum absolute covariance of local Hermitian observables X and Y with zero means and unit variances. Use the real symmetrized covariance inner product for operators on the same side. Across sides the operators commute. This definition concerns Hermitian operators only. It prescribes no physical readout. See [Ozawa on quantum perfect correlations](https://arxiv.org/abs/quant-ph/0501081) for the general background.

One may restrict the search to marginal supports. Compression preserves local means and joint expectations, and can only decrease local variances. A centered operator with zero compressed variance contributes zero covariance. Conversely, every supported observable extends by zero outside its support. For the nontrivial finite supports here the normalized maximum exists.

After choosing the sign of Y to make the covariance positive, the squared Hilbert–Schmidt norm

$$
\big\|(X\otimes I-I\otimes Y)\sqrt\rho\big\|_2^2
=2-2\operatorname{Tr}\rho(X\otimes Y)
$$

vanishes exactly at unit covariance. Equivalently, the two operators agree on the occupied joint space. Conversely, any such equality with nonzero variance can be centered and normalized. Testing for agreement allows a common relabeling of values, including replacing an occupation by its complement on one side.

**Full-group theorem.** In the order $00,01,10,11$ the two fixed group marginals give

$$
\operatorname{diag}\rho=(\delta,b-\delta,a-\delta,\delta),\qquad
0\le\delta\le a.
$$

For the sum N of the group occupations, $\langle N\rangle=1$ and $m=\operatorname{Var}(N)=2\delta$. We claim

$$
C_H(L,R)=1\quad\Longleftrightarrow\quad m=0
\quad\Longleftrightarrow\quad \rho\ \text{is supported on } \operatorname{span}\{|01\rangle,|10\rangle\}.
$$

Indeed, agreement on the support gives $(X\otimes I)\rho=(I\otimes Y)\rho$ and the adjoint equality. Taking the partial trace over R and using cyclicity on that factor yields $[X,\alpha]=0$. Likewise $[Y,\beta]=0$. Since $a\ne b$, both observables are diagonal in the group bases. If $\delta>0$, both 00 and 01 have positive weight since $b-\delta>0$. Agreement would require the same X value at 0 to match both Y values. This contradicts nonzero variance. If $\delta=0$, positivity removes both 00 and 11 rows and columns. The left occupation agrees exactly with one minus the right occupation, with variance $ab>0$. The proof covers arbitrary compatible coherences. At balanced weights the conclusion can fail. The equal superposition of 00 and 11 has perfect occupation agreement with a fluctuating total.

### Matched controls

Keep both full group states fixed. Put $u=ab$, $z=\rho_{00,11}$ and $w=\rho_{01,10}$. In these examples all other off-diagonal entries apart from their adjoints vanish.

| State | $(\delta,z,w)$ | Components by pair rank | $m$ | $I$ in bits | $C_H$ |
|---|---|---|---:|---:|---:|
| Product | $(u,0,0)$ | 16 and 17 | 0.210292 | 0 | 0 |
| Diagonal | $(0.119,0,0)$ | 16 and 17 | 0.238 | 0.020618 | 0.131761 |
| Exchange coherence | $(u,0,iu/2)$ | 16 and 17 | 0.210292 | 0.021572 | 0.105146 |
| Joint example | $(0.119,0.050,0)$ | 16 and 17 | 0.238 | 0.051889 | 0.131761 |
| Exact-one mixture | $(0,0,0)$ | 16 and 17 | 0 | 0.527642 | 1 |
| Pure W state | $(0,0,\sqrt u)$ | 33 together | 0 | 1.055285 | 1 |

Exchange coherence in this example preserves every occupation probability of the product. The mixture in the fifth row is separable across the groups and still gives exact agreement. In the last row all site pairs have rank two, so the rank classifier returns one component. This particular diagnostic cannot distinguish the earlier split there. If one retains only the individual site states and takes their product, every pair instead has rank four and there are 33 singleton components.

For the tabulated matrices, centered normalized occupations and the two transverse Pauli directions give $C_H=\max\{|\delta-u|/u,2(|z|+|w|)\}$. Independent local phase choices make z and w real nonnegative. The occupation and transverse covariance blocks then separate, with transverse singular values $2|z\pm w|$. The full-group theorem does not require this special matrix form.

## 3. How much agreement can survive an omitted site?

Assume a state supported on exactly one excitation. It can be mixed. Take disjoint nonempty sets A and B and write p and q for their excitation probabilities and $r=1-p-q$ for the omitted weight. We assume $p,q>0$. For a complete partition the two occupation indicators are complementary. For an incomplete partition the following uniform bound holds,

$$
C_H(A,B)\le 1-r .
$$

**Proof.** On the retained vacuum and the two single-excitation spaces, the joint reduction has vacuum weight r and occupied block

$$
\begin{pmatrix}P&T\\T^\dagger&Q\end{pmatrix}\succeq0,
\qquad \operatorname{Tr}P=p,\quad \operatorname{Tr}Q=q .
$$

There is no coherence with the retained vacuum because the omitted part has a different excitation number there. Local Hermitian operators decompose into terms preserving local occupation and terms joining the vacuum to an excitation. These parts are orthogonal in the local covariance inner products, and their mixed cross covariances vanish. Thus the larger of the two normalized block maxima gives the overall maximum.

**Occupation-preserving part.** Write the two local blocks on A as $x_0$ on the vacuum and X on the excitation space. Only $x_0$ and $\bar x=\operatorname{Tr}(PX)/p$ affect the cross covariance, since both sides cannot be excited together. The variance is at least $p(1-p)(\bar x-x_0)^2$, with equality for constant X on the occupied block. The same argument on B gives a maximum of

$$
\sqrt{\frac{pq}{(1-p)(1-q)}}=\sqrt{\frac{pq}{pq+r}}
\le\frac{1-r}{1+r}\le 1-r,
$$

using $4pq\le(1-r)^2$. Occupation indicators attain the first expression.

**Vacuum-to-excitation part.** For an A operator $|x\rangle\langle0|+|0\rangle\langle x|$ the variance is $x^\dagger Ux$ with $U=(1-p)I+P$. Define $V=(1-q)I+Q$ on B. The cross covariance is $2\operatorname{Re}(x^\dagger T y)$ for the corresponding B vector y. Its normalized maximum is

$$
2\|U^{-1/2}TV^{-1/2}\|_{\rm op}\le 2\sqrt{pq}\le 1-r .
$$

Indeed positivity gives $|x^\dagger T y|^2\le(x^\dagger P x)(y^\dagger Qy)$. Since $P\le pI$, we have $P\le pU$ and similarly $Q\le qV$. This proves the bound for arbitrary mixed single-excitation states.

Every original site has positive weight. Hence any omitted site gives $r>0$ and prevents exact sharing between A and B in this sector. This is a constraint on reduced states. It makes no assertion about a physical loss event.

**Sharp example.** In the pure W state omit site 1, take $A=\{2,6,25,28,29,30,31,32,33\}$, and take B to be the remaining sites. Both sums of squared indices equal 6264. Then $p=q=6264/12529$, $r=1/12529$. The off-diagonal block joins just one occupied direction on each side, so the transverse maximum is $2\sqrt{pq}=12528/12529$. This attains the bound.

## 4. Verification and scope

Run with Python 3.12.16 and NumPy 2.3.5.

~~~sh
python3 -B blind_checks.py
python3 -B identity_checks.py
~~~

[Blind checks](blind_checks.py) and [output](blind_checks.txt) cover seven cases with 24 randomized trials each, seed 16122704. Each trial permutes sites and pair order and uses 33 independent local frames. The input includes all 528 pair matrices and their endpoint incidence. The numerical rank tolerance is $10^{-10}$. The identification proof uses exact ranks and makes no noise-stability claim.

[Sharing checks](identity_checks.py) and [output](identity_checks.txt) compare six full-group controls at tolerance $10^{-10}$. On five sites the pure W state, two-group mixture and partially coherent complex example each give 30 ordered complementary and 150 ordered noncomplementary pairs of nonempty disjoint sets. The script computes the maximum with a real orthonormal basis of centered local Hermitian operators and compares it with the two-block formula. The 33-site equality example uses rational weights and its exact support reduction.

The first sharing run failed a diagnostic comparison in the mixed five-site example, with residual about 0.0212984. The shortcut $2\|T\|_{\rm op}$ omitted the direction-dependent local variances. Replacing it by the normalized expression in section 3 corrected the comparison. The direct covariance calculation, predicted omission bound and tolerance stayed fixed. A partially coherent complex example was added. Both final scripts replayed against their recorded outputs byte for byte.

These statements distinguish recovery of a partition, dependence and exact agreement. Each describes a static state under specified assumptions. They establish no required interaction, physical use of a shared value or independent scientific certification. The [conservation follow-up](OCCUPATION.md) asks what could require the definite total itself.
