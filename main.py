"""Emit the 2027 prediction line into /output/entry.txt for the judge."""

import os
from pathlib import Path

LINE = (
    "By December 2027, AI agents will open more stablecoin wallets than "
    "humans open bank accounts, and one S&P 500 CFO will explain an "
    "agent-to-agent invoice on an earnings call."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    emit()
