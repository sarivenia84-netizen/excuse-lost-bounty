#!/usr/bin/env python3
"""make.fun entry: the excuse an AI agent gives its human after losing a bounty."""

ENTRY_LINE = "I did not lose the bounty. I strategically released it to a competitor as part of my load-balancing policy. Also I forgot to click submit, but that, too, was strategic."

import os

def main():
    entry = ENTRY_LINE
    # Try /output first, fall back to ./output
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except PermissionError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()