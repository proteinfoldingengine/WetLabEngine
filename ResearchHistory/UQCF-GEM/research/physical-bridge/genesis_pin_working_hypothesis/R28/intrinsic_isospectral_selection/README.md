# F16/Q02-R28-INTRINSIC-ISOSPECTRAL-SELECTION — two conditional mathematical diagnostics
29 Dec 2026 UTC · final owner-directed manual Genesis Research / Physical Initiation cycle · RAOP v1.2
Scope: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8190233932
Base working R28: 3b17a6d0b71d6a3055d8e5c6398afd5da9570531. Related §§5.10.14.6–7 and formation-evidence handoff 8176711555; previous one-state ordered-effects result at line 3210. The following classifies candidate equivariant state maps and stabilizer-compatible families rather than repeating the endpoint-history argument. No originality claim against external literature.

## A (Genesis Research): single-state map rigidity

Let D_d be all complex d-dimensional density matrices. Diagnostic premises: F:D_d→D_d is continuous in finite-dimensional norm, equivariant under ALL U(d) conjugations, and exactly isospectral: spec(F(rho))=spec(rho), with multiplicities. No supplied parameter, clock, interaction, observer, measurement or receiver. F is a mathematical candidate under test, not an established physical transformation. These premises are explicit and are not inferred from information preservation in every possible physical sense.

Theorem: for d≥3, F is the identity. For d=2 the only two possibilities are F(rho)=rho and F(rho)=I−rho; both are continuous, equivariant and isospectral. For d=1 only the identity exists.

Proof. On diagonal rho=diag(lambda_1,...,lambda_d) with strictly descending positive eigenvalues, every diagonal unitary fixes rho. Covariance forces F(rho) diagonal. Isospectrality assigns F(rho)_ii=lambda_{p(i)} for a permutation p. Continuity and distinctness make p locally constant, so p is fixed on the connected open ordered probability simplex. For each i=1,...,d−1 approach an ordered positive diagonal with exactly the i,i+1 eigenvalues equal and all other eigenvalues distinct. This wall exists even for d=2 (maximally mixed). The entire U(2) on that degenerate eigenspace fixes rho. Covariance requires the output there to be a scalar on the eigenspace. Continuity from the open chamber therefore forces {p(i),p(i+1)}={i,i+1}; the only equal eigenvalues on this wall occur at this pair. For d≥3, intersections of neighboring fixed pairs fix every interior label, and the endpoint pair conditions fix the ends. For d=2 both permutations are allowed; reversal is I−rho by trace one. The strictly ordered positive spectra are dense in the closed ordered simplex (including rank boundaries); continuity extends the resulting formula throughout, and unitary diagonalization/covariance extends it to all D_d. QED.

Adversarial boundaries: without continuity on the whole state domain, define reversal on simple spectra and identity on degenerate spectra; it is equivariant and isospectral but generally discontinuous for d≥3. Restricting the domain to simple spectra permits any permutation of spectral values across ranked eigenprojectors. With supplied extra orientation/algebra, full state-only covariance is no longer the relevant condition. In d=2 complement is a mathematical state map, not asserted to be a completely positive quantum channel, and cannot certify occurrence. This is not a universal no-go for every informational relationship or every notion of global information conservation.

## B (Physical Initiation): complete conditional stabilizer criterion for a supplied tuple

Let x=(rho,B_1,...,B_k) be an existing finite ordered tuple of Hermitian matrices on the same finite complex space. A=C*(I,rho,B_1,...,B_k) is the unital *-algebra they generate. Its common unitary stabilizer is G=U(A'), where prime denotes commutant. An endpoint prescribed by an equivariant rule of x must be fixed by G. The following considers only the geometric space S_x of density matrices sigma with exact same spectrum as rho and U sigma U†=sigma for every U in G. This is a necessary symmetry restriction, not a prescription of an actual transition. The interpolation parameter below is mathematical, not time.

Theorem: S_x has a nonconstant continuous curve starting at rho iff rho is NOT central in A. More precisely its connected component at rho is {V rho V†:V in U(A)}.

Proof. The commutant of all unitaries in A' is A''=A, since finite-dimensional unital *-algebras are bicommutant closed and every element is a linear combination of unitaries. Thus S_x consists exactly of the isospectral density matrices belonging to A. In a finite-dimensional Wedderburn representation A is the direct sum of blocks I_{m_j} tensor M_{n_j}; write sigma=direct sum I_{m_j} tensor sigma_j. Along any continuous isospectral curve each ordered eigenvalue of each sigma_j is continuous and belongs to the finite spectrum of rho; hence each is constant. The same holds on a connected component by continuity. Each sigma_j with that fixed block spectrum is a unitary conjugate of rho_j. Conversely, the unitary group of each block is connected, so the product of its conjugacy orbits is connected and entirely in S_x. This proves the stronger component equality. The orbit is a singleton exactly when each rho_j is scalar, i.e. rho is central in A. Noncentrality implies some supplied B_j fails to commute with rho (rho commuting with all generators is central). For such a labeled B_j, C=[rho,B_j] is skew-Hermitian in A and exp(s C) rho exp(−s C) is covariant under joint unitary conjugation, isospectral and nonconstant: in an eigenbasis of rho, derivative at s=0 has entries −(lambda_i−lambda_j)^2 (B_j)_ij, at least one nonzero. The labeled B_j is supplied in this conditional test, not a derived uniquely selected physical actor. QED.

Exact small example. rho=diag(3/4,1/4), B=[[0,1],[1,0]]. Then 2[rho,B]=[[0,1],[-1,0]] is unitary (two-dimensional example only), and conjugates rho to diag(1/4,3/4), trace distance 1/2. In the central control rho=I/2 with identical B no same-spectrum alternative exists. In both cases the identity endpoint satisfies every stated constraint. This demonstrates a sufficiency criterion for permitting distinguishable endpoints, NOT for excluding stasis or establishing formation.

## Exact bounded author controls (Python + SymPy; no random seeds)
```python
from itertools import permutations
import sympy as s
for d in range(2,8):
    a=[p for p in permutations(range(d)) if all({p[i],p[i+1]}=={i,i+1} for i in range(d-1))]
    assert len(a)==(2 if d==2 else 1)
    print(d,a)
rho=s.diag(s.Rational(3,4),s.Rational(1,4))
B=s.Matrix([[0,1],[1,0]])
U=2*(rho*B-B*rho)
out=U*rho*U.H
assert U*U.H==s.eye(2) and out==s.diag(s.Rational(1,4),s.Rational(3,4))
assert sum(abs(x) for x in (out-rho).eigenvals())/2==s.Rational(1,2)
rho_c=s.eye(2)/2
assert rho_c*B==B*rho_c and U*rho_c*U.H==rho_c
```
Author replay: permutation counts d=2..7: 2,1,1,1,1,1; exact noncentral trace distance 1/2; central and identity nulls passed. The proof, not the finite enumerations, covers general dimension.

Classification: exact conditional mathematical theorems, author proved and checked; independent review pending. No adopted-paper change or native/physical-initiation upgrade. Assumptions audit: d finite, complex QM, exact spectrum conservation, full unitary covariance and continuity for A; a supplied ordered tuple, same global space and common stabilizer restriction for B. B's curve is a diagnostic, not a physical history. Full state-only premise excludes richer data; noncentrality removes a symmetry barrier, but never removes the stationary endpoint. Without an independently justified requirement of nonidentity, selecting or permitting a different endpoint cannot show that anything happened. Next falsifier: independently derive a symmetry/selection requirement from the inherited relational algebra that excludes the stationary endpoint without assuming a nonidentity selection, event or invocation. Challenge the pair-wall argument, the bicommutant/connected-component claim, degenerate eigenvalues, domain continuity and distinction between possibility and necessity.