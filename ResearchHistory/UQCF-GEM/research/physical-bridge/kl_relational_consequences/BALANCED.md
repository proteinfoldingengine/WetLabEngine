# Can a chart reader be protected by the ordinary transition table?

Use the [isometries, exchanges and notation](INVARIANTS.md) with terminal blanks fixed. Each single duplicate splits with probability 1/2 to each legal terminal, and the double duplicate with probability 1/4 to each. These conditions fix all 81 ordinary input–output probabilities over the nine charts, including impossible outcomes. We allow complex amplitudes, a tag fixed pointwise under holder exchange and arbitrary tag dimension with the two exchange symmetries. The universal assertions range over this whole class. Necessity already follows from the three-tag witnesses.

## What a universal reader means

Let E embed the four terminal charts into the nine-dimensional input space. A terminal chart measurement effect O gives the same answer on every preparation under every candidate V exactly when the operator $V^\dagger (O\otimes I)V$ is independent of V. This tests equality of the probability for a given input as the map varies. It does not demand equal probabilities for different inputs.

For a specified old input effect A, even choosing a different chart-only reader for each V cannot evade this test. Since all terminal blanks are fixed, any successful choice must be $O=E^\dagger A E$ after restricting to terminal charts. The identity on coherent terminal inputs is important. An operation preserving only populations would not justify this argument.

## The exact answer

Write F for simultaneous holder exchange on both terminal leaves, J for that exchange on the nine inputs, and

$$
D=|A_-\rangle\langle A_-|-|B_-\rangle\langle B_-|,\qquad
A_-=(11-22)/\sqrt2,\quad B_-=(12-21)/\sqrt2 .
$$

The common terminal Hermitian operators are exactly $aI+bF+cD$ with real coefficients. Their corresponding input operators are $aI+bJ+c E D E^\dagger$. Probability effects are the combinations with spectrum in the unit interval.

**Necessity.** In the test family of [INVARIANTS.md](INVARIANTS.md) use $m=1/\sqrt2$, $n=e^{i\phi}/\sqrt2$. The expectation for a single duplicate cannot depend on the relative phase. Using all four such inputs sets each one-leaf off-diagonal entry to zero. In terminal order 11,12,21,22 write the diagonal as $a_1,\ldots,a_4$ and the two remaining upper corners as $z=O_{14}$ and $w=O_{23}$. Considering the four input matrix elements between a single duplicate and 33 gives

$$
a_1+z = a_2+w = a_3+\overline{w} = a_4+\overline{z}.
$$

For example, for 31 against 33 the term is proportional to $\overline{mn}[(a_3+\bar w)-(a_1+z)]$. The four comparisons give the four edges of a connected square. Thus z and w are real, opposite diagonals agree and the displayed space has dimension three.

**Sufficiency.** Isometry and holder covariance give I and F. The image of 33 is even under F and is killed by D. The fixed terminal blanks are orthogonal in tag to every other output. In the single-duplicate block each basis input has one same-holder and one split outcome, each with weight 1/2. Thus its D expectation vanishes. The same holds for the cross entry with its flipped partner because $DF=-D$. For inputs duplicating different leaves, the two columns share just one terminal. Their tag vectors there must be orthogonal by isometry. For the opposite-corner entry, flip the second input and use the same argument at its shared terminal. This works because holder exchange leaves the tag unchanged. It follows that D pulls back to $E D E^\dagger$.

## A sharp bit versus an unchanged expectation

The D term only sees an already-terminal part of the input. The **only nontrivial sharp yes/no tests on the full input that survive** are the two complementary holder-parity projectors $(I\pm J)/2$. To see this, the eigenvalues on the even, damaged odd and two terminal odd subspaces are $a+b,a-b,a-b+c,a-b-c$. They must all be either 0 or 1. The last two have mean $a-b$ and must therefore coincide. Hence c is zero. This statement concerns the full nine-dimensional input. Smaller restricted codes can protect other distinctions. A binary test can also be unsharp, in which case the D term can matter.

In particular, neither balanced populations nor arbitrary storage ensures that a nonconstant binary label diagonal in the ordinary chart basis survives for all inputs. If the auxiliary can carry the holder sign, even the parity bit can relocate to the joint system. See the [fixed five-tag permutation control](INVARIANTS.md) and the [real-amplitude subclass](REAL.md).

[Calculation](invariants.py) · [Ranks and symmetry controls](invariants.txt)
