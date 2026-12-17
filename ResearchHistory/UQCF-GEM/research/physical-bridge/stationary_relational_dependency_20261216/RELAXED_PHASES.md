# Does independent identification require a shared phase?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Previous exact result](PHASES.md) · [Identification](IDENTITY.md) · [Exchange conditions](EXCHANGE_PHASES.md) · [Checks](relaxed_phase_checks.py) · [Output](relaxed_phase_checks.txt)

**No. Even with every cross-pair phase defined, the 272 angles can vary independently.** The earlier agreement relies on exact proportionality inside both groups. Relaxing any one of the 31 path equalities by an arbitrarily small amount permits two sets of opposite phases. The construction holds the single-site states fixed and keeps both groups identifiable. It does not imply that large phase differences at fixed nonzero strength survive arbitrarily small departures from equality.

## 1. Existence and identification

For any two disjoint groups with separately consistent internal data, take any group states A and B realizing those data. Their product realizes both simultaneously. Every cross pair is a product, diagonal in local eigenbases. No cross-pair configuration phase exists. This argument needs ordinary tensor composition with no extra restriction on the joint state. It requires no specified occupancy, purity, coherence, interaction or time.

Identification need not be imposed by an external grouping label. For a completely diagonal example take binary sites with distinct $0<n_i<1/2$. Within each of two groups take the equal mixture of two product densities with single-site populations $n_i+\delta_i$ and $n_i-\delta_i$ for $0<\delta_i<n_i$. Take the group product. The connected correlation of the smaller-eigenvalue projectors on distinct sites is $\delta_i\delta_j$ within a group and zero across groups. The two components are recoverable from the state, and unequal component sizes distinguish them. All coherences in the site eigenbases vanish. These are density formulas with no preparation process.

The supplied tensor factors give meaning to a site. If no subsystem structure is given, the claim of independent identification requires a separate definition. If constraints already span the two groups, the product argument need not apply.

## 2. All phases present and independently variable

Use the local eigenbasis labels of the [previous calculation](PHASES.md#2-what-remains-when-there-is-no-common-phase-convention). In order $00,01,10,11$ the pair loops are $U=R_{00,01}R_{01,11}R_{11,00}$ and $V=R_{00,01}R_{01,10}R_{10,00}$. Phases cancel under rephasing of basis vectors. A zero product has no angle.

For a pair with full-rank diagonal single-site densities $D_i,D_j$, let $P_{ij}=D_i\otimes D_j$. Define

$$
H_{ij}=P_{ij}+h_{ij}
\begin{pmatrix}
0&1&1&-e^{-i\alpha_{ij}}\\
1&0&e^{i\beta_{ij}}&-1\\
1&e^{-i\beta_{ij}}&0&-1\\
-e^{i\alpha_{ij}}&-1&-1&0
\end{pmatrix}.
$$

Choose any $0<3h_{ij}<\lambda_{\min}(P_{ij})$. The matrix is positive definite by strict diagonal dominance, has unit trace and preserves both singles. Its loops are $h_{ij}^3 e^{i\alpha_{ij}}$ and $h_{ij}^3 e^{i\beta_{ij}}$. The free angles parameterize counterexamples. No angles or strengths are required premises.

For any two **full-rank** group states A and B with these single-site densities, start with their product. Add one term per cross pair,

$$
\sum_{i,j}(H_{ij}-P_{ij})\otimes\bigotimes_{s\ne i,j}D_s .
$$

Each term has zero partial trace over either endpoint. It leaves both group densities and every other pair unchanged. Taking every h sufficiently small preserves strict positivity for all angle choices, since the sum of the operator norms is bounded by $3\sum h_{ij}$ and the product has a positive least eigenvalue. Every cross pair is now exactly its assigned H. Thus even specifying the complete internal states can leave every angle free. Full rank is sufficient for this construction, not a premise for the negative answer. The argument assumes no maximal overlap or initially connected state.

## 3. Returning to the 33 sites arbitrarily close to equality

Use the original single-site data $n_i=i^2/12529$ and $D_i=\operatorname{diag}(1-n_i,n_i)$. Let $\rho_0$ be the [product of the original two group states](CONSISTENCY.md#1-inputs-and-result) embedded on the sites. For each group G its density is

$$
(1-N_G)|0_G\rangle\langle0_G|+|v_G\rangle\langle v_G|,
\qquad |v_G\rangle=\sum_{i\in G}\sqrt{n_i}|1_i\rangle,\quad N_G=\sum_{i\in G}n_i.
$$

Here $|1_i\rangle$ denotes a single excitation at site i. This particular reference makes it possible to test the limit of the earlier theorem. For every $0<\eta<1$ form the following alternative density on the same sites, with $K=16\cdot17=272$,

$$
\rho_\eta=(1-\eta)\rho_0+
\frac{\eta}{K}\sum_{i\in L,j\in R}H_{ij}\otimes\bigotimes_{s\ne i,j}D_s .
$$

Every summand is positive and normalized. The state is full rank and within trace distance $\eta$ of the reference. The convex expression describes one static matrix. No participant, selection, time or physical mixture procedure is postulated.

- Every single-site state stays fixed. Both complete group densities and the whole occupation distribution are independent of all angle choices.
- Every internal normalized exchange overlap equals $1-\eta$. Internal population covariances equal $-(1-\eta)n_i n_j$, while cross covariances vanish. The groups are still identifiable from the two components of the nonzero covariance graph. Every cross pair with nonzero h is nevertheless dependent, as its density differs from its product.
- Only the indicated summand contributes to the off-diagonal entries of pair $ij$. Its reduction is $P_{ij}+(\eta/K)(H_{ij}-P_{ij})$. Consequently

$$
U_{ij}=(\eta h_{ij}/K)^3 e^{i\alpha_{ij}},\qquad
V_{ij}=(\eta h_{ij}/K)^3 e^{i\beta_{ij}} .
$$

Every angle can be chosen independently. In particular choose each pair and its complex conjugate as the two options, with nonreal U. All $2^{272}$ sign assignments then have valid joint states with identical group densities and **all 528 labeled pair spectra identical**. Conjugation preserves the spectrum of the chosen pair and no other pair changes. Even identifying a simultaneous conjugation leaves $2^{271}$ relative patterns. The earlier two-option comparison allowed only two uniform assignments under the exact equalities. The alternatives here differ from those earlier matrices and their strengths decrease with $\eta$.

The [four-pair reconstruction](FOUR_PAIRS.md) from the exact model therefore cannot in general reconstruct the phases in this relaxed model. Even the prediction of the other pair spectra can fail. Fix every pair except one outside the chosen rectangle and vary its $h_{ij}$. Its purity changes by the exact formula $\operatorname{Tr}R_{ij}^2=\operatorname{Tr}P_{ij}^2+12(\eta h_{ij}/K)^2$, while the four given spectra stay unchanged.

## 4. Just one relaxed equality suffices

Remove any edge in either of the two original paths. Name the split pieces A and B and the intact group C. Use their vacuum and normalized single-excitation vectors as in section 3. Put $p=N_A$, $q=N_B$, $s=N_C$. In these coordinates $\rho_0$ has the AB state

$$
(1-p-q)|00\rangle\langle00|+|v\rangle\langle v|,
\qquad |v\rangle=\sqrt p|10\rangle+\sqrt q|01\rangle,
$$

times the diagonal C state of weight s. In the same three logical coordinates take

$$
(1-\eta)\rho_0+\frac{\eta}{2}
\left(H_{AC}\otimes D_B+H_{BC}\otimes D_A\right),
$$

placing each factor on its indicated subsystem. The logical pair densities H use section 2 with weights $(p,s)$ and $(q,s)$. Each of the 30 retained edges remains exactly saturated, since all three pieces retain their original internal states. Every normalized exchange overlap between A and B is $1-\eta$. The AB population covariance remains negative, while those across to C vanish. Thus the two original groups remain identifiable by the same covariance test.

Choose the U angles for AC and BC as $\pi/2$ and $-\pi/2$. Each reduction is a product plus $\eta/2$ times its respective perturbation. The [positive scaling of each loop](EXCHANGE_PHASES.md#4-why-configuration-phases-can-still-vary) within a pair of pieces carries those opposite angles to every corresponding site pair. The U product is symmetric under exchanging the two site labels. This works for each of the 31 possible cuts and every positive $\eta<1$. An edge here is a supplied equality, never a physical link being broken.

## 5. What remains robust?

The counterexamples approach a reference at which the cross phases are undefined. Arbitrary angle differences coexist with arbitrarily small complex products. This is a loss of uniform control over an angle near zero. It does not demonstrate a large change of an observable or a physical discontinuity.

With the fixed site states, on any sequence approaching all 31 equalities the scaled complex products $U_{ij}/(g_i k_j)^2$ must converge **toward one another**, where $g_i=n_i/N_L$ and $k_j=n_j/N_R$. Otherwise finite-dimensional compactness gives a subsequence converging to an exact-equality state still violating the [shared-product identity](PHASES.md#3-one-joint-phase-and-272-local-descriptions). The same holds for V. If the magnitudes stay bounded away from zero, the angles converge toward agreement as well. That lower bound is additional information. The result separates a constraint on the complex entries from the existence of a shared phase of physical significance.

## 6. Reproduction

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/d4331b72974f0dddf2d85e29b992ab557b5afada) · [Script](relaxed_phase_checks.py) · [Output](relaxed_phase_checks.txt)

Run `python -B relaxed_phase_checks.py` with Python 3 and NumPy. The parent study's four scripts reproduced their outputs. For the present study the 33-site checks use exact reductions of the constructive family, four values of $\eta$ down to $10^{-10}$, and all 31 possible single-edge cases. The six-site control constructs complete 64-by-64 matrices for all 512 assignments. The $2^{272}$ conclusion follows by construction, without numerical enumeration. The tests are mathematical controls and supply no experimental evidence or mechanism of initiation.
