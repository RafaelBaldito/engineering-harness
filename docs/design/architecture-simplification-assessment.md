> Historical assessment of the RC2 starting point, not current operating guidance. The implemented approach retains an orchestration skill and uses manual installation; see [project instructions](../../AGENTS.md) and [installation guidance](../../.agents/README.md). References to removed components below describe the earlier design.

# Engineering Harness: consolidated architectural assessment

**The simplest viable baseline is the owner’s earlier approach: copy the needed skills, make the applicable engineering rules accessible, and adapt the project’s native instruction file.** The owner reports that this worked on a real project without a custom orchestrator. That is meaningful practical evidence; it has not been independently inspected here and does not establish reliability across projects, hosts or updates.

For coordination, retain a **small declarative contract** for complex tasks, but let the native agent own execution, delegation and recovery. RC2’s current orchestrator is already much closer to that model than RC1’s stateful protocol. The main question is whether its remaining guidance needs a separately invoked skill or can be consolidated into the normal project instructions and existing review guidance.

For installation, prefer **repository-owned copies of the selected skills and rules** when an independent clone must work without external paths. A pinned clone is a useful source for obtaining and updating those copies; a submodule and bootstrap skill should be optional, not prerequisites.

These are architectural recommendations, not changes to current policy. In this repository, nontrivial implementation still requires actual plan approval and independent review.

## 1. Coordination and execution reliability

### Comparison

| Concern | Native persistent instructions alone | Minimal declarative coordination skill | Current RC2 approach |
| --- | --- | --- | --- |
| **Autonomous execution** | Native agent performs the task loop. Depends on instructions being concise and followed. | Same native loop, with complex-work guidance loaded when relevant. | Same native loop when `$rpi-orchestrate` is explicitly invoked; direct phase skills remain manual. |
| **Review and correction** | Instructions can require independent review and in-scope fixes; an available independent context is still needed. | Can state the handoff and correction loop once, without a separate engine. | Already supports independent review, autonomous corrections and reviewer follow-up. |
| **Termination** | Can state “finish when requirements and checks pass; report blockers.” Ambiguous instructions may cause premature stops or extra questions. | Can clarify completion and progress-sensitive stopping for complex tasks. | Specifies required checks, review coverage and bounded recovery; legacy validator does not gate new tasks. |
| **Continuity** | Native session history and workspace provide continuity; long or interrupted work may need a short durable record. | Can prescribe a compact handoff when the task needs one. | Uses one concise record and reconciles actual workspace and approval on resume. |
| **Delegation** | Uses native delegation when available, permitted and worthwhile. | Can describe when to delegate and how to integrate results. | Supports optional native roles and parallel worktrees, with ownership and combined review. |
| **Human intervention** | Determined by user authority, host permissions and project policy. | Same; a skill cannot grant authority. | Current project policy requires plan approval for nontrivial work; explicit orchestration adds an invocation. |
| **Context overhead** | Lowest if the always-loaded instructions remain short. | Additional discovery and occasional skill content; automatic activation is not guaranteed. | Entry skill, contract, phase skills and rules overlap; exact token cost and operational impact have not been measured. |

**Recommendation:** use concise persistent instructions as the default. Preserve RC2’s useful coordination guidance as one small declarative skill **only if a distinct reusable need remains after consolidation**. It should be discoverable without the developer spelling out a workflow in each task prompt. Skill activation is probabilistic and host-dependent, so this remains a hypothesis to verify in normal use, not a guarantee. OpenAI identifies missed or excessive skill activation as a practical failure mode. [OpenAI: testing skills](https://developers.openai.com/blog/eval-skills).

### What caused the recurring problems?

The evidence supports several causes, but not a single universal diagnosis:

- **Overlapping instructions and policy interpretation:** the earlier consumer pilot selected ENG-004 yet approved a design that conflicted with its authentication requirement; implementation caught it later. ENG-010 also had an overlapping authorization obligation whose applicability remained unresolved. This confirms a missed reconciliation and resulting replan; it does **not** prove that instruction volume caused the miss. [WP01 discovery](v2/hardening/wp01/discovery.md).
- **Native environment limitations:** WP05.1 recorded host-specific Git permission failures, differences between coordinator and live-agent access, and skill-discovery questions. These are real execution conditions; more prose cannot make inaccessible objects readable or create an available reviewer. [WP05.1 record](v2/wp05.1-plan.md#L131).
- **Acceptance and process design:** the historical correction work repeatedly reconciled budgets, synthetic evidence and fresh reviews around a validator that could check structure but could not authenticate approval or establish judgment. RC2 later removed universal phase evidence, fixed budgets and fresh review after every change. Those earlier costs are confirmed; they should not be attributed wholesale to current RC2. [Correction record](v2/handoff/consumer-pilot-correction-execution.md), [RC2 decisions](v2/DECISIONS.md).
- **WP05.1 scope choices:** the independent-package requirement and broad release assessment generated further work after useful pinned-clone and live-bootstrap evidence existed. Physical isolation was a condition of the stated release claim, not proof that ordinary installation needs isolation. The later package-selection instruction update removed the earlier blocker as stated, while full isolation remained unverified. [WP05.1 record](v2/wp05.1-plan.md#L150).

The relative contribution of each cause to developer time or defect rates remains **unmeasured**.

### Native mechanisms beyond rewriting instructions

These mechanisms can improve reliability, subject to the target host’s availability and policy:

1. **Native permissions and sandboxes** constrain actual tool access and request approval where configured. They can enforce an operational boundary that Markdown alone cannot. They do not determine whether an architectural plan or review is substantively correct. [Codex harness architecture](https://developers.openai.com/blog/codex-as-a-platform), [OpenAI approval handling](https://developers.openai.com/api/docs/guides/agents-api/sessions/approvals).
2. **Native session history and resume** preserve conversation and tool results; the agent must still reconcile them with the current workspace and uncertain external actions. Claude documents resume and fork behavior. [Claude Code sessions](https://code.claude.com/docs/en/how-claude-code-works).
3. **Separate native agent contexts** support focused review and parallel investigation. Context separation is evidence of separation, not proof of independent judgment, appropriate permissions or full final-scope coverage. [OpenAI multi-agent documentation](https://developers.openai.com/api/docs/guides/agents-api/multi-agent).
4. **Native worktrees and existing project tests or CI** reduce edit contention and provide objective signals on actual behavior. Integration and review of the combined change remain necessary. Claude documents worktree isolation for supported subagents and sessions. [Claude Code hooks and worktrees](https://code.claude.com/docs/en/hooks).
5. **Native skill discovery and progressive loading** can reduce always-loaded context. Discovery paths and activation differ by product and configuration; loading a skill is not enforcement. [OpenAI skills](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code extensions](https://code.claude.com/docs/en/features-overview).

## 2. Installation and multi-repository complexity

### Is the earlier manual approach sufficient?

| Situation | Assessment |
| --- | --- |
| **Greenfield** | **Usually sufficient.** Install selected skills and make the relevant rules available before work begins; adapt the project instruction file as architecture and conventions become known. A bootstrap skill is optional assistance, not a prerequisite. |
| **Brownfield** | **Usually sufficient with care.** Inspect existing instructions, skills, architecture and local changes; merge only applicable guidance. Collisions and ownership are real concerns, but they do not require a custom installer. |
| **Independent repositories in one product** | **Sufficient for shared guidance.** Each repository can contain its own instructions and selected reusable material. A fresh clone then works on its own. Document shared API or ownership relationships only where that repository’s work needs them. |
| **Different native harnesses** | **Conditionally sufficient.** Shared skill content and rules can be reused, but discovery locations, instruction files, permissions and delegation differ. Adapt the entry point and verify the chosen host; a portable format does not guarantee portable behavior. |
| **Version maintenance** | **Sufficient at small scale, with manual cost.** Record the upstream source and revision alongside the copied material, review upstream changes against local customizations, and update when useful. Drift and update effort grow with the number of repositories; no automatic upgrade is implied. |

The owner’s successful manual installation is evidence for feasibility in one real project. The separate RC2 consumer record also reports copied files and skill discovery, but does not establish broad host compatibility or repeated upgrades. [Candidate baseline](../../CANDIDATE-BASELINE.md).

### Distribution options

| Option | Advantages | Costs and appropriate use |
| --- | --- | --- |
| **Manual installation of selected files** | Minimal setup; clear local ownership; matches the owner-reported successful use. | Copies can drift. Best default for a small number of consumers with infrequent updates. |
| **Pinned Git clone as an update source** | Review a known upstream revision and copy selected changes; avoids a runtime dependency on that clone if files are copied into the consumer. | A separately maintained clone needs access and a recorded revision. Useful when updates need comparison. |
| **Vendored files in each repository** | An independent clone contains the actual instructions and skills; local changes are visible in ordinary diffs. | More duplicated files and manual update work. Best when independent clone operation matters. |
| **Git submodule** | The consumer records an exact upstream commit and can update the pin explicitly. | Requires source access and initialization; host-discoverable copies may still be required, so the pin does not eliminate duplication. Useful only when that tradeoff is valuable to the team. [Git submodule documentation](https://git-scm.com/docs/gitsubmodules). |
| **Former bootstrap approach** | Provides guided inspection, collision handling and pin checks. | It must first be acquired and copied into a discovery location; the former guidance coupled it to a submodule and still requires manual setup. The skill helped standardize a repeated task but was not required by the basic installation problem; its source is in repository history. |

**Where WP05.1 became disproportionately complex:** it turned “make reusable guidance available to a consumer” into a bundled proposition involving a submodule, copied discovery files, bootstrap ordering, independent-consumer proof, physical isolation questions and a broad A01–A18 release assessment. Some of those are valid for a specific release claim; none follows automatically from the owner’s basic use case. The submodule also does not remove the need to copy host-discoverable skills. [Current consumer setup](../../.agents/README.md).

### Multi-repository: shared guidance versus coordinated work

Installing the same guidance in three repositories is a **distribution and maintenance** problem. It does not require a shared runtime, global task state, a workspace-wide instruction hierarchy or cross-repository orchestration.

Actual cross-repository coordination becomes necessary only when a task changes or depends on multiple repositories—for example, an API contract and its client must be changed together. Then the native primary agent needs access to the relevant repositories, explicit ownership and integration checks. That need belongs to the task; it does not justify a permanent multi-repository orchestration layer for every installation.

### Concrete minimum installation

Example for a Codex-oriented independent repository:

```text
reporting-service/
├── AGENTS.md
├── .agents/
│   └── skills/
│       ├── research/SKILL.md
│       ├── plan/SKILL.md
│       └── review/SKILL.md
├── engineering/
│   ├── manifest.yaml
│   ├── rule-index.md
│   ├── rule-precedence.md
│   └── rules/...
└── src/...
```

1. Obtain an approved harness revision using an available Git clone or other trusted source.
2. Copy only the skills the project needs, including their referenced files, into the host’s documented discovery location. Copy the applicable rules package into `engineering/`, or point to an approved accessible shared package if independent cloning is not required.
3. Adapt `AGENTS.md` to state repository-specific commands and constraints, the actual rules location, and the short coordination and authority boundaries. Record the source revision in a brief comment or existing project documentation.
4. Check that the chosen host sees the installed skills and can read the rules. For a second repository, repeat this local setup; do not assume its parent workspace is present.
5. When updating, compare the recorded upstream revision with the desired one and merge selected changes while preserving project customizations.

This example favors a self-contained clone and manual maintenance. It does not require a submodule, bootstrap agent, central service or physical isolation. Claude Code uses its own project instruction and skill locations; Devin’s supported setup depends on its product surface and version. OpenAI’s [repository-local skills example](https://developers.openai.com/blog/skills-agents-sdk) supports the local-files approach; [Claude’s extension documentation](https://code.claude.com/docs/en/features-overview) supports host-specific placement; [Devin’s Desktop documentation](https://docs.devin.ai/desktop/changelog) shows version-specific local capabilities rather than proving compatibility with this exact layout.

## Prioritized component decisions

1. **Retain:** selected engineering rules, precedence and index; project-specific instructions; relevant project tests; clear authority boundaries; risk-appropriate independent review; progress-sensitive recovery.
2. **Consolidate:** repeated coordination, rule-selection, handoff and completion wording across `AGENTS.md`, phase skills, agent profiles and the former orchestrator contract (see repository history). Keep one primary owner for each instruction.
3. **Simplify:** the current orchestrator into optional declarative guidance for complex work, with native primary-agent execution. Avoid making explicit invocation a routine developer obligation.
4. **Make optional:** native roles, parallel worktrees, hooks, bootstrap and submodule distribution. Use each only where the host and task benefit.
5. **Remove after legacy dependencies are resolved:** the legacy validator, snapshot helper and associated protocol-specific tests and artifacts. Do not silently migrate active legacy tasks.
6. **Remove as general prerequisites:** physical isolation, a mandatory submodule, universal release-matrix closure for ordinary installation, and cross-repository orchestration merely to share guidance.

No files were changed, and no tests or consumer pilots were run for this assessment. The applicable package is Engineering Rules **0.1.0 candidate**, with unreleased reconciliation; the architectural review used **ENG-001–006 and AGT-001–005**, with no Python API profile. The recommendation’s productivity and activation benefits remain hypotheses until observed in actual use.
