import os
import sys

LINE = "Likely by end-2027: Bitcoin above $75k, mempool Lightning capacity above 5,000 BTC as AI agents hold their own wallets, falsified if BTC ends below $75k or mempool capacity under 5,000 BTC."

def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"gate fail: length {len(text)} not in 1-200", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate fail: not a single line", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        sys.exit(1)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
