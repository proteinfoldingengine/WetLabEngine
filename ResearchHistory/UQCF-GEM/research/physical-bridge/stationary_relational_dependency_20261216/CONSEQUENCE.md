# Does a quantum relationship have consequences just by existing?

UQCF-GEM · December 16, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Primary question](CONSEQUENCE_QUESTION.md) · [Three-system question](THIRD_QUESTION.md) · [Shared-system proofs](SHARED_CONSTRAINTS.md) · [Revision 26](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9108c2cc33abbe2e89a2192ae70d948b1f80a6e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md)

**A relationship can rule out otherwise possible physical states. It need not produce an event.** In finite quantum mechanics, joint consistency can force an unassigned third relationship, even with every direction in the state space occupied. It can also leave the third relationship completely independent. The answer depends on what the existing relationships specify and whether they refer to the same physical systems.

The results are conditional on the stated quantum model. No interaction, clock, measurement, observer, ordering or activation rule enters the proofs. Here a partial trace describes the state of part of a single joint system. It does not represent erasure or an event.

## 1. How to tell what has been established

Let F be the supplied conditions and let M(F) contain all compatible physical states under the model. We use three tests.

1. **Physical content.** Verify M(F) is nonempty. Specify a property of the represented subsystems that is invariant under consistent changes of description. Show every member has it, and exhibit a compatible alternative without it when the relevant condition is relaxed. This gives a testable restriction on a state if the proposed physical identification is correct. A formula relating freely renamed symbols alone does not provide that identification.
2. **Further constraint.** If F requires Q, retain only Q and the stated background. Vary everything else. This tests whether Q itself constrains R, or whether the original quantitative information is still needed.
3. **Physical use.** Identify an existing participant whose available state or response is changed by the distinction. A fact about joint compatibility alone does not demonstrate such a change. A causal claim would need an additional account of the change and how it is used.

There is a logical limit. When Q is already true in every member of M(F), M(F together with Q) equals M(F). A further deduction uncovers another property of those same states. It does not narrow the state space a second time or establish an order of events. In particular, compatibility alone cannot tell a causal process from a single state satisfying all the conditions at once.

## 2. When two relationships really do force a third

In the [three-qubit supplement](SHARED_CONSTRAINTS.md), AB and AC share A. We fix the single-system states, a joint probability d and a coherence magnitude Z on both pairs. We place no condition on BC. The examples are distinct descriptions, without a transition between them.

| Supplied values on both pairs | What must hold on AB and AC | Can B and C be independent? |
|---|---|---|
| $d=0.11935$, $Z=0.081$ | Both entangled | No. The trace distance to the product exceeds 0.002 in every completion |
| $d=0.11935$, $Z=0.050$ | Both entangled | Yes |
| $d=0.119$, $Z=0.050$ | Both entangled | Yes |
| Only $d=0.11935$ or only $Z=0.081$ | Each single condition admits alternatives | Yes |

Full-rank states realize all four rows. In the first row BC can even be diagonal in a product basis. Hence the forced third relationship can be statistical correlation. It requires neither a zero-probability direction nor entanglement of the third pair.

This is a direct test of the second question. Retaining only the conclusion that AB and AC are entangled loses the guarantee about BC. The quantitative relationships carry more information than that conclusion. The same physical A and the two supplied relationships are indispensable premises. They do not explain how two independent systems first acquire a common participant.

The [extension bound](SHARED_CONSTRAINTS.md#2-a-limit-on-how-many-such-relationships-can-coexist) gives a different consequence of the third row. With one common A, at most 42 hypothetical partners can simultaneously satisfy those numbers, and 42 are feasible. Neither number alone imposes this finite limit. The count is specific to this compatibility problem and presupposes no additional partners in the 33-site example.

## 3. A consequence on the original sites alone

Use the [inherited support](CONNECTION.md#2-reduction-to-two-groups) and the [joint-organization proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/e28ba1cde55cf2fccd1497e54e7d2a3da8b0d585/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/joint/PROOF.md). In the 33-site cut L comprises sites 1–16 and R comprises 17–33. The 31 internal equalities and weights $n_i=i^2/12529$ leave each group in the span of its vacuum and a one-excitation vector with strictly positive amplitudes proportional to i. The group marginals are $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$ where $a=8/67$, $b=59/67$.

The family of admissible states identifies a two-dimensional plane as described in the parent proof. The total weight p in that plane and half the difference Z between the eigenvalues of its unnormalized compression can be expressed in the logical basis $00,01,10,11$ as

$$
d=p/2,\qquad \operatorname{diag}\rho=(d,b-d,a-d,d),\qquad Z=|\rho_{00,11}|.
$$

Here Z is the magnitude of the vacuum-to-double coherence. The exchange entry $\rho_{01,10}$ is a different variable. We allow all other entries consistent with positivity and the fixed marginals. Both numbers $p=0.238$, $Z=0.050$ are supplied from the previous example. The 31 internal equalities alone allow the product at $p=2ab,Z=0$. The input family identifies the quantities without selecting their values.

### Why group entanglement implies genuine multipartite entanglement here

A biseparable state is a convex mixture of pure states that each factor across some nontrivial division of the sites. The division may vary between terms. Genuine multipartite entanglement means no such decomposition exists.

On this particular support, biseparability is equivalent to separability across L and R. Every pure term of a decomposition lies in the supported subspace by positivity. Suppose one term factors across a division that cuts L into two nonempty pieces. The two pieces cannot both carry an excitation since L supports at most one. Their joint occupation probability is zero. In a product term this probability equals the product of the two individual probabilities. Each is a strictly positive fraction of the term's total L occupation because every site has positive weight in the same excitation vector. Thus the entire L occupation vanishes. The term has a definite L vacuum and factors across L and R. The same argument holds for a division cutting R. A division cutting neither group already separates L from R. The converse is immediate.

This argument also applies to the retained support of any subset meeting both groups. It uses the concrete two-dimensional group supports, not a general inference from bipartite entanglement to genuine multipartite entanglement.

### Exactly which subsets must be entangled?

Let a subset contain a nonempty portion of each group. Define

$$
g=\frac{\sum_{i\in L\,\mathrm{retained}}i^2}{1496},\qquad
k=\frac{\sum_{j\in R\,\mathrm{retained}}j^2}{11033}.
$$

The necessary and sufficient condition for **every** compatible completion to have genuine entanglement on this subset is

$$
\boxed{Z^2>(b-gd)(a-kd)}.
$$

To prove it, expand each excitation vector into its parts inside and outside the subset. On its two retained logical directions the reduction sends diagonal entries $(1-r,r)$ to $(1-gr,gr)$ and scales off-diagonal entries by $\sqrt g$, and likewise for k. In the partial transpose on R the principal block on $01,10$ has determinant

$$
gk\big[(b-gd)(a-kd)-Z^2\big].
$$

A negative determinant precludes a separable state, regardless of the unspecified coherences. Conversely, take the original four diagonal entries and only a real $00,11$ coherence Z and its adjoint. This is positive for $Z\le d$. All retained reductions then have positive partial transpose when the strict inequality fails. On the two logical qubits this suffices for separability by the [Horodecki criterion](https://arxiv.org/abs/quant-ph/9605038). Thus the **same witness** works for every failed subset.

At the specified values,

$$
b(a-d)\simeq0.00035487<0.0025<
(b-d)\big[a-(1-289/11033)d\big]\simeq0.00268089 .
$$

The left side bounds the threshold from above when all R is included. The right side bounds it from below when even the lowest-weight R site is omitted. Therefore precisely $2^{16}-1=65{,}535$ subsets meeting both groups are forced to have genuine multipartite entanglement. All contain the full right group. The 16 smallest have one left site and 17 right sites. Each left site is therefore entangled with the entire right group in its own reduction. One compatible state is separable across the retained groups for every mixed subset omitting any right site. No physical removal of a site is implied. No claim about subsets contained in just one group is included in this count.

### Yet every cross-group two-site state is separable

This holds for every completion in the example, a stronger statement than the existence of one separable witness. Let $x=b-d$, $y=a-d$, $L_0=\rho_{00,01}$, $M_0=\rho_{00,10}$ and $w=\rho_{01,10}$. The fixed diagonal marginals impose $\rho_{10,11}=-L_0$ and $\rho_{01,11}=-M_0$. Positivity gives $|L_0|,|M_0|\le\sqrt{dy}<0.007$, $|w|\le\sqrt{xy}<0.018$. These are bounds on the logical state.

For one site on each side, $g<0.172$, $k<0.099$. Scale the partial transpose of the two-site reduction on both sides by $\operatorname{diag}(1,1/(2\sqrt k),1/\sqrt g,1/\sqrt{gk})$. The diagonal becomes

$$
(1-ga-kb+gkd,\ (b-gd)/4,\ a-kd,\ d).
$$

All entries exceed 0.10. The absolute upper-triangle entries in row order are

$$
g|L_0|/2,\quad k|M_0|,\quad |w|,\quad Z/2,\quad |M_0|/2,\quad |L_0|.
$$

Using even $Z\le d$, each row's off-diagonal sum is less than 0.074. Strict diagonal dominance gives positive definiteness, and undoing the scaling preserves it. The two-qubit criterion again gives separability. Each of the 272 pairs still has a positive occupation covariance $gk(d-ab)$, so none is independent. The same p alone suffices for this pair result. Adding Z is crucial for mandatory group entanglement.

## 4. What survives when the original numbers are forgotten?

- **Keep group entanglement and the support.** Genuine 33-party entanglement follows by the support argument alone. Every cross pair must also remain correlated by [injectivity on the fixed-marginal family](PRESERVATION.md#5-why-every-cross-pair-matters-in-this-model).
- **Keep even the same p but let Z vary.** Take $Z'^2=xy+d y/(2\cdot1496)$ and use the witness with only the $00,11$ coherence. The full state remains genuinely entangled. Omitting any left site increases the threshold above $Z'^2$, and omitting a right site increases it still further from the full-set threshold. Every proper subset meeting both groups is separable across its surviving left and right portions for this witness. The original 18-site conclusion needs the quantitative information.
- **Allow an unrelated factor E.** Every compatible density $\rho$ permits $\rho\otimes\tau_E$ for any state $\tau_E$ under ordinary unrestricted composition. No compulsory link to an otherwise unconstrained system follows. A stationary description still satisfies every equation here.

The new implication that survives weakening the premises is a structural statement about the physical factors if they realize this support. A chain of such implications does not supply an activation mechanism. The goal of deriving why the joint numbers must be present and how a participant uses them remains open.

## 5. Reproduction and literature

The pinned parent scripts for the [minimum study](https://github.com/proteinfoldingengine/WetLabEngine/commit/95cfd46182c3578d28f3a440a2dfacb61c27a309) and the [joint study](https://github.com/proteinfoldingengine/WetLabEngine/commit/e28ba1cde55cf2fccd1497e54e7d2a3da8b0d585) reproduced their recorded outputs. The predictions were developed analytically. Preliminary collaborator checks of three-system witnesses were exploratory. The saved test notes document the reasoning before the recorded script runs. This is an unnumbered investigation. It makes no claim of preregistered discovery, experimental confirmation or a new physical law.

~~~sh
python3 -B consequence_exact.py
python3 -B consequence_checks.py
~~~

- [Exact script](consequence_exact.py) and [output](consequence_exact.txt) use rational arithmetic and all nonempty subset weights of each side. Monotone counting with multiplicities covers 8,589,737,985 mixed subsets without constructing that many matrices. It also checks the two thresholds, third-pair controls and 42-partner construction.
- [Numerical script](consequence_checks.py) and [output](consequence_checks.txt) check six full-rank examples, 13 phase conventions, 128 complex completions, 72 direct five-site traces, 272 site pairs, 16 collective reductions and 140 small symmetric-register reductions. Python 3.12.16, NumPy 2.3.5, seed 16122702, tolerance $10^{-10}$, maximum identity residual $3.34\times10^{-16}$. The rational script uses only the standard library. Both scripts reproduced byte for byte.

The broader questions have precedents in [entanglement transitivity](https://arxiv.org/abs/2203.08023), [multipartite entanglement with separable marginals](https://arxiv.org/abs/1705.02696) and [constructions from bipartite states](https://arxiv.org/abs/1803.00279). The proofs above concern the specific inherited support, including its unequal site weights. Related literature does not independently validate this model or the Genesis hypothesis.
