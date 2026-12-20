# Determination and membership of the two parts of a distinction

F16 / Q02–Q03 · 20 December 2026 Phoenix · Analytical deduction and exact controls · Independent review pending

## What is fixed by a difference?

Work with a finite family of density matrices on its joint support. Let S be their real linear span. Mixtures lie in S. The full space of matrices on that support is generally larger. A Hermitian contrast D already has a representation D=P−Q by positive matrices in S when it is a state difference. Its endpoints provide one. Adding a common positive term preserves the difference. This alone singles out no decomposition.

Here is a way to recover the usual parts without specifying any basis or minimization. Require a pair determined by D alone to be unchanged under every unitary fixing D. Also require that there is no nonzero positive K with K ≤ P and K ≤ Q. The first condition makes P and Q scalar on each eigenspace of D, with zero off-diagonal blocks, by independent phase and unitary changes within each eigenspace. The second excludes two positive scalars on the same block. Subtraction then determines both scalars uniquely, including on the kernel. These are exactly the standard orthogonal positive and negative parts, as in [Watrous, The Theory of Quantum Information, Chapter 1](https://johnwatrous.com/wp-content/uploads/TQI.pdf). This uses symmetry of a rule depending only on D and an explicit irreducibility requirement. The existence of the original states alone does not demand either rule.

## Why no common positive term is insufficient

Take R=diag(1,0) and S₀ the two by two all-ones matrix divided by two. The two pure states have different one-dimensional ranges. A positive K below both has support in their intersection and hence vanishes. Nevertheless Tr(RS₀)=1/2. For D=R−S₀, D²=I/2. The canonical pair is (I/√2 ± D)/2. Neither belongs to span{R,S₀}, since adding them gives I/√2 and I is outside that span. If either belonged, their difference would put both inside. This is a two-state, two-dimensional example, minimal for a nonzero state difference.

Even including identity in the span does not suffice. Take I/3, (I+A/2)/3, (I+B/2)/3 where A=diag(1,0,−1) and B has ones on the two adjacent off-diagonals of a three by three matrix and zeros elsewhere. All three states are strictly positive. The positive part of the second minus first is diag(1,0,0)/6, outside the span. Diagonal entries of every span element form an arithmetic progression. Any matrix commuting with all states must be diagonal by A and scalar by B. Thus a nontrivial commuting direction is not guaranteed either.

## The single missing direction in both Section 4.15 families

Use [#425](../identity-order/identity_order.md) with p=3/4, q=1/4 and T either I or the displayed deformation M. Write Z=diag(I₂,−I₂). The four independent states span a space S containing I₄ and all members have equal traces in the two blocks. Hence Z is outside S and orthogonal to it in the trace inner product.

Every nonzero trace-zero D in S has blocks pσ(d)/4 and −qσ(Td)/4 for a nonzero real vector d. Because each Pauli block squares to a scalar identity, put a=p‖d‖/4 and b=q‖Td‖/4. Then a>b since ‖T‖ ≤ 2/√3. The two canonical parts are

D₊ = (a+b)I₄/4 + (a−b)Z/4 + D/2,

D₋ = (a+b)I₄/4 + (a−b)Z/4 − D/2.

Thus adjoining either part of any single nonzero contrast gives precisely S + ℝZ. This five-dimensional span contains both parts of every original contrast, including all six pair differences. It is the smallest linear extension containing them. No claim of closure under taking parts of new contrasts is needed.

The direction is identifiable directly from the original matrices. Solve [X,ρᵢ]=0 for every i and Tr X=0 with X Hermitian. Each diagonal block must commute with three independent Pauli directions since T is invertible, hence is scalar. An off-diagonal intertwiner must vanish because a and b are unequal and the spectra of the two contrast blocks are disjoint. The solution space is exactly ℝZ. Its orientation and magnitude need not be chosen. The operator Z itself has both signs and is not a density matrix.

Consequently the two lists cannot have an order and trace preserving bijection between these enlarged spans extending the original correspondence. By Section 4.15 such a bijection would force every original trace distance to agree, contrary to the exact example. Identifying this extra direction is not a physical event or a requirement to include it. The conclusion is specific to these families. The qutrit control explains why the commuting-direction method alone cannot generalize.

Run python contrast_parts.py with assertions enabled and SymPy. The script checks both counterexamples and all 24 individual membership tests in the two four-state families. The proof extends the result to the continuum of nonzero trace-zero elements in their original spans. No priority claim.
