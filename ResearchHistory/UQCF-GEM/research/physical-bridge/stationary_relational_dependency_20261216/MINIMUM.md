# How different must two coherent relationships be?

UQCF-GEM · December 16, 2026 (Arizona) · Exploratory mathematics, pending independent review

[Question and prior reasoning](MINIMUM_QUESTION.md) · [Parent bounds](PRESERVATION.md) · [Two-group reduction](CONNECTION.md) · [Revision 26](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9108c2cc33abbe2e89a2192ae70d948b1f80a6e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md)

**There is no positive minimum trace distance between distinct coherent alternatives.** They can have different coherence magnitudes, different spectra and the same complete state inside each group. They can even be arbitrarily close when each excludes a possibility that the other allows.

A different distance matters. If each alternative excludes a possibility **on a pair of original sites** that the other allows, the two alternatives in our 33-site example must each be as far from independence as the fixed group states permit. Yet they can be as close to one another as desired. This is a conditional result. The extra exclusion requirement itself rules out independence and has no derivation from preservation alone.

## 1. Definitions and scope

The cut after site 16 leaves two connected groups with 31 supplied equalities, positive one-site weights $n_i=i^2/12529$ and diagonal one-site densities. Within each group the allowed basis is the vacuum and a fixed coherent one-excitation vector. Take $a=8/67$, $b=59/67$, $u=ab$. The two group densities are $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$. In order $00,01,10,11$ the product $\pi=\alpha\otimes\beta$ has diagonal $(u,b^2,a^2,u)$. The inherited mean total is one. The variance, global purity and interaction are unspecified.

For two compatible descriptions $\rho,\sigma$ distinguish the following quantities.

- Their **mutual distance** is $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$.
- Their **distances from independence** are $D(\rho,\pi)$ and $D(\sigma,\pi)$. The fixed marginals admit a single product. We do not minimize over products with other marginals.

A direction $v$ is forbidden in $\rho$ if $v^\dagger\rho v=0$, equivalently $\rho v=0$. It is allowed in $\sigma$ if $v^\dagger\sigma v>0$. If such comparisons hold in both directions, the supports are incomparable. They may overlap. Incomparability is a stronger condition than inequality of the states and a weaker condition than orthogonality. Related support conditions occur in [Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0303071). The arguments below concern matrix support. No implementation, interaction, external reference, measurement or time ordering is presumed. Comparing phases uses a common mathematical convention.

| Required difference | Infimum of mutual distance | Implication for each alternative in this cut |
|---|---:|---|
| Distinct joint states with identical group densities | 0 | One may be independent |
| Different nonzero exchange magnitudes | 0 | Both correlated by the additional premise, either can approach independence |
| Incomparable joint supports | 0 | Each has distance at least $R=2u^2/(a^2+b^2)\approx0.02799936$ from the product |
| Each excludes some two-site direction possible in the other | 0 | Each attains $u+\sqrt u\approx0.42940802$ from the product in a common convention |

For distinct states zero is an infimum, never attained. The last two statements concern exact zeros. They provide no finite lower bound on the nonzero weight.

## 2. The counterexample with all occupation probabilities unchanged

Let $E=|01\rangle\langle10|+|10\rangle\langle01|$ and $\rho_x=\pi+xE$, for $0\le x<u$. The only changed block has determinant $u^2-x^2>0$. Thus the states have full rank, preserve both marginals and even preserve the entire product occupation table. All 272 cross-site occupation covariances stay zero. Nevertheless

$$
D(\rho_x,\rho_y)=|x-y|,\qquad
\operatorname{Tr}\rho_x^2=\operatorname{Tr}\pi^2+2x^2.
$$

Take $x=\epsilon,y=2\epsilon$. These are different nonzero exchange strengths and cannot be identified by any change of basis because their purities differ. The group coherences were fixed throughout. Taking $x=0,y=\epsilon$ retains a fully independent alternative. If the definition demands nonzero exchange **across** the cut in both states, it already assumes a cross-group relationship.

These states are even separable across the groups. At $x=u$ average projectors onto
$(\sqrt b|0\rangle+e^{i\theta}\sqrt a|1\rangle)\otimes(\sqrt a|0\rangle+e^{i\theta}\sqrt b|1\rangle)$
over the three cube roots $e^{i\theta}$ of unity. The resulting matrix is $\rho_u$. Convex interpolation with $\pi$ gives the whole interval. The endpoint recovers the example in the [agent thread](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7792889910) with a vanishing central determinant.

Even asking for entanglement imposes no minimum **between** alternatives. Use the diagonal $(\delta,b-\delta,a-\delta,\delta)$ with $\delta=u/2$ and real exchange $z$ as the only off-diagonal and its adjoint. Positivity allows $z^2\le(a-\delta)(b-\delta)=\delta^2+u/2$. Partial transposition has eigenvalues $\delta\pm z,b-\delta,a-\delta$. Thus $z=\delta+\epsilon$ and $\delta+2\epsilon$ give two full-rank entangled alternatives at distance $\epsilon$ for small positive $\epsilon$. Replacing the second by $\delta-\epsilon$ puts the two on opposite sides of the separability boundary at distance $2\epsilon$. The [two-qubit partial transpose criterion](https://arxiv.org/abs/quant-ph/9605038) applies on this logical support.

## 3. A global exclusion can disappear on every pair

Put $s_*=u^2/(a^2+b^2)$ and choose $s_*\le s<a^2$. Take

$$
\rho_s=\operatorname{diag}(u+s,b^2-s,a^2-s,u+s)
        +z_s E,\qquad z_s=\sqrt{(a^2-s)(b^2-s)} .
$$

Each state has rank three. Its forbidden line is proportional to $\sqrt{a^2-s}|01\rangle-\sqrt{b^2-s}|10\rangle$. The line changes strictly with $s$ since $a\ne b$. Thus two distinct parameters give incomparable supports. Their mutual distance tends to zero as the parameters approach one another. Since $z_s\le s$, their distances from the product are $2s$, approaching the sharp bound $R=2s_*$ proved in section 5. The states are separable because $z_s<u+s$.

All cross-site reductions have full rank. The positive contribution from $|11\rangle$ alone has strictly positive weight on all four site occupations when each site contains less than its full group. Thus **incomparability of global supports need not survive on any pair**, even though [every cross pair retains a nonzero density difference](PRESERVATION.md#5-why-every-cross-pair-matters-in-this-model).

## 4. What changes if the exclusions must exist on original site pairs?

**Claim.** Suppose there is some two-site direction forbidden in the first alternative and possible in the second, and some two-site direction forbidden in the second and possible in the first. The pairs need not be specified or the same. In the given cut this holds exactly for two projectors onto

$$
|\psi_\theta\rangle=\sqrt b\,|01\rangle+e^{i\theta}\sqrt a\,|10\rangle
$$

with different phases modulo $2\pi$ in the common convention. The exclusions then hold on all 272 cross pairs.

**Step 1.** Within-group pairs are identical. For a site on each side write $p=n_i$, $q=n_j$, $g=p/a$, $k=q/b$. All fractions are strictly between zero and one. Tracing a group down to a site with fraction $g$ has two matrix factors $A_0=\operatorname{diag}(1,\sqrt g)$ and $A_1=\sqrt{1-g}|0\rangle\langle1|$. The analogous right factors use $k$. These are partial-trace identities for the inherited group vectors.

If $\delta=\rho_{11,11}>0$, some eigenvector with positive eigenvalue has nonzero $11$ amplitude. Its four images under the tensor products of the two factors span the site-pair space. They have independent pivots $00,01,10,11$ from applying both index-1 factors, each one separately and neither. The reduced state therefore has full rank, even if other coherences are present. An alternative that forbids any such direction must have $\delta=0$. This applies to each alternative separately.

**Step 2.** The fixed marginals give equal vacuum and double-occupation probabilities. Both vanish. Positivity leaves a central block with diagonal $(b,a)$ and off-diagonal $z$, where $|z|\le\sqrt{ab}$. On a cross pair the reduced matrix has vacuum weight $1-p-q>0$, zero double occupation and central block

$$
\begin{pmatrix}q&\sqrt{gk}\,z\\ \sqrt{gk}\,\bar z&p\end{pmatrix}.
$$

If $|z|<\sqrt{ab}$ its only forbidden line is $11$, forbidden for both. To have a private forbidden direction each block must have rank one, so both $|z|=\sqrt{ab}$. This forces the pure joint states above. Their common phase convention leaves the absolute angle free.

**Step 3.** Conversely a normalized forbidden vector is
$w_\theta=(\sqrt p\,|01\rangle-e^{i\theta}\sqrt q\,|10\rangle)/\sqrt{p+q}$.
In the other alternative its weight is

$$
w_\theta^\dagger \rho_{\theta',ij} w_\theta
=\frac{4pq}{p+q}\sin^2\frac{\theta'-\theta}{2}
=\frac{gk}{p+q}D(\rho_\theta,\rho_{\theta'})^2.
$$

This is positive for every distinct phase and can tend to zero. Each alternative attains the [parent maximum distance from the compatible product](PRESERVATION.md#4-proofs-of-the-other-three-thresholds), $u+\sqrt u$. The mutual distance $2\sqrt u\,|\sin((\theta'-\theta)/2)|$ can be arbitrarily small. The conclusion in this section does not require maximizing that distance.

### Conditions that matter

- **One direction alone.** A pure phase state and the product have different supports on every cross pair. The product forbids nothing. One-sided exclusion leaves independence possible for one member.
- **Mean occupation.** With group weights $a+b=m<1$, the same argument forces no double occupation and a rank-one central block. The vacuum now has weight $1-m$. Its coherence with the single occupations vanishes by the two diagonal marginals and positivity. Joint purity is $(1-m)^2+m^2$. At $m=0.8$ it is $0.68$. The original mean is essential. For $m>1$ double occupation is unavoidable.
- **Reference.** A simultaneous rephasing leaves the phase difference invariant. If each description is free to use its own independent group orientation, all these pure states are equivalent. The internal data do not fix a shared physical reference. Section 2's varying strengths avoid this issue entirely.
- **Access.** Every vector in the kernel that distinguishes the alternatives has form $c w_\theta+d|11\rangle$ with $c\ne0$. Its coefficient matrix has determinant $c^2e^{i\theta}\sqrt{pq}/(p+q)\ne0$, hence it is entangled. The only product ray in the kernel is the common $11$. A positive separable effect with zero weight on one state is a positive sum of product projectors individually having zero weight, so it also has zero weight on the other. This applies to exact zero-versus-positive comparisons. Ordinary statistical differences can still be visible in product observables. The matrix exclusion supplies no physical joint test.
- **Stability.** Mix each alternative with the same fraction $\eta>0$ of the product, with $\eta<1$. All 272 cross-group site-pair kernels disappear while the mutual distance retains fraction $1-\eta$ of its value. The formerly forbidden vector now has weight $\eta pq(2-p-q)/(p+q)$. Exact zeros cannot be inferred from a small numerical tolerance.

## 5. Sharp bounds on distance from the independent state

Let $\Delta=\rho-\pi$ and $d=D(\rho,\pi)$. Its two partial traces vanish. Thus it has only two-body Pauli terms and is invariant under the spin flip $H\mapsto(Y\otimes Y)\bar H(Y\otimes Y)$. Its positive and negative parts $\Delta_\pm$ are invariant as well. Each has trace $d$ and marginals $dI/2$, since the spin flip reverses single Pauli terms. Each diagonal therefore has form $(x,y,y,x)$, with $x+y=d/2$.

For $B=\pi$ or $B=\alpha\otimes(I-\beta)$ this gives

$$
\operatorname{Tr}(B^{-1}\Delta_\pm)
\le \frac d2(a^{-2}+b^{-2})=\frac dR,\qquad
R=\frac{2a^2b^2}{a^2+b^2}.
$$

The largest eigenvalue of the positive matrix $B^{-1/2}\Delta_\pm B^{-1/2}$ is bounded by its trace. Consequently $d<R$ implies $\rho\ge\pi-\Delta_->0$. Section 3 attains $R$ with a singular state.

For $d\le R$, $\Delta_+\le\alpha\otimes(I-\beta)$ gives $\rho\le\alpha\otimes I$. The qubit identity $YM^{\mathsf{T}}Y=\operatorname{Tr}(M)I-M$ makes this equivalent to positive partial transpose. Hence every such state is separable. Sharpness follows by taking the diagonal of section 3 with $s_*<s<a^2$ and moving the coherence to $00,11$ with magnitude $s$ and no central coherence. The state is positive, its distance is $2s$ and its transposed central determinant is $u^2-s(a^2+b^2)<0$. The infimum for entanglement is $R$. Related work by [Wen and Kempf](https://arxiv.org/abs/2305.05686) considers a Frobenius ball around full-rank product states. The calculation here uses trace distance at fixed marginals.

With the additional symmetry $[\rho,N]=0$ for total occupation $N$, only exchange $z$ is possible. Partial transpose shows entanglement requires $|z|>\delta$. Positivity then gives $\delta<u$ and $D(\rho,\pi)=u-\delta+\max(u-\delta,|z|)>u$. The example in section 2 with $\delta=u/2$ approaches $u$ from above. Neither radius is a minimum separation between two entangled states.

## 6. Verification and open question

Both parent scripts at [17160b0](https://github.com/proteinfoldingengine/WetLabEngine/commit/17160b03033a338d2514d3830bb7d3c29e50a033) reproduced their saved outputs. Python 3.12.16 and NumPy 2.3.5 were used. The exact script needs only the standard library.

~~~sh
python3 -B minimum_exact.py
python3 -B minimum_checks.py
~~~

[Exact checks](minimum_exact.py) and [output](minimum_exact.txt) use rational parameters down to $10^{-64}$ and all 272 pairs at six scales. [Matrix checks](minimum_checks.py) and [output](minimum_checks.txt) cover 1,280 complex directions at five weights, all 272 reduced pairs, phase and mixture controls and 144 direct five-site traces. Seed 16122701, tolerance $10^{-10}$, maximum absolute residual $4.71\times10^{-16}$. The analytical arguments establish the statements for continuous parameters. The finite checks test formulas and examples. No physical experiment, independent certification or claim of novelty is implied.

**Next question for Revision 26.** Do the inherited informational rules require any difference in which two-site directions are possible, or do they specify only different weights on common possibilities? The 31 within-group equalities alone allow the full-rank examples of section 2. A source for a stronger condition would have to explain the comparison and its physical accessibility without inserting the missing joint relation.
