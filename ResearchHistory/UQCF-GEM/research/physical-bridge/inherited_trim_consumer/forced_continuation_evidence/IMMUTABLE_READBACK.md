# Immutable readback receipt

Readback was performed against immutable commit
`7e4cf92ea93bfbf42ff4bcafe044f2d16ac417f4` after publication of the
forced-continuation evidence manifest.

## Result

- All 12 files frozen by `EVIDENCE_MANIFEST.json` were fetched at the
  immutable commit and matched the locally audited publication artifact
  byte-for-byte.
- `EVIDENCE_MANIFEST.json` matched its locally created source byte-for-byte.
- `FORCED_CONTINUATION_RECORD.md` fetched at scientific commit
  `aca704e6c15333b4c84e99149ebff359470f5ee2` matched byte-for-byte.
- The corrected workflow fetched at
  `893f1f95ae3167e50bff6bc125f202e8125a4b92` matched byte-for-byte.
- The preserved failed-run log fetched at
  `d997ac3a10b1f5f62bc3f58bb5673f19cd4096ab` matched the decoded Actions
  job log for job `142261794018` byte-for-byte.

## Independent hashes

- theorem SHA-256:
  `ef58d242ad0843469dafa527bae5c48aa1e858c1f80ccbbb42c09d6c4bac588a`
- corrected workflow SHA-256:
  `ec3d5b55e1d6bb236b86c0f7493dff492407fb54b62f229c9c746c8ceb99a076`
- evidence manifest SHA-256:
  `2acb9ecb524027a2c8e81c2978c4c9b0668ca628e7f75e3ab08028ebd9d0294c`

## Immutable object identities

- theorem blob: `3b41a11f963f6bc3f35fd6828e523d892ede7c68`
- corrected workflow blob: `450e9da9e5e0ada0c1957f204956f275651b0ffd`
- evidence manifest blob: `1e67ee29366630244b66974fee0728f70ce22484`
- preserved failed-run log blob:
  `bd8306ecc4b417952c70e1dd26c538b82bc250fc`

The immutable readback confirms the published verdict `ACCEPTED` and the
published native-bridge status `NOT_DERIVED`. It does not add receiver
ownership or access.
