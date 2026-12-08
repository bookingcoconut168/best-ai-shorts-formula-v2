#!/usr/bin/env python3
"""Best AI Shorts Formula v2 — writes the formula text to /output/entry.txt.

Formula: hook lock (exact first-2-seconds template), caption system, retention
beat map, and tool chain, applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept" (30s faceless).
"""
import os

TEXT = (
    "HOOK 0-2s: alarm 06:00, wallet +$12, VO 'My AI farmed while I slept.' "
    "Loop: beat me? CAPS word-by-word Inter900 centre, yellow=$ red=risk. "
    "BEATS 2-8 agent 02:00/03:30/05:00, 8-14 failure, 14-22 re-hook balance, "
    "22-30 'tomorrow?' TOOLS Runway, ElevenLabs, CapCut 1080x1920/30fps."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
