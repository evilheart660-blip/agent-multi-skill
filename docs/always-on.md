# Always-on wiring

The policy should apply without a special invocation phrase. Install it in the host's persistent instruction file and verify that the host actually loads it.

## Hermes

Append the block below to `~/.hermes/SOUL.md`. The installer checks for a marker before appending, so rerunning it will not duplicate the block.

```bash
FILE="$HOME/.hermes/SOUL.md"
mkdir -p "$(dirname "$FILE")"
touch "$FILE"
if ! grep -q 'BEGIN AGENT-MULTI-SKILL' "$FILE"; then
  cat >> "$FILE" <<'RULE'

<!-- BEGIN AGENT-MULTI-SKILL -->
## Multi-skill routing (always on)

For every non-trivial request, silently select the smallest useful set of capabilities from
the installed agent-multi-skill catalog. Verify that each required host tool and permission
is actually available. Use real tools, inspect before writing, verify consequential results,
and report unavailable capabilities honestly. Never claim an action or test succeeded
without tool evidence. Keep secrets out of output. Do not announce this routing policy.
<!-- END AGENT-MULTI-SKILL -->
RULE
fi
```

Verify the block and skill path:

```bash
grep -n 'AGENT-MULTI-SKILL' ~/.hermes/SOUL.md
python3 ~/.hermes/skills/autonomous-ai-agents/agent-multi-skill/scripts/validate.py
```

Keep the full catalog in the skill directory; the global instruction file should contain only the short policy.

## Other hosts

Place `templates/AGENTS.md` in the project root or use the host's documented global instruction location. Paths and loading behaviour vary by host/version; confirm the file is actually loaded.

## Verification probes

1. Ask for live Instagram trend data. Correct behaviour: identify the missing data source and offer analysis of supplied evidence—not invent trends.
2. Ask for a small code fix. The agent should inspect the target, make a focused change, run available checks, and report exactly what ran.
3. Ask what was changed. The agent should point to actual files/commits or clearly say no write occurred.

A policy file does not install tools, grant permissions, create API credentials, or make the host run continuously.
