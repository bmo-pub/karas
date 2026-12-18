#!/usr/bin/env python3
"""Shared credential synchronization and process lifecycle for Karas harnesses."""

import json
import os
import signal
import subprocess
import sys
import threading
from pathlib import Path


def warn(name, message):
    print(f"{name}: {message}", file=sys.stderr)


def env_backup():
    value = os.environ.get("KARAS_CREDENTIALS_BACKUP")
    if not value:
        return None
    path = Path(value)
    return path if path.is_file() else None


def read_optional(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return b""


def write_private(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as output:
        os.fchmod(output.fileno(), 0o600)
        output.write(content)


def write_backup(path, content):
    if path.exists() and path.read_bytes() == content:
        return
    flags = os.O_RDWR | (0 if path.exists() else os.O_CREAT)
    with os.fdopen(os.open(path, flags, 0o600), "r+b") as output:
        os.fchmod(output.fileno(), 0o600)
        output.seek(0)
        output.write(content)
        output.truncate()
        output.flush()
        os.fsync(output.fileno())


def read_files(backup):
    content = backup.read_text(encoding="utf-8")
    if not content:
        return {}
    data = json.loads(content)
    files = data.get("files") if isinstance(data, dict) else None
    if not isinstance(files, dict) or not all(
            isinstance(name, str) and isinstance(value, str) for name, value in files.items()):
        raise ValueError("invalid credential backup format")
    return files


def restore_files(backup, paths):
    for name, content in read_files(backup).items():
        path = paths.get(name)
        if path is not None and content:
            write_private(path, content.encode("utf-8"))


def save_files(backup, paths):
    files = {}
    for name, path in paths.items():
        content = read_optional(path)
        if content:
            files[name] = content.decode("utf-8")
    content = json.dumps({"files": files}, separators=(",", ":")).encode("utf-8")
    write_backup(backup, content)


def run(command, *, backup, restore, save, name, interval=None):
    if backup is None:
        os.execvp(command[0], command)

    try:
        restore(backup)
    except Exception as error:
        warn(name, f"could not restore credentials ({error}); refusing to start")
        return 1

    def sync():
        try:
            save(backup)
        except Exception as error:
            warn(name, f"could not save credentials ({error})")

    # The terminal sends SIGINT to the whole foreground process group, so the child already gets it.
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    child = subprocess.Popen(command, preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda received, frame: child.send_signal(received))

    stop = threading.Event()
    watcher = None
    if interval is not None:
        def watch():
            while not stop.wait(interval):
                sync()

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()

    try:
        return child.wait()
    finally:
        stop.set()
        if watcher is not None:
            watcher.join()
        sync()


def run_files(command, *, paths, name):
    return run(
        command,
        backup=env_backup(),
        restore=lambda backup: restore_files(backup, paths),
        save=lambda backup: save_files(backup, paths),
        name=name,
    )
