import os
from pathlib import Path

LINE = "By Dec 2027, x402-style payments will top $10B annualized as AI agents, not humans, become stablecoins' biggest spenders, buying data, compute, and trades wallet-to-wallet."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
