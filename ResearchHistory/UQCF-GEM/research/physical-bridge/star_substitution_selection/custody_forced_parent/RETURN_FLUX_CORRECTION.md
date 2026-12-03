# Return-flux temporal wording correction

Status: correction to `RETURN_FLUX.md`; no new theorem, experiment, physical premise or claim promotion.

Frozen source being corrected: `RETURN_FLUX.md` at `8867fb382491b11031bcd671e3079752db415043`.

In the local compatible-reuse argument, the sentence

> If y initially has positive subtree mass, its first loss of v after the checkpoint transports the entire amount at once.

has the wrong temporal preposition. At the compatible checkpoint the proof has already established (S_y(v)=0), so a later loss of (v) would carry zero. The intended and used statement is:

> If y has positive subtree mass at the starting checkpoint, its first loss of v **on the path to** the later compatible checkpoint transports the entire then-current subtree packet across (v\to parent(v)). Leaf legality requires the held descendants to drain first, so every original that was in y's (v)-subtree at the start has reached (v) or has already crossed upward before that loss.

Equivalently, the cumulative mass crossing (v\to parent(v)) before or upon the compatible checkpoint is the drop
[
S_y^{\mathrm{start}}(v)-S_y^{\mathrm{checkpoint}}(v)=S_y^{\mathrm{start}}(v).
]

This correction leaves the theorem and its boundary unchanged: compatible reuse of the previously emptied incidence by x forces every y original initially in that subtree to have crossed the adjacent edge before or upon the checkpoint. It still does not derive the checkpoint, a native launch, precommit access, or an available consumer.
