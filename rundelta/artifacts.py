"""Capture project-relative output files after a command finishes."""

import json
import math
import os
import stat
from pathlib import Path

from .capture import capture

MAX_FILES = 500
INTERNAL = {".git", ".rundelta"}


def linked(path):
    if os.name == "nt" and path.exists():
        # Junctions can lead out of the project even on Python before 3.12.
        if path.lstat().st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT:
            return True
    return path.is_symlink()


def validate(value):
    path = Path(value)
    if path.anchor or not path.parts or ".." in path.parts:
        raise ValueError(f"Choose a file or subdirectory within this project: {value}")
    if any(part.lower() in INTERNAL for part in path.parts):
        raise ValueError(f"Internal paths cannot be watched: {value}")
    if any(linked(part) for part in (path, *path.parents)):
        raise ValueError(f"Linked paths cannot be watched: {value}")
    # Windows may give cwd as an 8.3 alias while resolve() expands file paths.
    if not path.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError(f"Path outside project: {value}")
    return path.as_posix()


def _walk(path):
    if linked(path) or path.name.lower() in INTERNAL:
        return
    if path.is_dir():
        for entry in sorted(path.iterdir()):
            yield from _walk(entry)
    elif path.is_file():
        yield path


def _metrics(path):
    with path.open("rb") as file:
        raw = file.read(65537)
    if len(raw) > 65536:
        raise ValueError("Metrics file exceeds 64 KiB")
    data = json.loads(raw)
    if not isinstance(data, dict) or not data:
        raise ValueError("Expected a nonempty JSON object of numeric metrics")
    for name, value in data.items():
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError(f"Expected a finite number for metric {name!r}")
    return data


def snapshot(run, watch, metrics):
    run.update(watch=watch, metrics_path=metrics, metrics={}, files={})
    for root in watch:
        try:
            path = Path(validate(root))
            if not path.exists():
                continue  # A whole directory can disappear between runs.
            for item in _walk(path):
                key = item.as_posix()
                if key in run["files"]:
                    continue
                if len(run["files"]) >= MAX_FILES:
                    raise ValueError(f"Limit of {MAX_FILES} files reached. Narrow --watch.")
                with item.open("rb") as file:
                    run["files"][key] = capture(file)
        except (OSError, ValueError, RecursionError) as exc:
            run["errors"].append(f"{root}: {exc}")
    if metrics:
        try:
            run["metrics"] = _metrics(Path(validate(metrics)))
        except (OSError, ValueError, OverflowError, RecursionError) as exc:
            run["errors"].append(f"{metrics}: {exc}")
