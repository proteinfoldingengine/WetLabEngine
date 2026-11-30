# Immutable readback

The accepted matched-trim publication was read back from immutable Git objects
after Actions run 46524278842 and after durable receipt publication.

Receipt commit `c562ff07bc71377f57d5096e3df0150632472584`:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `ACCEPTANCE.md` | 4,030 | `1f6ed18c1aede4cb302d0a945a4951d095d6e274a536c5659779bf6c8f089c8e` |
| `EVIDENCE_MANIFEST.json` | 1,462 | `94ff29757d1e9ca441c59623a318ff21f08431b1651e9f22f6f024231ea13e58` |
| `verdict.json` | 1,988 | `d6c86fde058a039c25534e7fe2534b94cb233c0235ec0501b99dfecbdc37b42f` |
| `identity.json` | 416 | `623bbc5528ff261f7a82db6de9ac7ed29725d314e8e899701e9d9af0d9c87bf2` |
| `replay.json` | 1,023 | `72aa3223d4874a0ae3995295af9a818d564c7724ed13e233423dbb6764f0619d` |

Frozen scientific commit `e708a113ded4e853b860564010c0484171ff693a`:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `MATCHED_TRIM_FAMILY_FREEZE.md` | 4,855 | `1b521b1c54fc3376a3ef40d64362779233acbaa2a543ef699bc5e945d260f14e` |
| `MATCHED_TRIM_CHECKER_DEVELOPMENT.md` | 1,832 | `545b60323cb3e3c10cb16ee51ea3c377c930fc68daac16ea9d6e791018b57525` |
| `MATCHED_TRIM_FAMILY_THEOREM.md` | 3,660 | `2593b23bed0c04748734ba8105e7cb3e7627db45189b5ea52e57b93b99fd844d` |
| `matched_trim_producer.py` | 4,265 | `f78e36463e525b233b829de99e4bcef3c7e93ac7a22d7eac4152804800f540d2` |
| `matched_trim_checker.py` | 10,738 | `275d6b5c4aeed99d7623ad3fba47333c9ade14f58771463bdcc6ae6bb056ba86` |

Executed workflow commit `af8d110a29bb48076b31d3f2a86598a7a5c64367`:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `.github/workflows/uqcf-matched-trim-family.yml` | 3,490 | `e63bee4bc208614013ceb51cf41a43aab12f4a9fb5611ecd1053cde2e1185c44` |
| `.github/scripts/uqcf_matched_trim_family.py` | 10,124 | `1bd35f50ac0714914e9c72b2545a5ae4c5319737b8bf2fd060553da2a379c9d1` |

All twelve immutable reads succeeded and matched the executed or published
objects. The raw Actions artifacts remain bound by the three digests in
`EVIDENCE_MANIFEST.json`; the three complete decoded job logs are preserved in
this directory. This readback does not enlarge the theorem's bounded scope or
change `native_bridge_status: NOT_DERIVED`.
