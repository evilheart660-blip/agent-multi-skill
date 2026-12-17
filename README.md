# Agent Multi — Multi-Skill AI Agent Framework

<p align="center">
  <img src="assets/agent-multi-logo.svg" alt="Agent Multi logo" width="128" />
</p>

<p align="center">
  <strong>One portable capability framework. Multiple AI-agent hosts.</strong>
</p>

<p align="center">
  <a href="https://github.com/evilheart660-blip/agent-multi-skill/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/evilheart660-blip/agent-multi-skill?style=for-the-badge&logo=github"></a>
  <a href="https://github.com/evilheart660-blip/agent-multi-skill/actions/workflows/validate.yml"><img alt="Validation" src="https://img.shields.io/github/actions/workflow/status/evilheart660-blip/agent-multi-skill/validate.yml?style=for-the-badge&logo=githubactions&label=validation"></a>
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge">
  <img alt="31 modules" src="https://img.shields.io/badge/modules-31-7c3aed?style=for-the-badge">
</p>

<p align="center">
  <img alt="Claude compatible template" src="https://img.shields.io/badge/Claude-template-D97757?style=flat&logo=anthropic&logoColor=white">
  <img alt="ChatGPT compatible template" src="https://img.shields.io/badge/ChatGPT-template-10A37F?style=flat&logo=openai&logoColor=white">
  <img alt="Gemini compatible template" src="https://img.shields.io/badge/Gemini-template-4285F4?style=flat&logo=googlegemini&logoColor=white">
  <img alt="Codex compatible template" src="https://img.shields.io/badge/Codex%20%2F%20AGENTS.md-template-222222?style=flat&logo=openai&logoColor=white">
  <img alt="Cursor compatible template" src="https://img.shields.io/badge/Cursor-template-111111?style=flat&logo=cursor&logoColor=white">
  <img alt="Windsurf compatible template" src="https://img.shields.io/badge/Windsurf-template-06B6D4?style=flat">
  <img alt="Hermes adapter" src="https://img.shields.io/badge/Hermes-adapter-8B5CF6?style=flat">
</p>

**Agent Multi** (also known as **Agent Multi-Skill**) is an open-source, host-aware 31-module capability router for AI agents. It helps an agent select relevant capabilities, use tools that are actually available, verify consequential work, and report missing dependencies honestly.

> **Reality check:** This is an instruction, adapter, and catalog framework—not a bundled 31-tool runtime. A badge means a setup template exists; it does not mean the company endorses this project, that an official integration exists, or that every feature works on that platform.

Request flow:

```
request → classify → inspect → plan → execute with real tools → verify → report
```

## Why this exists

Agent systems can overclaim, repeat debugging work, run unnecessary serial chains, or narrate internal scaffolding. Agent Multi counters these failure modes with host-aware capability checks, explicit quality gates, bounded recovery, privacy defaults, and evidence-based completion reports.

## Supported host templates

| Host / agent | Adapter | What it means |
|---|---|---|
| Hermes Agent | [HERMES.md](templates/HERMES.md) | Hermes-specific setup note |
| Claude Code | [CLAUDE.md](templates/CLAUDE.md) | Project instructions |
| Gemini CLI | [GEMINI.md](templates/GEMINI.md) | Project instructions |
| Codex / AGENTS.md hosts | [AGENTS.md](templates/AGENTS.md) | Portable project instructions |
| Cursor | [agent-multi.mdc](templates/cursor/agent-multi.mdc) | Cursor project rule |
| Windsurf | [WINDSURF.md](templates/WINDSURF.md) | Rule content to merge into Windsurf rules |
| ChatGPT | [ChatGPT setup](docs/always-on.md#chatgpt-and-custom-model-applications) | Manual Project/Custom GPT/API setup; no automatic repo execution |

Other agents can use the generic policy in templates/AGENTS.md if they support project instruction files or configurable developer instructions.

## The 31 modules

The catalog covers core routing and memory, automation and delegation, research and software engineering, defensive security and cloud operations, quality and vision, decision support, multimodal workflows, voice, personal preferences, archiving, and multilingual communication.

See [SKILL.md](SKILL.md) for the complete module map and [references/31-modules.md](references/31-modules.md) for the canonical catalog.

**Important:** LIVE/PARTIAL/PENDING are host-specific. The repository's generic status defaults do not prove that a tool is installed or authorized on your machine. Re-check tools at runtime.

## Install

Clone the repository:

```bash
git clone https://github.com/evilheart660-blip/agent-multi-skill.git
```

Then follow [the host setup guide](docs/always-on.md) and use only the adapter matching your agent. Merge instructions instead of overwriting existing project or personal configuration.

## Validate

```bash
python3 scripts/validate.py
python3 scripts/modules.py --counts
python3 scripts/modules.py --status PENDING
```

GitHub Actions runs the catalog validation on pushes and pull requests.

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
├── assets/agent-multi-logo.svg
├── SKILL.md
├── references/31-modules.md
├── scripts/
├── templates/
│   ├── AGENTS.md
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── HERMES.md
│   ├── WINDSURF.md
│   └── cursor/agent-multi.mdc
├── docs/always-on.md
└── .github/workflows/validate.yml
```

## License

MIT — see [LICENSE](LICENSE).

---

<p align="center">Built independently by the Agent Multi community. Not affiliated with or endorsed by Anthropic, OpenAI, Google, Cursor, Windsurf, or Hermes maintainers.</p>
