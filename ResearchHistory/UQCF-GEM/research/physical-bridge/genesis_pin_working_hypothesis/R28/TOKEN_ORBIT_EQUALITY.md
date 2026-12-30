# F16/Q02-R28-TOKEN-ORBIT-EQUALITY
RAOP v1.2 · 2026-12-23 UTC. Exact conditional finite-QM result; independent review pending. [259] ccdab2c616efa71afa7bb55237e07a400fbef150 and [260] 10ab8120d98c33689496dda67a83e9059549f8dc (both independently supported). 
## Question and premises
[260] rules out representation of the relative scalar from all selected-token expectations on the **entire** normalized occupied support. Does it also rule out equality-only identification when the first full RO state is fixed? No: a different exposing functional, available as a signed finite combination of the inherited family, distinguishes the relative spectral projector on the first-equality orbit. The individual token selections are supplied settings, not a new measurement mechanism, partition, receiver or actual native trigger.

Retain V full rank, B0, B1, R/P/O cut, z,x,u coordinates, tag overlap eta=1/sqrt(3), same alternate T and first complete visible equality R0'=R0 from [259–260]. Logical order x,u and pointer order z,x,u. Normalized token q is the existing PR358/365 stock projector on coherent R, with contraction 3<token(q)|W = vec((I+[q])/sqrt(2)) in coefficient slots. The probabilities p_q are **unconditional Born probabilities of that projector on the normalized visible state**, before the stored selected-branch factor 3; the PR365 density of the scaled selection is 9 p_q. No claim the archive independently measured the required comparisons. Global isometry is used for physical alternatives and the prior consequence J; the implication below is stronger in that it works on the whole first-equality unitary orbit before imposing global Gram.

## Finite inherited-token witness
For unit q define K=I+[q] (without 1/sqrt(2)). Put k=(K_{p,i})_{i=x,u;p=z,x,u}, a column of the six ordered entries. The compressed effect 18 V† (|token(q)><token(q)|⊗I_O)V is H(q)=(conj(k) k^T)∘O, where O_{ip,jr}=<t_i|t_j> and t_x=n,t_u=z. For each pair e,f in (z,x),(z,u),(x,u), average H over q=(e+phase f)/sqrt(2) with phase in {1,-1,i,-i}. Call these averages H_zx,H_zu,H_xu. Along with H(z),H(x),H(u), all six have only diagonal entries and an off-diagonal conjugate pair (slot x,x and slot u,u, indices 1 and 5 in zero-based order). The following table specifies the full matrices; cross column is the entry divided by eta. Expansion of K and four-phase cancellation proves the table.

| H | diagonal in order (xz,xx,xu,uz,ux,uu) | cross / eta |
|---|---|---|
| z | 0,1,0,0,0,1 | 1 |
| x | 0,4,0,0,0,1 | 2 |
| u | 0,1,0,0,0,4 | 2 |
| zx | 1/4,9/4,0,0,0,1 | 3/2 |
| zu | 0,1,0,1/4,0,9/4 | 3/2 |
| xu | 0,9/4,1/4,0,1/4,9/4 | 9/4 |

With weights w=(-1009/45,2/5,-2/9,28/9,28/5,4), define H*=sum w H. Its cross entries cancel exactly and H*=diag(D,(9/5)D), D=diag(7/9,5/9,1). Thus H* is positive on coefficient space but does not represent [260]'s A⊗I and need not be a positive physical R-only operator. It defines a signed statistic T(rho)=18 sum w pbar_q on states supported by V, using 15 stock token settings (three single rays and 12 pair rays) and averaging as above. Equality of all 15 probabilities implies equality of this single combined statistic; one signed statistic is sufficient. No optimality of counts or weights.

## Relative spectral exposure
Put a=9/14, b=5/14, c0=-sqrt(3)/7, c1=-3/7, gamma=c0/sqrt(ab)=-2/sqrt(15). Choose L=diag(sqrt a,sqrt b) [ [1,1],[-1,1] ]/sqrt(2) diag(sqrt(1-gamma),sqrt(1+gamma)), A=L⊗I. Then B0=LL†. In whitened coordinates C=A^-1(B1⊗I)A^-†=diag(lambda+ I3,lambda- I3), lambda+=(1-c1/sqrt(ab))/(1-gamma), lambda-=(1+c1/sqrt(ab))/(1+gamma), Delta=lambda+−lambda->0. From full rank and first equality, alternate coefficient covariance N1'=A U C U† A† for some U∈U(6); P=diag(I3,0), P'=UPU†, d=3−Tr(PP')≥0.

The whitened exposing matrix is S=A†H*A=diag(a(1-gamma)D,a(1+gamma)D). There is a **strict** gap from the smallest eigenvalue on P to the largest eigenvalue on I-P:
g=a[(1-gamma)(5/9)−(1+gamma)]=2/sqrt(15)−2/7>0.
For any rank-three P', let X=P−PP'P≥0 on P and Y=(I−P)P'(I−P)≥0 on I−P. Both have trace d. The cross sectors contribute zero to Tr[S(P−P')]. Therefore
    Tr[S(P−P')]=Tr[S_+ X]−Tr[S_- Y] ≥ g d.
Consequently
    T(R1)−T(R1') = Delta Tr[S(P−P')] ≥ Delta g d ≥0.
Equality of T (and thus of the 15 stock probabilities) forces d=0, P'=P, hence R1'=R1. This is an exposed equality on a constrained orbit, not reconstruction of d or E on all states. Conversely full equality implies all stock probabilities equal. This does not contradict [260]. No new calibrated F_R is required for the secondary comparison in this conditional sense.

If all 15 probabilities differ by at most eps, 0≤d≤(18*1609/45)eps/(Delta g), since sum |w|=1609/45. More directly d≤(T(R1)−T(R1'))/(Delta g). Substitute this upper bound in [259]'s nonsharp J floor at B0: J≥(17/4032) max(0,1−2 sqrt((T(R1)−T(R1'))/(Delta g)))². A gap <Delta g/4 excludes complete silence under [259]'s physical diagnostic and isometry premises. This error bound is sufficient, not sharp; the unweighted individual error coefficient is large.

## Controls and failure boundaries
* Identity and common pointer-slot gauge (synthetic alternate with exact global Gram I2) preserve both visible states and have zero deficit. No mandatory change. Co-permutation preserves trace gaps if all projectors, effects and reference coordinates are carried together.
* Cross-sector rotation with cosine 3/5, sine 4/5 between relative z slots preserves first equality, relative spectra, rank and d=16/25. Exposing deficit strictly positive; global Gram is not I2, so rejecting enlarged-orbit control, not a physical alternate.
* Remove first equality: [258]'s independently supported separate globally isometric R1-preserving silent construction then preserves all secondary token probabilities but J=0 for that reference. This is a physical conditional counterexample to deducing the positive consequence from secondary token equality alone. Also on unrestricted support, N1=B1⊗I plus eps(|x,u><x,u|−|u,x><u,x|), eps=1/100, stays positive (lambda_min(B1)=1/2−sqrt(10)/7>eps), normalized since G diagonals coincide. All stock expectations agree (Hermitian paired-slot equality for every q) but full state differs by full rank of V. This latter example is a mathematical supported-state control, not asserted globally isometric. Repeating B0 gives Delta=0 and no relative distinction.
* Source occurrence: direct upstream.py, joint.py, README at PR365 728d6aab select the supplied q and compare normalized pointer/old outcomes; they use factor 3 in selection, and do not independently calibrate first RO equality or compare these fifteen exact unconditional stock probabilities between common isometric alternatives. The witness is assembled from existing mathematical effect family, not an actual enacted simultaneous receiver or operation. The scalar may require several settings and classical comparison; no reference-angle, partition, or accessibility derivation, no physical onset, no new coupling, no empirical validation, no C3 or security weakness.

## Scope, verification and next test
Prospective scope file records earlier exact symbolic exploratory algebra before freezing deterministic controls. The exact verifier reconstructs the original nine matrices and 15 token contractions, checks six compressed table matrices, witness and spectral gap, first-equality examples with Gram rejection and co-permutation, unrestricted opposite-slot control, and repeated prior. No random seeds or numerical search. Proof establishes the general implication via spectral inequalities, not exhaustive enumeration. Independent review requested only after exact evidence freeze and working manuscript readback.
Next: determine whether any inherited actual operation supplies the first full equality (or weaker independently forced sufficient condition) and the stock-token comparison without prescribing common reference/cut/selection. Falsifier: exact admissible first-equality orbit point with equal T and d>0, or a mismatch in the inherited token compression/normalization. 

Scope: https://github.com/proteinfoldingengine/WetLabEngine/blob/74381e9a8af5a0d6d044e98ae53e591c580b42f1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/TOKEN_ORBIT_EQUALITY_SCOPE.md. Replay command `python -u token_orbit_equality.py`, SymPy 1.14.0. Two runs byte-identical (81 assertions each). Verifier SHA256 ba7351fc87087eb712b9f57482e4643ae627fc7b790c515b67b61fca43365944; replay SHA256 a5aec9af92768281a7c96beea8f986cc8ff61c6822eb1eb8f77152729853c240.