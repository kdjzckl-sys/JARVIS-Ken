"""Command channel CLI entry. See src/command_channel/cli.py for subcommands.

    python -I -B cc.py <subcommand> ...
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from command_channel.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
