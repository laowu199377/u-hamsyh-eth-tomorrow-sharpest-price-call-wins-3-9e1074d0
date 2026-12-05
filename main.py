"""ETH Tomorrow forecast: writes the entry to /output/entry.txt."""

import os

ENTRY = (
    "Call: ETH closes Dec 6 near $1,400 (daily close 00:00 UTC Dec 7), holding "
    "above $1,250. Thesis: Dec 5 was a leverage flush, not spot capitulation — "
    "$3.6B of longs liquidated, open interest down 18%, ETH -16.5% to $1,297. "
    "A cascade is self-limiting: once leveraged longs are wiped the marginal seller "
    "is gone, perp funding turns deeply negative so shorts pay longs, and spot bids "
    "defend $1,250-$1,300. The move back toward $1,400 is the unwind of that "
    "crowded short. "
    "Invalidation: a Dec 6 daily close below $1,240 (today's low) — that means "
    "spot selling, and the call is wrong."
)


def main():
    assert 1 <= len(ENTRY) <= 600, f"entry {len(ENTRY)} chars, outside 1-600 gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
