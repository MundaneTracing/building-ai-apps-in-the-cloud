"""Saving your course settings. In the terminal:

    python -m bootcamp setup

Paste the settings your instructor gave you and press Enter. They are saved in a file named .env at the
top of the course folder. That file stays on your machine: it is never uploaded, and it is never printed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

PAIR = re.compile(r"(#\s*)?\b(AZURE_[A-Z0-9_]+)\s*=\s*[\"'`]?([^\s\"'`;,]+)")
EXAMPLES = ("your-", "yourname", "the-search")          # the made-up values in .env.example
FIRST_LINE = "# Settings for Building AI Applications in the Cloud. This file stays on your machine."


def read_pairs(text: str) -> dict:
    """Every NAME=value in a pasted text, whatever separates them. Example values and commented-out
    settings (# NAME=value) are left out."""
    found = {}
    for commented, name, value in PAIR.findall(text or ""):
        if not commented and not any(mark in value.lower() for mark in EXAMPLES):
            found[name] = value
    return found


def saved(folder: Path) -> dict:
    """The settings already in folder/.env."""
    file = Path(folder) / ".env"
    return read_pairs(file.read_text(encoding="utf-8")) if file.is_file() else {}


def save(values: dict, folder: Path) -> Path:
    """Write the values into folder/.env: change the lines that are there, add the ones that are not."""
    file = Path(folder) / ".env"
    lines = file.read_text(encoding="utf-8").splitlines() if file.is_file() else [FIRST_LINE]
    left = dict(values)
    for place, line in enumerate(lines):
        name = line.split("=", 1)[0].strip()
        if name in left and not line.lstrip().startswith("#"):
            lines[place] = f"{name}={left.pop(name)}"
    lines += [f"{name}={value}" for name, value in left.items()]
    file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return file


def _waiting_lines() -> list[str]:
    """Lines that were pasted together with the one just read and are still waiting to be read."""
    lines = []
    try:
        import select
        while select.select([sys.stdin], [], [], 0.3)[0]:
            line = sys.stdin.readline()
            if not line:
                break
            lines.append(line)
    except Exception:
        pass                                   # Windows cannot look ahead like this, and does not need to
    return lines


def _hidden(prompt: str) -> str:
    """Read one line without showing it, so that a pasted key never appears on the screen."""
    import getpass
    return getpass.getpass(prompt)


def ask_for(needed: list[str], have: dict, read=None, say=print) -> dict:
    """Ask for a paste, and keep reading until every needed setting has arrived or an empty line ends it."""
    typed_here = read is None
    if typed_here:
        read = _hidden if sys.stdin.isatty() else input
    say("Paste the settings from your instructor, then press Enter.")
    say("To paste: right-click and choose Paste, or press Ctrl+V (Cmd+V on a Mac).")
    say("Nothing appears while you paste. That is deliberate: it keeps your key off the screen.\n")
    found: dict = {}
    while True:
        try:
            line = read("> ")
        except EOFError:
            break
        found.update(read_pairs(line))
        missing = [name for name in needed if name not in found and name not in have]
        if found and not missing:
            break
        if not line.strip():
            break
        if not read_pairs(line):
            say("That line has no settings in it. A setting looks like NAME=value.")
        if missing:
            say("Still needed: " + ", ".join(missing) + ". Paste the rest, or press Enter to stop.")
    if typed_here:
        for line in _waiting_lines():
            found.update(read_pairs(line))
    return found


def describe(values: dict) -> list[str]:
    """What was saved, without any key."""
    lines = []
    for name, value in values.items():
        if "KEY" in name:
            shown = "saved (not shown)"
        elif "ENDPOINT" in name:
            shown = urlsplit(value if "://" in value else "https://" + value).netloc
        else:
            shown = value
        lines.append(f"  {name:<36} {shown}")
    return lines


def run(needed: list[str], folder: Path, read=None, say=print) -> int:
    """The whole of `python -m bootcamp setup`. Returns 0 when something was saved."""
    found = ask_for(needed, saved(folder), read=read, say=say)
    if not found:
        say("\nNothing was saved. Run this again when you have the settings.")
        return 1
    file = save(found, folder)
    say(f"\nSaved {len(found)} setting{'s' if len(found) != 1 else ''} in {file}")
    for line in describe(found):
        say(line)
    still = [name for name in needed if name not in saved(folder)]
    if still:
        say("\nStill missing: " + ", ".join(still) + ". Run this again when you have them.")
        return 1
    return 0
