import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validate_task", ROOT / "scripts" / "validate_task.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ControlsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name).resolve()
        self.task = self.project / ".rpi" / "tasks" / "example"
        self.task.mkdir(parents=True)
        for name in ("request.md", "research.md"):
            (self.task / name).write_text("synthetic", encoding="utf-8")
        self.state = {"schema_version": 1, "task_id": "example", "state": "NEW", "updated_at": "2026-01-01T00:00:00Z", "request_ref": "request.md", "baseline": {"revision": None, "scope_ref": "research.md"}, "plan": {"revision": 0, "path": "plan.md", "sha256": None}, "plan_approval": None, "delivery_approval": None, "current_phase": None, "correction_rounds": 0, "attempts": {}, "review_snapshot": None, "last_transition": None, "resume_state": None, "blocker": None, "next_action": "test"}
        self.save()

    def save(self):
        (self.task / "state.json").write_text(json.dumps(self.state), encoding="utf-8")

    def test_blocked_transition_and_no_state_write(self):
        before = (self.task / "state.json").read_bytes()
        validator.validate(self.project, "example", "BLOCKED", [])
        self.assertEqual(before, (self.task / "state.json").read_bytes())
        validator.validate(self.project, "example", "RESEARCH", [])

    def test_unsafe_id_path_and_correction_budget(self):
        with self.assertRaises(validator.Invalid):
            validator.validate(self.project, "../example", "BLOCKED", [])
        self.state["request_ref"] = "../outside"
        self.save()
        with self.assertRaises(validator.Invalid):
            validator.validate(self.project, "example", "BLOCKED", [])
        self.state["request_ref"] = "request.md"
        self.state["correction_rounds"] = 3
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "correction budget"):
            validator.validate(self.project, "example", "BLOCKED", [])

    def test_future_plan_path_is_checked_without_digest(self):
        # A future artifact need not exist, but its path must already be safe.
        self.state["plan"]["path"] = "future/plan.md"
        self.save()
        validator.validate(self.project, "example", "RESEARCH", [])
        validator.validate(self.project, "example", "BLOCKED", [])
        for source, target in (("NEW", "RESEARCH"), ("NEW", "BLOCKED"), ("RESEARCH", "PLAN")):
            for path in ("../outside", "/absolute/plan.md", "C:/outside/plan.md", "future/CON/file.md"):
                with self.subTest(source=source, target=target, path=path):
                    self.state["state"] = source
                    self.state["plan"]["path"] = path
                    self.save()
                    with self.assertRaises(validator.Invalid):
                        validator.validate(self.project, "example", target, [])

    def test_malformed_timestamp_is_denied(self):
        self.state["updated_at"] = "yesterday"
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "timestamp"):
            validator.validate(self.project, "example", "BLOCKED", [])

    def test_stale_plan_and_missing_approval(self):
        self.state["state"] = "AWAITING_PLAN_APPROVAL"
        (self.task / "plan-r1.md").write_text("plan", encoding="utf-8")
        self.state["plan"] = {"revision": 1, "path": "plan-r1.md", "sha256": "0" * 64}
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "stale plan"):
            validator.validate(self.project, "example", "IMPLEMENT", [])
        self.state["plan"]["sha256"] = hashlib.sha256(b"plan").hexdigest()
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "approval"):
            validator.validate(self.project, "example", "IMPLEMENT", [])

    def test_snapshot_change_denied(self):
        (self.project / "source.txt").write_text("one", encoding="utf-8")
        manifest = {"schema_version": 1, "files": [{"path": "source.txt", "status": "modified", "sha256": hashlib.sha256(b"one").hexdigest(), "preexisting": False}]}
        data = json.dumps(manifest).encode()
        (self.task / "snapshot.json").write_bytes(data)
        snapshot = {"baseline_revision": "base", "manifest_path": "snapshot.json", "digest": hashlib.sha256(data).hexdigest()}
        validator.check_snapshot(self.project, self.task, snapshot)
        (self.project / "source.txt").write_text("two", encoding="utf-8")
        with self.assertRaisesRegex(validator.Invalid, "stale snapshot"):
            validator.check_snapshot(self.project, self.task, snapshot)

    def test_rule_omission_and_wrong_path_are_denied(self):
        package = self.project / "engineering"
        (package / "rules").mkdir(parents=True)
        (package / "manifest.yaml").write_text("version: 0.1.0\n", encoding="utf-8")
        (package / "rules" / "scope.md").write_text("---\nid: AGT-001\n---\n", encoding="utf-8")
        metadata = {"schema_version": 1, "task_id": "example", "phase": "PLAN", "status": "READY_FOR_APPROVAL", "package_version": "0.1.0", "profile": None, "expected_rules": ["AGT-001"], "read_rules": [{"id": "AGT-001", "path": "rules/scope.md", "obligation": "preserve scope"}], "exclusions": [], "missing_rules": [], "evidence": []}
        artifact = self.task / "plan.md"
        def write():
            artifact.write_text("RPI metadata v1\n```json\n" + json.dumps(metadata) + "\n```\n", encoding="utf-8")
        write()
        validator.metadata(artifact, "example", package, {"AGT-001"})
        with self.assertRaisesRegex(validator.Invalid, "omitted"):
            validator.metadata(artifact, "example", package, {"AGT-001", "ENG-001"})
        metadata["read_rules"][0]["id"] = "ENG-001"
        write()
        with self.assertRaisesRegex(validator.Invalid, "mismatch"):
            validator.metadata(artifact, "example", package, {"AGT-001"})

    def test_hook_exact_deny_and_sanitized_post(self):
        env = dict(os.environ, RPI_HOOK_PROJECT_ROOT=str(self.project), RPI_HOOK_TASK_ID="example")
        def run(event):
            return subprocess.run([sys.executable, str(ROOT / "scripts" / "rpi_hook.py")], input=json.dumps(event), text=True, capture_output=True, env=env, check=True)
        pre = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "git push"}, "cwd": str(self.project)}
        self.assertEqual(json.loads(run(pre).stdout)["hookSpecificOutput"]["permissionDecision"], "deny")
        pre["tool_input"]["command"] = "echo RPI_HOOK_DENY_TEST"
        self.assertEqual(json.loads(run(pre).stdout)["hookSpecificOutput"]["permissionDecision"], "deny")
        pre["tool_input"]["command"] = "git push origin main"
        self.assertEqual(run(pre).stdout, "")
        post = copy.deepcopy(pre)
        post["hook_event_name"] = "PostToolUse"
        post["tool_input"]["command"] = "sensitive-payload"
        run(post)
        log = (self.task / "hook-events.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("sensitive-payload", log)
        self.assertIsNone(json.loads(log)["model"])

    def test_hook_invalid_events_and_isolation(self):
        env = dict(os.environ, RPI_HOOK_PROJECT_ROOT=str(self.project), RPI_HOOK_TASK_ID="example")
        script = str(ROOT / "scripts" / "rpi_hook.py")
        event = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "git push"}, "cwd": str(self.project)}
        def run(data, **kwargs):
            return subprocess.run([sys.executable, script], input=data, text=True, capture_output=True, env=kwargs.get("env", env))
        for data in ("{bad secret", json.dumps([]), json.dumps({**event, "hook_event_name": "Unknown"}), json.dumps({**event, "tool_input": []}), json.dumps({**event, "cwd": str(self.project.parent)}), " " * (1024 * 1024 + 1)):
            result = run(data)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("secret", result.stderr)
        for task_id in ("../example", "con", "missing"):
            result = run(json.dumps(event), env={**env, "RPI_HOOK_TASK_ID": task_id})
            self.assertEqual(result.stdout, "")
        self.assertFalse((self.task / "hook-events.jsonl").exists())

    def test_hook_post_failure_is_sanitized(self):
        env = dict(os.environ, RPI_HOOK_PROJECT_ROOT=str(self.project), RPI_HOOK_TASK_ID="example")
        (self.task / "hook-events.jsonl").mkdir()
        event = {"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": {"command": "private-value"}, "cwd": str(self.project)}
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "rpi_hook.py")], input=json.dumps(event), text=True, capture_output=True, env=env)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertNotIn("private-value", result.stderr)

    def test_hook_registration_from_nested_git_directory(self):
        subprocess.run(["git", "init", "-q", str(self.project)], check=True, capture_output=True)
        scripts = self.project / "scripts"
        scripts.mkdir()
        shutil.copyfile(ROOT / "scripts" / "rpi_hook.py", scripts / "rpi_hook.py")
        nested = self.project / "nested"
        nested.mkdir()
        env = dict(os.environ, RPI_HOOK_PROJECT_ROOT=str(self.project), RPI_HOOK_TASK_ID="example")
        definitions = json.loads((ROOT / ".codex" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        event = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "echo RPI_HOOK_DENY_TEST"}, "cwd": str(nested)}
        for kind in ("PreToolUse", "PostToolUse"):
            event["hook_event_name"] = kind
            command = definitions[kind][0]["hooks"][0]["command"]
            result = subprocess.run(command, shell=True, cwd=nested, env=env, input=json.dumps(event), text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            if kind == "PreToolUse":
                self.assertEqual(json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"], "deny")
            else:
                self.assertEqual(result.stdout, "")
                self.assertTrue((self.task / "hook-events.jsonl").is_file())

    def prepare_gates(self):
        package = self.project / "engineering"
        shutil.copytree(ROOT / "engineering" / "rules", package / "rules")
        shutil.copyfile(ROOT / "engineering" / "manifest.yaml", package / "manifest.yaml")
        rules = {}
        for path in (package / "rules").rglob("*.md"):
            match = re.search(r"(?m)^id: (\S+)", path.read_text(encoding="utf-8"))
            if match:
                rules[match.group(1)] = path.relative_to(package).as_posix()
        def write_phase(name, phase, status, gate):
            if phase in {"IMPLEMENT", "REVIEW"}:
                gate = dict(gate, plan_revision=1, plan_digest=hashlib.sha256((self.task / "plan-r1.md").read_bytes()).hexdigest())
            expected = sorted(validator.BASE_RULES | ({"AGT-005"} if phase == "REVIEW" else set()))
            data = {"schema_version": 1, "task_id": "example", "phase": phase, "status": status, "package_version": "0.1.0", "profile": None, "expected_rules": expected, "read_rules": [{"id": x, "path": rules[x], "obligation": "reported"} for x in expected], "exclusions": [], "missing_rules": [], "evidence": [], "gate_evidence": gate}
            (self.task / name).write_text("RPI metadata v1\n```json\n" + json.dumps(data) + "\n```\n", encoding="utf-8")
            return data
        self.write_phase = write_phase
        write_phase("plan-r1.md", "PLAN", "READY_FOR_APPROVAL", {"schema_version": 1, "required_checks": ["unit"]})
        (self.task / "check.md").write_text("synthetic PASS", encoding="utf-8")
        (self.task / "approval.md").write_text("synthetic approval, not authorization", encoding="utf-8")
        write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [{"id": "unit", "status": "PASS", "evidence_ref": "check.md"}]})
        (self.project / "source.txt").write_text("one", encoding="utf-8")
        manifest = {"schema_version": 1, "files": [{"path": "source.txt", "status": "modified", "sha256": hashlib.sha256(b"one").hexdigest(), "preexisting": False}]}
        raw = json.dumps(manifest).encode()
        (self.task / "snapshot.json").write_bytes(raw)
        snap = hashlib.sha256(raw).hexdigest()
        self.state["review_snapshot"] = {"baseline_revision": "base", "manifest_path": "snapshot.json", "digest": snap}
        self.state["baseline"]["revision"] = "base"
        write_phase("review.md", "REVIEW", "APPROVE", {"schema_version": 1, "review": {"reviewer_id": "reviewer", "reviewer_thread": "thread-r", "implementer_thread": "thread-i", "snapshot_digest": snap}})
        plan_hash = hashlib.sha256((self.task / "plan-r1.md").read_bytes()).hexdigest()
        self.state["plan"] = {"revision": 1, "path": "plan-r1.md", "sha256": plan_hash}
        self.state["plan_approval"] = {"plan_revision": 1, "digest": plan_hash, "approved_by": "synthetic", "scope": "fixture", "timestamp": "2026-01-01T00:00:00Z", "evidence_ref": "approval.md"}
        self.state["delivery_approval"] = {"plan_revision": None, "digest": snap, "approved_by": "synthetic", "scope": "fixture", "timestamp": "2026-01-01T00:00:00Z", "evidence_ref": "approval.md"}

    def test_positive_gates_and_review_binding(self):
        self.prepare_gates()
        for source, target, artifact in [("PLAN", "AWAITING_PLAN_APPROVAL", "plan-r1.md"), ("AWAITING_PLAN_APPROVAL", "IMPLEMENT", "plan-r1.md"), ("IMPLEMENT", "REVIEW", "execution.md"), ("REVIEW", "AWAITING_DELIVERY_APPROVAL", "review.md"), ("AWAITING_DELIVERY_APPROVAL", "COMPLETE", "review.md")]:
            self.state["state"] = source
            self.save()
            validator.validate(self.project, "example", target, [], artifact, True, "execution.md")
        gate = {"schema_version": 1, "review": {"reviewer_id": "reviewer", "reviewer_thread": "same", "implementer_thread": "same", "snapshot_digest": self.state["review_snapshot"]["digest"]}}
        self.write_phase("review.md", "REVIEW", "APPROVE", gate)
        with self.assertRaisesRegex(validator.Invalid, "not independent"):
            validator.validate(self.project, "example", "COMPLETE", [], "review.md", True, "execution.md")

    def test_failed_missing_and_legacy_evidence_block(self):
        self.prepare_gates()
        self.state["state"] = "IMPLEMENT"
        self.save()
        for status in ("FAIL", "BLOCKED", "NOT_RUN"):
            self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [{"id": "unit", "status": status, "evidence_ref": "check.md"}]})
            with self.assertRaisesRegex(validator.Invalid, "did not pass"):
                validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)
        self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": []})
        with self.assertRaisesRegex(validator.Invalid, "missing required check"):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)
        with self.assertRaises(validator.Unavailable):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", False)
        plan = self.task / "plan-r1.md"
        text = plan.read_text(encoding="utf-8").replace('"gate_evidence": {"schema_version": 1, "required_checks": ["unit"]}', '"legacy": true')
        plan.write_text(text, encoding="utf-8")
        self.state["plan"]["sha256"] = hashlib.sha256(plan.read_bytes()).hexdigest()
        self.state["plan_approval"]["digest"] = self.state["plan"]["sha256"]
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "gate evidence"):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)

    def test_correction_requires_persisted_budget(self):
        self.prepare_gates()
        self.state["state"] = "REVIEW"
        gate = {"schema_version": 1, "confirmed_findings": ["F1"], "review": {"reviewer_id": "reviewer", "reviewer_thread": "thread-r", "implementer_thread": "thread-i", "snapshot_digest": self.state["review_snapshot"]["digest"]}}
        self.write_phase("review.md", "REVIEW", "CHANGES_REQUIRED", gate)
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "reconciliation"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        self.state["correction_rounds"] = 1
        self.state["attempts"] = {"1:F1": 1}
        self.state["correction_history"] = self.history("F1", [{"mode": "autonomous", "outcome": "PENDING", "review_round": 1, "evidence_ref": "check.md"}])
        self.save()
        validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        self.state["correction_rounds"] = 3
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "budget"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")

    def history(self, item_id, dispatches):
        plan = self.state["plan"]
        return {"schema_version": 1, "reconciliation_ref": "check.md", "items": [{"plan_revision": plan["revision"], "plan_path": plan["path"], "plan_digest": plan["sha256"], "id": item_id, "initial_evidence_ref": "check.md", "dispatches": dispatches}]}

    def test_correction_history_budget_and_recovery(self):
        self.prepare_gates()
        self.state["state"] = "BLOCKED"
        self.state["resume_state"] = "IMPLEMENT"
        self.state["blocker"] = "exhausted"
        self.state["correction_rounds"] = 2
        autonomous = lambda outcome, n: {"mode": "autonomous", "outcome": outcome, "review_round": n, "evidence_ref": "check.md"}
        self.state["correction_history"] = self.history("F1", [])
        self.state["correction_rounds"] = 0
        validator.correction_history(self.task, self.state, self.state["plan"])
        dispatches = self.state["correction_history"]["items"][0]["dispatches"]
        dispatches.extend([autonomous("FAIL", 1), autonomous("FAIL", 2)])
        self.state["correction_rounds"] = 2
        validator.correction_history(self.task, self.state, self.state["plan"])
        dispatches.append(autonomous("PENDING", None))
        with self.assertRaisesRegex(validator.Invalid, "exhausted"):
            validator.correction_history(self.task, self.state, self.state["plan"])
        dispatches.pop()
        auth = {"task_id": "example", "plan_revision": 1, "plan_digest": self.state["plan"]["sha256"], "id": "F1", "approved_by": "synthetic", "scope": "one dispatch", "timestamp": "2026-01-01T00:00:00Z", "evidence_ref": "approval.md"}
        dispatches.append({"mode": "owner", "outcome": "PENDING", "review_round": None, "evidence_ref": "check.md", "authorization": auth})
        before = json.dumps(self.state)
        validator.correction_history(self.task, self.state, self.state["plan"])
        self.assertEqual(before, json.dumps(self.state))
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "manual reconciliation"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        dispatches[-1]["outcome"] = "FAIL"
        dispatches.append(copy.deepcopy(dispatches[-1]))
        with self.assertRaisesRegex(validator.Invalid, "reused"):
            validator.correction_history(self.task, self.state, self.state["plan"])
        dispatches.pop()
        auth["id"] = "other"
        with self.assertRaisesRegex(validator.Invalid, "mismatch"):
            validator.correction_history(self.task, self.state, self.state["plan"])

    def test_recovery_transition_and_cross_finding_limits(self):
        self.prepare_gates()
        self.state["state"] = "REVIEW"
        self.state["correction_rounds"] = 2
        self.state["attempts"] = {"1:F1": 2}
        review = {"reviewer_id": "reviewer", "reviewer_thread": "r", "implementer_thread": "i", "snapshot_digest": self.state["review_snapshot"]["digest"]}
        self.write_phase("review.md", "REVIEW", "CHANGES_REQUIRED", {"schema_version": 1, "confirmed_findings": ["F1"], "review": review})
        auto = lambda outcome, n: {"mode": "autonomous", "outcome": outcome, "review_round": n, "evidence_ref": "check.md"}
        self.state["correction_history"] = self.history("F1", [auto("FAIL", 1), auto("FAIL", 2)])
        ds = self.state["correction_history"]["items"][0]["dispatches"]
        auth = {"task_id": "example", "plan_revision": 1, "plan_digest": self.state["plan"]["sha256"], "id": "F1", "approved_by": "synthetic", "scope": "one dispatch", "timestamp": "2026-01-01T00:00:00Z", "evidence_ref": "approval.md"}
        ds.append({"mode": "owner", "outcome": "PENDING", "review_round": None, "evidence_ref": "check.md", "authorization": auth})
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "owner recovery"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        other = self.history("F2", [auto("PENDING", 1)])["items"][0]
        self.state["correction_history"]["items"].append(other)
        with self.assertRaises(validator.Invalid):
            validator.correction_history(self.task, self.state, self.state["plan"])
        ds[-1]["outcome"] = "FAIL"
        with self.assertRaisesRegex(validator.Invalid, "duplicate review round"):
            validator.correction_history(self.task, self.state, self.state["plan"])
        other["dispatches"][0]["review_round"] = None
        ds[-1]["outcome"] = "UNKNOWN"
        with self.assertRaisesRegex(validator.Invalid, "unresolved"):
            validator.correction_history(self.task, self.state, self.state["plan"])

    def test_legacy_rounds_cannot_be_omitted_from_reconciliation(self):
        self.prepare_gates()
        self.state["state"] = "REVIEW"
        self.state["correction_rounds"] = 2
        self.state["attempts"] = {"1:old": 2}
        self.state["correction_history"] = self.history("F1", [{"mode": "autonomous", "outcome": "PENDING", "review_round": 1, "evidence_ref": "check.md"}])
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "rounds require reconciliation"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")

    def test_unresolved_outcome_blocks_advancement(self):
        self.prepare_gates()
        self.state["correction_rounds"] = 1
        self.state["attempts"] = {"1:F1": 1}
        self.state["correction_history"] = self.history("F1", [{"mode": "autonomous", "outcome": "UNKNOWN", "review_round": 1, "evidence_ref": "check.md"}])
        for state, target, artifact in (("IMPLEMENT", "REVIEW", "execution.md"), ("REVIEW", "AWAITING_DELIVERY_APPROVAL", "review.md")):
            self.state["state"] = state
            self.save()
            with self.assertRaisesRegex(validator.Unavailable, "unresolved correction"):
                validator.validate(self.project, "example", target, [], artifact, True, "execution.md")

    def test_unresolved_dispatch_and_legacy_history(self):
        self.prepare_gates()
        self.state["attempts"] = {"1:unit": 1}  # May be an initial check; no inference.
        self.state["correction_history"] = self.history("unit", [])
        self.state["correction_history"].pop("reconciliation_ref")
        with self.assertRaises(validator.Invalid):
            validator.correction_history(self.task, self.state, self.state["plan"])
        self.state["correction_history"]["reconciliation_ref"] = "check.md"
        ds = self.state["correction_history"]["items"][0]["dispatches"]
        ds.extend([{"mode": "autonomous", "outcome": "UNKNOWN", "review_round": None, "evidence_ref": "check.md"}, {"mode": "autonomous", "outcome": "PENDING", "review_round": None, "evidence_ref": "check.md"}])
        with self.assertRaisesRegex(validator.Invalid, "unresolved"):
            validator.correction_history(self.task, self.state, self.state["plan"])

    def test_inconsistent_plan_and_snapshot_bindings(self):
        self.prepare_gates()
        self.state["state"] = "AWAITING_DELIVERY_APPROVAL"
        self.save()
        gate = {"schema_version": 1, "review": {"reviewer_id": "reviewer", "reviewer_thread": "r", "implementer_thread": "i", "snapshot_digest": "0" * 64}}
        self.write_phase("review.md", "REVIEW", "APPROVE", gate)
        with self.assertRaisesRegex(validator.Invalid, "review snapshot mismatch"):
            validator.validate(self.project, "example", "COMPLETE", [], "review.md", True, "execution.md")
        self.state["state"] = "IMPLEMENT"
        self.save()
        execution = self.task / "execution.md"
        content = execution.read_text(encoding="utf-8").replace(self.state["plan"]["sha256"], "0" * 64)
        execution.write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(validator.Invalid, "plan binding mismatch"):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)

    def test_cli_exit_codes(self):
        self.prepare_gates()
        self.state["state"] = "IMPLEMENT"
        self.save()
        base = [sys.executable, "-B", str(ROOT / "scripts" / "validate_task.py"), "--project-root", str(self.project), "--task-id", "example", "--transition", "REVIEW", "--phase-artifact", "execution.md"]
        self.assertEqual(subprocess.run(base, capture_output=True).returncode, 2)
        self.assertEqual(subprocess.run(base + ["--rules-resolved"], capture_output=True).returncode, 0)
        (self.project / "source.txt").write_text("changed", encoding="utf-8")
        self.assertEqual(subprocess.run(base + ["--rules-resolved"], capture_output=True).returncode, 1)

    def test_state_schema_rejects_missing_fields_wrong_identity_and_types(self):
        baseline = copy.deepcopy(self.state)
        for change in (lambda s: s.pop("next_action"),
                       lambda s: s.update(schema_version=True),
                       lambda s: s.update(task_id="other"),
                       lambda s: s.update(attempts={"1:F1": True}),
                       lambda s: s.update(last_transition={"from": "NEW", "to": "PLAN", "evidence_ref": "request.md"})):
            with self.subTest(change=change):
                self.state = copy.deepcopy(baseline)
                change(self.state)
                self.save()
                with self.assertRaises(validator.Invalid):
                    validator.validate(self.project, "example", "BLOCKED", [])

    def test_snapshot_manifest_rejects_duplicate_and_unsafe_entries(self):
        (self.project / "source.txt").write_text("one", encoding="utf-8")
        entry = {"path": "source.txt", "status": "modified", "sha256": hashlib.sha256(b"one").hexdigest(), "preexisting": False}
        manifest_path = self.task / "snapshot.json"
        for entries in ([entry, entry], [dict(entry, path="../outside")], [dict(entry, preexisting="false")]):
            with self.subTest(entries=entries):
                raw = json.dumps({"schema_version": 1, "files": entries}).encode()
                manifest_path.write_bytes(raw)
                snapshot = {"baseline_revision": "base", "manifest_path": "snapshot.json", "digest": hashlib.sha256(raw).hexdigest()}
                with self.assertRaises(validator.Invalid):
                    validator.check_snapshot(self.project, self.task, snapshot)

    def test_snapshot_deleted_file_must_be_absent(self):
        source = self.project / "source.txt"
        source.write_text("one", encoding="utf-8")
        entry = {"path": "source.txt", "status": "deleted", "sha256": None, "preexisting": False}
        raw = json.dumps({"schema_version": 1, "files": [entry]}).encode()
        (self.task / "snapshot.json").write_bytes(raw)
        snapshot = {"baseline_revision": "base", "manifest_path": "snapshot.json", "digest": hashlib.sha256(raw).hexdigest()}
        with self.assertRaisesRegex(validator.Invalid, "deleted file present"):
            validator.check_snapshot(self.project, self.task, snapshot)
        source.unlink()
        validator.check_snapshot(self.project, self.task, snapshot)

    def test_duplicate_check_and_missing_evidence_are_rejected(self):
        self.prepare_gates()
        self.state["state"] = "IMPLEMENT"
        self.save()
        check = {"id": "unit", "status": "PASS", "evidence_ref": "check.md"}
        self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [check, check]})
        with self.assertRaisesRegex(validator.Invalid, "duplicate"):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)
        check["evidence_ref"] = "missing.md"
        self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [check]})
        with self.assertRaises(validator.Unavailable):
            validator.validate(self.project, "example", "REVIEW", [], "execution.md", True)

    def test_mismatched_approval_revision_is_denied(self):
        self.prepare_gates()
        self.state["state"] = "AWAITING_PLAN_APPROVAL"
        self.state["plan_approval"]["plan_revision"] = 2
        self.save()
        with self.assertRaisesRegex(validator.Invalid, "approval"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "plan-r1.md", True)

    def test_blocked_resume_and_repeated_increment_are_unavailable(self):
        self.prepare_gates()
        self.state.update(state="BLOCKED", resume_state="IMPLEMENT", blocker="requires reconciliation")
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "manual reconciliation"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "execution.md", True)
        self.state.update(state="IMPLEMENT", resume_state=None, blocker=None)
        self.save()
        with self.assertRaisesRegex(validator.Unavailable, "manual reconciliation"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "execution.md", True)

    def test_immutable_plan_sidecar_is_digest_bound(self):
        self.prepare_gates()
        plan = self.task / "plan-r1.md"
        original = plan.read_bytes()
        metadata = validator.metadata(plan, "example", self.project / "engineering", validator.BASE_RULES)
        metadata["artifact_path"] = "plan-r1.md"
        metadata["artifact_sha256"] = self.state["plan"]["sha256"]
        sidecar = self.task / "plan-r1-evidence.md"
        def write():
            sidecar.write_text("RPI metadata v1\n```json\n" + json.dumps(metadata) + "\n```\n", encoding="utf-8")
        write()
        self.state["state"] = "AWAITING_PLAN_APPROVAL"
        self.save()
        validator.validate(self.project, "example", "IMPLEMENT", [], "plan-r1-evidence.md", True, plan_evidence="plan-r1-evidence.md")
        self.assertEqual(plan.read_bytes(), original)
        metadata["artifact_sha256"] = "0" * 64
        write()
        with self.assertRaisesRegex(validator.Invalid, "sidecar binding"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "plan-r1-evidence.md", True, plan_evidence="plan-r1-evidence.md")


if __name__ == "__main__":
    unittest.main()
