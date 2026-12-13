# Pointer-adjoint handoff: a conditional record-programmed quantum operation and exact reuse boundary

2026-12-12 | GPT author mathematical and computational exploration | Parent PR338. Scope frozen at 72cbd52d98d42a854f6efb485710b3a983749a22, with pre-freeze derivations explicitly disclosed. Native bridge NOT_DERIVED. Prior PR272 already derived a writer-range guard and used the stock sharp-face constructor conditionally; this work applies that strategy to PR338's weak-event pointer and proves its exact processor bound. PR334, PR336 and PR337 are separate conditional repeat, cap and transport results. No claim of mathematical priority or numbered-stage closure.

## 1. Original modules and new composition

The following source files at archive 33710b92f7d89e6bdc73c31d49f0fe50c6010c38 were byte-verified and imported unchanged: weak_ray.py (1fb8d150a2e1373a094346dcceb8886e7b37ae65), record_dilation.py (2b722dc944b0c36361265fcdc6e37bc2d841067b), and atomic_actualization.py (3861dcad6b21d5f29a2888603fa94bb32e6d3c2c). The last module initially failed transcription hash; the archived source was recovered exactly before any scientific import. The original stack constructs an isometry from supplied Kraus operators; original weak branch_update consumes rho and a supplied ray; original minimal_face_path takes a supplied projector and strength and returns two branch operators; apply_branch applies either to a density. The adapter connecting the writer range to the sharp face and the environmental selection producing the pointer are NEW diagnostic composition. No inspected original caller enacts this chain. This is not an archive-wide absence theorem. The choice of the range projection and strength one as the next joint test is not mandated by the original writer.

## 2. Exact adjoint coupling and nonselected carrier consequence

For PR338's minimal Haar weak-channel isometry V:H->E tensor H (environment first), d>=2, 0<eta<=1, dim E=d^2, write V=sum_a |a> tensor L_a, with L_a Hermitian in the chosen basis. Let phi_R be the unit real-coordinate pointer produced by the supplied rank-one environmental Lueders measurement in PR338. The relation sum_a <phi_R|a>L_a=K_R/d and Hermiticity imply

    V^dagger (phi_R tensor psi) = K_R psi/d.

This uses no ray identity, probability weight or history as an input to the fixed coisometry. Given an actual joint pointer-carrier input, define S=VV^dagger, the range projector determined by the writer. The original minimal_face_path(S,1) returns S and I-S. On X=|phi_R><phi_R| tensor sigma the successful joint output is V Y V^dagger, with Y=K_R sigma K_R/d^2, success probability p=Tr(Y). Mathematical decoding by V^dagger gives Y; normalized successful output is precisely the original reused-ray weak filter. It is a binary processor, not a subsequent original Haar event: exact reuse of an individual continuous ray has measure zero in that original recurrence. The decoded carrier is an identification of the success subspace; the physical decoder has not been invoked natively.

Retain both outcomes and discard the binary flag. The joint pinching is X' = SXS+(I-S)X(I-S)=X-SX-XS+2SXS. The carrier reduction is exactly

    Tr_E(X') = sigma - (K_R^2 sigma+sigma K_R^2)/d^2
               + 2 Phi(K_R sigma K_R/d^2),

where Phi is the original unread weak channel, Phi(Y)=lambda Y+(1-lambda)Tr(Y)I/d, lambda=1-(sqrt(1+(d-1)eta)-sqrt(1-eta))^2/(d+1). Proof: tracing SX and XS gives K_R^2 sigma/d^2 and its adjoint; tracing SXS gives Phi(Y). Unlike a mere regrouping of the original Haar outcomes, this is a new fixed joint quantum instrument whose averaged carrier output can depend on the retained pointer. The joint inputs differ even when the carrier inputs agree; no violation of state-only indistinguishability or no-signalling is implied.

## 3. Universal exact-filter optimum for this one-token resource

Assume a fixed CP trace-nonincreasing success processor from E tensor H to H, for all pure pointer rays phi_R of PR338 and all input carrier density matrices sigma, with selected map c(R) K_R sigma K_R^dagger (c(R)>=0). For each Kraus B_j, its restriction B_j(phi_R tensor .) is proportional to K_R: the target selected Choi has rank one (zero output forces every restricted Kraus to vanish). The map P:phi->sum_a phi_a L_a is invertible as a complex-linear map E->B(H) at eta>0 because the L_a form a basis. For each j, the complex-linear map A_j=P^-1 composed with phi->B_j(phi tensor .) has every phi_R as an eigenvector. The normalized phi_R family is connected and spans E (the PR338 Haar frame). Each eigenvalue is <phi_R,A_j phi_R>, continuous in R; it lies in the finite spectrum of A_j, hence is constant, including zero. Thus A_j is scalar identity. Since V^dagger=sum_a <a| tensor L_a^dagger and the L_a are Hermitian, B_j=a_j V^dagger for some constant a_j. Therefore c(R)=sum_j |a_j|^2/d^2 is independent of R, and trace nonincrease on the joint Hilbert space requires sum_j B_j^dagger B_j=(sum_j |a_j|^2)S<=I. The sharp bound is c<=1/d^2, attained by the single Kraus V^dagger. The scale multiplies the original Haar density z, not a constant success probability; p=z/d^2 depends on sigma and R. This is optimal only in the stated universal exact success-map model and for the particular single full pure pointer. Extra copies, finite promise sets, approximation, changed output laws, and other pointer families are not ruled out.

## 4. Exact nondestructive pointer reuse is impossible in the same model

Suppose instead the universal success output must be exactly c(R)|phi_R><phi_R| tensor K_R sigma K_R^dagger, on the original pointer space and decoded carrier. Purity of the required record and rank-one Choi again force each success Kraus D_j(phi_R tensor psi)=b_j(R) phi_R tensor K_R psi. For any carrier matrix element i,k, the corresponding linear operator on E has every phi_R as eigenvector with eigenvalue b_j(R)(K_R)_ik. By the connected/spanning eigenline argument each such eigenvalue is constant across R. Hence b_j(R)K_R is one constant matrix. The K_R are nonzero and not all proportional for eta>0, so this matrix must be zero and every D_j vanishes. No nonzero universally exact success can return the same pure token while applying the exact filter in this one-token interface. This does not prohibit changed-record recurrence or approximate/coarse response use. We do not claim a universal no-go for renewable quantum memory.

## 5. Exact matched-state witness, including failure outcome

Run original weak histories 001 and 010 from I/3 with eta=1/2. Both have the same full carrier sigma=diag(16,4,1)/21; the environmental selection yields different last-ray tokens. Applying the same stock sharp-face operations to the actual joint inputs:
- 001: success probability 11/126, decoded success carrier diag(16,16,1)/33.
- 010: success probability 23/126, decoded success carrier diag(64,4,1)/69.
- success-probability gap 2/21; decoded conditional trace distance 112/253.
- retaining both outcomes, carrier difference (010 minus 001) = diag(-1/42,1/63,1/126), trace distance 1/42.

These exact rational predictions were tested in identity and simultaneous complex frames. The common-next-ray original branch on the original equal carriers gives identical outputs, as it must. Turning the supplied face operation off is an additional neutral control, not a native same-event active/quiet test. The different joint pointer inputs and supplied joint face are essential. No independently identified distinct receiver or native self-launch is demonstrated.

## 6. Executed evidence

The stock source identities were checked before import. 16 configurations (dimensions 2..5, strengths 1/8,1/2,7/8,1), 128 full actual conditional pointer inputs and 128 independent diagnostic product inputs, four additional focus inputs; 260 off-face neutral controls; 520 original minimal_face_path and 1,040 apply_branch calls; 260 original weak Kraus and 404 original branch_update calls. Four finite eigenline rigidity checks use 54 independent basis ray tokens plus one generic token per dimension with all nonzero coordinates (constraint ranks 3,8,15,24); these are controls for, not substitutes for, the analytic proof. 16 superlimit positivity controls and four zero-strength boundary controls. Maximum observed numerical residual 1.8874806500648617e-15, below 1e-10. The original modules are preserved separately and the exact executed archive includes audit.py, result.json and run.log. Archive Git blob 295ca8791c5deedd5d93e621d2ff63bf38ac5b1c, 5405 bytes, SHA256 714e4acf878305aa54796cb29b2179986abb48e1bc1200c46d632f6d841fcaf1.
- audit.py Git blob e42e4282d678d939084fea0ae386973235b868af, SHA256 4bcea7df38e449090db127a5fc14d3c41b7beb452907608111132fefe7f8aa93.
- result.json Git blob 3609047e092cd395bf45517f139291efb828c473, SHA256 c37c11b8291b9236d360bd26b14263b71256f5d35b1ca3e400894553078f4aef.
- run.log Git blob bc171fed05b2167de6762c428c6641dfe5321a39, SHA256 ea372ec68ca25cb4b4854662e63b0aef3c858f88fadf9afaa1387c6e56376374.
Reproduce with unzip EXECUTED.zip beside the three pinned originals; OPENBLAS_NUM_THREADS=1 python audit.py. Output contains complete configuration/aggregate controls, focus and finite rigidity details, not every matrix. Floating residuals can vary. This is a local author audit, not independent analytical review, full inherited-stack CI, a physical experiment or a merged result.

## 7. Next scientific obligation

A retained reference can now serve as a quantum program for a conditional filter, under one fixed writer-derived face and a supplied occurrence of that face. Both outcomes together give a real carrier-state consequence within the model. The positive construction removes the need to hand a classical ray or likelihood to the fixed operation, NOT the need to produce/retain the pointer, identify an accessible joint factor, or invoke a suitable operation. The fixed single-token exact reuse obstruction makes a changing/renewable relational record, or a weaker task-specific consumer, the next high-value test. Trace whether an existing original rule actually invokes the range test and produces the next usable record without added controller or selected future input. Retain original active/quiet and full reconvergence controls separately. Native bridge NOT_DERIVED.

Background: Nielsen and Chuang, Programmable Quantum Gate Arrays, Phys Rev Lett 79 321 (1997), https://doi.org/10.1103/PhysRevLett.79.321; Leppajarvi and Sedlak, Quantum 8 1246 (2024), https://doi.org/10.22331/q-2024-01-30-1246. The general framework of programmable processors and instrument dilations is established; the derived sharp scale and retention obstruction are for the specific PR338 pointer resource, not a claim of priority.
