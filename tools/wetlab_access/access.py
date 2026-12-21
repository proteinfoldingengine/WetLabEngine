#!/usr/bin/env python3
"""Trace a single bot's WetLabEngine-only commands. No global Git configuration."""
import argparse
import collections
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import threading
import uuid

KINDS = {"clone", "checkout", "switch", "fetch", "init", "pull", "restore", "worktree"}
ROOT = pathlib.Path(os.environ.get("WLE_LEDGER", "/workspace/.wetlab-access-v1"))
def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def append(path, record):
    fd = os.open(path, os.O_WRONLY|os.O_APPEND|os.O_CREAT|os.O_NOFOLLOW, 0o600)
    try:
        os.write(fd, (json.dumps(record, separators=(",",":"))+"\n").encode())
    finally:
        os.close(fd)

def trace(path, cmd):
    # Trace2 goes only to an inherited pipe, never to a file.
    read_fd, write_fd = os.pipe()
    if write_fd > 9:
        raise RuntimeError("Git Trace2 needs a free descriptor from 3 to 9")
    stats = collections.Counter()
    def read_trace():
        commands = {}
        with os.fdopen(read_fd,"rb") as stream:
            for line in stream:
                try:
                    e = json.loads(line)
                    sid = e["sid"]
                    if e["event"]=="cmd_name":
                        stats["seen"]+=1
                        name=e["name"]
                        if name=="fetch" and "clone" in e.get("hierarchy","").split("/"):
                            name="clone-fetch"
                        if name in KINDS or name=="clone-fetch":
                            commands[sid]=(e["time"][:19]+"Z",name)
                    elif e["event"]=="exit" and sid in commands:
                        stamp,name=commands.pop(sid)
                        append(path,[stamp,name,"ok" if e.get("code")==0 else "failed"])
                except (ValueError,KeyError,TypeError):
                    stats["invalid"]+=1
        for stamp,name in commands.values():
            append(path,[stamp,name,"incomplete"])
    def monitor():
        try:
            read_trace()
        except Exception:
            stats["invalid"]+=1
    if not cmd:
        raise SystemExit("Pass a command after --")
    thread=threading.Thread(target=monitor,daemon=True)
    thread.start()
    env = dict(os.environ,GIT_TRACE2_EVENT=str(write_fd))
    try:
        code=subprocess.run(cmd,env=env,pass_fds=(write_fd,)).returncode
    except BaseException:
        stats["invalid"]+=1
        raise
    finally:
        os.close(write_fd)
        thread.join(timeout=5)
        if thread.is_alive() or stats["invalid"] or not stats["seen"]:
            append(path,[now(),"gap","incomplete"])
    return code

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["start","run","reuse","api","idle","gap","receipt"])
    parser.add_argument("token")
    parser.add_argument("command",nargs=argparse.REMAINDER)
    args = parser.parse_args()
    ROOT.mkdir(mode=0o700,parents=True,exist_ok=True)
    if ROOT.is_symlink() or ROOT.stat().st_uid!=os.getuid() or ROOT.stat().st_mode & 0o077:
        raise SystemExit("Use a private ledger directory")
    if args.action=="start":
        if args.token not in {"genesis","c3","followup","manual","grok","test"}:
            raise SystemExit("Unknown task type")
        key = args.token+"-"+uuid.uuid4().hex
        append(ROOT/key,[now(),"start","ok"])
        print(key)
        return
    key = args.token
    if not re.fullmatch(r"(genesis|c3|followup|manual|grok|test)-[a-f0-9]{32}",key):
        raise SystemExit("Invalid task token")
    path = ROOT/key
    if not path.is_file() or path.is_symlink():
        raise SystemExit("Missing local start record")
    if args.action=="run":
        cmd = args.command
        return trace(path,cmd[1:] if cmd[:1]==["--"] else cmd)
    if args.action=="receipt":
        records = [json.loads(line) for line in path.read_text().splitlines()]
        if len(records)==1: raise SystemExit("Record activity, idle status or a coverage gap first")
        result = ["WLE1",key]
        for stamp,kind,status in records:
            result.append(stamp+"="+kind+("" if status=="ok" else "-"+status))
        print(" ".join(result))
        return
    append(path,[now(),args.action,"incomplete" if args.action=="gap" else "ok"])

if __name__=="__main__":
    raise SystemExit(main())
