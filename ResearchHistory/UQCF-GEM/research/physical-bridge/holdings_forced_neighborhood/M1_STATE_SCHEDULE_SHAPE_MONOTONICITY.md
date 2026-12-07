# State-selected M1 schedules can enlarge, but cannot eliminate, an old containment shape

The stock M9 guard shift is a case input. As a constructive comparison, stock M1 layers really chooses its packet from current memberships. The witness below changes the selected schedule without changing an initial compatible tree or supplying different commands. The resulting endpoints distinguish **which structures remain possible in addition to** the original one; they do not select different necessary geometries.

## A source-only schedule change in the inherited producer

Use the original v16.54 M1 `layers` producer and stock verifier with six labels, eight sites, width floors one, endpoint rank one, and original peak two (the certificate's `peak` field). Tables use support bit masks, label i encoded as 2^i.

- Source-present arm: `(63,53,40,49,3,47,60,14)`.
- Source-absent arm: `(63,53,40,49,2,47,60,14)`.

Only source site 4 loses label 0. In both arms the only initial arity-2-through-4 containment tree is the same even at named sites. The fixed receiver site 2 starts {3,5} in both. A cover hits every nonempty support; minimum cover rank is two for these inputs. With the source label present the minimum covers are {0,3} and {1,5}; without it only {1,5} hits all rows. The numeric order in both arms is 0,…,5. The stock minimum-cover choice is therefore {0,3} versus {1,5}; the existing two legs apply each orientation, one in each leg. The rule receives no packet, target row, or arm-dependent schedule argument. Rank one is reached in one complete packet on each leg. Substituting priority 1,5,0,2,3,4 makes both arms select {1,5}, so schedule contrast is not priority-independent.

The left packet adds 0 to the named receiver in the source-present arm and adds 1 to the same receiver in the source-absent arm. These are effects on stock membership, not transfers of source custody. Both endpoints have all eight supports distinct. The two independent inherited tree enumerators agree:

| Arm | Named endpoint trees, left / right | Anonymous endpoint shapes, left / right |
|---|---:|---:|
| Source label 0 present | 9 / 9 | 3 / 3 |
| Source label 0 absent | 4 / 1 | 2 / 1 |

The exact same initial named tree appears in all four endpoint sets. Which extra shapes are possible changes; the original geometry is never ruled out.

## Why no fully completed M1 packet can eliminate an old edge on the distinct-support domain

An inherited global packet with pair x,y maps each support S by the same set-valued function: add x exactly when y belongs to S. If S⊆T, either y is absent from S, or y also belongs to T and both receive x. In both cases the resulting S is still contained in the resulting T. This shows monotonicity in the inclusion order without invoking any assumption about how the pair was selected. The same statement holds for any composition of complete packets, even though each later pair can be a function of the whole live state. The order argument is conditional on whichever pair actually ran, uniformly over all pairs.

Strict inclusions might collapse into equality, but if all endpoint supports are distinct they have not collapsed. A full root remains full under these packets. Thus every directed strict parent edge in any prior admissible tree is still allowed. That same tree has unchanged site set, root, and arities, so still satisfies the inherited tree predicate. Since successful clipping leaves its two endpoints unchanged, the argument applies to both endpoints of stock M1 `layers`, which were reached by complete packets. It neither assumes nor proves anything about partial writes in intermediate frames. It does not apply when supports merge, sites are removed, rank/arity rules are changed, or a later reader selects one tree by a new rule.

If two preparations have a common initial anonymous shape (even if edges are named differently), each arm's endpoints retain that shape. Therefore a fully completed, distinct-support M1 packet schedule cannot produce incompatible *uniquely* forced endpoint shapes from such inputs. This does not forbid new possible shapes or discriminate among them physically. Sharp controls: packet 0←3 merges {3} and {0,3}, losing a strict edge if equality is allowed; adding 2 only to {0} but not {0,1} would destroy their inclusion while leaving them distinct, but this is not a global stock packet.

This is a source-conditioned **software schedule**, not a native choice of the M9 guard shift, nor a proof of native physical occurrence, timing, quantum coherence, or gravity. The initial case, numeric priority, rank floor and inherited geometry predicate remain supplied. The next candidate must genuinely remove a previous possibility, for instance through an inherited non-isotone transition, not another completed global packet at distinct supports.
