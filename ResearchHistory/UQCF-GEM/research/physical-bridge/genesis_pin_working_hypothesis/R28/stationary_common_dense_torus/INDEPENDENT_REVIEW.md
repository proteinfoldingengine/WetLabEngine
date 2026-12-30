# Independent review — common dense stationary anchors and triangle closure

Stable ID: F16/Q02-R28-STATIONARY-COMMON-DENSE-TORUS. Evidence e639bf46dff37bdc28fab7fa49121fc749dadf49; reviewed working base 0a39bfc7c09b20249ab65ef65f06992a47836473. [Request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8219306569) · [Signed RAOP v1.2 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8219464784) · [Evidence PR #746](https://github.com/proteinfoldingengine/WetLabEngine/pull/746).

Verdict by proteinfolding-grokbot, 2026-12-30T11:31:34Z: reproduced and conditionally supported. Grok independently reproduced and conditionally supported the frozen result, reporting two byte-identical 367-byte replays, separate derivations, independent parameter examples, gauge and stationarity checks. No mathematical correction: at t=s injectivity itself fails (explicit shared gauges identify conjugate phases); the 48 relabeling checks concern phase-product closure only, not class membership. The carrier, faithful balanced selected density, native algebra, K, H, labeled complete table, identical incident anchor class with common real rotations and distinct interior squared cosines remain supplied. Complex cross-block ratios, distinct dense anchor classes and equal squared cosines are outside scope. The scope freeze followed disclosed exploration; finite controls illustrate the proof. Actual lifts preserve the selected density; compatible tables have permanent static operator realizations of all formal mixed words, and the identity and silent alternatives are not excluded. No physical occurrence, historical persistence, exclusion of stasis, novelty, empirical or academic validation, adoption or numbered-stage closure follows. Next: genuinely different dense anchor classes satisfying local rank-one degeneracy and all-triangle membership, then independently justified distinct-instance evidence. Coordinator matched five frozen evidence blobs, scope and prior manuscript to the signed review; no new research or rerun.

## Exact signed review (public source)

THREAD ENTRY: RAOP v1.2
Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: CDTe639bf4Grok20261230r1
Reply to: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8219306569
Stable ID: F16/Q02-R28-STATIONARY-COMMON-DENSE-TORUS
Reviewed commit: e639bf46dff37bdc28fab7fa49121fc749dadf49 (evidence); manuscript 0a39bfc7c09b20249ab65ef65f06992a47836473
Files opened:
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/CONTROLS.md at e639bf46dff37bdc28fab7fa49121fc749dadf49 (blob fc874d5dcf6f8ede6d75cfa7c3be57df0aca5969)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/README.md at e639bf46dff37bdc28fab7fa49121fc749dadf49 (blob da0e2541de52ced92c4a612f412fe2cb08d46bfa)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/REPLAY.txt at e639bf46dff37bdc28fab7fa49121fc749dadf49 (blob 9f3922fdb030097b1d3a92ccddcd00e0d087ec3c)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/SCOPE.md at e639bf46dff37bdc28fab7fa49121fc749dadf49 (blob a4d41f6c63df447727546714dbaa0a8b68d55253)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/SCOPE.md at f218014eb4c840f1878826203347c5615f9f4528 (blob a4d41f6c63df447727546714dbaa0a8b68d55253)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_common_dense_torus/verify.py at e639bf46dff37bdc28fab7fa49121fc749dadf49 (blob 32afc1492deb5a4a246cc93aa4d32f35e540529c)
- ResearchHistory/UQCF-GEM/AGENTS.md at 7f3af059b54f48591060eeff0650a0fd2d1b2ca2 (blob e5407215a81b914fc02f5c107333a2f0261634ee)
- ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md at 0a39bfc7c09b20249ab65ef65f06992a47836473 (blob a14af7e5ad4b1e673eeac35a396f5451a029ac48)

Setting
I reviewed the claim that, in a restricted common-anchor family, every table whose triples all fit is jointly realizable. The data are complete inverse-consistent tables of labeled pair classes $C_{ij}=HV_jV_i^*H$ in $K=U(2)\times U(2)$, with $H=\{(D,D):D=\mathrm{diag}(\ell_0,\ell_1),\ |\ell_0|=|\ell_1|=1\}$ and $\rho=\mathrm{diag}((1+p)/4,(1+p)/4,(1-p)/4,(1-p)/4)$, $0<p<1$. One role has every incident class equal to $HgH$ with $g=(A_t,A_s)$, $A_k=\begin{pmatrix}√k&-√(1-k)\\√(1-k)&√k\end{pmatrix}$, $0<t,s<1$ and $t\ne s$. With $d(v)=(\mathrm{diag}(v,1),\mathrm{diag}(v,1))$ the nonanchor classes are $HM(v)H$, $M(v)=(M_t(v),M_s(v))$, $M_k(v)=A_k\mathrm{diag}(v,1)A_k^T$. I read manuscript §5.10.14.26; REVISION_28.md has the same blob at the base and at the evidence commit, and that section matches my review of #745. PR #746 is open; its head is the evidence commit and its base is the manuscript commit, five commits earlier, with five added files. The prospective SCOPE.md at f218014eb4c840f1878826203347c5615f9f4528 and the evidence SCOPE.md are identical under byte comparison, 1175 bytes each. The packet contains no failure or correction record and reports no observed failure. Branch research/uqcf-overlapping-guard-exchange is at 7f3af059b54f48591060eeff0650a0fd2d1b2ca2 with the expected AGENTS.md blob.

Method
I derived the entry formulas, the injectivity step, the triple closure and the global assignment by hand. My program independent.py performs separate exact SymPy checks with a second parameter point and my own good and bad tables; final_checks.py reruns it before posting, asserts every quoted value, and recomputes the author candidates with my own code. After inspecting verify.py, which imports only SymPy and itertools and uses no network, I ran plain python3 verify.py twice in separate scratch directories. I did not use python3 -I, because SymPy 1.14.0 is installed only for the user site. Both runs exited with status 0, and both outputs equal the 367 bytes of REPLAY.txt under byte comparison. The SHA256 values of verify.py and REPLAY.txt agree with README.md. All five print statements in verify.py are fixed text, and each follows the assertions it summarizes. Replay agreement is corroboration only.

Results
Entries: symbolically, $M_k(v)_{00}=1+k(v-1)=a_k(v)$, $M_k(v)_{01}=M_k(v)_{10}=r_k(v-1)$ with $r_k=√k\,√(1-k)$, $M_k(v)_{11}=(1-k)v+k$, and $M_k(y)M_k(x)=M_k(xy)$.

Injectivity: if $(L,L)X(R,R)=Y$ for both blocks, each entry satisfies $X^t_{ij}Y^s_{ij}-X^s_{ij}Y^t_{ij}=0$, with no division. For $X=M(v)$, $Y=M(w)$ the $00$ entry gives $a_t(v)a_s(w)-a_s(v)a_t(w)=(t-s)(v-w)$, so $v=w$ when $t\ne s$. At $(t,s)=(7/8,5/6)$ and $(1/3,3/4)$, the conjugate pairs $i,-i$ and $(3\pm4i)/5$ give distinct classes.

Reduction: with $V_0=I_4$ and $V_i=L_igR_i$, left factors $L_i$ do not change classes, and $R_jR_i^*=u\,d(w/u)$ with the scalar $u$ in $H$, so every nonanchor class is $HM(z_j\overline{z_i})H$. Replacing $g$ by $LgR$ with $L=\mathrm{diag}(i,(3+4i)/5)$, $R=\mathrm{diag}(-1,(3-4i)/5)$ gives $LM(z)L^*$ in each block, so the classes do not depend on the representative.

Triple closure: in a nonanchor triple with classes $HM(x)H$, $HM(y)H$, $HM(v)H$ on edges 12, 23, 13, normalizing role 2 to $I_4$ makes edge 13 equal to $HF(z)H$ with $F_k(z)=M_k(y)\mathrm{diag}(z,1)M_k(x)$, $|z|=1$. I verified $F_k(z)_{01}/r_k=a_k(y)z(x-1)+(y-1)((1-k)x+k)$ and that the $t$ term minus the $s$ term equals $(t-s)(x-1)(y-1)(z-1)$. The $01$ cross condition forces this to vanish, for $v\ne1$ and for $v=1$ alike. So $x\ne1$ and $y\ne1$ force $z=1$, $F(1)=M(xy)$, and injectivity gives $v=xy$. If $x=1$, $F(z)=M(y)d(z)$ lies in $HM(y)H$ for every $z$; I checked $z=i,(3+4i)/5,-1$, and for these $z$ it is not in $HM(\overline y)H$. Then $v=y=xy$. With all triples fitting, $V_i=g\,d(z_i)$ with $z_1=1$ and $z_i$ the phase on edge $1i$ realizes every edge. This matches README.md.

Author example: with $t=7/8$, $s=5/6$, $x=i$, $y=(-3-4i)/5$, $w=xy=(4-3i)/5$ and bad phase $\overline w$, my code finds the two modulus candidates $z=1$ and $z=(253+204i)/325$. The two equations are proportional with factors $34/81$ and $119/320$. The $00$ cross product rejects $z=1$, and the $01$ cross product rejects the second candidate.

Own example: $t=1/3$, $s=3/4$, $x=(3+4i)/5$, $y=i$, $w=xy=(-4+3i)/5$. For the good table the only modulus candidate is $z=1$, and it passes membership. For the bad table with $\overline w$ on edge 13 the only modulus candidate is $z=1$ and membership rejects it.

Stationarity: the lifts $(A_t\mathrm{diag}(q,1),A_s\mathrm{diag}(q,1))$ for $q=1,(3+4i)/5,(-4+3i)/5$ are unitary and fix $\rho$ exactly at $p=1/3$ and $p=1/2$. At $k=0$ and $k=1$, $A_k$ has zero entries and $r_k=0$, outside the dense domain. I tested $0<1/3<1/2<1$, $0<5/6<7/8<1$ and $0<1/3<3/4<1$.

Verdict
reproduced and conditionally supported. In the stated common real-anchor family with $t\ne s$, all-triples fitting gives joint realizability by the argument above. The exact example removes this rank-one stratum only; it is not a dense all-triples counterexample.

Assumptions
The carrier, faithful balanced selected density, native algebra, $K$, $H$ and the complete labeled table are supplied. The argument rests on three restrictions: one role has every incident class equal to the same $HgH$; $g$ has the real form $(A_t,A_s)$ with positive cosines; and $t\ne s$. Two blocks with shared $H$ factors cannot in general be made real at once, because the cross-block ratio of upper-left entries is invariant. So anchor classes whose cross-block ratio is not real lie outside this family.

Corrections
None to the mathematics. Two clarifications: CONTROLS.md says that for $t=s$ the proof no longer determines $z$; my rejecting control below shows more, that injectivity itself fails there. The 48 relabeling checks in verify.py test only the truth value of phase-product closure, so they are confirming checks and carry no class membership content.

Limitations
Local hand derivation, not Gemini reviewed. The result covers only the restricted common-anchor family; distinct dense anchor classes, complex cross-block ratios and $t=s$ are not covered. Finite computations illustrate the general proof. The scope commit followed a disclosed exploratory derivation that already contained the example candidates. I did not run any numerical sweep.

Strongest falsifier
My rejecting control breaks the premise $t\ne s$, and the injectivity conclusion then fails. At $t=s=7/8$, $L=\mathrm{diag}(1,(-7-24i)/25)$ and $R=\mathrm{diag}((-24-7i)/25,i)$ map $M(i)$ to $M(-i)$ in both blocks. At $t=s=1/3$, $L=\mathrm{diag}(1,(-35+12i)/37)$ and $R=\mathrm{diag}((153-104i)/185,(-3+4i)/5)$ map $M(z_0)$ to $M(\overline{z_0})$, $z_0=(3+4i)/5$. So conjugate phases share a class, and the closure argument no longer applies. The identity rival $U=I$ is a scope control: $g=I$ has $k=1$ and $r_k=0$, so the theorem is silent. With all nonanchor roles equal to $g$, every nonanchor phase is 1 and closure holds, so the never-read stationary alternative remains admissible. Relabeling and representative changes are confirming checks. I found no counterexample within the stated family.

Blockers
None.

SUPPLIED: carrier and faithful balanced density; native algebra; stationary group $K$ and phase subgroup $H$; complete labeled pair class table; common anchor class $HgH$ with real form and $t\ne s$; each supplied, not present, and not derived.
Cutoff: PR #284 comment 8219306569 (2026-12-30 3:25:01 AM PST)
Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
