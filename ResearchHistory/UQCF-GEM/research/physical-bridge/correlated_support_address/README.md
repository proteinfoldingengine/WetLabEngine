# Correlated prior carrier: usable branch information but no universal strict opening detector

December 14, 2026 (America/Phoenix). Aaron-approved continuation of the Genesis Pin research. Conditional mathematical result; independent review pending. Native bridge NOT_DERIVED.

## Scope

Follow [event-derived direction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719433111), [focused address](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719413159), and [prior-support reference benchmark](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719712738). Here we grant the actual earlier carrier C of the raw loss pair, not independently prepared prior copies. The pinned source is [single_occurrence_reference/upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py), blob 7da11ba2da05457de952c20020078f08fe9dc20e, and the [weak ray](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65. The archived raw (before transport) pair is different from the settled pair used for some earlier numerical benchmarks.

Use the orthonormal chart x,u,z and n=(x+u+z)/sqrt(3). The actual raw pair O,C after its specified initial projection on O is supported on the orthonormal joint rays x tensor n and u tensor z, with matrix

    C0 = [[9,-sqrt(12)],[-sqrt(12),5]]/14.

This follows directly from the x,u block of I-|chi><chi|, chi=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11), normalized by 7/11. Do not confuse C0 with the reduced old-pointer state; the latter has the off-diagonal attenuated by <z,n>=1/sqrt(3). The resolved weak event at eta=1/2 has K=(I+P_q)/sqrt(2) acting on O. Its record token is a product with the updated O,C state for a given q. Grant coherent custody of O,C and even exact classical q. A common unknown unitary can rotate the original chart; the same fixed processor (possibly q-dependent) must work across those histories. The original frame-specific gate matrices or a classical description of x,u,z are NOT supplied as extra program inputs to this no-go. Prior frame knowledge changes the contract.

## 1. Two inherited projectors reveal separate alternatives

On the earlier carrier C, the original projector P0=I-P_z annihilates the u tensor z branch, and P2=I-P_n annihilates the x tensor n branch. Both are from the inherited active_event_projectors. Applying these to the actual focused posterior with q=(x+z)/sqrt(2), with density d=55/56, gives

    P0 on C: probability 6/11; pointer O in pure ray Kx.
    P2 on C: probability 4/33; pointer O in pure ray Ku.

The values follow from the two branch weights 9/11, 2/11 after the weak event and the respective filter survival 2/3. These are separate binary tests, not simultaneous successful branches or an asserted instrument with both effects as its exclusive outcomes. The successful filter removes the other alternative and the rank-two prior relation. Even with an invertible K and known q, reconstructing the earlier ray from its mathematical description is not an operational extraction of a classical direction from one sample. The same occurrence does carry branch information; these tests do not deliver an untouched x-reference alongside the u contribution on which the exchange acts. The projector invocation at this boundary is supplied.

## 2. A strict opening detector cannot be universal even with the entire raw earlier carrier

Fix q=e0 in an arbitrary external chart e0,e1,e2. Consider the same source family under common unitary rotations of x,u,z on both physical factors. Every quiet history has q in the old plane span(x,u) or perpendicular to it. Define four quiet frames (x,u,z):

    (e1,e2,e0), (e2,e1,e0), (e0,e1,e2), (e0,e2,e1).

For each frame apply all 27 common diagonal phase rotations with cube-root phases on e0,e1,e2; q's ray stays fixed. Apply K on O and normalize each ray branch. All 108 states are valid quiet histories, with the exact same resolved token. The first two frames have ray density 1/2; the last two have density 41/28. In the product chart O,C the equal-weight conditional-state mixture D is exactly

    diag(6/41,6/41,6/41,
         1/7,3/56,193/2296,
         1/7,193/2296,3/56).

To obtain the diagonal formula, each raw x tensor n branch has three product components, with distinct phase characters, and the u tensor z branch has a fourth component with a distinct character. The common cube-root twirl removes their cross terms. The positive branch weights then give the displayed diagonal by averaging the four frames. All nine entries are strictly positive, minimum 3/56.

For every fixed positive event effect F on the token and O,C, take its expectation over the common token to obtain a positive effect on O,C. Fixed subsequent processing, independent auxiliary states and any outcome branch can be included by pulling back their event effect. If F is dark on every quiet history, it is dark on D, whose full support forces F=0. Thus even the actual correlated earlier carrier cannot furnish a universal strictly quiet-versus-active detector in this interface. This is not a no-go for a frame-aware or restricted-family detector, a different correlated resource, or a probabilistic response with nonzero quiet rates.

## 3. A quantitative bound for a focused active history

Take x=(e0+e1)/sqrt(2), z=(e0-e1)/sqrt(2), u=e2, so q=(x+z)/sqrt(2). Its conditional raw posterior R has density 55/56. The largest generalized eigenvalue relative to D is

    L = 7337/1930 + sqrt(3172034217)/21230
      = 6.454442540311821...

Indeed set M=[Kx tensor n, Ku tensor z], R=M C0 M†/d. The two nonzero eigenvalues of D^(-1/2) R D^(-1/2) are those of C0 M†D^(-1)M/d. The inner Gram is diag(5206/579,3647/772), yielding trace 7337/965 and determinant 75945128/10243475. Therefore R <= L D. For any common positive event effect with conditional active probability p, the equal-weight quiet mean is at least p/L, and at least one of the 108 quiet histories has probability >=0.15493204777243075 p. The bound on the mean is sharp over all positive effects for this particular chosen ensemble; it is not a sharp minimax bound over every possible quiet history, nor a lower bound on signed carrier-probability changes.

The result uses conditional states at a fixed q. The ray probability densities are different across histories, so a separate comparison of rates per Haar measure would require including them explicitly. No claim of a new dynamical law or a physical need to choose this quiet ensemble.

## 4. Reproduction and next discriminator

Run python replay.py (NumPy and SymPy). Reconstructed pinned equations; not an unchanged stock runtime import. Executed 431 counted checks, max residual 8.881784197001252e-16, 108 quiet preparations, exact symbolic Gram and trace/determinant checks, 100 random event effects, and both heralded projector controls. Executed script Git blob 8926503aa8f93fdefe8217555e9f6e7726391f3e.

The occurrence plus state description specifies an adaptive mathematical direction; the earlier correlated carrier gives genuine branch-specific information but is not a universally sufficient strict detector without more frame/support access. Next investigate an inherited coherent operation that makes an earlier support reference available *without consuming the complementary active branch*, or a restricted physically justified quiet family / probabilistic law. Distinguish the information supplied by the earlier occurrence from frame-specific operators already built into the hardware and from a supplied call. Do not assume independent prior copies or tomography. No new Hamiltonian, target fit, merge, thesis promotion, or native activation claim.
