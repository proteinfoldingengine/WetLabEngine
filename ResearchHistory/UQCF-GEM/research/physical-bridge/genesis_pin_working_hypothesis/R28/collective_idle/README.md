# Can collective incompatibility rule out doing nothing?

**F16/Q02-R28-COLLECTIVE-IDLE · Working §4.19.1 · 24 December 2026.** [Scope](SCOPE.md) · [proof](PROOF.md) · [limits and controls](CONTROLS.md) · [exact checks](verify.py) · [output](REPLAY.txt).

**Conditional answer.** Four input states can each pass a common-reference requirement in any group of three without changing at all. Taken together, they rule out leaving the source unchanged. In a globally isometric realization they also force the rest of the system to distinguish *every* distinct pair of qubit inputs. The sharp lower bound in the example is one third of the input trace distance. No measurement or outcome is chosen on the rest of the system.

**Physical limit.** If the same complete idle configuration satisfies every requirement, it satisfies their conjunction. In our example the reference that works at idle can depend on which state was omitted. A new joint requirement asks for one reference that works for all four. It constrains a continuation if there is one. The four states alone do not call that continuation into existence.

## The four-state test

Let P₁,…,P₄ be the rank-one qubit projectors on the rays

    |0⟩,    (|0⟩+√2 ωʲ|1⟩)/√3   for j=0,1,2,  ω=exp(2πi/3).

These familiar tetrahedral states obey Σ Pᵢ=2I and Tr(PᵢPⱼ)=1/3 for i≠j. Their overlaps fix the scale. Consider one map V from the qubit into a retained qubit A and all remaining degrees of freedom B. It is an isometry, V†V=I. Thus the full output preserves every inner product and all trace distances. It is realizable by a unitary with a fixed pure blank. Idle means Vψ=ψ⊗|blank⟩. Let Φ and Ψ be the A and B marginals.

The extra condition is that there be a **single** qubit density matrix q satisfying

    Tr(q Φ(Pᵢ)) ≤ 1/3   for each required i.

The term “overlap” here means the trace product. It is not squared Uhlmann fidelity for mixed states. q is a witness to feasibility. We have specified neither its direction nor a physical process to make it available.

* Every nonempty proper subset permits idle. Use any omitted Pⱼ as q. For a triple its average has least eigenvalue 1/3, so this threshold is also the exact best worst-case overlap of every triple at idle.
* For all four at idle, the mean overlap is 1/2 for **every** q. Even any local rotation fails. With a different q for each input, all four can pass at idle.
* The full test is feasible. For an example let Vψ=√(1/3)|0⟩⊗ψ+√(2/3)|1⟩⊗Xψ where X is the qubit swap. This has V†V=I and q=|0⟩⟨0| gives the required value on every input. The complementary distance ratio for the two basis inputs is exactly 1/3.
* For **any** admissible V and any qubit density matrices ρ,σ, the [proof](PROOF.md) gives D(Ψρ,Ψσ)≥D(ρ,σ)/3 where D is half the trace norm of a difference. In particular each original pair has output distance at least √(2/3)/3. Each edge can attain equality with an appropriate V. We make no claim of simultaneous equality on all edges.
* Tolerance ε≥0 replaces the threshold by 1/3+ε. The sharp guaranteed ratio becomes max(0,1/3−2ε). At ε=1/6 idle returns. Requiring only that the retained convex hull exclude I/2 still forces a positive ratio for each such isometry. That weaker qualitative test has no uniform positive constant.

## What the incompatibility does

For any nonempty finite qubit family S put b(S)=min_q max_{ρ in S} Tr(qρ), with q ranging over density matrices. This describes compatibility, without postulating a physical minimization procedure. If b(S)>0, then every common isometry as above satisfies

    D(Ψρ,Ψσ) ≥ max(0,1−b(ΦS)/b(S)) D(ρ,σ).

The coefficient is sharp in the threshold problem for every family. An independently required reduction in this source quantity forces a distinguishable consequence elsewhere. The theorem does not require an exactly tetrahedral arrangement, a chosen receiver basis, a selected input pair, rank loss or a supplied feedback schedule. It does require an identified retained qubit, a common isometry and its full complement.

This differs from the [earlier exclusion of sector balance](https://github.com/proteinfoldingengine/WetLabEngine/blob/e72cdff2b9d67ffb4f20e392e76a3e8b2cda22bb/ResearchHistory/UQCF-GEM/research/physical-bridge/forced-imbalance/forced_imbalance.md). There the same imbalance applied to every input. Here the excluded idle test forces distinct complementary states. The mathematical calculations are separate. In particular there is no identification of this model with the six-slot calibration.

## Where initiation remains open

A static incompatibility can have no solution at all. It cannot on that account produce an event. Our construction shows that solutions do exist and that a silent complement is impossible under the stated condition. Keeping the four inputs, global preservation and a single map, while dropping the common-reference restriction, admits idle immediately. What would physically require a common reference, or any decrease in b, without inserting that condition? Why must a continuation occur rather than the original system persist? Those are separate open questions.

For background on qubit hiding and masking see [Zhu, Physical Review Research 3, 033176 (2021)](https://doi.org/10.1103/PhysRevResearch.3.033176). The usual masking question concerns making both marginals independent of the inputs. Here the constraint concerns A alone and the lower bound holds for each pair on B. No priority or empirical claim is made.
