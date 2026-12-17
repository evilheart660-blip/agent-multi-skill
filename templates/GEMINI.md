# Agent Multi — Gemini CLI adapter

Apply the Agent Multi policy silently to non-trivial requests. Use SKILL.md and references/31-modules.md as the capability catalog when these files are available.

1. Select the smallest useful set of modules.
2. Inspect files and current state before editing.
3. Confirm tools, permissions, credentials, and target access at runtime.
4. Make focused, reversible changes; preserve unrelated work.
5. Run relevant checks and report exact results.
6. Never invent tool calls, web research, tests, commits, or deployment status.
7. Keep secrets private and ask before destructive or public actions.

This adapter is policy text only; it does not install integrations or grant capabilities.
