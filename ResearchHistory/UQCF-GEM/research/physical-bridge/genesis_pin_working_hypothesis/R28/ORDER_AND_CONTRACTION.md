# Losing two thirds and excluding silence are different questions

F16 / Q02-R28-ORDER-AND-CONTRACTION · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/0feb302f8372a3181c7cfbcbc3060f47caf3ed39/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ORDER_CONTRACTION_SCOPE.md) · [Working baseline](https://github.com/proteinfoldingengine/WetLabEngine/blob/19eea4b7b667b37107f90ea04646537a02a3d757/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Exact checks](order_contraction.py) · [Replay](ORDER_CONTRACTION_REPLAY.txt)

## Premises

Use the existing old carrier z,x,u and the normalized successful probes X=|x⟩⟨x|, D=|d⟩⟨d|, d=(x+u)/√2 from [212](https://github.com/proteinfoldingengine/WetLabEngine/blob/3f340b4427c7e470b73bd0d1be009ba0ee807e87/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/JOINT_RESPONSE_WITNESS.md). Their trace distance (half the trace norm) is 1/√2. The earlier silent ceiling 1/√18 requires two closure retests. It is no lower bound on distance. Without a second realization or comparison rule there is no defined loss. We test logical necessity by exhibiting admissible alternatives, without selecting a physical process.

Use P0=I−Z, P1=I−|n1⟩⟨n1|, P2=I−|n2⟩⟨n2| with Z=|z⟩⟨z|, n1=(z+x)/√2, n2=(z+x+u)/√3, U=|u⟩⟨u|. [upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L98-L108) computes old marginal readings. [joint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py#L65-L81) uses pointer Z with P0 and closure. [receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py#L33-L77) supplies the leg with K2†K2=U/3. The joint comparison below combines inherited effects mathematically. The inspected code does not report that particular comparison as a retained output.

## 1. Arbitrary contraction despite exact order

Let B be the projector onto (z−x)/√2. For 0<e≤1 the common channel M ↦ eM+(1−e)B Tr M is an identity/replacement mixture. It is injective as a linear map (trace is unchanged, then subtract the common term). No positive inverse is claimed. On a fixed carrier it scales every pairwise trace distance by e and preserves the sign of every same-effect difference between states, including ties. Thus exact two-thirds loss occurs at e=1/3 and arbitrarily larger losses are possible. Implementation resources are unspecified. This channel is an admissible example, not an inferred dynamics.

Set A=P1−P2. Its expectations on X,D,B are −1/6,5/12,0. Even the opposite signs within the two probes survive for every e>0. The focus response is e/6 and can approach zero without reaching it. Closure readings generally change.

## 2. A sharp floor even with P0 and closure kept

Grant exact P0 and closure expectations on both normalized outputs. P0=1 confines both to span(x,u). There C=[[1/4,−1/6],[−1/6,5/9]], with eigenvalue gap g=√265/36. Closure values differ by 1/72. The high eigenprojector therefore has probability difference 1/(72g). Trace distance bounds any projector gap from above (by the positive part of the traceless difference). Hence the minimum distance is **1/(2√265)**, well below 1/√18.

Dephase into the two closure eigenspaces and Z. This channel fixes P0 and C in the dual picture on every input, also fixing their joint expectations with arbitrary untouched reference effects. The two output densities are diagonal with opposite probability differences ±1/(2√265) in the plane, attaining the bound. It need not preserve other projectors, spectra or source membership. Mixing this channel with identity also realizes exactly one-third retention by continuity. With P0 and closure held, the focus cannot be silent by §5.6.14, despite severe contraction.

In contrast, exact repetition of P1 alone on these two probes would give distance ≥1/4, and P2 alone ≥1/3, both above 1/√18. Neither repetition is supplied by the original marginal records.

## 3. One comparison directly certifies a possible response

Put w=(z+x−2u)/√6. Direct multiplication yields

    3 K2†K2 − (P1−P2) = |w⟩⟨w|.

Consequently a strictly larger P1 than P2 expectation on the same carrier ensures nonzero K2 weight. No numerical margin is required. The converse fails, for example on w itself. A tie can be silent on B. On the original pair define F=Z⊗K2†K2, δ=Tr[(Z⊗(P1−P2))ρ]. Tensoring gives

    3 p_G = δ + Tr[(Z⊗|w⟩⟨w|)ρ] ≥ δ.

This holds on every pair density, with no E restriction (identification with the transported calibration still uses E). For the archived focus the pointer-z block is (9/110)|n2⟩⟨n2|, orthogonal to w. Thus δ=3/110 gives **p_G=1/110** with zero slack. The coefficient 1/3 is optimal. Equality here uses the reconstructed state. The comparison alone only certifies the lower bound.

| Reconstructed pair | Marginal P1−P2 | Joint δ | p_G |
|---|---:|---:|---:|
| Precursor | −1/44 | −4/33 | 0 |
| Raw before selection | 13/84 | 0 | 0 |
| Focus | 8/33 | 3/110 | 1/110 |

The raw case falsifies replacing δ by a positive marginal comparison. Even a positive δ does not require simultaneous readout of incompatible projectors, any test execution, or an event. All quantities here are state expectations.

## Limits and next test

The carrier, projectors, pointer split and response definition are supplied. The inequalities use standard finite-dimensional positivity and [trace-distance theory](https://refubium.fu-berlin.de/bitstream/handle/fub188/32667/PRXQuantum.2.010201.pdf). The verifier extends the [212 reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/3f340b4427c7e470b73bd0d1be009ba0ee807e87/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/joint_response.py). No external validation of physical occurrence or novelty is claimed. A narrower question is whether already recorded scalar data force δ>0 without reconstructing the state or adding a joint readout. No input condition here forces its own retention.
