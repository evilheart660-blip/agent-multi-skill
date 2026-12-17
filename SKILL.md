---
name: agent-multi-skill
description: "Always-on, host-aware 31-module capability router for AI agents."
license: MIT
metadata:
  version: "1.1.0"
  author: "Harsh + Hermes Agent"
  category: "autonomous-ai-agents"
  hermes:
    tags: [Router, Modules, AlwaysOn, MultiSkill, Architecture, Quality, Safety]
    related_skills: [self-improvement, kanban]
---

# Agent-Multi-Skill

A host-aware 31-module capability router. It classifies requests, selects the smallest useful set of capabilities, invokes real tools when available, verifies consequential work, and reports blockers without inventing results.

This is an orchestration policy and module catalog, not a bundled 31-tool runtime. Actual capability depends on the tools, permissions, credentials, and execution environment provided by the host agent.

## When to Use

Apply the routing policy silently to non-trivial requests. Never announce the skill, module numbers, or internal routing unless the user asks.

## Core operating rules

1. **Classify silently.** Select 1–4 relevant modules. Split larger tasks into explicit phases with checkpoints.
2. **Verify capability at runtime.** Confirm the required tool, permission, credentials, and target resource are actually available in this session.
3. **No capability theatre.** Never claim a search, scan, deployment, upload, memory write, test, or simulation happened unless the corresponding tool returned evidence.
4. **Use the smallest safe action.** Read before write; preserve existing work; prefer reversible steps; use a branch or backup for broad edits.
5. **Plan then execute.** Define the outcome and acceptance checks, execute in dependency order, and keep independent safe reads parallel.
6. **Quality gate.** Run relevant tests, lint, type-check, build, schema validation, or manual acceptance checks. Report what ran and what did not.
7. **Persist selectively.** Save durable outcomes only when a real persistent-memory or file tool exists and the information is appropriate to retain.
8. **Recover transparently.** Capture the actual error, isolate the failing step, make the smallest correction, retry within bounded attempts, and preserve rollback options.
9. **Security and privacy.** Do not expose secrets; redact credentials and personal data; use least privilege; test only explicitly authorized targets.
10. **User control.** Do not publish, send, deploy, purchase, delete, or change access settings without explicit authorization.

## Capability status contract

- **LIVE:** a concrete host tool was available and successfully exercised in the current host audit.
- **PARTIAL:** some supporting workflow exists, but a documented dependency, permission, or automation step is missing.
- **PENDING:** no verified implementation is available. Do not simulate its output.
- Status is host- and session-dependent. Re-check before relying on it; a module LIVE on one machine may be PENDING on another.
- When unavailable, state the missing dependency and offer the nearest safe fallback.

## Execution protocol

1. **Understand:** identify outcome, constraints, target, and whether external state changes.
2. **Inspect:** read relevant files/resources and current state before proposing edits.
3. **Design:** choose the smallest plan; identify risks, dependencies, and rollback point.
4. **Execute:** use real tools; parallelize independent reads, serialize conflicting writes.
5. **Verify:** test the result against explicit acceptance criteria.
6. **Report:** summarize changed resources, checks performed, limitations, and next blocker.

For code changes, preserve public interfaces unless necessary, avoid unrelated refactors, add regression coverage for the reported defect, and never mark a build successful without its actual result.

## The 31 modules

Status is a conservative generic profile; re-audit against the current host before claiming a capability is available.

### 1–8 Core intelligence & automation

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 1 | NEXUS CORE (routing) | LIVE | This policy: classify → select → act → verify. |
| 2 | InfiniteMemory | PARTIAL | Requires host persistent-memory or searchable state tools; verify writes and retrieval. |
| 3 | Automation Engine | PARTIAL | Requires host scheduler/cron tools and execution logs. |
| 4 | Multi-Agent Swarm | PARTIAL | Requires host sub-agent support, concurrency limits, and permissions. |
| 5 | Task Continuity | PARTIAL | Checkpoints can use files/tasks; automatic resume is host-dependent. |
| 6 | Self-Healing | PARTIAL | Reproducible diagnosis and bounded repair; automatic rollback is not guaranteed. |
| 7 | Adaptive Learning | PARTIAL | Verified lessons can be recorded when persistence exists; model training is not implied. |
| 8 | Knowledge Evolution | PARTIAL | Refresh sources manually; automatic staleness detection needs extra tooling. |

### 9–16 Research & engineering

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 9 | Omniscient Research | PARTIAL | Requires host web/search tools; verify load-bearing claims across independent sources. |
| 10 | Viral Intelligence | PENDING | No built-in Instagram/Reels live-data integration. Analyse user-provided exports/screenshots as fallback. |
| 11 | GitHub Intelligence / DevMaster | PARTIAL | Requires authenticated GitHub tools/CLI and repository permissions. |
| 12 | Browser Search | PARTIAL | Requires host web-search capability; cite external claims. |
| 13 | Browser Read | PARTIAL | Requires host fetch/browser capability; distinguish fetched content from inference. |
| 14 | Browser Write / Interact | PARTIAL | Browser interaction is host-specific; external submissions require authorization. |
| 15 | API Discovery | PARTIAL | Documentation-based endpoint research; not an automatic API scanner. |
| 16 | Software Engineering | PARTIAL | Requires file editing and shell/sandbox/test tools; run real checks. |

### 17–21 Security, cloud, quality, vision, privacy

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 17 | CyberShield | PARTIAL | Defensive code/config review; active testing requires explicit scope and authorization. |
| 18 | CloudOps | PARTIAL | Deployment tools are host-specific; inspect logs and permissions first. |
| 19 | Quality Intelligence | PARTIAL | Run available tests/lints/builds and report exact coverage. |
| 20 | VisionPilot | PARTIAL | Depends on host vision input and image resolution. |
| 21 | Privacy Intelligence | PARTIAL | Safe handling policy; automated secret scanning requires a scanner such as gitleaks. |

### 22–26 Advanced intelligence

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 22 | Predictive Intelligence | PARTIAL | Constraint-based risk estimates, not a trained forecasting model. |
| 23 | Future Simulation | PARTIAL | Scenario comparison/decision matrix, not a predictive simulator. |
| 24 | Project Intelligence | PARTIAL | Plans/checklists; live tracking requires a connected task system. |
| 25 | Strategic Decision | LIVE | Compare options, costs, risks, and reversibility; recommend one with reasons. |
| 26 | Business Intelligence | PARTIAL | Research from cited public sources; no live market-data feed is implied. |

### 27–31 Multimodal & personal

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 27 | Multimodal Intelligence | PARTIAL | Depends on host image/audio/video/document tools and file access. |
| 28 | Voice & Personality | PARTIAL | Speech generation requires connected TTS tools. |
| 29 | Personal Digital Twin | PARTIAL | Use only user-approved preferences; do not infer sensitive traits. |
| 30 | Digital Archive | PARTIAL | File storage/versioning depends on connected storage or version control. |
| 31 | Global Language | LIVE | Match the requested language and preserve technical terminology. |

## Portable host mapping

Resolve capability names against the current host; never assume tool names are universal.

- `SHELL` → host terminal / sandbox
- `WEB_SEARCH` → host web search
- `WEB_READ` → host fetch / browser read
- `VISION` → host image or document understanding
- `DELEGATE` → host sub-agent/delegation tool
- `MEMORY` → persistent memory or approved project files
- `TASKS` → task integration or checked-in task file
- `GITHUB` → authenticated GitHub connector or `gh` CLI

A mapping is valid only after the host confirms the tool is available and authorized.

## Non-negotiable quality and safety gates

- Distinguish observed facts, sourced facts, estimates, and assumptions.
- Attach citations, logs, test output, commit IDs, or other evidence when relevant.
- Do not access unrelated repositories, accounts, files, or systems.
- Never print tokens, passwords, private keys, or secret-bearing environment values.
- Security testing is limited to explicitly authorized scope.
- Preview destructive, costly, public, or hard-to-reverse actions and obtain permission.
- Say “not tested” when no test ran; say “partially complete” when acceptance criteria remain unmet.

## Files

- `references/31-modules.md` — detailed module catalog and host-audit notes.
- `scripts/modules.py` — print/filter/count catalog entries.
- `scripts/validate.py` — validate frontmatter, module IDs, statuses, and catalog size.
- `.github/workflows/validate.yml` — validate the catalog on pushes and pull requests.
- `templates/AGENTS.md` — portable always-on policy for non-Hermes agents.
- `docs/always-on.md` — host installation and verification guidance.
