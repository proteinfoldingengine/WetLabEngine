# Can one weighted comparison pin down the same record?

F16/Q02-R28-WEIGHTED-FRAME-ALIGNMENT (WFA) · three prior-access investigations · working §5.10.16.43, companion to [195] · 28 December 2026 Phoenix · conditional derivation for independent review

[Parent manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/700058c513d18ac52b8aaced75a20e778eb6ae2b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8166790973) · [prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f62a92c47c6b88261885471188bb12298fd3ee23/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weighted_frame_alignment/SCOPE.md) · [frozen programs](https://github.com/proteinfoldingengine/WetLabEngine/tree/bee3edc0dac8240e9b5957a1698d686b1c7fd4cf/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weighted_frame_alignment/)

## 1. What is given

Use the strict full-rank five-ray frame of §5.10.16.15 and [§42 TFR](https://github.com/proteinfoldingengine/WetLabEngine/blob/5f4c1cba900d6cc244a3f5291ee1a3cb0e35bd82/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/twin_fixed_retention/README.md) on its five-dimensional occupied space V. Three unit rays x₁,x₂,x₃ have distinct signatures and squared pair overlaps 4/5,1/2,2/5 in order 12,13,23. The two other unit rays b,z have squared mutual overlap 1/9. Their projections onto A = span{x₁,x₂,x₃} can be aligned to the same √q r, where r is unit. Write H = A⊥ and b = √q r + h_b, z = √q r + h_z. The residuals span H. All |⟨x_j,r⟩|² = p = 1/(3q) lie strictly between zero and one. Choose phases so the three inner products are positive. Let P_v denote a unit ray projector and P_j = P_(x_j). Use the signed sharp decoder Z of §15 supported on H, with Z²=P_H. Its sign reverses on exchanging the twins. No historical meaning is assigned to a ray.

A comparison Φ on V is hypothetical. A reversible unitary comparison preserves global quantum information. We also prove an algebraic extension for completely positive trace-preserving maps, without assuming that every such map preserves information. A fixed reference across two descriptions is a premise. Nothing here supplies an earlier state, new physical system, actual comparison, event, clock or physical access. Weighted sums are calculable from existing projectors. There is no preparation of a new state.

## 2. Geometry. A sharp test using one weighted sum

Fix P_b and P_z individually under Φ. Form D = Σ a_j P_j with a_j ≥ 0, Σ a_j = 1. Require Φ(D)=D, an equality of operators evaluated in one frame. These three requirements force Φ to be the identity on the entire occupied space **if and only if**

1. all three weights are positive, and
2. r, Dr, D²r span A.

The second condition says that r is cyclic for D on A. Compare [§39 CFR](https://github.com/proteinfoldingengine/WetLabEngine/blob/67d956f62d98622d6a6624a7a05304e4c6f617d5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cyclic_frame_retention/README.md), which fixes P_r separately and tests the unweighted sum. Here neither P_r nor H is required to stay fixed in advance.

**Proof.** In a Kraus representation Φ(X)=Σ K_l X K_l†, each K_l sends b and z into their respective lines. The two lists of scalar multipliers are unit vectors. Since ⟨b,z⟩≠0, trace preservation gives their inner product one. Rotate Kraus indices so K₀ fixes both vectors and all other K_l kill both. Whenever K₀v=v, contraction implies K₀†v=v and every other K_l v=0. In the identity ⟨v,Dv⟩=Σ⟨K_l†v,D K_l†v⟩, the zeroth term exhausts the sum. Hence D K_l†v=0 for l>0. Applying Φ(D)=D to v now gives K₀Dv=Dv. This propagates the fixed vectors through powers of D.

Starting at b gives D^k b=√q D^k r for k=1,2,3. Invertibility of D on A and cyclicity imply that these span A. Together with b and z they span V. Thus K₀=I and all remaining Kraus matrices vanish.

If a weight vanishes, the sum of ran D and span{b,z} has dimension at most four. A phase on the orthogonal complement fixes D and both targets. With full support but failed cyclicity the orthogonal complement in A of span{r,Dr,D²r} reduces D by Cayley–Hamilton. A phase there again works. These are reversible counterexamples. A nontrivial such phase has to move a singleton projector. Otherwise that singleton's nonzero overlap with a fixed twin forces its vector to be fixed as well, for each singleton, contradicting full span.

### Weights that always work

One can choose the weights intrinsically from the given frame, once a rule for weighting is adopted. Order singleton indices by their distinct overlap signatures, then choose the first ordered pair i,j for which r is outside span{x_i,x_j}. Such a pair exists by independence. Denote the remaining index by k. Try

    D(t) = 2P_i + P_j + t P_k,     t = 3, 4, 5.

Normalize the first successful sum by 3+t. This rule is invariant under presentation order, ray phases and twin exchange. The choice of a weighting rule is mathematical and carries no physical priority.

At t=0 the two nonzero eigenvalues are distinct, since the two rays are independent and nonorthogonal. The projection of r onto their plane cannot be an eigenvector. Otherwise ⟨x_i,D(0)r⟩ and ⟨x_j,D(0)r⟩ would coincide, whereas the real part of their difference is √p(1−Re⟨x_i,x_j⟩)>0. Thus r has components on both positive eigenlines and on the kernel in A. The determinant of [r,D(t)r,D(t)²r] in A is nonzero at zero, and is a polynomial of degree at most two. Its cubic coefficient vanishes because P_k r and P_k²r coincide. At least one of the three trials succeeds. No optimality claim is made for the number of trial weights.

## 3. Observer. When one scalar suffices

Under a unitary comparison Φ(X)=UXU† fixing both twins as rays, fix one effect D in the original frame and average its probabilities on the transformed singleton records with the same weights a_j. It is a positive contraction supported on A. It commutes with Z and gives the same expectation on both twins. Its deficit is

    Δ = Tr D² − Tr(D U D U†) = ½ ‖D−UDU†‖²_HS.

Hence Δ=0 forces the identity channel for the chosen full-support D. The test is one weighted statistic on three input rays, not a single-shot observation. The phase counterexample from §2 excludes a test using only two of these ray inputs, even with full tomography of those inputs, under twin preservation alone. It also excludes every single weighted effect if the two conditions fail and the only observation is on that aggregate. No corresponding sufficiency claim for a scalar with general nonunital channels is made.

**If the decoder is also fixed**, U commutes with Z and hence preserves H. Remove the common phase on b,z. Their projections then give U r=r and U restricted to H equal to identity. In this narrower class D=D(0)/3 already suffices by cyclicity on A. A single input x_i fails because a phase on the remaining direction in A orthogonal to r and x_i is invisible. There is also a stability estimate. Write C=[r,Dr,D²r] on A and m for its least singular value. Then

    m² ‖(U−I)|_A‖²_HS ≤ ‖(U−I)C‖²_HS ≤ 5‖[U,D]‖²_HS = 10Δ.

The last two columns are [U,D]r and [U,D²]r with norms at most ‖[U,D]‖ and twice that, since D is a contraction.

**Remove the anchor.** If the test is carried along to UDU†, the statistic is Tr D² for every U, including the TFR reflection that displaces every singleton. Geometry supplies a reproducible choice of effect within a frame. It does not require that the original effect be available unchanged across frames.

## 4. Initiation. What would really change recoverability?

Let B=span{b,z}. Fixing the two nonorthogonal pure targets already fixes every operator supported on B by the first Kraus argument. Equivalently P_B Φ*(E) P_B=P_B E P_B for every effect E. Every fixed test on the targets, every prior and every decision rule therefore has identical statistics. The three singleton survival deficits can be positive with exactly zero change in the target recovery task.

**A stricter control with the decoder still available.** Keep both twins, A, H and the same decoder Z. For a unit s in A test the possible accessible algebra

    M_s = End(H ⊕ span{s}) ⊕ ℂ I_(A ⊖ span{s}).

This is a supplied family of restrictions of one fixed whole. All contain P_A, P_H and Z and are of identical abstract type. They differ in which additional coherences are accessible. Write λ=|⟨s,r⟩|². For equally likely twins the optimal success is (1+D_s)/2, with

    D_s² = (1−λ) D_H² + λ (8/9),
    D_H² = (1−q)² − |⟨h_b,h_z⟩|².

Here D_H is unconditioned contrast on the H block. The scalar block has equal probabilities on both twins. The compressed vectors on the other block have equal squared norm 1−q+qλ and mutual product ⟨h_b,h_z⟩+qλ. Their projector difference has trace zero and opposite nonzero eigenvalues of magnitude D_s, yielding the formula by squaring. This ranges from the decoder contrast to the full trace distance. The slope q‖h_b−h_z‖² is positive.

Even the three singleton calibration probabilities |⟨s,x_j⟩|² can agree while D_s differs. Choose k with nonzero coefficient in the expansion of r in the singleton basis. Let a be the unit normal in A to the other two singletons, and d the unit normal in A to a and x_k. Then ⟨a,r⟩≠0. Also ⟨d,r⟩≠0, since otherwise r would lie in span{a,x_k} and the equal nonzero overlaps on the other two would require identical magnitudes of their overlaps with x_k, contrary to the given table. Phase a,d to have positive overlaps with r. The lines s±=(a±d)/√2 have identical weights on each singleton because each singleton annihilates one cross term. Their λ values differ by 2|⟨a,r⟩⟨d,r⟩|. Thus their optimal recovery differs even with identical calibration triples. The additional twin weight qλ separates the two. This is a matched partial calibration test, not a match of complete evidence or an actual history. Compare the different tensor-factor test of §5.10.16.25.

The same entire structure with fixed access and no previous read remains admissible. The stronger comparison shows exactly where an apparent change in capability can enter through the embedding of the allowed tests. It removes no assumption of actual occurrence. Next ask whether one of the existing relationships can select both the accessible algebra and its identification across putative contexts, without evaluating any probability against an externally retained effect.

## 5. Checks, context and limits

[Scope](SCOPE.md) · [coordinates](direct.py) · [Gram verifier](verify.py) · [table](records.psv) · [replay](REPLAY.txt)

Both deterministic passes agreed on all 144 indexed rows and 36 matched comparisons. Each row lists sign, twin exchange, the three singleton indices from zero, t, rank on A, cyclic dimension and whether the anchored reflection deficit is positive. Every sampled cyclic dimension was three. The 36 rank-two cases and 108 full-rank cases all detected the particular reflection. The analytical missing-direction controls explain why that observation alone cannot prove uniqueness. All seven altered tables were rejected. These are finite floating-point consistency checks, with independent reconstruction of the table and a direct check of the recovery formula. They cannot replace the proofs. No new numbered campaign, foundational workflow, empirical evidence, physical transformation or priority claim. The general mathematical context includes [Koashi and Imoto on preserving a set of quantum states](https://arxiv.org/abs/quant-ph/0101144).

Run in this directory with Python 3.12 and NumPy 2.3.5.

```sh
python3 -I -c 'import sys,numpy;print(sys.version.split()[0],numpy.__version__)'
for n in 1 2
do
  timeout 120 python3 -I direct.py > "$n.psv" 2> "$n.err" || { cat "$n.err"; exit 1; }
  timeout 120 python3 -I verify.py "$n.psv" > "$n.log" || { cat "$n.log"; exit 1; }
done
cmp 1.psv 2.psv
cmp 1.err 2.err
cmp 1.log 2.log
cat 1.err 1.log
cut -d'|' -f7-9 1.psv | tail -n +2 | sort | uniq -c
sha256sum direct.py verify.py 1.psv 1.err 1.log
cmp 1.psv records.psv
```
