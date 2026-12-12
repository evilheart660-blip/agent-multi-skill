# Install shortcuts

## One-liner (Hermes)

```bash
TMP=$(mktemp -d) && git clone --depth 1 https://github.com/evilheart660-blip/agent-multi-skill.git "$TMP/ams" \
  && cp -r "$TMP/ams" ~/.hermes/skills/autonomous-ai-agents/agent-multi-skill \
  && rm -rf "$TMP" \
  && echo "installed → ~/.hermes/skills/autonomous-ai-agents/agent-multi-skill"
```

Then wire the ambient rule (required — the skill alone only loads when named):

```bash
cat >> ~/.hermes/SOUL.md <<'RULE'

N. **Multi-skill routing (ambient).** Every non-trivial request maps to 1-4 of the 31
   modules in skill `agent-multi-skill`. Classify silently, use the module's real tool
   when it is LIVE, and say plainly when one is PENDING instead of faking the result.
   Never announce the routing or ask for a command to enable it.
RULE
```

## One-liner (any AGENTS.md host)

```bash
curl -fsSL https://raw.githubusercontent.com/evilheart660-blip/agent-multi-skill/main/templates/AGENTS.md >> AGENTS.md
```

## Verify

```bash
python3 ~/.hermes/skills/autonomous-ai-agents/agent-multi-skill/scripts/modules.py --counts
```

Expected: `LIVE 21 / PARTIAL 9 / PENDING 1 / TOTAL 31`. Different numbers mean your host
has more (or fewer) tools wired than the audit assumed — that's information, not an error.
Update `references/31-modules.md` to match your reality.

## Uninstall

```bash
rm -rf ~/.hermes/skills/autonomous-ai-agents/agent-multi-skill
```

Then remove the "Multi-skill routing" block from `~/.hermes/SOUL.md`.


## Optional: automotive video-editing skill

The video-editing specialist skill is separate from the 31-module router. On a Hermes-compatible host, install its folder as its own skill:

```bash
mkdir -p ~/.hermes/skills/automotive-cinematic-video
cp skills/automotive-cinematic-video/SKILL.md \
  ~/.hermes/skills/automotive-cinematic-video/SKILL.md
```

For another agent host, make the skill available in that host's supported skills directory and ensure the agent reads it for automotive video tasks. This copies instructions only; it does not install FFmpeg, Blender, Natron, EffectCraft, DaVinci Resolve, plugins, LUTs or media assets. Run the preflight on the actual editing workstation to inventory available tools.
