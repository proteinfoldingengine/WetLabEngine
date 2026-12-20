# Can preserving every possibility exclude the unchanged family?

F16 / Q02–Q03 · 19 December 2026 Phoenix · Proof and exact controls · Independent review pending

## Preservation alone admits the unchanged family

Let F be any admissible family and let P(F) include every possibility, distinction or consistency condition determined by it. Comparing F with itself preserves F and P(F) under the identity correspondence. This also holds for qualitative nonloss, inclusion, any number of derived relationships, and inequalities already satisfied by F. If no F is admissible the premises are inconsistent, which provides no change or successor. No time parameter or transformation law enters this logical observation. It does not predict physical stationarity. Excluding the unchanged case requires a requirement that fails on identical configurations or another independently justified condition that changes the admissible comparison.

## A stronger, conditional result

Use the six pure qutrit states of [PR 416](https://github.com/proteinfoldingengine/WetLabEngine/pull/416) at 5ce108415a44f08d7f0b5622e6cc38700d1eb912, the projectors onto the normalized columns (1,a,b) with a = 1, i, (3+4i)/5, in that order, and b = +i, −i for each a. A test X is any density matrix on the occupied three-dimensional space. Its original profile consists of the numbers Tr X(ρᵢ−ρⱼ) for all pairs. Outside means this profile is not in the convex hull of the six original profiles. This terminology is mathematical. Physical access and occurrence are not assumed.

Consider any six candidate densities σᵢ on the same qutrit space, with the same label and test correspondence. They need not be pure. Assume just these two properties.

1. For each originally outside X, every nonzero original pair score remains nonzero for that same X and pair. Neither the sign nor magnitude is imposed.
2. For each pair among labels 1,2,3 there is a nonzero direction silent for both members, meaning zero expectation on both. No witness direction has to stay fixed. Other labels need not be active or silent as before.

**Then σᵢ = ρᵢ for every i.**

### Why outside distinctions fix the directions

The two Pauli coordinates U,V from PR 414 act on the first two coordinates and vanish on the third. They are linear combinations of the state differences as verified in the replay. On the original mixture hull the expectation of U+V is at least 2/3. The maximally mixed state I/3 has expectation zero. Thus a whole neighborhood of I/3 consists of outside tests.

For every traceless Hermitian H and sufficiently small nonzero ε, X=I/3+εH is a positive outside test. Write D=ρᵢ−ρⱼ, D'=σᵢ−σⱼ. The test compares εTr(HD) with εTr(HD'). By contraposition the kernel of the second linear functional is contained in that of the first. Both are nonzero because D is nonzero and no distinction can disappear. Their kernels coincide, so D'=cᵢⱼD with a nonzero real scalar.

All six original density matrices are linearly independent by exact rank calculation. The triangle identity Dᵢⱼ+Dⱼₖ=Dᵢₖ thus makes all cᵢⱼ equal to one c. There is one common Hermitian offset B with σᵢ=cρᵢ+B. The argument also works when no three labels are affinely collinear.

### Why three silences remove the residual freedom

The first three original columns are independent. For each of their three pairs the kernel of its difference is precisely the line perpendicular to the two columns. Positivity implies that a direction silent for both candidate states lies in the kernel of their difference, which is the same original line by proportionality. On that line both original states vanish too. Hence B kills the line. The three lines form a basis dual to the three columns up to scale and ordering. Thus B=0 and trace normalization gives c=1.

The corresponding full original silent sets are {1,2}, {1,3,5} and {2,3}. Each two-condition subset fails to give uniqueness. If k is the common label of two chosen pairs, put σᵢ=(ρᵢ+ρₖ)/2 for every i. All pair differences are halved and every original nonzero score stays nonzero. Both selected silent patterns persist. The omitted pair has no common silent direction since the original three columns span the qutrit. More generally any two attainable pair silences in this qutrit can be retained by mixing every state with a fixed ray perpendicular to both witness directions. This last claim concerns pair silence only.

### Controls and scope

The PR 416 expanded alternative retains all 18 participation patterns but loses an outside distinction. For pair 1,2 the exact replay constructs a positive definite density X with original score 712/804005 and alternative score zero. Its U+V value is zero. Conversely, the common mixing controls preserve every nonzero profile comparison but lose one required silence. The unchanged family meets both conditions.

The two conditions are a specific interpretation of preservation. In particular the same outside tests are compared across descriptions, including tests near exact ties. This is stronger than preserving the mere number of possibilities or individual identities. The rigidity statement is for this fixed qutrit representation. If a common unitary relabels states and tests, apply the proof after alignment to obtain uniqueness up to that relabeling. The elementary no-initiation observation needs none of these qutrit assumptions. Related work on a different, channel-based nondisturbance question includes [Koashi and Imoto](https://arxiv.org/abs/quant-ph/0101144). No novelty claim is made.

Run python qualitative_rigidity.py with Python 3 and SymPy, assertions enabled. The text file records exact controls. The continuum claim follows by the kernel argument, not by sampling.
