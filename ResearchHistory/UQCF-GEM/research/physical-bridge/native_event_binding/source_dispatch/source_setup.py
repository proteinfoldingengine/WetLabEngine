"""Materialize exact original Git objects for unmodified inherited checks.

Only the commit, ancestor tree objects and two blobs read by the original
binding are materialized. Every object is checked against its original SHA.
This is a sparse read-only source fixture, not a checkout of the whole archive.
"""
from contextlib import contextmanager
from pathlib import Path
import hashlib
import importlib
import json
import os
import subprocess
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent
CURRENT_BASE = Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")


def object_bytes(kind, body):
    return kind.encode() + b" " + str(len(body)).encode() + b"\0" + body


@contextmanager
def original_modules():
    bundle = json.loads((ROOT / "git_source_bundle.json").read_text())
    inventory = json.loads((ROOT / "inventory.json").read_text())
    checked = []
    with tempfile.TemporaryDirectory(prefix="genesis-native-source-") as tmp:
        repo = Path(tmp)
        subprocess.run(["git", "init", "-q", str(repo)], check=True, capture_output=True)

        def write_object(kind, body, expected):
            data = object_bytes(kind, body)
            actual = hashlib.sha1(data).hexdigest()
            assert actual == expected, (kind, expected, actual)
            path = repo / ".git" / "objects" / actual[:2] / actual[2:]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(zlib.compress(data))
            checked.append({"kind": kind, "git_sha": actual, "bytes": len(body)})

        commit = bundle["commit"]
        raw_commit = (ROOT / "parent_commit.raw").read_bytes()
        write_object("commit", raw_commit, commit["sha"])
        for tree in bundle["trees"]:
            data = b""
            for item in tree["tree"]:
                mode = "40000" if item["mode"] == "040000" else item["mode"]
                data += mode.encode() + b" " + item["path"].encode() + b"\0" + bytes.fromhex(item["sha"])
            write_object("tree", data, tree["sha"])
        for item in bundle["files"]:
            data = item["content"].encode()
            write_object("blob", data, item["sha"])
            path = repo / item["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        for item in inventory["files"]:
            data = (ROOT / item["local"]).read_bytes()
            assert hashlib.sha1(object_bytes("blob", data)).hexdigest() == item["git_blob"]
            assert hashlib.sha256(data).hexdigest() == item["sha256"]
            path = repo / item["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        # The following are the same Git object reads performed by the original
        # binding and verifier; no subprocess interception or cache override.
        for item in bundle["files"]:
            actual = subprocess.check_output(
                ["git", "-C", str(repo), "show", commit["sha"] + ":" + item["path"]]
            )
            assert actual == item["content"].encode()
        old_cwd = Path.cwd()
        modules = ("model", "mechanisms", "universe", "verifier", "inherited_binding")
        prior = {name: sys.modules.pop(name, None) for name in modules}
        sys.path.insert(0, str(repo / CURRENT_BASE))
        try:
            os.chdir(repo)
            loaded = tuple(importlib.import_module(name) for name in modules)
            yield loaded, checked
        finally:
            os.chdir(old_cwd)
            sys.path.pop(0)
            for name in modules:
                sys.modules.pop(name, None)
                if prior[name] is not None:
                    sys.modules[name] = prior[name]
