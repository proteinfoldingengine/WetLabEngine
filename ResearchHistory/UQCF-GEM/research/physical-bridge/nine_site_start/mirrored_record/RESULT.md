# Moving an earlier record between the two eligible children did not move the first recipient

In this nine-site preparation an allowed earlier gain can change the operand used for a payload write. Moving that gain from one child to the other leaves the physical identity of the first payload recipient unchanged at every fixed schedule examined. Reversing the binary traversal reverses the first recipient whenever a delivery occurs. These claims concern the original v16.52 software on the preparation below.

## Matched inputs and control

Starting from the six-label canonical surplus construction, payload 5 is held at the root and the binary parent. To distinguish the record from the payload and preserve the target rank profile, we introduced a seventh label, 6, initially at the root. The same legal gain at the binary parent made label 6 available to both children. From that common preparation we left both children unmarked, gave label 6 to leaf 3, or gave it to leaf 4. Both children initially lacked payload 5 and could legally gain it in every arm. All inputs had profile (3, 2, 2). Swapping the children and their private label names interchanged the marked preparations. These earlier gains were supplied for the experiment. This comparison uses a supplied tree, call, and rank profile.

## Registered first-receipt test

The [contract](https://github.com/proteinfoldingengine/WetLabEngine/blob/d13baa6af4660d19cc1a917d87f6106eb4fff99f/ResearchHistory/UQCF-GEM/research/physical-bridge/nine_site_start/mirrored_record/CONTRACT.md) preceded execution. At each of the 5,040 physical label priorities, we ran all three inputs under each binary traversal, holding other branch orders fixed. The 30,240 paths were checked for initial state, admissible frames, primitive steps, excursion bound and expected endpoint. The recorded outcome is the first child that actually gains payload 5 anywhere along the path. A path on which neither child gains it can still contain other edits.

| Original traversal | Reversed traversal | Priorities | Result in the unmarked and both marked arms |
| --- | --- | ---: | --- |
| Neither | Neither | 2,376 | Identical across arms |
| Leaf 3 | Leaf 4 | 1,260 | Identical across arms |
| Leaf 4 | Leaf 3 | 1,404 | Identical across arms |

There was no schedule where moving the record alone changed the recipient. For all 2,664 priorities with delivery, switching the traversal switched which child received first. These are counts over software input settings. A physical probability measure is a separate assumption.

## Which operand did the write use?

After the primary sweep, we traced the original primitive operations for all 5,040 priorities and all three arms under the original binary traversal. We translated recursive site and palette coordinates back into physical names and checked the primitive effects against every saved-path step. The observed path matched an unobserved rerun in each case. The [stock replacement helper](https://github.com/proteinfoldingengine/WetLabEngine/blob/12e4e94bbd4f09b625e936d1a8390d7cbc8b86d3/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L63-L68) collects the sites holding the donor and writes the incoming label there.

For example, under priority (0, 1, 3, 4, 5, 6, 2), leaf 4 was first in all three arms. Without the mark, it received payload 5 at frame 1 using donor 2. With the mark at leaf 3, it received 5 at frame 2 using donor 2. With the mark at leaf 4, it received 5 at frame 2 using donor 6, which that leaf had retained since preparation. Thus the earlier record can participate directly in the write. The matched intervention shows that this change in operand was insufficient to select a different first recipient.

Of 10,080 marked runs audited in that traversal, 1,050 used label 6 as the donor for the first payload receipt, 4,278 delivered with the marker absent at the receiving leaf at that write, and 4,752 had no delivery to either child. [Detailed operand evidence](reads.json) also counts continuous retention from the original marking step.

## Scope and reproduction

This rules out the proposed receiver-selection effect for this particular marker, preparation, and inherited normalizer over the tested schedules. It leaves open whether a different existing interaction can read a distinction before selecting a receiver. The preparation already has identifiable sites. Neither physical subsystem identity nor initiation of an interaction was derived. The result awaits independent review.

Run `python -B sweep.py` and compare stdout with [evidence.json](evidence.json). Run `python -B audit_reads.py` for [reads.json](reads.json). The primary sweep reproduced byte for byte with a different hash seed.
