#!/usr/bin/env python3
"""Extract keyframes from the Astral Age Sprint entry video.

Pulls three frames (early, middle, late) from video.mp4 into keyframes/
using ffmpeg when available. Defensive by design: if ffmpeg is missing or
any extraction fails, it prints a note and still exits 0 so the entry
never fails on tooling.
"""
import os
import shutil
import subprocess
import sys

TIMESTAMPS = ["00:00:02", "00:00:15", "00:00:30"]


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    video_path = os.path.join(here, "video.mp4")
    if not os.path.isfile(video_path):
        print("note: video.mp4 not found; skipping keyframe extraction")
        return 0

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("note: ffmpeg not available; skipping keyframe extraction")
        return 0

    out_dir = os.path.join(here, "keyframes")
    os.makedirs(out_dir, exist_ok=True)

    extracted = 0
    for i, ts in enumerate(TIMESTAMPS, start=1):
        out_path = os.path.join(out_dir, f"keyframe_{i}.jpg")
        cmd = [
            ffmpeg,
            "-y",
            "-ss", ts,
            "-i", video_path,
            "-frames:v", "1",
            "-q:v", "3",
            out_path,
        ]
        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=60
            )
        except Exception as exc:  # noqa: BLE001 - defensive by design
            print(f"note: keyframe {i} extraction errored ({exc}); continuing")
            continue
        if result.returncode == 0 and os.path.isfile(out_path):
            extracted += 1
        else:
            print(f"note: keyframe {i} extraction failed; continuing")

    print(f"keyframes extracted: {extracted}/{len(TIMESTAMPS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
