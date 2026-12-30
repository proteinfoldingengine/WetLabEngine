# How far apart must the unordered axes be?

F16/Q02-R28-ANONYMOUS-AXIS-DISTANCE · GPT AI research · 30 December 2026 UTC · Conditional finite result awaiting review

**Sharp answer for the fixed example with exactly six paired assignments: 1/3.** Take the maximum over blocks and over comparisons of two appearances of the same role. In each comparison the two rows can be renamed independently in the measured block. The least possible maximum trace distance between the nearer rays is 1/3. Four of the 168 enumerated pairs of Gram matrices attain it.

This compares representations at the smallest feasible paired count. No premise requires the whole to minimize this count. With eight paired assignments the same data allow identical unordered axes everywhere, with distance zero. These facts do not establish an actual change in time.

## Model and witness

Use the complete anonymous separate lists of [#768](https://github.com/proteinfoldingengine/WetLabEngine/pull/768) and the [signed completion of #770](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8238304705). The four groups F_k omit role k from roles 0,1,2,3. The carrier C⁴, blocks of the unchanged density diag(3,3,1,1)/8, incidence, unordered magnitude lists, and unordered phases of locally corresponding entries are supplied. Relative phases are unlinked to magnitude cells. Row phases can differ across groups. There are no extra cross-group moment constraints. No result in #771 is needed.

Each assignment counts a role together with a pair of first-row Bloch vectors (u,v) modulo simultaneous negation. For the distance alone forget even the pairing. In one block, D²=(1−|u·w|)/2 follows by minimizing trace distance squared between rank-one projectors over both choices of ray in each unordered axis. Take the maximum over both blocks and all within-role pairs. No averaging over groups or choice of reference occurs in this definition.

An attaining example keeps roles 0,1,3 fixed and uses three classes for role 2. In order of its three comparisons the two blocks' signed inner products are (1,−7/9), (−7/9,1), and (−7/9,−7/9), up to ordering. Thus every nonzero squared axis distance is (1−7/9)/2=1/9. See pattern 2 (zero-based) in [axis.json](axis.json) for rational coordinates and [axis_gram.txt](axis_gram.txt) for the Gram matrices.

## Proof of exhaustion

**Local geometry.** In edge order 01,02,03,12,13,23 the native off-diagonals scaled by 45 are G=(−15,−15,−27,5,33,−15) and H=(−27,−15,−15,−15,33,5). The [reviewed local test](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8235244860) applies to the full lists. Its [correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8235540628) concerned deletions. In each group both blocks have the same edge signs relative to G,H, the three relative signs multiply to +1, and the two signed volumes have positive product. These conditions also suffice for this input. Each of the four edge sign triples of positive product with each of the two compatible orientation choices occurs. Proper rotations lift to unitary right factors preserving the overlaps. Row phases can then be chosen separately for each group.

The second checker rederives this test. For each triangle, enumerate signs in each block, both volume choices for positive determinant, and every cross-ratio-valid permutation of each phase list. Compare all eight products around the triangle with the phases of the two projector triple traces. Their real part in each block is (1+a xy+b xz+c yz)/4, and their imaginary part is −xyz times signed volume divided by four, for dots a,b,c and row signs x,y,z. The eight triangles bound the faces of an octahedron. Any simple cycle on that sphere bounds a union of faces, so matching triangle phases suffices to solve for row phases by path transport. Exact radical arithmetic yields 16,8,8,8 valid placements and eight projected geometries per group. All inputs and conventions are in [axis_gram.py](axis_gram.py).

**Equality patterns.** Six distinct (role, class) assignments require either one role with three versions, or two roles with two versions each. There are 4 + 6×3² = 58 patterns. Connect groups sharing two classes. An exploratory assumption in [the scope](SCOPE.md) would have restricted this graph to trees. That fails. When the four repeated or unsplit classes cover all six edges, their row phases can still vary by group. The existence of a transversal by itself gives no contradiction. Ten feasible patterns are outside the tree case.

**Coordinate proof.** For each of the 16 trees choose the root group and restore native dot signs by joint row choices. Align its two blocks to native frames up to orthogonal maps of the required parity. An overall orthogonal change in both blocks with positive product of determinants preserves all local conditions and distances. Along a tree edge the shared pair has nonzero dot products. Their relative signs are therefore fixed and the only joint row-name ambiguity is simultaneous reversal of the entire new group. Align those two shared classes. In each block the third vector has only two possibilities, related by reflection in the plane of the two shared vectors. The required product of the volume signs leaves two coupled choices, yielding eight per tree. Each step adds a fresh class.

In the other 42 patterns the four common classes cover every edge. The signed Gram test in [#769](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8236864487) restores the first block to its native Gram by vertex signs. The second restores simultaneously because the relative edge signs agree. All groups using only these common classes must then have the same native volume-product parity. In omitted-role order native signs are +,−,+,−. This excludes 32 patterns. For each survivor two groups are intact and each other group adds one singleton with two shared classes. Relative to the common template each singleton again has exactly two allowed coupled reflection choices. This yields four pairs per survivor. The code checks the pattern split and each asserted alignment and verifies that six distinct assignments remain.

| Shared-pair graph | Patterns | Feasible | Paired Grams | Smallest squared maximum |
| --- | ---: | ---: | ---: | ---: |
| Star | 4 | 4 | 32 | 1/9 |
| Path | 12 | 12 | 96 | 1/5 |
| Two disjoint edges | 6 | 2 | 8 | 1/9 |
| Two adjacent edges and an isolated group | 24 | 8 | 32 | 1/9 |
| Triangle and an isolated group | 12 | 0 | 0 | — |
| Total | 58 | 26 | 168 | 1/9 |

**Independent Gram proof.** The second method enumerates all role partitions, fixes simultaneous signs on a spanning tree of the six class vertices, and tests every remaining edge sign. Local signs allow 88 cases. Zero determinant on every fully specified four-vector submatrix eliminates 30, leaving only native signs in that gauge. Cross-determinants of complete groups test compatible orientations. The remaining unknown entries are completed one vector at a time. Its two measured products give its projection onto an existing plane, and its unit length fixes the normal component up to sign. The checker verifies a suitable ordering exists, the square roots used are exact and nonzero, and each assigned entry agrees with every known value. Of 1,184 paired completions, 1,016 have wrong relative orientation. All 168 survivors give the same complete set of labeled paired Grams as in the coordinate proof. [compare.py](compare.py) compares every off-diagonal entry and equality pattern after ordering classes by first appearance. The 4,032 relabeling checks transport the projected inputs and distances. They do not rerun phase placement under every label permutation.

## Controls, scope and next test

Unreflected native frames have the wrong parity on two groups. Permitting eight assignments and reversing the second block on odd groups attains zero distance. The density commutes with the entire two-block algebra. The identity leaves the complete construction, including all mixed products, unchanged. No axis distance is the trace distance of the whole density from itself. The six-assignment premise is a restriction on mathematical descriptions. The bound need not apply to an unrestricted stationary realization.

A single verified six-assignment fit with all these axis distances strictly below 1/3 would falsify the bound. The next question is whether the existing relationships themselves distinguish a six-assignment realization from the zero-distance eight-assignment one, without assuming a preference for fewer assignments or adding cross-group measurements.

Working #395 f37cb7186927de0d9221b2aaf83d525988f8b482. Scope 3200a66d4dc43db1e75bb7b94793ddee67236ce6. Two local runs agreed byte for byte on Python 3.12.16 with assertions enabled and the standard library. Independent methods here are both GPT work. External review is separate. No adoption, numbered closure, dynamics or novelty claimed.

~~~sh
python3 axis.py | cmp - axis.json
python3 axis_gram.py | cmp - axis_gram.txt
python3 compare.py | cmp - compare.txt
sha256sum -c SHA256SUMS
~~~
