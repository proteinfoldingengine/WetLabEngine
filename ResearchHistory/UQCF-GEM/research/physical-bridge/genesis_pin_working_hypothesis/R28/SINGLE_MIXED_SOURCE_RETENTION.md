# Can one full source state retain the unread paired response? [254 candidate]
F16 / Q02-R28-SINGLE-MIXED-SOURCE-RETENTION · 22 December 2026 UTC · exact conditional counterexample and pure-input boundary, author verified; independent review pending.

Prospective scope: https://github.com/proteinfoldingengine/WetLabEngine/blob/fd71928a91d5fdc9d9eaa5a7d88957abe7ae9106/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SINGLE_MIXED_SOURCE_RETENTION_SCOPE.md. Dependencies: [253] https://github.com/proteinfoldingengine/WetLabEngine/blob/0f0828337259e79e0f2366a00d998288ec01da0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SOURCE_ORBIT_QUIET_CERTIFICATE.md and exact review https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7958665809; [252] https://github.com/proteinfoldingengine/WetLabEngine/blob/05471829b58bfe1c4794b1965e9b5f8524c1c23a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/POINTER_EXTREME_LOCK.md; separate joint question https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7957731220. This does not duplicate the direction-independent extremal test.

## Exact question and premises
Keep the [253] supplied finite-QM 81×2 isometric source writer W on logical raw input plane A=(x⊗n,u⊗z), n=(z+x+u)/√3, record dimension 9, pointer and old dimension 3, fixed E=P_z⊗F, Fz=0, h=<n|F|n>=17/108. Do not introduce a physical operation or independently observed occurrence. Replace the full reference-extended reduced record+old (RO) channel equality by equality of **one** source RO state. The alternate still maps the same logical domain isometrically with the same dimensions, cut and fixed effect; we do not demand the individual input columns separately preserve their old tags or full RO outputs. Those would be additional constraints. Does this and an existing quiet g=(z+u)/√2 paired response imply the [253] positive floor? 

## Pure state boundary
For a known pure logical ψ, Wψ and Tψ are pure, with the same RO marginal and equal complement dimension. Schmidt factorization (including extension on unused complement) gives Tψ=(I_R⊗U⊗I_O)Wψ for some pointer unitary U for THIS input. Thus [253] applies pointwise: a=|ψ_0|², t=|<z|U|x>|²; J=ah(1/24+7t/8)≥ah/24 and J=ah/24+(7/4)d_g p_g. If a>0 and quiet p_g=0, J=ah/24 on that input. No inference to other inputs: U may depend on ψ. This is a premise reduction only for pure supplied state.

## Faithful single mixed input fails, even with exact state and quiet retention
Choose B=I_2/2, not the archived original_raw B. Write W_i=Σ_p |p>_P⊗v_{ip}, with v_{ip} in RO, p=z,x,u, i=0,1. The source complement N(X)=7X/8+Tr(X)I/24 implies:
- Within each i, the three v_{ip} are orthogonal with squared norms 11/12 on x for i=0 or u for i=1, 1/24 on the remaining two.
- Across i, the only nonzero inner product is <v_{0x}|v_{1u}>=7/(8√3) (real). Indeed source Kraus sum ∑ K |x><u| K†=(7/8)|x><u|, and the old overlap is 1/√3.
- All v_{0p} carry the old tag n, all v_{1p} carry z.

Define the alternate columns by reassignment of the six existing RO components, no new component or larger P:
| pointer | T_0 | T_1 |
|---|---|---|
| z | v_1z | v_1x |
| x | v_0x | v_0z |
| u | v_0u | v_1u |

Each column has norm² 11/12+2/24=1. The pairwise column inner products at equal pointer labels vanish: z uses orthogonal v_1z,v_1x; x uses orthogonal v_0x,v_0z; u uses v_0u,v_1u, not the sole cross overlap. Hence T†T=I, globally recoverable on the supplied logical domain, identical global nonzero spectrum for B. At B=I/2 its RO marginal is exactly (1/2)Σ_{i,p} v_ip v_ip†, identical to W. Therefore **every statistic confined to RO**, including the selected g probability, is identical. In both T columns the pointer z component has old tag z, killed by F. Thus (I_R⊗E)T=0, every selected paired response zero, J_T=0. Source J_W=h/48=17/5184, quiet p_g=0, d_g=7/8. Equal pointer dimension and exact quiet likelihood/zero do not prevent this counterexample. Choi matrices unequal: construction moves an old-tag component between logical columns; neither individually labeled source-output tags nor the entire channel is held fixed. No claim for alternative matching original_raw: the unequal-prior and actual coherent original_raw source-state equalities fail in explicit controls. This establishes failure of the universal mixed-input weakening, not failure of [253].

## Verification
Exact symbolic deterministic verifier reconstructs W and directly checks all 27 component overlaps, isometry, full 27×27 RO equality and unequal Choi, effect annihilation, matched quiet likelihood, pure-state boundary across six selected cases, unequal prior and actual original_raw rejection, co-permutation, global recovery. Two byte-identical 66-assertion replays; verifier SHA256 48bb50ea62a3b7c96c5f52804dc50cba55d27bfe316db8bbad7ed03ccf5d45ca; replay d7bb891e2464f095d3badf938690a94a4102c2b77c6dc61a35b2dbf4d9487b29. No stochastic sampling.

## Supplied versus derived
Supplied: W and fixed tag geometry for the source, E, same finite dimensions and logical domain, known input and RO equality for it, hypothetical T as counterexample. Derived: pure-input pointwise bound; mixed-input silence with same accessible RO state, exactly the same positive quiet likelihood, same quiet zero and global preservation. No actor, actual interaction, time, receiver, new physical coupling, or physical calibration derived. A mixed state introduces hidden purification freedom larger than P: the rank-two logical reference can hide cross-column reassignments. Strongest next test: test whether inherited separate old-tag retention (or another independently available multi-input constraint) excludes all such reassignments without presupposing entire channel or consequential completion. Falsifier: an exact error in component overlap, isometry, source RO equality or E-kernel, or a pure-input equal-RO isometry violating pointwise floor. No adoption/C3.
