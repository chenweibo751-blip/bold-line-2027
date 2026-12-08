"""Write the bold 2027 crypto-and-AI prediction to /output/entry.txt."""

import os

ENTRY = (
    "By December 2027, AI agents will open more stablecoin wallets than "
    "humans open bank accounts, and one S&P 500 CFO will explain an "
    "agent-to-agent invoice on an earnings call."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
