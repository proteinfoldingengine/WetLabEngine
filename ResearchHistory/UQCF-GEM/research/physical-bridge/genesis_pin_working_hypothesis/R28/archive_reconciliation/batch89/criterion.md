# A test in any finite dimension

Assume a specified set of pairs on one finite-dimensional space. Every tested difference D = ρ − σ is invertible. Allow any completely positive trace-preserving map E on the same space with E² = E. Require preservation of each tested trace distance.

**Identity is the only such map exactly when no proper nonzero orthogonal projection commutes with all positive spectral projections P(D).** This is a statement about possible maps. The projections are mathematical witnesses computable from the states. The proof prescribes no actual measurement.

1. Over all effects 0 ≤ F ≤ I, Tr(FD) is maximized uniquely by P(D). In an eigenbasis the maximizing diagonal must be one on positive eigenvalues and zero on negative ones. Positivity of F and I − F then kills all off-diagonal entries. The maximum equals half the trace norm because D is traceless.
2. Take an optimal effect G for E(D). Distance equality makes E*(G) optimal for D by trace duality. Uniqueness gives E*(G) = P(D). Idempotence implies E*(P(D)) = P(D).
3. Write E*(A) = V†(A ⊗ I)V for an isometry V. Each fixed projection P gives (P ⊗ I)V = VP by squaring the norm of the difference. Thus every Kraus operator commutes with each P. If a Kraus operator were nonscalar, its real or imaginary Hermitian part would be nonscalar and provide a common nontrivial spectral projection. Hence every Kraus operator is scalar and E is identity.
4. Conversely, a common proper nonzero projection Q permits E(A) = QAQ + (I − Q)A(I − Q). This idempotent channel deletes cross-block coherence. It fixes each optimal effect, so the original distance remains attainable. No larger distance is possible because every output effect pulls back to an input effect.

**Boundary.** With singular differences, choosing one optimal projection for each pair still proves the converse if they share a block. The uniqueness step can fail. The quarter-grid counterexample includes a singular difference. No claim of necessity for singular pairs is made.

**Exact three-level test.** Compare I/3 separately with three pure states on the rays (1,0,0), (1,1,0), (0,1,1), normalized. Each difference pure minus I/3 has spectrum (2/3,−1/3,−1/3). Its optimal projection is the corresponding ray. A commuting projection must place each ray wholly inside or outside its range. Nonorthogonal neighbors must go together and the three rays span the space. Thus identity is forced. Replace the last ray with (0,0,1) and the third coordinate splits off, allowing dephasing across that split. The replay checks the spectra through the projector identities and computes the dimension of the simultaneous commutant by rational elimination.

This gives a conditional identity criterion. Removing the channel premise still leaves the original static configuration consistent.
