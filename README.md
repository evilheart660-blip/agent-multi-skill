# Agent Multi — Multi-Skill AI Agent Framework

**Agent Multi** (also known as **Agent Multi-Skill**) is an open-source, host-aware 31-module capability router for AI agents. It helps an agent select relevant capabilities, use tools that are actually available, verify consequential work, and report missing dependencies honestly.

It is an instruction and catalog framework—not a bundled 31-tool runtime. Real capability depends on the host agent, connected tools, permissions, credentials, and execution environment.

Request flow:

```
request → classify → inspect → plan → execute with real tools → verify → report
```

## Why this exists

Agent systems can overclaim, repeat debugging work, run unnecessary serial chains, or narrate internal scaffolding. Agent Multi counters these failure modes with host-aware capability checks, explicit quality gates, bounded recovery, privacy defaults, and evidence-based completion reports.

## The 31 modules

The catalog covers core routing and memory, automation and delegation, research and software engineering, defensive security and cloud operations, quality and vision, decision support, multimodal workflows, voice, personal preferences, archiving, and multilingual communication.

See [SKILL.md](SKILL.md) for the complete module map and [references/31-modules.md](references/31-modules.md) for the canonical catalog.

**Important:** LIVE/PARTIAL/PENDING are host-specific. The repository's generic status defaults do not prove that a tool is installed or authorized on your machine. Re-check tools at runtime.

## Install

### Hermes

```bash
git clone https://github.com/evilheart660-blip/agent-multi-skill.git
cp -r agent-multi-skill ~/.hermes/skills/autonomous-ai-agents/
```

Then add the short always-on block from [docs/always-on.md](docs/always-on.md) to the host's persistent instruction file. The skill file alone may load only when explicitly invoked, depending on the host.

### Other compatible agents

Copy [templates/AGENTS.md](templates/AGENTS.md) into the project root or the host's documented global instruction location. Verify that the host loads it.

## Validate

```bash
python3 scripts/validate.py
python3 scripts/modules.py --counts
python3 scripts/modules.py --status PENDING
```

The validator checks frontmatter placement, all 31 unique module IDs, allowed statuses, and expected catalog size. GitHub Actions runs the same validation on pushes and pull requests.

## Operating guarantees

1. Classify silently and choose the smallest useful capability set.
2. Inspect before editing; preserve unrelated work.
3. Never fabricate tool output, citations, tests, scans, uploads, or deployment status.
4. Use reversible operations and keep rollback options for broad changes.
5. Verify work against acceptance criteria and report exactly what ran.
6. Keep secrets private and security testing within explicitly authorized scope.
7. Ask before destructive, costly, public, or hard-to-reverse external actions.

## Repo layout

```
agent-multi-skill/
├── SKILL.md
├── references/31-modules.md
├── scripts/modules.py
├── scripts/validate.py
├── templates/AGENTS.md
├── docs/always-on.md
└── .github/workflows/validate.yml
```

## License

MIT — see [LICENSE](LICENSE).
