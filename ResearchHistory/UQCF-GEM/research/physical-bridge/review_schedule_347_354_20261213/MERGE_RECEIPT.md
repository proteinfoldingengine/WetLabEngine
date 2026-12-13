# Reviewed research integration: PRs 347–354

Date: 2026-12-13. Aaron approved integration into the dedicated research branch only. Branch: `research/genesis-integrated-347-354-20261213`. Start: `ded07ad5762380f2569c1958f8131f6e117520e8`. Final scientific merge: `d6e24f87f3d92f2944b91075d1e4e28130660512`.

## Review and replay receipt

- Frozen review workflow commit: [c1234257040b4b61b510bde500abbc1e36419d9e](https://github.com/proteinfoldingengine/WetLabEngine/commit/c1234257040b4b61b510bde500abbc1e36419d9e).
- [Actions run 49151567356](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/49151567356): both review and replay jobs completed successfully. Review job 151199401773 logged separate ACCEPTED verdicts for 347, 348, 349, 350, 351, 352, 353, 354. Replay job 151199402018 logged exit 0 for all nine author-audit executions, including both PR351 scripts. This was the pre-merge replay, not a second post-merge numerical run.
- Review request: 401231 bytes; SHA-256 `db84c62f8bce0a5030d7f317a1c798eb1275d3d86a7b3bf5271c9ab4fc8dd1b2`.
- GitHub Actions review artifact 16691932261, reported digest `sha256:b2def1bb1112f19826e27618f5b7cdb2ddd2537dd8fca452e64e861a0602d502`.
- GitHub Actions replay artifact 16691438114, reported digest `sha256:44fb52b1804407f6bc8160be76a8ff2de0d06317d6767ea899d3463b7bef52e5`.
- One review request for eight scoped verdicts, no additional Gemini call during integration. This receipt records GitHub-reported artifact identities/digests; raw ZIP archives remain in Actions storage and are not included in this commit.

## Post-merge exact tree audit

Read back each frozen head and actual merge commit via GitHub Git Data API. For every row, the merge has exactly two parents: the previous integration commit (or the starting base) and the corresponding reviewed head, in that order. Every entire Git tree matches the reviewed head exactly. GitHub PR readback confirmed all eight CLOSED and MERGED, non-draft, with this dedicated integration branch as base.

| PR | Reviewed head | Merge commit | Exact shared tree |
|---|---|---|---|
| #347 | `83fefb666a51faf4698cc8174ad300c2259317f5` | `3710e58210b6ae088e4cc23854b3fb8908b683b8` | `476f6ac391e8917d039ea070cf1dba904ffa600b` |
| #348 | `723cf0df4e45890e206925fec0a52c5abb59d8b7` | `76e5bbfad0bf22776639e2af4a3c06220530bfae` | `b7a64dcaa3f00bdd5f06515e8a7f3ed385244b2b` |
| #349 | `bbb9182c527fec7b2dbb207311c47d77253b11bf` | `6a9fbb023cf17fa4b838425d3b879187c6f46c5c` | `fad036072f442c9a0f99f54fef523d4c651a4581` |
| #350 | `6c527218173c588d7466836e184cfd758938d6d0` | `ecbe80f058ab7545511556efb701ccd30b25f012` | `faa154265d1d079e1f9efc4ea468c662039c61cd` |
| #351 | `dc1797b7c7c63dd827e3f05807366610e5f29e4d` | `4c2dbefd4da386dba5eb999716b664196f956bc4` | `68a9860fa16fa01d506c00e52d546119c7cb1043` |
| #352 | `321461201f52832ae28cd9390fe829be2d73bbd3` | `204ac22294a90f91c569c2c094648aad70f52088` | `431d9d003e134ba336b9f860c2944b2461c1d81b` |
| #353 | `e63b71d2bf5c5368a9d8eded5b81bdcd771c5690` | `6bfdc607f432599c46fae020b34930b5a8aa7edb` | `35c65833a1da5dae25c53d9d17b188a3a61d47cb` |
| #354 | `a7ba21025c6de10b4e628f7d3475c09b57780c1a` | `d6e24f87f3d92f2944b91075d1e4e28130660512` | `88266f82d3de8778419f08eb34524cbecdc3edb5` |

This verifies that no scientific file changed during merging. It is not an additional computational run or a new independent review. The review was scoped to the submitted evidence; bulk certificates were represented by hashes and compact results, with source replay performed separately. Neither the repository default branch nor authoritative Path-A was modified by this integration. No physical-law or milestone claim is promoted: native bridge remains NOT_DERIVED.
