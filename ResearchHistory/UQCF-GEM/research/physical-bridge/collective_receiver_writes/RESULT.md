# Which leaves actually interact in the archived star normalizer?

**Main result.** When each leaf holds one distinct active label and there is a spare label, the stock worker chooses a second leaf by looking up the unique live holder of the label it needs. Relative to a fixed target assignment, every cycle of misplaced labels generates a tree of actual leaf-to-leaf writes. A two-cycle forces one specific unordered interaction edge under every visit order preserving that target. For longer cycles the possible trees can be classified exactly.

The original v16.43 [star theorem](../../../demos/v16.43-star-fiber-classification/THEOREM.md) gives the exact-cover connectivity classification and the six-edit method for swapping colors. Here we reconstruct which leaves the running [producer](../../../demos/v16.43-star-fiber-classification/producer.py) pairs, the graph of those writes, and the degree of freedom left to traversal. The supplied star gives the root and leaf sites. An edge in the new graph records a transfer between two leaves during execution. The program keeps no permanent adjacency table for these edges.

## 1. The same actor and label can reach different receivers

Use three physical leaves X, Y, Z, active labels a, b, c, a temporary fourth label d, and the common target (a,b,c). A transfer means that the worker saves the acting leaf's old label in a local variable, moves that leaf through the spare label, writes the old label at the leaf currently holding the sought label, and fills the acting leaf with the sought label. Each transfer comprises six one-incidence edits.

| Original certificate record | Initial X, Y, Z | Actual transfers |
| ---: | --- | --- |
| 787 | b, a, c | X sends b to Y |
| 1619 | b, c, a | X sends b to Z, then Y sends c to Z |
| 907 | c, a, b | X sends c to Y, then Y sends c to Z |

In 787 and 1619, X begins with b and seeks a in both. Exchanging where a and c are held changes the unique recipient from Y to Z. In 1619 the next iteration seeks b, which the first transfer has just moved to Z. In 907 the first receiver becomes the second actor and passes on the label it acquired to the previously untouched Z. The program receives no per-transfer destination or second invocation. Its current actor, sought label and overall assignment still come from the running normalization and its presentation.

We checked the compressed original certificate against SHA-256 `f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25`, compared entire regenerated paths with the archived graph states, and ran the stock path verifier. In the 787/1619 comparison all 144 common site and four-label orders gave swap counts differing by exactly one. Each arm was the longer one in 72 orders. In 32, the two first transfers had the same actor, old label and sought label, and different receivers. In 48, one arm already met its target at the start of the swap loop. The 144 comparisons reuse 24 distinct stored records.

The count difference has a short proof. The common palette prelude renames the common active labels identically in both arms. Swapping two entries between the preparations therefore joins two permutation cycles or splits one, changing the cycle count by exactly one. Each stock transfer splits off one site as a fixed point and increases the total cycle count by one, including when the other remaining site also becomes fixed.

## 2. From a permutation of holdings to a forest of actual writes

Assume m=q≥2 singleton leaves, q distinct active colors after palette normalization, at least one spare label, and a fixed target assigning each active color to one leaf. Let P(v) be the target site of the label currently at v. Then P is a permutation of the leaves.

When the worker visits a mismatched site i, its receiver j is the unique site with P(j)=i. The six edits set P(i)=i and P(j) to the former P(i). Thus i drops out of its current cycle, j remains, and the recorded edge is i → j. A fixed point makes no transfer. By induction, each initial cycle of length l produces precisely l−1 edges. Every transferred site points to a site visited later in the same cycle. Following these arrows leads to the last-visited site of that cycle. Hence each cycle produces one directed tree, fixed points are isolated, and the total number of transfers is q minus the number of cycles. Equivalently, the receiver is the nearest predecessor in the original cycle that remains unprocessed.

**Two original preparations isolate a forced edge.** Keeping the same physical target (a,b,c), starting from (b,a,c) gives only X–Y. Starting from (c,b,a), record 1663 in identity order, gives only X–Z. All six target-preserving traversal orders in each arm reproduce exactly that edge, and both edge directions occur. In these re-encodings we move each target's label index with its site, leaving the spare fourth. The named physical target is genuinely held fixed.

The exact-cover rule alone admits other routes. From record 787's start, the constructed exchanges X–Z, Y–Z, X–Z reach the same target in 18 legal primitive edits while avoiding an X–Y exchange. The path passed the original graph verifier at exact cover three. The edge theorem concerns the inherited worker. It also requires the target: choosing the starting assignment as the target leaves every site fixed.

## 3. Exactly how much choice remains inside a cycle?

For one cycle of length l≥2, fix its last-visited site r. Write the sites in cyclic order starting at r. The possible directed trees are precisely the rooted ordered trees whose preorder is this list, with arrows directed toward r.

To see the forward inclusion, reverse the order of removals. Start with r. Each restored vertex v goes immediately after its surviving predecessor p in the cyclic order and attaches to p. In the list starting at r, inserting v as p's first child puts v immediately after p in preorder. Conversely, take any rooted ordered tree with the required preorder and visit it in left-to-right postorder. When a nonroot vertex is removed, all intervening earlier sibling subtrees have been processed. Its parent is its nearest surviving predecessor. The stock rule realizes exactly that tree.

For fixed r there are Catalan(l−1) rooted ordered tree shapes, since the walk down and up their edges is a balanced parenthesis word with l−1 pairs. Labels are set by preorder. Allowing every root gives l × Catalan(l−1) directed trees. Each undirected tree admits exactly two possible roots. Starting from an admissible root r, its last child can be used as root by rotating the preorder past the earlier child subtrees. A different child would have a later sibling visited before the path through r could reach it. A deeper vertex would, after cyclic wraparound, encounter r before an intervening ancestor on its path to r. Both possibilities violate rooted preorder. Therefore the number of undirected trees is l × Catalan(l−1)/2.

| Cycle length | Directed trees on the fixed named cycle | Undirected trees |
| ---: | ---: | ---: |
| 2 | 2 | 1 |
| 3 | 6 | 3 |
| 4 | 20 | 10 |
| 5 | 70 | 35 |
| 6 | 252 | 126 |
| 7, held out | 924 | 462 |

Across q=2 through 6 we checked all 533,416 combinations of an initial permutation and target-preserving traversal against the stock write graph. Reusing identical encoded calls reduces these to 872 distinct normalized inputs (2+6+24+120+720). At seven sites we checked all 5,040 traversal orders for a single full cycle. The exact directed edge sets matched an independent generator of ordered trees, and constructive postorder reproduced each of the 924 candidates. Counts through six motivated the formula. Seven was predicted in advance. The three-site original records and the larger constructed stock replays have distinct evidentiary roles.

## 4. What happened to the original six-leaf grouping question?

The question arose from the [4+2 versus 3+3 comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7268078946) in a different branch of the worker. The source holds b or c. The exterior rows are AC1={a,c}, AC2={a,c}, AD1={a,d}, BD={b,d} and AD2={a,d}. Another agent separately established [opposite parity for the total number of later recolorings](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7268383650).

We traced each surviving receiver. At entry to the two-color loop both colors have at least two representatives. The first site can change directly to color 0. When the second site is evaluated, any unwanted 0 already has a witness at the first site. The remaining sites are set directly to 0. Every site therefore changes exactly once if its own entry color differs from its goal, and otherwise stays put.

Across all 17,280 common presentations, exactly three sites changed their later activity between source arms. For 8,640 orders they were S, AD1 and AD2. For 8,640 they were AC1, AC2 and BD. For six fixed pairs of exterior sites, the parity of their combined later recolorings distinguished the arms in every order. With two colors, the flip bit at each site is its entry color XOR its target. Comparing the two arms cancels their common target, so a pair's parity changes exactly when its entry equality relation changes. No fixed individual leaf distinguished the arms in every order. The 51,840 site comparisons with equal entry color gave identical local write activity. The score records actual primitive writes, and joint access to two sites is an assumption for a joint observer.

**A broader obstruction for the spare-leaf rule.** For two singleton colorings on the same q active colors, with m>q leaves, a common visit order and color order always suppress all protective writes to another site in both runs. Construct the next visit among unprocessed sites in arm A whose color is already fixed at a previous site or still duplicated. Such a site exists because there are m−i unprocessed sites and only q−i still-unfixed colors at stage i. If that site's color in arm B is unsecured, choose it as the common next goal. If it is secured, choose any remaining goal. Neither arm needs protection. Iterate, then finish ordinary cleanup. With q=2 even a fixed palette suffices for a pair of preparations: only the first visited site can cause protection, and only if it holds the sole 1. With m≥3 choose a first site outside the at most two forbidden sites.

For distinct unique minimum covers whose intersections with every starting row are singletons in the respective arms, this construction lifts to an input presentation. Identify the covers by a bijection fixing their overlap. List the first cover as the initial q palette slots in the constructed goal order. List the second cover's remaining colors in the order of their partners in the first. The producer's sorted renaming realizes the identification, and the unique intersections preserve the first-pass assignments. This explains why the two-color witness can have a robust collective consequence with no protective dispatch.

The common-order construction passed on all 86,372 ordered pairs of singleton states in seven finite domains. Freedom to order the goals matters at higher rank. With the fixed palette (0,1,2), comparing (1,2,0,0) with (0,0,1,2) requires a protective write in at least one arm in all 24 leaf orders. The general argument applies only to the m>q protective branch. The m=q unique-holder mechanism above has a different state space and rule.

## Evidence and scope

The five plan files record when each prediction was made. The three-cycle relay in record 907 illustrates the inspected two-transfer mechanism and was added as a follow-up. The archive already contained the transposition routine. The results here identify its selected recipients, the graph of its executed transfers, and its exact dependence on traversal and target. Producing the target assignment and invoking the normalizer from the bare holdings remain open. The trees describe program interactions. A physical network, metric, or dynamical law has not been derived.

Run from this directory in a checkout of the PR with its committed stock demo and scientific certificate:

```sh
set -e
for script in replay unique_holder interaction_graph tree_family
do
    case "$script" in
        replay) expected=expected.json ;;
        *) expected="$script.json" ;;
    esac
    python3 -B "$script.py" > "/tmp/uqcf-$script.json"
    diff -u "$expected" "/tmp/uqcf-$script.json"
done
```
