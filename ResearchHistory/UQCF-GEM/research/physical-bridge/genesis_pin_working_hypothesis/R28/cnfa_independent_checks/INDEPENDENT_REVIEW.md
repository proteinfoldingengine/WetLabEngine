# CNFA-DIMENSION independent disposition

28 Dec 2026 UTC · F16/Q02-R28-CNFA-DIMENSION · [signed GitHub review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8160995514), proteinfolding-grokbot user 343582346, CNFADIMa24a945Grok20261228r1, created and updated 2026-12-28T18:58:56Z. Exact API body SHA256 4b5eea7373b5ea9b1293d35543aa500db5efdfba4dd6234f640fc7da89896845. [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8160840749). [Evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/a24a9456147d6d0fa59d690a078514a896ce574f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cnfa_independent_checks), scripts 3f7f3915fd3dd21d41f9777f22122c1746944ac3, [reviewed §5.10.16.36](https://github.com/proteinfoldingengine/WetLabEngine/blob/aade40fc843a459d2594804baa34be4beaea5e9b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md), blob 43e080e1699edd45024e66c86fd4b73c21c49bd0. All six packet blobs and manuscript verified against the signed entry.

Reproduced and conditionally supported. Reviewer reports two byte-matched reruns (combined stdout SHA256 21966046b375212f1600c7ba767f53bd279622898c3731b26ee502780a97652e), an independent rank-nullity argument, and unsuccessful shared-six-dimensional, nonprojective, nonreducing and degeneracy challenges. Python 3.13.5, NumPy 2.5.5 and SymPy 1.14.0 reported. Reviewer omitted -I on exact.py for user-site SymPy. For isolated replay install dependencies in the active environment. Static summary print lines follow assertions. Counts refer to repeated representations. No theorem correction. The explicit coordinate phase test acts on the ambient basis. Further independent unitary checks are reviewer-reported.

## Coordinator corroboration of the reviewer controls

The two orthogonal effect blocks have squared vector norms a,b. The two exact examples below are abstract scalar controls. A single fixed-space pinching can avoid the dimension cost by missing equality. When using a separate embedding per target, split that target's one residual direction with p=1/2 and keep its orthogonal residual direction unchanged. Three core plus two split plus one spectator dimensions suffice at the boundary. This no longer supplies one embedding for all three. The original common minimum stands. At c=0 the T component can be nonzero, but the forced-column coefficients vanish, so such rays do not count toward interior m. No sufficiency claim for arbitrary unspanned T follows.

```python
from fractions import Fraction as Q
for d,c,p in [(Q(1,2),Q(2,3),Q(1,2)),(Q(1,4),Q(7,10),Q(153,418))]:
    a=c*d+(1-c)/p
    b=c*(1-d)+(1-c)/(1-p)
    assert a<=1 and b<=1
    assert (1-c)**2<=c*c*d*(1-d)
    print("effect squared norms",a,b)
x=Q(2,3)*Q(1,2)
assert x*(1-x)==Q(2,9)>x*x==Q(1,9)
print("fixed V squared error",x*(1-x),"floor squared",x*x)
```

Actual coordinator stdout

```
effect squared norms 1 1
effect squared norms 2029/2040 10581/10600
fixed V squared error 2/9 floor squared 1/9
```

The two-label mixture control and reduced-example qualification were independently confirmed. This review covers this packet alone. PECL and CPSS retain separate gates. The mathematical representation constraint is compatible with a stationary never-read whole. No physical state, activation, history, whole-paper review, Gemini review or adoption is inferred.
