#!/usr/bin/env python3
"""Optional, fail-open Codex guard and sanitized post-tool observation."""
import json
import os
from pathlib import Path
import re
import sys
from datetime import datetime, timezone

MAX_INPUT = 1024 * 1024
TASK_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}\Z")
RESERVED = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])\Z", re.I)


def task_directory():
    task_id = os.environ.get("RPI_HOOK_TASK_ID", "")
    root_value = os.environ.get("RPI_HOOK_PROJECT_ROOT", "")
    if not TASK_ID.fullmatch(task_id) or RESERVED.fullmatch(task_id) or not root_value or not Path(root_value).is_absolute():
        return None
    root = Path(root_value).resolve(strict=True)
    task_path = root / ".rpi" / "tasks" / task_id
    task = task_path.resolve(strict=True)
    state = task / "state.json"
    if task != task_path or not task.is_relative_to(root) or state.is_symlink() or not state.is_file():
        return None
    return root, task, task_id


def pre_tool_use(event):
    if event["tool_input"].get("command") in ("git push", "echo RPI_HOOK_DENY_TEST"):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "Opted-in RPI guard blocked a covered command; use the normal human authorization workflow."}}))


def post_tool_use(task, task_id):
    record = {"schema_version": 1, "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"), "task_id": task_id, "event": "hook_post_tool", "phase": None, "attempt": None, "status": "observed", "agent_role": "unknown", "model": None, "reasoning_effort": None, "evidence_ref": None, "unknown_reason": "runtime did not supply verified role or model"}
    log = task / "hook-events.jsonl"
    if log.is_symlink():
        raise OSError("unsafe log")
    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(log, flags, 0o600)
    try:
        if os.fstat(fd).st_nlink != 1:
            raise OSError("unsafe log")
        with os.fdopen(fd, "a", encoding="utf-8") as stream:
            fd = -1
            stream.write(json.dumps(record, separators=(",", ":")) + "\n")
    finally:
        if fd != -1:
            os.close(fd)


def main():
    context = task_directory()
    if context is None:
        return 0
    root, task, task_id = context
    raw = sys.stdin.read(MAX_INPUT + 1)
    if len(raw) > MAX_INPUT:
        raise ValueError("input too large")
    event = json.loads(raw)
    if not isinstance(event, dict) or event.get("hook_event_name") not in ("PreToolUse", "PostToolUse") or event.get("tool_name") != "Bash" or not isinstance(event.get("tool_input"), dict) or not isinstance(event.get("cwd"), str):
        raise ValueError("invalid event")
    if not Path(event["cwd"]).is_absolute():
        raise ValueError("invalid cwd")
    cwd = Path(event["cwd"]).resolve(strict=True)
    if not cwd.is_relative_to(root):
        raise ValueError("event outside project")
    if event["hook_event_name"] == "PreToolUse":
        pre_tool_use(event)
    else:
        post_tool_use(task, task_id)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, UnicodeError, RecursionError):
        print("RPI hook failed; operation may continue and observation may be missing.", file=sys.stderr)
        sys.exit(1)
