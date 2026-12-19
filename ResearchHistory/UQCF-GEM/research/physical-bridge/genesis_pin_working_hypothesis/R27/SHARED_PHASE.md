# What can the quartet share without a named reference?

F16 · proposed Q01-R27-SHARED-PHASE · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics, author replay. Independent scientific review pending.

**The full R27 quartet defines phase agreement intrinsically. It leaves the physical sharing of a reference undetermined.** This is a binary relation for this quartet. It does not reconstruct an arbitrary continuous phase or give an absolute phase standard.

## A relation on the original geometry alone

Use the [intersection construction](INTRINSIC_VISIBILITY.md) and [availability calculation](PHASE_AVAILABILITY.md). Let Pᵢ denote the four ray projectors, A and B the two nonorthogonal intersection projectors, K = AB−BA, C = iK·131/√384, and h = √6/9. Then tᵢ = tr(CPᵢ) is h times (−1,−1,1,1) in archived order. Define

    Rᵢⱼ = tᵢ tⱼ / h².

The entries are ±1, with Rᵢⱼ Rⱼₖ = Rᵢₖ. Every closed chain has product +1. Rephasing the rays, applying a common unitary, exchanging A,B or conjugating the entire geometry preserves the relation. Any assignment of signs realizing it is unique up to one global reversal, since choosing one sign determines the rest. The calculation does not need to choose that sign.

There is a simpler independent check. For distinct rays, agreement is exactly the middle of the three scaled overlap levels 3490, 3844, 4770, namely 5184 tr(PᵢPⱼ) = 3844. Thus even the overlap table identifies this particular partition. It does not certify the entire complex geometry. The partition also appears in [ALIGNMENT](ALIGNMENT.md). The new question is how much of it can survive without an identified reference.

## A sharp comparison bound, conditional on joint inputs

Grant one product input Pᵢ ⊗ Pⱼ from the full 16 ordered possibilities, including equal indices. This additional resource is absent from the purely geometric argument. Define the gap of a yes/no effect as the minimum yes probability for agreement minus the maximum for disagreement. There is no prior over inputs.

    M = C ⊗ C = −(131²/384) K ⊗ K
    F = (I + M)/2.

The signed operator M has eigenvalues +1 and −1 twice each and zero five times. F is an effect. Its probabilities are 29/54 and 25/54, giving gap **2/27**. For an upper bound, subtract the uniform average of the eight disagreement states from that of the eight agreement states. The difference is h² M/2 by the single-input identity. Its positive eigenvalues sum to h², bounding any effect's worst-case gap. The averages are proof devices. No physical mixing is required.

In the rephased coordinates of the previous note, C is purely imaginary and M is real symmetric. Hence a real joint effect achieves the unrestricted optimum. Separate real tests with classical coordination give gap zero. Conjugating just one input flips agreement and preserves each local real path probability. This holds branch by branch for finite adaptive protocols without additional shared quantum resources. A real joint effect is a stronger resource. Merely writing the tensor product creates no physical comparison.

## Exact control with two archived relays

Grant two [sector outputs](RELAY_COMBINATIONS.md) conditionally independent given the inputs and references, each with its own archived Bell probe. Forget the reference identities. For the first control, let reference class signs U,V each be fair with correlation r = E[UV]. Within each class draw the member independently and uniformly, independently of the inputs. These are explicit control choices.

Let D be the single-relay sector table from [the previous test](PHASE_AVAILABILITY_REPLAY.txt). Write a,b for the means of its first and last two columns. For a fixed input, matching its reference class gives distribution a and mismatching gives b after the within-class average. Expanding the product gives

    pᵢⱼ = (a+b) ⊗ (a+b)/4 + r Rᵢⱼ (a−b) ⊗ (a−b)/4.

Each marginal is (a+b)/2 for every input. The difference between agreement and disagreement is r (a−b) ⊗ (a−b)/2. The sector states are fixed and orthogonal, so the best gap for fixed known correlation convention equals total variation,

    |r| (‖a−b‖₁/2)² = |r| · 121/26244.

Perfectly shared classes yield about 0.461 percentage points despite identical marginals. Independent choices give exactly zero. Flipping the correlation sign exchanges the interpretation of the two distributions. This equivalence is confined to the stated family. It concerns the retained joint sectors alone.

### Removing the weighting requirement for shared classes

Suppose only that the two references belong to the same class, with arbitrary identities and weights, still with conditionally independent relay outputs. Put w = (0,1,3/67), g = 112/1809, t = 3/67 + g/2. The mean score w is 3/67 for a class match and at least 3/67+g for a mismatch. Thus the centered scores have magnitude at least g/2 with equal signs exactly for agreement of the inputs. On observed sectors k,l use the effect

    Eₖₗ = ((wₖ−t)(wₗ−t) + t(1−t))/(1−t).

Its entries lie in [0,1]. The uniform gap is at least g²/[2(1−t)] = 784/378081, with equality for this effect over the allowed choices. No optimality claim is made for this second bound. The reference identity may differ on the two sides. The same-class condition is still supplied.

## What remains open

Both r = 0 and r = 1 preserve the original quartet and identical single-relay statistics. The geometry cannot force a nonzero correlation under these premises. The next test is whether any existing joint consistency condition excludes the independent completion without installing a shared resource. No measurement, interaction, clock or physical onset follows from the algebra.

Related context includes [Hardy and Wootters on real quantum tomography](https://arxiv.org/abs/1005.4870) and [Barnett, Chefles and Jex on quantum state comparison](https://arxiv.org/abs/quant-ph/0202087). The present task compares phase classes, including different rays within one class.

Run python shared_phase.py in this directory with SymPy and assertions enabled. It imports phase_availability.py and intrinsic_visibility.py. The [verifier](shared_phase.py) checks the operator identities, 16 products, 128 shared-class combinations and symbolic correlation formula. [Replay](SHARED_PHASE_REPLAY.txt).
