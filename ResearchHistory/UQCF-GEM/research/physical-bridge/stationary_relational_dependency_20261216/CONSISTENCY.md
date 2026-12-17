# Which further relationships must already hold?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Parent result](CONSEQUENCE.md) · [Prior reasoning](CONSISTENCY_QUESTION.md) · [Disjoint-site example](DISJOINT_PAIRS.md) · [Exact checks](consistency_exact.py) · [Matrix checks](consistency_checks.py)

**In the 33-site model, any dependence across the two groups requires dependence on every cross pair, even conditional on any combination of the remaining sites.** No minimum strength, purity, entanglement or choice of a particular cross pair is needed. The 31 internal equalities alone still allow the two groups to be independent. These are restrictions on one physical state within the stated model. They give no reason for that state to undergo an event.

## 1. Inputs and result

Keep the original sites with occupation probabilities $n_i=i^2/12529$ and diagonal single-site densities. Sites 1–16 form L and 17–33 form R. Keep only the 15 and 16 equalities inside these groups. The [internal equality proof](OVERLAP_RECURSION.md#5-can-the-rule-work-beyond-three-levels) forces 225 other pair equalities within them. It restricts each group to two directions,

$$
|0_G\rangle,\qquad |1_G\rangle=\sum_{i\in G}\sqrt{n_i/N_G}\,|1_i\rangle,\qquad N_G=\sum_{i\in G}n_i .
$$

Here the first state is the vacuum and the second contains a single excitation spread over the group. The group densities in these coordinates are $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$ with $a=8/67$, $b=59/67$. We work on this inherited support. No extra factor, storage, copy, observer or time is introduced.

For disjoint sets of sites A, C, K with A and C nonempty use quantum conditional mutual information in bits,

$$
I(A:C\mid K)=S(AK)+S(CK)-S(K)-S(ACK).
$$

S is von Neumann entropy with base-two logarithms. Empty K gives ordinary mutual information. Zero means exact quantum conditional independence in this order. This is a property of reduced densities, without reading, erasing or applying anything to K. It does not answer what a particular measurement would reveal.

| Endpoint sets | Every disjoint K |
|---|---|
| A and C each include a site from the same original group | $I(A:C\mid K)>0$ |
| A lies in L, C in R or conversely, and $\rho_{LR}=\alpha\otimes\beta$ | $I(A:C\mid K)=0$ |
| A lies in L, C in R or conversely, and $\rho_{LR}\ne\alpha\otimes\beta$ | $I(A:C\mid K)>0$ |

Thus just one nonzero cross-group dependence requires all 272 conditional pair statements for each permitted choice of K. There are $272\cdot2^{31}=584{,}115{,}552{,}256$ such pair-and-subset choices. That count is combinatorial coverage by proof. These are overlapping implications, not independent data or new physical links.

## 2. Proof

**Equality criterion.** By [Hayden, Jozsa, Petz and Winter, Theorem 6](https://arxiv.org/abs/quant-ph/0304007), zero conditional mutual information in finite dimensions admits a decomposition on mutually orthogonal sectors of K,

$$
\rho_{AKC}=\bigoplus_h p_h\,\rho_{A K_h^L}\otimes\rho_{K_h^R C}.
$$

In particular the AC marginal is separable. If there is only one nonzero sector, it is a product. These internal factors of K describe the equality criterion and need not be physically supplied. Strong subadditivity assures nonnegativity.

**Endpoints sharing an original group.** Choose sites i and j from that group on opposite sides. With $v=\sqrt{n_i}|10\rangle+\sqrt{n_j}|01\rangle$, their reduced density is $(1-n_i-n_j)|00\rangle\langle00|+vv^\dagger$. Its partial transpose has a principal minor of determinant $-n_i n_j<0$. A separable AC state cannot have an entangled two-site reduction. Therefore equality is impossible.

**Endpoints on opposite sides.** Take A in L and C in R. When the global state is the product of the groups, entropy additivity gives zero for every K. For the converse, the key fact is that *every nonzero positive term* in a decomposition of $\rho_{AKC}$ has the vacuum of K in the support of its K marginal.

To verify this, write $K_L=K\cap L$, $K_R=K\cap R$. On $A K_L$ the support lies in the span of the vacuum and

$$
|1_{A K_L}\rangle=\sqrt t\,|1_A 0_{K_L}\rangle+
\sqrt{1-t}\,|0_A 1_{K_L}\rangle,\qquad
t=\frac{N_A}{N_A+N_{K_L}}>0 .
$$

There is an analogous expression for $CK_R$, with a positive endpoint fraction. For an empty conditioning part use $t=1$ and omit the second summand. This support follows by restricting the original vectors to the named sites. Positivity puts every positive summand of the reduced density inside the same support.

Choose an eigenvector of such a summand with strictly positive eigenvalue. Write its four coefficients $c_{00},c_{10},c_{01},c_{11}$ in the two retained group coordinates. Select a nonzero coefficient whose two-bit index has the most ones. The component along that endpoint index on AC is a nonzero multiple of the K vacuum. Any extra excitation on K would require a nonzero coefficient with strictly more ones. Taking the partial trace therefore places a positive vacuum projector among the contributions to the K marginal. This proves the support fact.

Two orthogonal sectors of K cannot both contain the very same vacuum vector. Hence the equality criterion permits only one occupied sector, which forces $\rho_{AC}=\rho_A\otimes\rho_C$.

**Why that implies full independence.** Keeping a positive fraction g of the left weights sends the logical traceless basis $X,Y,Z$ to $\sqrt g X,\sqrt g Y,gZ$ on the retained coordinates. All three coefficients are nonzero. The analogous right fraction is also positive. The difference $\rho_{LR}-\alpha\otimes\beta$ contains only products of traceless directions. Its restriction to AC cannot vanish unless the entire difference vanishes. This is algebraic injectivity, with no claim of a physical inverse. It completes the converse.

The proof uses the one-excitation supports and positivity of the retained fractions. The sum of the two group means need not equal one for the cross-group argument. It assumes neither a sharp total nor pure groups.

## 3. One amount of information, many consequences

For any two enumerations of the existing groups let $L_{<i}$ and $R_{<j}$ be the subsets preceding i and j in their respective lists. Repeated cancellation of the four entropy terms gives

$$
I(L:R)=\sum_{i\in L,\ j\in R} I(i:j\mid L_{<i}R_{<j}).
$$

These orders only organize a sum. They do not supply a clock or an order in which sites acquire information. Every term is strictly positive in the nonproduct case for **every** ordering. The separate terms generally differ between orderings. The total is the same, so multiplying the number of implications does not multiply the available information.

Two controls give the scale and limits.

- The parent example with $d=0.119$, $|\rho_{00,11}|=0.050$ and all other coherences zero has about 0.0518886742 bits of group mutual information. Its 272 cross pairs are separable. All conditional statements above still hold.
- Add only $\epsilon(|01\rangle\langle10|+|10\rangle\langle01|)$ to the group product, with $0<\epsilon<ab$. This retains the entire product occupation table and is [separable across the groups](MINIMUM.md#2-the-counterexample-with-all-occupation-probabilities-unchanged). Every cross term is positive. As $\epsilon$ tends to zero all these terms tend to zero by continuity. There is no universal positive sensitivity floor.

## 4. Matched control on the same sites and at the same rank

Does ordinary correlation alone imply this result? We can keep the full state of sites 1–31 identical, keep the full state of sites 32–33 identical, and change whether the latter two sites account for the dependence across the original divide. The control relaxes exactly one of the supplied internal equalities, between 31 and 32. It allows a different support within the very same physical sites. Both density operators have rank four.

Let $R'=\{17,\ldots,31\}$ and $K=\{32,33\}$. Write $q=2113/12529$ for the weight on K, $f=1-q/b$, and $D(r)=\operatorname{diag}(1-r,r)$. Put

$$
v_0=\frac{a(q-a)}{(1-q)(b-a)},\quad v_1=\frac{a(b-q)}{q(b-a)},\qquad
r_0=b-qa/2,\quad r_1=b+(1-q)a/2 .
$$

Let $A_0,A_1$ be projectors onto $\sqrt{1-v_0}|0\rangle-\sqrt{v_0}|1\rangle$ and $\sqrt{1-v_1}|0\rangle+\sqrt{v_1}|1\rangle$ on L. With weights $p_0=1-q$, $p_1=q$ their mean is $\alpha$. The mean of $D(r_h)$ is $\beta$.

- **All 31 equalities.** Use $\rho=\sum_h p_h A_h\otimes D(r_h)$ on L and the whole R in its original two directions. Its occupation covariance is $q(1-q)(v_1-v_0)(r_1-r_0)>0$.
- **30 equalities retained.** Use $\sigma=\sum_h p_h A_h\otimes D(fr_h)\otimes|h_K\rangle\langle h_K|$ on L, $R'$ and K, in the original subgroup vectors. The two orthogonal directions of K are its own vacuum and its own excitation vector. There is no additional register.

The first 31 sites have the same density $\sum_h p_h A_h\otimes D(fr_h)$ in both descriptions. The last two sites have $D(q)$ in both. The second description is a single static state with product factors in each orthogonal K sector. Hence

$$
I_\rho(L:R'\mid K)\simeq0.00302087813\ \mathrm{bits},\qquad
I_\sigma(L:R'\mid K)=0 .
$$

The same strict-versus-zero result holds for all 240 individual cross pairs in the first 31 sites. The endpoint marginals alone do not fix the conditional dependence. Restoring the inherited 31–32 equality rules out this independent-sector construction. These are two compatible-state problems, without physical deletion of a link.

## 5. A stronger, conditional test on disjoint sites

The [two-purity proof](DISJOINT_PAIRS.md) adds only two illustrative scalar facts about pair states to the same groups. It infers the source addresses and forces genuine multipartite entanglement on 16,383 specified subsets **outside all four source sites**. Either scalar alone allows the two original groups to be separable. Both values already provide joint information. They are neither required by the internal equalities nor used in the conditional-independence proof above.

## 6. Verification and scientific limits

The [pinned parent](https://github.com/proteinfoldingengine/WetLabEngine/commit/49ec7d404d24241d0362162fb161171f03181b28) and its two checks were compared with their retrieved copies and reproduced. Run the present controls with Python 3.12.16 and NumPy 2.3.5. The exact script uses only the standard library.

~~~sh
python3 -B consistency_exact.py
python3 -B consistency_checks.py
~~~

[Exact output](consistency_exact.txt) from the [rational script](consistency_exact.py) checks support fractions, the rank-four construction, candidate addresses and disjoint inequalities. [Numerical output](consistency_checks.txt) from the [matrix script](consistency_checks.py) covers 960 conditional comparisons on explicit five-site states, 240 matched endpoint pairs, and 7 reduced 33-site states at 5 enumerations of 272 terms. Seed 16122703, absolute identity tolerance $10^{-10}$, maximum residual $4.16\times10^{-15}$. Strict positivity for all combinations is analytical. No claim that all conditioning subsets were individually simulated is made.

The first numerical attempt stopped at the positivity assertion. A diagonal control used the perturbation $AB/3$ along the Pauli product $Z\otimes Z$, exceeding the smaller diagonal weight for the test's unequal group means A and B. It was replaced by $\min(A^2,B^2)/3$ and the 240 matched reductions were added. The seed, tolerance, physical premises and predicted signs were unchanged. Both final scripts reproduced their respective outputs byte for byte.

These findings condition on the single-site identification, ordinary finite-dimensional quantum theory and the exact internal constraints. An exact conditional dependence establishes no signal, causal adjacency, required interaction or universal geometry. The independent product of the two fixed group states remains possible under the 31 internal equalities. The origin of such a relationship remains open.
