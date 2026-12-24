# Phase-sensitive reachability and exact directional conversion bounds

F16/Q02-R28-INITIATION-PHASE-CONVERSION · 24 December 2026 UTC · Genesis Physical Initiation · conditional mathematical obstruction, author checks only. No physical initiation, native event or adopted-manuscript claim.

## Dependencies and question

[Prior allocation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8046317693) separates consistent instantaneous configurations from an actual nonidentity continuation. [#587 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/1cbf916733d9e19555349f0d3370b0aae2a8c09d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/phase_sensitive_division/README.md) gives matched five-ray configurations N and P, same all pairwise probabilities and weight-dependent mixture purity, different covariance-compatible factor-pair existence; [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8045955824), integrated working merge 88bc4fccdbe0837e3817ffb06dcddb33e9f5407f. #590 separately investigates bilinear division classification; we do not duplicate it. Here ask if the phase-distinct configurations could even be exact pure target alternatives of ONE common deterministic quantum channel, and quantify the obstruction on their first three rays. No assumed operation is an asserted native event. Standard finite QM and the diagnostic correspondence, CPTP class and squared fidelity are SUPPLIED. Target fidelity is a mathematical evaluation, not a newly assumed physical reader.

## I. Static geometry versus reachability

Let omega=exp(2 pi i/3). The designated triples in N and P, in their own occupied supports, are
```
n_j = (1, omega^j)/sqrt(2), j=0,1,2
p_j = (a0, a1 omega^j, a2 omega^(2j))
a=(sqrt(2/3),sqrt(1/6),sqrt(1/6)).
```
The target basis is (t, |01>, |10>) in #587; the fourth target coordinate is s. All pairs within each triple have squared overlap 1/4. The oriented Gram triangle B=G01 G12 G20 is -1/8 for n and +1/8 for p; the Gram determinants are 0 and 1/2. Ray rephasing cancels out of B. These signs do not depend on orientation of the triple (they are real). All triples of P are independent whereas N has a dependent triple.

For any common CPTP map taking pure inputs u_i to pure targets v_i, a Stinespring isometry must obey W u_i=v_i tensor e_i, with unit e_i (a purification of a pure marginal is product). Inner product preservation implies G(u)_ij=G(v)_ij G(e)_ij. If nonzero pairwise overlap magnitudes agree, then |G(e)_ij|=1 on every nonzero overlap edge. Cauchy-Schwarz equality makes the e_i rays collinear along each connected component. On a complete nonorthogonal triple their loop product equals 1. Consequently its full oriented Gram triangle is preserved. Thus exact deterministic pure conversion N->P or P->N is impossible for the designated triples, including any extra output environment or ancillary implementation. For the full five-ray sets any bijection would also preserve triple Gram determinants, contradicting the dependent N triple and all-independent P triples. This is a direct application of the standard pure-state Gram criterion, not a novelty claim for that general criterion: A. Chefles, R. Jozsa and A. Winter, *On the existence of physical transformations between sets of quantum states*, IJQI 2 (2004), 11–21, https://doi.org/10.1142/S0219749904000031 (https://arxiv.org/abs/quant-ph/0307227). The program-specific contribution below gives sharp quantitative bounds for these inherited triples.

## II. Forward quantitative theorem

Let Phi be ANY common CPTP map, with Kraus matrices K. Restrict each K to the occupied 2D input support. For the three target coordinates write K_mn with m in Z/3, n=0,1; arbitrary unused output rows are permitted, and only reduce the available column-norm budget. Define squared pure-target fidelity F_j = <p_j|Phi(|n_j><n_j|)|p_j>, and mean F=(F0+F1+F2)/3. Fourier orthogonality of the three roots of unity gives the exact identity
```
F = (1/2) sum_K sum_{r=0}^2 | a_r K_{r,0} + a_{r+1} K_{r+1,1} |^2,
```
where subscripts r+1 are modulo 3. For one Kraus term this follows by grouping the six terms in <p_j|K|n_j> by n-m modulo 3; averaging cancels every unequal-frequency pair. By Cauchy-Schwarz each absolute square is at most (a_r^2+a_{r+1}^2)(|K_{r,0}|^2+|K_{r+1,1}|^2). These three coefficient sums are 5/6, 1/3, 5/6. Trace preservation means the sum of squared entries of the two occupied columns over all output rows and Kraus operators is 2. Therefore F <= 5/6. This is a universal upper bound for the specified triple, not numerical optimization.

Attainment: two Kraus matrices on the 3D output coordinates,
```
K0 = [[2,0],[0,1],[0,0]]/sqrt(5)
K2 = [[0,2],[0,0],[1,0]]/sqrt(5)
```
satisfy K0* K0+K2* K2=I2 and F_j=5/6 for EACH j. Here * denotes conjugate transpose. Thus both optimal mean and optimal worst-case fidelity are exactly 5/6; maximum worst case cannot exceed maximum mean and this uniform channel attains both. No rank restriction on the environment was needed. The isometry W=[K0;K2] retains the entire input quantum state globally even though the output marginal is not the target pure state.

## III. Reverse quantitative theorem

For a common channel from the occupied 3D p-support to the 2D n-target, with Kraus L (arbitrary extra output rows again allowed), the same frequency grouping gives
```
F = (1/2) sum_L sum_{r=0}^2 | a_r L_{0,r} + a_{r+1} L_{1,r+1} |^2.
```
Set
```
lambda0 = 1/3 + sqrt(2)/6
lambda1 = lambda2 = 1/12 + sqrt(2)/12.
```
For each cyclic pair let v=(a_r,a_{r+1})^T. The real symmetric matrix diag(lambda_r,lambda_{r+1}) - vv^T/2 is PSD. For high-low pairs its diagonal entries are sqrt(2)/6 and sqrt(2)/12 (or reversed), determinant 0. For low-low the matrix has minimum eigenvalue lambda1-1/6=(sqrt(2)-1)/12>0. Hence for all complex entries u,v the corresponding quadratic is bounded by lambda_r|u|^2+lambda_{r+1}|v|^2. Summing with trace preservation (each occupied input column has total squared norm 1), F<=sum lambda=1/2+sqrt(2)/3.

Attainment:
```
L0 = [[1/sqrt(2),0,0],[0,1,0]]
L2 = [[0,0,1],[1/sqrt(2),0,0]]
```
have sum L*L=I3. Each target fidelity is (a0/sqrt(2)+a1)^2=1/2+sqrt(2)/3, so the mean and worst-case bounds are sharp. The stacked reverse isometry also exactly retains input Gram data globally. Both witness channels can be extended from their occupied input supports to the full 4D carrier by adding Kraus maps from orthogonal unused input coordinates to any fixed output ray; this does not change the triple fidelities. There is no claim about sharp five-ray averaged fidelity. The direction of mathematical comparison is supplied, not a physical time orientation. Reverse fidelity is larger but not unity.

## IV. Controls and reproducibility

Analytic bounds were known before the [exact-check scope](SCOPE.md) was frozen; no retrospective preregistration of discovery. Python 3.13.5, SymPy 1.14.0. Run python -B verify.py; two author-side runs matched [REPLAY.txt](REPLAY.txt) byte for byte (317 bytes, SHA256 97765186b7d3f92c3f3b3c711bcda69a2e8913c7669e1ab2656041947e7f0844); code SHA256 5d8b688b074e1b5ffe90bba4ebc97214847b69df3bd26a61398fa3d17336a95e. Exact full Gram, all five-ray probabilities and P triple determinants; direct vs Fourier evaluation on a non-real test matrix both ways; analytic coefficient maxima and three PSD reverse certificates; direct output density vs amplitude squared; trace preservation, each target fidelity, exact dilation Gram, output basis transport and relabeling. Identity within each input configuration yields fidelity 1 against itself. Resetting to first target gives mean 1/2 (not the optimum reset in forward direction). Scaling first Kraus rejects trace preservation. No random draw, numerical search, experimental run, or independent verifier claim. These checks corroborate exact proofs; they do not prove universality by finite enumeration.

## V. Consequence for Genesis Pin and proposed manuscript insertion

The static diagonal obstruction is unchanged: any consistent instantaneous C(S) admits S itself, and its identity preserves every relation. This result removes a possible escape route: equal pairwise probabilities and mixture purity do not suffice to permit a proposed reorganization into an exact alternative phase-distinct pure configuration under one common deterministic quantum operation. The same inherited three-ray subfamilies have a direction-dependent minimum squared-target infidelity: 1/6 forward; 1/2-sqrt(2)/3 reverse. A complete isometric dilation can preserve global quantum information, but it cannot make these exact pure targets simultaneously occur at the designated output. The two best approximating channels are supplied comparison witnesses, not inherited triggers. Stasis remains admissible. Neither a nonempty feasible transition class nor its invocation follows from the static constraints. This does not exclude all possible reorganizations, mixed-target changes, extra correlations with a fixed reference, or a separately justified actual occurrence. No change to adopted R28, no empirical result or priority claim beyond this application. We have not shown that preservation requires change.

Coordinator manuscript patch (insert under the existing §4.19.11.1 phase-sensitive division discussion after applicable review, without assuming a section number): “For the phase-distinct five-ray examples, equal pairwise probabilities do not imply exact reachability through a common deterministic quantum channel. Restrict to the first three corresponding rays: the Gram triangle products are −1/8 and +1/8. A common CPTP pure-to-pure conversion with equal nonzero overlaps would force collinear environment rays and preserve those products. Exact conversion is impossible in either direction, including any bijection of the five-ray sets. For the designated triple, a Fourier decomposition of arbitrary Kraus amplitudes gives sharp squared-target mean and worst-case fidelities 5/6 from N to P and 1/2+√2/3 from P to N, attained uniformly by two-Kraus channels. The complete dilation preserves all input quantum information even though the proposed output is inexact. The common channel class, matching and target criterion are supplied. The comparison does not select a physical partition, interaction, endpoint or direction, and both original states may remain stationary.” Add immutable evidence/review links only when exact independent disposition is known; provisional status until then.

Next decisive test: identify a preexisting independently justified relation not reducible to a static orbit invariant or a supplied common-channel target which excludes the identity yet admits some full globally recoverable witness. Specifically audit the already accepted actual atemporal measurement/pruning occurrence as an empirical premise for *conditional consequences*, not as an explanation of first occurrence; if no native non-diagonal constraint exists, retain the scoped impossibility without repeated proof. Falsifier for this packet: a CPTP map exceeding either bound with the stated triples or a defect in Fourier grouping, PSD certificates, phase invariance or attainments. Request adversarial exact-version review. No new physics, chronological arrow, C3 work or adoption.
