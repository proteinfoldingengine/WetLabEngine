# Shared-last-event relational memory under the inherited weak-ray instrument

Status: author-derived analytical result and bounded local stock-source replay, with independent rational matrix calculation (same author, not external review). NOT_DERIVED for native physical bridge. No CI, Gemini, stack certification or merge. Prospective test scope and pre-freeze exact focus prediction: b37ddd8806a8f3b311ee346f5e5071becfb1571a. All ordered pairs in that scope were evaluated; no optimization or omitted zero contrasts.

## 1. Exact general next-event law

Given a dimension d>=2, 0<eta<1, current normalized density rho and a rank-one projector R identifying an available last event, the inherited effect for the next Haar ray Q is E(Q)=(1-eta)I+d eta Q. It receives no extra historical R argument. Set alpha=Tr(R rho) and t=Tr(R Q). The normalized Haar marginal of t is Beta(1,d-1), with density g(t)=(d-1)(1-t)^(d-2). Conditional on t the stabilizer-invariant first moment of Q is t R+(1-t)(I-R)/(d-1). Thus the probability density of the NEXT event's relative overlap is

    f_alpha(t)=g(t)[1-eta+d eta (alpha t+(1-alpha)(1-t)/(d-1))].

This is normalized: the mean Haar projector is I/d. The density difference for two alpha values is g(t) d eta delta_alpha (d t-1)/(d-1). It changes sign only at 1/d, so the threshold t>1/d attains the marginal total variation distance. Write h=((d-1)/d)^(d-1). Integrating the Beta tail and its first moment gives

    Pr(t>1/d)=h[1+eta(alpha-1/d)],
    TV=eta h |alpha_A-alpha_B|.

The exact equivalence classes of this one-next-event relative-law response are given by alpha, since eta>0. This is one scalar of predictive sufficiency, not a proof of physical storage of that scalar or optimal encoding over all future operations. The stabilizer of R is transitive on rays of given overlap; any invariant statistic of R,Q is therefore a function of t and cannot exceed this marginal TV. Full-group invariance without any reference is blind: the effective effect of a fixed invariant future-outcome statistic in a covariant single-copy process commutes with every U(d), hence is scalar. We have removed a separately chosen older ray, not the need for some actually available relative reference.

## 2. Equal weight, equal spectrum, same last event, different next relational law

For d=3 and eta=1/2, the original Kraus operator is K_Q=(I+Q)/sqrt(2). Let R=e0e0*, A=(e0+e1)(e0+e1)*/2 and B=(e1+e2)(e1+e2)*/2. Start on I/3. Compare selected words R A B R and R B A R. Each individual K is Hermitian; the cumulative operators are adjoints. For arbitrary d/eta this gives equal joint Haar density and equal final normalized spectra for reversed words from I/d, while the density matrices need not agree. These are equal density weights for exact rays, not nonzero probabilities of individual Haar words.

For the focus pair, exact rational states are

    rho_A = [[296/381,30/127,10/127],
             [30/127,121/762,17/254],
             [10/127,17/254,49/762]]
    rho_B = [[308/381,26/127,4/127],
             [26/127,53/381,6/127],
             [4/127,6/127,20/381]]

Both have accumulated density 127/128. They have the same support (full rank), eigenvalues, initial and last event and event multiset. But alpha_A=296/381 and alpha_B=308/381. The next relative-event tail probabilities are 1862/3429 and 1886/3429, TV=8/1143 (~0.0069991). Both words use the same last ray R; there is no inserted older reference or chosen next outcome in the marginal. When A and B commute, the complete states agree and contrast vanishes. No assertion of a distinct receiver or quiet-event initiation follows: the words and recurrence are supplied, the current full states differ, and the read of R is not implemented by an original live consumer.

## 3. Retention under intervening unobserved events

Let K=bI+cQ, where b=sqrt(1-eta), c=sqrt(1+(d-1)eta)-b. Averaging K rho K over Haar, using E[Q]=I/d and E[Q rho Q]=(rho+Tr(rho)I)/(d(d+1)), gives depolarizing channel Phi(rho)=lambda rho+(1-lambda)Tr(rho)I/d with lambda=1-c^2/(d+1). If the SAME last-event reference R remains available through n additional unobserved operations, its relative contrast decays exactly as lambda^n. In the focus case lambda=7/8 and TV(n)=(8/1143)(7/8)^n. The reference custody is an explicit premise; n is interaction count, not physical time. This checks a mathematical averaged map, not a simulated spontaneous event recurrence.

## 4. Executed verification

Pinned original source: [weak_ray.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/5b0ab4c0699918558410b7e5c8352ece7b34fbbd/ResearchHistory/UQCF-GEM/research/physical-bridge/unresolved_pointer_bound/weak_ray.py), Git blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, SHA256 03d310051ddcfd9dcfca9ac2ab33ac775c948bd8ccc03bce49b7cb3217d51197, validated before import. Local audit uses original sequential_update and branch_update and independently reconstructs exact matrices with SymPy rational multiplication. The 81 ordered pairs include 23 commuting controls, all with identical final matrices. All 81 matched weights and spectra; 52 had nonzero overlap TV, 29 zero (6 zero despite different full density). 178 stock history calls; 3,072 stock next-event calls using deterministic phase-averaged Haar quadrature, focus and A=B control, under four simultaneous unitary frames; residual across numeric comparisons 3.9968028886505635e-15. The nine lag cases n=0..8 used exact averaged-channel algebra. No stochastic physical sampling. This is a local exploratory audit with explicit controls, not the numbered-stage full corrupted-packet/CI suite.

[ARTIFACT.zip](ARTIFACT.zip) contains the original source, exact executed audit.py and full result.json (81 ordered rows, quadrature, lags).
Archive bytes 6177; SHA256 cf72edd3dcf633bf7deb56684c7d76a0b8cb49ff9040fd1fbac43754911d8dd1; Git blob b9862fb78ed9637c08a844e91883f92718d1f507.
audit.py SHA256 3e8fefc84aa5aecc6095d7758ee1a5c70e17f9954eff008806e6cf712dc58439
result.json SHA256 220612fcf3b42e1c4129a3edcdd5045e578c98163e9b3099a9d8fe328cda95f0
Reproduce: unzip artifact; Python with numpy and sympy; python audit.py. Exact rational rows are deterministic; floating residuals may vary by platform.

## 5. Thesis advance and unresolved source obligation

The shared most recent event, rather than a separately selected earlier reference, suffices to expose order memory in the conditional next relative law, even when all spectral diagnostics agree. The next weak instrument already uses the different carrier states without a history argument. But the original module receives each supplied Q and does not generate occurrences, bind the previous actual ray to a live record object, or use the overlap statistic to activate a separate receiver. An analyst's conditional relative statistic is not a native record consumer. No native event-to-participant binding, fixed active/quiet control success, or physical prediction of emergent geometry is earned. Do not equate equal spectra with equal complete states or treat the scalar response equivalence as an actual memory register. Next positive source objective: trace a real event-produced last-ray reference into an unchanged subsequent relational operation, with no added pointer, comparison caller, or chosen coordinate frame; distinguish retaining the state from retaining the reference. This complements rather than repeats PR322–326. It does not claim mathematical priority or supersede the original fixed quiet/reconvergence controls.

Literature context: Bartlett, Rudolph, Spekkens, Rev. Mod. Phys. 79, 555 (2007), https://doi.org/10.1103/RevModPhys.79.555 (relational encodings); Milz and Modi, PRX Quantum 2, 030201 (2021), https://doi.org/10.1103/PRXQuantum.2.030201 (distinguish carrier-mediated history dependence from memory across causal breaks). No assumption that their supplied quantum operations establish Genesis Pin initiation.
