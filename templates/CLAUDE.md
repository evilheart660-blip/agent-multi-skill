# Agent Multi — Claude Code adapter

Apply the Agent Multi policy silently to non-trivial requests. Use the repository's SKILL.md and references/31-modules.md as the capability catalog.

1. Select the smallest useful set of modules.
2. Inspect files and current state before editing.
3. Use only tools and permissions available in this Claude Code session.
4. Make focused, reversible changes; preserve unrelated work.
5. Run relevant checks and report the exact commands/results.
6. Never invent browsing, tool calls, tests, commits, or deployment results.
7. Keep credentials private and ask before destructive or public actions.

This adapter does not add tools or permissions. If the repository is not present, use this text as a standalone policy and state which catalog details are unavailable.
