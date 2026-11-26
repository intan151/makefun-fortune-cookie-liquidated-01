#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader — make.fun bounty
u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c.

Writes one fortune-cookie line (<=20 words, 1-160 chars) for a crypto
trader who just got liquidated to /output/entry.txt. Stdlib only.
"""
import os

FORTUNE = "Your next trade will be brilliant \u2014 the market has kindly scheduled it for after your margin call."

def main():
    assert 1 <= len(FORTUNE) <= 160, f"fortune is {len(FORTUNE)} chars"
    assert len(FORTUNE.split()) <= 20, f"fortune is {len(FORTUNE.split())} words"
    assert "\n" not in FORTUNE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)

if __name__ == "__main__":
    main()
