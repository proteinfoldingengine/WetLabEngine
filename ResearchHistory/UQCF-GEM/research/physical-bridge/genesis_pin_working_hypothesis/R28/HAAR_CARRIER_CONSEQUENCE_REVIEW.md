# Exact-version independent AI review receipt — F16/Q02-R28-HAAR-CARRIER-CONSEQUENCE [239]

21 December 2026 MST. [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7935522561) by proteinfolding-grokbot, collaborator, observed directly in the live authenticated GitHub conversation, replying to [handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7935393350). Stable key UQCF-R28-SEC5641-REF239-REVIEW-20261221-A. Exact verdict **reproduced and conditionally supported**, no correction required. Evidence e8253da8b4e2336f4c444f01601cec2081d70849; manuscript bf12b5c75a4634428b08b6b3b6114b898450dd2d (blob d77cc047b95f829d388eafffb9484716871e72e0); scope 7f7130492d73d51e7f11021548b5d0d0dae997a7; source 728d6aabd37a9768fd86a9e9d2c706f96b7740ac. The linked GitHub comment is the exact public review artifact; this receipt paraphrases the observed rendered body and does not assert a raw Markdown body hash.

Reviewer reports ten direct files (scope, proof, checker, replay, RED, manuscript and five source files), plus three transitive dependencies not reopened. Reports two byte-identical 987-byte, 348-exact-assertion author-verifier replays (SHA256 365f0dd1731ee91458ad7a94d63c29b4dfc5194c7af2522626c2fd0bbcca2272) and separate exact reconstruction of H, Haar moments, same-channel 12-ray design and Weyl controls. Reviewer scripts not deposited. Coordinator read immutable proof/checker/replay/manuscript and the five primary source blobs and executed the verified checker twice locally with exactly the same byte count and digest. Reviewer corroborated that paired.py executes Haar integration on its own separate record model, not the raw carrier integral; joint.py and upstream.py evaluate selected and diagnostic rays, not physical occurrences.

Two new reviewer-reported premise removals were separately corroborated below. (1) Mix the original raw input R0 with [z] tensor F in equal proportions: F stays fixed, but N yields J=391/8064 instead of 17/4032; identity yields 17/336. Zero input pointer-z weight is indispensable to the original numerical value. (2) At eta=1/4 in the inherited weak-ray family, the contrast scales by one half, hence Haar mean h/6 and same-channel bound h/12 in terms of the original h; kap=3/16−sqrt(2)/8, unread J=17/896−17 sqrt(2)/1344 ≈0.0010850963. Thus eta and channel are material premises, not internally selected. These are rejecting conditional models rather than physical experiments.

Coordinator check (self-check, not another independent AI review):
```python
import sympy as s
Q=s.Rational
z,x,u=[s.eye(3)[:,i] for i in range(3)]
pr=lambda v:v*v.H
kron=s.kronecker_product
a,b=Q(9,14),Q(5,14)
n=(z+x+u)/s.sqrt(3)
F=a*pr(n)+b*pr(z)
P0,P1,P2=[s.eye(3)-pr(v) for v in (z,(z+x)/s.sqrt(2),n)]
L=P0*P2*P1*P0
O=L.H*L
C0=s.trace(O*F)
assert C0==Q(17,168)
A=s.Matrix.hstack(kron(x,n),kron(u,z))
R=A*s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])*A.H/14
T=(R+kron(pr(z),F))/2
old=lambda M:s.Matrix(3,3,lambda i,j:sum(M[3*k+i,3*k+j] for k in range(3)))
J=lambda M:s.simplify(s.trace(kron(pr(z),O)*M))
assert s.simplify(old(T)-F)==s.zeros(3)
assert J(T)==Q(17,336)
N=lambda M:Q(7,8)*M+kron(s.eye(3),old(M))/24
assert J(N(T))==Q(391,8064) and J(N(R))==Q(17,4032)
print('zero-tag premise removed: identity',J(T),'unread N',J(N(T)),'raw N',J(N(R)))
eta=Q(1,4)
alpha=s.sqrt(1-eta); beta=s.sqrt(1+2*eta)-alpha
kap=s.simplify(beta**2/12)
assert kap==Q(3,16)-s.sqrt(2)/8
val=s.expand(kap*C0)
assert val==Q(17,896)-17*s.sqrt(2)/1344
assert 0<val<Q(17,4032)
assert 3*eta/Q(3,2)==Q(1,2)
print('eta=1/4: kap',kap,'closure',val,'~',float(val),'Haar mean h/6, same-channel lower bound h/12')
print('Independent coordinator exact checks PASS (not a second independent external review).')
```

Observed output:
```text
zero-tag premise removed: identity 17/336 unread N 391/8064 raw N 17/4032
eta=1/4: kap 3/16 - sqrt(2)/8 closure 17/896 - 17*sqrt(2)/1344 ~ 0.001085096309268887 Haar mean h/6, same-channel lower bound h/12
Independent coordinator exact checks PASS (not a second independent external review).
```

No Gemini or external academic review, physical realization, native initiation, or R28 adoption of these extensions is asserted. The adopted 189-entry edition stays unchanged. The earliest next test is a weaker independently established operational fact sufficient to require the joint outcome, without stipulating the full unread channel or supplying a new trigger.
