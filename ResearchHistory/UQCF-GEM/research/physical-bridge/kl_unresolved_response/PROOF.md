# What is necessary for a consequence on the original chart?

## 1. The forward rule and its reverse

On the full finite chart basis, allowing only stay or a sequence of withdrawals makes the matrix triangular in duplication count. A triangular unitary is diagonal, since its inverse is triangular in the same direction and also equals its adjoint. Thus no chart probabilities change. This argument leaves diagonal phases possible. See also the [earlier one-way result](https://github.com/proteinfoldingengine/WetLabEngine/blob/931a23af2d0fb27d4bc7c706980fc5c9fe1d0020/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_capacity_without_recurrence/README.md).

A stronger obstruction holds on the two-leaf star under ordinary holder exchange H and leaf exchange L. Allow every comparable pair in either direction. That is, two charts can be connected directly if one is obtainable from the other by any number of withdrawals. This allows even 33 to any terminal in a single matrix entry. Suppose a unitary on the nine charts commutes with both permutations.

* Each chart x other than 33 and its holder exchange Hx have exactly one common allowed output, 33. The two charts have the same duplicated positions and conflict on every definite position. To be comparable with both requires duplicating every position. The [enumeration](unresolved.txt) also checks each pair. Column orthogonality forces the product of the two amplitudes there to vanish. Holder symmetry makes the amplitudes equal, hence both vanish. The 33 row and column are therefore isolated.
* At each terminal its two neighboring single duplicates now share only that terminal as an allowed output. Leaf exchange swaps these neighbors and fixes a same-holder terminal. Combined holder and leaf exchange does the same for a split terminal. Again both amplitudes vanish.
* All single-duplicate columns can now only stay. Unitarity isolates their rows. The remaining terminal charts cannot move to one another under comparable support.

Thus even this enlarged support admits only diagonal unitaries. A symmetric population change requires at least one matrix entry between incomparable charts. This concerns the support of the full transformation. It does not exclude a generator with only individual edges and their adjoints whose finite transformation has wider support.

## 2. The exchange-invariant test pair

Write $P_s$ for the projector on the **four** single duplicates and $P_d=|d\rangle\langle d|$. Use lower-case s for the unit uniform sum of singles, so its rank-one projector differs from $P_s$. On the four singles, H and L act freely and transitively as a group of order four. The projectors

$$
P_s(I+\epsilon H)(I+\eta L)/4,\qquad \epsilon,\eta\in\{1,-1\},
$$

are orthogonal with rank one. The (+,+) vector is s. The fifth vector d has the same symmetries. Consequently any unitary preserving the unresolved space and commuting with H and L acts there by an arbitrary two-dimensional unitary on s,d and three independent phases on the remaining lines.

The two permutation-invariant densities are

$$
\rho_\pm=P_s(I\pm HL)/4 .
$$

They are the equally weighted mixtures of the two pure opposite-pair signs, with the same sign in each pair. They have orthogonal supports, identical chart populations, and identical single-holder and single-leaf marginals. The only coherences that differ are between 31 and 23 and between 32 and 13. Each pair differs at both holders and both leaves.

Let $U s=\alpha s+\beta d$ and $p=|\beta|^2$. The plus state has weight 1/2 on s. The minus state has none. The output in 33 is therefore p/2 versus zero, also for the pure pair in the main report. The stock legal-count operator on this space is $2P_s+4P_d$, while the predicate of at least one possible trigger is $P_s$. This gives expected legal counts $2+p$ versus 2 and trigger probabilities $1-p/2$ versus 1.

For the symmetric mixtures all four single populations are equal within each output. Half those singles give a particular holder both leaves, and half have a particular leaf duplicated. The state d has both properties with certainty. Thus the probability at any such local test is $1/2+p/4$ versus $1/2$.

For the complete local trace distance, the output difference equals the initial difference plus

$$
\tfrac12\left(|Us\rangle\langle Us|-|s\rangle\langle s|\right).
$$

The initial difference vanishes on partial trace. For either local description write f for full (holder with both leaves, or shared leaf) and g for the normalized equal sum of the two singleton values. In both descriptions s has the form $(|fg\rangle+|gf\rangle)/\sqrt2$ and d is $|ff\rangle$. In local order f,g the two diagonal differences are $p/4,-p/4$ and the off-diagonal magnitude is $|\alpha\beta|/(2\sqrt2)$. The half trace norm is therefore $\sqrt{p(2-p)}/4$. This includes all local effects mathematically. The simpler membership test already has nonzero bias whenever p is positive.

## 3. Sharp upper bound on the 33 contrast

Take any two states supported on the five unresolved charts with equal individual leaf and holder density matrices. Each single-duplicate population is determined by the probability of its unique definite leaf value, and normalization fixes the 33 probability. Coherences of d with a single appear uniquely in an individual leaf marginal. Among the singles, 31 with 32 and 13 with 23 are similarly visible in leaf marginals. The pairs 31 with 13 and 32 with 23 are visible in holder marginals. Hence the input difference can only contain the two opposite-pair entries a,b and their conjugates.

The trace norm of this difference is $2(|a|+|b|)\le2$. Its expectation in s is $\operatorname{Re}(a+b)/2$. Since d couples only to s inside this sector, the output probability gap at 33 is bounded by $p/2$. The examples attain it. This is a bound on the specified statistic, not on arbitrary joint discrimination.

## 4. Minimum mixing outside comparable support

For any one single-duplicate input, symmetry makes the amplitude to d have modulus $\sqrt{p}/2$. The diagonal amplitude is the average of $\alpha$ and the three character phases. Its modulus is at most $(\sqrt{1-p}+3)/4$. The total probability of moving to **another single duplicate** is at least

$$
1-\frac p4-\left(\frac{\sqrt{1-p}+3}{4}\right)^2
=\frac3{16}(1-\sqrt{1-p})^2 .
$$

This is attained by the family in the main report with nonnegative cosine. At the maximal example p=1, each named single therefore has at least 3/16 probability of changing to another single. For this example all twelve directed cross-single entries have amplitude −1/4.

## 5. Independent algebraic checks

For the [archived lifts](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L40-L49) let $V_0=\mathrm{lift}(0,1)$, $V_1=\mathrm{lift}(1,0)$ and let $P_T$ be the four-terminal projector. Direct multiplication gives $M=V_0^\dagger V_1=P_T+J$. This partial isometry loses three directions. Its identity-on-kernel extension is $M+I-M^\dagger M=I+J+J^2$. This extension is a mathematical choice. It does not imply that the archived program executes U.

For $u^2+v^2=1$ and $v>0$, the overlap $V_0^\dagger\mathrm{lift}(u,v)$ acts as the identity on terminals, the rotation with cosine v and sine u on s,d, and scalar v on the remaining three directions. Its unitary polar factor is $I+uJ+(1-v)J^2$. The same factor is obtained from $I+(u/v)N$, since on s,d this is a shear with upper-right entry $2u/v$. These equalities concern the unitary part of a matrix, not an equivalence of experimental operations. For background on this factorization see [Higham, 1986](https://eprints.maths.manchester.ac.uk/694/).
