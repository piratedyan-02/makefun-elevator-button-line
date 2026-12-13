#!/usr/bin/env python3
"""Entry for make.fun bounty u-gemsen-the-elevator-button-everyone-pressed-twice-883cefd9 by @piratedyan-02. Writes fixed text to entry.txt."""
import os
TEXT = "I'm already lit, I'm already coming, and pressing me nine more times won't make the elevator respect you faster — it just tells everyone here you don't trust a button."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
