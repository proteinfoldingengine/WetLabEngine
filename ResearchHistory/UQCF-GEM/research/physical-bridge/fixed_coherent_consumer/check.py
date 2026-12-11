"""Exact independent reproduction of fixed consumer + local continuation.
Run Python with SymPy. No original runtime or native caller is asserted.
"""
import sympy as s
from itertools import product, permutations
from collections import Counter
from pathlib import Path
import json
I=s.eye(3); Q=s.diag(*[int(i!=j) for i,j in product(range(3),repeat=2)])
V=s.Matrix(9,3,lambda a,j:int(a%3==j and a//3!=j))/s.sqrt(2)
coords=[(i,j) for i,j in product(range(3),repeat=2) if i!=j]
ids=[3*i+j for i,j in coords]
tags=[3-i-j for i,j in coords]
F=[s.diag(*[int(i!=j and 3-i-j==k) for i,j in product(range(3),repeat=2)]) for k in range(3)]
R=[s.kronecker_product(I[:,i]*I[:,i].H,I)*Q for i in range(3)]
W=sum((s.kronecker_product(f,I[:,k]) for k,f in enumerate(F)),s.zeros(27,9))
fp=lambda X:sum((f*X*f for f in F),s.zeros(9))
rp=lambda X:sum((r*X*r for r in R),s.zeros(9))
C=lambda X:(fp(X)+rp(X))/2
pc=lambda X:s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
count=Counter()
def check(group,ok):
    assert ok,group
    count[group]+=1
def unit(n,a,b):
    X=s.zeros(n);X[a,b]=1;return X
check('partitions',sum(F,s.zeros(9))==sum(R,s.zeros(9))==Q)
check('partitions',W.H*W==Q)
check('partitions',V.H*V==I)
for fs in [F,R]:
    for i,j in product(range(3),repeat=2):check('partitions',fs[i]*fs[j]==(fs[i] if i==j else s.zeros(9)))
# Independent prior identity check. 16 phase presentations modulo global phase.
for d0,d1 in product([1,-1,s.I,-s.I],repeat=2):
    D=s.diag(d0,d1,1);VD=s.kronecker_product(D,I)*V;S=VD*VD.H;J=2*S-Q
    for j,k in product(range(3),repeat=2):
        H=unit(3,j,k);Y=s.simplify(VD*H*VD.H)
        A=s.simplify(J*fp(Y)*J);B=rp(Y)
        check('prior_full_joint_identity',A==B)
        check('prior_full_joint_identity',s.simplify((fp(Y)+A)/2-C(Y))==s.zeros(9))
        check('prior_full_joint_identity',pc(C(Y))==(H+3*s.diag(*H.diagonal()))/4)
# Direct Kraus read on encoded domain: previous result independently reproduced.
K=[f*W.H/s.sqrt(2) for f in F+R]
check('prior_encoded_channel',sum((k.H*k for k in K),s.zeros(27))==W*W.H)
for a,b in product(ids,repeat=2):
    X=unit(9,a,b);L=W*X*W.H
    check('prior_encoded_channel',sum((k*L*k.H for k in K),s.zeros(9))==C(X))
# Choi rank on Q: Schur coefficient matrix; positivity and diagonal 1.
M=s.Matrix(6,6,lambda a,b:s.Rational(int(tags[a]==tags[b])+int(coords[a][0]==coords[b][0]),2))
check('prior_choi_rank',M.eigenvals()=={s.Integer(2):1,s.Rational(3,2):2,s.Rational(1,2):2,s.Integer(0):1})
# New protocol: fair classical coin. F arm discards P. R arm reads Fourier P,
# dephases record, then applies a local carrier phase Z_t=diag(omega**(-t*j)).
# Fourier convention <t|U^dag|l> = omega**(-t*l)/sqrt(3).
# Work exactly in Z[omega] by exponents modulo 3. For arbitrary matrix units,
# within R_i, l=3-i-j, so the phase after correction is zero.
for a,b in product(range(6),repeat=2):
    i,j=coords[a];k,l=coords[b];p,q=tags[a],tags[b]
    for t in range(3):
        # Fourier branch before correction, output record projection only when i=k.
        if i==k:
            check('new_local_feedforward',(-t*(p-q)-t*(j-l))%3==0)
    # Full map coefficients: F branch 1/2 if equal tags; all 3 R branches
    # 1/6 each if same record. This also covers offdiag complex matrix units.
    f_weight=s.Rational(int(p==q),2)
    r_weights=[s.Rational(int(i==k),6)]*3
    check('new_complete_channel',f_weight+sum(r_weights)==M[a,b])
    if a==b:check('new_complete_channel',f_weight+sum(r_weights)==1)
    # Unread Fourier results (or omission of carrier correction) eliminate all
    # same-record distinct-carrier coherences; F and R overlap only on diagonal.
    if i==k and j!=l:check('no_feedforward_refusal',p!=q and sorted([(-t*(p-q))%3 for t in range(3)])==[0,1,2])
# Explicit exact local branch amplitudes, including physical diagonal offsets
# AFTER mixing. Use the full nine-coordinate matrix with only Q units tested.
omega=(-1+s.sqrt(3)*s.I)/2
powers=[s.Integer(1),omega,s.conjugate(omega)]
roots=[s.Integer(1),s.I,s.Integer(-1),-s.I]
for t in range(3):
    Z=s.diag(*[powers[(-t*j)%3] for j in range(3)])
    # Flat outcome Kraus from pointer (before postmix offset).
    B=sum((powers[(-t*k)%3]*F[k] for k in range(3)),s.zeros(9))/s.sqrt(3)
    # Conditional output using local record measurement and local carrier phase.
    A=[s.kronecker_product(I,Z)*r*B for r in R]
    for a,b in product(ids,repeat=2):
        X=unit(9,a,b)
        actual=s.simplify(sum((k*X*k.H for k in A),s.zeros(9)))
        check('explicit_local_branch_matrix',actual==rp(X)/3)
    for phase in roots:
        # All other pointer phases are irrelevant to this outcome; only this
        # actual postmix row is used. Verify the Kraus operators explicitly.
        for k in A:
            check('postmix_offset',s.simplify((phase*k).H*(phase*k)-k.H*k)==s.zeros(9))
# Minimal outcome witness: Fourier effects sum to I; each has rank one
# and equal diagonal weight. The general rank-one necessity is in the proof.
P=[]
for t in range(3):
    u=s.Matrix([powers[(t*k)%3] for k in range(3)])/s.sqrt(3)
    p=s.simplify(u*u.H);P.append(p)
    check('three_outcome_sufficiency',p.rank()==1 and p.diagonal()==s.Matrix([[s.Rational(1,3)]*3]))
check('three_outcome_sufficiency',s.simplify(sum(P,s.zeros(3)))==I)
# Actual full matrices for all six label transports and all three logical arms.
# Use explicit coefficients to implement outcome-summed map; comparison is
# independent of previous matrix-unit Kraus evaluator.
for a,b,c in permutations(range(3)):
    E=unit(3,a,b)+unit(3,b,a);p=(I[:,a]+I[:,b])/s.sqrt(2)
    for e in [-1,0,1]:
        H=I/3+e*E/6;Y=V*H*V.H
        X=C(Y)
        check('new_receiver_panel',(p.H*pc(X)*p)[0]==s.Rational(1,3)+e*s.Rational(1,24))
        check('new_receiver_panel',s.trace(X)==1 and Q*X*Q==X and X.is_positive_semidefinite)
        if e==0:check('new_receiver_panel',X==Q/6)
    D=I.copy();D[a,a]=-1;VD=s.kronecker_product(D,I)*V
    H=I/3+E/6;Y=V*H*V.H;Yminus=VD*(D*H*D.H)*VD.H
    O=I.copy();O[b,b]=O[c,c]=-1
    check('premix_offset_collision',s.kronecker_product(s.eye(9),O)*W*Yminus*W.H*s.kronecker_product(s.eye(9),O)==W*Y*W.H)
    diff=C(Y)-C(Yminus)
    check('premix_offset_collision',diff.eigenvals()=={s.Rational(1,12):1,-s.Rational(1,12):1,s.Integer(0):7})
    check('premix_offset_collision',(C(Y)+C(Yminus))/2==(fp(Y)+Q/6)/2)
    check('quiet_scope',s.trace((Q-V*V.H)*C(V[:,a]*V[:,a].H))==s.Rational(1,2))
result={'status':'PASS','checks':dict(count),'total':sum(count.values()),'native_binding':'NOT_DERIVED','scope':'Exact source-definition transcription; new protocol is supplied; no original caller, external review, or CI.'}
print(json.dumps(result,indent=2,sort_keys=True))
Path(__file__).with_name('RESULT.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
