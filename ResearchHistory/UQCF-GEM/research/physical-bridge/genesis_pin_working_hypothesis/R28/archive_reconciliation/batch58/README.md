# Batch 58 · Did the offsets predict the observation?

- [274 · CHALLENGE15_CLOSEOUT_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_closeout/CHALLENGE15_CLOSEOUT_MEMO.md)
- [275 · CHALLENGE15_FINAL_UPGRADED_CHECKPOINT_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_final_bundle/CHALLENGE15_FINAL_UPGRADED_CHECKPOINT_MEMO.md)
- [277 · CHALLENGE15_TIER1_INTERIM_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_interim_memo/CHALLENGE15_TIER1_INTERIM_MEMO.md)
- [278 · CHALLENGE15_BULLET_PRIOR_ART_CONTEXT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_prior_art/CHALLENGE15_BULLET_PRIOR_ART_CONTEXT.md)
- [300 · CHALLENGE15_UPGRADED_MEMO.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_upgraded_memo/CHALLENGE15_UPGRADED_MEMO.md)

The relaxed-cluster mean absolute normalized gaps recur across four memos. Abell 2261 is 0.0907 (positive), Abell 1689 is 0.1065 (neutral). The first Bullet pass in 300 reports 80.6 and 80.2 kpc and describes manual extraction. The final checkpoint 275 calls the earlier pass synthetic and anchors the revised 306.0 and 182.3 kpc to a paper table. Closeout 274 repeats these values. Preserve the terminology discrepancy. Both passes receive a positive label. The unequal ratios exclude one common rescaling of the printed pair. These are revisions between reports, not physical changes.

The closeout calls this a conditional prototype win. These memos do not establish a numerical model forecast frozen before extraction, uncertainty-aware comparison or independent physical validation of coherence. Row 278 is prior context only. Other evidence elsewhere remains open. A decisive follow-up would separate the model prediction, blinded measurement extraction and scoring rule.

Run `python check.py PATH_TO_PINNED_CHECKOUT` at source revision be1ab2865e82cd16857f0a189c75f201cde45577. Output columns are earlier, later, difference in kpc and ratio. This checks memo arithmetic only.

## Source check

- [294 · bullet_cluster_chandra_2006.pdf](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_sources/bullet_cluster/bullet_cluster_chandra_2006.pdf)
- [295 · bullet_cluster_lensing_2006.pdf](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_sources/bullet_cluster/bullet_cluster_lensing_2006.pdf)
- [296 · bullet_cluster_lensing_2015.pdf](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_sources/bullet_cluster/bullet_cluster_lensing_2015.pdf)

294 is Clowe et al. (astro-ph/0608407), whose Table 2 lists BCG and plasma aperture positions. 295 is Bradač et al. (astro-ph/0608408). Its Table 2 is a candidate reconstruction. No explicit link to that table is established by the memos. Euclidean mass-to-gas separations from printed offsets at the stated 260 kpc/arcmin yield 303.488 and 178.702 kpc. Output gives distances and scales implied by the memo targets. Printed central values do not reproduce the memo exactly. Component rounding alone within ±0.005 arcmin at fixed scale falls short for the subcluster. Scale precision, measurement uncertainties and alternate extraction remain open. No statistical disagreement claimed.

296 has a misleading filename. The PDF is Manfredi and Savini, Fibered knots and links in lens spaces, arXiv:1502.03345v1. Exclude from cluster support. No evidence here shows that the memo actually used it. Source screening covers identities and relevant excerpts only.

## Resolution from the supporting files

Round 15 classified both Bullet Cluster passes as positive. The first reported 80.6 and 80.2 kpc. The revision reported 306.0 and 182.3 kpc. The stored coordinates reproduce the latter from Bradač et al., Table 2, with implied x and y scales of 265.306 and 259.375 kpc per arcminute. Using 260 on both axes gives 303.488 and 178.702 kpc. The axis choice remains unexplained. No statistical discrepancy is inferred. The scores document an extraction from observations. The reviewed evidence establishes neither an independent numerical forecast nor a physical effect attributable to coherence. The archived 2015 lensing filename contains an unrelated mathematics paper and is excluded.

The supporting packet explicitly identifies page 8 of the 2006 lensing preprint. The earlier score calls the first pass a temporary manual reading. The replication guide requires clear nonzero bounded offsets for a positive merger classification. It supplies no numerical forecast-error tolerance. Run `python template.py PATH_TO_PINNED_CHECKOUT` for the additional coordinator check. It infers the two scales from the first gas coordinates and checks all remaining coordinates and both scores. These are dependent reconstructions.

- [bullet_cluster_offset_template.csv](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_final_bundle/bullet_cluster_offset_template.csv)
- [bullet_cluster_tighter_pass_score.json](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_scoreable/bullet_cluster_tighter_pass_score.json)
- [bullet_cluster_first_offset_score.json](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_scoreable/bullet_cluster_first_offset_score.json)
- [bullet_hardening_packet.json](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/challenge15_bullet_hardening/bullet_hardening_packet.json)
- [ROUND15_REPLICATION_GUIDE.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Round15/ROUND15_REPLICATION_GUIDE.md)
