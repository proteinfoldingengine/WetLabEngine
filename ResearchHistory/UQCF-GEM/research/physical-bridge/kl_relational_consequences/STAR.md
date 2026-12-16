# The same record capacity permits opposite relational consequences

Consider a star with two holders and $n\ge2$ leaves. Each input leaf is 1, 2 or c (duplicated). A legal terminal has only singleton values and preserves every singleton initially present. A quantum correction is an isometry from these $3^n$ inputs to terminal charts and k tag directions, including the blank. Terminal inputs are fixed with that blank. The [stock chart functions](https://github.com/proteinfoldingengine/WetLabEngine/blob/9c34efe24a9e73f24a2350cf1bbd0fc8bf0e76ff/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L10-L33) supply the reachability criterion and cover statistic. The isometry and terminal requirement remain assumptions.

## Exact threshold for preserving the original cover

The cover number is one when a single holder contains all leaves. This gives the input set $\{1,c\}^n\cup\{2,c\}^n$ and precisely two terminals, the two constant strings. Its input dimension is $N=2^{n+1}-1$. If every cover-one input must retain that consequence, isometry requires

$$
2k\ge N,\qquad k\ge2^n.
$$

If k is smaller, any feasible terminal isometry has a subspace of dimension at least $N-2k$ in the cover-one inputs that ends entirely at cover two. This follows by taking the kernel of the output projection onto the $2k$ cover-one directions. It can be a coherent subspace. It need not contain any specified basis state. On the maximally mixed cover-one input the loss probability is at least $\max(0,1-2k/N)$.

**Sufficiency and tunable loss.** Use one orthogonal flag for each subset of duplicated leaves, including the empty subset. Preserve the singletons. Different inputs with the same flag have disjoint terminal supports because they differ on a preserved singleton. Inputs with different flags are orthogonal. Thus every normalized choice of legal amplitudes on each column is an isometry. Swapping nonterminal blanks with their images gives a unitary completion.

For any fixed p in the unit interval, on each nonterminal input with cover one assign total probability p uniformly to legal constant strings and the rest uniformly to the remaining legal strings. Use real nonnegative square roots. Both classes exist for these inputs. On initial cover two, distribute uniformly over all legal terminals. Terminal blanks stay fixed. Holder exchange fixes all flags and permutations of leaves relabel the flag subsets. Both symmetries hold. For the input projector P onto cover one the pulled-back cover-one effect is

$$
V_p^\dagger(P_{\rm terminal}\otimes I)V_p=P_{\rm unchanged,\;one}+p P_{\rm damaged,\;one}.
$$

Disjoint output supports prove the full operator identity, including coherences. At p = 1 the original cover survives exactly. At p = 0 every nonterminal cover-one input ends at cover two. Both laws use exactly the same flags and distinguish all removal sets perfectly. The consequence differs although the capacity, symmetry and legal edges agree. The ordinary transition probabilities can vary here. See [the two-leaf control](READERS.md) for the stronger equal-probability test.

**If the old cover is required to persist**, initialize just one leaf to a singleton and all others to c. The only cover-one endpoint consistent with the retained singleton has every leaf equal to it. Every ordered pair of leaves can therefore transmit this classical label perfectly under the same operation. With worst cover loss at most $\epsilon$ the corresponding probability gap is at least $\max(0,1-2\epsilon)$. This is copying an orthogonal label, with no claim of copying arbitrary quantum states. With a holder-invariant tag and exact cover preservation, the all-c input also forces the normalized sum of the two constant strings times a single tag vector, by holder exchange.

## Exact independence threshold with the inherited holder action

There is a separate $2^n$ theorem for an **incompatible** requirement. Suppose every single-leaf output depends only on its own input across arbitrary quantum product preparations. The joint map need not be assumed to factor. Let the two holder names exchange simultaneously, acting trivially on all tags as in the [archived lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L35-L55). No permutation symmetry of the leaves is required.

1. At each site every singleton superposition is fixed locally because terminal inputs are fixed and the marginal is independent of the other inputs. A pure local output factors from the rest.
2. Duplicate just one site j and put arbitrary singleton vectors on the others. Those spectators factor out unchanged. By linearity the remaining vector on j and the tag is common to all spectators. Apply simultaneous holder exchange. Spectators transform identically on input and output, and c is fixed. Thus this vector belongs to the positive eigenspace of the singleton flip at j times the tag. That eigenspace is one-dimensional, spanned by $h_+=(1+2)/\sqrt2$. So the j marginal at c must be pure $h_+$.
3. Independence now forces the same pure output at every duplicate even when several are present. For any duplicate subset S all visible factors are pure. The tag factors out and depends only on S by linearity on spectator superpositions. For each S set the singleton spectators to $h_+$. The $2^n$ orthogonal inputs have identical visible output $h_+^{\otimes n}$. Their tags must be mutually orthogonal.

The entire visible channel therefore equals the product of local corrections that retain the singleton block, map c to $h_+$ and erase cross terms between these sectors. Conversely, one binary flag per leaf realizes exactly that map. The minimum tag dimension is $2^n$, equivalent to n binary flags. This is not an exponential number of bits.

For an input with at least one singleton and r duplicated leaves initially at cover one, the independent channel retains that cover with probability $2^{-r}$. With every leaf duplicated the probability is $2^{1-n}$. Off-diagonal entries of the pulled-back cover effect vanish by disjoint supports, so the maximum cover loss over all inputs is exactly $1-2^{1-n}$.

| Leaves | Minimum tag dimension to preserve cover | Minimum for independent marginals with holder-invariant tags | Worst cover loss under independence |
|---:|---:|---:|---:|
| 2 | 4 | 4 | 1/2 |
| 3 | 8 | 8 | 3/4 |
| 4 | 16 | 16 | 7/8 |
| 5 | 32 | 32 | 15/16 |
| 6 | 64 | 64 | 31/32 |

The two minima refer to separate implementations. No amount of storage makes exact preservation and independent marginals jointly possible on this input family. Their incompatibility follows already from the singleton transmission test above, without holder symmetry.

If a tag can itself carry holder information, step 2 can fail. See the [63-tag test at six leaves](NOSWAP.md). This distinction is important when comparing the [earlier discussion of reduced independence and product structure](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7755271474).

[Tests](star.py) · [Output](star.txt). Sparse support checks cover two through six leaves, comparing every possible pair with the stock factor routine through four leaves. The n-leaf assertions follow from the proofs.
