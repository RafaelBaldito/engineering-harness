#!/usr/bin/env python3
"""Read-only, fail-closed checks for the RPI v1 task contract."""
import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path, PurePosixPath, PureWindowsPath


STATES = {"NEW", "RESEARCH", "PLAN", "AWAITING_PLAN_APPROVAL", "IMPLEMENT", "REVIEW", "AWAITING_DELIVERY_APPROVAL", "COMPLETE", "BLOCKED"}
NEXT = {"NEW": {"RESEARCH", "BLOCKED"}, "RESEARCH": {"PLAN", "BLOCKED"}, "PLAN": {"AWAITING_PLAN_APPROVAL", "BLOCKED"}, "AWAITING_PLAN_APPROVAL": {"IMPLEMENT", "PLAN", "BLOCKED"}, "IMPLEMENT": {"IMPLEMENT", "REVIEW", "BLOCKED"}, "REVIEW": {"IMPLEMENT", "AWAITING_DELIVERY_APPROVAL", "BLOCKED"}, "AWAITING_DELIVERY_APPROVAL": {"COMPLETE", "BLOCKED"}}
HEX = re.compile(r"[0-9a-f]{64}\Z")
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}\Z")
RESERVED = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?\Z", re.I)
BASE_RULES = {f"ENG-{n:03}" for n in range(1, 7)} | {f"AGT-{n:03}" for n in range(1, 5)}


class Invalid(Exception):
    pass


class Unavailable(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def safe_path(root, value, must_exist=True):
    require(isinstance(value, str) and value and "\\" not in value, "invalid relative path")
    parts = PurePosixPath(value).parts
    require(not PurePosixPath(value).is_absolute() and not PureWindowsPath(value).is_absolute() and not PureWindowsPath(value).drive and all(p not in {".", ".."} and not RESERVED.fullmatch(p.rstrip(" .")) and not p.endswith((" ", ".")) for p in parts), "unsafe path")
    candidate = root.joinpath(*parts).resolve()
    require(candidate.is_relative_to(root), "path escapes root")
    if must_exist and not candidate.is_file():
        raise Unavailable("referenced file unavailable")
    return candidate


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        return False
    try:
        return datetime.fromisoformat(value[:-1] + "+00:00").utcoffset().total_seconds() == 0
    except ValueError:
        return False


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise Unavailable("unreadable JSON") from exc


def metadata(path, task_id, package_root, required):
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"RPI metadata v1\s*```json\s*\n(.*?)\n```", text, re.S)
    require(len(blocks) == 1, "missing or duplicate phase metadata")
    try:
        data = json.loads(blocks[0])
    except json.JSONDecodeError as exc:
        raise Unavailable("malformed phase metadata") from exc
    require(isinstance(data, dict) and type(data.get("schema_version")) is int and data.get("schema_version") == 1 and data.get("task_id") == task_id, "invalid phase metadata identity")
    for name in ("phase", "status", "package_version"):
        require(isinstance(data.get(name), str) and data[name], "invalid metadata " + name)
    manifest = safe_path(package_root, "manifest.yaml").read_text(encoding="utf-8")
    version = re.search(r"(?m)^version:\s*['\"]?([^\s'\"]+)", manifest)
    require(version is not None and data["package_version"] == version.group(1), "package version mismatch")
    require(data.get("profile") is None or isinstance(data["profile"], str), "invalid profile")
    for name in ("expected_rules", "read_rules", "exclusions", "missing_rules", "evidence"):
        require(isinstance(data.get(name), list), "invalid metadata " + name)
    expected = data["expected_rules"]
    require(all(isinstance(x, str) for x in expected) and len(set(expected)) == len(expected), "invalid expected rules")
    require(required <= set(expected), "expected mandatory rules omitted")
    read = {}
    for entry in data["read_rules"]:
        require(isinstance(entry, dict) and all(isinstance(entry.get(k), str) and entry[k] for k in ("id", "path", "obligation")), "invalid read rule")
        require(entry["id"] not in read, "duplicate read rule")
        rule_path = safe_path(package_root, entry["path"])
        require(re.search(r"(?m)^id:\s*" + re.escape(entry["id"]) + r"\s*$", rule_path.read_text(encoding="utf-8")) is not None, "rule ID/path mismatch")
        read[entry["id"]] = entry["path"]
    require(set(expected) <= read.keys() and not data["missing_rules"], "missing rule evidence")
    return data


def check_snapshot(project, task, snapshot):
    require(isinstance(snapshot, dict) and isinstance(snapshot.get("baseline_revision"), str), "invalid snapshot")
    manifest_path = safe_path(task, snapshot.get("manifest_path"))
    require(HEX.fullmatch(str(snapshot.get("digest"))) and digest(manifest_path) == snapshot["digest"], "stale manifest")
    manifest = read_json(manifest_path)
    require(isinstance(manifest, dict) and type(manifest.get("schema_version")) is int and manifest.get("schema_version") == 1 and isinstance(manifest.get("files"), list), "invalid manifest")
    names = []
    for entry in manifest["files"]:
        require(isinstance(entry, dict) and set(entry) == {"path", "status", "sha256", "preexisting"} and type(entry["preexisting"]) is bool, "invalid manifest entry")
        require(entry["status"] in {"added", "modified", "deleted", "untracked"}, "invalid file status")
        path = safe_path(project, entry["path"], must_exist=False)
        names.append(entry["path"])
        if entry["status"] == "deleted":
            require(entry["sha256"] is None and not path.exists(), "deleted file present")
        else:
            require(isinstance(entry["sha256"], str) and HEX.fullmatch(entry["sha256"]) and path.is_file() and digest(path) == entry["sha256"], "stale snapshot file")
    require(names == sorted(set(names)), "manifest paths not unique and sorted")


def approval(task, value, revision, expected):
    require(isinstance(value, dict) and value.get("plan_revision") == revision and value.get("digest") == expected, "missing or mismatched approval")
    for key in ("approved_by", "scope", "timestamp", "evidence_ref"):
        require(isinstance(value.get(key), str) and value[key], "invalid approval record")
    require(utc(value["timestamp"]), "invalid approval timestamp")
    safe_path(task, value["evidence_ref"])


def gate_data(data):
    gate = data.get("gate_evidence")
    if gate is None:
        raise Unavailable("versioned gate evidence unavailable")
    require(isinstance(gate, dict) and type(gate.get("schema_version")) is int and gate["schema_version"] == 1, "invalid gate evidence version")
    return gate


def required_checks(plan_data):
    checks = gate_data(plan_data).get("required_checks")
    require(isinstance(checks, list) and checks and all(isinstance(x, str) and x for x in checks) and len(set(checks)) == len(checks), "invalid required checks")
    return set(checks)


def check_results(task, data, required):
    checks = gate_data(data).get("checks")
    require(isinstance(checks, list), "invalid check results")
    found = {}
    for check in checks:
        require(isinstance(check, dict) and set(check) == {"id", "status", "evidence_ref"}, "invalid check result")
        require(isinstance(check["id"], str) and check["id"] and check["id"] not in found, "duplicate or invalid check ID")
        require(check["status"] in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}, "invalid check status")
        safe_path(task, check["evidence_ref"])
        found[check["id"]] = check["status"]
    require(required <= found.keys(), "missing required check")
    require(all(found[key] == "PASS" for key in required), "required check did not pass")


def check_review(data, snapshot):
    review = gate_data(data).get("review")
    require(isinstance(review, dict) and set(review) == {"reviewer_id", "reviewer_thread", "implementer_thread", "snapshot_digest"}, "invalid review identity")
    require(all(isinstance(review[key], str) and review[key] for key in review), "missing review identity")
    require(review["reviewer_thread"] != review["implementer_thread"], "review thread is not independent")
    require(review["snapshot_digest"] == snapshot["digest"], "review snapshot mismatch")


def check_plan_binding(data, plan):
    gate = gate_data(data)
    require(type(gate.get("plan_revision")) is int and gate["plan_revision"] == plan["revision"] and gate.get("plan_digest") == plan["sha256"], "phase plan binding mismatch")


def correction_history(task, state, plan):
    """Validate reported accounting; evidence is not proof of owner authority."""
    history = state.get("correction_history")
    if history is None:
        return None
    require(isinstance(history, dict) and history.get("schema_version") == 1 and type(history.get("schema_version")) is int, "invalid correction history")
    require(isinstance(history.get("items"), list), "invalid correction items")
    if state["attempts"] or state["correction_rounds"]:
        safe_path(task, history.get("reconciliation_ref"))
    seen = set()
    rounds = set()
    auth_refs = set()
    unresolved = False
    for item in history["items"]:
        require(isinstance(item, dict), "invalid correction item")
        revision, item_id, plan_hash = item.get("plan_revision"), item.get("id"), item.get("plan_digest")
        require(type(revision) is int and revision > 0 and isinstance(item_id, str) and item_id and isinstance(plan_hash, str) and HEX.fullmatch(plan_hash), "invalid correction identity")
        require(digest(safe_path(task, item.get("plan_path"))) == plan_hash, "correction plan mismatch")
        if revision == plan["revision"]:
            require(plan_hash == plan["sha256"] and item["plan_path"] == plan["path"], "correction plan mismatch")
        require((revision, item_id) not in seen, "duplicate correction item")
        seen.add((revision, item_id))
        safe_path(task, item.get("initial_evidence_ref"))
        dispatches = item.get("dispatches")
        require(isinstance(dispatches, list), "invalid correction dispatches")
        failures = 0
        pending = False
        item_auth = False
        item_rounds = set()
        for dispatch in dispatches:
            require(isinstance(dispatch, dict) and not pending, "unresolved correction dispatch")
            mode, outcome = dispatch.get("mode"), dispatch.get("outcome")
            require(mode in {"autonomous", "owner"} and outcome in {"PENDING", "UNKNOWN", "FAIL", "PASS"}, "invalid correction dispatch")
            safe_path(task, dispatch.get("evidence_ref"))
            round_id = dispatch.get("review_round")
            require(round_id is None or (type(round_id) is int and round_id in (1, 2)), "invalid review round")
            if mode == "autonomous":
                require(failures < 2 and not item_auth, "autonomous correction budget exhausted")
                if round_id is not None:
                    require(round_id not in item_rounds, "duplicate review round")
                    item_rounds.add(round_id)
                    if revision == plan["revision"]:
                        require(round_id not in rounds, "duplicate review round")
                        rounds.add(round_id)
                if outcome == "FAIL":
                    failures += 1
            else:
                if failures < 2:
                    safe_path(task, dispatch.get("round_exhaustion_ref"))
                    require(revision != plan["revision"] or state["correction_rounds"] == 2, "owner recovery before exhaustion")
                auth = dispatch.get("authorization")
                require(isinstance(auth, dict) and auth.get("task_id") == state["task_id"] and auth.get("plan_revision") == revision and auth.get("plan_digest") == plan_hash and auth.get("id") == item_id, "recovery authorization mismatch")
                require(all(isinstance(auth.get(k), str) and auth[k] for k in ("approved_by", "scope", "evidence_ref")) and utc(auth.get("timestamp")), "invalid recovery authorization")
                safe_path(task, auth["evidence_ref"])
                require(auth["evidence_ref"] not in auth_refs, "reused recovery authorization")
                auth_refs.add(auth["evidence_ref"])
                item_auth = True
            pending = outcome in {"PENDING", "UNKNOWN"}
            if pending:
                require(not unresolved, "unresolved correction dispatch")
                unresolved = True
    if rounds != set(range(1, state["correction_rounds"] + 1)):
        raise Unavailable("review rounds require reconciliation")
    return history


def validate(project, task_id, target, extra_rules, artifact=None, rules_resolved=False, execution_artifact=None, finding_id=None, package_root=None, plan_evidence=None):
    require(ID.fullmatch(task_id) is not None and not RESERVED.fullmatch(task_id), "unsafe task ID")
    require(target in STATES, "unknown target state")
    project = project.resolve(strict=True)
    package = (package_root if package_root is not None else project / "engineering").resolve()
    task = project / ".rpi" / "tasks" / task_id
    require(task.resolve().is_relative_to(project) and task.resolve() == task.absolute(), "unsafe task root")
    task = task.resolve()
    state = read_json(safe_path(task, "state.json"))
    required = {"schema_version", "task_id", "state", "updated_at", "request_ref", "baseline", "plan", "plan_approval", "delivery_approval", "current_phase", "correction_rounds", "attempts", "review_snapshot", "last_transition", "resume_state", "blocker", "next_action"}
    require(isinstance(state, dict) and required <= state.keys() and type(state["schema_version"]) is int and state["schema_version"] == 1 and state["task_id"] == task_id and state["state"] in STATES, "invalid state schema or identity")
    for key in ("updated_at", "request_ref", "next_action"):
        require(isinstance(state[key], str) and state[key], "invalid state field")
    require(utc(state["updated_at"]), "invalid state timestamp")
    require(state["current_phase"] is None or isinstance(state["current_phase"], str), "invalid current phase")
    require(state["blocker"] is None or isinstance(state["blocker"], str), "invalid blocker")
    require(state["resume_state"] is None or state["resume_state"] in STATES, "invalid resume state")
    if state["state"] == "BLOCKED":
        require(state["resume_state"] is not None and bool(state["blocker"]), "blocked state lacks recovery evidence")
    if state["last_transition"] is not None:
        transition = state["last_transition"]
        require(isinstance(transition, dict) and transition.get("from") in STATES and transition.get("to") in STATES, "invalid last transition")
        require(transition["to"] == state["state"], "last transition does not match state")
        safe_path(task, transition.get("evidence_ref"))
    require(isinstance(state["baseline"], dict) and (state["baseline"].get("revision") is None or isinstance(state["baseline"].get("revision"), str)), "invalid baseline")
    safe_path(task, state["request_ref"])
    safe_path(task, state["baseline"].get("scope_ref"))
    require(type(state["correction_rounds"]) is int and 0 <= state["correction_rounds"] <= 2, "correction budget invalid")
    require(isinstance(state["attempts"], dict) and all(re.fullmatch(r"[0-9]+:.+", k) and type(v) is int and 0 <= v <= 2 for k, v in state["attempts"].items()), "attempt budget invalid")
    current = state["state"]
    allowed = {state["resume_state"]} if current == "BLOCKED" else NEXT.get(current, set())
    require(target in allowed, "transition not allowed")
    plan = state["plan"]
    require(isinstance(plan, dict) and type(plan.get("revision")) is int and plan["revision"] >= 0 and isinstance(plan.get("path"), str), "invalid plan")
    history = correction_history(task, state, plan)
    if history is not None and current != "BLOCKED" and target != "BLOCKED" and not (current == "REVIEW" and target == "IMPLEMENT"):
        if any(d["outcome"] in {"PENDING", "UNKNOWN"} for item in history["items"] for d in item["dispatches"]):
            raise Unavailable("unresolved correction dispatch requires reconciliation")
    safe_path(task, plan["path"], must_exist=False)
    if plan.get("sha256") is not None:
        require(isinstance(plan["sha256"], str) and HEX.fullmatch(plan["sha256"]) and digest(safe_path(task, plan["path"])) == plan["sha256"], "stale plan digest")
    if state["plan_approval"] is not None:
        require(plan.get("sha256") is not None, "approval without plan digest")
        approval(task, state["plan_approval"], plan["revision"], plan["sha256"])
    if target in {"IMPLEMENT", "REVIEW", "AWAITING_DELIVERY_APPROVAL", "COMPLETE"}:
        require(plan.get("sha256") is not None and plan["revision"] > 0, "plan digest unavailable")
        approval(task, state["plan_approval"], plan["revision"], plan["sha256"])
    if target in {"AWAITING_PLAN_APPROVAL", "IMPLEMENT", "REVIEW", "AWAITING_DELIVERY_APPROVAL", "COMPLETE"}:
        require(plan.get("sha256") is not None, "plan digest unavailable")
        plan_path = safe_path(task, plan["path"])
        plan_metadata_path = safe_path(task, plan_evidence) if plan_evidence else plan_path
        plan_data = metadata(plan_metadata_path, task_id, package, BASE_RULES)
        if plan_evidence:
            require(plan_data.get("artifact_path") == plan["path"] and plan_data.get("artifact_sha256") == plan["sha256"], "plan sidecar binding mismatch")
        require(plan_data["phase"] == "PLAN" and plan_data["status"] == "READY_FOR_APPROVAL", "plan not ready")
        checks = required_checks(plan_data)
    if state["review_snapshot"] is not None:
        check_snapshot(project, task, state["review_snapshot"])
        require(state["review_snapshot"]["baseline_revision"] == state["baseline"]["revision"], "snapshot baseline mismatch")
    if state["delivery_approval"] is not None:
        require(state["review_snapshot"] is not None, "delivery approval without snapshot")
        approval(task, state["delivery_approval"], None, state["review_snapshot"]["digest"])
    if target in {"REVIEW", "AWAITING_DELIVERY_APPROVAL", "COMPLETE"}:
        require(state["review_snapshot"] is not None, "missing review snapshot")
    if target == "COMPLETE":
        require(state["review_snapshot"] is not None, "missing review snapshot")
        approval(task, state["delivery_approval"], None, state["review_snapshot"]["digest"])
    if target == "BLOCKED":
        return
    if current == "BLOCKED" or (current == "IMPLEMENT" and target == "IMPLEMENT"):
        raise Unavailable("resume or repeated increment requires manual reconciliation")
    if current == "NEW" and target == "RESEARCH":
        return
    if not rules_resolved:
        raise Unavailable("independent rule selection not supplied")
    require(artifact is not None, "phase artifact required")
    phase = metadata(safe_path(task, artifact), task_id, package, BASE_RULES | set(extra_rules) | ({"AGT-005"} if current == "REVIEW" or target == "COMPLETE" else set()))
    expected_phase = {"RESEARCH": "RESEARCH", "PLAN": "PLAN", "AWAITING_PLAN_APPROVAL": "PLAN", "IMPLEMENT": "IMPLEMENT", "REVIEW": "REVIEW", "AWAITING_DELIVERY_APPROVAL": "REVIEW"}.get(current)
    require(phase["phase"] == expected_phase, "incorrect phase evidence")
    if current == "RESEARCH":
        require(phase["status"] == "READY", "research not ready")
    elif current in {"PLAN", "AWAITING_PLAN_APPROVAL"}:
        expected_plan_artifact = plan_evidence if plan_evidence else plan["path"]
        require(safe_path(task, artifact) == safe_path(task, expected_plan_artifact) and phase["status"] == "READY_FOR_APPROVAL", "plan evidence mismatch")
    elif current == "IMPLEMENT":
        require(phase["status"] == "IMPLEMENTED", "implementation not ready")
        check_plan_binding(phase, plan)
        check_results(task, phase, checks)
    elif current in {"REVIEW", "AWAITING_DELIVERY_APPROVAL"}:
        require(state["review_snapshot"] is not None, "review not ready")
        check_plan_binding(phase, plan)
        check_review(phase, state["review_snapshot"])
        if target == "IMPLEMENT":
            require(phase["status"] == "CHANGES_REQUIRED" and isinstance(finding_id, str) and finding_id, "confirmed finding required")
            findings = gate_data(phase).get("confirmed_findings")
            require(isinstance(findings, list) and finding_id in findings, "finding not confirmed")
            if history is None:
                raise Unavailable("correction history requires reconciliation")
            item = next((x for x in history["items"] if x["id"] == finding_id and x["plan_revision"] == plan["revision"]), None)
            require(item is not None and item["dispatches"] and item["dispatches"][-1]["outcome"] == "PENDING", "correction dispatch not persisted")
            if item["dispatches"][-1]["mode"] == "owner":
                raise Unavailable("owner recovery requires manual reconciliation")
            require(item["dispatches"][-1]["mode"] == "owner" or item["dispatches"][-1]["review_round"] is not None, "review round not persisted")
            require(1 <= state["correction_rounds"] <= 2, "correction round not persisted")
        else:
            require(phase["status"] == "APPROVE", "review not ready")
        if execution_artifact is None:
            raise Unavailable("implementation check evidence unavailable")
        execution = metadata(safe_path(task, execution_artifact), task_id, package, BASE_RULES)
        require(execution["phase"] == "IMPLEMENT" and execution["status"] == "IMPLEMENTED", "implementation not ready")
        check_plan_binding(execution, plan)
        check_results(task, execution, checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--transition", required=True)
    parser.add_argument("--expected-rule", action="append", default=[], help="independently resolved conditional rule ID; repeat as needed")
    parser.add_argument("--rules-resolved", action="store_true", help="caller independently selected the complete rules for the phase")
    parser.add_argument("--phase-artifact", help="task-relative artifact for the phase being exited")
    parser.add_argument("--execution-artifact", help="task-relative implementation evidence for delivery gates")
    parser.add_argument("--finding-id", help="confirmed finding whose correction was persisted before dispatch")
    parser.add_argument("--package-root", type=Path, help="declared engineering package root (default: project/engineering)")
    parser.add_argument("--plan-evidence", help="task-relative metadata sidecar bound to immutable plan bytes")
    args = parser.parse_args()
    try:
        validate(args.project_root, args.task_id, args.transition, args.expected_rule, args.phase_artifact, args.rules_resolved, args.execution_artifact, args.finding_id, args.package_root, args.plan_evidence)
    except Invalid as exc:
        print("DENIED:", exc)
        return 1
    except (Unavailable, OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
        print("UNAVAILABLE:", str(exc))
        return 2
    print("Structurally eligible from supplied evidence; authorization, rule-reading and review quality require independent human checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
