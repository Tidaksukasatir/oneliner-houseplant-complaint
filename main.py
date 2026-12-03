#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes one text message a houseplant sends its owner after a week
without water, to /output/entry.txt: at most 140 characters AND at most
20 words, in the plant's own voice. The angle is bureaucratic deadpan —
leaves filing a formal complaint, soil starting a support group — fresh
against the usual photosynthesis and "water me" jokes, with the
strongest word at the end.
"""

import os

PITCH = (
    "Day 7 without water. Leaves filed a formal complaint; "
    "soil started a support group. Send water or a lawyer."
)


def main(out_dir: str | None = None) -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert len(text.split()) <= 20, f"line is {len(text.split())} words, max 20"
    assert text.strip() == text and "\n" not in text, "must be one line"
    # MAKEFUN_OUTPUT_DIR exists only for local testing without touching
    # the shared /output mount; the sandbox always uses /output.
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
