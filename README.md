# Agent Multi — Multi-Skill AI Agent Framework

**Agent Multi** (also known as **Agent Multi-Skill**) is an open-source, 31-module capability router for AI agents. It helps an AI agent select relevant skills and tools for a request, act only when a real capability is available, and clearly report what is LIVE, PARTIAL, or PENDING.

If you are searching for an **Agent Multi** framework, a **multi-skill AI agent**, or an **AI agent capability router**, this project provides a portable starting point for Hermes, Claude Code, Codex, Cursor, Gemini CLI, and other tools that read `AGENTS.md`.

Drop one file in. Your agent starts classifying every request against 31 modules, uses the tool it actually has, and tells you plainly when something isn't wired up instead of inventing a result.

```
request → classify (1–4 modules) → use the LIVE tool → persist the outcome
```

---

## Why this exists

Most agent "skill packs" are prompt bundles you have to remember to invoke. The failure mode
isn't that agents can't do the work — it's that they:

- **overclaim** — write a market report with no market data, or a "security scan" that never ran
- **re-derive** — pay the same debugging cost every session because nothing was written down
- **sprawl** — run a nine-step serial chain when three of the steps were independent
- **announce** — narrate their own scaffolding instead of doing the task

Agent-Multi-Skill fixes that with one idea: **every module carries an honest status.**
`LIVE` means a real tool backs it. `PARTIAL` means name what's missing. `PENDING` means
decline and offer a fallback. An agent that knows what it *can't* do is worth more than one
that claims everything.

---

## The 31 modules

### 1 · Core Intelligence & Automation

| # | Module | What it does | Status |
|---|--------|--------------|--------|
| 1 | **NEXUS CORE** | Central router — understands the request, selects modules | LIVE |
| 2 | **InfiniteMemory** | Persistent memory, saved and searched | LIVE |
| 3 | **Automation Engine** | Scheduled tasks on an interval | LIVE |
| 4 | **Multi-Agent Swarm** | Splits complex work across specialist agents | LIVE |
| 5 | **Task Continuity** | Checkpoints so incomplete work resumes | LIVE |
| 6 | **Self-Healing** | Diagnoses errors, proposes safe fixes and rollback | PARTIAL |
| 7 | **Adaptive Learning** | Improves workflows from verified outcomes | LIVE |
| 8 | **Knowledge Evolution** | Organises knowledge, flags stale information | PARTIAL |

### 2 · Research, Web & Engineering

| # | Module | What it does | Status |
|---|--------|--------------|--------|
| 9 | **Omniscient Research** | Deep research across multiple verified sources | LIVE |
| 10 | **Viral Intelligence** | Trending topics, hashtags, viral content research | PENDING |
| 11 | **GitHub Intelligence / DevMaster** | Repos, code, releases, issues | LIVE |
| 12 | **Browser Search** | Live web search and discovery | LIVE |
| 13 | **Browser Read** | Extract and compare page content | LIVE |
| 14 | **Browser Write / Interact** | Permitted browser actions and forms | LIVE |
| 15 | **API Discovery** | Identify endpoints and integrations | PARTIAL |
| 16 | **Software Engineering** | Code analysis, debugging, testing | LIVE |

### 3 · Security, Cloud, Quality, Vision, Privacy

| # | Module | What it does | Status |
|---|--------|--------------|--------|
| 17 | **CyberShield** | Defensive security checks and risk identification | PARTIAL |
| 18 | **CloudOps Intelligence** | Deployment, backup, troubleshooting | LIVE |
| 19 | **Quality Intelligence** | Tests, output and error auditing | LIVE |
| 20 | **VisionPilot** | Understands screenshots and visual interfaces | LIVE |
| 21 | **Privacy Intelligence** | Credentials, permissions, sensitive data | PARTIAL |

### 4 · Advanced Intelligence

| # | Module | What it does | Status |
|---|--------|--------------|--------|
| 22 | **Predictive Intelligence** | Identifies likely blockers and future problems | PARTIAL |
| 23 | **Future Simulation** | Compares possible outcomes of decisions | PARTIAL |
| 24 | **Project Intelligence** | Deadlines, dependencies, progress | LIVE |
| 25 | **Strategic Decision Engine** | Costs, benefits, alternatives | LIVE |
| 26 | **Business Intelligence** | Competitors, products, monetization research | PARTIAL |

### 5 · Multimodal & Personal Intelligence

| # | Module | What it does | Status |
|---|--------|--------------|--------|
| 27 | **Multimodal Intelligence** | Images, audio, video, documents | LIVE |
| 28 | **Voice & Personality Engine** | Scripts, voice generation, consistent tone | LIVE |
| 29 | **Personal Digital Twin** | Approved preferences drive assistance | LIVE |
| 30 | **Digital Archive** | Files, versions, project resources | PARTIAL |
| 31 | **Global Language Intelligence** | Understand, translate, communicate | LIVE |

**21 LIVE · 9 PARTIAL · 1 PENDING** — run `python3 scripts/modules.py --counts` to audit
your own host.

---

## Install

### Hermes

```bash
git clone https://github.com/evilheart660-blip/agent-multi-skill.git
cp -r agent-multi-skill ~/.hermes/skills/autonomous-ai-agents/
```

Then append the always-on block to `~/.hermes/SOUL.md` (see
[`docs/always-on.md`](docs/always-on.md)) so it applies to every turn, not just when the
skill name is mentioned.

### Claude Code

```bash
curl -o ~/.claude/CLAUDE.md \
  https://raw.githubusercontent.com/evilheart660-blip/agent-multi-skill/main/templates/AGENTS.md
```

### Codex / Cursor / Gemini CLI / anything else

Copy [`templates/AGENTS.md`](templates/AGENTS.md) into the repo root. It uses capability
names, not tool names, so each host resolves them with its own tooling.

### Audit your host

```bash
python3 scripts/modules.py            # all 31
python3 scripts/modules.py --status PENDING
python3 scripts/modules.py --group 5
python3 scripts/modules.py --search voice
```

---

## What "status" actually means

This is the part that makes the system honest, so it deserves the space:

- **PENDING** — there is no tool. Module 10 (Viral Intelligence) needs an Instagram API
  that this project doesn't have. Asking for "trending reels right now" returns a refusal
  plus a fallback (paste screenshots, I'll analyse those), never a fabricated trend list.
- **PARTIAL** — something works, and the file says exactly how far. Module 23 (Future
  Simulation) produces a decision matrix with cost/risk/reversibility columns. That is not
  a simulation engine, and the agent says which one it produced.
- **LIVE** — a real tool is behind it. Module 19 (Quality) means the artifact was actually
  executed and audited against acceptance criteria, not that it looks finished.

Statuses are per-host. A module with no host mapping is PENDING *on that host* — it is not
a bug in the module.

---

## Design rules

1. **Classify before acting.** Every real request belongs to 1–4 modules. Five or more is a
   signal to split or delegate.
2. **Never perform a PENDING module silently.** Say which is unavailable and what the
   fallback is. A refusal is cheap; a fabricated report is expensive.
3. **Chain, don't sprawl.** The normal chain is
   `9 Research → 25 Decision → 16 Build → 19 Quality → 2 Memory`.
4. **Persist outcomes.** A reusable result gets written down, or it re-costs next session.
5. **Parallel by default.** Independent work goes to concurrent sub-agents, not a queue.
6. **Zero ceremony.** Never announce the routing. The behaviour should be visible; the
   mechanism should not.

---

## Repo layout

```
agent-multi-skill/
├── SKILL.md                    # Hermes skill (frontmatter + full module table)
├── references/
│   └── 31-modules.md           # verbatim catalog + status audit (single source of truth)
├── scripts/
│   └── modules.py              # parse/filter/count the table
├── templates/
│   └── AGENTS.md               # portable always-on block for non-Hermes agents
└── docs/
    └── always-on.md            # how to wire it into SOUL.md / CLAUDE.md / AGENTS.md
```

---

## Extending

Add a module: append a row to `references/31-modules.md` and the matching row in
`SKILL.md`, then run `scripts/modules.py --counts` to confirm it parses. The parser is
regex-based on `| num | name | desc | STATUS |`, so keep the column shape.

Promote a module from PENDING to LIVE: change the row **and** add the actual tool mapping to
the "Backing reality" column. If the tool isn't installed, it stays PENDING.

---

## License

MIT — see [LICENSE](LICENSE).

Built to be forked. If your host has a tool this file calls PENDING, wire it up and send the
status change back.


## Video-editing specialist extension

This repository also includes a focused automotive-film workflow skill. It is an instruction set and production checklist, not an editor or a bundled installer.

- [Automotive Cinematic Video skill](skills/automotive-cinematic-video/SKILL.md)
- [Video-editing environment and capability audit](docs/video-editing-audit.md)
- [Read-only workstation preflight](scripts/preflight.py)

Install the specialist skill separately in a compatible agent host; see [INSTALL.md](INSTALL.md). Keep source footage, licensed LUTs, music, caches and rendered masters outside Git unless their licences and repository policy explicitly allow them.
