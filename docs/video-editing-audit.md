# Video-editing extension: repository audit

Audit scope: public `main` branch, including the root router, README, installation guide, automotive specialist skill, preflight script and GitHub Actions workflow.

## What this repository provides

- A 31-module, agent-capability routing framework.
- An optional automotive-cinematic editing skill with guidance for ingest, editorial, retiming, VFX, colour/LUT handling, sound design, finishing and quality control.
- A read-only workstation inventory script.
- A GitHub Actions job that runs repository checks and the inventory script on a temporary Ubuntu runner.

## What it does not provide

- It is not a desktop video editor or a persistent GPU workstation.
- The preflight script does not install software. It checks whether selected executables are discoverable on the machine where it runs.
- A successful GitHub Actions run verifies the CI runner only; it does not verify the user's own editing computer.
- No paid editor licence, proprietary plugin, LUT pack, music licence, footage or render farm is bundled.
- A successful preflight is not a full render/playback test.

## Findings and repository fixes

1. The automotive specialist skill existed but was absent from the README's main repository map and was not explained in the install guide. The README and install guide now expose it and distinguish it from the 31-module router.
2. The CI workflow previously ran only the preflight script. It now runs dependency-free repository integrity tests first.
3. Portable agent instructions now point to the automotive specialist skill when that file is available, without implying that the required applications or assets are installed.

## Remaining verification boundary

The CI job can validate repository structure and the script's execution in its runner. To certify an actual workstation, run `python3 scripts/preflight.py` on that workstation, then perform a short real-media test render and inspect the resulting file with `ffprobe` and playback. Do not label a machine, app or render as verified before those checks complete.

## Production safeguards

- Preserve camera originals; work from proxies or non-destructive project files.
- Keep large media, caches, private LUTs, credentials and final renders out of Git unless explicitly authorised and licence-compatible.
- Record application versions, source/asset licences, export settings and QC results for each delivery.
- Treat optical-flow, tracking, stabilisation, colour transforms and audio sync as visual QC checkpoints, not automatic guarantees.
