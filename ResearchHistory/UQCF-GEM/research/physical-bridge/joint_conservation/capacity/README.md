# How many distinctions does a shared result require?

UQCF-GEM · Exploratory research · 15 December 2026 (Arizona) · Independent review pending

The incidence relation fixes a finite number of independent **origin records** that can be populated at a particular outcome from a specified family of inputs. The same incidence relation permits arbitrarily many unused physical record states. This difference separates a required capacity from an available capacity.

**New result.** Drop the [previous requirement](../consequence/README.md) that *every* legal withdrawal receive positive probability. Let a rule choose either one or both alternatives. If the rule treats all leaf renamings equally and every input with one duplicated leaf must be able to progress, some terminal still needs one independent record per leaf, in addition to its fixed blank. With arbitrary naming preferences, half as many records rounded up suffice. Even distinguishing the two holders does not remove the leaf-symmetry obstruction.

This follows the shared reviews of [common outcomes](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7754638706) and [local channel independence](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7755271474). Here independence means orthogonality of distinct origins conditional on a visible result. It does not mean independence of the individual leaf channels.

## The one-step domain

Two records collectively contain d distinct leaves. The ubiquitous root is suppressed. A terminal has each leaf exactly once. Encode a terminal by the subset of leaves held in record one. A source has one leaf duplicated and every other leaf held once. The [stock rule](../../kl_leaf_access/stock/atomic.py) permits exactly two withdrawals, resolving that duplication either way. Thus terminals are the vertices of a d-dimensional Boolean cube, and sources its edges. There are $2^d$ terminals and $d2^{d-1}$ sources. Each terminal has d possible parents.

Assume an isometry on the blank input space. Terminal blanks stay fixed. Each source can reach its two endpoints and optionally stay at its own source. No other visible outputs occur. At least one endpoint must have positive weight per source. All physical records, including inaccessible environment states, count toward dimension. Let k bound the available dimension *orthogonal to the blank* at each terminal. This tests a specific input and output domain. No repeated use, preparation mechanism or external clock enters the bound.

Two different edges meet in at most one vertex. The inner product of their images can therefore receive a contribution only at that vertex. Since the inputs are orthogonal, the conditional vectors there must be orthogonal too. Comparison with the terminal blank places them in its orthogonal complement. Consequently each positive arrival requires exactly one direction in this counting argument, however small its weight. For arbitrary amplitudes the occupied origin rank at a vertex is the number of incident sources actually reaching it, at most d. That rank concerns the specified pure input columns and includes all complementary systems.

Conversely allocate one orthogonal flag to each arrival at a vertex and take normalized sums for split edges. These images are orthogonal. Swapping each source blank with its image and fixing the orthogonal complement is a unitary extension. In this construction the sources never transfer into one another under any power. Flags can instead be represented by the duplicated leaf when k equals d. They transform under leaf renaming. This realizes a fully symmetric law.

## Capacity with and without symmetry

**Unrestricted choices.** Counting arrivals gives $2^d k\ge d2^{d-1}$. For $\lceil d/2\rceil\le k\le d$, the maximum fraction of sources that can retain both alternatives is exactly

$$
f_{\rm split}=\frac{2k-d}{d}.
$$

Every split consumes one extra slot. To attain the bound, group $2(d-k)$ coordinates into pairs. On each square of paired coordinates orient the four edges cyclically, choosing one destination for each. Each vertex receives one arrival per coordinate pair. Split every edge on the remaining $2k-d$ coordinates. The total load is k everywhere. This construction supplies a pairing and directions. Finite counting alone grants no reason for selecting them.

**Leaf-renaming symmetry.** Require only that the set of positive destinations commute with every permutation of leaves. In a layer connecting sizes t and t+1, all edges have the same choices of low, high or both, since a permutation can carry any marked edge to any other in that layer. Suppose $k<d$. At size zero, accepting low would take all d arrivals. Layer zero must therefore send high only. Inductively, each vertex of size t already receives t arrivals from below. If the next layer also sent low, it would receive the remaining d−t and exceed capacity. Thus every layer must send high only. The last vertex then receives d, a contradiction. The leaf flag construction attains k=d.

This proof applies to support alone, even if arrival probabilities are arbitrarily small. When k is smaller than d, any rule retaining this symmetry and this output menu must leave **an entire layer of sources** unable to withdraw. A fully idle rule remains possible at every capacity. Allowing additional shared outputs changes the orthogonality argument.

## Five-leaf audit

Across 32 terminals and 80 sources there are 160 directed withdrawals. The [audit](audit.py) reconstructs them with the archived function. The earlier all-positive result required six states including the blank. Relaxing the positive support gives the following sharp comparison for this source family.

| Available slots excluding blank | Maximum sources with both choices if all progress, unrestricted | Can every source progress with leaf symmetry? |
|---:|---:|---|
| 0–2 | Impossible even with one choice each | No |
| 3 | 16 of 80 | No |
| 4 | 48 of 80 | No |
| 5 | 80 of 80 | Yes |

All 243 possible leaf-symmetric nonempty support patterns needed five slots somewhere, including the nine also respecting holder exchange. The audit also grouped the five incoming receipts per terminal. The before/after cover and tau values, cover change, trigger and parent together distinguished only one or two alternatives. Adding the actor index still distinguished at most two. The recorded leaf distinguished all five at every terminal. Hence the software already returns a sufficient distinguishing field. The replay gives no evidence that the physical process stores it or restricts itself to the shorter summary.

## What would actually force reorganization?

Appending an unused m-dimensional factor to every output with the same initialized state preserves every incidence, probability, record overlap and symmetry. Equivalently extend a realization by idle orthogonal sectors. The physical dimension can thus grow without changing the data. No finite upper bound on available storage follows from this incidence structure alone. Restricting to the span of occupied records gives a finite minimal description by construction.

If physical records really have fewer than d available directions per terminal and symmetry holds, the original menu cannot give progress from every source. If progress and symmetry are independently mandatory and the capacity cannot expand, **the allowed output relation must change** or the assumptions are inconsistent. The proof does not select a new relation, force direct source mixing, establish that any source must move or prove that such a ceiling exists. A spare sector, inaccessible distinctions, a symmetry-breaking reference or a silent layer would change the inference.

The next discriminating test is whether a specific inherited physical carrier admits fewer than d orthogonal origin records after all complementary degrees of freedom are counted, and whether a silent layer violates an independently derived requirement.

## Reproduction

Run `python3 -B audit.py` in this folder with Python 3.10+ and compare with [results.txt](results.txt). The script checks the stock blob via the parent verifier, builds all cubes from one to eight leaves, enumerates every leaf-symmetric support pattern in those cases, and verifies the square constructions at every feasible k. A separate edge-by-edge enumeration through three leaves checks the unrestricted extrema, including 531,441 patterns at d=3. The proof covers arbitrary finite d greater than zero. No physical experiment or independent project review is claimed.
