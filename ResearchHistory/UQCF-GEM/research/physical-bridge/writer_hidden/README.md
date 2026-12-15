# A writer and an exchange produce a distinction hidden from every proper subset

December 15, 2026 · Conditional construction · External review pending

[Revision 25](https://github.com/proteinfoldingengine/WetLabEngine/blob/90f404b30b078c7468913a632719b2234ad4ad0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md) · [Previous three-site test](https://github.com/proteinfoldingengine/WetLabEngine/blob/1f8b325598931a83363032ca3cbd6cff5ed4dcdf/ResearchHistory/UQCF-GEM/research/physical-bridge/symmetric_pair/README.md) · [Archived writer and exchange](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py#L29-L58) · [Stopped effects](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/downstream.py#L13-L18)

The previous example put a three-site coherence in the initial density matrix. Here a product input, the existing weak writer and the existing reflection generate a different, four-site example. No target amplitudes, relative phase, measurement outcome or many-body coherence are specified in the starting state. The chosen wiring and the outer basis states are essential. This is a new composition of old operations. No archived caller has been identified that implements this composition.

## 1. Where the direct attempt fails

For the original intact writer V at strength 1/2 the pointer alone carries the channel 7ρ/8 + I Tr(ρ)/24. This is injective. Distinct input states cannot become indistinguishable on every proper subset by this encoding alone. Moreover, the original exchange R on that writer's own intact output satisfies RV = V. The successful construction needs a different contact.

## 2. Product to higher-order coherence

Use qutrit basis z,x,u. Represent the emitted nine-slot operator token in matrix-unit coordinates L (row), D (column), with pointer B. The archived isometry becomes

    V|v⟩ = Σj (3|v,j,j⟩ + 7|j,j,v⟩) / √216     in L,D,B order.

Retain D untouched and use the reduced active state. Supply A = u and C = z independently. Regard A,B as the row and column of a new token for the archived exchange with C. Apply its unchanged matrix in A,B,C order. It exchanges |u,x,z⟩ and |z,x,u⟩ and fixes the complement. This reuses the physical pointer as a token column. The tensor split, orientation and ability to rewire factors are assumptions.

Start B in x. In active order L,A,B,C define

    p = |x,z,x,u⟩
    qj = |x,u,j,z⟩       rj = |j,z,x,u⟩      j = z,u.
    ρ = [100 |p⟩⟨p| + Σj |3qj + 7rj⟩⟨3qj + 7rj|] / 216.

This expression follows by substitution, without choosing an output state for R. Compare the actual run with a control pinching B between x and its complement immediately before R. This is equivalent to dephasing the displayed mixture in its word basis. No pinching is performed on the actual run.

    Δ = ρ − ρcontrol = (7/72) Σj (|qj⟩⟨rj| + |rj⟩⟨qj|).

Each pair of words differs at all four positions. Every partial trace over a nonempty set therefore kills Δ. The 4 singles, 6 pairs and 4 triples agree exactly. The active trace distance is 7/36. Before R the same distance was accessible on L,B alone. The distinction has changed where it is accessible. This statement concerns the active quartet. Including the untouched column D in a receiver would change the access test.

**Genuine four-party entanglement.** For a pure state product across any bipartition, the magnitude of its qj,rj matrix element equals the geometric mean of its populations on the two words obtained by exchanging the indices on one side of the cut. On each of the seven cuts at least one such hybrid word has zero population in ρ. By positivity it is absent in every pure state in every decomposition. Thus any mixture of pure states product across possibly different cuts would have zero qj,rj entry, contradicting 7/72. The dephased control is a mixture of product words.

## 3. A local consequence with no address in the later generator

Use all six swaps equally, H = Σi<j Sij, with dimensionless s and U = exp(−isH). Define σ = (+1,−1,+1,−1) in L,A,B,C order. The exact active-site contrast for input x is

    Δj(s) = σj (7/216) sin⁴(s) diag(1,−2,1).

The signed differences sum to zero. A readout averaging sites erases the signal. At s = π/2 the single-site trace distance is 7/108. The stopped five-tag distributions differ by total variation 175/3888. The tag-0 effect alone is |z⟩⟨z| and its probability difference has magnitude 7/216. At B, the original pointer, it gives 167/648 versus 73/324. The distinction starts at fourth order, with no waiting interval. The two outer roles and the inner roles enter the preparation differently even though the later Hamiltonian treats all sites alike.

**Exact certificate.** The replay constructs integer spectral numerators 384 Pλ for λ in {−2,0,2,6} by Lagrange interpolation in H and checks H Pλ = λPλ and ΣPλ = I. It groups Pλ Δ Pμ by λ−μ and traces all but each site. After removing the stated signed local factor the coefficients at 0, ±2, ±4 are 6/16, −4/16, 1/16, with all others zero. This is sin⁴(s). The certificate uses integer matrix products on the analytical input 216Δ checked against the numerical construction. A two-body Hamiltonian requires at least three nested commutators to expand a single-site observable to support on four sites. Real initial matrices, real swaps and a diagonal test remove odd orders. The nonzero quartic coefficient reaches that bound. Any single edge alone fails at all parameters because the two-site input reductions already agree.

## 4. Does an earlier outcome matter?

Apply the archived [first projector](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/atomic_actualization.py#L40-L54) P0 = I − |z⟩⟨z| and its complement to (z+u)/√2. Both branches occur with probability 1/2. Pass the resulting state through the same writer, reflection and uniform law. The outcome flag never controls a gate. This uses one face and both its outcomes, not the full stopped sequence as a producer. The receiver uses the stopped effects. An incoherent equal input mixture gives the same conditional cases.

For either branch the actual versus pinched distinction still has equal proper reductions and active distance 7/72. The same Fourier calculation replaces diag(1,−2,1) above by diag(0,−1,1) for input z and diag(1,−1,0) for input u. Thus the occurrence changes which coordinate carries the effect.

| First outcome | Actual L tag 0 at π/2 | Pinched L tag 0 | Difference |
|---|---:|---:|---:|
| z | 79/108 | 79/108 | 0 |
| u | 13/72 | 4/27 | 7/216 |

Only tag 0 is blind on the z branch. The full local state remains sensitive. Pooling the two equally likely branches leaves a tag-0 difference 7/432. The branch comparison concerns the effect of pinching within each branch. The raw states of the two different branches are not matched to each other. This is a narrower test than matching all marginals across all four preparations. A physical control dephasing can be dilated with a retained environment. No information loss in the closed actual writer plus unitary evolution is required.

## 5. What remains supplied

For B = x only two of the nine ordered basis pairs for A,C hide the full difference, (u,z) and (z,u). This is an exhaustive basis scan, not a probability for random continuous states. The joint pattern of signed changes is set by the preparation roles. The earlier event changes the affected coordinate, not which physical pair interacts. No derivation of partner selection, of the tensor regrouping, of timing or of unavoidable interaction follows. The weaker exact claim is that the archived algebra generates a locally hidden and later readable four-site distinction without a prescribed higher-order input. The next test is to obtain the complementary factors and contact from emitted records themselves, preserving their actual physical interfaces.

## Reproduce

Run `python replay.py` with NumPy 2.3.5 and SciPy 1.17.0 from this directory. [Code](replay.py) and [recorded output](results.txt). The bundled [stock](stock/) files are unchanged Git blobs from the [archived package](https://github.com/proteinfoldingengine/WetLabEngine/tree/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock). The script verifies all four IDs and runs the original module. The stopped effects are transcribed from the linked source. Numerical checks, exact coefficient certificates and the support proof are distinct evidence. Independent review remains pending.
