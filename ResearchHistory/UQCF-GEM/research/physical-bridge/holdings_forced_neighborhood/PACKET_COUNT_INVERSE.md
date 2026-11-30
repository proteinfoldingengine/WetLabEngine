# Recovering a rooted tree from packet edit counts alone

On the 21-site balanced preparation, 35 scalar measurements recover the four branches, their label pairs, and all sixteen tips. Each measurement gives the number of elementary writes made by an original M1 packet on a fresh copy. The packet worker and the decoder receive no tree. The decoder receives no site addresses, holdings, ranks or event frames. It recovers the tree up to renaming sites while preserving label identities.

The result applies to a finite, nonempty nested table with a full root, internal arities two through four, no legal atomic withdrawal, a unique named tree compatible with its holdings, and at least two colors represented at tips. The uniqueness and loss assumptions describe the class in which the inverse is valid. The counts alone do not certify that an unknown system belongs to this class. The probe reduction, single-event readout and specific counterexamples extend the prospective scope. Independent scientific review is open. [Scope](PACKET_COUNT_INVERSE_SCOPE.md) · [Forward branch-point result](FIRST_OPERATION_AND_ACTIVATION.md)

## What is measured

Give the flat M1 packet worker an ordered pair of different labels and the same starting table on each trial. Packet $u\leftarrow v$ copies $u$ into each row holding $v$. The worker records exactly one elementary edit per row acquiring $u$. Let $F_v$ be the set of sites initially holding $v$. The scalar returned to the decoder is

$$C_{uv}=|F_v\setminus F_u|.$$

The implementation obtains this scalar from the length of the actual flat-verified path. No child list is needed to execute the packet or count the edits. The earlier theorem establishes nested admissibility in parent-before-child order in the stated class. The total number of writes of the flat worker itself is independent of serialization. [Original packet implementation](../../../demos/v16.54-parent-support-connectivity/model.py) · [Replay](packet_count_inverse.py)

## The inverse

Every tip is a singleton since a wider tip permits withdrawal. Each nonroot internal label has support in a child, so every nonroot holding is explained by its descendant tips. Equal-colored terminal tips have the same parent: otherwise exchanging two such tips would leave every row unchanged and yield a second named tree. Write $p_v$ for the common parent of the tips of color $v$, $m_v$ for their number, and $d$ for edge depth from the root. A root-only color is detectable because copying from it never writes anywhere. Every represented color writes at its own tips when paired with a different target.

Every internal site has at least two distinct colors among its descendant tips. A nonroot monochromatic internal site and one of its same-colored child sites could exchange tree roles without changing the table, violating named uniqueness. The root has at least two represented colors by hypothesis. Also, a color appearing in multiple children of the same site must occur as direct singleton tips there. Otherwise two of its terminal occurrences would have different parents. In particular, internal child clusters have strictly fewer colors than their parent clusters.

For different represented colors $u,v$, every choice of one tip of each has the same lowest common ancestor $a(u,v)$. Their footprints share exactly the path from the root through that ancestor. The count therefore satisfies

$$C_{uv}=m_v+d(p_v)-d(a(u,v)).$$

For every represented $v$ there is another color whose branch separates from it at the root. Taking a maximum over targets gives $H_v=\max_{u\ne v\text{ represented}} C_{uv}=m_v+d(p_v)$. The entire matrix of common-ancestor depths now follows from $L_{uv}=H_v-C_{uv}$.

For any two colors, start at one of them and collect all colors that share an ancestor with it at depth at least $L_{uv}$, including itself. This gives precisely the descendant colors of $a(u,v)$. Each internal site splits some pair of distinct colors, so these sets recover all internal sites. Link each strict cluster to its smallest containing cluster. The smallest cluster containing $v$ is its tip parent; subtract that cluster's depth from $H_v$ to recover its tip multiplicity. Attach that many tips carrying $v$. Exchanging physical site identifiers leaves the input counts unchanged, so site names are unavailable in this experiment.

## How many probes?

For a palette of $k$ labels, measure one direction for every pair and the reverse directions along a spanning star. This requires $\binom{k}{2}+k-1$ probes. The antisymmetric part satisfies $C_{uv}-C_{vu}=|F_v|-|F_u|$. The star measurements give all footprint-size differences relative to one anchor, reconstructing every omitted direction. This is a sufficient design; optimality was not tested.

In the balanced example there are eight directed counts of two and 48 of three. The identity of the queried pair is retained. Every label has maximum three. The two-write pairs therefore branch at depth one and the three-write pairs at depth zero. This recovers {0,1}, {2,3}, {4,5}, and {6,7} under a single root. Each color has $3-1=2$ tips. The probe table reveals all 21 sites' structural roles from 35 measurements. The verifier compared these with the complete 56-direction panel.

| Test domain | Qualifying shape/color assignments | Directed counts cross-checked |
|---|---:|---:|
| 2 labels, 3–7 sites | 14 | 28 |
| 3 labels, 3–7 sites | 102 | 612 |
| 4 labels, 3–6 sites | 420 | 5,040 |

The small census enumerated all ordered shapes in these ranges and all singleton tip assignments, completed nonroot holdings by union, then applied two independent tree searches to determine eligibility. All 536 qualifying assignments reconstructed exactly, including root-only labels and repeated tip colors. Three deeper constructions independently checked depths one through three below the root. On the largest, 65 probes recovered a 16-site tree on eleven labels. [Numerical outputs](packet_count_inverse_expected.json)

## Controls that change what can be inferred

**Direction.** Put three distinct labeled tips at either end of one internal edge, and root the tree first at one end, then at the other. The two labeled rooted trees are separately uniquely reconstructible. All symmetrized counts $C_{uv}+C_{vu}$ agree. A cross-branch directed pair reads (2,1) in one tree and (1,2) in the other. Keeping only the undirected totals loses the root in this example.

**Reusing the same preparation.** On a three-tip star, copying color 2 from color 0 takes one write on the original table. First copying 0 from 1 makes the same second command take two writes. A sequential history cannot be substituted for a panel measured on fresh copies.

**Hidden monochromatic structure.** Complete one normalization on the original 21-site table. Each group now has a 3+1 split. The majority color can occupy three direct tips, or one of those sites can parent the other two. All four choices in each block preserve every holding, hence the entire flat count matrix. Across four blocks this gives 256 named trees and 16 distinct rooted shapes when colors are preserved but site names are forgotten. Their numbers of internal sites range from five to nine. A count of three same-colored holders can combine an internal site with two tips. On this input the decoder returns the shallow representation, and its output cannot establish which geometry is present. The original table and the normalized table have different count matrices; the ambiguity is between interpretations of the normalized table itself.

## Can one tell which interaction occurred?

For the earlier balanced table, a separate readout distinguishes zero events from each allowed kind of successful first interaction in the previously tested four-worker menu. Count how many sites hold each label and forget the order of the eight numbers. Before an event all eight counts are four. A completed normalization yields four threes and four fives in every presentation. A within-group packet gives seven fours and a six. A cross-group packet gives seven fours and a seven. All 56 directed packet choices were checked. The prior inventory excludes withdrawals and nested M4 clones on this input.

The single-event condition matters. A within-group packet followed by two legal atomic withdrawals on the original tree restores the exact starting table. With an unrestricted history even the full final holdings can hide genuine activity. This control demonstrates one permitted history on the fixed original tree. It does not require that every intervening table uniquely encode that tree.

## Scientific scope and reproduction

Common-ancestor reconstruction has established mathematical precedents, including Aho, Sagiv, Szymanski and Ullman's 1981 algorithm for lineage constraints. The project-specific derivation here is how the archived packet's edit counts supply common-ancestor depths and separate tip multiplicities on this class. This is not a prior-art determination for that derivation. The experiment identifies prepared geometry from an interaction response; it still supplies the probe choices and first calls. [Historical reference](https://doi.org/10.1137/0210030)

```sh
python packet_count_inverse.py > /tmp/packet_count_inverse.json
diff -u packet_count_inverse_expected.json /tmp/packet_count_inverse.json
```
