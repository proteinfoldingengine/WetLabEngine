# F16 / Q02-R28-RAW-POINTER-ALLOCATION — stronger old knowledge still does not identify the paired consequence

Proposed exact conditional finite-QM theorem and sharp countermodel family. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/85a6e3a2827e98907d417fa4acc46125a3ec62b2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/RAW_POINTER_ALLOCATION_SCOPE.md); [243] evidence 93b71374cb38f10094f44f30aa249cc55e926f88, [exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7938727882), [review-integrated working paper](https://github.com/proteinfoldingengine/WetLabEngine/blob/c4cc670416e8028ec230feed772461c9e44ce352/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). This is not a numbered numerical campaign or physical occurrence.

## 1. Question and domain

The [243] silent dilation has the right full old and pointer marginals at fixed raw population but the wrong old marginal on a population-changing probe. Could even exact knowledge of the entire old marginal channel eliminate that ambiguity? If not, which independent input-dependent pointer fact is indispensable, and what is its sharp noise margin in this stronger exact-old-data limit?

Use standard finite QM. Supply fixed 3×3 split P,C, basis z,x,u, n=(z+x+u)/√3, A=(x⊗n,u⊗z), O positive with Oz=0 and h=<n|O|n>=17/108. Supply the two-dimensional logical density B(d,c)=[[d,c],[conj(c),1−d]], a=9/14,b=5/14, p=1/8,q=p/3=1/24, F(d)=d[n]+(1−d)[z], and the archived calculated unread model N(B)=(1−p)ABA†+p I/3⊗F(d). These depend on [239]–[243], not newly derived physics. Let V be any one common isometry from logical input to P⊗C⊗E, retaining a finite environment; write R=Tr_E VBV†, t=Tr(([z]⊗I)R) and J=Tr(([z]⊗O)R).

**Strengthened calibration premise:** require the entire old output to be F(d) for every logical density (in fact, purity of the two old columns suffices), and require the entire pointer output to agree with N for every d=a input, all phases and magnitudes allowed. This deliberately grants stronger old knowledge than the two actual raw probes establish. The channel, readout, tensor split, hypothetical common isometry, and calibration constraints are supplied. The point is to identify whether these facts alone can certify the joint weight without supplying a new local map.

## 2. Necessary range

Old column marginals at d=1 and d=0 are pure n,z. By Schmidt rank one the global columns have the form v0=w0⊗n, v1=w1⊗z (reorder tensor factors), with unit w0,w1 on P⊗E. Since <n|z>=1/√3 nonzero and V†V=I, <w0|w1>=0. Thus those factored columns also imply F(d) for all complex c. Let alpha=||([z]⊗I_E)w0||² and beta=||([z]⊗I_E)w1||². Oz=0 implies all contributions except the first diagonal term vanish in J, including cross terms, so J(B)=d alpha h. The fixed-a pointer-z mass at c=0 gives

    a alpha + b beta=q,  alpha,beta≥0.

Consequently 0≤alpha≤q/a=7/108, and for the inherited raw priors the only possible interval is 0≤J≤q h=17/2592. Full fixed-population pointer tomography may impose additional constraints, so necessity alone does not establish sharpness. Source N has alpha=beta=q and J=17/4032. Identity matches old F but has t=0 and is excluded by the fixed pointer data.

## 3. Full-marginal sharpness by a single common isometry per allocation

For every alpha in [0,q/a], set beta=(q−a alpha)/b. Then both alpha and beta lie in [0,p] because q/a=7/108<p and q/b=7/60<p. Use one shared flag with Kraus operator K0=√(1−p)A and six separate flags for columns j=0,1 and pointer basis r=z,x,u. Write tag0=n, tag1=z, gamma0=alpha, gamma1=beta, and define

    K_(j,z)=√gamma_j |z⊗tag_j><j|,
    K_(j,x)=√((p−gamma_j)/2) |x⊗tag_j><j|,
    K_(j,u)=√((p−gamma_j)/2) |u⊗tag_j><j|.

The six squared column weights sum to p per column, so ΣK†K=I. Stack all seven flag blocks coherently; V†V=I, hence V† recovers the complete logical matrix from its full dilated output. Each model is one common map across every prior; no switching maps with c or d. Tracing the flags gives

    R_alpha(B)=(1−p)ABA† + d D_alpha⊗[n]+(1−d)D_beta⊗[z],
    D_gamma=gamma[z]+(p−gamma)([x]+[u])/2.

Since Tr D_gamma=p and A's old marginal is F(d), the entire old channel is F(d) for all complex inputs. At d=a, a D_alpha+b D_beta = q I because a alpha+b beta=q and (p−q)/2=q. The whole pointer marginal, not just its z mass, agrees exactly with N including off-diagonal complex phase terms. J=d alpha h. At alpha=q the channel even reproduces N on all logical inputs. Alpha=0 is nonidentity, globally recoverable and silent despite exact all-input old behavior; alpha=q/a attains the opposite bound. Every intermediate alpha attains the corresponding J. Thus the interval is sharp over arbitrary finite isometries, not just the seven-flag family (necessity did not assume that construction).

This is strictly stronger than the earlier silent countermodel in [243], which failed the additional old population test. Even unlimited old marginal knowledge plus the entire fixed-population pointer family cannot identify the joint consequence. The missing information is the allocation of the same total pointer population across the two old-tag columns.

## 4. One additional pointer mass, exact sharp threshold

Given the old purity premise and fixed-a pointer data, a single scalar t2=t(B(1/2,0)) suffices: t2=(alpha+beta)/2. Solve

    alpha=(7/2)q−(5/2)t2.

The feasible mass interval is [q/(2a),q/(2b)]=[7/216,7/120]; every value is attained by §3. No extra old calibration is needed once old column purity is secured. If t2=q then alpha=q and J(B)=d q h for all B, even though full output tomography is not fixed. For a supplied uniform *third-reading-only* error |t2−q|≤δ with exact old and fixed-a data, the sharp lower bound on either inherited prior is

    J ≥ a h max(0,q−(5/2)δ).

Indeed choose the largest allowed t2, capped by 7/120; the constructed family attains it. The threshold is exactly δ<1/60 for a forced positive J. At δ=1/60 the silent common isometry matches the tolerance; if δ≥1/60 it remains allowed. The corresponding sharp upper bound is a h min(q/a,q+(5/2)δ). These are not the error model of [243], whose six noisy scalars were not assumed exact. A calibrated third probe with different d, rather than I/2 specifically, also determines alpha algebraically through determinant d−a, but a useful precision requirement then depends on that contrast.

## 5. Controls and scientific implication

[Exact checker](verify_raw_pointer_allocation.py) and [replay](RAW_POINTER_ALLOCATION_REPLAY.txt) implement the common Kraus family without assuming marginal identities; 230 deterministic assertions, exact Python 3.12.16/SymPy 1.14.0, two byte-identical runs (SHA256 7ed13598bcdc7d3fb16a4b4ce1e168a236d555ba60ac07d406ebcb5a00c89a6c). Tests: range endpoints, half allocation and source N, four fixed-a probes including complex coherence, different population and pure-column probes, full old/pointer traces, global recovery, co-rotated phase/permutation, exact inversion and boundary error cases. Initial checker used a list-valued SymPy solve result as a dictionary; corrected explicit dict solution and reran twice. No sampling. General proof establishes continuum and arbitrary finite E independent of finite checks.

The original upstream caller executes two raw cases with distinct preselection inputs yet the same normalized raw population a (review receipt [243]), plus settled with different A. No independent population-changing pointer reading of a common actual process is supplied. A given existing effect probability is not a realized hit. The result isolates a missing joint allocation distinction and sharpens its conditional sufficiency, not a native trigger, receiver formation, prescribed transformation, interaction, physical clock, or adoption. Silent and globally preserving alternatives survive despite perfect old knowledge. Falsifier: common V with given old and fixed-pop marginals outside the alpha interval, failure of the seven-flag construction, or silent V within δ<1/60. Next: seek an independently established inherited pointer population contrast in the *same normalized raw plane*, or a genuinely intrinsic relation that fixes allocation without independently prescribing a receiver/operation. No C3 reopening.
