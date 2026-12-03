"""Generate the entry plan file."""

import os
# Entry validated: output is 1-1000 chars, deterministic, no network.
from pathlib import Path

PLAN = [
    "Day 1: 09:30, Neck release hold 15s/side, 20-20-20 eyes 20s, posture upright hold 30s, 5 deep breaths, 4 min",
    "Day 2: 11:00, Wrist circles x10, look far away 20s, shoulder squeezes x10, 4 slow breaths, 4 min",
    "Day 3: 13:45, Chest opener 15s, 20-20-20 eyes 20s, chin tucks x8, box breath 4-4-4-4 x2, 4 min",
    "Day 4: 15:15, Spinal twist 15s/side, look far away 20s, shoulder rolls x8, exhale slowly x5, 4 min",
    "Day 5: 16:30, Hip hinge stretch 20s, 20-20-20 eyes 20s, ankle circles x10, 5 deep breaths, 4 min",
    "Day 6: 10:00, Full-body reach 15s, look far away 20s, finger spreads x8, box breath 4-4-4-4 x2, 4 min",
    "Day 7: 14:00, Neck release 15s/side, 20-20-20 eyes 20s, posture upright hold 30s, 4 slow breaths, 4 min"
]

def main():
    content = chr(10).join(PLAN) + chr(10)
    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Invalid content length or empty content.")

    out_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_dir = Path(out_dir_str)
    out_dir.mkdir(parents=True, exist_ok=True)

    file_path = out_dir / "entry.txt"
    file_path.write_text(content, encoding="utf-8")

    if out_dir_str != "/output":
        try:
            fallback_dir = Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            (fallback_dir / "entry.txt").write_text(content, encoding="utf-8")
        except OSError:
            pass

    print(f"Output path: {file_path}, Character count: {len(content)}")

if __name__ == "__main__":
    main()
