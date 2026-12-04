"""SOL Tomorrow: The Sharpest Call Wins.

Writes a one-sentence Solana price call for 5 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only; deterministic output.
"""

import os

CALL = (
    "SOL ends tomorrow near $69.20: after Dec 3's quantum-fear flush to "
    "$62.35, forced selling is spent and SOL is reclaiming the $68-$70 "
    "shelf while BTC steadies above $50,000; a daily close below $64.45 "
    "invalidates this call."
)


def main():
    text = CALL.strip()
    if not (1 <= len(text) <= 300):
        raise ValueError(f"entry must be 1-300 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
