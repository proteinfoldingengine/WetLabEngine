# How few complete spectral profiles can the five rays have?

F16/Q02-R28-MINIMUM-SPECTRAL-PROFILES · 27 December 2026 Phoenix · proposed working §5.10.10 companion to [195]. Parent #395 c70a83e2cf180477fe7c398e5a4811dbc9dbb19d, REVISION_28.md blob 5ffc80c4c6db8c7226b1695ba900b8c1b45d23ca. This is a continuous mathematical question, not a numbered stage, workflow run or adoption request.

## Prospective scope and prior information

Use [350–352] and §5.10.9 exactly. Labels h,a,y,b,z. Unit rays in their occupied complex span, W_ij = |⟨ψ_i,ψ_j⟩|². Diagonal 1, ha=4/5, hy=1/2, ay=2/5, bz=1/9, remaining six unordered entries 1/3. All realizations, phases and occupied dimensions are allowed. Weights strictly positive, normalized to sum one (a common scale changes no equality). With F = Σ w_i P_i, one complete profile records Tr(P_i E_λ) on every distinct eigenspace of F. Use whole blocks at multiplicity. Count distinct profiles among the five rays for one common F. Minimize that count over the specified domain. No temporal order, physical choice of weights, new states, preferred receiver, interaction or operation.

The reviewed §5.10.9 proof excludes one class even at repeated eigenvalues. Full occupied rank five forces at least four. Equal weights with [351] yield four. Does a legal realization and positive weighting give exactly two? If impossible, prove the stronger lower bound and seek a matching example. A finite search cannot exclude a possibility. The extremal question does not assert all weights attain the same count.

Before any new execution the analytical leads are to compare the first d−1 moments plus normalization by Vandermonde interpolation in dimension d, exploit the b,z conjugation of [351], and look for rank-three two-class examples using extra phase freedom or repeated eigenvalues. First moments give linear conditions. Equalities of second moments at rank three would then suffice. No new witness or numerical result yet.

## Controls and stopping

Exact witness required for sharpness. Check all norms and ten overlaps, positivity, rank, equality within classes and a strict interclass difference. Use independent reconstruction (e.g. a resolvent, spectral polynomial, compression, or separate exact Gram calculation). Test the known full first-moment tie as a false positive and break the witness by perturbation if possible. Restate or rederive the lower bound and inspect the repeated-eigenvalue argument. Freeze final verification programs before running and preserve failures and changes. Exploratory symbolic or numerical searches may guide constructions, with fixed seeds where stochastic, ≤1200 s per exploratory job. Stop on proof of sharpness or report bounds and the exact remaining obstruction. No numerical fit is proof. Obtain a signed independent Grok challenge on the exact packet before marking reviewed. No numbered closure, status promotion or physical onset claim.
