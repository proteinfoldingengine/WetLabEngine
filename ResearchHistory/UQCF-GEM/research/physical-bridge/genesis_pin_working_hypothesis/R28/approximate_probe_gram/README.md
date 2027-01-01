# F16/Q02-R28-APPROXIMATE-PROBE-GRAM

2027-01-01 UTC. Conditional extension of #811, evidence e9b0d93c4ffe33b4c8bdf5597cc50f805cf2166c; signed independent review https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8282290871 (reproduced and conditionally supported; no correction required). Working #395 f37cb7186927de0d9221b2aaf83d525988f8b482. Scope 5dd676f2bda79e5e0191a16822b7d8477dcb7b08. No numbered closure.

## Theorem: simultaneous approximate probe and approximate stationarity

In the same finite supplied four-label source and memory division, let rho be any joint density, sigma=Tr_S rho, r=rank sigma, rho_i=rho_ii, p_i=Tr rho_i>0, W any global unitary. Let v=(e0,e1,(e0+e1)/sqrt2,(e0+i e1)/sqrt2), H_ij=v_i* v_j, A_i=W_ii (diagonal memory block). Define G_ij=Tr sigma A_i* A_j and epsilon=max_ij |G_ij-H_ij|. These are precisely the 16 selected output coefficients of the same-marginal product probe, with transpose convention as in #811. This criterion permits arbitrary other output entries, source-label leakage, and arbitrary global W. A full probe close in any norm that bounds these coefficients also satisfies this criterion. No assertion that these coefficients by themselves identify an arbitrary approximate channel.

Write D=||W rho W* - rho||_1/2, a=1+sqrt2, E=3a^2 sqrt(epsilon)+5epsilon. Then

D >= max(0, (1/r-sum_i p_i^2)/(4(1-p_min)) -4sqrt(epsilon)-2epsilon-3E/(1-p_min)).

In particular for uniform labels r<=3, D >= max(0,1/36-(4+12a^2)sqrt(epsilon)-22epsilon). At epsilon=10^-8 this certifies D>=0.020383445228 (2.0383% trace distance), at epsilon=10^-7 still positive. No optimality claim. This extends the weighted #811 bound at zero error; the exact-probe unweighted bound remains separately valid. No lower bound on individual nonzero eigenvalues is used.

## Proof

Put S=sqrt(sigma). Each A_i is a contraction. delta_i=Tr sigma(I-A_i* A_i)=1-G_ii lies in [0,epsilon]. Let C_1=A_1, C_2=A_2, C_3=(A_1+A_2)/sqrt2, C_4=(A_1+i A_2)/sqrt2. The ideal Gram annihilates the linear relation vectors; expanding the weighted squared Hilbert-Schmidt residual gives ||(A_i-C_i)S||_2^2 <= a^2 epsilon for each i (sum absolute relation coefficients <=a). Denote e=a sqrt(epsilon). Also ||A_i S||_2<=1 and ||C_i S||_2<=sqrt2. By the trace-norm product inequality, ||S(C_i* C_i-A_i* A_i)S||_1<=a e. Write X=A_1* A_2. The C_3 and C_4 identities express their squared norms as (A_1*A_1+A_2*A_2)/2 plus Re X or minus Im X, respectively. Since each sandwiched diagonal deficit is positive of trace <=epsilon, both ||S Re(X) S||_1 and ||S Im(X) S||_1 are <=a e+2epsilon. Thus ||S X S||_1<=2(a e+2epsilon).

For every pair i,j, telescope A_i*A_j-C_i*C_j as A_i*(A_j-C_j)+(A_i-C_i)* C_j. After sandwiching by S its trace norm is <=a e. In C_i*C_j-H_ij I the diagonal deficits contribute <=epsilon, since sum of absolute matched coordinate products <=1 by Cauchy-Schwarz. The sum of absolute cross-coordinate coefficients is also <=1; the cross terms X,X* contribute <=2(a e+2epsilon). Consequently ||S(A_i*A_j-H_ij I)S||_1<=E. This argument is in the supplied original ray order; simultaneous relabeling carries the relation vectors with the rays.

Define b_i=A_i rho_i A_i*, l_i=Tr(rho_i-b_i)>=0, t_i=||rho_i-b_i||_1/2. Since 0<=rho_i<=sigma, sum_i l_i<=4epsilon. The same domination gives contractions F_i with sqrt(rho_i)=F_i S (take inverse on the support), hence sqrt(rho_i) Y sqrt(rho_j)=F_i S Y S F_j*. For any pair, compare the squared Hilbert-Schmidt norms of sqrt(rho_i) A_i*A_j sqrt(rho_j) and H_ij sqrt(rho_i)sqrt(rho_j). Each norm is <=sqrt(p_i p_j), their difference has Hilbert-Schmidt norm <=E by the sandwich bound. Therefore

|Tr b_i b_j - |H_ij|^2 Tr rho_i rho_j| <= 2sqrt(p_i p_j) E.

Summing over six pairs gives at most 3E because (sum sqrt(p_i))^2<=4.

To relate the actual arbitrary W to diagonal blocks without assuming exact diagonal probes, put L=diag(A_i). It is a contraction. If Pi_i is the i-th source projector, ||(W-L)Pi_i sqrt(rho)||_2^2=l_i<=epsilon by unitarity. Triangle inequality gives ||(W-L)sqrt(rho)||_2<=4sqrt(epsilon). Factoring the difference of W rho W* and L rho L* into two products gives half trace norm <=4sqrt(epsilon), since both factors W sqrt(rho), L sqrt(rho) have norm <=1. Mathematical block pinching and triangle inequality yield sum t_i<=D+4sqrt(epsilon).

For Hermitian T of trace l>=0, |Tr T F|<= (||T||_1+l)/2 for any effect 0<=F<=I. Telescope Tr rho_i rho_j-Tr b_i b_j; the two terms are bounded by p_j(t_i+l_i/2) and p_i(t_j+l_j/2). Summing and using the preceding approximate overlap bounds gives

Lw=sum_{i<j}(1-|H_ij|^2)Tr rho_i rho_j <= (1-p_min)(D+4sqrt(epsilon)+2epsilon)+3E.

But every distinct |H_ij|^2<=1/2, sigma=sum rho_i, Tr sigma^2>=1/r and Tr rho_i^2<=p_i^2, so Lw>= (1/r-sum p_i^2)/4. Combining proves the claim. All inequalities use full matrices and no eigenvalue gap. If only an upper bound r on rank is supplied the bound remains valid.

## Boundary and falsification

This is a tradeoff between two counterfactual comparison defects, not an act of nature minimizing either. The exact rank-four stationary witness from #810 remains admissible, including a coherent pure joint state, with the same labeled operators and every finite static word unchanged in a never-invoked account. Identity yields D=0, epsilon=1 (the orthogonal pair has ideal zero but identity multiplier one). Thus identity is excluded only by an independently demanded sufficiently accurate probe, not by information itself. Unitarity supplies the full inverse on all matrices, not merely equality of spectra; neither the probe channel nor an operation's invocation is established physically. No new dynamics, time, trigger, physical partition or objective is derived. The partition, four labels/rays, same marginal counterfactual probes, finite dimensions, positive weights and candidate global unitary remain supplied. Next falsifier: any arbitrary finite W and joint density satisfying the stated rank and probe coefficient error with D below this bound, or an independently justified requirement that the probe actually occurs. Standard matrix inequalities applied to this conditional problem; no scientific priority claim. Independent review pending.
