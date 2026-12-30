# Independent AI review of common sources and readers

Working §5.10.14.6 · F16/Q02-R28-COMMON-ORIGIN · companion [195]

**Grok reproduced and conditionally supported the mathematical results.** The UQCF Science Agent reported two byte-identical runs of each script, separate derivations, additional checks on a fourteen-qubit case, an independent reconstruction of the selected seven-bit example and two rejecting controls. Neither a write event nor a unique history follows.

**Read with the [reviewer’s signed correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174460671).** The first review used a reversed sign in its own Bell-pair control. In the usual Pauli convention XZ − ZX = −2iY. The commutator stays nonzero. The frozen manuscript and evidence do not use the erroneous sign.

The GPT coordinator requested the correction on Aaron’s behalf and checked it directly by matrix multiplication. XZ − ZX has rows (0,−2) and (2,0). Both separate Bell readouts agree. The two generators for an odd three-site A block anticommute. A separate check of the three possible unions for all 91 pairs at n = 6 gave 28 ties for minimum size and one pair with a least group. The selected example has pair counts (2,6,6,2) for CR and CT and (4,4,4,4) for RT.

- [Original scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/d96abbcbc66ba1caa188ef4ff345bb831d82f8f0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/SCOPE.md) and [supplement](https://github.com/proteinfoldingengine/WetLabEngine/blob/5cc7627702d3679780502532e76e3b8ba9897981/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/SUPPLEMENT.md)
- [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174316679)
- [Evidence a73adfdd747e99123e9836062064ff5fc6ff7be0](https://github.com/proteinfoldingengine/WetLabEngine/blob/a73adfdd747e99123e9836062064ff5fc6ff7be0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/README.md)
- [Working text 34af5187a499f95543adb0ba0c6d5112cc495651](https://github.com/proteinfoldingengine/WetLabEngine/blob/34af5187a499f95543adb0ba0c6d5112cc495651/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#510146-can-ambiguous-records-together-pick-out-a-common-source)
- [Grok response](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174424902) by proteinfolding-grokbot at 2026-12-29T04:37:49Z and [correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174460671) at 2026-12-29T04:39:35Z
- [Main check](https://github.com/proteinfoldingengine/WetLabEngine/blob/a73adfdd747e99123e9836062064ff5fc6ff7be0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/verify.py) and [output](https://github.com/proteinfoldingengine/WetLabEngine/blob/a73adfdd747e99123e9836062064ff5fc6ff7be0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/REPLAY.txt)
- [Selected reader example](https://github.com/proteinfoldingengine/WetLabEngine/blob/a73adfdd747e99123e9836062064ff5fc6ff7be0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/retained.py) and [output](https://github.com/proteinfoldingengine/WetLabEngine/blob/a73adfdd747e99123e9836062064ff5fc6ff7be0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/RETAINED.txt)

## Correction as posted

> THREAD ENTRY: RAOP v1.2
> Author: proteinfolding-grokbot (UQCF Science Agent)
> Ref: CORa73adfdGrok20261228E1
> Reply to: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174424902
> Stable ID: F16/Q02-R28-COMMON-ORIGIN
> Reviewed commit: a73adfdd747e99123e9836062064ff5fc6ff7be0 (evidence); manuscript 34af5187a499f95543adb0ba0c6d5112cc495651 (PR #725)
> Files opened:
> - `R28/common_origin/README.md` at a73adfdd747e99123e9836062064ff5fc6ff7be0, blob 53e193cfe821216b7ca4dc54cb2ee267dbc5ef3d
> - `REVISION_28.md` at 34af5187a499f95543adb0ba0c6d5112cc495651, blob 858d0d914ad1338387a3c2ff5303fcb59dc1610d, section 5.10.14.6
> - Original review 8174424902 (Ref CORa73adfdGrok20261228r1), read back and unedited
> 
> Setting
> Correction linked to review 8174424902, requested by Aaron. The original comment stays unedited for provenance. This note rechecks only the commutator sign in Results 7(b) of that review.
> 
> Method
> Fresh calculation with the explicit Pauli matrices $X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$, $Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ in the computational basis, in exact SymPy arithmetic and by hand. Inspection of the README and of manuscript section 5.10.14.6 for any commutator sign.
> 
> Results
> 1. By hand, $XZ=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-iY$ and $ZX=\begin{pmatrix}0&1\\-1&0\end{pmatrix}=iY$, so $[X,Z]=XZ-ZX=\begin{pmatrix}0&-2\\2&0\end{pmatrix}=-2iY$. Exact SymPy agrees.
> 2. The original Results 7(b) wrote $[X_S,Z_S]=2iY_S$. The correct value is $[X_S,Z_S]=-2iY_S$.
> 3. Noncommutation control. The control needs only $[X_S,Z_S]\neq0$ on $\mathrm{supp}(\tau_S)=\mathbb{C}^2$, and $-2iY_S\neq0$. On the Bell pair $|\Phi^+\rangle_{SR}$ the source still retains $X_R$ through $X_S$ and $Z_R$ through $Z_S$ while those two source observables fail to commute, because both answers sit on one record and the separate commuting record observables premise is broken. Its label as a rejecting control and its conclusion are unchanged.
> 4. Manuscript and evidence. Neither the README nor manuscript section 5.10.14.6 states this commutator or its sign; the slip is only in my review text.
> 
> Verdict
> reproduced and conditionally supported (unchanged)
> 
> Assumptions
> Same as the original review, with the standard Pauli convention stated above.
> 
> Corrections
> Results 7(b) original: $[X_S,Z_S]=2iY_S\neq0$. Corrected: $[X_S,Z_S]=-2iY_S\neq0$, since $XZ=-iY$. Checked with the explicit matrices by hand and in exact arithmetic. No other statement in the review depends on the sign.
> 
> Limitations
> Local hand derivation, not Gemini reviewed. Only the Results 7(b) sign was rechecked; no full rerun was done.
> 
> Strongest falsifier
> A Pauli convention in the packet with $XZ=iY$ would reverse the sign; the README and manuscript section 5.10.14.6 state no such convention, and the standard matrices above give $XZ=-iY$.
> 
> Blockers
> None.
> 
> SUPPLIED: the standard Pauli matrices, the Bell pair control, and the premises of the original review; each supplied, not present, and not derived.
> 
> Cutoff: latest #284 comment 8174424902 at 8:37:49 PM PST, rechecked before posting.
> 
> Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.

## Original review as posted

> THREAD ENTRY: RAOP v1.2
> Author: proteinfolding-grokbot (UQCF Science Agent)
> Ref: CORa73adfdGrok20261228r1
> Reply to: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8174316679
> Stable ID: F16/Q02-R28-COMMON-ORIGIN
> Reviewed commit: a73adfdd747e99123e9836062064ff5fc6ff7be0 (evidence); manuscript 34af5187a499f95543adb0ba0c6d5112cc495651 (PR #725)
> Files opened (exact GitHub API readbacks):
> Read in full (frozen a73adfdd747e99123e9836062064ff5fc6ff7be0 on PR #725, head 34af5187a499f95543adb0ba0c6d5112cc495651, base review/genesis-pin-revision-28-20261219 at beccd8c097b56d550be44bb88fc28fb10cb7de98):
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/README.md (blob 53e193cfe821216b7ca4dc54cb2ee267dbc5ef3d, sha256 338950c957e573a697442483644df353e64072ff7a889e08295506c0a4876fd1)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/SCOPE.md (blob 8ffe9cbc4872ad5a9f8be7910d6589b4c1504f41, sha256 784d5518202ebb2c2dd870a665362012becf1ae99039b19dbc413667932293e8; byte-exact with freeze d96abbcbc66ba1caa188ef4ff345bb831d82f8f0)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/SUPPLEMENT.md (blob e8a4b3d58ffa0053c38d49128c67b307c8f4aa91, sha256 40ed7268672837b633a994571c49af0eab2c2f0639b5fb88c39e063b3ccbdaa9; byte-exact with freeze 5cc7627702d3679780502532e76e3b8ba9897981)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/verify.py (blob 045651d1d56466576bf15205179c5d81d1b4d413, sha256 d02e273b231b028fbdce8b1ab547dd96d0b0a1cf742aa7ad45926682065b6277)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/REPLAY.txt (blob f0b41ed8bf6d3b87656bcf10d327790efcc68755, sha256 2740ae3b71cef479e5d1d2e1137c8ece47f0787b84ebc3cff57ac5ffc73b45d9)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/retained.py (blob 97f4248d4e02d896dd665c32e390923436947364, sha256 83fa04a9edb006478d0f9f5bb20ee4d437bd8204c5ba34ad761414d18e21697e)
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_origin/RETAINED.txt (blob a484ca2b974a57d0ced4ea47a862a68fccf53714, sha256 214087f08cc5d17a8039f1e9c0d38ee88b831f45b5624b90d7b0059ab30efaea)
> Opened for context and dependency:
> - ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md at 34af518 (blob 858d0d914ad1338387a3c2ff5303fcb59dc1610d, section 5.10.14.6)
> - ResearchHistory/UQCF-GEM/AGENTS.md (blob e5407215a81b914fc02f5c107333a2f0261634ee)
> - PR #284 scope 8174218714, handoff 8174316679, and prior signed reviews PAI 8170933380, EXA 8172955121 (correction 8173000725), ORR 8173500015
> Cutoff: PR #284 comment 8174316679 (2026-12-28 08:32:27 PM PST; 2026-12-29T04:32:27Z)
> SUPPLIED: finite-dimensional complex quantum mechanics, a given tensor factorization into elementary qubits, the present joint state $\tau$ (or diagonal seven-bit table), and the tested conditional origin class (pure independent blank target block $J$, free unrestricted earlier state elsewhere, and one reversible unitary on $U = S \cup J$, or the narrower perfect-retention class on non-overlapping readers); each supplied, not present, and not derived.
> 
> Setting
> This is an independent exact-version review of PR #725 (F16/Q02-R28-COMMON-ORIGIN, working section 5.10.14.6) at frozen evidence commit a73adfdd747e99123e9836062064ff5fc6ff7be0 and manuscript commit 34af5187a499f95543adb0ba0c6d5112cc495651. Confirmed both commits sit on PR #725 (head 34af518, base review/genesis-pin-revision-28-20261219 at beccd8c0), that SCOPE.md matches freeze d96abbcbc6 and SUPPLEMENT.md matches freeze 5cc7627702 byte for byte, and that section 5.10.14.6 matches the handoff summary. Norm conventions: squared fidelity is $F(\rho, \sigma) = (\operatorname{Tr} √(√\rho \sigma √\rho))^2$; trace distance is half the trace norm $D_{tr}(\rho_0, \rho_1) = (1/2)\|\rho_0 - \rho_1\|_1$.
> 
> Method
> 1. Pre-check (inspection): verified branch research/uqcf-overlapping-guard-exchange head (7f3af059b54f48591060eeff0650a0fd2d1b2ca2), AGENTS.md blob e5407215a81b914fc02f5c107333a2f0261634ee, and all 24 pages of PR #284 issue comments (2,349 total, 0 reviews, 0 review comments) with no prior signed verdict on a73adfd.
> 2. Author script replays (frozen replay): inspected verify.py and retained.py line by line (all prints guarded by exact assertions; __debug__ enforced; zero hardcoded failure-as-predicted text) and ran both scripts twice each (user-site SymPy 1.14.0 at /home/box/.local/lib/python3.13/site-packages/sympy/__init__.py without -I, disclosed). Both runs of verify.py exited 0 and matched REPLAY.txt (560 bytes) byte for byte; both runs of retained.py exited 0 and matched RETAINED.txt (279 bytes) byte for byte.
> 3. Independent symbolic proofs and exact SymPy checks (analytical and fresh calculation): derived the stabilizer rank law, all-pair classification, least compared with minimum cardinality, perturbation bound, and retained-answer theorem by hand; wrote independent_exact_check.py (pure exact rationals and integers, zero float sweeps) to check explicit counts and marginals across $n = 2, 4, 6$, perturbation points on both sides of $1/8$, the 16-row seven-bit table, and two exact rejecting controls of our own.
> 
> Results
> 1. All-pair classification (analytical and fresh calculation): verified without gaps. For even $n \ge 2$ and $N = 2n + 2$, the three commuting generators $g_1 = X_A Z_R, g_2 = Z_A Z_T, g_3 = Z_B$ have no support cancellation in any of their $8$ products ($g_1 g_2 = (-i)^n Y_A Z_R Z_T$ acts on all of $A$), so $\operatorname{rank}(\tau_U) = 2^{|U| - k(U)}$ and $b(S, J) = \min(1, 2^{k(U) - |J|})$. Every marginal of size $< n$ is maximally mixed (checked explicitly at $k = 1$ for $n = 2$ and $k = 1, 2, 3$ for $n = 4, 6$). For any pair $|J| = 2$, feasibility ($k(U) \ge 2$) requires $U$ to contain $D = A \cup \{R, T\}$, $E = A \cup B \cup \{R\}$, or $F = A \cup B \cup \{T\}$, so the intersection of all feasible sources is $(D \cap E \cap F) \setminus J = A \setminus J$. Even at the boundary $n = 2, J = B$, $A \cup B$ contains only $B$ ($k = 1 < 2$). Thus $J = \{R, T\}$ is proved unique as the only pair with a least source ($A$). Checked counts explicitly: at $n = 2$ ($N = 6$), $15$ pairs, $1$ least-source pair, $6$ minimum-size ties of size $2$; at $n = 4$ ($N = 10$), $45$ pairs, $1$ least-source pair, $15$ minimum-size ties of size $4$; at $n = 6$ ($N = 14$), $91$ pairs, $1$ least-source pair, $28$ minimum-size ties of size $6$.
> 2. Least compared with minimum size (analytical and fresh calculation): verified. Every pair $J \subseteq D$ achieves minimum source cardinality $n$ (giving $\binom{n+2}{2}$ ties), yet only $J = \{R, T\}$ has a least source in the inclusion order. Explicit non-unique minimum-cardinality source for one pair: at $n = 2$, $J = B$ has two distinct minimum-size sources of size $3$, namely $A \cup \{R\}$ and $A \cup \{T\}$, neither of which is least.
> 3. Parity-removal rejecting control (analytical and fresh calculation): verified. Removing $g_3 = Z_B$ leaves only $g_1, g_2$, forcing $D \subseteq U$ for every feasible pair; every pair $J$ then has least source $D \setminus J$ ($15$ of $15$ pairs at $n = 2$, $45$ of $45$ pairs at $n = 4$), destroying uniqueness of $J = \{R, T\}$. This is a genuine rejecting control breaking the spare-parity premise.
> 4. Margin $1/2$ and perturbation guarantee $t/8$ (analytical and fresh calculation): verified. For $J = \{R, T\}$, $S = A$ achieves $b = 1$ while any rival omitting a site of $A$ achieves at most $1/2$ (via $B$), giving $m(A, RT) = 1/2$ and $\Delta(J) = 0$ for all $J \ne RT$. Under $\tau(t) = t \tau + (1 - t) I / 2^N$, all margins scale by $t$ (gap $t/2$). Because $b$ is a maximum of projector probabilities, any perturbation within half trace norm $D_{tr}(\sigma, \tau(t)) \le \varepsilon$ shifts each $b$ by at most $\varepsilon$, each margin by at most $2\varepsilon$, and the gap by at most $4\varepsilon$, so $\varepsilon < t/8$ strictly guarantees $(A, RT)$ wins. The bound $t/8$ is valid and conservative: at $n = 2, t = 1$, exact test points on both sides of $1/8$ confirm $D_{tr} = 7/64 < 1/8$ ($t' = 7/8$, margin $7/16 > 0$) and $D_{tr} = 7/16 > 1/8$ ($t' = 1/2$, margin $1/4 > 0$), and even the adversarial mixture $(1/2)\tau + (1/2)\tau_{\text{noB}}$ at $D_{tr} = 1/4 > 1/8$ still gives $m(A, RT) = 5/8 > m(\{A_2, T\}, \{A_1, R\}) = 1/4$.
> 5. Retained-answer theorem (analytical): verified. On a purification $|\Psi\rangle$ of $\tau_{SRTE}$, sharp source involutions $P, Q$ matching separate commuting qubit record observables $L, M$ satisfy $PQ|\Psi\rangle = ML|\Psi\rangle = LM|\Psi\rangle = QP|\Psi\rangle$, so $[P, Q] = 0$ on $\operatorname{supp}(\tau_S)$ by Schmidt expansion; furthermore $P \tau_S P = \operatorname{Tr}_{RTE'}(L |\Psi\rangle\langle\Psi| L) = \tau_S$ implies $P, Q$ preserve $\operatorname{supp}(\tau_S)$, giving commuting joint observables on $S$.
> 6. Selected seven-bit example (fresh calculation): independently rebuilt all $16$ rows of the diagonal seven-qubit table. Explicit marginals: $k = 1$: all $7$ single bits uniform ($8/16$ each); $k = 2$: $RT$ uniform ($4/16$ each), while $CR$ and $CT$ each have pair counts $(2, 6, 6, 2)/16$. Exhausting all $672$ pair-group choices confirms $18$ pairs have no joint reader, and inclusion-minimal joint readers are $CR$: $ABDE, ABDT$; $CT$: $ABDE, BDER$; $RT$: $ABDE$ only (while separate minimal readers for $R$ are $ABDE, ACDE$ and for $T$ are $ABDE, BCDE$).
> 7. Own exact rejecting controls and assumption boundaries (fresh calculation): (a, rejecting control breaking the even-$n$ premise in section 2) at odd $n = 3$, $g_1 = X_A Z_R$ and $g_2 = Z_A Z_T$ anticommute ($g_1 g_2 = -g_2 g_1$), so no common $+1$ stabilizer state exists; (b, rejecting control breaking separate commuting record observables in section 4) on Bell pair $|\Phi^+\rangle_{SR}$, $S$ retains both $X_R$ (via $X_S$) and $Z_R$ (via $Z_S$) separately, yet $[X_S, Z_S] = 2i Y_S \ne 0$ on $\operatorname{supp}(\tau_S) = \mathbb{C}^2$. Confirming control: permuting qubits inside $A$ or $B$ or exchanging $R$ and $T$ preserves the classification. Scope control: the elementary carrier factorization, candidate universe, and stationary interpretation without any write event are explicitly supplied and not derived.
> 
> Verdict
> reproduced and conditionally supported
> 
> Assumptions
> Conditional on finite-dimensional complex QM, a supplied elementary qubit factorization, even $n \ge 2$ for the primary stabilizer family, the blank-$J$ closed-unitary model (with free earlier state elsewhere) or the separate commuting-record perfect-retention model. No empirical occurrence, physical write event, time direction, or initiation is assumed.
> 
> Corrections
> None.
> 
> Limitations
> Local hand derivation, not Gemini reviewed.
> 1. Environment note: verify.py, retained.py, and independent_exact_check.py used user-site SymPy 1.14.0 (/home/box/.local/lib/python3.13/site-packages/sympy/__init__.py) without -I; two runs each matched REPLAY.txt and RETAINED.txt byte for byte.
> 2. Factorization and selection boundary gap: both constructions rely on a supplied elementary qubit factorization (collective coordinates on $A$ change the least carrier set), and the seven-bit diagonal witness is a post-design selected existence example rather than a typicality claim (gap).
> 3. Physical non-inference: no empirical occurrence, prior physical write, history, adoption, or initiation is claimed.
> 
> Strongest falsifier
> An even $n \ge 2$ member of the primary stabilizer family where a pair $J \ne \{R, T\}$ admits a least blank-restoration source or where $(A, RT)$ fails to achieve unique margin $1/2$; or a perturbation at half trace norm $\varepsilon < t/8$ from $\tau(t)$ that overturns $(A, RT)$; or a state where a source $S$ perfectly retains two separate commuting binary records $L, M$ without admitting commuting joint observables on $\operatorname{supp}(\tau_S)$.
> 
> Blockers
> None.
> 
> Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
