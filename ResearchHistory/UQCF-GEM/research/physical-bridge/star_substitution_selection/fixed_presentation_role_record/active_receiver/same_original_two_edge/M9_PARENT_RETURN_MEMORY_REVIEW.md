# Independent review: M9 local memory after parent support returns

Gemini 3.1 Pro Preview returned **ACCEPTED**, with no missing assumptions or counterexamples, for the bounded software claim at science commit `f92ba33f3c571eae27f599f9be2ceb7bab5ea1b3`. Workflow `5920748b7ab56512b9cd77a88fc5580fd111ae64`; [run 47596101192, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47596101192). Jobs: review 145913312355 success; audit 145913532097 success.

Verified both downloaded archive digests, the complete nine-member review archive against the publication manifest, science/workflow/run/attempt, requested and returned model, prompt/request equality and raw response:
- m9-parent-return-memory-review, artifact 15965245443: `sha256:daddc720f74f7a60a1bd6d1eccd953ff40e8309d01089a59257336a7c01611eb`
- m9-parent-return-memory-publication, artifact 15964907537: `sha256:74b6ee61c378b06ec5353f05154e5a1dfb7d31ca6cab381ab62282825ba51ef7`
- Prompt SHA-256: `857e14189d087a5d100dcfe4f99700f0f5707dd401bd962bc4756ef794d6258a`
- Raw response SHA-256: `ff409cfbe8e89006d09e225905a1457825bdf162979a6c8034143a8fea88b7a6`

The accepted contrast is an actual inherited write/no-write after a **local coarse support** returns. More precisely than shorthand in the raw review, the minimum of the candidate spare set is 0 in both arms, but the inactive arm never evaluates or selects a spare. After the second matched local withdrawal the two nested local states already agree; after the third the initial leaf values agree as well, but the parent support is then smaller. The original code has no derivation of the parent plans, source provenance, or a physical event here. This does not prove memory after restoration of all memberships.
