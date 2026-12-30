# Reproduction, negative controls and scope

F16/Q02-R28-ANONYMOUS-ROW-PAIRING · AI research · 30 December 2026 UTC

Working scientific parent #395 at b3ea369104ac2faf27e890c6382c964562770635. The [first scope](SCOPE.md) was recorded at d148790d71fa1d7cd47473c7bd5177e5a71abba7 before the anonymous triple enumeration. The [exploratory scope](EXTENSION.md) was recorded at 2dd5e4391cee2be3d8780eb7c137ca5f389daa69 after the first completed census and before the separate-list calculation. The earlier #766 and #767 results are not premises. The [input solver](seed.py) is byte-identical to [#765](https://github.com/proteinfoldingengine/WetLabEngine/blob/8edf552ef0e4faa25fe2e4589e6b1b25521eb355/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fourth_role_identity/seed.py). The two external review requests were pending at the time of the experiment.

Run with Python 3.12.16 and SymPy 1.14.0, assertions enabled. Both full runs of the final scripts produced the same four outputs.

```sh
python3 census.py > a.txt && cmp a.txt REPLAY.txt
python3 separate.py > b.txt && cmp b.txt SEPARATE.txt
python3 independent.py > c.txt && cmp c.txt INDEPENDENT.txt
python3 controls.py > d.txt && cmp d.txt CONTROLS.txt
```

## Algorithms

1. The triangle calculation uses alternating magnitudes, Gram determinants and products of the eight cycles. All observed phase products lie on Gaussian integer rays. A non-real-axis ray whose slope has minimal polynomial of degree above one cannot coincide with any of them. Axis cases are checked with their signs. Separate lists use a lookup by all eight phases. Every valid geometry is compared against the entire phase-table set, including phase permutations that were absent from the first test.
2. The second calculation starts with native coordinates and independently encoded phase triples. It derives unsigned dots, enumerates signs and builds actual lifts with a first vector at the north pole and a second on the positive x meridian. For signed dots a,b,c on the three edges and signed volume d, the unnormalized first rows can be taken as (1,0), (1+a, √(1−a²)), ((1+b)√(1−a²), c−ab−id). Complete each with the orthogonal row (−conjugate of the second component, conjugate of the first). The lifts function omits only positive factors of each overlap entry. For each trial phase table, divide by the lifted phases and solve for row phases on a five-edge spanning tree. Recheck all twelve equations. This implementation uses integer sums of square-free radicals, with exact integer bounds on the signs of real expressions. It fails on an undecided sign. The comparison with the first method occurs only after reconstruction. Both yield identical full sets keyed by face, ordered dot pairs and phase tables, and both signed volume signs. The 32 matched-data solutions also agree with the full orbit under simultaneous exchanges built directly from the native vectors and the reviewed orientation table.
3. For each of 40 separate-list fits, relabel all roles 24 ways. Reverse edges by conjugate transposition and adjust the signs of the volumes by the parity of the vertex ordering. The resulting 960 cycle checks pass. These are invariance checks on the feasible set. They do not count as new solutions.

## Controls

- Infer global Gram signs independently from absolute dots. Choose the three center edges negative by temporary choices of vector signs and try the eight remaining patterns in each block. Both sets of determinants times 2025 are −1568, −1056, −576, −528, 0, 192, 352, 480. Only the original signs give rank at most three. The original coordinates demonstrate attainment. The main lower bound also follows directly from the fitted edge signs.
- Generate the explicit stationary lifts on all four faces. A common right factor in each conjugated block gives shared unordered axes. A separate alignment to each chosen role gives identity at that role. All actual overlaps before and after either change are equal within their face. Unitarity and the unchanged density are checked. The unreflected native frames retain every paired magnitude. Identity and a nontrivial relative scalar phase both preserve the density.
- Reject seven mutations of the candidate records or metadata covering omission, duplication, replacement, invalid face, wrong orientations, false coverage and wrong parent.

## Interrupted attempts and scope

[ATTEMPTS.txt](ATTEMPTS.txt) retains the two failed development checks with local paths shortened. The first encountered an undecided SymPy rationality predicate. The final implementation proves irrationality by polynomial degree. The second check caught a hand-entered wrong common sign for the original orbit on face 1. The independent fit reconstruction already agreed there. The final orbit calculation computes both determinants directly from the native vectors before applying the orientation bits and row exchanges. No trial table was removed or threshold changed.

This is a finite proof for the specified input and an exact algorithmic cross-check, with independent external review pending at freeze. No numbered-stage CI closure, merge of research, adoption or claim of priority. In particular no conclusion about a compulsory physical process follows.

## SHA-256 of executed code and saved replays

```text
ca442561b1bd51c2a7bc06c937a621ad1569ffd0107a57d0188ee2027ea16943  census.py
f440b745e87ebdb83cc3982efc81129d27c2dc2e353ee2fbecf0ac09972f9744  controls.py
f7a5893aaae92cca3466cfe8b7547ed181edebc8b0b5ff2aecdbaf157f26cd6e  independent.py
956ae2852c20d7821b5df337e689b3b1bf21f145c8be3e8d89953c42499e1909  seed.py
8272e845094a83b9a16ae6ab377c8efde1ca6639695bcd1eaf5a64f265fc2b50  separate.py
b64b424aa7b5004b55f0d0b29fc3f24da0299299c10a30da3d206262e716a3d6  CONTROLS.txt
9963f924c0b5617d71c7e7543c62ab0c8c76170920cde5a2112309877ef8fe47  INDEPENDENT.txt
d525b01e18e43f5a6f3eb7f653d94ae3ef8c200dbecaf15e3f43c70c0eeacc6b  REPLAY.txt
2f16fde79d3b5532112834312105f8cf06489f28140219dad1b7348fb3d007ad  SEPARATE.txt
```
