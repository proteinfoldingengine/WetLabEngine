# Receiver certification with mismatched preparation ensembles

**F16/Q02-R28-ENSEMBLE-MISMATCH-RECEIVER · conditional finite quantum mechanics and sequential inference.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/4de3247b8b7ff09231ad8815fc871cee26a4ee20/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ensemble_mismatch_receiver/SCOPE.md). Extends [§4.36.9](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8067506547), [§4.36.10](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8068816042) and [§4.36.11](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8070025376). These scoped reviews are dependencies, not reviews of this packet.

## Setup and exact score bound

Supply four arbitrary density operators ρ₀, ρ₁, ρ₊, ρ₋ on one finite preparation space. The plus/minus labels do not assert purity, orthogonality, a qubit representation or perfect antipodes. Supply one common attempted instrument for the four labels, with effects for source and meter signs (++,+−,−+,−−) and a failure effect. Let F be the parity-positive success effect, so 0≤F≤I. Basis successes are sᵢ, basis joint meter-positive-and-success masses are tᵢ, and wrong-source-on-success masses are eᵢ. Let D=|t₀/s₀−t₁/s₁| when both successes are positive, using zero only as a scalar convention otherwise. A positive normalized binary meter gap lower-bounds receiver trace distance on the declared successful receiver.

The score G adds correct-source success on 0 and 1 and parity-positive success on the two probes. Let H=ρ₊+ρ₋−ρ₀−ρ₁, T=||H||₁/2 and ζ=Tr(FH). Since Tr H=0, its positive and negative parts each have trace T, giving |ζ|≤T. T is twice the trace distance between the two equally weighted ensemble averages. The probe successes summed are Tr[F(ρ₀+ρ₁)]+ζ. On basis 0 parity positivity is at most t₀+e₀, and on basis 1 it is at most s₁−t₁+e₁. The same e₀+e₁ is subtracted in the two correct-source terms. Hence

    G ≤ s₀+2s₁+t₀−t₁+ζ
      ≤ s₀+s₁+max(s₀,s₁)+min(s₀,s₁)D+ζ
      ≤ 3+D+T.

The middle step splits t₀−t₁ at the smaller success and bounds the remaining probability in [0,1]. It still holds when one success vanishes, since the corresponding t is exactly zero. In that case directly G≤3 because one basis row scores zero, and no normalized missing receiver state is assigned. This generalizes ensemble equality, separating preparation mismatch from receiver consequence. The bound is invariant under common unitary changes of representation. When independently known, the signed ζ and basis-success terms are strictly more informative than T and the constant three.

## Sharpness and adversarial controls

For fixed D∈[0,1] and T∈[0,2], the bound min(4,3+D+T) is sharp in the allowed class. Use orthogonal flags a,b,c,d with reply signs ++,−+,−−,++ respectively. Set the basis inputs to a and (1−D)b+Dc as diagonal populations, so s₀=s₁=1 and their meter gap is D. The initial probe sum has the same populations as the basis sum. Move T mass in that sum to d: first take min(T,1−D) from b, then any remaining amount from a and c. Take each probe density to be half of the resulting sum. Total mismatch equals T and the score attains min(4,3+D+T). The map |j⟩↦|s(j),m(j)⟩|j⟩ is isometric; the full output retains all input coherence and distinguishability. The meter can be silent even as mismatched preparations raise the score above three.

This also happens with four distinct pure qubit inputs: basis 0 and 1, real probes with amplitudes (2,±1)/√5, and identity source population read with a constant positive meter. Both basis labels are preserved, D=0, T=3/5 and G=18/5. Phases do not change this test because the response reads diagonal populations. If a second round reverses the input basis labels, the unequal probe weights and the source sign assignment together, H changes sign but the response changes with it. The two-round average of H is zero while the average ζ is 3/5; both individual and pooled meters are silent. Thus matching the average preparation ensembles across a drifting experiment does not license zero correction. A fixed parity effect across rounds would justify cancellation because the average signed defect would then be its pairing with the average H.

## Drift, pooling and the stopping rule

For each history-conditional round, let Gₜ be the score and Tₜ the mismatch. Averaging the bound gives Ḡ≤3+mean(Dₜ)+mean(Tₜ). The pooled bound follows separately: average the first linear inequality, then split the averaged t values at the smaller averaged success, yielding Ḡ≤s̄₀+s̄₁+max(s̄₀,s̄₁)+min(s̄₀,s̄₁)D_pool+mean(ζₜ). This algebra does not substitute the mean individual normalized gap for the pooled one. Once Ḡ>3, each pooled success is positive since the other three favorable terms are bounded by one.

With the audited weights and common within-round response of §4.36.11, the expected score μₜ is at most Gₜ/4. If the realized mean mismatch is covered by ε̄ₙ, the same simultaneous nonnegative-martingale argument rules out both gap caps d when

    α product_{t≤n}(1+λ Zₜ) > [1+λ min(4,3+d+ε̄ₙ)/4]^n.

This uses the existing full-attempt, fixed-λ and assignment-audit premises. Any additional probability of failing the mismatch calibration must be included in the total unconditional error. Conditioning on eventual sequential audit success is not justified. When two exact ensemble means are independently fixed per attempt, ε̄ is zero. If only their experiment-wide equality is verified while parity effects drift, the cancellation fixture defeats setting ε̄ to zero.

## Evidence and limits

[Verifier](verify.py) and [two matching exact replays](REPLAY.txt), SHA-256 `d6158a7c4313139eb170497deee837c21cfb6375a49223a55eabf438041c44fb`. These bounded controls use exact rational probability tables, a pure-qubit positive-semidefinite check, common relabelings, and a checked global flag construction; the general proof is analytical. Thirty-five parameter fixtures verify sharpness, and a success-imbalanced case attains the refined bound with no mismatch. In the synthetic uniform all-win illustration at fixed factor two and error level 1/20, a mismatch budget 1/5 moves the first exclusion of a gap cap 1/2 from 47 to 79 attempts. These are threshold examples, not observed trials.

No matched laboratory table, actual global preservation measurement or physical initiation is shown. The empirical question is whether an existing apparatus can independently bound the contemporaneous preparation mismatch (or a fixed parity effect that would allow cancellation) while providing matched attempts and failure counts. The proof uses no inserted coupling or native trigger.
