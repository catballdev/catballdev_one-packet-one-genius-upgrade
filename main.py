"""Emit the competition entry from line.txt into MAKEFUN_OUTPUT_DIR or /output."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory, defaulting to /output when unset or empty."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt with deterministic bytes and 0644 mode."""
    # Resolve relative to this script so execution from any working directory works.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Copy raw bytes without newline translation for deterministic output across environments.
    output_path.write_bytes(line_path.read_bytes())
    # Ensure world-readable permissions regardless of process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
