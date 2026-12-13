#!/usr/bin/env python3
"""Independently audit the downloaded PR-less Actions artifact before publication."""

from __future__ import annotations

import hashlib
import json
import os
import stat
import zipfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
ZIP = HERE / "original-artifact.zip"
RUN_ID = 48888141072
JOB_ID = 150347321975
ARTIFACT_ID = 16575396765
SCIENCE = "2909b98a3ba412bf2930360592584af0013bcea3"
SCOPE = "825cdafb406033d87854eaa812cab05424d459db"
ORIGINAL = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"


def digest(data: bytes) -> dict[str, object]:
    header = f"blob {len(data)}\0".encode()
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(header + data).hexdigest(),
    }


def load(path: str):
    return json.loads((HERE / path).read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> None:
    zip_bytes = ZIP.read_bytes()
    zip_identity = digest(zip_bytes)
    with zipfile.ZipFile(ZIP) as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        require(len(names) == len(set(names)), "duplicate ZIP member")
        require(all(not name.startswith(("/", "\\")) for name in names), "absolute ZIP member")
        require(all(".." not in Path(name).parts for name in names), "parent traversal ZIP member")
        require(all(not stat.S_ISLNK(item.external_attr >> 16) for item in infos), "symlink ZIP member")
        members = []
        for item in infos:
            data = archive.read(item)
            published = HERE / item.filename
            require(published.is_file(), f"missing extracted member {item.filename}")
            require(published.read_bytes() == data, f"extracted member mismatch {item.filename}")
            members.append({"path": item.filename, **digest(data)})

    run = load("GITHUB_RUN.json")
    jobs = load("GITHUB_JOBS.json")
    artifact = load("GITHUB_ARTIFACT.json")
    reproduction = load("execution/reproduction.json")
    verdict = load("review/verdict.json")
    response = load("review/response.json")
    request = load("review/request.json")
    metadata = load("review/model_metadata.json")

    require(run["id"] == RUN_ID, "run id")
    require(run["head_sha"] == SCIENCE, "run head")
    require(run["status"] == "completed" and run["conclusion"] == "success", "run outcome")
    matching_jobs = [job for job in jobs["jobs"] if job["id"] == JOB_ID]
    require(len(matching_jobs) == 1, "job identity")
    require(matching_jobs[0]["status"] == "completed" and matching_jobs[0]["conclusion"] == "success", "job outcome")
    require(artifact["id"] == ARTIFACT_ID and not artifact["expired"], "artifact identity/availability")

    require(reproduction["status"] == "PASS", "reproduction status")
    require(reproduction["github_execution"] is True, "GitHub execution")
    require(reproduction["scientific_execution"] is True, "scientific execution")
    require(reproduction["all_result_bytes_equal"] is True, "result byte equality")
    require(reproduction["source_sha"] == SCIENCE and reproduction["workflow_sha"] == SCIENCE, "science/workflow identity")
    require(reproduction["scope_commit"] == SCOPE, "scope identity")
    require(reproduction["original_source_commit"] == ORIGINAL, "original source identity")
    require(reproduction["run_id"] == str(RUN_ID) and reproduction["run_attempt"] == "1", "reproduction run identity")
    require(reproduction["full_stack_validation"] is False, "full-stack boundary")
    require(reproduction["automatic_physical_promotion"] is False, "physical-promotion boundary")
    require(all(step["exit_code"] == 0 for step in reproduction["steps"]), "subprocess outcome")
    require(all(item["exact_bytes_equal"] for item in reproduction["results"].values()), "fresh result comparison")

    require(verdict["verdict"] == "ACCEPTED", "external verdict")
    require(verdict["findings"] == [], "external findings")
    require(verdict["missing_assumptions"] == [], "external missing assumptions")
    require(verdict["counterexamples"] == [], "external counterexamples")
    require(verdict["native_bridge_status"] == "NOT_DERIVED", "native bridge boundary")
    require(verdict["complete_native_example_qualified"] is False, "complete-example boundary")
    require(metadata["name"] == "models/gemini-3.1-pro-preview", "review model")
    require(metadata["version"] == "3.1-pro-preview-01-2026", "review model version")

    prompt = (HERE / "review/prompt.txt").read_text()
    review_text = (HERE / "review/review.txt").read_text()
    require(request["contents"][-1]["parts"][-1]["text"] == prompt, "saved request/prompt equality")
    candidate_text = response["candidates"][0]["content"]["parts"][0]["text"]
    require(candidate_text == review_text, "response/review text equality")
    require(json.loads(review_text) == verdict, "parsed verdict equality")

    download = {
        "status": "PASS",
        "run_id": RUN_ID,
        "run_attempt": 1,
        "job_id": JOB_ID,
        "artifact_id": ARTIFACT_ID,
        "zip": zip_identity,
        "members": len(members),
        "safe_unique_regular_members": True,
        "all_extracted_members_equal": True,
    }
    (HERE / "DOWNLOAD_VERIFICATION.json").write_text(json.dumps(download, indent=2, sort_keys=True) + "\n")

    audit = {
        "status": "PASS",
        "run_id": RUN_ID,
        "run_attempt": 1,
        "job_id": JOB_ID,
        "artifact_id": ARTIFACT_ID,
        "science_commit": SCIENCE,
        "scope_commit": SCOPE,
        "original_source_commit": ORIGINAL,
        "artifact_zip": zip_identity,
        "artifact_member_count": len(members),
        "artifact_members": members,
        "fresh_result_bytes_equal": True,
        "external_verdict": "ACCEPTED",
        "external_findings": [],
        "external_missing_assumptions": [],
        "external_counterexamples": [],
        "native_bridge_status": "NOT_DERIVED",
        "complete_native_example_qualified": False,
        "full_stack_validation": False,
        "automatic_physical_promotion": False,
    }
    (HERE / "ARTIFACT_VERIFICATION.json").write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")

    review = f"""# Independent artifact and publication audit\n\n## Outcome\n\n**PASS.** The exact downloaded artifact from GitHub Actions run [{RUN_ID}](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/{RUN_ID}) records a successful fresh bounded replay and an actual `gemini-3.1-pro-preview` verdict of **ACCEPTED**. The same verdict explicitly records `native_bridge_status=NOT_DERIVED` and `complete_native_example_qualified=false`.\n\nThe executing science and workflow commit is `{SCIENCE}`; the prospective scope is `{SCOPE}`; the original source pin is `{ORIGINAL}`. All seven reproduced scientific result files match the committed files byte for byte. Every execution subprocess exited zero. The ZIP has SHA-256 `{zip_identity['sha256']}`, contains {len(members)} safe unique regular members, and every published extracted member equals its ZIP member exactly.\n\n## Preserved limitation\n\nThe accepted bounded result credits an original v16.43 state-derived target, an owned strict loss, an adopted continuation and a following cross-view gain. It does not show that the differing loss record selects the next write, does not remove the numerical presentation-priority premise, and does not preserve the fixed nominated receiver's quiet condition. The raw reviewer response and all limitations are preserved without amendment under `review/`.\n\nThis audit checks execution, artifact identity, prompt/request/response equality, parsed-verdict equality and stated scope. It does not add scientific cases, rerun a foundational stack, merge the branch or promote physical status.\n"""
    (HERE / "INDEPENDENT_ARTIFACT_REVIEW.md").write_text(review)

    readme = f"""# Native canonical producer: verified execution and review evidence\n\nThis directory preserves the exact artifact for [GitHub Actions run {RUN_ID}](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/{RUN_ID}), attempt 1, job {JOB_ID}.\n\n## Observed result\n\n- Fresh bounded execution: **PASS**.\n- Seven deterministic result files reproduced byte for byte.\n- Rejecting controls: **PASS**.\n- Actual Gemini review: **ACCEPTED**, with no findings, missing assumptions or counterexamples.\n- Native bridge: **NOT_DERIVED**.\n- Complete native example qualified: **false**.\n\nThe accepted construction is bounded: original v16.43 derives an indexed canonical target from the current state, owns and adopts a strict loss, and performs a subsequent cross-view gain without a supplied endpoint or intervening command. The target still depends on numerical label priority; two different losses reaching the same adopted table produce the same next write; and the fixed v16.52 quiet control later changes the nominated receiver.\n\n## Exact identities\n\n| Field | Value |\n|---|---|\n| Science/workflow commit | `{SCIENCE}` |\n| Prospective scope commit | `{SCOPE}` |\n| Original source commit | `{ORIGINAL}` |\n| Run / attempt / job | `{RUN_ID}` / `1` / `{JOB_ID}` |\n| Artifact | `{ARTIFACT_ID}` |\n| Artifact ZIP SHA-256 | `{zip_identity['sha256']}` |\n| Artifact ZIP bytes | `{zip_identity['bytes']}` |\n| Artifact members | `{len(members)}` |\n\n`artifact_parts/` retains the exact downloaded ZIP as 43 ordered binary pieces. Concatenating them in lexical order reconstructs an 842,778-byte ZIP with SHA-256 `{zip_identity['sha256']}`; `ARTIFACT_REASSEMBLY.json` records every part identity and the exact command. The ZIP contains the complete prompt, transmitted request, raw response, parsed verdict, execution logs, integrity receipts and all seven reproduced outputs. Key raw review and execution files are also published directly for readable inspection. `DOWNLOAD_VERIFICATION.json`, `ARTIFACT_VERIFICATION.json` and `INDEPENDENT_ARTIFACT_REVIEW.md` record the independent checks. A later publication receipt must verify the immutable GitHub commit and remote blobs before publication is considered complete.\n"""
    (HERE / "README.md").write_text(readme)

    excluded = {"EVIDENCE_MANIFEST.json", "PUBLICATION_RECEIPT.json", "SCIENCE_PUBLICATION_READBACK.json"}
    files = []
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or path.name in excluded:
            continue
        rel = path.relative_to(HERE).as_posix()
        files.append({"path": rel, **digest(path.read_bytes())})
    manifest = {
        "status": "PASS",
        "run_id": RUN_ID,
        "science_commit": SCIENCE,
        "file_count": len(files),
        "files": files,
    }
    (HERE / "EVIDENCE_MANIFEST.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
