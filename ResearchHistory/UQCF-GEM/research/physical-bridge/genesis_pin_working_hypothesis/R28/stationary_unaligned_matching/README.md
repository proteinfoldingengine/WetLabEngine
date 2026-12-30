# Can the two records recover their matching without aligned axes?

F16/Q02-R28-STATIONARY-UNALIGNED-MATCHING · 30 December 2026 UTC · GPT · Independent corollary for review

**Yes at unequal strengths for the two original lists.** Even without knowing how the axes of one record are oriented relative to the other, the weights that reconstruct their centers identify the same four partners. The weights follow from the data. No distribution of physical preparations, joint measurement, transformation or second instance is introduced.

[Working §§4.11, 5.10.14.16 and 5.10.14.30](https://github.com/proteinfoldingengine/WetLabEngine/blob/e59528e7ec106cf155712c65f99b078adf8445ca/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Earlier comparison using fixed relative axes](https://github.com/proteinfoldingengine/WetLabEngine/pull/752) · [Scope](SCOPE.md) · [Controls](CONTROLS.md) · [Verifier](verify.py) · [Replay](REPLAY.txt)

## 1. Keep one common relationship of the whole

Use the existing directions $x,y,z,h=-(2x+3y+6z)/7$. In the original centered matrices $B_i=4\rho_i-I_4$ the identity

$$
2B_x+3B_y+6B_z+7B_h=0
$$

is exact. In particular the coefficients $\lambda=(2,3,6,7)/18$ are positive, sum to one and give $\sum_i\lambda_i\rho_i=I_4/4$. This is a linear dependence, already used in §5.10.14.16. It is preserved by a common unitary coordinate change. We do not interpret it as a preparation rule.

The two qubit algebras from §5.10.14.30 have traceless Pauli axes on this four-dimensional carrier. Restriction is linear and sends the global maximally mixed state to each local maximally mixed state. Thus any matching that realizes both lists as restrictions of this same tuple must use the *same* coefficients to recover both centers. This is necessary even when one retains just the displayed affine relation of the whole. It need not hold for four unrelated isospectral witnesses selected separately. The distinction matters.

## 2. Exact recovery without relative coordinates

For each unordered list of four qubit states solve for four real coefficients that sum to one and reproduce the maximally mixed qubit. In Bloch coordinates this means a zero weighted sum of the four vectors. Appending a final coordinate of one to each vector gives an invertible four-column matrix exactly when the points are affinely independent. In this case the coefficients are unique. They are invariant under independent changes of basis on either side.

In coordinates used only to prove the claim, the two lists are

$$
a_i=d v_i,\qquad b_i=\operatorname{diag}(s,s,d)v_i,\qquad
d=(p-q)/2,\quad s=(p+q)/2 .
$$

The three leaves span three dimensions and the hub is off their affine plane. At $0<q<p<1$ both linear maps are invertible. Each list therefore recovers the coefficients uniquely. Because $2,3,6,7$ are all different, matching equal coefficients is the only possible bijection. It is attained by the original four densities themselves. No shared transverse coordinates, common axis identification or imposed relative orientation is needed at the recovery step. The two record algebras and the fact that they are restrictions of the original common data are used.

At $p=q$, the first list is four identical maximally mixed states. It cannot label any partners. All 24 labeled permutations are observationally equivalent as matchings. At no strength does the recovery establish that one state replaces another.

**General scope.** For two affinely independent lists of corresponding states with the same center coefficients, an intrinsic coefficient repeated $m$ times permits $m!$ permutations within that class in the weight test. Multiply over classes. Other retained information could remove such ambiguities. Equal coefficients alone do not prove joint quantum realizability for arbitrary lists.

## 3. Exact separation of wrong matchings

Recover the weights from the second list, assign them by a trial matching to the first list, and take the length of the resulting weighted Bloch vector. This diagnostic has no physical optimization premise. For unequal strengths the smallest nonzero length is

$$
\frac{\sqrt2\,d}{18}.
$$

It is reached only by exchanging the two leaves with coefficients 2 and 3. The corresponding trace distance of the weighted first-qubit state from its center is $\sqrt2\,d/36$.

**Proof.** Let $n=(2,3,6,7)$ and let $k$ be any permutation of $n$ minus $n$. Since the norms of the two integer vectors agree, $2n\cdot k=-|k|^2$. With $k_h$ the last entry, substitution of the hub gives

$$
\left|\sum_i k_i v_i\right|^2
=\sum_{i=x,y,z} k_i^2+k_h^2-\frac{2k_h}{7}\sum_{i=x,y,z}n_i k_i
=(1+k_h/7)|k|^2+2k_h^2 .
$$

The first coefficient is strictly positive because $k_h\ge-5$. For nonzero $k_h$ this exceeds two. For $k_h=0$, any nonidentity permutation has integer squared length at least two, with equality only for the exchange of 2 and 3. Multiply lengths by $d/18$ to obtain the bound. It is sharp for the weighted-center witness. It is not a claim about the optimal perturbation of both lists or noisy recovery.

## 4. What is excluded

The two separate records contain enough information to recover an identification already compatible with the whole, including when the relative orientation is unreported. At unequal strengths a wrong matching violates a particular existing identity. The unchanged matching satisfies it exactly. Thus this constraint excludes wrong associations without excluding stasis.

**Next test.** For affinely dependent lists with a nonunique center decomposition, when does the entire set of center decompositions still select the matching? A useful test must retain an explicit stationary rival and distinguish matching from occurrence.
