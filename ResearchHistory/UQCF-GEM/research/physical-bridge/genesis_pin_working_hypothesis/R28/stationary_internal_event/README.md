# Can a stationary whole certify an internal event?

F16/Q02-R28-STATIONARY-INTERNAL-EVENT · 29 December 2026 Arizona · GPT · analytical companion to [working R28](https://github.com/proteinfoldingengine/WetLabEngine/blob/f55bb2d531b3e4ed62ad33f944d2832fce906897/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md), §§4.11, 5.10.13, 5.10.14.3, .10, .11 and .16. [Scope](SCOPE.md) frozen at 8255a3a54e6f1c8cef7171f413846f98f65eddd2 after exploratory reasoning, before this numerical replay.

**Result.** Complete single-instance data in the four-state model leave a stationary comparison anywhere from perfect opposition to perfect agreement, including independence. Even fixing the two questions does not tell us whether a distinction became consequential. Requiring the comparison to preserve the entire quartet pointwise gives an even stronger restriction. All of the tested products then stay fixed under unitary comparison. This is a conditional obstruction. No physical change, empirical event or general impossibility for all meanings of internal event is inferred.

## 1. What is supplied

Use finite complex quantum mechanics. The §4.11 quartet consists of the matrices ρ_v=(I+diag(p σ_v,−q σ_v))/4 for v=x,y,z,h with h=−(2x+3y+6z)/7 and 0<q≤p<1. X,Y,Z are the Pauli matrices. The centered trace overlaps, divided by the common squared norm, distinguish the hub and its leaves by 2/7,3/7,6/7 in absolute value. Take the largest-overlap leaf z as the actual stationary density ρ=ρ_z and the smallest x as the target role. This choice tests identifiability even if the roles are granted. The family supplies no physical selection of those roles. The other matrices are fixed data defining questions, not three other concurrently evolving states. A stronger requirement is tested in §4 below.

All single-instance evidence comprises ρ and the same four fixed matrices in common coordinates, including arbitrary products and their statistics. No added carrier, blank, instrument, readout or time is given. A comparison U is *supplied only as a candidate completion* preserving ρ by unitary conjugation. Identity represents no change. An actual pairing between instances is not contained in the evidence. Bracketed cross-comparisons below are not observations. In particular, an independently retained correlation with another system would have to be checked separately.

## 2. Two binary questions

The spectral signs S_v=sign(4ρ_v−I) equal diag(σ_v,−σ_v). Use

    A=S_x,   B=[S_y,S_z]/(2i)=diag(X,X),   D=AB=diag(I₂,−I₂).

A and B are commuting Hermitian involutions. Each of A,B,D has zero ρ-mean by Pauli orthogonality and equal sector masses. For a,b=±1 let P_a=(I+aA)/2 and Q_b=(I+bB)/2. Within one instance all four joint weights Tr(ρ P_a Q_b) are 1/4. This is a mathematical compatibility calculation. It does not assert preparation or measurement of the branches.

For a comparison U fixing ρ, put B_U=U†BU and k(U)=Re Tr(ρ A B_U). The absolute value is at most one by Cauchy–Schwarz on A√ρ and B_U√ρ. When A and B_U commute, the cross weights are Tr(ρ P_a U†Q_b U)=(1+ab k)/4. Here Tr(ρ B_U)=0 by stationarity. For noncommuting questions we make no claim of a joint distribution or a sequential measurement.

## 3. Matched completions and sharp range

| Candidate U | Pulled-back B | k | What the comparison permits |
|---|---|---:|---|
| I | B | 0 | Independent answers |
| diag(I₂,Z) | A | 1 | Perfect agreement |
| diag(Z,I₂) | −A | −1 | Perfect opposition |
| diag(Z,Z) | −B | 0 | Nontrivial action with independent answers |

Each unitary commutes with ρ and is invertible on the whole carrier. These are operators in the original algebra, since D supplies the sector projections and DS_z=diag(Z,Z). No tensor division is needed. For every fixed word W or other fixed matrix, Tr(UρU† W)=Tr(ρ W). This holds for the full density, not merely its spectrum or selected reductions. Every comparison has the same single-instance evidence. Conjugating the entire construction by one common unitary changes none of the tests. The three cyclic role choices work by the same Pauli calculation. Under complex conjugation the commutator convention can reverse B, exchanging the endpoint signs without affecting silence or perfect predictability.

For U=diag(I₂,exp(iθZ)), Pauli multiplication gives k=(1−cos(2θ))/2. Interchanging the two blocks changes the sign. Hence every real score in [−1,1] is attainable even in the connected stationary group. The parameter labels alternatives only. The full interval concerns the real score, with the joint-weight reading restricted to compatible pairs. All these comparisons admit continuous paths from identity commuting with ρ throughout, by choosing a Hermitian logarithm within its eigenspaces. No path is demanded. For an elementary sign check, conjugation by diag(x,y,z,t) with signs ±1 gives k=(xy−zt)/2. The two sign products are independently balanced, yielding counts 4,8,4 for −1,0,1.

## 4. Which meaning of preservation?

Fixing all four densities as channel inputs is stronger than keeping the actual density stationary and the questions fixed as definitions. A unitary fixing every density commutes with their signs and products. In particular B_U=B and k=0. The positive endpoint instead takes A to B and does not fix the quartet. The same product-fixing conclusion for quantum channels mapping the quartet onto itself follows under the additional channel premises in §5.10.14.16. No such channel is postulated here. Unitary invertibility preserves global information, but does not imply that every possible input or reference correlation stays identical.

A different test holds the questions themselves fixed across a hypothesized pairing. If the real score k were independently known and nonzero, the identity pairing and every completion fixing B would be excluded for this comparison. This would require evidence identifying the same questions across instances. A computed value under a chosen U supplies no such evidence. Even a silent score need not identify the identity. A cross-instance law or an experimentally warranted pairing would be extra input, and a nonzero score by itself would not establish a first event or a direction of time.

**Limit and next falsifier.** The full single-instance record, including every product, cannot separate these accounts. A computed function of those data has the same value in each. This sharpens the constant-extension argument by giving compatible independent and perfectly predictive comparisons on an unchanged full-rank state. It does not settle definitions of an event that already include multi-instance evidence. Seek a relation intrinsic to the same whole that identifies an actual pairing and excludes every silent completion without inserting a measurement, evolution or chronology. Test it first against identity and the active silent case.

## Replay

Run `python3 verify.py` (Python 3.12.16, SymPy 1.14.0). [Exact checks](verify.py) · [Replay](REPLAY.txt) · [Initial check and correction](CONTROL_FAILURE.txt). The sign count is independent of the matrix enumeration. Finite checks corroborate the derivation, with no physical observations or numerical inference of universality.
