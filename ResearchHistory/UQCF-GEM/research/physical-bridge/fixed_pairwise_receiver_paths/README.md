# Same handoff, distinguishable paths
14 December 2026 | Genesis Pin | Local derivation and replay, independent review pending

Run python compare.py with Python 3, mpmath, SciPy and NumPy, assertions enabled. Proof.md explains both constructions. The rotation angle and root center in second.py differ from verify.py. Each verifier separately bounds a root of its own spectral problem. See replay.txt for all outputs.

## What the given relationships determine

Assume a single fixed pairwise Hamiltonian, stationary nonfailure sector throughout, the existing three factors, coherent full writer target and one common duration. Use units of that duration. The two witnesses have the same writer, target, duration and block spectra. Their dimensionless spare coupling norms divided by 2 pi are 2.900097 and 2.889556. They differ even on the same input in the same receiver basis. Therefore those constraints cannot uniquely specify the strengths. This leaves room for an additional inherited selection rule.

## A necessary transient signal

Use the [guarded reduction and energy-moment proof](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7712305120). In the carrier Y basis, let L+ and L− be the Hamiltonian blocks into u, including the duration scale. They are independent of pointer. Their ranges are orthogonal by second-moment conservation, and at least one is nonzero by the plane determinant obstruction. Since z=(plus+minus)/sqrt(2), the initial derivative into u on guarded record r is −i(L+ + L−)r/sqrt(2). The orthogonality prevents cancellation.

For the [existing stopped receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py#L26-L34), leg 2 (zero-based) has effect |u><u|/3. For logical inputs z and x the unguarded legs have no u and the guarded record vectors are respectively tag 0 and minus one half tag 3. At duration fraction q the outcome probability is

    p2(q) = q² (||L+ r||² + ||L− r||²)/6 + O(q³).

Consequently the quadratic coefficient for z plus four times that for x is (||L+||_F² + ||L−||_F²)/6 > 0 for every exact solution under these assumptions. At least one of these two probes has positive probability for all sufficiently small positive q, returning to zero at completion. The leading coefficient is common across pointer sectors. It detects spare participation, not which pointer initiated it. This is conditional on evolution and does not derive the occurrence of a read.

For the two witnesses on logical x the coefficient is (2 pi h)²/24, certified in disjoint intervals (11.5770,11.5771) and (11.5887,11.5888). Thus no choice of a special sampling instant is needed to prove the paths differ. Actual measurement still requires a physical contact. The six-dimensional active blocks use the same construction as Proof.md.

## What can be read and what is disturbed

The [onset result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7714413090) concerns a first derivative of purity. The [sign symmetry](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7714575887) concerns a particular planar mediator. Both are compatible with these results. On the full carrier, tag 3 reads rho_xx/4 + rho_uu/9 + Re(rho_xu)/3. Flipping only the spare phase can change this probability while retaining the same endpoint. Flipping x and u together preserves every stopped probability. This distinction does not identify a unique signed drive.

On logical x with old pointer z, a projective spare vs complement test at q=1/4, result discarded, gives final pure-target fidelity 0.848063 and 0.847385 respectively under the unchanged remaining evolution. If the spare probability is p, the two unnormalized branches have overlaps p and 1−p with the ideal state after the common continuation. Hence fidelity equals p²+(1−p)². This binary test is a diagnostic, distinct from the five-outcome receiver.

More generally, suppose an inserted operation leaves the same subsequent unitary intact and the final handoff exact on the entire code. Inverting that unitary shows that the inserted operation must preserve every intermediate code state. In an isometric representation with a fresh independent environment, each pure code input must then factor into itself times an environment vector. Applying linearity to superpositions forces the same environment vector for every code input. No external copy of input-dependent information can survive those constraints. This argument does not exclude coherent use within a redesigned joint evolution, a state-dependent preexisting environment or a signal common to all inputs.

The next test is whether an inherited operation uses the transient amplitude coherently while it exists. The calculations do not determine an initiation rule, a duration or any physical geometry.
