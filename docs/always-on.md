# Host setup guide

Agent Multi is portable policy and a module catalog. It does not install tools, grant permissions, or force an agent to stay running. Use the adapter that matches the agent you actually run.

## Install the skill files

Keep the complete repository in the host's supported skills or project-instructions location. Then add the matching short adapter below. Confirm the host loads both files before relying on the policy.

## Hermes Agent

Use Hermes' documented skill directory for the repository. Add the short routing note from [the Hermes adapter](../templates/HERMES.md) to the persistent Hermes instruction area using Hermes' own configuration workflow. Do not overwrite existing personal instructions.

## Claude Code

Copy [CLAUDE.md](../templates/CLAUDE.md) into the project root, or merge its contents into the existing CLAUDE.md. Keep existing project guidance.

## Gemini CLI

Copy [GEMINI.md](../templates/GEMINI.md) into the project root, or merge it into the existing GEMINI.md.

## Codex and other AGENTS.md hosts

Copy [AGENTS.md](../templates/AGENTS.md) into the project root, or merge it into the existing file. Codex-style tools commonly discover this filename, but verify the behaviour for your installed version.

## Cursor

Copy [agent-multi.mdc](../templates/cursor/agent-multi.mdc) into the .cursor/rules/ folder. Check the rule's activation setting in Cursor.

## Windsurf

Merge [the Windsurf adapter](../templates/WINDSURF.md) into the project's existing Windsurf rules file. Preserve existing rules.

## ChatGPT and custom model applications

ChatGPT does not automatically execute a GitHub repository as an agent skill just because the repository is public. For a Custom GPT or Project, add the policy text and the relevant catalog/reference files through that product's supported configuration or knowledge-file interface. For an application using an OpenAI-compatible API, place the policy in the appropriate developer-instruction field and expose tools separately.

## Verification probes

1. Ask the agent to inspect a small file and propose a minimal change. It should inspect first and identify the checks it can run.
2. Ask it to find current information. It should use an actual search capability or state that none is connected.
3. Ask what it changed. It should point to real files, commits, or tool results.

A policy file does not create credentials, install integrations, grant permissions, or provide continuous background execution. LIVE/PARTIAL/PENDING status must be checked against each host at runtime.
