"""Save the first video frame as a PNG thumbnail."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and add it to PATH.")
    if not args.source.is_file():
        parser.error("Source file does not exist.")
    if args.output.suffix.lower() != ".png":
        parser.error("Expected a .png output file.")
    options = "-frames:v 1 -update 1".split()
    return subprocess.call([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-i", str(args.source.resolve()), *options, str(args.output.resolve())
    ])


if __name__ == "__main__":
    raise SystemExit(main())
