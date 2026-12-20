import copy
import hashlib
import io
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
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validate_task", ROOT / "scripts" / "validate_task.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class SkillRoutingTest(unittest.TestCase):
    def test_skill_names_match_directories(self):
        names = ("rpi-discovery", "rpi-research", "rpi-plan", "rpi-implement", "rpi-review", "rpi-orchestrate", "rpi-retrospective")
        for name in names:
            with self.subTest(name=name):
                text = (ROOT / ".agents" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"---\nname: {name}\n"))
        for old in ("discovery", "research", "plan", "implement", "review"):
            self.assertFalse((ROOT / ".agents" / "skills" / old).exists())

    def test_specialized_roles_and_routing(self):
        import tomllib
        roles = {"rpi-researcher": ("low", ("rpi-discovery", "rpi-research")),
                 "rpi-planner": ("medium", ("rpi-plan",)),
                 "rpi-implementer": ("low", ("rpi-implement",)),
                 "rpi-reviewer": ("medium", ("rpi-review",))}
        guidance = (ROOT / ".agents/skills/rpi-orchestrate/SKILL.md").read_text(encoding="utf-8")
        for role, (effort, skills) in roles.items():
            config = tomllib.loads((ROOT / ".codex/agents" / (role + ".toml")).read_text(encoding="utf-8"))
            self.assertEqual(config["name"], role)
            self.assertEqual(config["model"], "gpt-6-luna")
            self.assertEqual(config["model_reasoning_effort"], effort)
            self.assertIn(role, guidance)
            for skill in skills:
                self.assertIn(skill, config["developer_instructions"])
        all_guidance = guidance + "\n" + "\n".join(
            p.read_text(encoding="utf-8")
            for p in (ROOT / ".agents/skills/rpi-orchestrate/references").glob("*.md")
        )
        for phrase in ("Multiple instances of the same specialized role", "authorized fallback", "record the reason", "independent review remains required"):
            self.assertIn(phrase, all_guidance)


class OrchestrationReferencesTest(unittest.TestCase):
    """Static checks of shipped guidance, not proof of agent behavior."""

    def test_nontrivial_work_explicitly_requests_native_delegation(self):
        guidance = (ROOT / ".agents/skills/rpi-orchestrate/SKILL.md").read_text(encoding="utf-8")
        for requirement in ("explicitly request native delegation", "configured specialized role",
                            "required permissions", "explicit user restrictions", "never bypass a denial",
                            "authorized fallback", "independent review remains required"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, guidance)
        self.assertNotIn("when host and applicable instructions permit delegation", guidance)

    def test_plan_sources_are_read_applied_and_completed_plan_is_validated(self):
        plan = (ROOT / ".agents/skills/rpi-plan/SKILL.md").read_text(encoding="utf-8")
        orchestration = (ROOT / ".agents/skills/rpi-orchestrate/SKILL.md").read_text(encoding="utf-8")
        for requirement in ("read and apply the complete", "plan template", "required [incremental delivery]",
                            "If any required read is truncated or incomplete", "recover the missing content",
                            "Do not load unrelated references"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, plan)
        for requirement in ("Validate each deliverable", "Before presenting a completed plan for approval", "full plan",
                            "substantive validation", "strategy choice and alternatives",
                            "reconcile applicable mandatory rule obligations", "source reading, applying its requirements"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, orchestration)

    def test_local_resources_are_resolvable_and_discoverable(self):
        skill_dir = ROOT / ".agents/skills/rpi-orchestrate"
        main = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\[[^]]+\]\(([^)#]+)(?:#[^)]*)?\)", main)
        resources = {link for link in links if link.startswith(("references/", "assets/"))}
        self.assertTrue(resources, "progressive guidance must be discoverable")
        for resource in resources:
            with self.subTest(resource=resource):
                self.assertTrue((skill_dir / resource).is_file())
                # Every entry point should tell the reader why/when to open it.
                line = next(line for line in main.splitlines() if f"({resource})" in line)
                self.assertRegex(line.lower(), r"\b(when|for|before|if|during)\b")
        for folder in ("references", "assets"):
            for path in (skill_dir / folder).glob("*.md"):
                with self.subTest(path=path):
                    self.assertIn(path.relative_to(skill_dir).as_posix(), resources)

    def test_routing_associates_roles_skills_and_invocation(self):
        text = (ROOT / ".agents/skills/rpi-orchestrate/references/delegation-and-handoff.md").read_text(encoding="utf-8")
        for role, skill in (("rpi-researcher", "rpi-discovery"), ("rpi-researcher", "rpi-research"),
                            ("rpi-planner", "rpi-plan"), ("rpi-implementer", "rpi-implement"),
                            ("rpi-reviewer", "rpi-review")):
            with self.subTest(role=role, skill=skill):
                self.assertRegex(text, rf"(?m)^\|[^\n]*`{role}`[^\n]*`{skill}`[^\n]*\|")
        self.assertIn("does not establish invocation", text)
        self.assertIn("confirm it did so", text)
        self.assertIn("No additional logging protocol is required", text)

    def test_handoff_and_plan_contract_are_checked_before_approval(self):
        base = ROOT / ".agents/skills/rpi-orchestrate/references"
        handoff = (base / "delegation-and-handoff.md").read_text(encoding="utf-8")
        coordination = (base / "execution-coordination.md").read_text(encoding="utf-8")
        for requirement in ("original request", "ownership", "trusted instructions", "acceptance criteria",
                            "complete deliverable", "incomplete", "missing information"):
            self.assertIn(requirement, handoff)
        for requirement in ("actual complete deliverable", "applicable phase skill", "bounded correction",
                            "Before presenting a nontrivial plan for approval", "output contract",
                            "Do not present a noncompliant plan for approval"):
            self.assertIn(requirement, coordination)

    def test_plan_guidance_analyzes_decomposition_and_execution_tradeoffs(self):
        text = (ROOT / ".agents/skills/rpi-plan/SKILL.md").read_text(encoding="utf-8")
        assessment = (ROOT / ".agents/skills/rpi-plan/references/strategy-assessment.md").read_text(encoding="utf-8")
        for requirement in ("dependencies inherent in the work", "created by grouping tasks",
                            "critical path", "delays independently verifiable work",
                            "Implementation may overlap across delivery increments",
                            "task-specific evidence",
                            "consequential assumptions and uncertainty"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

        contract = text.split("## Planning Technique and Output Contract", 1)[1].split("## Boundaries", 1)[0]
        template = (ROOT / ".agents/skills/rpi-plan/assets/plan.md").read_text(encoding="utf-8")
        coordination = (ROOT / ".agents/skills/rpi-orchestrate/references/execution-coordination.md").read_text(encoding="utf-8")
        for requirement in ("Shared files", "alternative decomposition",
                            "no meaningful alternative", "introduced by grouping", "technical, verification and coordination trade-offs",
                            "task-specific evidence", "consequential assumptions", "uncertainty"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, contract + assessment)
        for requirement in ("Strategy assessment", "alternative decompositions", "grouping-induced constraints",
                            "why none", "grouping-induced constraints", "material trade-offs",
                            "critical-path", "task-specific evidence", "uncertainty"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, template + assessment)
        approval_check = coordination.split("Before presenting a nontrivial plan for approval", 1)[1].split("Identify dependencies", 1)[0]
        for requirement in ("concrete dependency and ownership facts", "alternative decompositions",
                            "inherent versus grouping-induced constraints", "trade-offs", "bounded correction",
                            "if unresolved, stop the affected transition", "Do not present a noncompliant plan"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, approval_check)
        self.assertIn("serialize overlapping edits or integration as needed", coordination)
        self.assertIn("Do not infer that independent work must wait solely because it later shares an integration point", coordination)
        self.assertIn("proceed sequentially", coordination)

        for requirement in ("reusable specializations", "execution instances", "host capacity", "task ownership",
                            "role definition or count alone", "established host capabilities", "explicit restrictions",
                            "observed availability", "unknown capacity as uncertainty"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)
        for requirement in ("Configured roles are reusable specializations", "does not establish execution-instance count",
                            "established host capabilities", "explicit restrictions", "observed availability",
                            "unknown capacity as uncertainty"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, assessment)
        self.assertIn("Insufficient capacity rationale", assessment)
        self.assertIn("Only one implementer role is configured", assessment)
        for requirement in ("capacity-based strategy constraint", "established host capabilities", "explicit restrictions",
                            "observed availability", "reusable specialization", "role count alone", "unknown capacity"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, coordination)

        examples_path = ROOT / ".agents/skills/rpi-plan/references/strategy-assessment.md"
        examples = examples_path.read_text(encoding="utf-8")
        for heading in ("Sequential, justified", "Parallel, justified", "Hybrid, justified", "Insufficient"):
            with self.subTest(heading=heading):
                self.assertIn(heading, examples)
        for requirement in ("Task-specific", "introduced by grouping", "critical-path", "uncertainty", "integration owner"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, examples)
        self.assertIn("strategy assessment examples", text)
        self.assertIn("generic claims alone do not pass validation", approval_check)

        delivery = (ROOT / ".agents/skills/rpi-plan/references/incremental-delivery.md").read_text(encoding="utf-8")
        self.assertIn("Phase completion and safe exposure do not require independent implementation work for later phases to wait", delivery)

    def test_recovery_preserves_authority_and_independence(self):
        text = (ROOT / ".agents/skills/rpi-orchestrate/references/recovery-and-continuity.md").read_text(encoding="utf-8")
        self.assertIn("primary agent performs nontrivial phase work", text)
        self.assertIn("invoke and follow the applicable phase skill", text)
        coordination = (ROOT / ".agents/skills/rpi-orchestrate/references/execution-coordination.md").read_text(encoding="utf-8")
        self.assertIn("Serialize shared task record updates or have the designated integration owner integrate them", coordination)
        for requirement in ("failed execution strategy", "permitted alternative execution path", "concrete progress",
                            "end the failing attempt or strategy when progress stalls", "materially different safe and authorized execution path", "mandatory approval", "independent review",
                            "review remains incomplete", "Continue independent authorized work"):
            self.assertIn(requirement, text)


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


    def test_v2_supported_transition_uses_bound_evidence(self):
        self.prepare_gates()
        self.state["evidence_protocol"] = 2
        mod = validator.helper()
        raw = mod.canonical({"schema_version": 2, "kind": "review", "files": [{"path": "source.txt", "status": "modified", "sha256": hashlib.sha256(b"one").hexdigest(), "preexisting": False}]})
        (self.task / "snapshot-v2.json").write_bytes(raw)
        snap = hashlib.sha256(raw).hexdigest()
        self.state["review_snapshot"] = {"baseline_revision": "base", "manifest_path": "snapshot-v2.json", "digest": snap}
        plan_hash = self.state["plan"]["sha256"]
        def approval(kind, revision, dig):
            rec = {"schema_version": 2, "kind": kind, "task_id": "example", "plan_revision": revision, "digest": dig, "scope": "fixture", "finding_id": None, "presented_at": "2026-01-01T00:00:00Z", "decided_at": "2026-01-01T00:00:00Z", "approved_by": "synthetic", "decision": "APPROVE", "source_kind": "observed_message", "source": "synthetic", "presentation": "fixture"}
            name = kind + "-approval.json"
            (self.task / name).write_text(json.dumps(rec), encoding="utf-8")
            return {"plan_revision": revision, "digest": dig, "approved_by": "synthetic", "scope": "fixture", "timestamp": rec["decided_at"], "evidence_ref": name, "evidence_sha256": hashlib.sha256((self.task / name).read_bytes()).hexdigest()}
        self.state["plan_approval"] = approval("plan", 1, plan_hash)
        self.state["delivery_approval"] = approval("delivery", None, snap)
        inputs = mod.canonical({"schema_version": 2, "kind": "inputs", "files": [{"path": "source.txt", "status": "present", "sha256": hashlib.sha256(b"one").hexdigest()}]})
        (self.task / "inputs.json").write_bytes(inputs)
        inp_hash = hashlib.sha256(inputs).hexdigest()
        check = {"schema_version": 2, "task_id": "example", "check_id": "unit", "plan_revision": 1, "plan_digest": plan_hash, "result": "PASS", "command_or_scenario": "synthetic", "started_at": "2026-01-01T00:00:00Z", "ended_at": "2026-01-01T00:00:01Z", "exit_code": 0, "pre_manifest_ref": "inputs.json", "pre_manifest_sha256": inp_hash, "post_manifest_ref": "inputs.json", "post_manifest_sha256": inp_hash, "declared_outputs": [], "review_manifest_sha256": snap, "output_ref": None, "output_sha256": None, "limitations": "synthetic"}
        (self.task / "check.json").write_text(json.dumps(check), encoding="utf-8")
        entry = {"id": "unit", "status": "PASS", "evidence_ref": "check.json", "evidence_sha256": hashlib.sha256((self.task / "check.json").read_bytes()).hexdigest()}
        self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [entry]})
        provenance = {"schema_version": 2, "task_id": "example", "plan_revision": 1, "plan_digest": plan_hash, "snapshot_digest": snap, "implementer": {"thread": "i", "source": "synthetic"}, "reviewer": {"thread": "r", "source": "synthetic"}, "parent_thread": "parent", "dispatch_source": "synthetic", "context_mode": "fresh", "dispatched_at": "2026-01-01T00:00:00Z", "result_source": "synthetic", "unknown_reason": None}
        (self.task / "prov.json").write_text(json.dumps(provenance), encoding="utf-8")
        review = {"reviewer_id": "reviewer", "reviewer_thread": "r", "implementer_thread": "i", "snapshot_digest": snap, "provenance_ref": "prov.json", "provenance_sha256": hashlib.sha256((self.task / "prov.json").read_bytes()).hexdigest()}
        self.write_phase("review.md", "REVIEW", "APPROVE", {"schema_version": 1, "review": review})
        for source, target, artifact in (("AWAITING_PLAN_APPROVAL", "IMPLEMENT", "plan-r1.md"), ("IMPLEMENT", "REVIEW", "execution.md"), ("REVIEW", "AWAITING_DELIVERY_APPROVAL", "review.md"), ("AWAITING_DELIVERY_APPROVAL", "COMPLETE", "review.md")):
            self.state["state"] = source
            self.save()
            validator.validate(self.project, "example", target, [], artifact, True, "execution.md")
        self.state["state"] = "REVIEW"
        self.state["correction_rounds"] = 1
        self.state["correction_history"] = {"schema_version": 1, "reconciliation_ref": "check.json", "items": [{"plan_revision": 1, "plan_path": "plan-r1.md", "plan_digest": plan_hash, "id": "F1", "initial_evidence_ref": "check.json", "dispatches": [{"mode": "autonomous", "outcome": "PENDING", "review_round": 1, "evidence_ref": "check.json"}]}]}
        self.write_phase("review.md", "REVIEW", "CHANGES_REQUIRED", {"schema_version": 1, "review": review, "confirmed_findings": ["F1"]})
        self.save()
        validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        entry["status"] = "FAIL"
        self.write_phase("execution.md", "IMPLEMENT", "IMPLEMENTED", {"schema_version": 1, "checks": [entry]})
        with self.assertRaisesRegex(validator.Invalid, "did not pass"):
            validator.validate(self.project, "example", "IMPLEMENT", [], "review.md", True, "execution.md", "F1")
        (self.project / "source.txt").write_text("changed", encoding="utf-8")
        self.state["state"] = "AWAITING_DELIVERY_APPROVAL"
        self.state["correction_history"] = None
        self.state["correction_rounds"] = 0
        self.save()
        with self.assertRaises(validator.Invalid):
            validator.validate(self.project, "example", "COMPLETE", [], "review.md", True, "execution.md")


class ProvenanceV2Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name).resolve()
        self.task = self.project / ".rpi" / "tasks" / "example"
        self.task.mkdir(parents=True)
        self.mod = validator.helper()

    def save_json(self, name, value):
        path = self.task / name
        path.write_bytes(json.dumps(value, sort_keys=True).encode())
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def manifest(self, name, kind, entries):
        raw = self.mod.canonical({"schema_version": 2, "kind": kind, "files": entries})
        (self.task / name).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    def test_canonical_vector_and_path_rejection(self):
        obj = {"schema_version": 2, "kind": "inputs", "files": [{"path": "a.txt", "status": "absent", "sha256": None}]}
        expected = b'{"files":[{"path":"a.txt","sha256":null,"status":"absent"}],"kind":"inputs","schema_version":2}\n'
        self.assertEqual(self.mod.canonical(obj), expected)
        path = self.task / "manifest.json"
        path.write_bytes(expected)
        h = hashlib.sha256(expected).hexdigest()
        self.mod.load_manifest(self.project, path, h)
        for bad in ("../a", "a//b", "CON.txt", "a/./b", "a\\b"):
            with self.subTest(path=bad), self.assertRaises(self.mod.Invalid):
                self.mod.path_for(self.project, bad)
        (self.project / "a.txt").write_bytes(b"changed")
        with self.assertRaises(self.mod.Invalid):
            self.mod.load_manifest(self.project, path, h)

    def test_approval_exact_binding_and_tampering(self):
        rec = {"schema_version": 2, "kind": "plan", "task_id": "example", "plan_revision": 1, "digest": "a" * 64, "scope": "fixture", "finding_id": None, "presented_at": "2026-01-01T00:00:00Z", "decided_at": "2026-01-01T00:01:00Z", "approved_by": "synthetic", "decision": "APPROVE", "source_kind": "observed_message", "source": "synthetic", "presentation": "fixture"}
        h = self.save_json("approval.json", rec)
        approval = {"scope": "fixture", "approved_by": "synthetic", "timestamp": rec["decided_at"], "evidence_ref": "approval.json", "evidence_sha256": h}
        validator.v2_approval(self.task, approval, "example", "plan", 1, "a" * 64)
        with self.assertRaises(validator.Invalid):
            validator.v2_approval(self.task, approval, "example", "plan", 2, "a" * 64)
        approval["scope"] = "other"
        with self.assertRaises(validator.Invalid):
            validator.v2_approval(self.task, approval, "example", "plan", 1, "a" * 64)
        (self.task / "approval.json").write_text("{}", encoding="utf-8")
        with self.assertRaises(validator.Invalid):
            validator.v2_approval(self.task, approval, "example", "plan", 1, "a" * 64)

    def test_recovery_authorization_scope_and_finding(self):
        rec = {"schema_version": 2, "kind": "recovery", "task_id": "example", "plan_revision": 1, "digest": "a" * 64, "scope": "one dispatch", "finding_id": "F1", "presented_at": "2026-01-01T00:00:00Z", "decided_at": "2026-01-01T00:01:00Z", "approved_by": "synthetic", "decision": "APPROVE", "source_kind": "observed_message", "source": "synthetic", "presentation": "fixture"}
        value = {"scope": "one dispatch", "approved_by": "synthetic", "timestamp": rec["decided_at"], "evidence_ref": "recovery.json", "evidence_sha256": self.save_json("recovery.json", rec)}
        validator.v2_approval(self.task, value, "example", "recovery", 1, "a" * 64, "F1")
        with self.assertRaises(validator.Invalid):
            validator.v2_approval(self.task, value, "example", "recovery", 1, "a" * 64, "F2")
        value["evidence_ref"] = "missing.json"
        with self.assertRaises(validator.Unavailable):
            validator.v2_approval(self.task, value, "example", "recovery", 1, "a" * 64, "F1")

    def test_multiple_checks_generated_output_and_freshness(self):
        (self.project / "source.txt").write_bytes(b"source")
        (self.project / "generated.txt").write_bytes(b"generated")
        src = hashlib.sha256(b"source").hexdigest()
        gen = hashlib.sha256(b"generated").hexdigest()
        review_entries = [{"path": "generated.txt", "status": "added", "sha256": gen, "preexisting": False}, {"path": "source.txt", "status": "modified", "sha256": src, "preexisting": False}]
        review_digest = self.manifest("review.json", "review", review_entries)
        before = [{"path": "generated.txt", "status": "absent", "sha256": None}, {"path": "source.txt", "status": "present", "sha256": src}]
        after = [{"path": "generated.txt", "status": "present", "sha256": gen}, {"path": "source.txt", "status": "present", "sha256": src}]
        pre = self.manifest("pre.json", "inputs", before)
        post = self.manifest("post.json", "inputs", after)
        state = {"task_id": "example", "plan": {"revision": 1, "sha256": "a" * 64}, "review_snapshot": {"manifest_path": "review.json", "digest": review_digest}}
        checks = []
        for name, before_ref, before_hash, outputs in (("producer", "pre.json", pre, ["generated.txt"]), ("consumer", "post.json", post, [])):
            rec = {"schema_version": 2, "task_id": "example", "check_id": name, "plan_revision": 1, "plan_digest": "a" * 64, "result": "PASS", "command_or_scenario": "synthetic", "started_at": "2026-01-01T00:00:00Z", "ended_at": "2026-01-01T00:01:00Z", "exit_code": 0, "pre_manifest_ref": before_ref, "pre_manifest_sha256": before_hash, "post_manifest_ref": "post.json", "post_manifest_sha256": post, "declared_outputs": outputs, "review_manifest_sha256": review_digest, "output_ref": None, "output_sha256": None, "limitations": "synthetic"}
            evidence_hash = self.save_json(name + ".json", rec)
            checks.append({"id": name, "status": "PASS", "evidence_ref": name + ".json", "evidence_sha256": evidence_hash})
        data = {"gate_evidence": {"schema_version": 1, "checks": checks}}
        validator.v2_checks(self.project, self.task, data, {"producer", "consumer"}, state)
        record = json.loads((self.task / "producer.json").read_bytes())
        record["declared_outputs"] = []
        checks[0]["evidence_sha256"] = self.save_json("producer.json", record)
        with self.assertRaisesRegex(validator.Invalid, "inputs changed"):
            validator.v2_checks(self.project, self.task, data, {"producer", "consumer"}, state)
        record["declared_outputs"] = ["generated.txt"]
        checks[0]["evidence_sha256"] = self.save_json("producer.json", record)
        (self.project / "generated.txt").write_bytes(b"stale")
        with self.assertRaises(validator.Invalid):
            validator.v2_checks(self.project, self.task, data, {"producer", "consumer"}, state)

    def test_v2_output_hash_is_bounded_and_chunked(self):
        output = self.task / "large.bin"
        output.write_bytes(b"0123456789")
        expected = hashlib.sha256(b"0123456789").hexdigest()
        self.assertEqual(validator.bounded_digest(output, limit=10), expected)
        with self.assertRaisesRegex(validator.Unavailable, "output size limit"):
            validator.bounded_digest(output, limit=9)

    def test_snapshot_capture_reports_created_partial_output(self):
        source = self.project / "source.txt"
        source.write_bytes(b"source")
        (self.task / "scope.json").write_text(json.dumps([{"path": "source.txt", "status": "present"}]), encoding="utf-8")
        snapshot_path = ROOT / "scripts" / "rpi_snapshot.py"
        snapshot_spec = importlib.util.spec_from_file_location("rpi_snapshot_capture_test", snapshot_path)
        capture = importlib.util.module_from_spec(snapshot_spec)
        snapshot_spec.loader.exec_module(capture)
        argv = ["capture", "--project-root", str(self.project), "--task-root", str(self.task), "--kind", "inputs", "--scope", "scope.json", "--output", "partial.json"]
        with mock.patch.object(capture, "load_manifest", side_effect=capture.Unavailable("injected verification failure")), mock.patch.object(sys, "argv", [str(snapshot_path), *argv]), mock.patch("sys.stderr", new_callable=io.StringIO) as stderr:
            self.assertEqual(capture.main(), 2)
        self.assertTrue((self.task / "partial.json").exists())
        self.assertIn("partial.json", stderr.getvalue())
        self.assertIn("reconcile or remove", stderr.getvalue())


    def test_review_provenance_binding(self):
        review = {"reviewer_id": "r", "reviewer_thread": "r-thread", "implementer_thread": "i-thread", "snapshot_digest": "b" * 64, "provenance_ref": "prov.json"}
        rec = {"schema_version": 2, "task_id": "example", "plan_revision": 1, "plan_digest": "a" * 64, "snapshot_digest": "b" * 64, "implementer": {"thread": "i-thread", "source": "synthetic"}, "reviewer": {"thread": "r-thread", "source": "synthetic"}, "parent_thread": None, "dispatch_source": None, "context_mode": "unknown", "dispatched_at": None, "result_source": None, "unknown_reason": "fixture"}
        review["provenance_sha256"] = self.save_json("prov.json", rec)
        data = {"gate_evidence": {"schema_version": 1, "review": review}}
        state = {"task_id": "example", "plan": {"revision": 1, "sha256": "a" * 64}, "review_snapshot": {"digest": "b" * 64}}
        validator.check_review(data, state["review_snapshot"], 2)
        validator.v2_review(self.task, data, state)
        rec["reviewer"]["thread"] = "wrong"
        review["provenance_sha256"] = self.save_json("prov.json", rec)
        with self.assertRaises(validator.Invalid):
            validator.v2_review(self.task, data, state)


if __name__ == "__main__":
    unittest.main()
