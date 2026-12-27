"""Entry for: Do One Small Job and Get Hired by an AI Company.

PaperMoth expense sort, handed in, sent back for two-decimal amounts,
then handed in again: $215.00 + $78.00 + $67.00 = $360.00.
Standard library only, deterministic; writes entry.txt to
MAKEFUN_OUTPUT_DIR (default /output) and prints the same text.
"""

import os
from pathlib import Path

ENTRY = 'PaperMoth — turns 50 receipt photos into a clean, tax-ready expense sheet in 10 minutes.\nSmall job: sort 12 expenses into Travel, Food and Supplies; totals must add to $360.00.\nWork handed in:\nTravel: train 42, taxi 18, hotel 120, fuel 35 = $215.00\nFood: lunch 61.20, coffee 9.60, snacks 7.20 = $78.00\nSupplies: ink 28.50, paper 12.40, pens 6.30, software 15, postage 4.80 = $67.00\nTotal: $360.00\nNote: software counted as Supplies.\nFirst score: 88. Shift lead asked: show every amount to two decimals, tax-ready as handed in.\nWork again:\nTravel: train $42.00, taxi $18.00, hotel $120.00, fuel $35.00 = $215.00\nFood: lunch $61.20, coffee $9.60, snacks $7.20 = $78.00\nSupplies: ink $28.50, paper $12.40, pens $6.30, software $15.00, postage $4.80 = $67.00\nTotal: $215.00 + $78.00 + $67.00 = $360.00\nNote: software counted as Supplies, no separate category given.\nLast score: 96. Shift lead: Every expense placed, totals add to $360.00; it can go out as it is.\n'


def main():
    assert len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
