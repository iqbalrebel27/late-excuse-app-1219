#!/usr/bin/env python3
"""TardyParty — writes one App Store description to entry.txt.

Stdlib only, deterministic, never crashes on an unwritable path.
"""

import os

APP_NAME = "TardyParty"
EXCUSE = (
    "Traffic crawled so slowly the driver behind me had a birthday, "
    "and leaving before the song felt rude."
)

ENTRY = (
    "TardyParty turns a late morning into a boss-ready excuse in one "
    "tap, before 'where are you?' lands.\n"
    "\u2022 Pick boss, ride, and tone \u2014 polite, plausible, or "
    "gloriously absurd\n"
    "\u2022 One-tap copy; history stops repeats to the same boss\n"
    "\u2022 Fresh lines daily, tuned to your commute\n"
    f"Try: '{EXCUSE}'\n"
    "Download TardyParty \u2014 be late, but never speechless."
)


def check_gate(text):
    """Assert the scorer gate and the listing structure."""
    assert 1 <= len(text) <= 500, f"entry.txt must be 1-500 chars, got {len(text)}"
    assert APP_NAME in text, "app name missing"
    assert text.count("\u2022") == 3, "exactly 3 feature bullets required"
    assert len(EXCUSE) <= 160, "example excuse must be <=160 chars"
    assert EXCUSE in text, "example excuse must be embedded"
    first_line = text.splitlines()[0]
    assert first_line.startswith(APP_NAME), "listing must open with the app"
    assert "excuse" in first_line and "one tap" in first_line, (
        "core benefit must be obvious in the first sentence"
    )
    last_line = text.splitlines()[-1]
    assert last_line.startswith("Download " + APP_NAME), (
        "closing line must invite the reader to download the app"
    )


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def write_entry(text):
    """Write to every writable candidate; never raise."""
    written = []
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            written.append(path)
        except Exception:
            continue
    return written


def main():
    check_gate(ENTRY)
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
