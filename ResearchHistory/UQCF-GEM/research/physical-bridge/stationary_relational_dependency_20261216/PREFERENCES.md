# Does identifying a constituent require a local directional preference?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Previous global bound](SIGNATURES.md) · [Exchange conditions](EXCHANGE_PHASES.md) · [Verification script](preference_checks.py) · [Results](preference_checks.txt)

**No.** A constituent can have a unique role in a pattern of relationships while its own density gives equal weight to every direction. Even the entire state can be invariant under simultaneous rotations of every local axis. In a six-qubit example, 15 distinct pair signatures identify every constituent, yet two orthogonal global states have exactly the same density on every proper subset.

The original 33-site equalities are stronger than identification. Keeping their exchange saturation but releasing the numerical site populations still forces local directional preferences. Two strong exchange overlaps on a three-site path already suffice under the condition in section 4.

## 1. What must be identifiable?

For a qubit define $r_i$ as the difference between the larger and smaller eigenvalues of its reduced density. Zero means $I/2$. This definition uses no prescribed local axis. A role is identifiable here if no permutation preserving all pair signatures moves that site. The elementary tensor factors and incidence of pairs are given, as in the [earlier identification study](IDENTITY.md). The names, preferred axes and identifying marks on the individual sites are not given. Numerical subscripts describe a construction for the proof.

No role is intrinsically unique under a symmetry that exchanges it with another while preserving all data used for identification. This logical limitation matters to the request to avoid assuming asymmetry. We test whether asymmetry of **roles** implies asymmetry of **local directions**. We do not presume that unique roles must exist. The examples verify uniqueness directly.

## 2. A 33-site example with equal relationship strengths

Take a tree with three arms of lengths 1, 2 and 29 meeting at one center. It has 33 sites. For each edge put a perfectly correlated unbiased binary pair on its endpoints and the maximally mixed product on all other sites. Average the 32 densities with equal weights, then give this average and the completely mixed state equal weight. This describes a single full-rank diagonal density.

Every site has state $I/2$. Nonedges have pair state $I/4$. Edges have pair state $(I+Z\otimes Z/64)/4$ with Pauli Z. Their spectra distinguish edges from nonedges without access to any preferred basis. The unique degree-three center fixes the origin of the three arms. Their different lengths identify each arm, and distance from the center identifies its sites. Even every edge is thereby identified, although all edges have identical spectra. No numerical threshold is needed in the exact model.

To eliminate even a common preferred axis, replace the starting correlated pair by the uniform average of $(I+P\otimes P)/4$ over Pauli $P=X,Y,Z$. The edge deviations from $I/4$ now involve $X\otimes X+Y\otimes Y+Z\otimes Z$, which equals twice the swap minus the identity. This operator commutes with every common rotation. The same proof of role identification works. These are separable examples. The first also requires no off-diagonal entries whatsoever. Neither gives a definite total excitation number.

These equal-strength constructions replace the original internal equalities. They are counterexamples to a general implication and do not obey the original site populations.

## 3. Can all proper signatures still hide an orthogonal global difference?

Yes. The following stronger example gives each of 15 pairs its own invariant strength. Both global states are mixed, have different ranks and are invariant under all common rotations. For background on rotational symmetry see [Manne and Caves](https://arxiv.org/abs/quant-ph/0506151). The example and its certificate are given here.

On six qubits numbered 0 through 5 write $G_{ij}=2\,\mathrm{Swap}_{ij}-I$. A six-digit string ijklmn denotes $G_{ij}G_{kl}G_{mn}$ on disjoint pairs. Define the Hermitian matrix

$$
H=[012435]+[021435]+2[021534]+[031245]+2[041325]+2[041523].
$$

H is a difference operator, with no interpretation as a generator of time evolution. Each term has zero partial trace over any single site because $G_{ij}=X_iX_j+Y_iY_j+Z_iZ_j$. Put

$$
\rho_\pm=\frac{|H|\pm H}{\operatorname{Tr}|H|}.
$$

These are normalized positive matrices on orthogonal supports. Their trace distance is one. Every proper reduction is identical between the two alternatives since tracing any site annihilates H. Their ranks are 31 and 33, so no unitary change of coordinates can identify the two global states.

Each state commutes with $U^{\otimes 6}$ for every qubit unitary U. Every single density is therefore $I/2$. In fact a local axis assigned solely by a rotation-covariant rule applied to the entire state would have to be fixed by every rotation, which is impossible. Relational comparisons between axes can still be meaningful.

**How the pair spectra identify every site.** For a pair let $s_{ij}=\operatorname{Tr}(|H|G_{ij})/\operatorname{Tr}|H|$. By rotation invariance the pair density is $(I+(s_{ij}/3)G_{ij})/4$. Indeed its local vectors vanish and the three-by-three correlation matrix commutes with every rotation, so it is scalar. Its singlet eigenvalue is $(1-s_{ij})/4$ and its triply repeated eigenvalue is $(1+s_{ij}/3)/4$. The absolute gap is $|s_{ij}|/3$, independent of local coordinates. All 15 gaps are positive and different. Any two incident edges uniquely fix their common endpoint.

**Exact check of separation.** The [script](preference_checks.py) uses symmetric integer elimination on H and $H\pm3I$ to certify 31 positive and 33 negative eigenvalues in all three cases. Thus the smallest eigenvalue of $|H|$ exceeds three. A floating-point square root proposes a rational matrix B with denominator $10^8$. Integer tests certify $B>0$, $\|B^2-H^2\|_F<0.001$, and separations greater than 2 between the absolute unnormalized scores $|\operatorname{Tr}(B G_{ij})|$, each greater than 1.

For $E=B-|H|$ the identity $BE+E|H|=B^2-H^2$ implies $\|E\|_F<0.001/3$ by taking the Frobenius inner product with E. Since $\|G_{ij}\|_F=\sqrt{192}$, each score error is below 0.005. The separations are certified independently of the displayed rounded eigenvalues. The six coefficients above were found by a numerical search for a counterexample. Their role is to establish possibility, with no claim of typicality or minimality.

## 4. A consistency condition that forces a preference

For any three qubits in any local bases write $F_i=|0\rangle\langle1|_i$, $n_i=\operatorname{Tr}(\rho F_i^\dagger F_i)$ and

$$
c_{ij}=\frac{|\operatorname{Tr}(\rho F_i^\dagger F_j)|}{\sqrt{n_i n_j}}.
$$

The definition applies at positive weights. A zero weight already implies a pure site with gap one. No numerical population, phase, state purity or physical application of F is assumed. Use the **same** basis at the shared site for both incident pairs. Let $c=\min(c_{12},c_{23})$ and $r_*=\max_i r_i$ on the triple. Then for $c>0$,

$$
\boxed{r_*\ge 1-\frac{1}{\sqrt{2}\,c}.}
$$

In particular both overlaps strictly above $1/\sqrt2$ force a nonzero preference somewhere on the triple.

**Proof.** The phases of the two endpoint basis vectors can make both exchange entries real and nonnegative. The sum of the two exchanges and their adjoints has largest eigenvalue $\sqrt2$. It is zero on the zero- and three-excitation subspaces and is the adjacency matrix of a three-vertex path on each of the one- and two-excitation subspaces. This is a decomposition of the operator, with no constraint on which subspace the state occupies. Consequently

$$
\sqrt2\ \ge\ 2(c_{12}\sqrt{n_1 n_2}+c_{23}\sqrt{n_2 n_3})
\ \ge\ 2c(1-r_*),
$$

because $n_i\ge(1-r_i)/2$ in every basis. The bound holds for any common choice of local bases, hence also for the supremum of c over such choices. No preferred encoding is needed to state this version.

**The cutoff is sharp.** Take the equal mixture of the vector $(|100\rangle+\sqrt2|010\rangle+|001\rangle)/2$ and its bit complement. Every site is maximally mixed and both overlaps equal $1/\sqrt2$. Merely identifying two relationships does not impose the overlap condition. The number is derived as a test of possible states, not a threshold built into the physical model.

## 5. What follows from the original two paths without their population values?

Keep magnitude saturation $c_{ij}=1$ along each path. The [exchange argument](EXCHANGE_PHASES.md#1-what-the-premises-supply) gives proportional $F_i\sqrt\rho$ within a connected group, for nonzero weights. Thus $F_iF_j\sqrt\rho=0$ for all distinct i,j in that group by $F_i^2=0$. The group has support on at most one excitation in the defining coordinates. This restriction follows from the equalities, and the vacuum is still allowed. For m sites,

$$
\sum_i n_i\le1,\qquad
\frac1m\sum_i r_i\ge\frac1m\sum_i(1-2n_i)\ge1-\frac2m .
$$

| Group size | Minimum mean single-site eigenvalue gap |
|---|---:|
| 16 | $14/16=0.875$ |
| 17 | $15/17\approx0.88235$ |

Equal single-excitation amplitudes in the group attain each bound. At most one site can be maximally mixed in either group, since two such sites would consume the entire unit total while other sites have positive weights. Hence at least 31 of the 33 sites are biased. This bound is about sites. The effective two-level **group** density can itself be maximally mixed, for example an equal mixture of vacuum and a uniformly spread single excitation.

If two states in this saturated model agree on every proper reduction, the [previous spin-reversal bound](SIGNATURES.md#3-a-bound-for-arbitrary-mixed-qubit-states) excludes global orthogonality since at least one single site has nonzero gap. In the original model with the numerical populations retained, each single-site gap was already fixed by those inputs. None of this establishes why nature must supply saturated or sufficiently strong exchange relationships.

## 6. Reproduction and scope

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/8a3cf40a248561a668a552f501ff89e3a5685edd) · [NumPy script](preference_checks.py) · [Recorded results](preference_checks.txt)

Run `OPENBLAS_NUM_THREADS=1 python -B preference_checks.py`. The parent script reproduced its saved output. Checks include exact tree refinement, integer certification of the six-qubit example, numerical density checks, the three-site path polynomial, and equality examples. These are static mathematical results. They supply no event, mechanism of initiation, or temporal ordering.
