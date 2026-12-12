---
name: agent-multi-skill
description: "Always-on 31-module capability router for any agent."
version: 1.0.0
author: Harsh + Hermes Agent
category: autonomous-ai-agents
license: MIT
metadata:
  hermes:
    tags: [Router, Modules, AlwaysOn, MultiSkill, Architecture]
    related_skills: [self-improvement, kanban]
---

# Agent-Multi-Skill

A 31-module capability map that any agent loads **ambiently** — no invocation phrase,
no "run this skill" text. It runs on every request as routing policy: classify the
request into one or more modules, use the module's real tool if it is LIVE, and say so
plainly when a module is PENDING instead of faking it.

This is deliberately agent-agnostic. The catalog names *capabilities*, not tool names,
so the same text works in Hermes, Claude Code, Codex, Cursor, Gemini CLI or anything
that reads `AGENTS.md`. Hermes-specific tools are mapped in the table below.

## When to Use

Always. This file is policy, not a procedure. Never announce it, never say "loading
Agent-Multi-Skill", never quote module numbers at the user. The user asked for no run
text — the behaviour should be visible, the mechanism should not.

Trigger for *reading* it: starting work on a non-trivial request, or when a task spans
more than one discipline (research + build + verify).

## Core rules

1. **Classify before acting.** Every real request belongs to 1–4 modules. Name them
   silently, then work module by module. A request touching 5+ modules is a sign the
   task should be split or delegated.
2. **Never perform a PENDING module silently.** If a module's backing tool is missing,
   say which module is unavailable and what the fallback is. Fabricating a market
   report, a security scan or a simulation is worse than declining it.
3. **Chain, don't sprawl.** The normal chain is: `9 Research → 25 Decision → 16 Build →
   19 Quality → 2 Memory`. Long chains get a kanban card (5, 24) rather than one long
   turn.
4. **Persist outcomes to module 2.** A module that produced a reusable result writes it
   down (memory, skill, lessons log, or archive) — otherwise it re-costs next session.
5. **Parallel by default.** Independent work across modules goes to concurrent
   sub-agents (4), not a serial queue.

## The 31 modules

Status key: **LIVE** = a real tool works today · **PARTIAL** = partial coverage, name
what's missing · **PENDING** = no backing tool, decline honestly.

### 1–8 Core intelligence & automation

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 1 | NEXUS CORE (routing) | LIVE | This file. Classify → pick modules → act. |
| 2 | InfiniteMemory | LIVE | `memory` tool for standing facts; `~/.hermes/state.db` FTS for transcripts; skills for procedures. Budget is capped — consolidate, don't append forever. |
| 3 | Automation Engine | LIVE | Cron jobs (`~/.hermes/cron/jobs.json`, `hermes cron`); sandbox cron for build jobs. |
| 4 | Multi-Agent Swarm | LIVE | `delegate_task` — up to 10 concurrent children, each with own context, plus steer/stop/continue. |
| 5 | Task Continuity | LIVE | Kanban board + `state.db` session replay; resume by reading the card, not by re-deriving. |
| 6 | Self-Healing | PARTIAL | `diagnosing-bugs` skill + reproducibility loop. No automatic rollback engine — rollback is manual (`git`, `jj`). |
| 7 | Adaptive Learning | LIVE | `self-improvement` skill → `~/.hermes/LESSONS.jsonl`; search before re-entering a buggy area. |
| 8 | Knowledge Evolution | PARTIAL | `~/github_knowledge/` repo KB, refreshed per project. No automatic staleness detector — refresh is a manual step. |

### 9–15 Research & web

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 9 | Omniscient Research | LIVE | `web_search` + `web_fetch` + sub-agents for parallel source gathering. Verify across 2+ sources for anything load-bearing. |
| 10 | Viral Intelligence | PENDING | No Instagram/Reels API access. Trend claims would be invented. Say so; offer manual-input flow instead. |
| 11 | GitHub Intelligence | LIVE | `gh` CLI, `~/github_knowledge/scripts/gh_search.sh`, `gh search repos/code/issues`, releases API. License + activity check before recommending. |
| 12 | Browser Search | LIVE | `web_search` with `site:`/`filetype:` operators. |
| 13 | Browser Read | LIVE | `web_fetch` (multi-URL, per-page char budget). |
| 14 | Browser Write | LIVE | `agent-browser` / puppeteer-core with chromium. Read-only by default — never submit a form without explicit permission. |
| 15 | API Discovery | PARTIAL | Search + docs reading works; there is no endpoint scanner. Declare that it is research, not discovery. |
| 16 | Software Engineering | LIVE | Shell, file edit/patch, sandbox build+test, `coding-standards` + `diagnosing-bugs` skills. All execution in the sandbox. |

### 17–21 Security, cloud, quality, vision, privacy

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 17 | CyberShield | PARTIAL | Defensive review + `reverse-engineer-anything` skills exist. No scanner suite — state that plainly, and require explicit authorization scope before any check. |
| 18 | CloudOps | LIVE | GitHub Codespace lifecycle, Vercel deploy skills, Coolify compose. Real deploys, real logs. |
| 19 | Quality Intelligence | LIVE | Run real tests/lints in the sandbox; audit output against stated acceptance criteria. Never mark done on a plausible subset. |
| 20 | VisionPilot | LIVE | `vision_analyze` on screenshots, frames, contact sheets; region crops for small text. |
| 21 | Privacy Intelligence | PARTIAL | Policy: never echo secrets, never print tokens. No automated secret scanner — offer `gitleaks` in the sandbox as the upgrade. |

### 22–26 Advanced intelligence

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 22 | Predictive Intelligence | PARTIAL | Reasoning about blockers from known constraints is real (disk, RAM, licences, quotas). Not a trained predictor — label it as estimate. |
| 23 | Future Simulation | PARTIAL | Structured option comparison (cost, risk, reversibility) — a decision matrix, not a simulation engine. Say which one it is. |
| 24 | Project Intelligence | LIVE | Kanban: cards, parents/children, priorities, runtime caps, completion contracts. |
| 25 | Strategic Decision | LIVE | Standing rule: research options, compare, **pick one**, report reasons. Ask only when money or irreversibility is involved. |
| 26 | Business Intelligence | PARTIAL | Web research on competitors/pricing works. No live market-data feed — cite sources, never invent numbers. |

### 27–31 Multimodal & personal

| # | Module | Status | Backing reality |
|---|--------|--------|-----------------|
| 27 | Multimodal Intelligence | LIVE | `vision_analyze` (images/PDF), `ffmpeg`/`ffprobe` for audio+video, HyperFrames render pipeline, document reads. |
| 28 | Voice & Personality | LIVE | `edge-tts` (hi-IN / en-IN neural, free); voice-studio scripts in the sandbox for cloning/design. Keep tone consistent with USER.md. |
| 29 | Personal Digital Twin | LIVE | `USER.md` + `MEMORY.md`: preferences, budget stance, safety gates, language mix. Act on stored preferences instead of re-asking. |
| 30 | Digital Archive | PARTIAL | Files + `~/.hermes/cache/` + git. No automatic asset versioning — offer git/jj for anything that needs history. |
| 31 | Global Language | LIVE | The model handles translation directly; user default is Hinglish for chat, English for technical artifacts. |

## Portable mapping (for non-Hermes agents)

Use capability names in the portable `AGENTS.md`; resolve them per host:

- `SHELL` → Hermes `terminal` · Claude Code `Bash` · Codex shell
- `WEB_SEARCH` → `web_search` · Codex `web_search` · plugin search
- `WEB_READ` → `web_fetch` · `WebFetch`
- `VISION` → `vision_analyze` · image input
- `DELEGATE` → `delegate_task` · Task/subagent tooling
- `MEMORY` → `memory` · `AGENTS.md`/`CLAUDE.md` conventions
- `TASKS` → `kanban_*` · markdown task files

A module that has no host mapping is PENDING on that host, not broken.

## Pitfalls

- **Do not answer "kaunse modules hain" from memory.** Read `references/31-modules.md`;
  the table above is the authority and statuses change as tools get installed.
- **Do not upgrade PARTIAL to LIVE because a similar tool exists.** Research access is
  not a market feed; a decision matrix is not a simulation.
- **Do not re-declare this skill in every reply.** Ambient policy means zero ceremony.
- **Watch the memory budget.** Module 2 is capped; when full, consolidate entries in the
  same write batch rather than dropping the new fact.

## Files

- `references/31-modules.md` — full verbatim catalog (all 31 rows, user's wording) + status audit.
- `scripts/modules.py` — print/filter the module table (`modules.py --status LIVE`).
- `templates/AGENTS.md` — portable always-on block to drop into any repo for non-Hermes agents.
- `skills/automotive-cinematic-video/SKILL.md` — optional specialist workflow; install separately when doing automotive video work.
