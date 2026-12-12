---
name: automotive-cinematic-video
description: Advanced automotive film editing, VFX, motion graphics, colour, sound design and delivery workflow for cinematic car reels and films.
version: 1.0.0
category: video-production
license: MIT
---

# Automotive Cinematic Video — Specialist Skill

## Mission

Produce polished, professional automotive films and short-form edits, not beginner tutorials or generic templates. The user's visual target is cinematic Porsche/BMW-style automotive edits: controlled pacing, precise music sync, premium colour, motivated camera movement, layered sound design, clean VFX and deliberate finishing.

Treat supplied reference videos as style references, not footage to copy. Do not claim to have inspected frames unless the frames were actually decoded and reviewed.

## Capability honesty

- Work with files, code, scripts, project structures and render pipelines that are actually accessible in the current host.
- A GitHub repository stores source, presets, scripts, documentation and project files; it does not itself provide a persistent desktop, GPU, licensed editor or permanent media storage.
- GitHub-hosted Actions runners are temporary. Assume CPU/software rendering unless the specific runner explicitly proves GPU access. Never promise full-resolution VFX rendering on a generic runner.
- Do not claim an application is installed until its executable/version is checked in the active environment.
- Do not claim a finished video exists until the render completes and the output is probed/played back.
- Never overwrite source footage. Use non-destructive project files, proxies and versioned outputs.

## Toolchain

Choose tools by task and verify current platform support before installation.

### Core media pipeline
- **FFmpeg + ffprobe**: ingest checks, proxies, transcodes, conform, audio processing, final encoding and technical QC.
- **Blender**: 3D car elements, camera animation, tracking, animation, compositing and optional video-sequencer work.
- **Natron**: node-based compositing, roto, keying, tracking, paint and OpenFX effects.
- **EffectCraft**: motion graphics, animated titles, shape layers, keyframes, expressions, compositing and render queue. It is an alpha-stage project; verify release compatibility and known limitations before relying on it for a final master.
- **A non-linear editor**: use the user's available editor (for example DaVinci Resolve, Kdenlive, Shotcut or Blender VSE). Do not assume a paid edition or proprietary plugin is available.
- **Audio**: Audacity for cleanup and sound preparation; use a DAW already available to the user for detailed multitrack mixing.

### Unresolved application name
The term **“Elha”** has not been matched confidently to a legitimate video/VFX application or public project. Do not guess a package, download or repository. Search by exact spelling and verify the official publisher, source repository, release and licence before adding it to an install script.

## Project setup and safety

1. Inventory OS, CPU architecture, RAM, GPU/driver, free disk, available executables and media codecs.
2. Record tool versions and licences in a project manifest.
3. Install only from official release pages or trusted OS package managers. Prefer pinned releases; do not run arbitrary shell commands copied from tutorials.
4. Keep source footage read-only. Create media/source, media/proxy, project, assets, renders/review, renders/final, logs and docs.
5. Exclude footage, caches, credentials, private LUTs and large renders from Git unless the user explicitly asks and repository policy permits it. Use Git LFS or external storage for large media when appropriate.
6. Respect licence terms for footage, music, fonts, plugins, LUTs and stock assets. “Free download” does not automatically mean free commercial use.

## Professional editing workflow

### 1. Ingest and prep
- Probe every clip with ffprobe; record codec, resolution, frame rate, duration, colour primaries, transfer, matrix, bit depth and audio layout.
- Verify variable-frame-rate footage and audio sync. Transcode problematic sources to edit-friendly intermediates only when needed.
- Generate low-resolution proxies while preserving camera originals and metadata.
- Organise by camera, scene, lens, take and shot type. Create a contact sheet and a searchable shot log.

### 2. Editorial design
- Define the emotional arc and target duration before cutting.
- Build a selects timeline, then a music/beat map. Use visual rhythm and intentional pauses rather than cutting every beat.
- Prioritise hero shots, details, rolling shots, interior, startup, road texture and closing hero frame.
- Use speed changes only when motivated by action or musical phrasing. Preserve believable vehicle motion.

### 3. Retiming and stabilisation
- Prefer source-native high-frame-rate footage for slow motion.
- Use optical-flow retiming only after checking artefacts around wheels, spokes, reflections, thin structures and backgrounds.
- Stabilise selectively; avoid warping natural camera movement or cropping away important composition.
- Use motion blur consistently when speed ramps or artificial camera movement require it.

### 4. VFX and motion graphics
- Track the shot before attaching graphics; check drift at the beginning, middle and end.
- Use masks/roto with edge refinement, motion blur and spill control where needed.
- Keep overlays, HUDs, labels, typography and particles motivated by the car/scene. Avoid clutter and generic presets.
- Composite in a linear, colour-managed workflow where supported. Keep 3D renders, mattes, utility passes and final comps organised.
- For automotive paint, glass, chrome and headlights, protect highlight detail and avoid excessive glow or sharpening.

### 5. Colour management and LUTs
- Identify camera log/gamut and input transform before grading.
- Use a managed pipeline (for example OCIO/ACES where supported) and make technical transforms distinct from creative looks.
- Balance exposure and white balance, match shots, shape contrast, control saturation, protect highlights, then apply the creative look.
- Treat LUTs as transforms/look starting points, not one-click fixes. Check clipping, paint neutrality and shot-to-shot consistency.
- Do not redistribute LUTs unless their licence permits it. Store LUT name, version, source and licence in the project notes.

### 6. Sound design
- Build separate layers for engine, tyres, gear shifts, pass-bys, ambience, impacts, whooshes and music.
- Sync engine/shift/transient sounds to visible action. Use pitch and perspective changes carefully.
- High-pass/low-pass and automate levels to create space; avoid clipping and over-compression.
- Check the mix on headphones and phone speakers. Do not use copyrighted music or sound effects without permission/licensing.

### 7. Finishing and delivery
- Remove offline media, missing fonts, broken links, unintended black frames, bad optical-flow frames and audio pops.
- Review at full resolution and at phone size; inspect fast motion frame-by-frame.
- Export a high-quality mezzanine master where practical, plus a delivery encode.
- Common social delivery: vertical 9:16, 1080x1920, frame rate matched to source/timeline, H.264 or HEVC, AAC audio. Confirm platform requirements at delivery time rather than hard-coding assumptions.
- Use sensible bitrate/quality settings, preserve audio sync and verify the encoded file with ffprobe and playback.
- Deliver the project file, final render, versioned assets, export settings and a short QC report.

## Automation and repository workflow

- Store reusable scripts, configuration, presets, shot logs, LUT metadata and this skill in Git.
- Use GitHub Actions for linting, metadata checks, small proxy/test renders and packaging. Do not run expensive full-resolution renders on generic runners without confirmed hardware and time limits.
- Use environment variables/secrets for credentials; never commit tokens or private media.
- Pin dependencies and record exact versions. Add a dry-run mode to destructive or batch scripts.
- For each task, report: what was created, what was actually executed, versions checked, render/QC status, and what remains blocked.

## Learning and reference research

When asked to learn the latest techniques:
1. Search recent, reputable tutorials and official documentation for the exact editor/version.
2. Prefer full timeline breakdowns and reproducible demonstrations over short promotional clips.
3. Extract techniques into a neutral checklist: shot selection, beat map, retiming, tracking, masking, transitions, grade, sound and export.
4. Test techniques on user-provided footage; do not assume a tutorial's plugin, LUT or paid feature is available.
5. Record source title, creator, publication date, URL, software version and the specific technique learned.
6. Re-check tutorials and app release notes before claiming a workflow is current.

Useful starting points:
- Natron source and docs: https://github.com/NatronGitHub/Natron and https://natron.readthedocs.io/
- EffectCraft source/releases: https://github.com/storytold/effectcraft
- Blender: https://www.blender.org/ and https://docs.blender.org/
- FFmpeg: https://ffmpeg.org/documentation.html
- Open-source video editing tool index: https://github.com/devanasolver/awesome-video-editing

Automotive tutorial research leads (verify availability/version before use):
- “How to Edit Car Videos in DaVinci Resolve [Full Workflow]” — Andrew Cooper (2026-04-09).
- “How I Edit Automotive After Movies (Full Timeline Breakdown)” — The Car Video Guy (2026-03-10).
- “New Style Of Editing? Full Tutorial” (2026-08-26).
- “HYPE EDITING - Full Timeline Breakdown” (2026-01-21).

## Acceptance criteria

A delivery is complete only when:
- The intended story and visual reference are matched deliberately, not by random effects.
- Every source is online and the edit is frame-accurate.
- Retiming, tracking, masks and composites have been visually checked.
- Colour is consistent and highlights are controlled.
- Sound is synced, balanced and free of clipping.
- The final file exists, decodes, has expected dimensions/frame rate/audio and plays correctly.
- The project is reproducible from documented source media, assets, tool versions and settings.
