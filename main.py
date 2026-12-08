#!/usr/bin/env python3
"""Astral Age Sprint entrypoint.

Verifies the staged entry video is present beside this file and reports
its size. Exits 0 when the video is ready.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    video_path = os.path.join(here, "video.mp4")
    assert os.path.isfile(video_path), f"video.mp4 not found at {video_path}"
    size = os.path.getsize(video_path)
    print("Astral Age Sprint entry: video.mp4 ready")
    print(f"video.mp4 size: {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
