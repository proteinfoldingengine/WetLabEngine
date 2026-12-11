# Relation-only mask on the original exclusion domain
December 10, 2026 (Arizona). Retrospective exact calculation; not prospectively registered, not externally reviewed. Additive to PR274, whose accepted-occurrence gap remains NOT_DERIVED.

## Positive control
Use the record-first isometry V|j> = sum_{i != j}|i,j>/sqrt(2) from the pinned original [record writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob 2b722dc944b0c36361265fcdc6e37bc2d841067b. S=VV*, Q=sum_{i != j}|i,j><i,j|, T=Q-S. The complete supplied sharp guard C(X)=SXS+(I-S)X(I-S) is the strength-one case of the original [minimal_face_path](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py), blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c.

X0=Q/6, D=|0,1><1,0|+|1,0><0,1|, X±=X0±D/12. All three states have exactly the same full record and carrier marginals I/3, joint diagonal Q/6, coordinate-instrument probabilities 1/3 each, T population 1/2, and full support on Q. X± have nonzero Q eigenvalues 1/12,1/4,1/6 (four times); X0 has six eigenvalues 1/6. No exclusion leakage and no change of support distinguish the arms. C preserves T population; C(X0)=X0. For X± the carrier output equals I/3 ± (|0><1|+|1><0|)/24. The fixed readout onto (|0>+|1>)/sqrt(2) is respectively 3/8 and 7/24, compared with 1/3 for X0. Squared Hilbert-Schmidt joint change is 1/144 for either sign. Both outcomes retained.

A genuine linear CPTP mask M(X)=(X+ZXZ*)/2, Z=diag(-1,1,1) on R tensor I on C, maps both X± to X0. It keeps both complete marginals, joint diagonal, exclusion support and T population fixed on these three inputs. The same supplied guard then has zero response. The mask is not a general decorrelator and does not preserve all coherent writer states. X0 is quiet under the channel, not an intact writer output. The three preparations, phase twirl, actual record/carrier split, guard invocation, sharp strength and readout are supplied. Matching probabilities is not proof of an actual same occurrence or native activation. This is a full-rank-on-Q extension of earlier matched-coherence demonstrations, not a claim to discover joint coherence.

## Obstruction: why the intact quiet family cannot be the matched comparison
For any density X supported on Q, the off-diagonal entries of its record marginal R have only one contributing carrier coordinate each. Consequently
Tr(TX)=1/2 - sum_{i<j} Re R_ij.
For Y=VHV*, R_ij=H_kk/2 for the unique remaining k, so this sum is 1/2. Any Q-supported X sharing that record marginal therefore has Tr(TX)=0. Positivity forces X=SXS, hence X=VH'V* for some logical H'. If its carrier marginal also matches that of Y, the previously proved injective carrier map (H+diag H)/2 forces H'=H. Therefore no distinct Q-supported state has both full marginals equal to an intact writer state. This is a domain-specific uniqueness theorem, not a general ban on relational differences. The positive three-arm panel necessarily uses a quiet state outside S.

More generally a CPTP map Q->Q preserving both marginals for EVERY Q-supported state is identity: each computational product basis projector is fixed because both pure marginals fix the joint state. Every pure superposition of two basis vectors sharing a record or carrier coordinate is also a product state and therefore fixed. The six off-diagonal coordinates form a connected six-cycle under these adjacencies. Each Kraus acts by scalar on each basis vector; fixing an adjacent superposition forces its two scalars equal. Connectedness makes each Kraus scalar on all Q; trace preservation gives identity. Thus a nontrivial both-marginal-preserving mask must be qualified by its input family (or change the domain). Our mask has exactly that qualification.

## Source follow-up and next obligation
Latest PR274 comment 7607719301 identifies M5 complete-module group recovery. Independently inspected the pinned mechanisms.py: balance_route initializes groups with group_parts(p['sizes']), uses i,j=min(eligible); relocate selects u=min(groups[i]), mutates groups before rewriting slots, and returns a record after the choice. This record is downstream of the priority, not a native producer of it. The coarse group pair reconstruction is useful but cannot prove role binding or autonomous activation. No original source was edited. The next target is a live operation whose accepted occurrence already identifies the departing role (or actually retains the joint writer relation) and whose existing consumer uses that relation and adopts the response; test occurrence identity, full quiet controls and transported labels. Do not count a new adapter, supplied mask or reconstructed history as the answer.

## Exact replay
Executed locally using SymPy; 207 assertions passed, including all six permutations, both signs, full state spectra, both marginals, all diagonal entries, admissibility, mask, guard and readout, plus the trace identity on all 36 Q matrix units. Exact source definitions transcribed, not execution of archived NumPy modules. No independent external review, CI, merge or native binding claim. Run the following script with Python and SymPy.

```python
import sympy as s
from itertools import permutations
I=s.eye(9); V=s.Matrix(9,3,lambda a,j:1/s.sqrt(2) if a%3==j and a//3!=j else 0)
S=V*V.H; Q=s.diag(*[int(i!=j) for i in range(3) for j in range(3)]); T=Q-S
C=lambda X:S*X*S+(I-S)*X*(I-S)
pc=lambda X:s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
pr=lambda X:s.Matrix(3,3,lambda i,k:sum(X[3*i+j,3*k+j] for j in range(3)))
count=0
def check(x):
 global count
 assert x
 count+=1
check(V.H*V==s.eye(3));check(S*S==S);check(T*T==T)
X0=Q/6
for a,b,c in permutations(range(3)):
 D=s.zeros(9); D[3*a+b,3*b+a]=D[3*b+a,3*a+b]=1
 Z=s.diag(*[(-1 if i==a else 1) for i in range(3) for j in range(3)])
 M=lambda X:(X+Z*X*Z)/2
 check(M(X0)==X0); check(C(X0)==X0)
 for sign in (-1,1):
  t=sign*s.Rational(1,12); X=X0+t*D; Y=C(X)
  check(X.eigenvals()=={s.Integer(0):3,s.Rational(1,12):1,s.Rational(1,4):1,s.Rational(1,6):4})
  check(s.trace(X)==1);check(Q*X*Q==X);check(pr(X)==pc(X)==s.eye(3)/3)
  check(X.diagonal()==X0.diagonal());check(s.trace(T*X)==s.Rational(1,2));check(s.trace(T*Y)==s.Rational(1,2))
  check(M(X)==X0);check(C(M(X))==X0);check(Q*Y*Q==Y)
  target=s.eye(3)/3;target[a,b]=target[b,a]=t/2
  check(pc(Y)==target);check(s.trace((Y-X)**2)==t*t)
  p=s.zeros(3,1);p[a]=p[b]=1/s.sqrt(2)
  check((p.H*pc(Y)*p)[0]==s.Rational(1,3)+t/2)
inds=[i for i in range(9) if Q[i,i]]
for a in inds:
 for b in inds:
  X=s.zeros(9); X[a,b]=1; R=pr(X)
  check(s.trace(T*X)==s.trace(X)/2-sum((R[i,j]+R[j,i])/2 for i in range(3) for j in range(i+1,3)))
print('PASS',count,'exact checks; readout +/- = 3/8, 7/24; masked=1/3; T=1/2; squared change=1/144')
```

Observed output:
```
PASS 207 exact checks; readout +/- = 3/8, 7/24; masked=1/3; T=1/2; squared change=1/144
```
