#!/usr/bin/env python3
"""Build the manifest for the connector-sized immutable evidence publication."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PARTS = HERE / "artifact_parts"
EXPECTED_ZIP_SHA256 = "026d79d3a98ca4ce317527a518291db808155b35e8c6374823e6e03c765cad69"


def identity(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode()
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(header + data).hexdigest(),
    }


def main() -> None:
    parts = sorted(PARTS.glob("original-artifact.zip.part-*"))
    if len(parts) != 43:
        raise ValueError("unexpected artifact part count")
    combined = b"".join(path.read_bytes() for path in parts)
    if hashlib.sha256(combined).hexdigest() != EXPECTED_ZIP_SHA256:
        raise ValueError("reassembled artifact identity")
    if combined != (HERE / "original-artifact.zip").read_bytes():
        raise ValueError("reassembled artifact bytes")

    part_records = [
        {"path": path.relative_to(HERE).as_posix(), **identity(path)} for path in parts
    ]
    reassembly = {
        "status": "PASS",
        "algorithm": "concatenate parts in listed order without separators",
        "command": "cat artifact_parts/original-artifact.zip.part-* > original-artifact.zip",
        "artifact_bytes": len(combined),
        "artifact_sha256": EXPECTED_ZIP_SHA256,
        "part_count": len(parts),
        "parts": part_records,
    }
    (HERE / "ARTIFACT_REASSEMBLY.json").write_text(
        json.dumps(reassembly, indent=2, sort_keys=True) + "\n"
    )

    selected = [
        "ARTIFACT_REASSEMBLY.json",
        "ARTIFACT_VERIFICATION.json",
        "AUDIT.py",
        "DOWNLOAD_VERIFICATION.json",
        "GITHUB_ARTIFACT.json",
        "GITHUB_JOBS.json",
        "GITHUB_RUN.json",
        "INDEPENDENT_ARTIFACT_REVIEW.md",
        "PREPARE_PUBLICATION.py",
        "README.md",
        "execution/reproduction.json",
        "review/manifest.json",
        "review/model_metadata.json",
        "review/response.json",
        "review/review.txt",
        "review/verdict.json",
        "scope-fetch.log",
        "source-fetch.log",
    ] + [record["path"] for record in part_records]
    records = []
    for rel in selected:
        path = HERE / rel
        if not path.is_file():
            raise ValueError(f"missing selected publication file {rel}")
        records.append({"path": rel, **identity(path)})
    publication = {
        "status": "PASS",
        "science_commit": "2909b98a3ba412bf2930360592584af0013bcea3",
        "run_id": 48888141072,
        "published_file_count_excluding_manifest_and_receipts": len(records),
        "files": records,
        "artifact_reconstructible": True,
        "artifact_sha256": EXPECTED_ZIP_SHA256,
    }
    (HERE / "PUBLICATION_MANIFEST.json").write_text(
        json.dumps(publication, indent=2, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    main()
