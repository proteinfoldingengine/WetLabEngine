# Every aligned equality case has rank five

Use [the aligned certificate](ROOT.md), including its root notation and t=0 condition. Retain the 30 comparisons, the stock constraints, exact Gram and silence. The two full nulls need not be assumed separately here.

Suppose the relative error equals d★. Since Re K₁₂≥k>0 and K₂₁+K₁₂=τ, equality requires K₁₂=k and K₁₁=K₂₂=0. Both steps of the aligned bound are now equalities. As r>0, (W+G)₁₁=24a, hence A₀ e₁=A₃ e₁=0 by positivity. Each nonnegative pointer form vanishes individually. The one-dimensional kernels of H₁,H₂,H₃ and positive definiteness of H₄ force

    R = [x p, y s],   F = [j p, −3y s/2+w t₀],
    U = [h s, c p],   Z = [d s+q t₀, l p],

for some complex pointer vectors p,s in the plane and t₀ perpendicular to it. Indeed the scalar multiples of each kernel vector, collected over pointer coordinates, are precisely these three vectors.

The real cross trace gives xj ‖p‖²=3y² ‖s‖²/2. Since xj=3y²/2>0 and ‖R‖²=a=x²+y², both vectors are unit. The norm of F then gives ‖t₀‖=1. Also

    0=K₁₁=(x+j)h p†s + (x+3j)d s†p.

The root box gives |(x+j)h|>0.1 and |(x+3j)d|<0.004. Taking magnitudes proves p†s=0, so these vectors form an orthonormal pointer basis.

## Why both anchor comparisons vanish

Put N₀=(3R/2+F)†A₀ and N₃=(3S/2+ηR)†A₃. The two original real priors suffice to give Tr Nᵢ=Tr(XNᵢ)=0 for each i. Explicitly, in the [direct 27-dimensional embedding](../intrinsic_relative_rank/inherited.py), use the zero-based effects E. The only nonzero entries of E₃−E₄ above the diagonal are (0,1)=3/2 and (0,5)=η. Those of E₇−E₈ are (1,3)=η and (3,5)=3/2. For E₅−E₆ multiply the first pair by i. For E₉−E₁₀ multiply the latter pair by −i and i respectively. Lower entries are their conjugates. These give weighted pulls Nᵢ+Nᵢ† and i(Nᵢ†−Nᵢ). Their identity values vanish. The whitened priors I−2X/√15 and I−2X/√5 span I,X, giving both complex trace equations. Since each Nᵢ has zero first column, the two equations annihilate its two remaining entries. This step uses equality in the Gram estimate. The probabilities alone do not generally force full nulls.

## Consequence

The nonzero column of A₀ lies in the plane by silence and is orthogonal to p by N₀=0. It is therefore √a s up to phase. For A₃ the column is orthogonal to p and J₂ s + N₂ t₀ using the real J₂,N₂ of [ROOT.md](ROOT.md). Its length is √b. This determines it up to phase. Hence every aligned equality case is the displayed example up to a common unitary preserving the silent plane and two anchor phases.

The anchors span the s,t₀ directions on logical column two. R adds p on column one, and S adds nothing further. U,V supply two independent rows on the complementary entries since q and h are nonzero. The six flattened rows therefore have rank exactly five. The [invertible limiting family](FULL.md) shows d★ is the rank-six infimum in the aligned sector, never attained there. To conclude nonattainment for the entire domain one must also exclude equality at every positive angle.
