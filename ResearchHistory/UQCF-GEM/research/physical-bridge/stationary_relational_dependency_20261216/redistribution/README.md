# Where do the internal equalities go?

UQCF-GEM • Revision 26 follow-up • Exploratory mathematics, independent assessment pending

[Prior transformations](../persistence/README.md) · [Check](check.py) · [Results](results.txt)

**Result.** Unitarity on the same finite space preserves the dimension of all operator relations on the occupied support. In both earlier 33-site examples, 31 independent relations disappear from the single-lowering space and exactly 31 require combining lowerings with occupancy conditions. The second conclusion depends on the available operator family. Neither counting argument establishes a physical comparison or an occurrence.

## 1. A destination-free statement

Assume preservation of all global quantum distinctions by a unitary U on the same D-dimensional Hilbert space. For an operator space S count relations by

$$K_\rho(S)=\{E\in S:E\sqrt{\rho}=0\}.$$

Equality of two actions means their difference belongs to K. For all operators M, this kernel consists of matrices annihilating the occupied support. If its rank is r (the rank of the density), r columns must vanish in a support-adapted basis, hence

$$\dim K_\rho(M)=D(D-r),\qquad K_{U\rho U^\dagger}(M)=U K_\rho(M)U^\dagger.$$

For any fixed linear comparison space S the dimension of the image of K in M/S is the full dimension minus the dimension in S. Losing k dimensions inside S therefore increases this quotient count by k. This needs no choice of destination or pairing of old and new records. It is a rank identity. The count includes trivial consequences of unoccupied dimensions. It supplies neither a preferred basis of relations nor evidence of their use. A particular equation can be tracked by conjugation if U is known.

The assertion concerns a complete operator algebra. For a restricted span T containing S the same argument requires that the kernel dimension on T be constant. Unitarity need not preserve this for arbitrary T. Preserving just the distinguishability of a selected list of states is also weaker than the global unitary premise.

## 2. A stronger test using the existing operators

Retain the prior independent full-rank mixture on four rays (vacuum, left only, right only, both). Write F for the original 33 lowerings, including the right phase multiplier in the matched control. Choose the entire next family of comparisons without choosing partners or a particular cross-group output. Let S span all Fᵢ and T span all Fᵢ Nⱼ with i different from j. Each N is the existing bit occupation. These are algebraic products. There is no query, readout or extra storage. In the matched model a dressed right lowering already depends on the left group, so two named factors need not be two physically local operations.

The 33 and 1,056 operators are linearly independent on the full bit space. Test first on singleton strings then on double strings to isolate coefficients. Use stacked images on the four rays as a linear map. This is equivalent to testing the kernel on the density because all four weights are positive.

| Independent relation count | Before | After either prior transformation |
|---|---:|---:|
| S alone | 31 | 0 |
| T alone | 1,023 | 1,023 |
| S + T | 1,054 | 1,054 |
| Requiring both families | 0 | 31 |

The last row is the dimension of $K(S+T)/(K(S)\oplus K(T))$. The distinction is important. There are no additional independent relations in T alone.

**Why it works.** Both prior unitaries are diagonal. On the transformed double ray each nonzero Fᵢ Nⱼ leaves precisely the singly occupied string j with nonzero amplitude. Every j is reached. All such products vanish on the other three rays. Their image has dimension 33. Modulo this image, the singles contribute only two directions, the vacuum outputs from the two different singleton rays. Thus combined rank is 35 throughout. The [prior rank proof](../persistence/README.md) gives single ranks 2 and 33. Subtracting proves the table. The rank-35 argument works for arbitrary diagonal phases on these four rays.

**Recovering equations without applying an inverse.** For two positions i,k in one group divide their respective lowerings by their nonzero amplitudes on that group's singleton ray. Their difference E now vanishes there. On the double ray write its output as a sum of singleton amplitudes $d_j$. For each nonzero component the operator Fᵢ Nⱼ produces amplitude $c_{ij}\ne0$ there. Then

$$E-\sum_{j:d_j\ne0}(d_j/c_{ij})F_iN_j$$

annihilates the full occupied support. The coefficients can be read mathematically from the final support alone. A basis-independent implementation can instead solve the linear kernel equations directly. These are alternative descriptions of one state. All 256 same-group pairs admit a correction. No cross pair does, since the two singleton inputs are independent. Taking differences along the original two paths gives 31 independent projections on S. This neither identifies a unique destination nor requires that any physical system knows the coefficients.

## 3. Why no fixed small combination size is guaranteed

Use a different rank family on n ordinary binary sites. Begin with the uniform density on strings satisfying bit 1 = bit 2. The reversible permutation that flips bit 1 by the parity of bits 3 through n takes this support to the even-parity strings. This is an involution, with no added sites. Initially Z₁ − Z₂ annihilates the support.

Allow all linear combinations of Pauli strings of weight at most k. The even-parity support projector is $(I+Z^{\otimes n})/2$. Multiplication on the right pairs each Pauli string P with $PZ^{\otimes n}$, ignoring a scalar phase. Images from different pairs are orthogonal by the trace inner product. A nonzero kernel needs both members of some pair. Their weights sum to at least n, since at each position at least one is nonidentity. Complementary strings of Z operators splitting the positions as evenly as possible attain the bound. Thus the first nonzero relation occurs at $\lceil n/2\rceil$. At 33 sites that means 17. This example changes the input rank and the occupation distribution relative to section 2. It rules out a universal small-size guarantee from reversibility alone.

## 4. Reproduction

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` with Python 3.10+ and the standard library. The script hash-checks [the prior script](../persistence/check.py), which verifies [the original enumerator](../boundary/check.py). As in the prior audit, exact modular minors certify rank lower bounds and the proofs give the upper bounds. The program checks all 528 candidate pairs in each of four configurations and verifies the parity construction directly through nine sites. The 33-site parity statement follows analytically. No physical law, time evolution, empirical result or external endorsement is claimed.
