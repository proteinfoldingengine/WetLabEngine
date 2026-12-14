# A necessary pointer-dependent mixing inside the spare carrier level

14 December 2026. Conditional theorem and witness replay. Independent review pending.

## Statement

Under the [fixed pairwise guarded writer contract](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7712305120), every exact solution needs an off-diagonal matrix element inside the spare level that differs between at least two pointer sectors. The basis is fixed by the record lines receiving amplitude from the carrier plane, not by an arbitrary labelling. In the one-sided case the other line is the orthogonal complement. This is a requirement on an assumed exact generator. It does not select that generator, establish its presence in the inherited implementation, or force an interaction to start.

## Reduction and rank cases

Use dimensionless generators in turns, propagator exp(−2πi H). Shift away the stationary nonfailure scalar. By the linked reduction, continuous stationarity removes any genuine pointer-carrier term. The two independent guarded writer rows span the record plane times z. The target images for distinct pointers have carrier overlap different from one, so energy conservation kills pointer mixing. In the (+,−,u) carrier basis the first two moments force H(+,-)=0 and L+†L−=0, where L± map into u. Specifically, the off-diagonal carrier block C of each moment on the plane obeys (exp(2iθ)−1)C + adjoint = 0 for both nonzero angles. For moment one C is common to the pointers, and for moment two it becomes L+†L−. The two coefficients are real-linearly independent. Each diagonal record block has the form A_j+B_i with the same pointer drive B_i for all three carrier levels.

Zero spare coupling fails the two-block determinant test. A single rank-two route fails the [four versus two determinant test](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7712963442). Thus one or two rank-one routes remain. Name the coupled sign plus, reversing both angle signs if needed. Choose orthonormal receiving lines e1,e2 with plus entering e1 and minus, when present, entering e2. Write m_i for entry (1,2) of the spare block. Set t_i=θ_i/(2π) with the stated possible overall sign change.

## Why the three spare blocks cannot all preserve the lines

Suppose m_i=0 for all i. Each sign then lies in its own reducing block. Projecting the target equation for r tensor z onto each block forces the propagator to be the required scalar on its entire two-dimensional sign plane. Commutation with the generator carries this scalar to its attached spare line when present. Thus the plus block of dimension 3 has spectrum in integers+t_i, and the minus block of dimension 2 or 3 in integers−t_i.

Let a_i,b_i be the diagonal entries of B_i−B_idle in the receiving basis. This difference is diagonal because all m_i vanish. Taking trace differences modulo integers gives

    2a_i+b_i = 3t_i mod 1,
    a_i+b_i = −2t_i mod 1   (one route)
    a_i+2b_i = −3t_i mod 1  (two routes).

Hence d_i=a_i−b_i equals 12t_i or 6t_i respectively modulo one. In particular d_z is nonzero rational since t_z=±1/8. But d_x is transcendental. Indeed exp(2πi t_x)=(1 ± i√2)/√3 is algebraic and cannot be a root of unity, since the square of its sum with its inverse, i.e. (2/√3)^2=4/3, is not an algebraic integer. Therefore t_x is irrational. If algebraic, the value exp(iπ·2t_x) of (−1)^(2t_x) would be transcendental by [Gelfond–Schneider, Niven, Theorem 10.1](https://doi.org/10.5948/9781614440116.011), a contradiction.

Now center the plus block by subtracting one third of its trace times identity. Its centered form is M+d_i D with M the centered idle block and D=diag(1,−2,1)/3 in order (+e1,+e2,u e1). Its squared trace norm tr((M+d_i D)^2) is rational for every i because all centered eigenvalues are rational. Expansion gives a constant rational term, a linear coefficient 2 tr(MD), and quadratic coefficient 2/3. The z equation makes the linear coefficient rational. The x equation would then make d_x algebraic. Contradiction.

## Why a common nonzero mixing also fails

For one route, nonzero m in every sector makes the entire four-dimensional plus/spare block return as a scalar by repeated commutation. Its trace minus twice the minus-block trace is independent of pointer but congruent to 8t_i modulo one, impossible for idle versus x.

For two routes, if m_i is common then the (+,−) block of H_i cubed is the common matrix L+†(A_u+B_i)L−. It is nonzero for common nonzero m, even if the two source rays coincide. The same two-angle moment test forces it to vanish. This proves the statement. In particular the differences must come from the pointer-record pair term. The theorem does not require the bare couplings to be switched in sequence.

## Actual action in the two supplied witnesses

Run python relay.py alongside the pinned [verification files](https://github.com/proteinfoldingengine/WetLabEngine/tree/5913a6d8e8b658fc1ae565def0ccee29ea752e8b/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_pairwise_receiver_paths). In this section use radians G=2πH, J embedding the record plane with carrier z. For the z pointer only, let b=G[u3,u0] and L=G[u0,+]. The isolated u3 line starts empty. Its amplitude under exp(−iqG)J is −q² b L/(2√2)+O(q³). No switched operation is inserted. For V obtained by deleting only this edge and its adjoint, the first three compressed moments agree. The fourth differs by

    J†(G⁴−V⁴)J = |b|² L†L/2.

This follows by taking the Gram matrix of G²J. The added u3 component is orthogonal to V²J. The intermediate excursion thus feeds back into the original plane. The isolated deletion is a diagnostic outside the pairwise constraint. A second control removes the whole off-diagonal z pointer drive across all carrier levels and stays pairwise. The phase-only diagnostic is a change of basis on the isolated line, also not a claim about allowed pairwise perturbations.

For logical x, pointer z, at q=1/4 the u3 probabilities are 0.031642 and 0.032449. Both fall below 1e−28 at completion. Isolated deletion gives amplitude operator errors 0.68242 and 0.72828. Whole pair deletion gives 1.84418 and 1.87866. These are norms, not probabilities. See relay.txt. The quarter point is a diagnostic sample. The moment calculation requires no intermediate interrogation.

The two [classical record](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7715334927) and [stock effect](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7716119192) arguments concern a different operation. Here the record participates coherently in an already supplied Hamiltonian. No additional receiver, invocation, persistent copy, clock or native launch has been demonstrated.
