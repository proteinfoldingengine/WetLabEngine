# R29 Supplement G · When do probabilities force a missing quantum direction?

1 January 2027, Arizona · Aaron Spradlin directed the research. GPT conducted the analysis and wrote this supplement to [Revision 29](../../REVISION_29_ADOPTED.md). [Scope and provenance](SCOPE.md) · [Exact checks](verify.py) · [Independent implementation](crosscheck.py) · [Replay](REPLAY.txt)

**Finding.** In the original three-dimensional model, the exact probabilities for four positions force each reported outcome to leave only a plane available, even if several hidden operations can produce the same report. This conclusion depends on what an implementation must reproduce. It does not require that an outcome ever occur.

**Stationary question.** We can calculate all 256 probabilities using the intersections of the original four planes in one stationary state. No recorded history is needed for the calculation. The state alone does not select those planes or the rule that combines them. Even granting the original channel and all pair probabilities at every separation leaves two incompatible predictions for triples.

**Test worth pursuing.** Count triples in which exactly two labels agree. The predicted rates are **68.23% and 58.85%**. This one count captures the entire single-triple probability separation between the two specified models. Both predictions are unmeasured.

## G1. What four positions identify

Take the [original qutrit model](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). A qutrit has three quantum dimensions. The uniform input is $\rho_*=I/3$. Let $n_i$ be the four unit vectors obtained from $(\pm1,\pm1,\pm1)/\sqrt 3$ with an even number of minus signs. Write $N_i=n_i n_i^T$, $P_i=I-N_i$ and $k=3/8$. In the original model

$$
\mathcal L_i(X)=kP_iXP_i,\qquad
\Phi(X)=\sum_i \mathcal L_i(X).
$$

An instrument assigns an operation to each label. Its unread channel $\Phi$ describes the state when the label is ignored. A candidate uses one fixed instrument at every position, with no extra memory. Each of its four operations $\Psi_i(X)=\sum_\ell A_{i\ell}X A_{i\ell}^\dagger$ is completely positive. For a word $u$, compose operations in reading order and set $F_u=\Psi_u(I)$ and $p(u)=\operatorname{tr}(F_u)/3$.

**Theorem from [#820](https://github.com/proteinfoldingengine/WetLabEngine/pull/820).** Fix $\rho_*$ and $\sum_i\Psi_i=\Phi$. If all 256 length-four probabilities agree exactly with the original law, the four operations are the original $\mathcal L_i$ up to a permutation. In particular each conditional state from $\rho_*$ has rank two. All four labels remain possible. A missing direction means a zero eigenvalue of the state after a specified label. The data are the complete probability law, far more than a single recorded string.

**Why the conclusion follows.** The Choi matrix of $\Phi$ is a positive sum of outer products of vectorized Kraus operators. Its range forces every candidate operator into the complex span of the four $P_i$. Each is symmetric under transpose with equal diagonal entries. Consequently

$$
B(F_u,F_v)=\operatorname{tr}(F_u^T F_v)=3p(u\,\mathrm{rev}(v)).
$$

Here $\mathrm{rev}$ reverses a word. On Hermitian matrices $B$ has six positive and three negative directions. The probabilities determine the Gram matrix of all 21 words of length at most two. In the original realization the six words $00,11,22,33,01,02$ give a positive definite minor with determinant $6561/2^{51}$. A candidate residual for any original linear dependence has zero squared form and is orthogonal to a maximal positive subspace. Its complement is negative definite, so the residual vanishes. In particular

$$
\Psi_i(F_i)=kF_i,\qquad \Phi(F_i)=5F_i/6+I/24.
$$

The $5/6$ eigenspace of $\Phi$ consists of real symmetric off-diagonal matrices. Thus $F_i$ is real. Its trace is $3/4$ and its squared Hilbert–Schmidt norm is $\operatorname{tr}(F_i^2)=9/32$. For each label the squared Kraus traces sum to at most $3/2$, strictly less for full rank, by the [original proof, §2B](https://github.com/proteinfoldingengine/WetLabEngine/blob/81812eb538de5821a4c619011cf47e839ee60c81/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/tetrahedral_four_label_test/README.md). G5 below gives a second proof once reality is known.

The sum over the four labels is the trace of the channel as a linear map on matrices, exactly $6$. Thus every label saturates the bound. Equality in Hilbert–Schmidt Cauchy–Schwarz forces each Kraus operator to be proportional to the rank-two projector onto the corresponding output support. A Hermitian projector in this span is real with equal diagonal entries. Its normal has all squared coordinates $1/3$. The four possible projectors are linearly independent and sum to $8I/3$. Trace preservation therefore requires each plane once with coefficient $k$.

**Separate extension.** With the initial state and unread channel unknown, equality of all 1,024 length-five probabilities forces each label map to be singular on the nine-dimensional operator space. This implies a missing state direction for a single Kraus operator per label. With several operators the implication can fail. For instance $X\mapsto\operatorname{tr}(X)I/12$ is a singular map with full-rank output on every state. See [#820, §4](https://github.com/proteinfoldingengine/WetLabEngine/pull/820) for the rank argument.

**Review boundary.** [Grok’s independent AI review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8288712601) reproduced and conditionally supported the main #820 result. It checked the later five-position argument separately. One sign in the review’s expansion is reversed. The correct identity is $9/32-z^2-(3/4-z)^2/2=(3/2)z(1/2-z)$, preserving the stated upper bound $z\le1/2$ and the original proof. For the new analyses below, [Grok independently reproduced and conditionally supported G2–G6](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8295822033). This AI review did not assess priority. The [reviewed evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/389be6e48764d94bb15b3fecfb25fdc55d801d5e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/tetrahedral-identification) is preserved.

## G2. A stationary calculation and its limits

### With the original geometry

Retain the four planes $H_i$ with projectors $P_i$. For unequal $i,j$, let $U_{ij}$ project onto their line of intersection. Define 16 static matrices, each with a designated base plane $H_j$,

$$
C_{ii}=P_i,\qquad C_{ij}=(P_j+8U_{ij})/9\quad(i\ne j).
$$

These definitions use incidences and angles. The planes share a line, and their remaining squared overlap is $(n_i^T n_j)^2=1/9$. Hence $C_{ij}=P_jP_iP_j$. Pair two such matrices using the uniform state,

$$
p(a,b,c,d)=k^4\operatorname{tr}(\rho_* C_{ab} C_{dc})
=\frac{k^4}{3}\operatorname{tr}(P_bP_aP_bP_cP_dP_c).
$$

Cyclicity of the trace and $P_i^2=P_i$ give exactly the original four-position probabilities. Equivalently one can take the expectation of the Hermitian symmetrized product. The $16\times16$ Gram matrix with row $ab$ and column $dc$ is symmetric, positive semidefinite and has rank six. Its entries sum to one because $\sum_{ij} C_{ij}=(64/9)I$. An exact construction using cross products recovers every entry. This construction is an exploratory extension beyond the initial scope.

Even if only $\Phi$ is supplied alongside the state, the rank-two orthogonal projectors in its Kraus span form this unique set of four planes by G1. This identifies a candidate geometry. Choosing these projectors to describe the reported events and pairing the designated bases as above are separate choices. The static calculation retains those roles without assuming an interaction was executed. A product of projectors has mathematical order even in a stationary calculation.

### With the state alone

The uniform state is invariant under every unitary on three dimensions. A basis-independent assignment of a finite unordered family of planes to this state would have to preserve that family under all those unitaries. Each plane’s orbit is connected by continuity and would lie in a finite set. Every plane would therefore be individually invariant, which no nonzero proper subspace is. Thus the state cannot pick out the original planes in its carrier space. A scalar table could be specified separately, but stationarity does not require this one.

Indeed the same state remains fixed under idle evolution, which generates no labels. Splitting the identity operation into four maps $X\mapsto X/4$ also keeps the state fixed and gives independent uniform labels. Even at fixed $\Phi$, maps $X\mapsto\Phi(X)/4$ do the same. A larger diagonal state $\sum_w p(w)|w\rangle\langle w|$ can store a whole table without a history, but that construction supplies the positions and the table as inputs. G3 gives a stricter counterexample that retains all pair data as well.

## G3. Two models that agree at every pair separation

Consider the invertible alternative of #820, with one operator per label,

$$
D_i=\sqrt{k}(-N_i+\mathrm{i}I/\sqrt 3).
$$

Both instruments have the same unread channel and preserve $\rho_*$ when labels are ignored. Set $B_i=kP_i-I/4$. The effect and the output on $I$ coincide within each model. They are $E_i^+=I/4+B_i$ for the plane operation and $E_i^-=D_i^\dagger D_i=I/4-B_i$ for the invertible one. Each $B_i$ is traceless with $\Phi(B_i)=(5/6)B_i$.

For two positions separated by $h\ge1$ steps, sum over all intervening labels. The exact probability for labels $a,b$ is

$$
p_\pm(a,b;h)=\tfrac13\operatorname{tr}\!\left[E_b^\pm\Phi^{h-1}(E_a^\pm)\right]
=\tfrac1{16}+\tfrac13(5/6)^{h-1}\operatorname{tr}(B_aB_b).
$$

The signs cancel. **No collection of two-position marginals at any separations distinguishes the instruments.** Every finite product of the $D_i$ is invertible, so every finite report leaves all three dimensions occupied from the uniform input. The repeated triple probabilities already differ, $p_+(iii)=9/256$ and $p_-(iii)=11/256$. These follow by taking one third of the trace of the cubed effect.

## G4. What to test first

Use three consecutive positions with a consistent label code. Count AAB, ABA and BAA for every choice of distinct A and B.

| Pattern | Plane model | Invertible model |
|---|---:|---:|
| Three equal | $9/64$ | $11/64$ |
| Exactly two equal | **$131/192$** | **$113/192$** |
| All different | $17/96$ | $23/96$ |

The sum of the three pair agreement probabilities counts an all-equal triple three times and a two-equal triple once. Subtracting three times the all-equal probability from $3/8+3/8+17/48$ gives the middle row. The gap is **$3/32$, or 9.375 percentage points**. It survives a common relabeling and any rearrangement of the three positions. Conditional on matching the first two, the probability of a third match is $3/8$ versus $11/24$.

Exact enumeration of all 64 triples shows that the plane model assigns greater mass precisely to the triples with exactly two equal labels. Hence the middle row attains the full one-triple total variation distance $\mathrm{TV}(p,q)=\frac12\sum_w|p(w)-q(w)|$. No binary question about one triple separates this pair by more. Retaining the complete triples can still improve inference over many trials.

### Proposed blinded test

1. Fix the two implementations before testing. Independently check the qutrit preparation, common unread channel, label mapping and pair laws on calibration data. Use a separate trial set for the prediction.
2. For a blinded implementation, collect 512 independent triples. Reset to $I/3$ between triples, keep the same instrument within each triple and avoid overlapping windows. Preserve the raw triples. Count those with exactly two equal labels.
3. In a forced choice between the two ideal laws, predict the plane model for a count of at least 326 and the invertible model otherwise. Exact binomial tails give error probabilities **1.252%** under the plane model and **1.457%** under the specified rival. These are design calculations. There are no experimental observations here.
4. Allow rejection of both models. For example, report each model’s exact two-sided binomial test using twice the smaller inclusive tail, capped at one. At a prespecified 1% level per model flag either inconsistent prediction independently. Also report calibration and full pattern discrepancies. A forced choice cannot validate either model.

**Limit on rank claims.** Mix the four original Kraus amplitudes by $W_\theta=I_4+(e^{\mathrm{i}\theta}-1)J_4/4$, with $J_4$ the all-ones matrix. This preserves the channel. For arbitrarily small nonzero $\theta$ the operators $\sqrt{k}[P_i+(2/3)(e^{\mathrm{i}\theta}-1)I]$ are invertible and every fixed finite table approaches the original continuously. The specified rival has $\theta=2\pi/3$. Distinguishing it cannot establish an exact zero against all invertible alternatives.

## G5. A shorter sufficient test for real first outputs

**Additional mathematical result, independently checked by Grok under the stated assumptions.** Keep the fixed channel, the uniform start and the repeated instrument assumptions of G1. Suppose $F_i=\Psi_i(I)$ is real in the original tetrahedral basis for each label. Several complex Kraus operators are allowed. Then just these twelve exact probabilities force the original four operations up to relabeling,

$$
p(i)=1/4,\qquad p(ii)=3/32,\qquad p(iii)=9/256 \quad(i=0,1,2,3).
$$

Reality is an additional premise for this shorter test. G1 derives it using the length-four law. Whether the length-three table alone suffices with unrestricted complex outputs remains open here.

**Proof.** For a fixed label scale $M_\ell=A_{i\ell}/\sqrt{k}$ and $R=F_i/k$. Transpose symmetry and reality imply $\sum_\ell M_\ell M_\ell^\dagger=\sum_\ell M_\ell^\dagger M_\ell=R$. In a real orthogonal eigenbasis of $R$ write the eigenvalues $f_0\ge f_1\ge f_2=x$ and set

$$
w_{ab}=\sum_\ell |(M_\ell)_{ab}|^2,\qquad
s=\sum_{a<b}w_{ab},\qquad T_i=\sum_\ell|\operatorname{tr}M_\ell|^2 .
$$

The weights are symmetric with row sums $f_a$. Keep the single and double probabilities exact and allow a triple deviation $\Delta_i=3p(iii)/k^3-2$. Substituting the three repeats gives

$$
\sum_a f_a=\sum_a f_a^2=2,\qquad
\sum_{ab}w_{ab}f_a f_b=2+\Delta_i.
$$

Thus $f_{0,1}=(2-x\pm r)/2$ with $r=\sqrt{4x-3x^2}$ and $0\le x\le1/3$ by the ordering. Subtract the last moment from the sum of cubes to obtain

$$
\sum_{a<b}w_{ab}(f_a-f_b)^2=3x(1-x)^2-\Delta_i.
$$

If $T_i\ge4$, then $4\le T_i\le3(2-2s)$ by Cauchy–Schwarz, so $s\le1/3$. At most $x$ of the weight touches the last eigenvalue, and the other gap is $r$. The left side is at most $x(f_0-x)^2+(1/3-x)r^2$. Subtraction yields

$$
\Delta_i\ge x\left[\tfrac23-(1-3x/2)(r-x)\right]\ge \tfrac{53}{300}x.
$$

For the last inequality, $r-x\le2\sqrt{x}-x\le2/5+3x/2$ by the tangent bound for the square root. Multiplication by $1-3x/2$ gives at most $49/100-(9/4)(x-1/5)^2$.

With exact triples, $\Delta_i=0$. Every full-rank label must therefore have $T_i<4$. Every proper-rank label has $T_i\le 2\operatorname{tr}R=4$ by the support-projector bound. But $\sum_i T_i=6/k=16$. All four labels must attain equality, giving exactly the planes of G1. This proves the claim.

**Exploratory stability bound.** With real first outputs and exact singles and doubles, at least one $T_i$ is at least four. For that label the normalized state is $R/2$. Put $\delta=\max_i[p(iii)-9/256]$, necessarily nonnegative under these assumptions. The preceding inequality gives

$$
\min_i\lambda_{\min}\!\left(F_i/\operatorname{tr}F_i\right)
\le \frac{25600}{159}\,\delta.
$$

This controls at least one label. It is a partial stability result because the lower moments and the channel are still assumed exact. A useful next problem is to allow uncertainty in all those quantities and complex outputs.

### A sharper prediction with one operator per label

This exploratory extension connects G4 directly to the size of the least occupied direction. Assume all three pair marginals match the model and every label has one normal Kraus operator, meaning it commutes with its adjoint. Both instruments of G3 satisfy this. With the channel fixed, a single symmetric Kraus operator with real $F_i$ is automatically normal since its effect is $F_i^T$.

The eigenvalues of $F_i/k$ obey the same first two moments. Write $x_i$ for the smallest. Normality gives $p(iii)=\operatorname{tr}(F_i^3)/3=9/256+k^3x_i(1-x_i)^2$. Let $q$ be the probability of exactly two equal labels. The counting identity in G4 yields

$$
131/192-q=3k^3\sum_i x_i(1-x_i)^2.
$$

On $[0,1/3]$ the function $x(1-x)^2$ increases from zero to $4/27$. Consequently **$113/192\le q\le131/192$**, and the two instruments attain opposite endpoints. Since $(1-x_i)^2\ge4/9$, every label satisfies

$$
\lambda_{\min}(F_i/\operatorname{tr}F_i)=x_i/2
\le(64/9)(131/192-q).
$$

In particular, with these exact pair constraints a true rate within 0.1 percentage point of the upper endpoint puts at most 0.712% weight in the least occupied direction of each conditional state. A sample frequency needs a confidence bound before drawing such an inference. This sharper bound relies on the normal single-operator premise. Multiple hidden operators need not commute with their output.

## G6. Can a stationary table distinguish relative positions?

Give the four positions distinct identities but hide their order. From G3 the equality score for two positions is

$$
S(h)=\Pr(X_a=X_b)=\tfrac14+\tfrac18(5/6)^{h-1},\qquad h=|a-b|.
$$

Here $a,b$ index positions. The six scores are $3/8$ three times, $17/48$ twice and $97/288$ once. The three largest edges form a path through all four positions. Even with separate unknown permutations of the codes at each position, maximize pair agreement over all 24 relative relabelings. The maximum is unique because the correct diagonal entries strictly exceed every off-diagonal entry. The best scores still give the same path, and errors strictly below $1/96$ in each score preserve the adjacency ranking.

Reversal preserves every weight by transposing the product of symmetric branch matrices, which leaves its squared Frobenius norm unchanged. Thus we recover adjacency but cannot choose the first end. Given distinguishable positions and a joint law, the law contains a relative order. It supplies no arrow of time or need to generate the positions.

**Exact controls for the plane model, with aligned codes.** The 24 permutations of positions have the following distances from the original table.

| Total variation | 0 | $1/32$ | $19/576$ | $11/288$ | $59/1152$ | $41/576$ |
|---|---:|---:|---:|---:|---:|---:|
| Number of permutations | 2 | 4 | 2 | 6 | 8 | 2 |

There are twelve distinct tables. The minimum separation is $1/32$, so joint TV error below $1/64$ guarantees unique nearest-table recovery. At equality a midpoint of a closest pair ties.

An exchangeable distribution is invariant under every permutation of positions. The triangle inequality applied to the furthest permutation gives a lower bound $41/1152$ on the TV distance to any such distribution. Equality is attained by assigning each individual string weight from the list $(729,395,369,135,29)/55296$ for label multiplicities $(4),(3,1),(2,2),(2,1,1),(1,1,1,1)$ respectively. This excludes an exchangeable explanation, including a mixture of independent identically distributed readouts. Static explanations with distinguishable positions remain possible.

## G7. What could be original?

**Assessment as of 1 January 2027.** A targeted search of the literature and arXiv full text on quantum realization, instrument identification, sequential tests, rank constraints and qutrit projectors found no exact predecessor for G1. The candidate contribution is narrow. A specified four-position classical probability law, fixed unread channel and carrier dimension force the support and operations of every compatible four-label instrument, including arbitrary hidden refinements. G5 is a separate candidate refinement. This search cannot establish priority.

| Related work | What it establishes and how the question here differs |
|---|---|
| [Monràs and Winter, quantum realization of stochastic processes](https://arxiv.org/abs/1412.3634) | Studies when a classical process admits an iterated quantum realization. G1 fixes a particular channel and asks what all compatible realizations must share. |
| [Faigle and Schönhuth, Theorem 2](https://arxiv.org/pdf/0808.2833) and [Riechers and Elliott, equivalence and minimality](https://arxiv.org/abs/2509.03004) | Finite word tests, equivalence and representation size have an established literature. Prefix, suffix and inserted-label matrices in #820 use that background. The inference to physical output support needs an additional argument. |
| [Guţă and Kiukas, Theorem 2](https://arxiv.org/abs/1402.3535) and [Fanizza et al., reconstruction from local reductions](https://arxiv.org/abs/2312.07516) | A stationary quantum output process or blocks of a many-site state can contain correlations. The lone carrier marginal in G2 has no such blocks. |
| [Mohan, Tavakoli and Brunner, sequential random access codes](https://arxiv.org/abs/1905.06726) and [Chen and Eisert, temporal correlations](https://arxiv.org/abs/2305.19548) | Instrument certification and dimension or rank constraints are established topics. G1 uses one uniform preparation, the specified unread channel and a single repeated instrument. |
| [Gudder and Latrémolière, sequential products](https://arxiv.org/abs/0803.3867) and [Fogel et al., seriation](https://arxiv.org/abs/1306.4805) | Projector compression and inferring order from pair similarities have precedents. G2 and G6 give explicit formulas and distances for this instance. |

All predictions here follow from ordinary quantum information theory. No additional prediction unique to consequential relational retention, physical initiation, human peer review or experimental confirmation is claimed. The open physical question is why any particular relationship should have to be realized. An exact constraint on a proposed realization does not force its execution.

## G8. Reproduction

The [#820 evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/81812eb538de5821a4c619011cf47e839ee60c81/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/tetrahedral_four_label_test) and the [review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8288712601) are frozen separately. We reran its three checks and matched the recorded output byte for byte. The scope file lists the results known before the present verification. The static intersection construction and the quantitative stability bounds were developed afterward.

Run with assertions enabled. The exact checker uses Python’s standard library. The second checker uses NumPy and SymPy and requires the [original history_algebra.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) as its argument. It verifies the Git blob before loading it. Versions used were Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

~~~sh
python3 verify.py
python3 crosscheck.py history_algebra.py
~~~

Compare with [REPLAY.txt](REPLAY.txt). The implementations agree on all 341 pairs of weights from length zero to four. The exact checker uses integers in $\mathbb Z[\sqrt{-3}]$ and rational normalization. The second uses the archival branch function and a unitary change of Kraus basis, checks the channel on all nine matrix units, reconstructs rational weights at the known denominator and rejects a deliberately incorrect phase. It also checks the static formula, the moment identities and independent binomial tails. These are reproducibility controls. The proofs establish the universal statements over compatible instruments.
