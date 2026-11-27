"""Write the illustrated daily briefing to the make.fun output directory."""

import argparse
import os
from pathlib import Path
import shutil


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"),
        help="destination directory (default: MAKEFUN_OUTPUT_DIR or /output)",
    )
    output_dir = parser.parse_args().output_dir
    source = Path(__file__).resolve().with_name("entry.png")
    if not source.is_file():
        parser.exit(1, "Artwork missing: place entry.png beside main.py.\n")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, output_dir / "entry.png")
    except OSError as error:
        parser.exit(1, f"Could not write entry.png: {error.strerror}.\n")


if __name__ == "__main__":
    main()
