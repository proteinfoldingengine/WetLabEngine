# Minimal coherent pointer of the weak quantum event: exact extension boundary and sufficient relational read

2026-12-12 | GPT exploratory analytical and local computational research | parent PR335. Native physical bridge NOT_DERIVED. Scope frozen at 69cb5d1d1b828b7d9b87f5499bf48afeb4f175ef; the analytical predictions were already derived before freeze and are disclosed there. Credit PR324/328/331/333/334/335, and PR225's archived MINIMAL_RECORD_DILATION and WRITER_PHASE_GAUGE_AND_CORRELATION_FUEL. Standard instrument-dilation mathematics is not claimed as novel. This is not a numbered stage closure.

## 1. Exact selected-operation extension cannot create new input-dependent correlations

Let the carrier CP branch for a declared actual event R be exactly C_R(X)=K_R X K_R^dagger on ALL input matrices. Let any CP extension J_R have output carrier and record E and Tr_E J_R=C_R. This is equality of subnormalized CP maps, not merely agreement for one normalized fixture. The reduced Choi matrix is rank one, |K_R>><<K_R|. Positivity of the joint Choi matrix implies its support is confined to span(|K_R>>) tensor E: every vector orthogonal to |K_R>> has zero expectation after tracing E, so positivity annihilates that entire subspace, including off-diagonal blocks. Therefore the joint Choi is |K_R>><<K_R| tensor tau_R with tau_R>=0, Tr tau_R=1. Equivalently

    J_R(X) = K_R X K_R^dagger tensor tau_R.

After conditioning on R the carrier and newly produced record factor, and tau_R cannot depend on the incoming state or its conditional likelihood z. This does not exclude correlations before selection, correlations with an already correlated input subsystem, record state depending on R, or a changed/coarsened CP map. The last possibility is not silently allowed in an exact weak-branch claim. The proof is the standard rank-one Choi support argument applied to this task. A physical exact scalar writer does not follow from the mathematical likelihood returned by stock branch_update.

## 2. The unread weak instrument determines a minimal dilation class

The original stock weak_ray.py has K_R=b I+c R, b=sqrt(1-eta), c=sqrt(1+(d-1)eta)-b, with R a rank-one ray, d>=2, eta>0. All effects are relative to normalized Haar ray measure. Choose any Hermitian Hilbert-Schmidt orthonormal basis F_0=I/sqrt(d), F_j traceless (j=1..d^2-1). With vectorized operators, the unread channel Choi matrix is the Haar average of |K_R>><<K_R|. The first two Haar moments give

    lambda_0=(d b+c)^2/d
    lambda_1=c^2/[d(d+1)]       (multiplicity d^2-1).

Indeed the coefficient along F0 is constant (db+c)/sqrt(d); the traceless mean is zero and the second moments of Tr(F_j R) are delta_jk/[d(d+1)]. All eigenvalues are positive at eta>0. The Choi rank, and hence minimal pure-isometry environment dimension, is d^2. This is a dimension of a mathematical minimal dilation, not a derived physical environment or minimum mixed apparatus. At eta=0 the rank is 1.

Set L_0=sqrt(lambda_0)F_0, L_j=sqrt(lambda_1)F_j. The stock record_dilation.isometry_from_kraus stacks this derived Kraus family into V. The actual array convention is environment-first. It is an isometry since the unread instrument is TP. Its coherent pointer dimension is d^2. Define

    v_R=(1, sqrt(d(d+1)) Tr(F_1 R), ..., sqrt(d(d+1)) Tr(F_{d^2-1} R))
    phi_R=v_R/d.

The traces are real in the chosen Hermitian basis. The same Haar moments imply integral |v_R><v_R|=I and ||v_R||=d. The continuum POVM density E_R=|v_R><v_R| is thus normalized. Contraction of V by <v_R| is exactly K_R. For this fixed minimal V the POVM implementing the specified instrument is fixed by minimal Stinespring uniqueness (up to common environment gauge). Its post-measurement operation is not fixed. Choose the new, explicitly SUPPLIED Lueders density amplitude sqrt(E_R)=d|phi_R><phi_R|. It yields the exact joint selected branch

    (sqrt(E_R) tensor I) V X V^dagger (sqrt(E_R) tensor I)
      = |phi_R><phi_R| tensor K_R X K_R^dagger.

This produces an event-dependent reference in the same mathematical dilation, rather than assuming an independently prepared copy of R. It is not a native occurrence writer: the enlarged environment, POVM, selected outcome and Lueders implementation are not inherited as an executed original composition. Other environment measurement implementations could erase/change the output pointer and keep the exact carrier branch. Gauge transformations must carry the read along with the writer; this is not evidence for an externally preferred phase frame.

## 3. Exact reference geometry and one reduced-factor resource

For any pair R,Q,

    <phi_R|phi_Q> = ((d+1)Tr(RQ)-1)/d.

The token is generally nonorthogonal; exact ray decoding does not follow. In the operator-space identification of the d^2-dimensional environment with H tensor conjugate(H), its normalized matrix representative is

    M_R = [(1-sqrt(d+1)) I/sqrt(d) + sqrt(d(d+1)) R]/d.

Under simultaneous conjugation R->U R U^dagger, M_R->U M_R U^dagger. The first-factor density omega_R=M_R M_R^dagger is

    omega_R=(1-s_d)I/d+s_d R
    s_d=[(d+1)(d-2)+2sqrt(d+1)]/d^2.

The degree s_d is independent of strictly positive eta for this choice of normalized minimal-dilation token; the rank-one limit at eta=0 changes the representation, not a derived discontinuous physical resource. The operator-space split, access to one factor and its coupling to the carrier are supplied in this diagnostic.

Apply PR335's fixed symmetric/antisymmetric-sector binary measurement to omega_R tensor sigma. This reproduces the inherited next-overlap tail t>1/d iff eta<=s_d d/(d+1) in the declared universal reduced-factor product resource. For the complete next relative-overlap marginal, the same route is feasible iff eta<=s_d/(d+1). These are not optimality claims on arbitrary joint effects using the full coherent pointer. Specifically, the formal mixed-token effect may be negative outside those ranges; it is not a physical reader there. This result concerns reproduced marginal statistics, not actual next quantum event, instrument poststate, or action activation.

In d=3, s_d=8/9. The binary route admits eta<=2/3, including the focus eta=1/2, while the full relative law through this one reduced factor admits eta<=2/9. For eta=1/2 the sector-conditioned tail probabilities are exactly 11/18 and 1/9. This uses no exact numerical z, supplied pure ray copy or separate selected coordinate orientation as input to the diagnostic read.

## 4. Original-source convergence test

From I/3, run the original selected weak histories 001 and 010 at eta=1/2. Their final carrier is identically diag(16,4,1)/21, total density 7/8, last conditional density 7/12 vs 7/6. On the actual pre-last states, use the stock stack writer with the derived Kraus family and the new environmental measurement for the respective last ray. It returns exactly the original branch carrier, and the respective pure pointer. The same fixed reduced-factor relational read, in both identity and complex transported frames, gives

    001: 26/63 = 0.412698...
    010: 34/63 = 0.539682...
    gap: 8/63 = 0.126984...

A common later stock ray on the carrier alone gives identical output states and density. The positive difference is in the new joint diagnostic with the event-dependent reference, not a change in the absolute future ray distribution. No fixed active/quiet physical test passed. The proof and tests use selected densities at exact continuous rays, not positive-mass point outcomes.

## 5. Executed verification

Frozen domain in SCOPE.md. Original weak_ray.py and record_dilation.py hash-verified before import and executed unchanged. A weighted projective 2-design (basis rays plus equal-magnitude fourth-root-phase rays, global first phase fixed) integrates first/second projector moments exactly. Used as deterministic quadrature for the unread channel and POVM, not a proposed finite outcome substitute. Across d=2..5 and strengths 1/8,1/2,7/8,1:

- 354 design rays across dimensions; 16 positive-strength configuration/Choi/isometry checks; 4 zero-strength rank controls.
- 128 general complex conditional joint-map cases, 128 pointer Gram and 128 simultaneous covariance checks.
- 64 admitted binary checks, 64 negative-sector controls; 96 admitted full-marginal evaluation checks and 96 negative full-law controls for this reduced-factor route.
- 16 random product joint-Choi checks and 16 entangling altered-marginal countercontrols.
- 4 focus records in two frames, with identical common-next-ray controls.
- 1,564 original weak Kraus calls and 144 original branch_update calls. Max numerical residual 2.398081733190338e-14 (<1e-10). All declared checks passed.

The general extension theorem is proven analytically; finite checks do not prove it. Exact fixed-state fixtures and arbitrary complex numerical inputs are separate. No stochastic physical sampling, independent external review, Gemini, GitHub Actions execution, inherited-stack certification or merge.

Reproduce: unzip EXECUTED.zip beside the pinned weak_ray.py and record_dilation.py, then run OPENBLAS_NUM_THREADS=1 python audit.py with NumPy. The archive contains the exact executed source, full generated result.json (configuration and aggregate checks, focus outputs; not every intermediate matrix) and original stdout run.log. Floating residuals can vary slightly. Local and remote archive Git blob b4f6339acef8743d75fbbf0a5b96aaa4da5943c2; 5606 bytes; SHA256 05ffa960f6d1e023976a93f6fcf8dd7aa649a6b99c4cdd47bb533f0db11fe8a9. Inner file identities:
- audit.py Git blob 58c9cf02338350e3971934f475002e7f7a6df3fb; SHA256 5fb80cdeea209fa0f42754f355eafa35dd0cb4c55cf87b80335cd602982eabfc.
- result.json Git blob 25c94d9fd4af847fb448554319170192316d8f65; SHA256 e99e89a5a08e4c9b5e394d2f53f24cdac23e21a3ef50034c0f3d0c2640a213bd.
- run.log Git blob 210890a0054aeac194c53cd6b73b2325e792b674; SHA256 690a74fa363e40c17f22fe40c4976c91327155a0381a37a459c6557dabfc5b14.
- original weak_ray.py 1fb8d150a2e1373a094346dcceb8886e7b37ae65 and record_dilation.py 2b722dc944b0c36361265fcdc6e37bc2d841067b preserved as separate Git blobs.

## 6. Scientific boundary and next obligation

If the exact selected weak map is kept for all carrier inputs, an extension cannot create new input-dependent carrier/record correlations. It may produce a record of the event itself. The minimal mathematical environment supplies a particularly concrete candidate: under the declared continuous POVM and its Lueders output, the event-dependent pointer plus the carrier reproduces a consequential relative statistic without a separately prepared pure ray. This is a conditional construction using inherited stack and weak primitives, not an unchanged native writer-consumer chain. Search for an actual inherited occurrence-owned access to this complementary output and its use by a subsequent quantum operation without adding a new record-reader or scheduler. In particular, the next target is whether the carrier's actual successor can consume the retained complementary relation, not another analyst-defined statistic. If none exists, identify precisely the extra postulate required. Native bridge NOT_DERIVED.

Background: Leppajarvi and Sedlak, Incompatibility of quantum instruments, Quantum 8, 1246 (2024), section 6.2, https://doi.org/10.22331/q-2024-01-30-1246; Pellonpaa and Tukiainen, Minimal normal measurement models of quantum instruments, https://doi.org/10.1016/S0034-4877(17)30040-X. Standard minimal Stinespring/instrument dilation and complementary channels, not claimed new here.
