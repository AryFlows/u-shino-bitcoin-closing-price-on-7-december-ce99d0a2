"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one price call to entry.txt in the output directory.
The call: BTC closes 7 December (Binance BTC/USDT daily close)
at $42,385, with the flush low holding while relief gets sold.
"""

import os

ENTRY_TEXT = (
    "BTC closes 7 December at $42,385: the $41,034 flush low holds, "
    "but thin weekend short-covering exhausts into the $46,000 supply "
    "shelf beneath the $48,563 bounce high, and Monday ETF "
    "rebalancing sells the relief."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_gate(text):
    # The bounty gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if len(text) > 240:
        raise ValueError(f"entry text is {len(text)} chars, gate caps at 240")


def main():
    check_gate(ENTRY_TEXT)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
