#!/usr/bin/env python3
"""Persist only OpenCode authentication records in amnesic containers."""

import json
import os
import signal
import sqlite3
import subprocess
import sys
import threading
from contextlib import closing
from pathlib import Path


DATA = Path("/home/worker/.opencode/data")
BACKUP = DATA / "credentials.json"
TABLES = ("credential", "account", "account_state", "control_account")
INTERVAL = 10


def warn(message):
    print(f"opencode credentials: {message}", file=sys.stderr)


def read_backup(path):
    if not path.exists():
        return None
    content = path.read_text()
    if not content:
        return None
    data = json.loads(content)
    if data.get("version") != 1 or not isinstance(data.get("tables"), dict):
        raise ValueError("unsupported credential backup format")
    for name, entry in data["tables"].items():
        if name not in TABLES or not isinstance(entry, dict):
            raise ValueError("invalid credential backup table")
        columns, rows = entry.get("columns"), entry.get("rows")
        if (not isinstance(columns, list) or not columns or
                not all(isinstance(col, str) for col in columns) or
                not isinstance(rows, list) or
                any(not isinstance(row, list) or len(row) != len(columns) for row in rows)):
            raise ValueError("invalid credential backup rows")
    return data["tables"]


def connect(db):
    connection = sqlite3.connect(db, timeout=5, uri=True)
    connection.execute("PRAGMA busy_timeout=5000")
    return connection


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def restore(db, tables):
    with closing(connect(db)) as connection:
        with connection:
            for name in TABLES:
                if name not in tables:
                    continue
                entry = tables[name]
                present = {row[1] for row in connection.execute(f"PRAGMA table_info({quote(name)})")}
                columns = entry["columns"]
                if not present or any(col not in present for col in columns):
                    raise ValueError(f"incompatible {name} schema; backup retained")
                fields = ", ".join(map(quote, columns))
                placeholders = ", ".join("?" for _ in columns)
                connection.executemany(
                    f"INSERT OR REPLACE INTO {quote(name)} ({fields}) VALUES ({placeholders})",
                    entry["rows"],
                )


def snapshot(db, path):
    if not db.exists():
        return
    # A read transaction gives a consistent view of the WAL without copying session data.
    with closing(connect(f"file:{db}?mode=ro")) as connection:
        connection.execute("BEGIN")
        tables = {}
        for name in TABLES:
            columns = [row[1] for row in connection.execute(f"PRAGMA table_info({quote(name)})")]
            if not columns:
                return
            rows = connection.execute(f"SELECT * FROM {quote(name)}").fetchall()
            tables[name] = {"columns": columns, "rows": rows}
        connection.commit()

    content = json.dumps({"version": 1, "tables": tables}, separators=(",", ":")).encode()
    if path.exists() and path.read_bytes() == content:
        return
    # Replacing a bind-mounted file's inode would not update the host file.
    with path.open("r+b" if path.exists() else "w+b") as output:
        os.fchmod(output.fileno(), 0o600)
        output.seek(0)
        output.write(content)
        output.truncate()
        output.flush()
        os.fsync(output.fileno())


def main(command):
    db = DATA / "opencode.db"
    # Persistent workers already have their own durable database.
    amnesic = os.environ.get("OPENCODE_PURE") == "1"
    if amnesic:
        try:
            saved = read_backup(BACKUP)
            if saved is not None:
                # Let OpenCode create and migrate its own schema, then stop its
                # service before writing to it. Never build a partial schema here.
                subprocess.run([command[0], "service", "start"], check=True, stdout=subprocess.DEVNULL)
                subprocess.run([command[0], "service", "stop"], check=True, stdout=subprocess.DEVNULL)
                restore(db, saved)
        except (OSError, ValueError, sqlite3.Error, subprocess.CalledProcessError) as error:
            warn(f"could not restore backup ({type(error).__name__}); refusing to start")
            return 1

    stop = threading.Event()
    def save():
        try:
            snapshot(db, BACKUP)
        except (OSError, ValueError, sqlite3.Error) as error:
            warn(f"could not save backup ({type(error).__name__})")

    def watch():
        while not stop.wait(INTERVAL):
            save()

    child = subprocess.Popen(command)
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda received, frame: child.send_signal(received))
    if amnesic:
        threading.Thread(target=watch, daemon=True).start()
    try:
        return child.wait()
    finally:
        if amnesic:
            stop.set()
            save()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
