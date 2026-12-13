# Actual closure boundary and accumulated transport ambiguity

Exploratory continuation of PR353, PR352 and the support-pair return analysis in shared comment 7667117392. Native bridge NOT_DERIVED. No priority claim, independent review, physical experiment, numbered-stage closure, CI, merge or Gemini retry.

## 1. Distinguish geometric closure from an actual occurrence

The pinned original closure_descent.py (b9d4f093c7bf84e2c6f94d9694972adeca1fa070) and CLOSURE_HOLONOMY_DESCENT.md (093b25573aeb037caaec89f7647311fe72ab7063) propose an oriented closure and spectral descent. Their loop_holonomy constructs an ordered polygon, INCLUDING the canonical direct rotation from its last supplied support to its first. This is a valid mathematical loop invariant. It is not evidence that the weak-ray process itself enacted a final support-return event. The original verifier supplies three projectors and calls the loop and pinching explicitly; it does not recover a live trigger that launches descent.

Under the current weak-ray model, take a rank-two full-rank logical density rho on S in C^d, d>=3, 0<eta<1. Put B=1-eta, g=sqrt((1+(d-1)eta)/B)-1. Write a Haar ray q=sqrt(t)u+sqrt(1-t)v with u in S, v in S-perp. The next support S' is the actual image of S under the invertible Kraus K=sqrt(B)(I+g qq†). Its nonzero principal tilt has tan²(theta)=g² t(1-t)/(1+gt)² (PR352/353). Conditional on the past, the base Haar marginal of t is Beta(2,d-2); the actual event law weights it by B+d eta t/2, averaging the u-dependent density over Haar u. The normalized t law is the mixture B Beta(2,d-2)+eta Beta(3,d-2). In particular it is atomless.

For any fixed target rank-two support H, either H is outside the one-step reachable set or its remaining principal angle relative to S fixes at most two t values. This includes H=S, which requires t=0 or 1. Thus Pr(S'=H | past)=0 for every past-measurable target H. The same argument holds with any positive strength strictly below one chosen from the past before sampling the next ray. Countable union over finite indices gives almost surely no exact return to ANY earlier support at any finite step under this law. At eta=0 the unchanged support is the trivial identity case; eta=1 is not the rank-two-preserving model. A discrete or singular occurrence law could behave differently. This does not rule out algebraic closure, a virtual holonomy comparator, or every possible native trigger. It rules out interpreting an exact actual support return as a positive-probability finite trigger under the stated Haar weak instrument.

Exact diagnostic CDF for a one-step neighborhood of the *current* support (not the return time to a remote prior support): set y=tan²(epsilon), roots l,h of g²(1+y)t²+(2gy-g²)t+y=0. For 0<=epsilon<arcsin(g/(g+2)), the event angle<=epsilon integrates t in [0,l] union [h,1]. If I_x(a,b) denotes the regularized incomplete beta function, the probability is

 B[I_l(2,d-2)+1-I_h(2,d-2)] + eta[I_l(3,d-2)+1-I_h(3,d-2)].

Above the maximum tilt the CDF is one. At d=3, eta=.5, the t CDF is (t²+t³)/2 and small-angle probability is 10 epsilon²+O(epsilon⁴) in radians. At one degree it is .003043870923. These neighborhoods are diagnostic integrals, NOT an adopted tolerance or trigger.

## 2. Local geometric transport does not compose into the true accumulated polar transport

Credit PR352: each step's polar isometry on its current support equals the corresponding original direct_rotation. Consider two fine events K1,K2 with the same ordered supports S0,S1,S2 for their paired ray alternatives. Write E for an isometric logical frame on S0, U1=direct_rotation(S0,S1), U2=direct_rotation(S1,S2). Choose the second tilted direction along (U1 E e0+U1 E e1)/sqrt(2), using the same relative geometry in all four histories. In the original logical frame,

 A=K2 K1 E=U2 U1 E D2 D1,

 D1=diag(a1,b), D2=[[(a2+b)/2,(a2-b)/2],[(a2-b)/2,(a2+b)/2]],
 b=sqrt(B), a_j=sqrt(B+d eta t_j).

The two positive factors generally fail to commute. The real two-dimensional polar of D2 D1 is a rotation W(phi) with

 tan(phi)=((a1-b)/(a1+b))*((a2-b)/(a2+b)),

 by the standard 2x2 polar identity tan(phi)=(C21-C12)/(C11+C22) for C=D2 D1. Hence polar(A)=U2 U1 E W(phi), not in general U2 U1 E. The support history determines the geometric transport but omits attenuation-dependent internal rotation. Each t_j can be independently replaced by (1-t_j)/(1+g(g+2)t_j) without changing its support motion. This produces distinct actual accumulated polar operators on the same complete support path. Even multiplying by the virtual closing rotation Uc=direct_rotation(S2,S0) does not remove W(phi): polar(Uc A)=loop_holonomy([S0,S1,S2]) E W(phi). Uc is a mathematical comparison, not an inserted physical operation. No new transport gate is applied to the actual state during these weak branches.

At d=3, eta=.5, both t-root pairs (.2,.5), four identical-support histories have additional logical polar angles .78377865, 1.50848065, 1.50848065, 2.90193788 degrees. The common path is open (Frobenius norm ||S2-S0||=.79029010) even though the original geometric loop function returns S0 exactly and gives nonzero logical noncentrality.

## 3. Stronger matched cumulative likelihood

Also hold the original input state and the entire support path fixed. With t1 roots 1/5,1/2 and t2 roots 1/4,3/7, compare the fine histories (1/5,3/7) and (1/2,1/4). Use the same input diag(50/201,151/201) in logical frame E. For the two histories the diagonals of A†A are (23/35,23/56) and (55/64,11/32), so each exact cumulative likelihood density is 253/536. Their additional polar angles are 1.3653490647 and 1.7924984146 degrees by the formula. Actual stock sequential_update returns different normalized states, TD=.1129255285. The next full weak outcome law at eta=.5 has TV=.0282313821 from the rank-two trace-distance relation proved in PR351. The original return includes the normalized state too; those complete current state outputs are DIFFERENT. This is not a collision in the full available state and weight, nor proof of inaccessible information after that state is retained. It shows that even complete support history plus cumulative weight is not generally sufficient for actual multistep polar transport or subsequent outcome law. No physical clock, future endpoint, active/idle selector, or independently accessible source-to-receiver delivery derived.

## 4. Executed evidence and next gate

Stock weak_ray.py (1fb8d150a2e1373a094346dcceb8886e7b37ae65) and subspace_holonomy.py (b98ed71c7faa01a501c6de62b269d4b5ff2645c5) copied from the exact PR353 parent audit and hash-checked before import. Source-inspected closure_descent and verifier, not imported; the tested loop_holonomy has the same explicit closing-edge formula. Raw loss embedding reconstructed from PR348/349 rows, not an end-to-end original stopped-writer replay. Executed 216 four-history common-support paths (864 actual two-step state/polar checks per class), 216 virtual return controls, 72 neighborhood CDF checks with 2304 support-angle comparisons, and the equal-weight witness with two original sequential_update calls. Total explicit stock branch_update calls 3600 plus the calls inside two sequential_update; 650 direct_rotation calls plus the calls inside 216 original loop_holonomy; 868 explicit Kraus calls. Max numerical residual 1.671683e-14; all declared assertions pass. Exact theorems are the analytic proofs, not claims inferred from a finite grid. Actual audit.py Git blob a81f699f91056e2c8cc762488ba8e9422cf22d12, SHA256 9873a722e8d44fb052d404b11047c0c6713bef0a216bdbd4666d3e98fddb33ea. Actual result.json Git blob 2f1ee1071fa96fb175396af279883761feb888ed, SHA256 6a2784b31dd2ad0e834e4b0cc2085755372674f10550c665543e3e38b2701299. Copy the two original pinned modules from the PR353 support_frontier directory beside audit.py, then OPENBLAS_NUM_THREADS=1 python audit.py with NumPy and SciPy. No runtime claim for the separate closure_descent module. No independent review.

NEXT: prioritize a genuine finite-occurrence support/accessible-relation change that is used by an unchanged existing readiness or activation rule, without a virtual return being treated as an actual event. The earlier generic algebra-growth frontier can occur without support recurrence; that alone does not select or invoke a consumer. Seek an occurrence-owned sufficient operand beyond geometry plus cumulative weight when the task requires actual transport. Do not supply a close-edge invocation, a threshold, record access, or an endpoint and count it as native. Native bridge NOT_DERIVED.
