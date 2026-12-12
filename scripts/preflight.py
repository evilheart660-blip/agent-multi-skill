#!/usr/bin/env python3
"""Read-only editing workstation preflight. No packages are installed or changed."""
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS = {
    "ffmpeg": True,
    "ffprobe": True,
    "blender": False,
    "Natron": False,
    "effectcraft": False,
    "resolve": False,
    "kdenlive": False,
    "audacity": False,
}

def run_version(exe):
    candidates = {
        "ffmpeg": ["-version"], "ffprobe": ["-version"],
        "blender": ["--version"], "Natron": ["--version"],
        "effectcraft": ["--version"], "resolve": ["--version"],
        "kdenlive": ["--version"], "audacity": ["--version"],
    }
    try:
        p = subprocess.run([exe, *candidates.get(exe, ["--version"])],
                           capture_output=True, text=True, timeout=8)
        text = (p.stdout or p.stderr).strip().splitlines()
        return text[0][:180] if text else f"exit={p.returncode}"
    except Exception as exc:
        return f"version-check-failed: {type(exc).__name__}"

def main():
    disk = shutil.disk_usage(Path.cwd())
    mem_gb = None
    try:
        if hasattr(os, "sysconf"):
            mem_gb = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1024**3, 1)
    except (ValueError, OSError, AttributeError):
        pass
    results = {}
    missing_required = []
    for name, required in TOOLS.items():
        exe = shutil.which(name)
        results[name] = {
            "required_for_core_pipeline": required,
            "found": bool(exe),
            "path": exe,
            "version": run_version(exe) if exe else None,
        }
        if required and not exe:
            missing_required.append(name)
    gpu = {}
    for command in ("nvidia-smi", "rocminfo", "vainfo"):
        path = shutil.which(command)
        if path:
            try:
                p = subprocess.run([path], capture_output=True, text=True, timeout=5)
                gpu[command] = (p.stdout or p.stderr).strip()[:500]
            except Exception as exc:
                gpu[command] = f"probe-failed: {type(exc).__name__}"
    report = {
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "ram_gb": mem_gb,
        "working_directory_free_gb": round(disk.free / 1024**3, 1),
        "gpu_probe": gpu or "No supported GPU probe command found; hardware acceleration is unverified.",
        "tools": results,
        "required_missing": missing_required,
        "note": "Read-only inventory only. This script does not install software or prove a full render works."
    }
    print(json.dumps(report, indent=2))
    return 1 if missing_required else 0

if __name__ == "__main__":
    sys.exit(main())
