# Can global distinguishability protect future consequences?

UQCF-GEM · Exploratory result · December 15, 2026 (Arizona) · Independent project review pending

**Conditional answer.** A reversible law preserves the potential for distinction by some unrestricted global test. A particular pair can lose every difference accessible to a restricted family of tests. In a finite closed system, if the physical transformations under study remain available as prefixes to future experiments, the best achievable distinction over the full family is exactly preserved as a supremum. This conclusion does not identify any preferred observable, final chart or record. It requires a condition on available operations.

This follows the [internal capacity calculation](../kl_internal_capacity/README.md), the [stationary chart study](../kl_stationarity/README.md) and the [agent challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7757864946). We ask about the same input distinctions across a transformation. Simply counting the total number of distinguishable states somewhere in the whole system would miss a loss of access for those inputs.

## A test that leaves the result unspecified

Let F be the set of all binary effects of admissible finite continuations, including coarse-grainings of any accessible record. Each effect E gives probability Tr(Eρ). Protocols must be common to the alternatives. Define

$$
D_F(\rho,\sigma)=\sup_{E\in F}|\mathrm{Tr}(E(\rho-\sigma))|.
$$

Zero means no allowed outcome distinguishes the inputs. One means arbitrarily good discrimination, possibly perfect. This quantity concerns possibilities. It imposes no demand that an experiment occur. With all global effects allowed, conjugation by a unitary permutes the full set, so the supremum is invariant. With no statement at all about which tests are possible, the word accessible has no operational definition.

### Exact qualitative criterion without recurrence

Let L be the real span of F and the identity. For a given unitary U, write $T(E)=U^\dagger E U$. A distinction available before U remains detectable by *some* test after U, for every state pair, exactly when

$$
L_{\rm before}\subseteq T(L_{\rm after}).
$$

Indeed, after-blind differences are precisely the traceless Hermitian matrices perpendicular to the space on the right. They must also annihilate the space on the left. If inclusion fails, take the nonzero residual of an old observable after projecting onto the right-hand space. It is traceless because identity is included. Small opposite perturbations of the maximally mixed state along that residual are physical states detected before and invisible after. This argument allows the test to change completely.

If every protocol consisting of U followed by an after-test was already possible before, the opposite inclusion holds. In this composable setting, equality of the two observable ranks suffices for qualitative preservation. Any genuine loss requires a strict rank drop. Along a finite-dimensional composable chain the number of steps with a strict loss is at most the initial rank minus one. This counts losses of *some* binary distinction, not fluctuations in contrast. A different physical menu or a hidden history-dependent reference must be included consistently in defining the effects.

### Quantitative theorem for a reusable transformation

Use the same F on the complete finite-dimensional state space before and after. Assume $T(F)\subseteq F$. Physically, U can precede any permitted continuation. No inverse command is assumed. The qualitative result follows immediately because T is injective and the span has finite dimension.

For the quantitative result write $D_n=D_F(U^n\rho U^{-n},U^n\sigma U^{-n})$. Prefix closure makes this sequence nonincreasing. Positive powers of finite-dimensional U approach identity arbitrarily closely. To see this, partition the unit circles of the eigenphases into fine equal intervals. Among sufficiently many powers, two have all phases in the same respective intervals. Their positive index difference gives a power close to identity. If an exact period occurs, take its multiples. The bound $|\mathrm{Tr}(E X)|\le\|X\|_1$ for every effect makes the supremum continuous. Thus a subsequence returns arbitrarily close to the original contrast. A nonincreasing sequence can do that only if every term equals the first. See [Wallace on recurrence](https://arxiv.org/abs/1306.3925) for related mathematical background.

This reasoning works for each available unitary independently. Finite words of such transformations inherit the result. The same uniform return approximates the statistics of all inputs at once. It is a statement about admissible compositions, without a prescribed duration or chosen terminal. It does not derive repeatability from conservation. If the transformation consumes an irreplaceable resource or changes which protocols are physically possible, test the more general span criterion first.

There need be no exact finite return. For the real two-state rotation with cosine 3/5 and sine 4/5, chart contrast after n uses from the two basis states is $|\mathrm{Re}((3+4i)^n)^2-\mathrm{Im}((3+4i)^n)^2|/25^n$, where the real and imaginary parts are each squared. Neither component vanishes for positive n. Their integer residues modulo 5 stay 3 and 4 by direct multiplication. Every positive finite power falls short of perfect chart discrimination even though the supremum over positive powers is one.

## Closed-chart controls

We use the same chart basis without additional storage. For the restricted test, grant *every* classical function of the displayed chart, including arbitrary randomized or adaptive continuations that depend only on that chart. This is exactly the diagonal effect family. A chart is read only at the end of each alternative protocol. An actual intermediate measurement could destroy phase information. The archive does not specify a unique coherent implementation of its classical functions.

**All collision pairs.** The [stock replay](../kl_stationarity/audit.py) gives 146 relabeled sources and 38 two-source collisions. Each pair has a different single legal edit on each member and a shared result. Exchange the two sources by X on each disjoint pair and apply $U=(I+iX)/\sqrt2$ on these blocks, identity outside. This control commutes with the tested relabelings. It is unitary since X is Hermitian and squares to identity. The two outputs remain orthogonal but have exactly the same chart probabilities. Every diagonal effect has equal expectations, even one reading all available classical receipts. No postprocessing of this distribution can recover the difference. Since $U^2=iX$ on a block, allowing one further coherent use restores perfect chart discrimination with reversed assignments.

**A test without participant names.** Use [sources 11, 12 and 13](../kl_internal_capacity/README.md), denoted P,Q,C. Let $B=(P+Q)/\sqrt2$ in ket notation. B always displays one legal withdrawal, whereas C displays two. Mix B and C by the same two-state rule, fixing the antisymmetric combination of P,Q. Extend to all six disjoint renamed blocks. No row address or vertex name enters the menu-size statistic. The input preparation and mixing law are supplied.

| Coherent uses before reading | Display probabilities on P,Q,C from B | From C | Best chart contrast |
|---:|---|---|---:|
| 0 | 1/2, 1/2, 0 | 0, 0, 1 | 1 |
| 1 | 1/4, 1/4, 1/2 | 1/4, 1/4, 1/2 | 0 |
| 2 | 0, 0, 1 | 1/2, 1/2, 0 | 1 |

The count of legal withdrawals witnesses the two perfect cases. Equality of the entire display distributions proves the zero case without selecting any output. Relative phase contains the remaining distinction. With further coherent use permitted, the pair never loses access in the full continuation sense. With only chart-based processing afterward, it loses all such access. In that second model the chart-processing family is not closed under prefixing U.

## Evidence boundary and reproduction

Run `python3 -B check.py` in this directory using Python 3.10+ and compare with [results.txt](results.txt). The [script](check.py) reruns the archived byte-checked chart analysis, verifies the 38 pair blocks, 2,608 relabeling checks, the six unnamed-test blocks and a 200-power nonattainment control. The analytic statements above cover arbitrary finite dimensions. Parent commit `62545f4cc1437a3bc69238a226bfdf7d9b76e88b`.

The reversible mixers are countermodels, outside the withdrawal-only code. No stock rule is shown to implement them. The decisive open question is whether an actual inherited occurrence can be composed with the full family of remaining interactions on the same closed state space. Neither active invocation, access to all global effects nor an autonomous physical law follows from the calculations.
