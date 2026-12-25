# Minimal meter dimension for the sharp calibrated bias

**F16/Q02-R28-BINARY-METER-MINIMAL · Conditional finite quantum mechanics.** [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/0a3134a1df95a32de404cbd842541e05e84f732e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/binary_meter_minimal/SCOPE.md). Dependency: the sharp calibrated bias [frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/commit/48111972300d7cc42bcf0e61f74bc5e3a46fec62), [exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8058504871) and [working R28 §4.36.2](https://github.com/proteinfoldingengine/WetLabEngine/blob/195779234644692da06d6ccc821d0af4ebea0acd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). That section constructed a four-dimensional meter that attains its upper bound. This companion asks whether that witness dimension is necessary.

Supply a common channel from an input qubit, a designated source output qubit S, receiver R, a fixed source calibration basis and observed Hermitian contraction Y. Let e,f be the probabilities of wrong source output on the two basis inputs. K is the Z_S ⊗ Y correlation on the coherent input |+⟩, and D is half the signed difference of meter expectations on the basis inputs. All are probabilities or expectations for the same normalized trace-preserving map. Previous independently reviewed constant-success calibration applies if conditioning is used.

**Theorem.** At every e,f∈[0,1], the sharp worst-case |K−D| of §4.36.2, denoted B(e,f), is attained by an isometry from the input qubit into S⊗R with dim R=2, no discarded environment, and the *same prescribed* Y=Z_R for every error pair and all three preparations. Channels may differ with e,f. In dimension one, optimizing over scalar contractions even with arbitrary discarded environment gives
```
S(e,f) = |f−e| + 2 min(√((1−e)f), √(e(1−f))).
```
S(e,f)<B(e,f) at every nonzero error pair. At (0,0) both caps vanish. Thus two is the minimum observed receiver dimension needed for sharp bias attainment at nonzero errors. This classifies the optimization witness, independent of whether any receiver exists or is used in nature.

## Binary saturation

Retain the row maps A,B₁, G=A†A, B₁†B₁=I−G, and the two test matrices from §4.36.2:
```
C = [[0,1/2],[1/2,1]]
J = [[−1,−1/2],[−1/2,0]].
```
Then K−D=Tr[Y(ACA†+B₁JB₁†)]. Choose the optimal feasible G from the prior proof, with diagonal (1−e,f) and off-diagonal x*. Let T=√G C √G, U=√(I−G) J √(I−G). Each determinant is nonpositive because det C=det J=−1/4 and both Gram matrices are positive semidefinite. Each operator therefore has one nonnegative and one nonpositive eigenvalue, counting zeros. Choose row unitaries L,M independently to put the nonnegative eigenvalue in receiver basis slot 0 and the nonpositive eigenvalue in slot 1. Take A=L√G and B₁=M√(I−G), now both mapping into the **same** two-dimensional receiver. Their row-stack W has W†W=G+(I−G)=I regardless of the independent row unitaries. The two receiver operators share the fixed sign basis Z_R. Its expectation on their sum equals ||T||₁+||U||₁=B(e,f). A common receiver flip before the same readout attains −B. Completing the two orthonormal columns gives a two-qubit unitary with a fixed pure input ancilla and no extra environment. This completion establishes global preservation in the construction, with a supplied channel family as before.

A different fixed non-degenerate binary projector difference gives the same supremum by changing the receiver basis in the isometries. For a centered prescribed contraction with spectrum {−λ,λ}, the answer scales by |λ|. An arbitrary fixed apparatus or fixed isometry need not attain these worst cases. Nothing in the theorem derives its basis, a coupling rule, a preparation rule or an occurrence.

## Scalar benchmark and strictness

With Y=αI, |α|≤1, the receiver expectation is constant for each normalized input, so D=0. Even with unobserved dimensions, the row operators have traces f+x and −e+x, where x=Re G₀₁. The magnitude is |α|·|f−e+2x|, with |x|≤h=min(√((1−e)f),√(e(1−f))). Endpoints are feasible. This gives the scalar cap and a witness through a source channel with any required unobserved dimensions. Equity of the exact rates is essential when comparing caps.

If e≠f, G and I−G cannot both be singular at any feasible x, because that would give the two eigenvalues of G as 0 and 1, trace 1 and hence e=f. At least one of T,U is then indefinite and has trace norm strictly larger than its absolute trace. Thus even at a maximizing scalar endpoint, the binary optimization value exceeds the scalar value. If e=f=t>0, the explicit scalar and binary formulas give 2√(t(1−t))<2√t, including t=1. If e=f=0 both vanish. Note that a scalar output can have nonzero K through a change in source bias, with no ability to distinguish the inputs at the receiver. The theorem compares worst-case |K−D| and does not characterize the entire feasible (K,D) region.

## Reproducibility and falsifier

[Verifier](verify.py) builds 4×2 isometries with exact SymPy arithmetic, computes K and D independently by direct output contractions, checks scalar endpoint saturation, both bias signs, common relabeling, strictness, and completes one witness to a 4×4 unitary. Fixed tests cover balanced, asymmetric clipped and interior, one zero, perfect and full-flip errors. Two normal runs match [replay](REPLAY.txt), SHA-256 5c7fd467dbd429eae25ac248b90907b9baec78f58c94647ee667481710578173. The zero-error identity (source unchanged, meter quiet) remains admissible. A binary witness that fails at a permitted pair, any one-dimensional case reaching B at nonzero errors, or an explicit error in the independent sign alignment would falsify the claimed minimum. Success normalization, source-X certification, and matching empirical counts remain separate gates. No fitted data, operative receiver, physical initiation or independent review is asserted by this frozen evidence.
