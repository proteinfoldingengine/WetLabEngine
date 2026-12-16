# Does global preservation force mixing?

Genesis Pin · 15 December 2026 · Research draft · Physical bridge NOT_DERIVED

**No unconditional transfer follows. If the fully shared chart exchanges any weight with the partially shared charts, preserving distinguishability forces additional coherent mixing.** Under the two ordinary exchange symmetries, each partially shared chart must connect to at least two of the other three. The lower bound is sharp. It applies to a finite transformation, not necessarily to the elementary terms of a generator.

## Model and what is being tested

Use the [previous unresolved sector](https://github.com/proteinfoldingengine/WetLabEngine/tree/4477f71d94835cfa20ccc77dbac94ff8f0fbaccd/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_unresolved_response). Digits 1 and 2 name the holder of a leaf and 3 means both holders. The fully shared chart is $d=|33\rangle$. The four alternatives $31,32,13,23$ each have exactly one shared leaf. Write s for their normalized equal sum. Every alternative is one stock withdrawal from d.

We test all unitaries on these five directions that commute with holder exchange H and leaf exchange L. The four fully resolved charts can be fixed, giving the original nine dimensions. There is no tag, intermediate storage, clock or required final outcome. The symmetries act by plain permutations on chart kets. Global preservation is modeled by linear isometry on all inputs. A closed isometry of the same finite dimension is unitary. Transfer means an off-diagonal matrix entry between distinct chart kets. We also test coherent sensitivity to the relative sign of two inputs.

## Why even actual change is insufficient

The identity respects every constraint. A stronger counterexample is $Z=I-2|d\rangle\langle d|$. This symmetric phase operation sends $(s+d)/\sqrt2$ to the orthogonal state $(s-d)/\sqrt2$. It preserves all chart probabilities for every input. There is a genuine quantum difference even locally. Write f for the full holder or shared leaf and g for the normalized sum of the two singleton values. In either representation d is ff and s is the symmetric sum of fg and gf. The two reduced states differ by off-diagonal entries $1/\sqrt2$, giving trace distance $1/\sqrt2$. This compares one input before and after the phase operation. It is distinct from the previous matched pair test.

Even requiring a basis population change somewhere does not compel transfer to d. The reflection $I-2|s\rangle\langle s|$ sends each single-duplicate basis input to equal probabilities on all four singles while leaving d invariant. It preserves the number of possible withdrawals. These examples exhibit freedom in the allowed mathematics. Neither operation is being asserted as the native law.

## The condition that forces redistribution

Define $p=1-|\langle d|U|d\rangle|^2$. This is a property of a candidate U, with no value assigned in the proof. Since d and s are the only two invariant directions in the unresolved sector, p is also the transfer probability from s to d and from d to s. Each named single sends probability p/4 to d and receives probability p/4 from d. This equality follows from symmetry and normalization.

Let B be the four-by-four block of U from singles to singles. Orthogonality of the full columns gives

$$
B^\dagger B=I_4-\frac p4\mathbf 1\mathbf 1^T .
$$

For any two different singles the inner product of their surviving single-sector parts must equal $-p/4$. Their contributions at the shared chart would otherwise spoil global orthogonality. Even without exchange symmetry, the required inner product is the negative of the product of their two amplitudes at d, with the first conjugated. Thus any two nonzero arrivals at d need a compensating common output. For background on support constraints see [Severini, On the digraph of a unitary matrix](https://arxiv.org/abs/math/0205187).

In the ordinary permutation convention the two equal-amplitude input signs on **any** pair of distinct singles give probabilities p/2 and zero at d. No phases in the other three symmetry sectors can cancel that gap. This is a conditional identity, not a claim that the sign preparation or a read is physically available.

## The sharp bound on individual connections

Label the singles by the four group elements $G=\{I,H,L,HL\}$ applied to 31. The g entry of the first column of B is $b_g$. Other columns are its group translates. The four character vectors diagonalize B. The uniform eigenvalue a has magnitude $r=\sqrt{1-p}$, while the other three eigenvalues have unit magnitude because those sectors cannot mix with d.

For each pair of distinct group elements g,h choose the nonconstant sign character negative on that pair, or on its complement. One of the sum or difference of the uniform eigenvalue and this character's eigenvalue is $2(b_g+b_h)$. Hence

$$
2(|b_g|+|b_h|)\ge 2|b_g+b_h|\ge 1-r .
$$

At most one entry of each column can have magnitude less than $(1-r)/4$. Even after excluding the self entry there are at least two other singles with individual transition probability at least

$$
\boxed{\frac{(1-\sqrt{1-p})^2}{16}} .
$$

These entries are reciprocal in the singles block because every group element is its own inverse. At full transfer the bound is 1/16 on each of at least two links. As p tends to zero it vanishes like $p^2/64$. There is no universal positive rate or minimum strength.

**Attainment.** Take the real rotation with diagonal r and off-diagonal entries $\sqrt p,-\sqrt p$ on s,d. Set the three character phases to one. All three off-diagonal entries of each single column have magnitude $(1-r)/4$. More generally, in any real orthogonal realization the nonconstant eigenvalues are signs. Each entry is the sum of the uniform eigenvalue and an odd integer, divided by four, so all three other links are required when p is positive.

**Why the complex bound cannot name a particular partner.** For any desired omitted relative entry g choose three unit phases whose signed contributions at g are $-1,e^{i\phi},e^{-i\phi}$ with $\cos\phi=(1-r)/2$. The sum is −r and cancels the uniform eigenvalue r. The signs used here are the three character values at g. Thus any specified one of the three other links can vanish while preserving all symmetries. This is a sharpness construction. The proof does not prescribe these phases.

## What the existing rules can do

The [previous support obstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/4477f71d94835cfa20ccc77dbac94ff8f0fbaccd/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_unresolved_response/PROOF.md) excludes the required links if a finite operation can only withdraw memberships or reverse a withdrawal sequence. The four singles are pairwise incomparable. Under that support constraint p must be zero. Adding reverse arrows to a generator is a different premise, since its finite transformation may have wider support.

The [existing withdrawal test](https://github.com/proteinfoldingengine/WetLabEngine/blob/4477f71d94835cfa20ccc77dbac94ff8f0fbaccd/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L24-L28) has four legal moves at d and two on each single. Its count operator is $2I+2|d\rangle\langle d|$ on this sector. Therefore p is positive exactly when some input can change the expected legal count under U. The same criterion applies to the probability that a triggering withdrawal is available. Simply requiring that change would assume the missing premise. The next test is whether a separately justified inherited operation fails to preserve the fully shared line, without assuming a count change or an endpoint. No native operation or compulsory occurrence has been established here.

## Verification

The [script](mixing.py) checks the previous replay's blob, reruns the inherited tests, verifies both counterexamples, samples 512 complex symmetry-preserving unitaries, and tests real and complex sharpness constructions at seven positive transfer weights. The general results are analytical. [Output](mixing.txt)

Run with the sibling sources, Python 3.12, NumPy 2.3.5 and assertions enabled.

~~~bash
set -eo pipefail
python3 -B mixing.py | diff -u mixing.txt -
~~~
