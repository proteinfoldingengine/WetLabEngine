# What follows from sharing one informational element?

UQCF-GEM · Revision 26 follow-up · December 17, 2026, Arizona  
Exploratory mathematics. Independent scientific review pending.

[Thirty-three-site proof](SITES.md) · [Previous conditional magnitudes](../necessity/CONDITIONAL.md) · [Code](check.py) · [Reproduction output](results.txt)

**Sharing alone is insufficient.** Even two exact constraints on the same bit can leave no additional conditional information on either side. A stronger conclusion follows if two otherwise independent systems each carry information about the same two-state element. In that case **all three conditional mutual informations must be positive**. Neither numerical strengths nor particular occupations, phases, preparations, dynamics or a clock are needed for that implication. Independence of the private systems and actual correlation with the common element are separate premises.

## 1. What is shared and what is being tested?

Let the two overlapping structures be AS and SB, with one actual system S and private parts A and B. A joint state is defined on A, S and B once each. Merely matching two marginal states or overlapping two subspaces does not identify a shared physical subsystem. The [shared-middle control](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7796258399) and [occupied-direction comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7809190744) explain that distinction.

We assume finite-dimensional quantum states and ordinary composition. A link is informative when its joint state is not a product. We distinguish the following questions.

| Question | Diagnostic |
| --- | --- |
| Does A contain information about S beyond what B contains? | $I(S:A\mid B)$ |
| Does B contain information about S beyond what A contains? | $I(S:B\mid A)$ |
| Do A and B retain dependence after S is taken into account? | $I(A:B\mid S)$ |
| Does occupation on one side accompany a particular lowering coherence on the other? | Earlier U and V |

For example, $I(A:B\mid S)=H(AS)+H(SB)-H(S)-H(ASB)$ with H the von Neumann entropy in bits. It is a property of the joint density. No system is measured or updated. The notation does not assign a causal direction. U and V test much narrower matrix elements.

## 2. An exact negative control from the reciprocal rows

Take one nontrivial bit in the earlier reciprocal-row construction. Both adjacent pairs require complementary values, with the very same middle bit. The only allowed triples in ASB order are 010 and 101. Every density supported on these two configurations has a two-dimensional matrix

$$
\rho=\begin{pmatrix}t&c\\\bar c&1-t\end{pmatrix},
\qquad 0\le t\le1,\quad |c|^2\le t(1-t).
$$

Tracing out any one part kills the off-diagonal entry. Thus, at fixed t, every one-part and two-part state is independent of c. In particular the two adjacent relationships contain the same bit perfectly for every $0<t<1$. All three conditional mutual informations are equal to

$$
h(t)-h\left(\frac{1+\sqrt{(2t-1)^2+4|c|^2}}2\right),
$$

where h is binary entropy. This follows by diagonalizing the displayed matrix. The answer is zero for $c=0$ and strictly positive for every $c\ne0$. For balanced weights it spans zero to one bit. The two adjacent relationships alone cannot require either answer. All conditional lowering means on the pair marginals vanish throughout. These are alternative static states. No reversible transition between states with different spectra is claimed.

## 3. A qualitative positive result without a numerical threshold

Suppose A and B themselves are independent, so $I(A:B)=0$. Assume $I(S:A)>0$ and $I(S:B)>0$. Regardless of the size of S, the entropy chain rule gives

$$
I(S:A\mid B)=I(S:A)+I(A:B\mid S),\qquad
I(S:B\mid A)=I(S:B)+I(A:B\mid S).
$$

Strong subadditivity makes each right side strictly positive. In this case each private part supplies information about S that cannot be discarded as redundant.

**If the occupied support of S has dimension two, $I(A:B\mid S)>0$ as well.** This follows from the [equality theorem for strong subadditivity, Hayden, Jozsa, Petz and Winter, theorem 6](https://arxiv.org/pdf/quant-ph/0304007#page=4). At zero conditional mutual information S decomposes into a direct sum of tensor products, with independence inside each block between the two respective sides. In two occupied dimensions the possibilities are a product with one private system isolated, or

$$
\rho=\sum_{s=0}^1 p_s\,\alpha_s\otimes |s\rangle\langle s|\otimes\beta_s .
$$

The isolated-system cases contradict one of the informative links. In the displayed case

$$
\rho_{AB}-\rho_A\otimes\rho_B=
p_0p_1(\alpha_0-\alpha_1)\otimes(\beta_0-\beta_1).
$$

Both links being informative makes the right side nonzero. This contradicts outer independence. The conclusion is exact, with no universal positive magnitude guaranteed.

**A criterion without outer independence.** For two compatible AS and SB states on a common qubit S, a completion with $I(A:B\mid S)=0$ exists exactly when either link is a product or both states are block diagonal in the same basis of S. Necessity follows above. For sufficiency, isolate the independent system or use the displayed mixture with the common probabilities and the respective conditional states. Thus incompatible dependence on S can exclude conditional independence without assigning a particular strength.

### Two controls on the assumptions

1. For $A,S,B\in\{-1,1\}$ take the distribution $(1+rAS+tSB)/8$, with $rt\ne0$ and $|r|+|t|<1$. A and B are independent. Each correlates with S. At fixed S their conditional covariance is $-rt$. Both coefficients can tend to zero, showing there is no strength floor and no need for entanglement.
2. Give S three equiprobable values. Let A,B be independent conditional on S with probabilities of one given by $1/2+\epsilon(-5,1,4)$ and $1/2+\epsilon(1,-3,2)$ respectively, $0<\epsilon<1/10$. Both links distinguish the three labels. The two centered vectors are orthogonal, so the binary A,B are also independent unconditionally. Now $I(A:B\mid S)=0$. The two side quantities remain positive. The extra conclusion for a binary S cannot be generalized to arbitrary shared records.

## 4. When can both sides be redundant?

Assume A and B are each qubits and both correlate with S. The size of S is unrestricted. Both $I(S:A\mid B)$ and $I(S:B\mid A)$ vanish simultaneously **exactly** for a state of the form

$$
\sum_{i=0}^1 p_i\, |i\rangle\langle i|_A\otimes\sigma_i^S\otimes
|i\rangle\langle i|_B ,
$$

in suitable private bases with both probabilities positive and distinct conditional states $\sigma_0,\sigma_1$.

To prove necessity, apply the same equality theorem first to the conditioning qubit B, then to A. The isolated-factor cases would destroy an informative link. Thus the state is classical in a basis of B and also classical in a basis of A. The two basis choices coexist because they act on different systems. At any occupied pair of labels the conditional state of S depends only on A's label and also only on B's. Each private bit must carry two distinct conditional states. Hence the occupied label pairs are a matching, up to exchanging labels. Conversely each private bit in the displayed state supplies everything the other one supplies about S. This proves both zeros. The reciprocal example at $c=0$ realizes this exception.

## 5. What survives in the actual model?

[The site proof](SITES.md) gives the exact counts. Inside the original connected components all three conditional informations are positive on 1,240 triples. The 4,216 remaining triples can lose two of the three at the independent product. A state with the same occupation statistics and the same zero U,V can have all three quantities positive on every triple. Joining the two components by a common nonzero lowering equality is a stronger premise, incompatible with retaining the old zero cross overlaps. A requirement of shared identity alone cannot supply it.

The unresolved physical question is what would require the same element to participate informatively on both sides and make the resulting distinction usable. None of the entropy implications establishes use, an interaction or a first event.

## Reproduce

Run `python3 -B check.py --stress > replay.txt && diff -u results.txt replay.txt` with Python 3.10+ and NumPy in this directory. Without `--stress` only the standard library is needed. Retain the sibling folders `necessity`, `joint`, `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The script verifies the parent by digest and replay. The counts of forced triples come from the proof and the enumerated graph. The numerical checks illustrate representative completions. No empirical observation or independent scientific review is claimed.
