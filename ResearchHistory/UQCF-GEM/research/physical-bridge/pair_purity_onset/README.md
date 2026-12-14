# Does the guarded response begin as a fixed pairwise evolution?

The [scheduled three-contact construction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7705150112) gives the target writer-domain amplitudes. The [fixed-generator investigations](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7713738687) test the endpoint under additional guard and rank hypotheses. Here the question concerns *onset*. Compare independent old-pointer basis preparations with the same carrier input x to the unchanged coherent stopped writer. This is a legal full-domain probe. We do not identify it with the mixed opening_focus history or assert an observed lab signal.

## Pointer-independent initial purity rate for pairwise driving

Initially the state is |i><i| on old pointer O times an identical emitted state rho_RC on new record R and carrier C. The record and carrier may already be entangled. Let H = H_RC + H_OR + H_OC be any fixed Hermitian sum, including single-system terms. Use units with hbar=1. No continuous guard, restriction on pointer mixing, invariance of a carrier plane, or constraint on off-code action is imposed. The reduced carrier purity is p_i=Tr(rho_C^2). H_OR contributes nothing to the first derivative of rho_C. H_OC contributes -i[<i|H_OC|i>,rho_C] at that instant, and this commutator contributes zero to 2Tr(rho_C dot(rho_C)). H_RC can change purity immediately, but its contribution is identical in every pointer preparation. Therefore dot(p_i)(0) is the same for all i. The claim is about the difference of rates; the individual rates can be nonzero.

## The direct target path violates that rate identity

The x input emits branches 1,3,4 with weights 1/2,1/4,1/4 and carrier rays y=(z+x)/sqrt(2), z, x, respectively. On this probe only branch 3 undergoes the target correction. Interpolate the original sector endpoint by a constant angular velocity: c_i(s)=cos(s theta_i) z + sin(s theta_i) x for s in [0,1]. The carrier marginal is

    rho_i(s) = |y><y|/2 + |x><x|/4 + |c_i(s)><c_i(s)|/4.

Initially p_i=5/8 and dp_i/ds=theta_i/4. The native calibrated endpoint angles are -pi/4, -atan(sqrt(2)), and zero in the old-pointer sectors z,x,u. In particular the initial z-minus-u slope is -pi/16. No fixed pairwise H from the product pointer preparation can reproduce this interpolated handoff even to first order with a common nonzero initial rotation speed. This remains true when H can use the spare carrier level and can disturb nonfailure sectors in transit. Other paths to the endpoint, delayed rotation and initial old-pointer correlations are separate cases.

## Finite-duration consequence

For fixed H with half spectral width h=min_c ||H-cI||, two copies evolve under a sum of generators of norm at most 2h after shifting. The purity is the expectation of the swap of the two carrier copies, an operator of norm one. The nested commutator therefore bounds each second derivative by 16h². Since the z/u difference and its first derivative start at zero, its magnitude at time t is at most 16h²t². The required endpoint difference equals 1/16 (9/16 versus 5/8), so any such route must have h t >= 1/16. This coarse necessary bound is not an optimal running time or a physical timescale. It leaves open whether a fixed pairwise H reaches that endpoint at all.

## Evidence and next test

The replay imports the original stopped legs and coupling, compares the exact marginal formulas with the coherent writer target, and checks the derivative identity on six complex pair-local generators. Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/pair_purity_onset/check.py` from the branch root. The identity follows analytically for arbitrary such generators. The numeric checks are author-run, pending independent review. The next diagnostic is the quadratic difference for specific inherited pair couplings: which existing contact first changes the record–carrier relationship so that a subsequent contact can generate the required pointer dependence? The interpolation and generator clock in this test are supplied benchmarks, not a derivation of contact or time.
