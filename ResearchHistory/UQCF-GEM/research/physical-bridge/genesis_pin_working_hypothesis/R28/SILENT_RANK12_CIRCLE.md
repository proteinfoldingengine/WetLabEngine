# F16/Q02-R28-SILENT-RANK12-CIRCLE
RAOP v1.2 · 23 December 2026 UTC · proposed working [275] §5.6.77; exact conditional fixed-split phase elimination, author replayed; independent review pending; not adopted.

## Question and result

[272] requires two real cross-stock means in addition to reduced PSD/Gram feasibility. [273] removed the doubly deficient rank stratum; [272] and [274] gave orientation criteria for (2,2) and (2,1). In the remaining (rank C, rank E)=(1,2), for **fixed admissible anchors, plane and split T**, all residual completions are characterized by one real unit quaternion q and two scalar conditions: a quartic trace nonnegativity and a sextic determinant equality. The common U(1) phase is eliminated exactly, even for singular residual Gram and degenerate real maps. Passing q has constructive lift to original X,Y. This completes a phase-elimination reduction for all surviving ranks, not an existence decision for actual T and anchors; for this stratum a real-algebraic sphere problem remains. Unlike [274], the trace condition alone (or the disk/PSD criterion without determinant equality) is not sufficient.

Dependencies: [272] 47939052f7563436ba2fb5bee30feed2b84c8727 and review 8000332248, [273] 5f9904a1e75600938c59d03af920c950cc63bbaa and review 8003516925, [274] c1e102b8c1236ca9626bc83cdc361fb2d7a1b757 and review 8007882825. Parent 787a6a3e9481d57b4eaba9b9983e1936cf0a541c; prospective exact-control scope cfc60ae1a3f71798494b20dcef02d837cdb29446; prior analytic exploration disclosed before executing controls. No new observed stock, operation or numerical campaign.

## 1. Mixed-rank fixed-split model

Use [272]'s supplied finite-QM three-dimensional pointer factor and two logical columns, C=P_L(R1+ηR5), E=R5+ηR1, X=R2∈L, Y=R4, η=1/√3, K=2η|u><x|. The original calibrated cross-stock constraints are C†X+Y†E=K, X†X+Y†Y=H, Re Tr(B_i X†Y)=0 for each faithful actual prior B_i. Fix permissible anchors and plane. Write A=C†C, B=E†E, T=C†X, Z=K−T, and require AA⁺T=T, ZB⁺B=Z. Under rank C=1 and rank E=2, U and V are unit columns spanning the respective one-dimensional residual spaces L∩ran(C)^⊥ and ran(E)^⊥. Define X0=C A⁺ T, Y0=E B⁺ Z†, S=H−T†A⁺T−ZB⁺Z†. If S is not PSD reject. Otherwise set F=S^(1/2). Every residual pair X=X0+U x, Y=Y0+V y has x,y complex 1×2 rows with x†x+y†y=S. Stack (x;y)=WF with W∈U(2). This follows by the same equal-Gram range-isometry extension in [274], including rank-zero and rank-one S. Conversely any such W restores support, signed target and Gram.

## 2. Exact removal of the shared phase

With Q=(I,iσ_x,iσ_y,iσ_z), write W=e^(iθ)Q(q), Q(q)=Σ q_j Q_j, ||q||²=1, q∈R⁴. The standard SU(2) form and square root of determinant give every W; conversely Q(q)†Q(q)=||q||² I, det Q(q)=||q||². Let x_q,y_q be rows of Q(q)F. The actual x=e^(iθ)x_q, y=e^(iθ)y_q. Set

c_i(q)=Tr(B_i X0†V y_q)+conj(Tr(B_i x_q† U†Y0)),
d_i(q)=−Re Tr(B_i (X0†Y0+x_q† U†V y_q)),
M_i(q)=(Re c_i(q), −Im c_i(q)).

The cross mean is M_i(q)(cosθ,sinθ)^T−d_i(q). The residual/residual product is phase independent and quadratic in q; M is real 2×2 linear in q, d is constant plus real quadratic in q. Both equations must hold simultaneously; no separate phase per stock is allowed.

**Circle-image lemma.** For real 2×2 M and real d, ∃ real unit v with Mv=d iff G=MMᵀ−ddᵀ is PSD and det G=0. Necessity: G=M(I−vvᵀ)Mᵀ, PSD rank≤1. Sufficiency if rank M=2: whiten by M⁻¹. I−wwᵀ PSD with det=0 forces ||w||²=1, w=M⁻¹d. If rank M≤1: PSD forces d∈ran M by testing vectors in ker Mᵀ, and by support whitening ||M⁺d||≤1. Now ker M is nontrivial, so take v=M⁺d+sqrt(1−||M⁺d||²)h for unit h∈ker M. This fills the unit norm; rank zero handled as d=0. Determinant follows automatically in singular case. For 2×2 symmetric G and det G=0, its eigenvalues are 0 and tr G; hence PSD iff tr G≥0.

Thus the exact criterion for fixed T is:

||q||²=1; tr G(q)≥0; det G(q)=0.

Trace polynomial degree ≤4. Determinant is degree ≤6, not eight, since det(L−ddᵀ)=det L−dᵀ adj(L)d with L=MMᵀ (degree≤2 per entry). This identity holds also singular L by expansion; rank-one ddᵀ has zero determinant. A q passing the tests determines a unit v by the lemma, then e^(iθ)=v₁+i v₂ and X,Y directly. The orientation decision now has only four real variables on S³, one equality and one inequality in addition to the sphere; e.g. sign-invariant real-algebraic quantifier elimination decides feasibility and provides a sample for real algebraic inputs. No claim of a practical arbitrary-real oracle, closed-form solution, or implemented general quantifier eliminator. Unlike [274], no claim of reduction to a single univariate polynomial here. Frame changes and simultaneous pointer/consistent logical relabeling preserve feasibility because the original equations and lift are equivalent.

## 3. Exact controls and adverse boundaries

Actual priors B0=D−√3 σ_x/7, B1=D−3 σ_x/7, D=diag(9/14,5/14), span (D,σ_x). Synthetic reduced kernels take L=span(e0,e1), C=[e0,e0], E=[(e0+e1)/√2,(e0−e1+2e2)/√6], U=e1,V=(e0−e1−e2)/√3. These satisfy support ranks but are not asserted actual inherited calibrated anchors. With T=0, H=X0†X0+Y0†Y0+S, residual F=I, diag(1,0), or zero, W=diag(i,1) gives both means zero and full signed target/Gram. Quaternion q=(1,0,0,1)/√2 and phase (1+i)/√2 realize W. For T=[[1,0],[1,0]], F=I/100, the support and S⪰0 relaxation passes; Re Tr(D X0†Y0)=−a/√2 with a=9/14. Each W row of WF has norm 1/100; ||X0||_F=1, ||Y0||_F<2. Cauchy–Schwarz bounds total magnitude of all three residual corrections by a(3/100+1/10000)<a/√2, uniformly in every W. Thus no full completion for this abstract fixed split; both actual means zero would imply D mean zero. The nonlinear term is nonzero in the symbolic coefficients; the exact direct reconstruction verifies arbitrary noncardinal phases and complex pointer coordinate change. No failure inferred from one rejected orientation.

Independent-of-kernel circle controls: M=I,d=0 satisfies the disk PSD condition but no unit v; M=diag(1,0), d=(2,0) has det G=0 but negative trace and is rejected. Rank0/1/2, wrong range/norm and constructive lifts tested. Direct row products checked independently of coefficient reconstruction, preserving both priors. Symbolic polynomial identity and exact degree bounds checked; not a numerical scan. Retain [272]'s inherited identity and silent M0 adverse controls; no re-execution of full 27D calibration in this reduced theorem, no silent calibrated example.

Reproduce python -B silent_rank12_circle.py with Python 3.12.16 / SymPy 1.14.0. Two byte-identical runs of 313 exact assertions; code SHA256 1de03836c72355abd43cf7ca88db8dffc1c1737191cefc23e50ef03e41de4cde; stdout SHA256 9b111e5c6c8d6bb43e031fab998bc0028636906324ed1bd1c7385ee0361390bf. Author self-check only; no independent verdict yet.

## 4. Assumption audit and next test

Supplied: finite standard QM, established conditional six-slot stock/Gram model and cut, full stock and signed phase constraints, candidate anchor/plane, T, rank-(1,2) stratum. Derived: exact elimination of common phase including coupled residual terms, smaller semialgebraic feasibility problem, constructive lift and necessary determinant equality (not PSD-only). No new supplied coupling, external trigger, ordering, time, physical receiver selection, empirical event, adopted change, C3 or materially new security implication. [272–274] and this result reduce orientation for all surviving ranks but do not show calibrated silent anchors exist or are excluded. Strongest falsifier: passing q with no original completion or an original completion contradicting the tests. Next: derive constraints on actual admissible anchor data and T that imply feasibility/exclusion, or exhibit full exact calibrated silence; avoid further orientation algebra unless decisive for that question.
