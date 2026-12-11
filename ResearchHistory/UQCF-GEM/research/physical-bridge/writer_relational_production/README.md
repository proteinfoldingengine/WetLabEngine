# Original writer production of relation-only controls
December 10, 2026 Arizona. Retrospective exact diagnostic following PR275; no prospective registration, new external review, full CI or native activation claim.

## Construction
Use the original record-first writer V|j> = sum_{i!=j}|i,j>/sqrt(2), pinned at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, record_dilation.py blob 2b722dc944b0c36361265fcdc6e37bc2d841067b. The original writer_gauge.py blob 1c1e00c499c292e7aff38e2e41c748c9d9daeb7f supplies branch phases exp(i theta_i). These are caller-specified; its phase function alone is not a coordinated phase operation. The original sharp guard is atomic_actualization.py blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c, strength 1.

Let H_e=I/3+e(|0><1|+|1><0|)/6 for e=-1,0,1. Each is positive definite. Let Q be the exclusion projector, S=VV*, T=Q-S. Apply the same supplied channel to each Y_e=V H_e V*:
F(Y) = (1/4) sum_g (g tensor g) Y (g tensor g)*,
where g=diag(a,b,1), a,b independently uniform signs. The two subsystem phase choices are perfectly coordinated, not independently sampled. Every branch preserves Q. Its character on |i,j> depends only on the unordered pair; the three possible pairs have distinct characters. Consequently it removes coherences between distinct unordered pairs while retaining exchange coherences.

Exactly F(Y_e)=X_e=Q/6+e(|0,1><1,0|+|1,0><0,1|)/12, the three PR275 states. Both marginals are I/3, the joint diagonal is Q/6, T population is 1/2, all coordinate event probabilities are 1/3, and all three outputs have full Q support. The complete supplied guard gives carrier I/3+e(|0><1|+|1><0|)/24 and readouts 7/24, 1/3, 3/8. No postselection. The identity (g tensor g)V=(g tensor I)Vg exhibits the exact additional logical input conjugation needed alongside the original writer phase-gauge formula. This is a supplied audit composition of original definitions, not a discovered source caller.

Independent signs on the two subsystems instead give Q/6 in all arms, removing the response. Record-only signs preserve the original carrier, which differs from I/3 when e is nonzero. The initial logical distinction is supplied and locally detectable before the coordinated operation; the output hides it from either marginal. The two nonzero X_e are entangled: their partial transposes have one eigenvalue -1/12, so negativity is 1/12. This is not a violation of Q by the physical state. A separable operation cannot produce either from Y_0, which is a mixture of product states. The construction preserves some entanglement from coherent logical input, rather than making it from the separable mixed input using classical coordination.

## Record-only producer obstruction
A stronger exact boundary holds for any record-only CPTP map E preserving Q on one intact Y=VHV* with all H_jj>0. Take a Stinespring isometry W:R→R tensor environment and write W r_j=sum_i |i> w_ij, with r_j=sum_{i!=j}|i>/sqrt(2). The forbidden-coordinate population after the operation is sum_j H_jj ||w_jj||². Its vanishing implies w_jj=0 for each j. Isometry implies ||W r_j||=1 and <W r_j,W r_k>=1/2 for j!=k. Since the two vectors overlap on exactly the remaining record coordinate i, <w_ij,w_ik>=1/2. Summing the inequalities ||w_ij||²+||w_ik||²>=1 over i gives 3 on both sides, because the three W r_j have unit norm. Equality forces w_ij=w_ik for each i and norm squared 1/2. Thus W r_j=sum_{i!=j}|i> e_i/sqrt(2), ||e_i||=1. The r_j span R, so W|i>=|i>e_i. E is necessarily a diagonal Schur multiplier with coefficients <e_l,e_i>. This result uses the actual Q and writer and the strictly positive logical populations; it does not rely on H being faithful.

For fixed H, the record marginal before E has offdiagonal R_il=H_kk/2 for the third coordinate k. These are nonzero, so the final record marginal identifies each Schur coefficient. The full carrier marginal is unchanged and determines H by PR274 injectivity even if H was initially unknown. Therefore any two such record-only producer routes that agree on both output marginals agree on the full joint state. This forbids a pair of differing relation-only outputs from the tested intact writer via record-only Q-preserving processing, not arbitrary joint operations or histories. The constructive coordinated phase channel evades it by operating on both participants. The theorem is analytical; the finite replay below tests the constructive and adverse examples, not an enumeration of all channels.

## Source and current status
Read pinned writer_gauge.py, record_dilation.py, atomic_actualization.py and the adjacent julia_recurrence.py, defect_handoff.py, carrier_succession.py, predictive_consumer.py. The original phase_gauge accepts an explicit phase tuple; it does not coordinate a carrier phase or derive a retained operation from an accepted occurrence. Adjacent supplied contraction, holonomy and readout routines are not an established nine-dimensional writer-to-guard caller. No archive-wide absence claim. Latest PR274 comments also document cyclic M5 provenance collisions: identical live boundary and groups after different actual relocated labels, then identical suffix (comment 7608830240). This reinforces distinguishing retained response class from complete event origin. No structural replay is newly claimed here.

The exact next target is an original event that retains the relevant shared phase/operation relation and makes its consumer active without a supplied coordination choice. The positive result is conditional; native occurrence binding remains NOT_DERIVED. Full coherent quiet family is still fixed by the supplied guard, not by F itself. F is a preparation intervention, not a quiet-preserving activation. All three X_e are outside the intact writer range. Do not conflate matched event probabilities with an authenticated actual occurrence.

## Reproduction
Python with SymPy. Exact transcription of source formulas, not execution of archived floating modules. Local output: PASS 236 exact assertions; 18 arms; 6 label permutations; coordinated twirl reproduces X±, independent twirl gives Q/6; negativity 1/12.

```python
import sympy as s
from itertools import permutations, product
I=s.eye(9); V=s.Matrix(9,3,lambda a,j:1/s.sqrt(2) if a%3==j and a//3!=j else 0)
S=V*V.H; Q=s.diag(*[int(i!=j) for i in range(3) for j in range(3)]); T=Q-S
pc=lambda X:s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
pr=lambda X:s.Matrix(3,3,lambda i,k:sum(X[3*i+j,3*k+j] for j in range(3)))
pt=lambda X:s.Matrix(9,9,lambda a,b:X[3*(b//3)+a%3,3*(a//3)+b%3])
C=lambda X:S*X*S+(I-S)*X*(I-S)
Gs=[s.diag(a,b,1) for a,b in product([-1,1],repeat=2)]
zero=s.zeros(9)
def twirl(Y): return sum((s.kronecker_product(g,g)*Y*s.kronecker_product(g,g).H for g in Gs),zero)/4
n=0
def check(x):
 global n
 assert x
 n+=1
check(V.H*V==s.eye(3));check(S*S==S)
for a,b,c in permutations(range(3)):
 E=s.zeros(3); E[a,b]=E[b,a]=1
 D=s.zeros(9); D[3*a+b,3*b+a]=D[3*b+a,3*a+b]=1
 for sign in (-1,0,1):
  H=s.eye(3)/3+sign*E/6; Y=V*H*V.H; X=twirl(Y)
  Xexpected=Q/6+sign*D/12
  check(H.is_positive_definite);check(X==Xexpected);check(Q*X*Q==X);check(s.trace(X)==1)
  check(pr(X)==pc(X)==s.eye(3)/3);check(X.diagonal()==(Q/6).diagonal());check(s.trace(T*X)==s.Rational(1,2))
  check(sum(((s.kronecker_product(g,s.eye(3))*V*g)*H*(s.kronecker_product(g,s.eye(3))*V*g).H for g in Gs),zero)/4==X)
  check(pc(C(X))==s.eye(3)/3+sign*E/24)
  if sign:
   check(pt(X).eigenvals()=={s.Rational(1,6):6,s.Rational(1,12):1,-s.Rational(1,12):1,s.Integer(0):1})
  else: check(pt(X).is_positive_semidefinite)
  ind=sum((s.kronecker_product(g,h)*Y*s.kronecker_product(g,h).H for g in Gs for h in Gs),zero)/16
  check(ind==Q/6)
  rec=sum((s.kronecker_product(g,s.eye(3))*Y*s.kronecker_product(g,s.eye(3)).H for g in Gs),zero)/4
  check(pc(rec)==pc(Y));check((pc(rec)==s.eye(3)/3)==(sign==0))
print(f'PASS {n} exact assertions; 18 arms; 6 label permutations; coordinated twirl reproduces X±, independent twirl gives Q/6; negativity 1/12')
```
