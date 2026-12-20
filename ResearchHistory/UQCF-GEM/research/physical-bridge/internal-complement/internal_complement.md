# Can a family reveal its own complementary degrees of freedom?

F16 / Q02–Q03 · Analytical construction and exact controls · Independent review pending

## Test on the occupied space

Work on the span of the supports, without padding it. Form every Sᵢⱼ = sign(ρᵢ−ρⱼ) by spectral calculus with sign(0)=0. Generate the unital complex star algebra A from all products Sᵢⱼ Sₖₗ. Its commutant A′ consists of all matrices commuting with A. This rule uses the relative orientation of discriminating directions. It uses no supplied labels, threshold, trajectory, operations on a system, or initial partition. Reversing a pair only changes a generator's sign. Relabeling permutes the generators and simultaneous unitary changes conjugate the answer. Choosing even products is an analytical criterion. Quantum consistency does not compel this choice.

When A is a full matrix factor with nontrivial multiplicity, A and A′ furnish a tensor decomposition up to local coordinates. See [Zanardi, Lidar and Lloyd](https://doi.org/10.1103/PhysRevLett.92.060402) for the observable algebra framework. Below the factors are verified directly. A wording caution about [#422](../correlation-transfer/correlation_transfer.md) matters here. Complementary degrees of freedom can be internal to a larger family. This does not eliminate the need for them in a dilation.

The six projectors of Section 4.6 span dimension three. No product of two dimensions exceeding one is three. Their raw differences also have only scalar commutant, by linear equations in the replay. There is no independent pair of full quantum factors in that occupied space. This does not exclude direct sums or a larger physical realization. Neither a three-dimensional input nor a three-dimensional joint image by itself supplies the ambient product required by #422.

## A positive example in the smallest possible product dimension

Display a family in coordinates which make the proof easy. The recovery rule above takes only its four density matrices. For Pauli matrices X,Y,Z and 0<q≤p<1 put

Aᵢ ∈ {X, Y, Z, −(2X+3Y+6Z)/7},   T=diag(p,−q),   ρᵢ=(I₄+Aᵢ⊗T)/4.

Each Aᵢ squares to I and is traceless. The states are full rank. No unused Hilbert space is needed. Differences of the Aᵢ span the three Pauli directions. For each difference D=Aᵢ−Aⱼ, D²=ℓ²I with ℓ positive. Thus sign(ρᵢ−ρⱼ)=(D/ℓ)⊗Z. All products cancel the common Z. They span exactly M₂⊗I because products of Pauli directions span M₂. The commutant is I⊗M₂. Multiplying these algebras spans M₄. This proves recovery from an unpartitioned list, even after any common unitary rotation. In this construction the complementary correlations use only the diagonal part of the second algebra. Entanglement is unnecessary. Four is minimal for a pair of full nontrivial tensor factors, with no claim about a minimum state count.

## Quantitative comparison

The first marginal is (I+kAᵢ)/2 with k=(p−q)/2. The second is I/2 throughout. The global state has two equal-weight blocks (I+pAᵢ)/2 and (I−qAᵢ)/2. Thus global trace distance is (p+q)ℓ/4, first marginal distance is (p−q)ℓ/4 and second marginal distance is zero.

For the [exclusion score C](../exclusion-tree/exclusion_tree.md), the family (I+tAᵢ)/2 has C=|t|. A feasible lower bound is (1−|t|)I/2. Effects wᵢ(I−sign(t)Aᵢ)/18, w=(2,3,6,7), sum to identity and attain the matching error because ΣwᵢAᵢ=0. These weights certify the result and play no role in recovering the factors. Block diagonal common lower bounds and effects combine the two certificates, giving C global = (p+q)/2, C first = (p−q)/2, C second = 0.

The ratio (p−q)/(p+q) holds for every pair and C. At (3/4,7/10) it is 1/29. At p=q both marginals are label independent while all global distinctions remain. Subtracting the product of marginals leaves (p+q)Aᵢ⊗Z/8. The differences of these correlation residuals carry every input contrast. This is a comparison within one family, with no claim that a marginal previously held the information.

## Selection remains open

Using the raw sign operators instead of their even products also yields I⊗Z by multiplying a sign with the matching first-factor Pauli direction. The resulting algebra is M₂⊗span{I,Z}. It contains the states and retains all pair distances and C by the block certificates. Thus two rules derived from exactly the same data expose different amounts of information. The tensor structure is recoverable under the stated rule. Physical access to only one factor, a change of access and compulsory transfer remain underived.

Run python internal_complement.py with Python 3, SymPy and assertions enabled. No claim of literature priority.
