# RPI Skills — v1.0.0

Candidate for pilot adoption. Five technology-agnostic Agent Skills for manual, artifact-based software development. Compatible by design with Engineering Rules Package v0.1.0; that package remains separate and is not copied or modified here.

## Instalação e merge (resumo)

1. Extraia o ZIP fora do repositório. Inspecione `git status` e as skills existentes; preserve alterações do usuário. Prefira uma branch de integração criada por você.
2. Copie ou faça merge de cada diretório em `skills/` para o local de descoberta do seu agente. Para Codex, um local comum é `.agents/skills/` no repositório ou `~/.agents/skills/` para uso pessoal; confirme a configuração/versão do host. Não copie o diretório `skills/` como um nível adicional. Se houver nomes iguais, revise as diferenças; não mantenha duas skills concorrentes sem intenção explícita. Preserve extensões válidas do projeto.
3. Incorpore apenas a seção necessária de `AGENTS.merge.md` ao `AGENTS.md` existente. Mantenha a configuração de rules, profiles, arquitetura, segurança, CI e aprovações. Não substitua o arquivo inteiro. Se usar `CODEX_HOME`, confira o caminho real do pacote de rules.
4. Abra uma sessão nova, verifique se as cinco skills aparecem e execute um piloto pequeno. Use `evals/scenarios.md`. Revise `git diff` e os novos arquivos antes de decidir pelo commit/merge. Nenhum script de instalação, commit ou deploy está incluído.

## V2 installation manifest

Merge these paths from the candidate into the consumer, preserving their relative locations and existing project work:

- `.agents/skills/discovery/`, `.agents/skills/research/`, `.agents/skills/plan/`, `.agents/skills/implement/`, and `.agents/skills/review/`: the five manual phase skills, including each directory's references and assets.
- `.agents/skills/rpi-orchestrate/`: explicitly invoked coordinated mode and its contract, references and assets. `.agents/skills/rpi-retrospective/` is an explicitly invoked retrospective, not an automatic phase.
- `.codex/agents/rpi-researcher.toml`, `.codex/agents/rpi-planner.toml`, `.codex/agents/rpi-implementer.toml`, `.codex/agents/rpi-reviewer.toml`: optional native roles for coordinated mode.
- `.agents/README.md`, `.agents/AGENTS.merge.md`, `.agents/VALIDATION.md`, and `.agents/evals/`: installation and manual workflow guidance referenced here.
- `scripts/validate_task.py` and `scripts/rpi_snapshot.py`: install together from the same candidate revision in `scripts/`; the latter supplies protocol v2 snapshot capture and verification. The validator is read-only. A missing or incompatible helper makes v2 unavailable. Historical standalone validators retain v1 semantics. Python 3.13.15 has been tested historically; no minimum or wider version support is established.
- Optional, separately trusted hooks: `scripts/rpi_hook.py` and `.codex/hooks.json`. Read the hook limitations below before opting in.
- An independently installed Engineering Rules package, including its manifest, index and rules. If outside the consumer project, supply its actual absolute path using `--package-root <external-package-path>` to the validator and configure project instructions to identify it. The package is not copied by the skills.

After merging, start a fresh host session and check discovery of the installed skills and four role names. Discovery alone does not establish invocation or loaded bytes. If native roles cannot be discovered or invoked, use separate manual phase sessions and report the missing evidence. The validator and hook use the Python standard library; the hook additionally requires Git on PATH. Neither installs dependencies or grants authority. Review copied files and project-specific instructions before use.

## Manual workflow

Discovery (conditional) → Research → Plan → human approval (when required) → Implement → Review in a fresh session. Invoke each skill explicitly in manual mode; do not assume automatic activation or context isolation. The optional orchestrator and native role profiles are described under Coordinated mode below. The workflow is adaptable to small tasks without bypassing required gates.

Examples of explicit prompts (Codex-style skill mention, adjust to host):

- `$discovery Clarify this request: <intent>.`
- `$research Investigate task <id>, using its requirements artifact. Do not edit code.`
- `$plan Create a phased plan for task <id> from the research; stop for approval.`
- `$implement Execute only approved phase P1 for task <id>; verify the gate and update execution.md.`
- In a fresh session: `$review Review task <id> against its approved plan and actual working-tree diff; do not edit code.`

For a trivial authorized fix, use the compact path described in `AGENTS.merge.md`. For a nontrivial project, use the templates and handoff contract below. Explicitly specify the task ID or artifact path rather than assuming a new session knows it.

## Artifacts and context

Prefer the existing project convention; fallback `.rpi/tasks/<task-id>/` if none exists. Do not mix tasks. Use `requirements.md`, `research.md`, `plan.md`, `execution.md`, `review.md` as applicable. Preserve original request pointers, plan revision/approval, baseline and changed scope, selected rule IDs and actual checks. Store only sanitized information; follow project retention and Git policies. Do not overwrite an approved plan without recording the revision and renewed approval for material changes. Avoid duplicating chat transcripts or full source files.

Each skill has a manifest, instructions, selective references and an artifact template. The V2 candidate also includes the read-only validator and optional hook script described below; neither replaces judgment or configured project checks.

## Integration with rules

Read the existing `AGENTS.md` for package location and expected version. For Engineering Rules v0.1.0, use `rule-precedence.md`, declared profile, mandatory and phase rules, conditional rules for verified stack/task tags, and relevant knowledge via `rule-index.md`. Discovery has no dedicated phase entry in the existing Python API profile; load its mandatory baseline and applicable research/scope guidance (AGT-001/002) using the index. Project instructions and actual host authority remain binding. If no package is configured, use governing project instructions and disclose the absence; never invent a profile. If a declared mandatory policy is unavailable, block affected work.

## Validation and limitations

See `VALIDATION.md` for actual local checks and `evals/scenarios.md` for the pending behavioral pilot. Prompt instructions are not a deterministic enforcement mechanism. Human approval, host permissions, independent context and real test environments are external prerequisites. No corporate repository was inspected or changed.

## Sources

- Agent Skills specification: https://agentskills.io/specification
- OpenAI skills: https://developers.openai.com/api/docs/guides/tools-skills
- OpenAI skill authoring: https://developers.openai.com/plugins/build/skills
- Codex workflow guidance: https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex
- HumanLayer phase design: https://docs.humanlayer.com/explanation/workflow-phases
- HumanLayer context engineering: https://www.hlyr.dev/blog/advanced-context-engineering
- Superpowers brainstorming (inspiration, not copied): https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md
- Google review guidance: https://google.github.io/eng-practices/review/reviewer/


## Coordinated mode (Core candidate)

Explicitly invoke `$rpi-orchestrate` to opt in. Direct calls to the five phase skills remain manual. Install the orchestrator in the host skill directory and the four project-local TOML profiles under `.codex/agents/`; open a fresh session and verify host discovery. Agents inherit parent permissions; role restrictions are instructions, not isolated sandboxes. If native roles cannot be discovered or invoked, use separate manual phase sessions and report the missing native evidence. Plan and delivery need actual human approval; review requires a fresh independent context. State and transition requirements are in `skills/rpi-orchestrate/references/contract.md`. Manual checks remain required. Devin support is not verified.

## Reliability candidate

The repository includes a read-only validator, an explicitly invoked `rpi-retrospective` skill and optional project-local Codex hooks. See `docs/design/v2/handoff/02-result.md` for actual coverage and outstanding acceptance evidence. The validator checks consistency of supplied records and can return eligible for supported transitions; manually check every transition and never use it as approval. Missing versioned evidence, repeated increments and BLOCKED recovery remain unavailable. It cannot verify the identity of an approver, source completeness, cognitive rule reading, or the truth of a report. Its checks do not replace human approval or independent review. Use `--package-root` if the declared engineering package is not under the consumer project root.

The role TOML files set a static model and reasoning effort; customize them to models offered by the installed runtime, or remove either setting to use normal host inheritance for that field. The host and account may expose different models. Coordinator model selection is a host setting, not a project override. Configuration is not evidence of what ran. Record observed role, model, reasoning, thread relationship and measured token usage only when the host reports them; otherwise record unknown.

The two hook registrations are inert unless the host trusts their exact definitions and both `RPI_HOOK_PROJECT_ROOT` (absolute project root) and `RPI_HOOK_TASK_ID` (existing task) are set in the host environment. Review definitions via the host's `/hooks` workflow; no trust is granted automatically. The pre-hook denies only the exact Bash tool commands `git push` and the harmless test command `echo RPI_HOOK_DENY_TEST` while opted in, even if the user later grants Git authority; other commands, forms, tools and shell compositions are outside coverage. The post-hook appends fixed fields and the configured task ID to that task's separate `hook-events.jsonl`; do not put secrets in task IDs. Neither hook grants permission. Hooks may be skipped, fail, time out or miss tools and therefore fail open; they are not a security boundary or a complete audit log. The command requires `python` and `git` on PATH and resolves the script from the Git root. Nested Git repositories, changed script contents, file replacement races, Windows reparse points, and concurrent log writers are not protected security boundaries. Keep manual controls in force.

### Workspace custody and delivery

The Core contract's workspace guidance records observed roots, repository identity, task custody and change attribution in existing evidence, with a single coordinator and authoritative task root. Ambiguous ownership or scope blocks the affected operation; do not duplicate or migrate task ledgers implicitly. The snapshot helper and validator operate against one supplied project root and its task directory; they do not discover cross-worktree scope. At delivery, re-establish scope and freshness at the designated root under the existing gates. Manual single-checkout and non-Git fallback remain available when applicable. Git worktrees and Codex managed worktrees are host-specific capabilities, not automatic isolation, locks or authorization; verify actual host support and respect denial. Windows reparse points and concurrent writers remain limitations. Devin compatibility is unverified. Parallel execution and integration are deferred.
