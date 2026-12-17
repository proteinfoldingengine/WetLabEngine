# Which relative phases does mutual quantum consistency require?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Exchange phases](EXCHANGE_PHASES.md) · [Four pair spectra](FOUR_PAIRS.md) · [Positivity test](PHASE_FEASIBILITY.md) · [Joint spectrum](PHASE_SPECTRUM.md) · [Previous study](WEAK.md)

**The 33-site relationships constrain how phases can agree without selecting a phase between the groups.** A particular relative phase from the previous study can be absent. If it exists, every one of the 272 cross-group pairs must carry exactly the same value, up to the common choice of how the loop is traversed. This holds at any nonzero strength. One pair cannot take a different value independently, even when it shares no site with the pair used for comparison.

There is a second implication. Take any two distinct sites in each group and consider the four pairs joining the groups. The four exact pair spectra together determine every other cross-pair spectrum and all invariant phases of the two-group density up to simultaneous complex conjugation. The identity holds for every admissible state. The original equalities leave the numerical spectra open.

## 1. Which assumptions matter?

The [inherited calculation](CONSISTENCY.md#1-inputs-and-result) supplies ordinary quantum subsystems, diagonal individual states on 33 binary sites and 31 internal equalities. The two groups contain 16 and 17 sites. We add no phase, between-group coherence, choice of joint occupation, purity, interaction, measurement or time. Existing site data include the single-site populations. The implications have different scopes.

| Information retained | Result |
|---|---|
| Positivity of a joint density alone | Phases obey consistency inequalities wherever the entries are nonzero. Diagonal states are allowed. |
| Only the given single-site states | Their product has no exchange coherence. |
| Internal equality conditions | Each group reduces to two logical directions. Internal exchange loops have phase zero. No between-group phase is required to exist. |
| The same model, examining any nonzero configuration loop | Its phase agrees across every cross pair. The starting conditions allow any angle. |
| Additional exact pair spectra or entry magnitudes | Particular values can restrict phases or exclude every real assignment. These values do not follow from the internal equalities alone. |

**Audit of the phase premise.** The original equalities identify normalized vectors, so they already encode agreement in a chosen phase convention. A weaker premise retains only maximum *magnitude* of the normalized exchange overlap, allowing a separate convention at every site. Cauchy–Schwarz then makes the vectors proportional within each group. All 1,240 internal exchange triangles still have positive real products. The 4,216 mixed exchange triangles have positive real products when defined. The [exchange proof](EXCHANGE_PHASES.md) explains the counts, a bound away from saturation, and what disappears if this magnitude information is also removed.

An exchange triangle uses three sites and normalized exchange overlaps. A configuration triangle below uses three basis configurations of a two-group or two-site state. The distinction matters. Configuration triangles can have nonzero phase even when every exchange triangle has zero phase.

## 2. What remains when there is no common phase convention?

In the local spectral order of the [parent calculation](PHASE_GAP.md), the two group states are $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$ with $a=8/67$, $b=59/67$. In order $00,01,10,11$ all compatible joint states have the form

$$
\rho=\begin{pmatrix}
d&L&M&z\\
\bar L&b-d&w&-M\\
\bar M&\bar w&a-d&-L\\
\bar z&-\bar M&-\bar L&d
\end{pmatrix},\qquad \rho\succeq0,\quad 0\le d\le a.
$$

The signs of the repeated entries follow from zero marginal off-diagonals in the groups' own eigenbases. For example, $\rho_{00,01}+\rho_{10,11}=0$. If both contributions exist they must have equal magnitude and opposite phase in the product convention. This cancellation holds for arbitrary two-level marginals in their eigenbases without any prescribed population. For more than two terms in a marginal sum, exact pairwise opposition does not follow in general.

To eliminate the arbitrary phases of individual basis vectors, multiply entries around a closed sequence of indices. In operator notation one such product is $\operatorname{Tr}(F_{00}\rho F_{01}\rho F_{11}\rho)$ with $F_{ij}$ the corresponding product projectors. The phase of each basis vector cancels with its conjugate. The order labels matrix factors in a single density. No traversal, filtering or evolution is required.

Two relevant products are

$$
U=\rho_{00,01}\rho_{01,11}\rho_{11,00}=-LM\bar z,\qquad
V=\rho_{00,01}\rho_{01,10}\rho_{10,00}=Lw\bar M .
$$

The [earlier invariant](PHASE_GAP.md#1-a-scalar-test-for-an-arbitrary-state-in-the-model) is $\operatorname{Re}U$. Each triangle has a second occurrence forced to agree by the two minus signs. Reversing a loop conjugates its product. The argument of a zero product is undefined. The phase convention cancels even under independent rephasing of all four basis vectors. For general background on cyclic products see [Oszmaniec, Brod and Galvão (2024)](https://doi.org/10.1088/1367-2630/ad1a27). Here the products are entries of one density in its constituent eigenbases.

**Can either angle be universally preferred?** No. Set $d=ab$ and take all four off-diagonal magnitudes equal to any $\epsilon$ with $0<3\epsilon<a^2$. Choose $L=M=\epsilon$, $z=-\epsilon e^{-i\alpha}$ and $w=\epsilon e^{i\beta}$. The smallest diagonal entry is $a^2$ and the sum of absolute off-diagonal entries per row is $3\epsilon$. Strict diagonal dominance gives a positive definite state for every pair of angles. Its products are

$$
U=\epsilon^3e^{i\alpha},\qquad V=\epsilon^3e^{i\beta}.
$$

Thus even requiring the two angles to be defined would leave their joint range unrestricted. At zero off-diagonal entries the group product state satisfies the original constraints and has neither angle. The construction uses particular admissible states to disprove necessity. It does not prescribe their weights or amplitudes as physical inputs. A positive diagonal product with any two full-rank two-level marginals also admits the same small-entry construction.

## 3. One joint phase and 272 local descriptions

For $i$ in the first group and $j$ in the second let $g=i^2/1496$, $k=j^2/11033$. Each is a positive share of its group's weight. The [partial traces](LOCAL_RAYS.md#1-inputs-and-notation) give

$$
L_{ij}=g\sqrt{k}\,L,\quad M_{ij}=\sqrt{g}\,kM,\quad
z_{ij}=\sqrt{gk}\,z,\quad w_{ij}=\sqrt{gk}\,w.
$$

The entry for $11,11$ becomes $gkd$. These are identities in the inherited convention. Local rephasing cancels in all products below. The proof uses only positivity of g and k for phase agreement. Alternative internal site conventions multiply group amplitudes by local phases, which also cancel.

| Joint loop product | Factor in the reduced pair |
|---|---:|
| $U=-LM\bar z$ | $(gk)^2$ |
| $V=Lw\bar M$ | $(gk)^2$ |
| $-L^2w\bar z$ | $g^3k^2$ |
| $-M^2\bar w\bar z$ | $g^2k^3$ |
| $\lvert LM\rvert^2$ | $(gk)^3$ |

This list covers the oriented triangles and quadrilaterals up to repetition and conjugation. The longer loops matter if a triangle is missing. In every row either the product vanishes on every pair, or its phase is defined and shared on every pair. In particular, for any two pairs p and q the invariant $U_p\overline{U_q}$ is real and nonnegative. If the common product is nonzero, the two normalized phases have inner product one. Both statements are unaffected by simultaneous complex conjugation.

There is an exact consistency test for complete pair matrices in a common convention. Divide the five entries $11,11$ and $L_{ij},M_{ij},z_{ij},w_{ij}$ by their respective positive factors. They must give the same $d,L,M,z,w$ for every pair, reproduce the required local diagonals and signs, and yield a positive joint density. These conditions suffice by the group embedding. The inverse is algebraic. Very small factors can amplify numerical errors, and the inverse need not be a physical operation.

### A case where every pair is valid separately

Take a compatible state with $\operatorname{Im}U\ne0$ and its complex conjugate in the inherited convention, for example the two conjugate choices in the [positivity study](PHASE_FEASIBILITY.md#3-a-forced-complex-phase-and-a-sharp-boundary). For every pair we can now compare two admissible reduced matrices. They have identical single-site densities, entry magnitudes and spectra at that pair. Each individual alternative extends to a full state. All overlaps on individual sites agree, even if the two alternatives are mixed among different pairs.

Of the $2^{272}$ assignments obtained by choosing between these two matrices separately at every pair, **exactly two** have a joint completion satisfying the original internal relationships. The two uniform assignments work. A mixed assignment has opposite signs of $\operatorname{Im}U$ at two pairs, violating the shared-phase identity. This counts assignments in a deliberately restricted two-option test. It is neither a count of all physical states nor a probability. Even just two disjoint cross pairs with opposite choices suffice for a contradiction.

## 4. Can existing quantities constrain phases without supplying the phases themselves?

The following controls separate three sources of information.

- **Four cross-pair spectra.** The [four-pair proof](FOUR_PAIRS.md) uses two sites from each group and all four cross pairs. In the inherited model, exact spectra on that rectangle fix the entire logical density up to local rephasing and simultaneous conjugation. They therefore fix the other 268 cross-pair spectra and the earlier real invariant. No complete global spectrum is needed. Exact local spectra contain information about local purity. This is a functional dependence among possible data, without an independently chosen numerical purity or a claim that four particular spectra are given.
- **Entry magnitudes and positivity.** The [positivity proof](PHASE_FEASIBILITY.md#4-removing-the-joint-occupation-parameter) exhibits a range of magnitudes for which every compatible state has $\operatorname{Im}U\ne0$, even with d free. The example permits positive definite states. At a separate boundary with d fixed, just two complex-conjugate choices remain up to the local convention. Specifying those magnitudes adds information about coherence. The internal relations alone do not require them.
- **The joint spectrum and all entry magnitudes.** These leave at most eight phase profiles in this model, including conjugates. The [polynomial proof](PHASE_SPECTRUM.md) gives examples with ambiguity even if the entire partial-transpose spectrum is included. It explains which additional scalar entries of $\rho^2$ resolve the ambiguity up to conjugation.

Together these results show how information in reduced states can restrict phase values. They do not select a preferred complex orientation, since the spectrum of every reduced density is invariant under simultaneous conjugation in the product basis.

## 5. Consequence for the Genesis Pin

The mathematical constraint is substantive. Certain combinations of individually permissible relationships cannot belong to the same quantum state. This remains true when the comparisons involve disjoint pairs. It needs no physical message or temporal ordering. The phase is a consistency requirement on a shared state.

The same calculation leaves independent groups and undefined between-group phases admissible. It supplies no reason that a between-group phase must exist, become accessible, initiate a transformation or establish a direction of time. The exact all-pair agreement uses the inherited support restrictions. Its robustness when the internal relationships fall short of saturation is a separate question.

## 6. Reproduction and evidence

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/88e3f00da037a203458c3cacd281da720cd6d2e5) · [Prior result](WEAK.md)

The parent scripts reproduced their stored results. Run the following in this directory with Python, NumPy and SymPy. The recorded environment used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

```sh
python -B phase_checks.py
python -B four_pair_checks.py
python -B feasibility_checks.py
python -B phase_spectrum_checks.py
```

| Check | Recorded scope |
|---|---|
| [Phase agreement](phase_checks.py) · [output](phase_checks.txt) | 256 independent angle combinations, 48 states on all 272 pairs, two direct 306-string expansions and 32,640 disjoint pair comparisons per branch test |
| [Four spectra](four_pair_checks.py) · [output](four_pair_checks.txt) | Symbolic moment identities and exact reconstruction controls |
| [Positive completions](feasibility_checks.py) · [output](feasibility_checks.txt) | Exact expressions and polynomial signs, 2,048 comparisons, 12 edge cases, 99 strictly positive examples |
| [Spectral restrictions](phase_spectrum_checks.py) · [output](phase_spectrum_checks.txt) | Exact elimination, partial transpose and phase-sensitive scalar controls |

The results are mathematical implications within the stated model. The tests check the calculations and do not constitute experimental validation.
