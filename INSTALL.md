# Install Agent-Multi-Skill

## Hermes

```bash
set -eu
DEST="$HOME/.hermes/skills/autonomous-ai-agents/agent-multi-skill"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone --depth 1 https://github.com/evilheart660-blip/agent-multi-skill.git "$TMP/repo"
mkdir -p "$(dirname "$DEST")"
if [ -d "$DEST" ]; then
  cp -a "$DEST" "$DEST.backup.$(date +%Y%m%d%H%M%S)"
fi
cp -a "$TMP/repo" "$DEST"
python3 "$DEST/scripts/validate.py"
```

Then add the short always-on policy to `~/.hermes/SOUL.md` using the idempotent instructions in [docs/always-on.md](docs/always-on.md).

## Other instruction-file hosts

Copy [templates/AGENTS.md](templates/AGENTS.md) into the project root or the host's documented global instruction location. Confirm that the host loads the file; a file existing on disk does not prove it is active.

## Validate the catalog

```bash
python3 scripts/validate.py
python3 scripts/modules.py --counts
python3 scripts/modules.py --status PENDING
```

The validator checks frontmatter placement, all 31 unique module IDs, allowed statuses, and expected module count. Status counts are generic defaults, not installed runtime capabilities.

## Uninstall

```bash
rm -rf "$HOME/.hermes/skills/autonomous-ai-agents/agent-multi-skill"
```

Remove only the marked Agent-Multi-Skill block from `~/.hermes/SOUL.md`; preserve the rest of that file.
