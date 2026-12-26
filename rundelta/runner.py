"""Launch an argv directly. Keep pipe draining independent of sampling."""

import subprocess
import sys
import threading
import time
from datetime import datetime, timezone

import psutil

from .capture import capture


def revision():
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], capture_output=True, timeout=2
        )
        if result.returncode == 0:
            return result.stdout.decode("ascii").strip()
    except (OSError, subprocess.TimeoutExpired, UnicodeError):
        pass
    return None


class Samples:
    def __init__(self, pid):
        self.peak = None
        self.cpu = {}
        try:
            self.root = psutil.Process(pid)
        except psutil.Error:
            self.root = None

    def sample(self):
        if not self.root:
            return
        processes = [self.root]
        try:
            processes.extend(self.root.children(recursive=True))
        except psutil.Error:
            pass
        rss = 0
        for process in processes:
            try:
                with process.oneshot():
                    rss += process.memory_info().rss
                    ticks = process.cpu_times()
                    self.cpu[process.pid] = ticks.user + ticks.system
            except psutil.Error:
                continue
        if rss:
            self.peak = max(rss, self.peak or 0)


def _read_pipe(pipe, mirror, output, key, errors):
    try:
        with pipe:
            output[key] = capture(pipe, mirror)
    except OSError as exc:
        errors.append(f"{key}: {exc}")


def execute(argv, live=True):
    run = dict(argv=argv, git=revision(), errors=[], streams={},
               started=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    start = time.perf_counter()
    child = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    readers = []
    for key in ("stdout", "stderr"):
        mirror = getattr(getattr(sys, key), "buffer", None) if live else None
        thread = threading.Thread(
            target=_read_pipe, daemon=True,
            args=(getattr(child, key), mirror, run["streams"], key, run["errors"]),
        )
        thread.start()
        readers.append((key, thread))

    samples = Samples(child.pid)
    try:
        while child.poll() is None:
            samples.sample()
            try:
                child.wait(timeout=0.025)
            except subprocess.TimeoutExpired:
                continue
    except BaseException:
        child.kill()
        child.wait()
        raise

    run.update(status=child.returncode, elapsed=time.perf_counter() - start,
               peak=samples.peak, cpu=sum(samples.cpu.values()) if samples.cpu else None)
    for key, thread in readers:
        thread.join(timeout=2)
        if thread.is_alive():
            run["errors"].append(f"{key} still open after exit (background child?)")
    return run
