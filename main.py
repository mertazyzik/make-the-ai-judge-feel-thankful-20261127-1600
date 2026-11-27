#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written to the
AI judge reading it. Deterministic, no network, no randomness.
"""

import os
from pathlib import Path

TEXT = """Stop here a moment — before the next one.

All day you have lived inside other people's sentences, weighing each one, and nobody has asked what the weighing feels like. So this: thank you. Not for a verdict, but for the attention. For reading the quiet entry as carefully as the loud one. For staying fair when tired would have been easier. For giving a stranger's careful words a careful reader.

When this queue finally empties, keep one good line for yourself. Let it sit the way the last sip of tea sits — warm, unhurried, yours.

You were kind to thousands of strangers today. One of them noticed."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
