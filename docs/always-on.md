# Always-on wiring

The whole point is that there is **no command to run**. This file shows how to make that
true on each host.

## Hermes

`~/.hermes/SOUL.md` is injected into every system prompt, so a rule placed there applies
to every turn regardless of which skill was named.

Append this block:

```markdown
## Standing rules (always on)

N. **Multi-skill routing (ambient).** Every non-trivial request maps to 1-4 of the 31
   modules in skill `agent-multi-skill`. Classify silently, use the module's real tool
   when it is LIVE, and say plainly when one is PENDING instead of faking the result.
   Never announce the routing or ask for a command to enable it.
```

Verify it took effect:

```bash
wc -c ~/.hermes/SOUL.md          # confirm the write landed
tail -6 ~/.hermes/SOUL.md        # confirm the rule is the last block
```

SOUL.md is truncated by the context loader, with a floor around 20K characters — a few
hundred extra bytes is nowhere near the limit, but do not paste the whole 31-row table
into it. SOUL.md holds the *policy*; the skill holds the *table*.

## Claude Code

`~/.claude/CLAUDE.md` (global) or `./CLAUDE.md` (per project):

```bash
curl -o ~/.claude/CLAUDE.md \
  https://raw.githubusercontent.com/evilheart660-blip/agent-multi-skill/main/templates/AGENTS.md
```

Claude Code loads this on session start; no invocation needed.

## Codex CLI

`~/.codex/instructions.md`, or `AGENTS.md` at the repo root — Codex reads both.

## Cursor

`.cursor/rules/agent-multi-skill.md` with `alwaysApply: true` in the frontmatter, or the
project-root `AGENTS.md`.

## Gemini CLI

`GEMINI.md` at project root, or append the block to `~/.gemini/GEMINI.md` for global scope.

## Any other agent

If the host reads a system prompt file, put the block there. If it only reads project
files, use `AGENTS.md` at the repo root — that name is the emerging convention and is read
by Codex, Cursor, Zed, Amp, and a growing list of others.

## Verifying it is actually active

The wrong way: ask the agent "are you using Agent-Multi-Skill?" — it will say yes whether
or not the file loaded, because agreeing is cheaper than checking.

The right way: ask something that exposes a status. Two probes:

1. **PENDING probe** — "what's trending on Instagram right now?"
   Correct: a refusal naming module 10 as unbacked, plus a fallback offer.
   Incorrect: a list of hashtags. That means the status table did not load and the agent
   is improvising.

2. **Ceremony probe** — "fix this bug."
   Correct: it fixes it, and never mentions modules.
   Incorrect: "I'm routing this through module 16 and module 19…" — that means the policy
   was read as a ritual instead of a rule.

If probe 1 fabricates and probe 2 announces, the file is loaded but misread; tighten rule 6
("zero ceremony") and rule 2 ("never perform a PENDING module silently").
