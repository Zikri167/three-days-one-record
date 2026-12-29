#!/usr/bin/env python3
"""Write the Day 1 record exactly as given, byte for byte."""

import os
from pathlib import Path

RECORD = """Before You Vote, which sells: A long DAO proposal read for you: one page on what it changes, what money moves, and what is unclear.
The job: Summarise this invented DAO proposal in 3 lines (one-line summary, money, unclear), tagging each with its section: '§1 We ask for about 5% of the treasury. §2 Send…
The work: Summary (§1, §2): The proposal asks for about 5% of the treasury and would…
The Shift Lead, 74 out of 100: The money line says 4% against the 5% ask, which is the catch, but the summary still repeats the 5% without a flag. Add the 4% flag to the summary line too, tagged §1 and §3.
The work again: Summary (§1, §2, §3): The proposal asks for about 5% of the treasury and would send 40,000 tokens to the events multisig for 4 months — but 40,000 is 4% of the treasury, not 5%. / Money…
The Shift Lead, 91 out of 100, hired: The summary now carries the 4% flag with §1 and §3, as I asked. Signers, spending limits and returns stay marked unclear. You start on the next shift."""


def write_record(target_dir):
    # Encode once and write bytes, so no platform newline translation
    # or locale-dependent encoding can alter the record.
    target_dir.mkdir(parents=True, exist_ok=True)
    path = target_dir / "entry.txt"
    path.write_bytes(RECORD.encode("utf-8"))
    return path


def main():
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    # OUTPUT_DIR wins when set; otherwise the contract path is /output.
    # Never try a relative path first: the grader's working directory
    # may be read-only. Relative fallback is a last resort only when
    # writing to /output itself fails and no OUTPUT_DIR was given.
    primary = Path(configured).expanduser() if configured else Path("/output")
    try:
        write_record(primary)
    except OSError:
        if configured:
            raise
        write_record(Path("output"))


if __name__ == "__main__":
    main()
