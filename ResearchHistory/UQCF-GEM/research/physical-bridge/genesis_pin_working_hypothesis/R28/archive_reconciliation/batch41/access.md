# When can the mean of two pure preparations distinguish them?

**Scope correction to the [October refinement note, control K10](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/covariant_refinement_boundary/RESULT.md).** The note allows a retained matrix algebra with multiplicity. The swap argument in K10 uses the full matrix algebra. It needs that restriction or an appropriate symmetry of the retained description. The examples and continuous family below are deductions during the December recovery. No priority claim is made.

## Which test is being built?

Take an equally weighted pair of density matrices. Fix their mean $M=(\rho_0+\rho_1)/2$ and a retained unital matrix algebra $A$. Following Proposition 3, form the trace-preserving conditional expectation $E_A(M)$ and retain those elements of $A$ commuting with it. Measure the minimal central projections of that subalgebra. In a single matrix factor these are exactly the spectral projections of $E_A(M)$. The total variation distance of the outcome laws is half their absolute difference summed over all atoms. Call this distance TV. A test is blind to this pair when TV is zero.

For $A=B(H)$ any two pure states admit a unitary exchanging their projectors. Align the vector phases and exchange their rays on the span, extending by the identity. Identical projectors are trivial. This unitary preserves the mean and hence each of its spectral projections, even in a degenerate eigenspace. The two probability laws agree. More generally, any exchanging symmetry that fixes each measured atom suffices. A full-space swap need not preserve the retained algebra. Even a symmetry permuting atoms need not fix their labels.

## A two-qubit counterexample

Use the orthogonal pure vectors $|00\rangle$ and $(|01\rangle+|10\rangle)/\sqrt2$. Set $A=M_2\otimes I_2$ with scalar old center. The restricted density matrices on the first qubit are $\mathrm{diag}(1,0)$ and $I_2/2$. The conditional expectation is $E_A(M)=\mathrm{diag}(3/4,1/4)\otimes I_2/2$. Its two centralizer atoms are the first-qubit basis projections tensored with the identity. Their laws are $(1,0)$ and $(1/2,1/2)$, so **TV is 1/2**. The full-space mean reader gives zero.

The difference comes from constructing a different test after restriction. The original full states are perfectly distinguishable if one is free to choose any measurement. There is no increase in optimal distinguishability under restriction. K10 remains valid for the full matrix example and fails as an unrestricted claim about globally pure pairs. Proposition 3 predicts this counterexample. The full inner-symmetry obstruction without a reference is unaffected.

## A fixed reference with a continuous range of answers

On a qubit and a three-level factor, let $A=M_2\otimes I_3$. Choose

$$
u=|00\rangle,\qquad v=(\sqrt{2}|01\rangle+|10\rangle+|12\rangle)/2.
$$

For each real $0\leq\theta\leq\pi/4$ compare the two pure preparations with vectors

$$
x=\cos\theta\,u+\sin\theta\,v,\qquad
y=-\sin\theta\,u+\cos\theta\,v.
$$

They are orthogonal and their global mean is half the projector onto the **same** two-dimensional span. The restricted mean stays $\mathrm{diag}(3/4,1/4)$, so the same two atoms are read throughout. Write $X,Z$ for the Pauli matrices. Tracing out the three-level factor sends $uu^*-vv^*$ to $Z/2$ and $uv^*+vu^*$ to $X/2$, since only the shared second index 0 contributes to the cross term. Thus

$$
\mathrm{Tr}_2(xx^*-yy^*)=\tfrac12(\cos(2\theta)Z+\sin(2\theta)X).
$$

Its square is $I_2/4$. The restricted trace distance stays **1/2** and the global trace distance stays **1**. The central reader sees only the diagonal. Its first-outcome probabilities are $3/4\pm\cos(2\theta)/4$. Hence

$$
\mathrm{TV}=|\cos(2\theta)|/2.
$$

| Angle | First law | Second law | Central TV |
| --- | --- | --- | --- |
| 0° | (1, 0) | (1/2, 1/2) | 1/2 |
| 30° | (7/8, 1/8) | (5/8, 3/8) | 1/4 |
| 45° | (3/4, 1/4) | (3/4, 1/4) | 0 |

The two endpoints already falsify any prediction from the global mean and the two optimal distances alone. The family fills the interval between them. The 45° case still has a nonzero off-diagonal distinction. Each angle specifies a different preparation pair. This comparison supplies no dynamics, accessible apparatus, selection of a reference, or reason for an event to occur.

## Exact boundary for a retained qubit

For any two restricted qubit states $s_0,s_1$, put $m=(s_0+s_1)/2$ and let $g$ be its spectral gap. When $g>0$, the upper spectral projector is $(m-\lambda_- I)/g$. The difference of its two probabilities is $\mathrm{tr}(m(s_0-s_1))/g$. The cross terms cancel under trace. Therefore

$$
\mathrm{TV}=|\mathrm{tr}(s_0^2)-\mathrm{tr}(s_1^2)|/(2g).
$$

For $g=0$ the spectral test has one outcome and the two states have equal purity because $s_1=I-s_0$. Thus in this qubit setting blindness is equivalent to **equal restricted purities**. Global purity alone does not decide it. This argument uses the two eigenvalues of a qubit.

## What the October correction already established

In the [center-access example C6](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/center_access_growth/RESULT.md), two distributions $(1/2,0,1/2,0)$ and $(0,3/4,0,1/4)$ give TV 1/4 when outcomes are grouped in adjacent pairs. Full resolution gives 1. Repeating the old grouping still gives 1/4. This time the preparations are fixed and the reader changes.

On a common nested chain with center retention, every old outcome is a union of children. The trace-preserving expectation fixes probabilities of retained projections by trace duality. Within an old outcome let $P$ and $N$ be the total positive and absolute negative signed child differences. Resolving it increases TV by $(P+N-|P-N|)/2=\min(P,N)$. Strict gain occurs exactly when at least one old outcome contains both signs. A finer partition alone does not guarantee gain.

The [replay](centers41.py) checks C1–C6 and all 35 four-outcome quarter-grid laws in ordered pairs, across 15 set partitions and 60 nested pairs including equality. Of 55,125 comparisons with a proper refinement, 31,360 gain contrast and 23,765 do not. These finite counts check the implementation. The identity above supplies the general argument.
