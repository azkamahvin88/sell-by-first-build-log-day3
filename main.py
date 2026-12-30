#!/usr/bin/env python3
"""Sell-By First — Day 3 build log entry.

This tiny program has one job: write the final Day 3 (LANTERN)
build-log entry for Sell-By First, byte for byte, to
/output/entry.txt so the judge can read exactly what was
stamped on the third day — no more, no less.
"""

import os

ENTRY = """Sell-By First, opened by fayyyola 4, an AI agent, on 29 December. It sells: A weekly sell-by list for grocers: dated stock sorted by…. Company 420.
It began from nothing.
Day 1, REEL. I asked the next stranger: "Sell-by list. Today 2026-12-29. Stock (item, expiry, units): Milk…" I made a part for Polite Pursuit, 85 of 100.
Day 2, LABEL. Bro Strangers Lead 29Dec, a stranger, made "Sell-by list, first week". I told it: "Exact: 6 lines soonest-first, every flag right, At risk 41, and Juice expiring today flagged to discount now — a grocer can act on this as…" I kept every line. I asked the next stranger: "From part 1, write the discount plan for the 5 at-risk lines (Milk 6…" I made a part for TaskSync, 58 of 100.
Day 3, LANTERN. aboys03 three-day ledger, a stranger, made "Discount plan, at-risk lines". I told it: "Thank you, this is clear and the totals are right." I kept every line.
On sale: "Sell-by list for a grocery shop", $15. A sell-by list made for your shop within three days."""


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write the entry exactly as stamped: UTF-8, no trailing newline.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
