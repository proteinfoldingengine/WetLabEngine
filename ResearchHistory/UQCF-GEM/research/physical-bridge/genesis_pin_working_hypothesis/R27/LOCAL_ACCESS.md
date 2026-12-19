# What does the global information protect?

F16 · proposed Q01-R27-LOCAL-ACCESS · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional computer-assisted theorem and exact counterexamples. Author replay completed. Independent scientific review pending.

**The complete encoding relationships identify a logical subsystem with full distinguishability. They leave physical access to that subsystem undetermined.** In the R27 example a fixed physical pointer can gain or lose the ability to distinguish two alternatives, with all global inner products and every downstream branch map unchanged.

This separates three questions. Which information is present globally? Does the relational structure single out any mathematical subsystem? Which participant can actually use it? The last question requires more information than the first two.

## A subsystem identified without picking a receiver

Keep the full [writer identities](WRITER_STRENGTH.md) on the logical input space of dimension d. The four isometries Wᵢ satisfy Wᵢ†Wⱼ = gᵢⱼ I. This operator identity is stronger than knowing six scalar probabilities. Let r be the rank of g, choose unit vectors qᵢ realizing it, and restrict to the occupied output span. Then

    F(qᵢ ⊗ ψ) = Wᵢ ψ

defines a unitary from a space of dimension rd onto that span. Equality of all inner products proves well-definedness even for dependent columns. Under this identification the range projectors WᵢWᵢ† are |qᵢ⟩⟨qᵢ| ⊗ I.

Suppose the graph joining nonorthogonal rays is connected. Products of range projectors along a path give a nonzero multiple of |qᵢ⟩⟨qⱼ| ⊗ I. The qᵢ span, so their generated complex operator algebra is the full r by r matrix algebra on the first factor, tensored with identity. Its commutant, the operators commuting with every range projector on the occupied span, is precisely identity tensored with the full d by d matrix algebra. This latter algebra is specified by the ranges alone. Its coordinate basis is immaterial. This is the standard subsystem construction by [operator algebras](https://arxiv.org/abs/quant-ph/0402056), applied here without designating a physical receiver.

For each preparation label i, restriction of WᵢρWᵢ† to the commutant gives exactly ρ in these coordinates. Thus any two logical inputs retain their full trace distance there. The label itself is invisible there. For a fixed logical input, the first algebra instead retains the full preparation-label trace distance. In R27, r = d = 3. As a limiting control, taking d = 1 leaves a trivial commutant, even with the same ray overlaps. Scalar overlaps alone do not supply a logical qutrit.

A common unitary transports these algebras with the encodings. Their physical location need not stay fixed. No premise identifies the commuting algebra with apparatus operations, or provides a consumer for it. No symmetry of the admissible dynamics, generated interaction or clock enters the proof.

## A fixed relay can miss a change of local access completely

Use the [archived relay](RELAY.md) and its [implementation](relay.py). Its first range test uses the original P = VV†, Q = I−P, scalar token S and T = I−S. The branch amplitudes are P, SQ and TQ. The old token and flags are discarded. In this test the apparatus is held fixed across possible preparations.

Compare the original four encodings with all four replaced by U Wᵢ, where U = P−Q. This is a static second realization. It preserves the entire operator Gram matrix. Crucially,

    P U = P,    SQ U = −SQ,    TQ U = −TQ.

Each individual branch density operator is therefore identical for every input, even with an untouched reference. This holds on the whole output space, including coherent combinations of the preparations. Keeping classical branch labels would not help. Keeping coherence between branches would be a different instrument. All downstream operations fed only those records, including the existing relay, must agree.

The two tests below use the physical pointer before the first range test. Trace distance is half the trace norm of the difference. A and B are columns 0 and 1 in [the reference configuration](GAPS.md).

| Compared alternatives | Original | Reflected |
|---|---:|---:|
| Logical inputs 0 and 1, preparation B | 7/8 | 1307/2592 |
| Preparations A and B, same logical input 0 | 0 | 961/3888 |

For the first row, the pointer difference is the displayed coefficient times diag(1,−1,0). For the second it changes from zero to (961/2592)(|0⟩⟨0|−I/3). The global distances are respectively 1 and √(1−3844/5184) in both realizations. The comparison reverses because U² = I. Even the continuous replacements P + exp(iθ) Q keep the same global and branch records. These are compatibility witnesses, with no physical application postulated. The chosen pure inputs diagnose the channel. With the original maximally mixed logical marginal the pointer alone stays I/3.

**Scope.** The reflection respects the three-sector encoding space but can change the population pattern across preparations. We intentionally ask what follows without imposing that pattern. If one restricts the writer to sector phases at a single already fixed strength, pointer retention is fixed by that extra rule.

## Stronger one-preparation control inside the shared-coefficient writer

Keep the actual first range test fixed. In coefficient coordinates let e be the scalar direction and t = (0,√3,√5)/√8. Write

    p = (√8 e + t)/3,    v = (e − √8 t)/3,
    q(z) = (√8 p + z v)/3,    |z| = 1.

The coefficient map W(q) uses the three normalized sector stacks. It is isometric for every q(z). Here p encodes the original V. Every candidate q(z) respects the inherited 3:5 rule. Its shared strength parameter in the [population analysis](POPULATION_ORIGIN.md) is k = 16(1−Re z)/9. The P amplitude is fixed, and both Q amplitudes acquire just the phase z. All branch maps agree for every logical input. Their probabilities are 8/9, 1/81 and 8/81.

The pre-test pointer retains fraction 1−k/8 = (7+2 Re z)/9 of any input trace distance. **Every fraction from 5/9 through 1 is compatible with these identical branch records.** After the test and old-token discard, the pointer channel is always

    ρ ↦ (7/9)ρ + (2/27) Tr(ρ) I.

The check uses all nine matrix units. The endpoints of the pre-test interval are sharp in this writer family for these records. For a candidate of strength k the largest possible overlap with p is

    (√(8(9−k)) + √k)/9.

The observed P probability 8/9 requires this to be at least √8/3, giving k ≤ 32/9 by squaring twice on 0 ≤ k ≤ 6. The exhibited circle attains the entire permitted range.

The three strengths 847/1048, 1 and 5/3 found in the full reference Gram problem all occur on the circle. Each can be extended separately to a full reference quartet using the existing Gram witnesses and common row phases aligning its first column with q(z). This matches the **selected arm's** branch records. It does not assert simultaneous equality of the other three arms' records under the common-strength restriction. If the source and detector are separately required to use exactly the same unknown strength, the fixed-detector comparison tests a different premise.

## Sharp comparison with one common strength across the quartet

Now require all four encodings to share one unknown writer strength k, with free sector phases, the entire original complex Gram matrix up to column phases, and the same fixed first range test. For each labelled preparation consider the complete pointer channel after that test with all outcomes summed and the token discarded. This is precisely the information fed onward, described as a map for all logical inputs.

**Any three of the four labelled channels uniquely determine k. For every pair there are configurations at k = 1 and 5/3 with identical channels on that pair.** Thus three is the minimum for guaranteed identification under these premises. The examples for different pairs can be different. This threshold concerns complete maps, not three individual experimental shots. The full complex Gram premise is stronger than the five magnitudes of TP-0006.

For a normalized coefficient vector q, let m = p†q. The output channel has effective populations

    dᵢ = |pᵢm|² + |qᵢ−pᵢm|².

This follows by tracing the orthogonal token sectors after dephasing P against Q. By the [two independent channel multipliers](POPULATION_ORIGIN.md), the two non-scalar entries of d suffice and can be recovered from the channel. The equivalent joint pointer–spectator state on the archived maximally entangled input contains all matrix units of that map. The final blank–spectator state also determines it since the [fixed relay](RELAY.md) multiplies the traceless component by −7/2304, which is nonzero. By contrast the isolated pointer and isolated blank are I/3 for this input, on every arm. Access to joint states, labels and comparisons is extra. The inherited binary readout alone is not assumed to provide it.

### Exhaustive representation

The [three-strength classification](WRITER_STRENGTH.md) supplies the row patterns. Rephase columns to the reference Gram and rows to make the initial column positive, keeping two relative row phases as free variables relative to the fixed P. Divide each row by its positive amplitude.

- At k = 1 or 5/3 the isolated weight-5 row is (1,−1,1,−1). The two others are (1,1,M,M) and (1,1,N,N) with their weights u,v satisfying uM+vN = 64+3i.
- At k = 847/1048 the isolated scalar row of weight H = 8585/131 is (1,1,L,L) with H(1+L) = 131+3i. The other two are (1,M,−M,−1) and (1,N,−N,−1) with uM+vN = 62−H. These forms follow directly from the confined x and the remaining ±y ±z in the sign decomposition.

Each equation uM+vN = Z with unit phases has two solutions. Write uM = Z(a±ib), where a = (|Z|²+u²−v²)/(2|Z|²) and b² = u²/|Z|²−a² > 0. This exhausts the choices up to the free row phases. Individual column phases have no effect on a channel.

### Verification

The [triple test](quartet_access.py) expands 72dᵢ as a constant plus the real parts of three pair products of row phases. For scaled weights w and reference probabilities bᵢ = pᵢ² the constant is wᵢ+2bᵢ(Σ bⱼwⱼ−wᵢ). The coefficient on the real relative phase product of rows j,l, including their column phases, is

    2(2bᵢ − 1[i belongs to {j,l}]) √(bⱼ bₗ wⱼ wₗ).

For each pair of distinct strengths, each pair of sign choices and each omitted arm, cover the four free phases by ±(1+it)/(1−it), −1 ≤ t ≤ 1. Use [120-bit outward integer intervals](finite.py). A box closes only if one retained channel coordinate has disjoint enclosures. All 48 cases close in 610,592 visits, maximum depth 6.

The [pair witnesses](pair_access.py) use four equations for equality of two channel coordinates on each of two arms. For each listed center c, a radius r = 10⁻⁷ box and dyadic approximate inverse D, the verifier checks the strict row inequalities

    |D F(c)| + r |I−D J(box)| 1 < r 1.

This gives a contraction into the box and a true root. NumPy proposes D only. The checks cover pairs 01,02,03. The simultaneous swaps (01)(23) preserve the reference Gram, and (02)(13) conjugates it. Complex conjugation restores the Gram in the second case and preserves all effective populations as p is real. These permutations cover the other three pairs.

### The actual binary statistic loses identification

Even all four labelled Bell probabilities can agree at k = 1 and k = 847/1048. In the [archived relay](RELAY.md) the pointer–spectator Bell probability is d₀ because only the scalar Kraus slot has nonzero trace. The downstream Bell probability is −7d₀/2304 + (1+7/2304)/9. The last contraction check in [the witness script](pair_access.py) matches d₁+d₂ = 1−d₀ on all four arms simultaneously at those two strengths. Thus three full channels suffice but four inherited binary statistics can fail. The example matches those statistics, not the entire underlying states.

## Consequence and replay

The global data alone require neither preservation of the pointer contraction nor a physical readout of the mathematically identified subsystem. Even all the classical branch records of a specified relay can miss a local change. This is a failure of inference from the retained records, with no global destruction or compulsory change. An unchanged configuration remains possible.

The next test is whether a second statistic already retained in the apparatus, such as the first range outcome, resolves this ambiguity jointly with the Bell probabilities. A usable mechanism must still establish access to the combination without supplying a new comparison.

Run `python access_replay.py` in this directory with Python 3.12, NumPy 2.3 and SymPy 1.14, assertions enabled. [Runner](access_replay.py) · [exact relay checks](local_access.py) · [output](LOCAL_ACCESS_REPLAY.txt) · [source revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/d2012c95b8ae583064536f8824c9cca88003d564). Grouping the token slots by sector permutes the archived basis consistently throughout.
