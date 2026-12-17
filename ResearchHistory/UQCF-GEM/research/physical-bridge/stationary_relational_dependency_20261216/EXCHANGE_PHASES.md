# Which exchange phases follow from the internal relationships?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Overview](PHASES.md) · [Original equality conditions](OVERLAP_RECURSION.md#3-why-two-extremal-edges-always-force-the-third) · [Group reduction](CONSISTENCY.md#1-inputs-and-result) · [Checks](phase_checks.py)

**Every defined exchange loop in the inherited model has phase zero.** This holds even if each original equality is weakened to require only maximal overlap in magnitude. The existence of an exchange loop joining the two groups remains optional. A different kind of loop, built from matrix entries between the four joint configurations, can have nonzero phase.

## 1. What the premises supply

On the binary sites let $F_i=|0\rangle\langle1|_i$, $n_i=\operatorname{Tr}(\rho F_i^\dagger F_i)>0$ and

$$
u_i=F_i\sqrt\rho/\sqrt{n_i},\qquad
G_{ij}=\langle u_i,u_j\rangle_{\mathrm{HS}}
=\frac{\operatorname{Tr}(\rho F_i^\dagger F_j)}{\sqrt{n_i n_j}} .
$$

G is a positive semidefinite Gram matrix with unit diagonal. Its entries are normalized exchange correlations in a single state. The operators specify matrix elements and need never be applied physically. The argument uses no particular numerical values of the positive weights, fixed total excitation number or purity. A zero weight gives no normalized exchange phase at that site.

The [original path conditions](OVERLAP_RECURSION.md#5-can-the-rule-work-beyond-three-levels) literally give $u_i=u_j$ on 15 edges of the first group and 16 of the second. Thus agreement in the chosen convention is already present. To remove that phase convention, retain only $|G_{ij}|=1$ on these edges. This still supplies a strong magnitude condition. Equality in Cauchy–Schwarz then gives proportional unit vectors. Following paths inside each group gives

$$
u_i=e^{i\theta_i}v_{s(i)},\qquad
G_{ij}=e^{i(\theta_j-\theta_i)}\langle v_{s(i)},v_{s(j)}\rangle,
$$

where $s(i)$ is L or R and $v_L,v_R$ are unit vectors. The individual phases need no external reference. The product of entries around a closed path cancels every $\theta_i$.

## 2. Consequences and counts

Let $c=\langle v_L,v_R\rangle$. Each crossing from L to R gives c and the reverse crossing gives $\bar c$ after cancellation of the site phases. A closed path with k crossings in each direction therefore gives $|c|^{2k}$, or one for a path confined to a group. Every nonzero product is positive real. A zero product has undefined phase.

| Site relationships | Count | Forced result |
|---|---:|---|
| Internal pairs | $\binom{16}{2}+\binom{17}{2}=256$ | Unit magnitude, including 225 pairs beyond the 31 inputs |
| Internal triangles | $\binom{16}{3}+\binom{17}{3}=1{,}240$ | Product one |
| Cross pairs | $16\cdot17=272$ | Same magnitude $\lvert c\rvert$ |
| Mixed triangles | $17\binom{16}{2}+16\binom{17}{2}=4{,}216$ | Product $\lvert c\rvert^2$ |

These triangle statements overlap. The cycle space of the two complete internal graphs has dimension $256-33+2=225$. A nontrivial exchange loop phase would require at least three different rays among the $u_i$. The present assumptions allow at most two.

The inherited product of the two group states realizes $c=0$ because each individual site has a diagonal density. The single-excitation vector $\sum_i\sqrt{n_i}|1_i\rangle$ realizes $|c|=1$ for the original weights, which sum to one. These are alternative completions of the same internal inputs. Neither total occupancy choice is imposed on the general proof.

## 3. What survives without saturation?

For any three normalized vectors write $u=|G_{ij}|$, $v=|G_{jk}|$, $w=|G_{ki}|$. Whenever all three are positive let $\Phi=\arg(G_{ij}G_{jk}G_{ki})$. Positivity of the three-by-three Gram determinant gives

$$
1-u^2-v^2-w^2+2uvw\cos\Phi\ge0 .
$$

Equivalently, subtracting the components along $u_j$ gives

$$
|G_{ik}-G_{ij}G_{jk}|\le\sqrt{(1-u^2)(1-v^2)}.
$$

For instance if $u^2,v^2\ge1-\epsilon$ with $0\le\epsilon<1/2$, then $w\ge1-2\epsilon$ and the principal phase satisfies $|\Phi|\le\arcsin(\epsilon/(1-\epsilon))$. The disk in the last inequality has radius at most $\epsilon$ and its center lies at distance at least $1-\epsilon$ from the origin. This bound is conditional on the overlap magnitudes. With only the diagonal single-site states, their tensor product has $G=I$ and supplies no nontrivial exchange loop at all.

## 4. Why configuration phases can still vary

The exchange Gram matrix compares one site index with another. The [joint-state analysis](PHASES.md) compares entries among $00,01,10,11$ of the two groups. The exchange proof does not fix those configuration products. For example, on a cross pair let $g=n_i/N_L$ and $k=n_j/N_R$, where $N_L,N_R$ are the group occupation sums. In the inherited convention the [partial-trace factors](LOCAL_RAYS.md#1-inputs-and-notation) give

$$
L'=g\sqrt{k}\,L,\qquad M'=\sqrt{g}\,kM,\qquad
z'=\sqrt{gk}\,z,\qquad w'=\sqrt{gk}\,w .
$$

Consequently both $-L'M'\bar z'$ and $L'w'\bar M'$ equal $(gk)^2$ times the corresponding joint products. All 272 cross pairs inherit the same two configuration phases whenever defined. Rephasing the site vectors cancels in each product. Agreement across pairs constrains one state without selecting the phase values or generating an event.
