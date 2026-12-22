# Two limits identified in the independent challenge

These are coordinator reconstructions of the two checks reported by the reviewer. The exact [script](controls.py) supplies explicit vectors for the first check. The reviewer's separate 73 calculations are self-reported.

## Equal purity can fail as a test in dimension three

Use the first three-level factor as the retained one. Two orthogonal pure vectors are

$$
x=\sqrt{2/3}|00\rangle+(|11\rangle+|22\rangle)/\sqrt6,\qquad
y=(|01\rangle+|12\rangle)/\sqrt2.
$$

Their reduced states are diagonal, with probabilities $(2/3,1/6,1/6)$ and $(1/2,1/2,0)$. Both purities are 1/2. The average has distinct eigenvalues $7/12,1/3,1/12$, so measuring its spectral projections reads these distributions and gives TV 1/3. The qubit argument uses a single projector and its complement. Three separate outcomes can have zero total difference and zero first moment of that difference while still differing individually.

## A strict refinement without a gain

For $(1/2,1/4,1/4,0)$ and $(0,0,1/2,1/2)$, grouping adjacent pairs gives $(3/4,1/4)$ and $(0,1)$. The fine and coarse contrasts are both 3/4. There is no cancellation within either group.

## Qualifications on the review

The phrase “only works when A = B(H)” in the reply is sufficient for the unrestricted argument but too strong as a necessity. The [proof](access.md) requires only an exchanging symmetry fixing the measured projections individually. A restricted algebra can still be blind. For example, the 45° case has equal laws with nontrivial multiplicity. The 55,125 comparisons count 45 proper refinements applied to 1,225 ordered pairs of laws. The producer output matches the historical certificate, and the separate checker output matches the historical verification record.
