#!/usr/bin/env python3
"""Canonical v2 snapshot capture and read-only verification for RPI tasks."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys
import unicodedata

API_VERSION = 2
MAX_JSON = 4 * 1024 * 1024
MAX_FILES = 10000
MAX_FILE = 256 * 1024 * 1024
HEX = re.compile(r"[0-9a-f]{64}\Z")
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}\Z")
RESERVED = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?\Z", re.I)


class Invalid(ValueError):
    pass


class Unavailable(OSError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def path_for(root, value):
    require(isinstance(value, str) and value and unicodedata.normalize("NFC", value) == value, "invalid path")
    require("\\" not in value and not PurePosixPath(value).is_absolute() and not PureWindowsPath(value).drive, "unsafe path")
    parts = value.split("/")
    require(all(part and part not in {".", ".."} and not part.endswith((" ", ".")) and not RESERVED.fullmatch(part) and not any(ord(c) < 32 or ord(c) == 127 or 0xD800 <= ord(c) <= 0xDFFF for c in part) for part in parts), "unsafe path component")
    current = root
    for part in parts:
        current = current / part
        require(not current.is_symlink(), "symlink path")
    require(current.resolve().is_relative_to(root), "path escapes root")
    return current


def read_limited(path):
    with path.open("rb") as stream:
        data = stream.read(MAX_JSON + 1)
    if len(data) > MAX_JSON:
        raise Unavailable("JSON size limit exceeded")
    return data


def hash_file(path):
    h = hashlib.sha256()
    total = 0
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(65536)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_FILE:
                raise Unavailable("file size limit exceeded")
            h.update(chunk)
    return h.hexdigest()


def canonical(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")


def validate_manifest(project, obj, verify_files=True):
    require(isinstance(obj, dict) and set(obj) == {"schema_version", "kind", "files"} and type(obj["schema_version"]) is int and obj["schema_version"] == 2 and obj["kind"] in {"review", "inputs"} and isinstance(obj["files"], list), "invalid v2 manifest")
    if len(obj["files"]) > MAX_FILES:
        raise Unavailable("manifest entry limit exceeded")
    names = []
    for entry in obj["files"]:
        keys = {"path", "status", "sha256"} | ({"preexisting"} if obj["kind"] == "review" else set())
        require(isinstance(entry, dict) and set(entry) == keys, "invalid manifest entry")
        if obj["kind"] == "review":
            require(type(entry["preexisting"]) is bool and entry["status"] in {"added", "modified", "deleted", "untracked"}, "invalid review entry")
        else:
            require(entry["status"] in {"present", "absent"}, "invalid input entry")
        path = path_for(project, entry["path"])
        names.append(entry["path"])
        absent = entry["status"] in {"deleted", "absent"}
        require(entry["sha256"] is None if absent else isinstance(entry["sha256"], str) and HEX.fullmatch(entry["sha256"]), "invalid file digest")
        if verify_files:
            if absent:
                require(not path.exists(), "absent file present")
            else:
                if not path.is_file():
                    raise Unavailable("manifest file unavailable")
                require(hash_file(path) == entry["sha256"], "stale manifest file")
    require(names == sorted(set(names)) and len({n.casefold() for n in names}) == len(names), "duplicate, colliding or unsorted paths")
    return obj


def load_manifest(project, path, expected, verify_files=True):
    raw = read_limited(path)
    require(isinstance(expected, str) and HEX.fullmatch(expected) and hashlib.sha256(raw).hexdigest() == expected, "manifest digest mismatch")
    try:
        obj = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise Invalid("malformed manifest") from exc
    require(canonical(obj) == raw, "noncanonical manifest")
    return validate_manifest(project, obj, verify_files)


def roots(project, task):
    require(project.is_absolute() and task.is_absolute(), "absolute roots required")
    project = project.resolve(strict=True)
    task_abs = task.absolute()
    require(task_abs.parent.name == "tasks" and task_abs.parent.parent.name == ".rpi" and task_abs.parent.parent.parent == project and ID.fullmatch(task_abs.name) and not RESERVED.fullmatch(task_abs.name), "invalid task root")
    require(not task_abs.is_symlink() and task_abs.resolve(strict=True) == task_abs and task_abs.is_dir(), "unsafe task root")
    return project, task_abs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("capture", "verify"):
        p = sub.add_parser(action)
        p.add_argument("--project-root", required=True, type=Path)
        p.add_argument("--task-root", required=True, type=Path)
        if action == "capture":
            p.add_argument("--kind", choices=("review", "inputs"), required=True)
            p.add_argument("--scope", required=True)
            p.add_argument("--output", required=True)
        else:
            p.add_argument("--manifest", required=True)
            p.add_argument("--digest", required=True)
    args = parser.parse_args()
    try:
        project, task = roots(args.project_root, args.task_root)
        if args.action == "verify":
            load_manifest(project, path_for(task, args.manifest), args.digest)
            print("Verified listed bytes and canonical manifest")
            return 0
        scope = json.loads(read_limited(path_for(task, args.scope)))
        require(isinstance(scope, list), "invalid scope")
        if len(scope) > MAX_FILES:
            raise Unavailable("scope entry limit exceeded")
        entries = []
        for item in scope:
            keys = {"path", "status"} | ({"preexisting"} if args.kind == "review" else set())
            require(isinstance(item, dict) and set(item) == keys, "invalid scope entry")
            path = path_for(project, item["path"])
            absent = item["status"] in {"absent", "deleted"}
            if not absent and not path.is_file():
                raise Unavailable("scope file unavailable")
            entries.append(dict(item, sha256=None if absent else hash_file(path)))
        obj = {"schema_version": 2, "kind": args.kind, "files": sorted(entries, key=lambda x: x["path"])}
        validate_manifest(project, obj)
        raw = canonical(obj)
        if len(raw) > MAX_JSON:
            raise Unavailable("manifest size limit exceeded")
        output = path_for(task, args.output)
        created_output = False
        try:
            with output.open("xb") as stream:
                created_output = True
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            value = hashlib.sha256(raw).hexdigest()
            load_manifest(project, output, value)
            print(args.output, value)
            return 0
        except (Invalid, Unavailable, OSError, ValueError, TypeError, UnicodeError, RecursionError) as exc:
            if created_output:
                print(f"Snapshot output may be incomplete; reconcile or remove {args.output!r} before retrying.", file=sys.stderr)
            raise exc
    except (Invalid, Unavailable, OSError, ValueError, TypeError, UnicodeError, RecursionError) as exc:
        print("Snapshot unavailable or invalid:", exc, file=sys.stderr)
        return 2 if isinstance(exc, Unavailable) else 1


if __name__ == "__main__":
    sys.exit(main())
