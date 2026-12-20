# Can overlap force multiple distinctions at arbitrarily small strength?

F16 · proposed Q01-R27-SCALE-FREE · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**The shared score gap has no positive floor. The number of other nonzero gaps can still have a sharp positive floor.** For distinct archived R27 copies on one occupied three-space, four copies using one intersection or six copies allowing either intersection force at least two private differences whenever the shared gap is nonzero. More occupied directions can remove this guarantee.

## Strength and count are different questions

Use the [private-gap notation](PRIVATE_GAPS.md). The strongest shared pair has unit projectors P₀,P₂. Write D=P₀−P₂, d=tr(ρD), and pᵢ=tr(ρBᵢ) for the private pair differences. An additional distinction means a nonzero private pair gap in another copy. Counting such pairs does not establish independent degrees of freedom, separate events or available records.

The distance between the two original pure rays is fixed by their geometry. The quantity under test is the state-dependent score gap |d|, whose maximum is K=√46/24 in this archive. Confusing the two would incorrectly infer a fixed signal from a fixed ray distance.

On a finite joint span of dimension N, replace any witness ρ by the family

    ρₛ = (1−s)I/N + sρ,     0 < s ≤ 1.

Every unit ray projector has score 1/N on I/N. All score differences therefore scale by s. Their zeros, strict order, signs, ratios of nonzero differences and ray geometry stay intact. For s<1 the states are full rank. This is a family of allowed states, with no channel or preparation law assumed. It defeats a positive lower bound even when one preserves an entire attainable qualitative pattern. A fixed nonzero numerical difference or nonhomogeneous constraint would be additional input.

A separate pure-state control uses (f+exp(iθ)g)/√2 in the shared plane basis. It gives d=K cos θ and the private gaps, oriented consistently with the endpoints, equal (59/69)d in every copy. Thus purity alone also permits arbitrarily weak nonzero shared gaps. This control need not preserve arbitrary other score orders.

## A criterion independent of the ambient dimension

For any finite set of traceless Hermitian differences D≠0 and B₁,…,Bₘ define

    h = largest size of a subset J with D outside the real span of {Bⱼ : j in J}.

The minimum possible count of nonzero private gaps at d≠0, with magnitude free, is exactly m−h. Indeed every simultaneous zero set must omit D from its operator span. Conversely subtract the trace-inner-product projection of D onto a maximizing subset's span. The nonzero residual H is traceless, vanishes against the selected differences and has tr(HD)>0. For small nonzero ε, I/N+εH realizes precisely the minimum. This is the [earlier feasibility test](TRIPLE_COMPATIBILITY.md) applied to all subsets. It is a characterization, with no physical optimization principle. In particular, two or more gaps are compulsory exactly when deleting any one private difference still leaves D in the span of the rest.

## Sharp count for the two possible intersections

Consider distinct copies of the archived quartet sharing their strongest pair on the same occupied three-dimensional span. [Two intersection choices](INTERSECTION_BRANCHES.md) exhaust the possibilities. Group the copies by their actual intersection line. Let mⱼ count different placements in group j. Identical repetitions do not count again.

To see why these groups exhaust placements, fix one reference quartet. All copies have the same normalized Gram matrix after matching their local labels. The unitary identifying them must preserve or exchange the two common rays. If it preserves them separately it is scalar on their plane since they have nonzero overlap. If it exchanges them it equals the plane exchange U up to phase there. The remaining perpendicular line has a free relative phase. The original labeling can always represent the strongest pair as 02 by the ray permutation exchanging 02 with 13. Changing the endpoint order only changes the convention used for signs.

With K as above, a=59/69, b=16√5/69, and S(f,v)=|f⟩⟨v|+|v⟩⟨f|, each private difference has the form

    Bⱼ(z) = aD + εⱼ K b S(fⱼ,z n),     |z|=1.

Here f₁=f, f₂=Uf are the two different intersection lines in the common plane, n is a common unit normal, and εⱼ=±1 accounts for orienting D consistently. This follows by conjugating the [one-copy formula](PRIVATE_GAPS.md). Consequently pⱼ(z) is a constant ad plus a real linear expression in Re z and Im z. If d≠0 its zeros are the intersection of a line with a circle. There are at most two, and an antipodal pair cannot both vanish.

For each group put cⱼ=0 if empty, 1 for one placement or just two antipodal placements, and 2 otherwise. The exact minimum count at nonzero shared gap is

    (m₁−c₁) + (m₂−c₂).

For attainment choose a nonzero shared contrast on the common plane. Within each group one tie or any two nonantipodal ties can be solved by a complex coefficient in its sinusoid. The two coefficients can be chosen independently because f₁ and f₂ are linearly independent, so the two complex inner products with the plane-to-normal column can be assigned freely. Use the resulting traceless Hermitian perturbation of I/3 at sufficiently small scale. This proves sharpness without assuming a preferred private pair.

In particular m copies in one group force at least m−2 nonzero gaps. Without assuming a common intersection, m copies in the two groups together force at least m−4. The bounds apply to any placement satisfying the stated structure and remain true for arbitrarily small d≠0. They do not prescribe the number or existence of copies.

## Six copies and a matched control

Use three equally spaced phases in each group. Each group sums to 3aD. At least one private gap in **each** group has magnitude ≥ a|d|. Thus the second-largest absolute private gap among all six is at least 59|d|/69, sharply attained when the plane-to-normal column vanishes. A separate full-rank witness at d=√46/480 gives oriented gap ratios (59/23,0,0) in each group. Hence exactly two nonzero private gaps suffice. Scaling the witness toward I/3 preserves this count for arbitrarily small nonzero d.

In four dimensions keep both intersection choices, the same local Gram matrices, the same strongest pair, and exactly the same value d=√46/480. Replace the three residuals z n in each group by n/2+(√3/2)z n′ with n′ perpendicular to the former occupied space. A common plane-to-n column can cancel the shared contribution in both groups simultaneously. The verifier constructs a full-rank state with **all six private gaps zero**. This control changes the relative placement between copies, so it does not claim that merely embedding the original geometry into a larger space removes the constraint.

The three-copy example in [Section 4.16](TRIPLE_COMPATIBILITY.md) retains its one-gap minimum at small nonzero shared strength. The advance here is a criterion for forcing multiple private differences without a strength floor. No change of state, physical access or onset follows.

## Replay

Run python scale_free.py with SymPy and assertions enabled beside private_gaps.py and its dependencies. The [verifier](scale_free.py) checks both groups, all 64 private subsets for the six-copy example, the two strength controls, and the matched four-dimensional counterexample. [Frozen output](SCALE_FREE_REPLAY.txt).
